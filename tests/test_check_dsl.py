import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from _load import load

check_dsl = load("skills/gherkin-and-dsl/scripts/check_dsl.py")

DSL = """# DSL

由 `formulation` 維護。

## Given 句型

| DSL 句型 | Gherkin 參數 | Data Table 參數 | 預設參數 | 實作語意 |
| --- | --- | --- | --- | --- |
| `系統中有以下借閱：` | 無 | 支援：`讀者證號`（必填，字串） | 無 | `怎麼做`：建立借閱。 |
| `讀者 "{讀者證號}" 名下有 {筆數} 筆逾期未還` | `讀者證號`：字串 | 不支援 | 無 | `怎麼做`：建立逾期借閱。 |

## When 句型

| DSL 句型 | Gherkin 參數 | Data Table 參數 | 預設參數 | 實作語意 |
| --- | --- | --- | --- | --- |
| `讀者 "{讀者證號}" 續借 "{書號}"` | `讀者證號`、`書號`：字串 | 不支援 | 無 | `怎麼做`：續借。 |

## Then 句型

| DSL 句型 | Gherkin 參數 | Data Table 參數 | 預設參數 | 實作語意 |
| --- | --- | --- | --- | --- |
| `操作成功` | 無 | 不支援 | 無 | `呈現結果`：成功。 |
| `操作失敗` | 無 | 不支援 | 無 | `呈現結果`：失敗。`不該發生`：狀態沒變。 |
| `到期日應為 "{日期}"` | `日期`：字串 | 不支援 | 無 | `權威狀態`：借閱的到期日。 |
"""

FEATURE = """@ready @command
Feature: 續借

  Background:
    Given 系統中有以下借閱：
      | 讀者證號 | 書號 |
      | R-001    | B-1  |

  Rule: 前置（狀態）- 名下有逾期時不能續借

    @rule-3 @example-3.1
    Example: 名下有逾期時續借失敗
      Given 讀者 "R-001" 名下有 1 筆逾期未還
      When 讀者 "R-001" 續借 "B-1"
      Then 操作失敗
      And 到期日應為 "2026-10-01"
"""


class Repo:
    def __init__(self, dsl=DSL, features=None):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        (root / "features").mkdir()
        if dsl is not None:
            (root / "features" / "dsl.md").write_text(dsl, encoding="utf-8")
        for name, text in (features if features is not None else {"renew.feature": FEATURE}).items():
            (root / "features" / name).write_text(text, encoding="utf-8")
        self.root = root

    def run(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = check_dsl.main([str(self.root)])
        self.tmp.cleanup()
        return code, out.getvalue()


class CheckDslTest(unittest.TestCase):
    def test_every_step_matching_exactly_one_row_passes(self):
        # 一支 step definition 對一列：每句都命中恰好一列，才能照列寫程式不必猜
        code, out = Repo().run()
        self.assertEqual(code, 0, out)

    def test_step_with_no_row_fails(self):
        # 沒有列的步驟，step definition 只能憑句子腦補它要驗什麼
        feature = FEATURE.replace('And 到期日應為 "2026-10-01"', 'And 讀者 "R-001" 收到通知')
        code, out = Repo(features={"renew.feature": feature}).run()
        self.assertEqual(code, 1)
        self.assertIn('讀者 "R-001" 收到通知', out)

    def test_and_inherits_the_keyword_before_it(self):
        # And 跟在 Then 後面就是 Then：拿 When 的列去配，會配到錯的實作語意
        feature = FEATURE.replace('And 到期日應為 "2026-10-01"', 'And 讀者 "R-001" 續借 "B-1"')
        code, out = Repo(features={"renew.feature": feature}).run()
        self.assertEqual(code, 1)
        self.assertIn("Then", out)

    def test_step_matching_two_rows_fails(self):
        # 兩列都配得上，同一句話就有兩種實作語意，誰對不知道
        dsl = DSL.replace(
            "| `操作成功` |",
            "| `到期日應為 \"{任何}\"` | 無 | 不支援 | 無 | 重複。 |\n| `操作成功` |",
        )
        code, out = Repo(dsl=dsl).run()
        self.assertEqual(code, 1)
        self.assertIn("2 列", out)

    def test_duplicate_phrase_fails(self):
        dsl = DSL.replace("| `操作成功` |", "| `操作失敗` | 無 | 不支援 | 無 | 又一次。 |\n| `操作成功` |")
        code, out = Repo(dsl=dsl).run()
        self.assertEqual(code, 1)
        self.assertIn("重複", out)

    def test_data_table_on_a_row_that_does_not_support_it_fails(self):
        feature = FEATURE.replace(
            '      Then 操作失敗\n',
            '      Then 操作失敗\n        | 欄 |\n        | 值 |\n',
        )
        code, out = Repo(features={"renew.feature": feature}).run()
        self.assertEqual(code, 1)
        self.assertIn("Data Table", out)

    def test_examples_table_is_not_a_step_data_table(self):
        # Scenario Outline 的 Examples 表屬於整個 Outline，不是最後一個步驟的 DataTable
        feature = FEATURE + """
    @rule-3 @example-3.2
    Scenario Outline: 不同讀者續借失敗
      When 讀者 "<讀者證號>" 續借 "B-1"
      Then 操作失敗

      Examples:
        | 讀者證號 |
        | R-002    |
"""
        code, out = Repo(features={"renew.feature": feature}).run()
        self.assertEqual(code, 0, out)

    def test_unused_row_is_reported_but_does_not_fail(self):
        dsl = DSL.replace("| `操作成功` |", "| `書被預約了` | 無 | 不支援 | 無 | 沒人用。 |\n| `操作成功` |")
        code, out = Repo(dsl=dsl).run()
        self.assertEqual(code, 0, out)
        self.assertIn("書被預約了", out)

    def test_missing_dsl_fails_loud(self):
        code, out = Repo(dsl=None).run()
        self.assertEqual(code, 1)
        self.assertIn("dsl.md", out)

    def test_no_feature_files_fails_loud(self):
        # 什麼都沒有時回「全部通過」會被相信
        code, out = Repo(features={}).run()
        self.assertEqual(code, 1)
        self.assertIn(".feature", out)


if __name__ == "__main__":
    unittest.main()
