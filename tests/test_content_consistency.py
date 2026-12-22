"""Keep titles, bilingual structure and worked examples consistent with each other."""
from __future__ import annotations

import datetime as dt
import json
import math
import re
import unittest
from pathlib import Path

from tests.test_labs import load_lab

ROOT = Path(__file__).resolve().parents[1]
BOOK_PATHS = sorted(
    path.relative_to(ROOT)
    for pattern in ("[01][0-9]_*/*.md", "appendices/*.md", "labs/*.md")
    for path in ROOT.glob(pattern)
)
FENCE = re.compile(r"(?ms)^[ >]*```.*?^[ >]*```")


def read(relative: str | Path) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def structure(text: str) -> dict[str, object]:
    prose = FENCE.sub("", text)
    return {
        "headings": [len(level) for level in re.findall(r"(?m)^(#{1,6}) ", prose)],
        "fences": len(FENCE.findall(text)),
        "table_rows": len(re.findall(r"(?m)^[ >]*\|", prose)),
        "images": prose.count("!["),
    }


def title_mismatches(summary: str, base: Path) -> list[str]:
    mismatches = []
    for title, link in re.findall(r"(?m)^\s*\* \[(.*?)\]\((\S+?\.md)\)", summary):
        heading = re.search(r"(?m)^#{1,3} (.+)$", (base / link).read_text(encoding="utf-8"))
        if heading is None or heading.group(1).strip() != title:
            mismatches.append(f"{link}: {title}")
    return mismatches


class TitleAndStructureTests(unittest.TestCase):
    def test_table_of_contents_matches_page_titles(self) -> None:
        for edition in ("", "en"):
            with self.subTest(edition=edition or "zh"):
                base = ROOT / edition
                summary = (base / "SUMMARY.md").read_text(encoding="utf-8")
                self.assertGreater(len(re.findall(r"\.md\)", summary)), 90)
                self.assertEqual(title_mismatches(summary, base), [])

    def test_title_check_can_fail(self) -> None:
        summary = read("SUMMARY.md").replace("[6.1 ", "[6.1 旧标题 ", 1)
        self.assertEqual(len(title_mismatches(summary, ROOT)), 1)

    def test_chinese_and_english_pages_share_one_structure(self) -> None:
        self.assertGreater(len(BOOK_PATHS), 100)
        for path in BOOK_PATHS:
            with self.subTest(path=str(path)):
                self.assertEqual(structure(read(path)), structure(read(Path("en") / path)))


class WorkedExampleTests(unittest.TestCase):
    def assert_in_both(self, path: str, chinese: str, english: str) -> None:
        self.assertIn(chinese, read(path))
        self.assertIn(english, read(Path("en") / path))

    def test_attention_weights_follow_from_the_scores(self) -> None:
        for edition in ("", "en"):
            text = read(Path(edition) / "06_llm/6.3_transformer_attention.md")
            rows = re.findall(r"(?m)^\|[^|]+\|[^|]+\| (\d+) \| (\d+)% \|$", text)
            self.assertEqual(len(rows), 4)
            powers = [math.exp(int(score)) for score, _ in rows]
            weights = [round(100 * power / sum(powers)) for power in powers]
            self.assertEqual(weights, [int(weight) for _, weight in rows])

    def test_model_memory_estimates(self) -> None:
        # Llama 3 70B: 80 layers, 8 key/value heads of 128 numbers each, 2 bytes per number.
        per_token = 80 * 8 * 128 * 2 * 2
        self.assertEqual(round(per_token / 1e6, 2), 0.33)
        self.assertEqual(round(per_token * 8000 / 1e9, 1), 2.6)
        self.assertEqual(round(per_token * 8000 * 50 / 1e9, -1), 130)
        for edition in ("", "en"):
            text = read(Path(edition) / "06_llm/6.6_deployment.md")
            for figure in ("140 GB", "70 GB", "35 GB", "0.33 MB", "2.6 GB", "130 GB"):
                self.assertIn(figure, text)

    def test_spam_filter_metrics(self) -> None:
        caught, blocked, spam, total = 6, 8, 10, 100
        ham_kept = total - spam - (blocked - caught)
        figures = (100 * (caught + ham_kept) // total, 100 * caught // blocked, 100 * caught // spam)
        self.assertEqual(figures, (94, 75, 60))
        for edition in ("", "en"):
            text = read(Path(edition) / "04_machine_learning/4.2_supervised.md")
            for figure in figures:
                self.assertIn(f"{figure}%", text)

    def test_gradient_descent_and_backpropagation_steps(self) -> None:
        weight, trace = 0.0, []
        for _ in range(3):
            trace.append((round(weight, 2), round((weight - 3) ** 2, 2)))
            weight -= 0.1 * 2 * (weight - 3)
        self.assertEqual(trace, [(0.0, 9.0), (0.6, 5.76), (1.08, 3.69)])
        w1, w2 = 2 - 0.01 * 6, 3 - 0.01 * 4
        self.assertEqual(round((w1 * w2 - 5) ** 2, 2), 0.55)
        for edition in ("", "en"):
            text = read(Path(edition) / "05_deep_learning/5.5_math_intuition.md")
            for figure in ("5.76", "3.69", "1.94", "2.96", "0.55"):
                self.assertIn(figure, text)

    def test_shipping_window_counts_working_days(self) -> None:
        def after(days: int) -> int:
            day = dt.date(2026, 1, 15)
            while days:
                day += dt.timedelta(days=1)
                days -= day.weekday() < 5
            return day.day

        self.assertEqual((after(7), after(10)), (26, 29))
        self.assert_in_both(
            "12_prompt_advanced/12.5_context_engineering.md", "1 月 26 日至 29 日", "January 26"
        )

    def test_json_example_passes_the_lab_check(self) -> None:
        verify = load_lab("02_structured_output.py").verify_json
        for edition in ("", "en"):
            text = read(Path(edition) / "12_prompt_advanced/12.2_structured_output.md")
            example = re.search(r"(?s)```json\n(.*?)```", text).group(1)
            self.assertEqual(set(json.loads(example)), {"person", "location", "time"})
            self.assertTrue(verify(example))

    def test_overfitting_numbers_match_the_lab(self) -> None:
        result = load_lab("03_dl_overfitting.py").run_experiment()
        self.assertEqual(result["best_epoch"], 1100)
        for edition in ("", "en"):
            text = read(Path(edition) / "05_deep_learning/5.2_techniques.md").replace(",", "")
            self.assertIn("1100", text)

    def test_sparse_peak_is_never_shown_as_dense(self) -> None:
        for edition in ("", "en"):
            text = read(Path(edition) / "16_ai_hardware_quantum/16.1_ai_chips.md")
            lines = [line for line in text.splitlines() if "1,979" in line]
            self.assertTrue(lines)
            for line in lines:
                self.assertRegex(line, r"稀疏|[Ss]pars")


class EvaluationLabTests(unittest.TestCase):
    def test_consistency_needs_two_outputs(self) -> None:
        evaluator = load_lab("05_agent_evals.py").AgentEvaluator()
        for runs in (0, 1):
            with self.assertRaises(ValueError):
                evaluator.consistency_eval(str, "query", runs=runs)

    def test_missing_context_fails_instead_of_crashing(self) -> None:
        module = load_lab("05_agent_evals.py")
        result = module.run_experiment()
        result["details"][0].pop("faithfulness")
        self.assertFalse(module.evaluate(result)["passed"])


if __name__ == "__main__":
    unittest.main()
