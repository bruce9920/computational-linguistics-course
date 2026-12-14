"""Day 21: assertion support is not the same as support by the given citation."""
import io
import runpy
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path


DOCS = Path(__file__).resolve().parents[1] / "docs"
LAB = DOCS / "assets" / "labs" / "evidence-checker.py"
D = runpy.run_path(str(LAB))
BUILD, CHECK, PARSE = D["build"], D["check"], D["parse"]
CORPUS = BUILD(D["NOTICES"])


class EvidenceChecker(unittest.TestCase):
    def test_fixed_examples_and_independent_references(self):
        out = [CHECK(CORPUS, *case)[0] for case in D["CASES"]]
        self.assertEqual(out[:5], [
            ("S", "S"), ("C", "U"), ("U", "U"), ("S", "U"), ("S", "缺失")])
        self.assertEqual(out[:10], D["GOLD"][:10])
        self.assertEqual(out[10:], [("R", "R"), ("R", "R")])
        self.assertEqual(D["GOLD"][10:], [("C", "C"), ("S", "S")])
        # A fresh record outside the stored cases must respond to evidence, not a lookup.
        new = BUILD([("X", ["总馆本周日须预约。"])])
        self.assertEqual(CHECK(new, "总馆本周日无需预约。", "X")[0], ("C", "C"))
        self.assertEqual(CHECK(CORPUS, "总馆本周日无需预约。", "A")[0], ("U", "U"))

    def test_trace_and_citation_identity(self):
        text = "少儿馆本周六全天闭馆。"
        for citation, expected in (("A", "U"), ("B", "S"), ("Z", "编号无效"),
                                   ("b", "编号无效"), (None, "缺失")):
            with self.subTest(citation=citation):
                pair, all_quotes, local = CHECK(CORPUS, text, citation)
                self.assertEqual(pair, ("S", expected))
                self.assertEqual(all_quotes, ["〔B〕" + text])
                if citation == "B":
                    self.assertEqual(all_quotes, local)
                else:
                    self.assertNotIn("〔B〕" + text, local)

    def test_time_aliases_polarity_and_boundaries(self):
        self.assertEqual(PARSE("总馆本周六下午五点闭馆。"),
                         (("总馆", "本周六", "闭馆时刻"), 1020))
        for time in ("17:00", "17：00", "下午五点"):
            self.assertEqual(CHECK(CORPUS, f"总馆本周六{time}闭馆", "A")[0], ("S", "S"))
        self.assertEqual(CHECK(CORPUS, "总馆本周六17:01闭馆", "A")[0], ("C", "C"))
        self.assertEqual(CHECK(CORPUS, "总馆本周六不延时。", "A")[0], ("S", "S"))
        self.assertEqual(CHECK(CORPUS, "总馆本周六延时。", "A")[0], ("C", "C"))
        for words in ("17:60闭馆", "24:00闭馆", "可能开放", "并非不延时",
                      "不晚于18:00闭馆", "不延时。总馆本周六开放", "仅儿童须预约"):
            with self.subTest(words=words):
                self.assertEqual(CHECK(CORPUS, "总馆本周六" + words, "A")[0], ("R", "R"))

    def test_abstention_and_missing_information_differ(self):
        self.assertEqual(CHECK(CORPUS, "总馆本周六无需预约。", "A")[0], ("U", "U"))
        self.assertEqual(CHECK(CORPUS, "总馆本周六并非无需预约。", "A")[0], ("R", "R"))
        # Documented failure: this checker cannot infer across different attributes.
        self.assertEqual(CHECK(CORPUS, "少儿馆本周六17:00闭馆。", "B")[0], ("U", "U"))
        for cases, gold in (([], []), (D["CASES"], [])):
            with self.assertRaises(ValueError):
                D["report"](CORPUS, cases, gold)
        output = io.StringIO()
        with redirect_stdout(output):
            D["report"](CORPUS, D["CASES"][-2:], D["GOLD"][-2:])
        self.assertIn("自动判完两项 0/2", output.getvalue())
        self.assertIn("未定义", output.getvalue())

    def test_conflicting_sources_do_not_resolve_by_order(self):
        extra = [("D", ["少儿馆本周六开放。"])]
        for rows in (D["NOTICES"] + extra, extra + D["NOTICES"]):
            corpus = BUILD(rows)
            for sid, expected in (("B", "S"), ("D", "C")):
                pair, quotes, local = CHECK(corpus, "少儿馆本周六全天闭馆。", sid)
                self.assertEqual(pair, ("R", expected))
                self.assertCountEqual(quotes, ["材料冲突", "〔B〕少儿馆本周六全天闭馆。",
                                                "〔D〕少儿馆本周六开放。"])
                self.assertEqual(len(local), 1)
                self.assertTrue(local[0].startswith(f"〔{sid}〕"))

    def test_malformed_sources_fail_explicitly(self):
        for entry in (("A", ["总馆本周日开放。"]), ("C", ["不延时。"]),
                      (" ", ["总馆本周六开放。"]), ("C", [])):
            with self.subTest(entry=entry), self.assertRaises(ValueError):
                BUILD(D["NOTICES"] + [entry])

    def test_printed_output_offline_and_editor_source(self):
        page = (DOCS / "evidence-checker.md").read_text(encoding="utf-8")
        self.assertEqual(page.splitlines().count("<!-- embed-lab -->"), 1)
        self.assertIn("(assets/labs/evidence-checker.py)", page)
        self.assertLess(len(LAB.read_text(encoding="utf-8").encode("utf-16-le")) // 2, 14500)
        output = subprocess.check_output([sys.executable, str(LAB)], encoding="utf-8", timeout=10)
        for fragment in ("全材料、引文： S U", "只看引文〔A〕： 未找到同字段证据",
                         "自动判完两项 10/12", "判完的样例中两项均与人工一致 10/10",
                         "全部样例中自动判完且两项均一致 10/12"):
            self.assertIn(fragment, output)


if __name__ == "__main__":
    unittest.main()
