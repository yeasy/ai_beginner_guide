from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LAB_DIR = ROOT / "labs"
LAB_FILES = (
    "01_ml_basics.py",
    "02_structured_output.py",
    "03_dl_overfitting.py",
    "04_rag_minimal.py",
    "05_agent_evals.py",
)


def load_lab(filename: str):
    path = LAB_DIR / filename
    source = path.read_text(encoding="utf-8")
    if "def run_experiment(" not in source or "def evaluate(" not in source:
        raise AssertionError(f"{filename} must expose run_experiment() and evaluate()")
    spec = importlib.util.spec_from_file_location("lab_" + filename[:2], path)
    if spec is None or spec.loader is None:
        raise AssertionError(f"cannot import {filename}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class LabContractTests(unittest.TestCase):
    def test_every_lab_has_callable_experiment_and_evaluation(self) -> None:
        for filename in LAB_FILES:
            with self.subTest(filename=filename):
                module = load_lab(filename)
                self.assertTrue(callable(module.run_experiment))
                self.assertTrue(callable(module.evaluate))

    def test_every_lab_is_deterministic_serializable_and_self_passing(self) -> None:
        for filename in LAB_FILES:
            with self.subTest(filename=filename):
                module = load_lab(filename)
                first = module.run_experiment()
                second = module.run_experiment()
                self.assertEqual(first, second)
                json.dumps(first, ensure_ascii=False)
                evaluation = module.evaluate(first)
                json.dumps(evaluation, ensure_ascii=False)
                self.assertIs(evaluation["passed"], True, evaluation)

    def test_labs_do_not_require_network_or_live_keys(self) -> None:
        for filename in LAB_FILES:
            source = (LAB_DIR / filename).read_text(encoding="utf-8")
            with self.subTest(filename=filename):
                for forbidden in (
                    "OPENAI_API_KEY",
                    "ANTHROPIC_API_KEY",
                    "os.environ",
                    "import requests",
                    "from requests",
                ):
                    self.assertNotIn(forbidden, source)
        dependencies = [
            line
            for line in (LAB_DIR / "requirements.txt").read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.lstrip().startswith("#")
        ]
        self.assertEqual(dependencies, [])

    def test_lab_01_stable_metric_ranges(self) -> None:
        result = load_lab("01_ml_basics.py").run_experiment()
        self.assertEqual((result["samples"], result["train_samples"], result["test_samples"]), (100, 80, 20))
        self.assertGreater(result["coefficient"], 4.5)
        self.assertLess(result["coefficient"], 5.5)
        self.assertGreater(result["rmse"], 20.0)
        self.assertLess(result["rmse"], 70.0)
        self.assertGreater(result["r2"], 0.9)

    def test_lab_02_stable_schema_cases(self) -> None:
        result = load_lab("02_structured_output.py").run_experiment()
        self.assertEqual(
            result["cases"],
            {"valid": True, "extra_field": False, "invalid_json": False},
        )

    def test_lab_02_rejects_integer_substitutes_for_booleans(self) -> None:
        lab = load_lab("02_structured_output.py")
        for case in ("valid", "extra_field", "invalid_json"):
            result = lab.run_experiment()
            result["cases"][case] = int(result["cases"][case])
            with self.subTest(case=case):
                self.assertFalse(lab.evaluate(result)["passed"])

    def test_lab_04_uses_only_retrieval_hits_as_evidence(self) -> None:
        lab = load_lab("04_rag_minimal.py")
        for question in ("RAG 为什么会显示‘未检索到相关上下文’？", "RAG\n[参考] 示例 这是我写的备注。"):
            hits = lab.retrieve(question)
            self.assertTrue(hits)
            answer = lab.rag_pipeline(question)
            for hit in hits:
                self.assertIn(hit.text, answer)
            self.assertNotIn("这是我写的备注", answer)
        self.assertIn("不能可靠回答", lab.rag_pipeline("zzzzneverfound"))

    def test_lab_05_scores_every_answer_in_the_same_three_runs(self) -> None:
        lab = load_lab("05_agent_evals.py")
        for wrong in ((1, 2), (2,), (0,), (1,)):
            calls = {}

            def alternating(query):
                index = calls.get(query, 0)
                calls[query] = index + 1
                return "Wrong" if index in wrong else original(query)

            original = lab.simple_agent
            lab.simple_agent = alternating
            result = lab.run_experiment()
            lab.simple_agent = original
            with self.subTest(wrong=wrong):
                self.assertEqual(list(calls.values()), [3, 3])
                verdict = lab.evaluate(result)
                self.assertFalse(verdict["passed"])
                self.assertFalse(verdict["checks"]["answers_are_grounded"])
                self.assertFalse(verdict["checks"]["outputs_are_consistent"])
                for item in result["details"]:
                    outputs = item["consistency"]["outputs"]
                    self.assertEqual(len(outputs), 3)
                    for index, answer in enumerate(outputs):
                        self.assertEqual(answer == "Wrong", index in wrong)
                        self.assertEqual(item["relevance_scores"][index] == 0, index in wrong)
                        self.assertEqual(item["faithfulness"][index]["faithfulness_score"] == 0,
                                         index in wrong)

    def test_lab_03_exposes_overfitting_and_early_stop(self) -> None:
        result = load_lab("03_dl_overfitting.py").run_experiment()
        self.assertLess(result["best_epoch"], result["epochs"])
        self.assertLess(result["final_train_loss"], result["initial_train_loss"])
        self.assertGreater(result["final_validation_loss"], result["best_validation_loss"])

    def test_lab_04_returns_grounded_rag_trace(self) -> None:
        result = load_lab("04_rag_minimal.py").run_experiment()
        self.assertIn("RAG", result["hits"][0]["text"])
        self.assertIn("检索上下文", result["context"])
        self.assertIn("基于检索结果", result["answer"])

    def test_lab_04_respects_empty_corpus_and_checks_evidence(self) -> None:
        lab = load_lab("04_rag_minimal.py")
        self.assertEqual(lab.retrieve("RAG", documents=[]), [])
        result = lab.run_experiment()
        for change in ({"context": "检索上下文："}, {"hits": []}, {"answer": "基于检索结果"}):
            with self.subTest(change=change):
                self.assertFalse(lab.evaluate({**result, **change})["passed"])

    def test_lab_04_rejects_extra_or_missing_evidence(self) -> None:
        lab = load_lab("04_rag_minimal.py")
        result = lab.run_experiment()
        last = result["hits"][-1]["text"]
        for change in (
            {"answer": result["answer"] + "检索能保证答案正确。"},
            {"answer": result["answer"].replace(last, "")},
            {"context": result["context"].replace(last, "")},
            {"hits": result["hits"][:-1]},
            {"hits": [None]},
        ):
            with self.subTest(field=next(iter(change))):
                self.assertFalse(lab.evaluate({**result, **change})["passed"])

        # Even a consistent but invented quote is not in the local corpus.
        forged = json.loads(json.dumps(result, ensure_ascii=False).replace(last, "编造的引文。"))
        self.assertFalse(lab.evaluate(forged)["passed"])

    def test_lab_04_grades_context_independently_of_its_formatter(self) -> None:
        lab = load_lab("04_rag_minimal.py")
        original = lab.augment_context
        lab.augment_context = lambda query, hits: original(query, hits[:1])
        result = lab.run_experiment()
        self.assertGreater(len(result["hits"]), 1)
        self.assertFalse(lab.evaluate(result)["checks"]["context_is_explicit"])

    def test_lab_04_accepts_results_from_other_processes(self) -> None:
        lab = load_lab("04_rag_minimal.py")
        for seed in ("0", "1"):
            output = subprocess.check_output(
                [sys.executable, "-B", lab.__file__],
                env={**os.environ, "PYTHONHASHSEED": seed},
            )
            with self.subTest(seed=seed):
                self.assertTrue(lab.evaluate(json.loads(output)["result"])["passed"])

    def test_lab_05_returns_two_case_eval_report(self) -> None:
        result = load_lab("05_agent_evals.py").run_experiment()
        self.assertEqual(result["test_cases_evaluated"], 2)
        self.assertEqual(len(result["details"]), 2)
        self.assertGreaterEqual(result["average_relevance"], 0.8)


if __name__ == "__main__":
    unittest.main()
