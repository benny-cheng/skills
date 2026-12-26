# 參考來源

這個專案的 skill 與文件借鏡了哪些外部來源。分兩類：**方法論的原文**（`docs/` 轉述的對象）與
**其他 skill 專案**（個別 skill 參考的寫法）。

新增或改寫 skill、文件時用到新的來源，在這裡加一列——寫清楚是哪個 skill 或文件用了它、
取了什麼。只列真的讀過並用上的，不列「相關閱讀」。

## 方法論

| 來源 | 作者 | 用在哪 | 取了什麼 |
| --- | --- | --- | --- |
| [Behaviour-Driven Development](https://cucumber.io/docs/bdd/) | Cucumber | `docs/bdd.md` | Discovery／Formulation／Automation 三個實踐的定義 |
| [Introducing BDD](https://dannorth.net/introducing-bdd/) | Dan North | `docs/tdd.md` | BDD 怎麼從 TDD 長出來 |
| [Introducing Example Mapping](https://cucumber.io/blog/bdd/example-mapping-introduction/) | Matt Wynne | `docs/example-mapping.md`、`skills/example-mapping` | 四色卡、桌面即回饋、25 分鐘的框、例子要粗 |
| [Feature Mapping – a lightweight requirements discovery practice for agile teams](https://johnfergusonsmart.com/feature-mapping-a-lightweight-requirements-discovery-practice-for-agile-teams/) | John Ferguson Smart | `docs/feature-mapping.md` | 例子 → 步驟 → 結果的列、依規則分組、廣度優先、結果卡擋住提早設計畫面 |
| [Acceptance Criteria vs Scenarios](http://lizkeogh.com/2011/06/20/acceptance-criteria-vs-scenarios/) | Liz Keogh | `docs/example-mapping.md` | 規則與例子的差別 |
| [Canon TDD](https://newsletter.kentbeck.com/p/canon-tdd) | Kent Beck | `docs/tdd.md` | TDD 的標準流程 |
| [The Cycles of TDD](https://blog.cleancoder.com/uncle-bob/2014/12/17/TheCyclesOfTDD.html) | Robert C. Martin | `docs/tdd.md` | 三條定律與各層循環 |
| [Test Driven Development](https://martinfowler.com/bliki/TestDrivenDevelopment.html) | Martin Fowler | `docs/tdd.md` | TDD 的定義 |
| [Mocks Aren't Stubs](https://martinfowler.com/articles/mocksArentStubs.html) | Martin Fowler | `docs/tdd.md` | 兩個學派（classicist／mockist） |
| [Is TDD Dead?](https://martinfowler.com/articles/is-tdd-dead/) | Fowler、Beck、DHH | `docs/tdd.md` | 對 TDD 的批評與回應 |
| [Spec Kit](https://github.com/github/spec-kit)、[spec-driven.md](https://github.com/github/spec-kit/blob/main/spec-driven.md) | GitHub | `docs/sdd.md` | Spec-Driven Development 的流程與產物（spec／plan／tasks） |
| [Kiro Feature Specs](https://kiro.dev/docs/specs/feature-specs/) | AWS Kiro | `docs/sdd.md` | SDD 的另一種實作 |
| [Spec-driven development with Tessl](https://docs.tessl.io/use/spec-driven-development-with-tessl) | Tessl | `docs/sdd.md` | SDD 的另一種實作 |
| [Understanding SDD: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) | Birgitta Böckeler | `docs/sdd.md` | 三種工具的比較 |
| [EARS](https://alistairmavin.com/ears/) | Alistair Mavin | `docs/sdd.md` | 需求句型 |
| [The AI-native SDLC playbook](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction) | Anthropic | `skills/verify`、`skills/review`、`skills/ship`、`skills/implement` | 證據來自工具鏈（Give Claude a feedback loop）、用沒看過對話的 context 審（subagents、PR review）、修 bug 先寫的測試之後不准改、`intent.md` 這個名字與「人對每個需要判斷的決定負責」 |
| [sdd-in-action `specs/design.md`](https://github.com/huangjia2019/sdd-in-action/blob/master/book-code/specs/design.md) | huangjia2019（《規範驅動開發》第 5 章範例） | `skills/plan`（`references/tech-format.md`） | `## Implementation Decisions` 補的四項：模組職責表的「不負責」欄、ADR 式的選項與不選的理由、執行時的架構圖、NFR 落成具體處理方式（錯誤處理、安全、可運維）。它的錯誤處理表會自己定重試與降級，我們改成沒有 NFR 或 AC 要求的就進 `## 缺口` |
| [The Humanizing Work Guide to Splitting User Stories](https://www.humanizingwork.com/the-humanizing-work-guide-to-splitting-user-stories/) | Humanizing Work | `skills/story-splitting` | 九種切分模式與挑選切法的兩條規則 |

## 其他 skill 專案

| 專案 | 參考的 skill | 用在哪 | 取了什麼、改了什麼 |
| --- | --- | --- | --- |
| [Waterball-Software-Academy/aixbdd](https://github.com/Waterball-Software-Academy/aixbdd) | [`bdd`](https://github.com/Waterball-Software-Academy/aixbdd/tree/main/.agents/skills/bdd) | `skills/behavior-driven-development`、`skills/implement` | red／green／refactor 三個入口、一次一個 slice、最窄的重跑入口、規格有洞就回交；委派方式照它的 `implement`：模型不自動觸發 `bdd`，只委派 green 與 refactor，測試層先紅由呼叫者自己做。本專案沒有 `dsl.md`，上游改成 `.feature` 與 `spec.md` 的技術部分；它按層切的 Phase 3（先寫完所有步驟再寫產品碼）沒有採用，票仍是垂直切片 |
| 同上 | `spec-by-example` | `skills/spec-by-example` | 業務語意的驗收旅程、`# [need clarification]` 標記；2026-12-26 起照它讀 story 的驗收情境與邊界情況。不做它的 UI 雛形與前後端拆分 |
| 同上 | [`clarify`](https://github.com/Waterball-Software-Academy/aixbdd/tree/main/.agents/skills/clarify) | `skills/spec`（曾用於已移除的 `skills/discovery`） | 問答不寫規格：`specify` 寫 `spec.md`，遇到高影響缺口才去問，`clarify` 只回答案（本專案因此讓 `spec` 當 `spec.md` 唯一的寫入者，有洞就開一題交給 `discovery`）；`discovery` 的 `interview-log.md` 取自它的 `templates/clarify-log.md`——Session、逐題的提問／答案／補充／收斂結果、Confirmed Decisions、Remaining Open Items；每題先給判斷所需的上下文、一句問題、推薦答案與理由，依影響排序。它一輪最多五題的批次沒有採用，改成 interview-me 的一次一題。2026-12-23 `discovery` 與 `interview-log.md` 移除，discovery 改用原樣的 `interview-me`；留下的只有 `spec` 是 `spec.md` 唯一的寫入者 |
| 同上 | [`specify`](https://github.com/Waterball-Software-Academy/aixbdd/tree/main/.agents/skills/specify)（`templates/spec.template.md`） | `skills/spec`（`references/spec-format.md`） | 2026-11-29 的 `spec.md` 收斂：story 底下驗收情境排在 FR 前面、FR／NFR 歸在 story 底下、跨 story 的才進全域、待釐清就地寫在 story 裡；規格不帶問答與來源標記。`SC-001` 式的成功標準編號、`checklists/requirements.md` 與 `truth-delta.md` 也沒有採用。2026-12-26 再借兩樣：每則 story 的「獨立驗證方式」（寫成 `**獨立驗證**`，`## Scope` 同時拿掉）；技能寫法——SKILL.md 只寫 SOP，判準拆進 `rules/*.md`、每條附 Good／Bad（`skills/spec/rules/`）；同一天稍晚 story 改照它的範本排版（`使用者故事 n - 標題 (Priority: Pn)`、為何為此優先級、編號清單的驗收情境、`系統 MUST` 的 FR、邊界情況），只多留 `**slug**` 與 `AC-n.m`／`FR-n` |
| 同上 | [`truth-delta`](https://github.com/Waterball-Software-Academy/aixbdd/tree/main/.agents/skills/truth-delta) | `skills/spec`（`references/spec-format.md`〈Delta〉）、`skills/spec/scripts/check_spec.py` 第 20 項 | 逐條標動作（ADD／MODIFY／DELETE）並附原因：delta 的（新增）（修改）（刪除）與 `原本：`／`理由：`。不採用它獨立一份 `truth-delta.md` 與 NOOP 列——標記直接寫在 `spec.md` 的條目上 |
| 同上 | [`system-analysis`](https://github.com/Waterball-Software-Academy/aixbdd/tree/main/.agents/skills/system-analysis) | `skills/plan` | 曾取它的盤點系統介面與分析順序 Wave、把各介面交給負責的一步（需求方：「aixbdd 的 system-analysis 就等於 addyosmani 的 plan」）；2026-11-20 起盤點與 Wave 已丟掉，`plan` 改照 addyosmani 的 planning 流程。2026-11-29 起照它把 data 與 api 交給各自的一步（`data-models`、`api-and-interface-design`），但仍由 `plan` 在同一步裡委派、並排對照，衝突才看得見 |
| 同上 | [`data-plan`](https://github.com/Waterball-Software-Academy/aixbdd/tree/main/.agents/skills/data-plan) | `skills/data-models` | 資料模型用 DBML 寫；跟既有資料現況比，逐項標新增／修改／刪除／不變；高影響的修改與刪除（生命週期、唯一鍵、關聯方向、儲存方式）先停下確認。它直接改 `specs/truth/data/**` 與 `truth-delta` 的做法沒有採用：這裡只寫這次的 `contracts/database.dbml`，現況由 `ship` 在 feature 做完時併進 `docs/DATABASE-SCHEMA.md` |
| 同上 | [`gherkin-and-dsl`](https://github.com/Waterball-Software-Academy/aixbdd/tree/main/.agents/skills/gherkin-and-dsl) | `skills/gherkin-and-dsl`、`skills/formulation` | DSL 詞彙表與五欄（句型、Gherkin 參數、Data Table 參數、預設參數、實作語意）、每個步驟恰好命中一列的機械稽核、Then 不只看回應而要驗權威狀態與不該發生、何時停止抽象。實作語意改成只用業務語言（`formulation` 拿不到 `contracts/`）；分前後端介面與模組的目錄、模組層 `dsl.md` 沒有採用，整個專案一份 `features/dsl.md`；稽核腳本是本專案自己寫的 `check_dsl.py`，不是它的 `audit_feature_dsl_topology.py` |
| 同上 | [`dsl-refine`](https://github.com/Waterball-Software-Academy/aixbdd/tree/main/.agents/skills/dsl-refine) | `skills/gherkin-and-dsl`、`skills/formulation` | Rule 只驗一個能單獨失敗的面向、一個 Example 一個 Act。我們的 Rule 與 FR 一對一，不原子的 FR 交回 `spec` 拆，不在 `.feature` 裡拆；一個 When 維持 `SHOULD`，保留序列產生新行為的例外。它把驗收旅程拆成介面層規則、`truth-delta` 的做法沒有採用 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `incremental-implementation` | `skills/implement` | 一票一 commit、合併後重跑閘門 |
| 同上 | [`planning-and-task-breakdown`](https://github.com/addyosmani/agent-skills/blob/main/skills/planning-and-task-breakdown/SKILL.md) | `skills/plan`（取代已刪的 `skills/task-breakdown`） | 流程骨架：收集、依賴圖、垂直切片、寫任務、排序與 Checkpoint，再先給人看才寫檔；票的大小（XS–XL，XL 要拆）、驗證命令、檢查點；`plan.md` 的 `## Overview` 與風險的影響程度，高風險的票排前面。風險的 Mitigation 欄不採用（`plan-format.md` 不把解法寫死） |
| 同上 | [`spec-driven-development`](https://github.com/addyosmani/agent-skills/blob/main/skills/spec-driven-development/SKILL.md) | `skills/spec`（`references/tech-format.md`） | 一個 feature 一份自成一體的 spec；技術部分的 Tech Stack、Commands、Project Structure、Code Style、Boundaries 五節；delta spec 的想法——原 spec 描述現況、變動另開一份、交付後併回（`skills/spec`、`skills/ship`（原 `skills/archive`）；2026-12-26 起格式也照它：`**基於**：V<n>`、Current Behavior、只列差異、Success Criteria 的「不能變的」、交付後併回並加版本）。不採用它的 Phase 0 能力地圖、`spec.md` 放在專案根的做法。2026-12-26 `spec.md` 再借三級 Boundaries（Always／Ask first／Never）、Success Criteria 與 `## Open Questions`（`skills/spec`） |
| 同上 | [`using-agent-skills`](https://github.com/addyosmani/agent-skills/blob/main/skills/using-agent-skills/SKILL.md) | SDD 核心的七步（README〈SDD 核心〉） | 生命週期的順序（interview-me → spec → planning → implementation＋TDD → review → ship）與每一步該用哪支 skill；本專案把它收成七個入口，每個入口 DELEGATE 那幾支 |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | `openspec/changes/`、`openspec/specs/` 與 archive | `skills/ship`（原 `skills/archive`）、`specs/ongoing/` 與 `specs/sleeping/` | 進行中的變更與現況分開放，做完就把變更併進現況、移走變更目錄。改成：現況放專案自己的 `docs/`（只動 ai-bdd 區塊），交付的 `spec.md` 整份寫成 `docs/specs/<feature>/spec.md`（對應 `openspec/specs/`）；做完的目錄整個搬進 `specs/sleeping/`、不搬回來；要改就開新目錄寫只含差異的 delta（2026-12-26 起） |
| [sirius-cc-wu/sirius-skills](https://github.com/sirius-cc-wu/sirius-skills) | [`walkthrough-me`](https://github.com/sirius-cc-wu/sirius-skills/blob/main/skills/walkthrough-me/SKILL.md) | `create-skill-rules`（在 dotfiles，S15）與每個 skill 的 `## Verification` | 交回前逐項確認的 `- [ ]` 清單，同時驗產物與「不該發生的事沒有發生」 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | [`interview-me`](https://github.com/addyosmani/agent-skills/blob/main/skills/interview-me/SKILL.md) | `skills/interview-me`（2026-12-23 起原樣收錄，取代 `skills/discovery`） | 原樣保留，增補職責卡、使用時機、Skill Boundaries；意圖陳述的存檔位置從 `docs/intent/` 改成 `specs/ongoing/<date>-<feature>/intent.md`。之前 `skills/discovery` 取的是：一次只問一題、每題附猜測的答案；開場寫一句假設與信心並隨答案更新；猜得中對方接下來三題的反應才停；「想要的」與「覺得應該要的」要分開問；「你決定」不是答案、給兩個具體選項重問；最後回寫一段意圖陳述（Outcome／User／Why now／Success／Constraint／Out of scope）要對方明說 yes；常見藉口一表；當時另加了十六個面向的覆蓋核對，移除時一起拿掉 |
| 同上 | [`api-and-interface-design`](https://github.com/addyosmani/agent-skills/blob/main/skills/api-and-interface-design/SKILL.md) | `skills/api-and-interface-design` | 原樣保留，增補職責卡、使用時機、Skill Boundaries 與一項 Verification |
| 同上 | [`incremental-implementation`](https://github.com/addyosmani/agent-skills/blob/main/skills/incremental-implementation/SKILL.md) | `skills/incremental-implementation` | 原樣保留，增補職責卡、使用時機、Skill Boundaries；由 `implement` DELEGATE，也能手動叫用 |
| 同上 | [`test-driven-development`](https://github.com/addyosmani/agent-skills/blob/main/skills/test-driven-development/SKILL.md) | `skills/test-driven-development` | 原樣保留，增補職責卡、使用時機、Skill Boundaries；由 `implement` DELEGATE，也能手動叫用 |
| 同上 | [`context-engineering`](https://github.com/addyosmani/agent-skills/blob/main/skills/context-engineering/SKILL.md) | `skills/context-engineering` | 原樣保留，增補職責卡、使用時機、Skill Boundaries；由 `implement` DELEGATE，也能手動叫用 |
| 同上 | [`source-driven-development`](https://github.com/addyosmani/agent-skills/blob/main/skills/source-driven-development/SKILL.md) | `skills/source-driven-development` | 原樣保留，增補職責卡、使用時機、Skill Boundaries；由 `implement` DELEGATE，也能手動叫用 |
| 同上 | [`doubt-driven-development`](https://github.com/addyosmani/agent-skills/blob/main/skills/doubt-driven-development/SKILL.md) | `skills/doubt-driven-development` | 原樣保留，增補職責卡、使用時機、Skill Boundaries；由 `implement` DELEGATE，也能手動叫用 |
| 同上 | [`idea-refine`](https://github.com/addyosmani/agent-skills/blob/main/skills/idea-refine/SKILL.md) | `skills/idea-refine`（2026-12-26 起） | 原樣保留，加 `disable-model-invocation` 與 `## When to Use in ai-bdd`；discovery 想法還模糊時用 |
| 同上 | [`spec-driven-development`](https://github.com/addyosmani/agent-skills/blob/main/skills/spec-driven-development/SKILL.md) | `skills/spec-driven-development`（2026-12-26 起） | 原樣保留，同上；`spec` 的做法來源 |
| 同上 | [`planning-and-task-breakdown`](https://github.com/addyosmani/agent-skills/blob/main/skills/planning-and-task-breakdown/SKILL.md) | `skills/planning-and-task-breakdown`（2026-12-26 起） | 原樣保留，同上；`plan` 的骨架。`references/shared/definition-of-done.md` 的連結改指 `../../references/` |
| 同上 | [`git-workflow-and-versioning`](https://github.com/addyosmani/agent-skills/blob/main/skills/git-workflow-and-versioning/SKILL.md) | `skills/git-workflow-and-versioning`（2026-12-26 起） | 原樣保留，同上；`ship` 的版本與 changelog。`agent-first-clis.md` 收進 `references/` |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `grilling` | 已移除的 `skills/discovery` | 一題一題問到底的問法。當時參考的版本不附建議答案（怕把人推向接受）；現在的版本每題附建議答案、一輪問完整個前緣。discovery 2026-12-23 起改用原樣的 `interview-me`，不再取它 |
| 同上 | [`to-spec`](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md) | `skills/spec`（第 6 步、`references/tech-format.md`） | Implementation Decisions、Testing Decisions 兩節與「不寫檔案路徑」的規則；seam 的四條規則（既有優先、取最高、理想是一個、新 seam 提在最高點）與攤給使用者確認。不發佈到 issue tracker。2026-12-26 `spec.md` 借 Problem Statement、Out of Scope、Further Notes 三節（`skills/spec`） |
| 同上 | `to-tickets` | `skills/plan` | tracer bullet 垂直切片、blocking edges、依層切票的失敗案例；它的 Quiz 步驟（把切法攤給使用者過目）成了 `plan` 的 ASK 切法 |
| [obra/superpowers](https://github.com/obra/superpowers) | `brainstorming`、`writing-plans`、`executing-plans` | 開發本專案的流程 | 設計文件先批再做、計畫再執行。discovery「像一場 brainstorming」的定位也來自這裡 |
| [anthropics/skills](https://github.com/anthropics/skills) | `skill-creator` | `create-skill-rules`（在 dotfiles） | SKILL.md 500 行的門檻、漸進式揭露。`create-skill-rules` 只管規範與稽核，eval 迴圈仍用 `skill-creator` |
| [cursor/plugins `pstack`](https://github.com/cursor/plugins/tree/main/pstack) | `poteto-mode`、`architect`、`arena` 與 `principle-*` 系列 | `skills/` 的寫法（2026-12-26 起的目標） | 寫 skill 的篇幅：SKILL.md 只留分段的編號步驟與 Outputs，原則拆成各自十來行的小 skill、用名字引用而不在每支重講——59 支 SKILL.md 中位數約 20 行 |

## 原樣收錄的通用工程技能

由 SDD 核心的入口 DELEGATE（`constraint-driven-development` 除外），授權見各自的 `NOTICE`。作者自己的 `architecture-decision-records`、`documentation` 2026-12-26 從 dotfiles 搬進來，不是外部來源，不另列。

| 專案 | 收錄的 skill |
| --- | --- |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `ci-cd-and-automation`、`code-review-and-quality`、`code-simplification`、`constraint-driven-development`、`debugging-and-error-recovery`、`deprecation-and-migration`、`observability-and-instrumentation`、`performance-optimization`、`security-and-hardening`、`shipping-and-launch`，以及 `references/` |
