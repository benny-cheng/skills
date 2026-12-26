import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from _load import ROOT, load

check_spec = load("skills/formulation/scripts/check_spec.py")

STORIES = """# spec: parking

## Document Overview

**最後更新**：2026-10-02

## User Stories

### 使用者故事 1 - 訪客出場計費 (Priority: P1)

**slug**：`visitor-billing`

身為訪客，我想在出場前知道要付多少

**驗收情境**：

1. **AC-1.1** **Given** 訪客車 10:00 入場，**When** 10:29 出場，**Then** 收 0 元（驗 FR-1）

**功能需求（FR）**：

- **FR-1**: 當訪客車出場時，系統 MUST 依停留時長計費

#### Question

- Q-1：跨午夜怎麼算
  - **影響**：寫不出跨日的 AC
  - **該問誰**：場長
"""

# 2026-11-29 起 spec.md 不追溯：沒有來源標記；Q 編號只當還沒答的題的標題，答掉就刪
# 2026-12-23 起沒有 `### 原文` 與狀態欄；2026-12-26 起 spec 不產詞彙，沒有 `## Domain Concepts`
TAIL = """
## Open Questions

（無）——還沒答的洞都屬於某則 story，寫在它的 `#### Question`
"""

GOOD = STORIES + TAIL

# 11-18 以前的兩檔佈局：問答與原文在旁邊的 discovery.md
LEGACY_DISCOVERY = """# discovery: parking

## Document Overview

**狀態**：已收斂
""" + TAIL


def run(root: Path) -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = check_spec.check(root)
    return code, buf.getvalue()


def write_spec(root: Path, text: str) -> None:
    d = root / "specs" / "ongoing" / "2026-10-02-parking"
    d.mkdir(parents=True)
    (d / "spec.md").write_text(text, encoding="utf-8")


class NoTraceability(unittest.TestCase):
    """2026-11-29 起 spec.md 是給人讀的完整規格：不出現 Q 編號與來源標記。
    舊習慣一寫回去，讀的人又得在規則行尾跳過一串索引——所以機械地擋。"""

    def test_clean_spec_has_no_traces(self):
        self.assertEqual(check_spec.traces_in_spec(GOOD), [])

    def test_q_number_is_reported(self):
        text = GOOD.replace("（驗 FR-1）\n", "（驗 FR-1）見 Q-1\n")
        self.assertEqual(check_spec.traces_in_spec(text), ["1. **AC-1.1** **Given** 訪客車 10:00 入場，**When** 10:29 出場，**Then** 收 0 元（驗 FR-1）見 Q-1"])

    def test_q_item_of_an_open_question_is_allowed(self):
        # 還沒答的題在 `#### Question` 底下寫成 `- Q-<n>：…`；答掉、寫成 FR／AC 就刪掉那一項
        self.assertIn("- Q-1：跨午夜怎麼算", GOOD)
        self.assertEqual(check_spec.traces_in_spec(GOOD), [])

    def test_inference_marker_is_reported(self):
        text = GOOD.replace("我想在出場前知道要付多少", "我想在出場前知道要付多少 ← 推論")
        self.assertEqual(len(check_spec.traces_in_spec(text)), 1)

    def test_leftover_verbatim_section_is_no_longer_exempt(self):
        # 2026-12-23 起 spec.md 沒有 `### 原文`；舊檔留著的那一節不再是例外，裡面的 ← 照樣要報
        text = GOOD.replace("## User Stories", "### 原文\n\n§3 前 30 分鐘免費 ← 場長說的\n\n## User Stories")
        self.assertEqual(check_spec.traces_in_spec(text), ["§3 前 30 分鐘免費 ← 場長說的"])


class AixbddStoryLayout(unittest.TestCase):
    """2026-12-26 起 story 照 aixbdd 排版：`### 使用者故事 n - 標題 (Priority: Pn)`、下一行 `**slug**`，
    驗收情境是一行的編號清單，FR 是 `- **FR-n**:`。slug 仍是 `.feature` 檔名、`AC-n.m`／`FR-n` 仍對
    `@example-`／`@rule-`——解析器漏收任何一樣，那則 story 會安靜地掉出覆蓋比對。"""

    def test_slug_comes_from_the_slug_line(self):
        self.assertEqual(check_spec.stories_in_spec(GOOD), {"visitor-billing": {"1"}})

    def test_numbered_ac_and_dash_fr_are_parsed(self):
        self.assertEqual(check_spec.frs_in_spec(GOOD), {"1": {"1.1"}})

    def test_old_us_heading_is_malformed(self):
        old = GOOD.replace("### 使用者故事 1 - 訪客出場計費 (Priority: P1)", "### US-1 · visitor-billing")
        self.assertEqual(check_spec.malformed_story_headings(old), ["### US-1 · visitor-billing"])

    def test_heading_without_slug_line_is_malformed(self):
        no_slug = GOOD.replace("**slug**：`visitor-billing`\n", "")
        self.assertEqual(check_spec.malformed_story_headings(no_slug),
                         ["### 使用者故事 1 - 訪客出場計費 (Priority: P1)（缺 `**slug**` 那一行）"])

    def test_heading_without_priority_is_malformed(self):
        no_prio = GOOD.replace(" (Priority: P1)", "")
        self.assertEqual(check_spec.malformed_story_headings(no_prio), ["### 使用者故事 1 - 訪客出場計費"])

    def test_unknown_priority_is_allowed(self):
        unknown = GOOD.replace("(Priority: P1)", "(Priority: 意圖檔沒說)")
        self.assertEqual(check_spec.malformed_story_headings(unknown), [])


class AcBeforeFr(unittest.TestCase):
    """2026-11-29 起 story 底下先列 AC（需求方讀得懂的驗收情境），再列 FR。AC 不再巢狀在 FR 底下，
    所以靠行尾「（驗 FR-n）」知道它屬於哪條規則——覆蓋比對與 `@example-` tag 都靠這個對應。"""

    def test_ac_maps_to_the_fr_it_names(self):
        self.assertEqual(check_spec.frs_in_spec(GOOD), {"1": {"1.1"}})

    def test_ac_without_fr_marker_is_reported(self):
        text = GOOD.replace("（驗 FR-1）", "")
        self.assertEqual(check_spec.unanchored_acs(text), ["1.1"])

    def test_ac_marker_naming_another_fr_fails_check(self):
        # AC-1.1 說它驗 FR-2：編號與標記打架，`@example-1.1` 會對到錯的規則
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD.replace("（驗 FR-1）", "（驗 FR-2）"))

            code, out = run(root)

            self.assertEqual(code, 1, out)
            self.assertIn("AC-1.1", out)

    def test_ac_without_marker_fails_check(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD.replace("（驗 FR-1）", ""))

            code, out = run(root)

            self.assertEqual(code, 1, out)
            self.assertIn("驗 FR", out)


class CheckReadsSpec(unittest.TestCase):
    def test_good_spec_passes_in_spec_only_mode(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)

            code, out = run(root)

            self.assertEqual(code, 0, out)
            self.assertIn("全部通過", out)

    def test_spec_without_verbatim_section_passes(self):
        # 需求方的意圖住在 intent.md；spec.md 不再照抄原文，少了那一節不是錯
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)

            code, out = run(root)

            self.assertEqual(code, 0, out)
            self.assertNotIn("原文", out)

    def test_trace_in_spec_fails_check(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD.replace("（驗 FR-1）\n", "（驗 FR-1） ← Q-1\n"))

            code, out = run(root)

            self.assertEqual(code, 1)
            self.assertIn("Q-1", out)

    def test_spec_without_rules_points_at_bdd_spec(self):
        fresh = GOOD.replace(
            "1. **AC-1.1** **Given** 訪客車 10:00 入場，**When** 10:29 出場，**Then** 收 0 元（驗 FR-1）\n\n"
            "**功能需求（FR）**：\n\n"
            "- **FR-1**: 當訪客車出場時，系統 MUST 依停留時長計費\n", "（空）\n")
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, fresh)

            code, out = run(root)

            self.assertEqual(code, 1)
            self.assertIn("spec", out)
            self.assertNotIn("先跑 bdd-capture", out)

    def test_shipped_example_spec_passes_spec_only_checks(self):
        example = (ROOT / "skills" / "spec" / "examples" / "minimal-spec.md").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, example)

            code, out = run(root)

            self.assertEqual(code, 0, out)

    def test_spec_only_dir_exits_1(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "specs" / "ongoing" / "x").mkdir(parents=True)
            (root / "specs" / "ongoing" / "x" / "design.md").write_text("# old", encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 1)
            self.assertIn("沒有 spec.md", out)
            self.assertIn("intent.md", out)
            self.assertNotIn("discovery", out)

    def test_old_layout_prd_beside_spec_exits_1_and_names_git_mv(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            (root / "specs" / "ongoing" / "2026-10-02-parking" / "prd.md").write_text(GOOD, encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 1)
            self.assertIn("舊版佈局", out)
            self.assertIn("先 `git mv spec.md design.md`，再 `git mv prd.md spec.md`", out)

    def test_prd_only_dir_names_single_git_mv(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "specs" / "ongoing" / "2026-10-02-parking").mkdir(parents=True)
            (root / "specs" / "ongoing" / "2026-10-02-parking" / "prd.md").write_text(GOOD, encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 1)
            self.assertIn("舊版佈局", out)
            self.assertIn("`git mv prd.md spec.md`", out)
            self.assertNotIn("design.md", out)

    def test_root_domain_model_exits_1_and_names_git_mv(self):
        # 2026-11-15 起聚合的現況住 docs/DOMAIN-MODEL.md，specs/ 根層不再放它
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            (root / "specs" / "domain-model.md").write_text("# Domain Model", encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 1)
            self.assertIn("git mv specs/domain-model.md docs/DOMAIN-MODEL.md", out)

    def test_flat_layout_exits_1_and_names_git_mv(self):
        # 2026-11-15 以前 feature 直接放在 specs/ 底下；新佈局在 specs/ongoing/
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "specs" / "2026-10-02-parking").mkdir(parents=True)
            (root / "specs" / "2026-10-02-parking" / "spec.md").write_text(GOOD, encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 1)
            self.assertIn("git mv", out)
            self.assertIn("specs/ongoing/2026-10-02-parking", out)

    def test_sleeping_features_are_not_checked_as_in_flight(self):
        # 做完的 feature 搬到 specs/sleeping/；它不算進行中，也不是舊佈局
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            (root / "specs" / "sleeping" / "old").mkdir(parents=True)
            (root / "specs" / "sleeping" / "old" / "spec.md").write_text("# broken", encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 0, out)

    def test_all_features_archived_exits_0(self):
        # 全部 feature 都歸檔是正常狀態，不是「還沒開始」
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "specs" / "sleeping" / "2026-10-02-parking").mkdir(parents=True)
            (root / "specs" / "sleeping" / "2026-10-02-parking" / "spec.md").write_text(GOOD, encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 0, out)
            self.assertIn("沒有進行中的 feature", out)
            self.assertNotIn("先跑 discovery", out)

    def test_spec_without_domain_concepts_passes(self):
        # 2026-12-26 起 spec 不產詞彙：詞彙只住專案自己維護的 docs/CONTEXT.md，
        # 缺 `## Domain Concepts` 不是漏寫，擋下它會逼 spec 寫出一節沒人讀的東西
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)

            code, out = run(root)

            self.assertEqual(code, 0, out)

    def test_spec_without_rules_points_at_spec(self):
        # 只有 story、還沒有 FR 的 spec.md：spec 寫到一半，下一步是 spec 寫規則
        fresh = GOOD.replace(
            "1. **AC-1.1** **Given** 訪客車 10:00 入場，**When** 10:29 出場，**Then** 收 0 元（驗 FR-1）\n\n"
            "**功能需求（FR）**：\n\n"
            "- **FR-1**: 當訪客車出場時，系統 MUST 依停留時長計費\n", "")
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, fresh)

            code, out = run(root)

            self.assertEqual(code, 1, out)
            self.assertIn("先跑 spec", out)
            self.assertNotIn("佈局", out)

    def test_legacy_two_file_layout_exits_1_with_merge_hint(self):
        # 11-18 以前問答住 discovery.md；不擋下來，spec.md 會因為沒有問答表而報一串假的懸空引用
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, STORIES)
            (root / "specs" / "ongoing" / "2026-10-02-parking" / "discovery.md").write_text(
                LEGACY_DISCOVERY, encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 1)
            self.assertIn("discovery.md", out)
            self.assertIn("spec.md", out)
            self.assertIn("intent.md", out)

    def test_discovery_only_dir_is_legacy(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "specs" / "ongoing" / "x").mkdir(parents=True)
            (root / "specs" / "ongoing" / "x" / "discovery.md").write_text(LEGACY_DISCOVERY, encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 1, out)
            self.assertIn("discovery.md", out)
            self.assertIn("intent.md", out)

    def test_interview_log_beside_spec_is_not_legacy(self):
        # 2026-12-23 以前的 interview-log.md 留在旁邊不擋：spec.md 自己合格就過
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            (root / "specs" / "ongoing" / "2026-10-02-parking" / "interview-log.md").write_text(
                "# interview-log：parking\n\n## 問答\n", encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 0, out)
            self.assertNotIn("佈局", out)

    def test_single_file_spec_with_open_questions_is_not_legacy(self):
        # 11-13 的退件訊息把這個形狀當成舊佈局；11-18 起它就是新佈局
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)

            code, out = run(root)

            self.assertEqual(code, 0, out)
            self.assertNotIn("佈局", out)


JOURNEY = """Feature: 訪客出場

  Rule: 前 30 分鐘免費

    @covers-1.1
    Example: 訪客停一下就走
      Given 訪客停了 29 分鐘
      When 訪客開到出口
      Then 不用付錢
"""


def write_journey(root: Path, name: str, text: str) -> None:
    d = root / "specs" / "ongoing" / "2026-10-02-parking" / "acceptance"
    d.mkdir(parents=True, exist_ok=True)
    (d / name).write_text(text, encoding="utf-8")


class AcceptanceJourneys(unittest.TestCase):
    """Journeys are not executed, so @covers- is the only thing tying them to
    spec.md. A journey citing an AC that does not exist is exactly the drift
    the unexecuted layer invites: an outcome nobody agreed to."""

    def test_journey_citing_known_ac_passes(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            write_journey(root, "訪客出場.feature", JOURNEY)

            code, out = run(root)

            self.assertEqual(code, 0, out)

    def test_journey_citing_unknown_ac_fails(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            write_journey(root, "訪客出場.feature", JOURNEY.replace("@covers-1.1", "@covers-9.9"))

            code, out = run(root)

            self.assertEqual(code, 1, out)
            self.assertIn("@covers-9.9", out)
            self.assertIn("訪客出場.feature", out)

    def test_example_without_covers_fails(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            write_journey(root, "訪客出場.feature", JOURNEY.replace("    @covers-1.1\n", ""))

            code, out = run(root)

            self.assertEqual(code, 1, out)
            self.assertIn("訪客停一下就走", out)

    def test_no_acceptance_dir_is_silent(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)

            code, out = run(root)

            self.assertEqual(code, 0, out)
            self.assertNotIn("acceptance", out)

    def test_feature_level_covers_do_not_anchor_examples(self):
        text = "@covers-1.1\nFeature: x\n  Example: y\n    Then z\n"
        self.assertEqual(check_spec.journey_covers(text), ({"1.1"}, ["y"]))

    def test_multiple_covers_on_one_line(self):
        text = "Feature: x\n  @covers-1.1 @covers-1.2\n  Example: y\n"
        self.assertEqual(check_spec.journey_covers(text), ({"1.1", "1.2"}, []))

    def test_malformed_covers_reported_as_unknown(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            write_journey(root, "訪客出場.feature", JOURNEY.replace("@covers-1.1", "@covers-1"))

            code, out = run(root)

            self.assertEqual(code, 1, out)
            self.assertIn("@covers-1", out)

    def test_journey_without_recognisable_example_fails(self):
        # zh-TW keywords parse as nothing to journey_covers: no covers, no bare
        # Examples — check 17 would otherwise pass a journey it never read.
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            write_journey(root, "訪客出場.feature", "# language: zh-TW\n功能: x\n  場景: 沒標\n")

            code, out = run(root)

            self.assertEqual(code, 1, out)
            self.assertIn("訪客出場.feature", out)

    def test_scenario_template_counts_as_example(self):
        self.assertEqual(check_spec.journey_covers("Feature: x\n  Scenario Template: y\n"),
                         (set(), ["y"]))

    def test_shipped_journey_example_passes(self):
        skills = ROOT / "skills"
        spec = (skills / "spec" / "examples" / "minimal-spec.md").read_text(encoding="utf-8")
        journey = (skills / "spec-by-example" / "examples" / "借書看到期日.feature").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, spec)
            write_journey(root, "借書看到期日.feature", journey)

            code, out = run(root)

            self.assertEqual(code, 0, out)
            self.assertNotIn("acceptance", out)


class FindFeatures(unittest.TestCase):
    """Journeys are written before any features/ dir exists. The rglob
    fallback must not mistake specs/ongoing/<dir>/acceptance/ for the runner's
    feature directory, or every journey is reported as an orphan."""

    def test_acceptance_only_returns_none(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_journey(root, "a.feature", JOURNEY)

            self.assertIsNone(check_spec.find_features(root))

    def test_rglob_still_finds_features_outside_specs(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_journey(root, "b.feature", JOURNEY)
            (root / "app" / "features").mkdir(parents=True)
            (root / "app" / "features" / "a.feature").write_text("Feature: a\n", encoding="utf-8")

            self.assertEqual(check_spec.find_features(root), root / "app" / "features")

    def test_acceptance_not_listed_as_orphan_when_features_dir_exists(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            (root / "features").mkdir()
            (root / "features" / "version.feature").write_text("Feature: v\n", encoding="utf-8")
            write_journey(root, "訪客出場.feature", JOURNEY)

            code, out = run(root)

            self.assertEqual(code, 0, out)
            orphan_lines = [l for l in out.splitlines() if "沒有對應 story" in l]
            self.assertTrue(orphan_lines)
            self.assertNotIn("訪客出場", orphan_lines[0])



class StoriesNotYetFormulated(unittest.TestCase):
    """A features/ dir that holds only unrelated files (the walking skeleton's
    version.feature) means FORMULATION has not run for these stories yet —
    that is a notice, not a coverage failure. Missing examples are only a
    problem once the story's own .feature exists."""

    def test_missing_feature_file_is_a_notice_not_a_problem(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            (root / "features").mkdir()
            (root / "features" / "version.feature").write_text("Feature: v\n", encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 0, out)
            self.assertIn("還沒有 .feature", out)
            self.assertIn("visitor-billing", out)

    def test_existing_feature_file_missing_examples_is_still_a_problem(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_spec(root, GOOD)
            (root / "features").mkdir()
            (root / "features" / "visitor-billing.feature").write_text(
                "@ready @query\nFeature: x\n", encoding="utf-8")

            code, out = run(root)

            self.assertEqual(code, 1)
            self.assertIn("漏了", out)


# 2026-12-26 起改一個已交付的 feature 寫 delta：spec.md 只列有變的 FR／AC，各帶（新增）（修改）（刪除），
# 現況在 docs/specs/<feature>/spec.md。覆蓋比對的期望要拿「現況 − 刪除 + 新增」去比 .feature——
# 只看 delta，沒變的 AC 會被報成「指向不存在的例子」；只看現況，新增的 AC 永遠不會被要求寫場景。
BASE = GOOD.replace("**最後更新**：2026-10-02", "**最後更新**：2026-10-02\n**版本**：V1")

DELTA = """# spec: parking

## Document Overview

**最後更新**：2027-01-05
**基於**：V1（2026-10-02-parking）

## Problem Statement

夜間停車要另外計費。

## Current Behavior

使用者故事 1 的 FR-1 只依停留時長計費，不分日夜。

## User Stories

### 使用者故事 1 - 訪客出場計費 (Priority: P1)

**slug**：`visitor-billing`

身為訪客，我想在出場前知道要付多少

**驗收情境**：

1. **AC-1.2**（新增） **Given** 訪客車 22:00 入場，**When** 23:00 出場，**Then** 收夜間費 50 元（驗 FR-1）

**功能需求（FR）**：

- **FR-1**（修改）: 當訪客車出場時，系統 MUST 依停留時長計費，22:00 後另收夜間費
  - 原本：當訪客車出場時，系統 MUST 依停留時長計費

#### Question

（空）——這則 story 沒有還沒答的題
""" + TAIL


def write_base(root: Path, text: str = BASE) -> None:
    d = root / "docs" / "specs" / "parking"
    d.mkdir(parents=True)
    (d / "spec.md").write_text(text, encoding="utf-8")


def write_feature(root: Path, examples: list[str]) -> None:
    body = "".join(
        f"    @rule-1 @example-{e}\n    Example: 例 {e}\n      Given g\n      When w\n      Then t\n"
        for e in examples)
    (root / "features").mkdir(exist_ok=True)
    (root / "features" / "visitor-billing.feature").write_text(
        "@ready @command\nFeature: 訪客出場計費\n\n  Rule: 依停留時長計費\n\n" + body, encoding="utf-8")


class DeltaSpec(unittest.TestCase):
    def check(self, delta: str, examples: list[str] | None, base: str | None = BASE) -> tuple[int, str]:
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        root = Path(d.name)
        write_spec(root, delta)
        if base is not None:
            write_base(root, base)
        if examples is not None:
            write_feature(root, examples)
        return run(root)

    def test_feature_matching_merged_set_passes(self):
        # 現況的 AC-1.1 沒變、不在 delta 裡；新增的 AC-1.2 有場景——兩條都在才算對
        code, out = self.check(DELTA, ["1.1", "1.2"])
        self.assertEqual(code, 0, out)

    def test_new_ac_without_scenario_is_missing(self):
        code, out = self.check(DELTA, ["1.1"])
        self.assertEqual(code, 1, out)
        self.assertIn("漏了", out)

    def test_deleted_ac_still_in_feature_is_invented(self):
        delta = DELTA.replace("1. **AC-1.2**（新增）", "1. **AC-1.1**（刪除）")
        code, out = self.check(delta, ["1.1"])
        self.assertEqual(code, 1, out)
        self.assertIn("不存在的例子", out)

    def test_missing_base_is_reported(self):
        code, out = self.check(DELTA, None, base=None)
        self.assertEqual(code, 1, out)
        self.assertIn("docs/specs/parking/spec.md", out)

    def test_unmarked_item_is_reported(self):
        delta = DELTA.replace("- **FR-1**（修改）:", "- **FR-1**:")
        code, out = self.check(delta, None)
        self.assertEqual(code, 1, out)
        self.assertIn("沒有變動標記", out)
        self.assertIn("FR-1", out)

    def test_added_id_that_already_exists_is_reported(self):
        delta = DELTA.replace("1. **AC-1.2**（新增）", "1. **AC-1.1**（新增）")
        code, out = self.check(delta, None)
        self.assertEqual(code, 1, out)
        self.assertIn("AC-1.1", out)
        self.assertIn("現況已經有", out)

    def test_modified_id_missing_from_base_is_reported(self):
        delta = DELTA.replace("- **FR-1**（修改）:", "- **FR-1**（修改）:").replace(
            "（驗 FR-1）\n\n**功能需求", "（驗 FR-9）\n\n**功能需求").replace(
            "**AC-1.2**（新增）", "**AC-9.1**（新增）").replace("- **FR-1**（修改）", "- **FR-9**（修改）")
        code, out = self.check(delta, None)
        self.assertEqual(code, 1, out)
        self.assertIn("FR-9", out)
        self.assertIn("現況沒有", out)

    def test_new_fr_without_ac_is_barren(self):
        delta = DELTA.replace("  - 原本：當訪客車出場時，系統 MUST 依停留時長計費\n",
                              "  - 原本：當訪客車出場時，系統 MUST 依停留時長計費\n- **FR-2**（新增）: 系統 MUST 開收據\n")
        code, out = self.check(delta, None)
        self.assertEqual(code, 1, out)
        self.assertIn("FR-2", out)

    def test_base_version_moved_on_is_reported(self):
        # 別的變動先歸檔了：現況已是 V2，這份 delta 是在 V1 上寫的，套上去會蓋掉別人的交付
        code, out = self.check(DELTA, None, base=BASE.replace("**版本**：V1", "**版本**：V2"))
        self.assertEqual(code, 1, out)
        self.assertIn("V2", out)

    def test_base_without_version_counts_as_v1(self):
        code, out = self.check(DELTA, None, base=GOOD)
        self.assertEqual(code, 0, out)


    def test_shipped_delta_example_passes_against_minimal_spec(self):
        # 兩份範例要對得上：delta-spec.md 基於的 V1 就是 minimal-spec.md
        examples = ROOT / "skills" / "spec" / "examples"
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        root = Path(d.name)
        spec_dir = root / "specs" / "ongoing" / "2027-01-05-library"
        spec_dir.mkdir(parents=True)
        (spec_dir / "spec.md").write_text((examples / "delta-spec.md").read_text(encoding="utf-8"), encoding="utf-8")
        base_dir = root / "docs" / "specs" / "library"
        base_dir.mkdir(parents=True)
        (base_dir / "spec.md").write_text((examples / "minimal-spec.md").read_text(encoding="utf-8"), encoding="utf-8")

        code, out = run(root)

        self.assertEqual(code, 0, out)


if __name__ == "__main__":
    unittest.main()
