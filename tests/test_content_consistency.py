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
TITLE_LINK = re.compile(r"(?m)^\s*\* \[(.*?)\]\((\S+?\.md)\)")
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
    for title, link in TITLE_LINK.findall(summary):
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
                self.assertEqual(len(TITLE_LINK.findall(summary)), summary.count(".md)"))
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
    def test_attention_head_counts_and_pairwise_scaling(self):
        for edition in ("", "en"):
            text = read(Path(edition) / "06_llm/6.3_transformer_attention.md")
            with self.subTest(edition=edition):
                llama = next(line for line in text.splitlines() if "Llama 3" in line and "128" in line)
                self.assertRegex(llama, r"8 个键值头|8 key.value heads")
                self.assertRegex(llama, r"32.*128")
                table = next(row for row in text.splitlines() if row.startswith("| 长度变为")
                             or row.startswith("| When the length doubles"))
                self.assertRegex(table, r"比较次数|pairwise comparisons")
                self.assertRegex(text, r"3 倍时.*比较次数|triples.*pairwise comparisons")

    def test_offloading_keeps_all_experts_available_without_reserving_all_memory(self):
        for edition in ("", "en"):
            for page in ("08_new_architectures/8.6_mla_moe_innovation.md",
                         "appendices/appendix_a_glossary.md"):
                text = read(Path(edition) / page)
                with self.subTest(edition=edition, page=page):
                    self.assertRegex(text, r"按需加载|on demand")
                    self.assertNotRegex(text, r"全部参数仍要|全部参数都要放在内存|all the parameters must stay in memory")

    def test_hardware_projections_name_the_compared_configurations(self):
        for edition in ("", "en"):
            text = read(Path(edition) / "16_ai_hardware_quantum/16.1_ai_chips.md")
            with self.subTest(edition=edition):
                self.assertIn("4,096", text)
                self.assertIn("32,768", text)
                self.assertEqual(4096 * 8, 32768)
                self.assertRegex(text, r"每卡|per GPU")

    def test_reasoning_example_includes_both_directions_of_change(self):
        for edition in ("", "en"):
            text = read(Path(edition) / "07_reasoning_models/7.2_how_reasoning_works.md")
            with self.subTest(edition=edition):
                self.assertRegex(text, r"GSM8K.*6\.5%.*14\.3%")
                self.assertRegex(text, r"AQuA.*25\.5%.*20\.6%")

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
        patterns = {
            "": (r"有 (\d+) 亿参数", r"([\d,]+) Token 的对话约占 ([\d.]+) GB。(\d+) 段.*?约占 (\d+) GB"),
            "en": (
                r"has (\d+) billion parameters",
                r"conversation of ([\d,]+) tokens takes about ([\d.]+) GB\. (\w+) .*?about (\d+) GB",
            ),
        }
        for edition, (size, conversation) in patterns.items():
            text = read(Path(edition) / "06_llm/6.6_deployment.md")
            billions = int(re.search(size, text).group(1)) / (1 if edition else 10)
            for bytes_per_parameter in (2, 1, 0.5):
                self.assertRegex(text, rf"\b{billions * bytes_per_parameter:g} GB")
            self.assertIn(f"{per_token / 1e6:.2f} MB", text)
            tokens, one, count, total = re.search(conversation, text).groups()
            one_size = per_token * int(tokens.replace(",", "")) / 1e9
            self.assertEqual(one, f"{one_size:.1f}")
            sessions = {"Fifty": 50}.get(count) or int(count)
            self.assertAlmostEqual(int(total), one_size * sessions, delta=2)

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
        for edition in ("", "en"):
            text = read(Path(edition) / "05_deep_learning/5.5_math_intuition.md")
            updates = re.findall(r"w = ([\d.]+) - 0\.1×\((-[\d.]+)\) = ([\d.]+) .*?([\d.]+) .*?(-[\d.]+)\n", text)
            self.assertEqual(len(updates), 2)
            for before, slope, after, loss, next_slope in updates:
                before, after = float(before), float(after)
                self.assertAlmostEqual(float(slope), 2 * (before - 3))
                self.assertAlmostEqual(after, before - 0.1 * float(slope))
                self.assertAlmostEqual(float(loss), (after - 3) ** 2, delta=0.005)
                self.assertAlmostEqual(float(next_slope), 2 * (after - 3))
            self.assertIn(f"{(0 - 1.1 * -6 - 3) ** 2:.2f}", text)
            slopes = [int(value) for value in re.findall(r"= \S*×\S+ += .*?= (\d+)\n", text)]
            self.assertEqual(slopes[-3:], [4, 6, 6])
            w1, w2 = 2 - 0.01 * slopes[-1], 3 - 0.01 * slopes[-3]
            for figure in (f"{w1:.2f}", f"{w2:.2f}", f"{(w1 * w2 - 5) ** 2:.2f}"):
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
            "12_prompt_advanced/12.5_context_engineering.md", "1 月 26 日至 29 日", "January 26 and January 29"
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
            labelled = re.findall(r"稀疏 1,979 TFLOPS|1,979 TFLOPS (?:sparse|with sparsity)", text)
            self.assertTrue(labelled)
            self.assertEqual(len(labelled), text.count("1,979"))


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
