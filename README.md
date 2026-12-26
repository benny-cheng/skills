# skills

一個 Claude Code plugin，也是只收錄自己的 marketplace。安裝：

```
/plugin marketplace add benny-cheng/skills
/plugin install benny-cheng@skills
```

內容分兩層：**SDD 核心**——一條完整的 Spec-Driven Development 流程，骨架取自 addyosmani/agent-skills 的生命週期；
以及疊在上面、選用的 **ai-bdd 層**——想用 BDD 時，在核心的步驟之間插進去的 skill（驗收旅程、可執行的 `.feature`）。
哪幾步對應 BDD 的哪個實踐、哪幾步是本專案自己加的，見 [docs/ai-sdlc.md](docs/ai-sdlc.md)。

## SDD 核心

**discovery → spec → plan → implement → verify → review → ship**

每張票跑 implement → verify → review（inner loop），全部票合回主線之後，整個 feature ship 一次。
每一步是使用者打的一個 `/<skill>`；入口 skill 在自己的步驟裡 DELEGATE 右欄的 skill（讀它的 `SKILL.md`、照它做完再回來，
產物格式以入口 skill 為準）。右欄的 addyosmani 原文 skill 都標了 `disable-model-invocation`，模型不會自動觸發，也可以單獨手動叫用；`story-splitting`、`data-models` 是本專案的；`architecture-decision-records`、`documentation` 是作者自己的一般 skill，沒有標，平時也會自動觸發。

| 步驟 | 入口 | DELEGATE |
| --- | --- | --- |
| discovery | `interview-me`（存 `intent.md`；`spec.md` 有題時第二輪補問） | `idea-refine`（想法還模糊時，先發散再收斂） |
| spec | `spec`（讀 `intent.md` 寫 `spec.md`） | `spec-driven-development`（做法來源）、`story-splitting`（重切 story） |
| plan | `plan`（設計、技術決定、切票；寫 `plan.md`、`contracts/`、`tasks.md`） | `planning-and-task-breakdown`（骨架）、`data-models`、`api-and-interface-design` |
| implement | `implement`（一張票：每條 AC 先紅後綠、閘門綠、commit） | `context-engineering`、`test-driven-development`、`incremental-implementation`、`api-and-interface-design`、`source-driven-development`、`doubt-driven-development` |
| verify | `verify`（新 session 重跑、逐條 AC 對到看過紅的測試、斷言沒被改弱） | `debugging-and-error-recovery`（紅時只做重現與定位） |
| review | `review`（對照 AC 與 `plan.md` 審 diff；通過就合回主線） | `code-review-and-quality`、`code-simplification`、`security-and-hardening`、`performance-optimization` |
| ship | `ship`（上線前檢查；寫回 `docs/` 現況、搬進 `specs/sleeping/`） | `ci-cd-and-automation`、`observability-and-instrumentation`、`deprecation-and-migration`、`architecture-decision-records`、`documentation`、`git-workflow-and-versioning`、`shipping-and-launch` |

`architecture-decision-records`、`documentation` 是本專案作者自己的 skill（原本在 dotfiles），取代 addyosmani 的
`documentation-and-adrs`。撰寫與稽核 skill 的房規 `create-skill-rules` 放在 dotfiles（`~/.claude/skills/create-skill-rules/`）。

## ai-bdd 層

選用。走 BDD 還是 TDD 是 `plan` 在 `## Testing Decisions` 定的「驗收方式」：TDD 直接紅 → 綠 → 整理；BDD 先寫
`*.feature`，再紅 → 綠 → 整理。選 BDD 時 `plan` 把場景 runner 與 tag 運算式寫進 `## Commands` 與每張票的 `**驗證**`。
核心 skill 不認識下面這些 skill 的名字，只看 `plan.md` 的驗收方式，是 BDD 就照下表那一列做。
AC 編號是兩層共用的語言：`@example-1.2` 就是 `AC-1.2`。

| 插在哪 | 使用者叫 | 寫什麼 |
| --- | --- | --- |
| 任何時候 | `feature-mapping`、`example-mapping` | 不寫檔：把一段需求畫成終端機裡的文字圖、列出缺口 |
| spec 之後 | `spec-by-example` | `<feature>/acceptance/*.feature`：不執行的驗收旅程，給需求方對著讀 |
| plan 之後、implement 之前（驗收方式是 BDD 時） | `formulation`（DELEGATE `gherkin-and-dsl`） | `features/*.feature`（`@ready`）與 `features/dsl.md` |

驗收方式是 BDD 時，核心步驟：

| 核心步驟 | 多做什麼 | 細節在 |
| --- | --- | --- |
| implement | 場景就是這張票的驗收測試：開工把檔標 `@wip`，接上 step definition 看到對的紅，一個場景一個場景轉綠、在綠燈下整理；驗收測試命令是 tag 運算式 | `skills/behavior-driven-development/SKILL.md`〈做票〉 |
| verify | 驗收測試命令是「已完成的票＋這張票」的 `@example-N.M` 組成的 tag 運算式，數輸出裡帶這些 tag 的場景；另跑 `skills/spec/scripts/check_spec.py` 與 `skills/gherkin-and-dsl/scripts/check_dsl.py`，都要過 | `skills/formulation/references/state-tags.md`（閘門按票選、不按檔案 tag 選的理由） |
| review | 對照場景與 AC：diff 沒改 `.feature` 的文字、step definition 沒有規則；這是最後一張涵蓋某個檔的票時，合回前在 rebase 過的票 branch 上跑整個檔，場景數相符且全綠才翻 `@review`，amend 進票的 commit | `skills/formulation/references/state-tags.md` |
| ship | 開工前這個 feature 的 `.feature` 都是 `@review`；寫回現況時一併翻 `@done`，跟 `docs: archive` 同一個 commit | `skills/formulation/references/state-tags.md` |

## 中間產物：誰產生、誰接著用

每一步只讀上一步實際寫出來的檔案，不在對話裡交接，也不知道上一步是哪個 skill。`<feature>` 指 `specs/ongoing/<date>-<feature>/`。

```
interview-me → intent.md → spec → spec.md → plan → plan.md ＋ tasks.md → implement → verify → review → （全部票）→ ship
```

| 中間產物 | 位置 | 誰產生 | 誰接著用（用來做什麼） |
| --- | --- | --- | --- |
| `intent.md`（意圖陳述：Outcome、User、Why now、Success、Constraint、Out of scope；第二輪加 `## 補問`：`spec.md` 的題與需求方的原話、例子） | `<feature>/` | `interview-me`（使用者說 yes、同意存檔時；第二輪只加 `## 補問`） | `spec`：唯一的輸入，照現況寫成規格 |
| `spec.md`（照現況寫的規格；沒有狀態欄） | `<feature>/` | `spec`（唯一的寫入者） | `plan`：設計與切票；`ship`：寫成現況規格 |
| `spec.md` 的問題（`- Q-<n>：…`，答掉就刪） | `<feature>/spec.md` | `spec` | `interview-me` 第二輪：逐題問需求方，答案進 `## 補問`，再跑 `/spec`；`plan`：只跳過 `**影響**` 列出的 AC／FR（`spec-format.md`〈Q 擋什麼〉），其餘照切 |
| `splitting.md`（切分紀錄） | `<feature>/` | `story-splitting` | `spec`：照切法寫 story，FR 編號不重編 |
| `plan.md`（技術決定、三份設計、每條 AC 的測試層級、依賴圖、風險、要不要並行與接合點） | `<feature>/` | `plan`（seam 經使用者確認；有洞加進 `## 缺口`） | `implement`：照著寫程式；`review`：對照偏離；`ship`：聚合併進 `docs/DOMAIN-MODEL.md`、技術現況併進 `docs/TECH.md` |
| `contracts/database.dbml`、`contracts/api.yaml` | `<feature>/contracts/` | `data-models`；`plan`（照 `api-and-interface-design` 交回的片段） | `implement`：照它寫 migration、搬進 `api/openapi.yaml`；`review`：對形狀；`ship`：表併進 `docs/DATABASE-SCHEMA.md` |
| `tasks.md`（一張票一個票節：行為、`涵蓋 AC`、模組、大小、Blocked by、接合點、待決、驗收條件、驗證命令；波與波之間是檢查點） | `<feature>/` | `plan` 建立；`implement` 勾驗收條件、記 `#### 缺口`；`verify`、`review` 各加一行結果 | 下一步挑票、判斷能不能同時做；`ship`：確認每張都 review 過 |
| 驗收測試（名稱帶 AC 編號）、產品程式碼 | 專案程式碼 | `implement` | `verify`：逐條 AC 對帳；`review`：審 diff |
| `docs/DOMAIN-MODEL.md`、`docs/DATABASE-SCHEMA.md`、`docs/TECH.md`（只動 ai-bdd 區塊）、`docs/specs/<feature>/spec.md`（`**版本**：V<n>`） | 專案 `docs/` | `ship` | 下一個 feature 的 `plan`；讀現況的人 |
| `specs/sleeping/<date>-<feature>/` | `specs/sleeping/` | `ship`（`git mv`） | 只讀：查這次怎麼做出來的。要改就開新的 `specs/ongoing/<date>-<feature>/`，`spec` 寫 delta（`**基於**：V<n>`） |
| ai-bdd 層：`acceptance/*.feature`、`features/*.feature`、`features/dsl.md`、step definition | `<feature>/acceptance/`、`features/`、專案程式碼 | `spec-by-example`、`formulation`、`implement`（照〈做票〉） | 見上一節 |

## 每個 skill：職責

完整的讀寫檔案、規則與 Verification 在各自的 `skills/<name>/SKILL.md`。

### SDD 核心的入口

- **`interview-me`**（addyosmani 原文）：一次一題問到能預測使用者的反應，寫回意圖陳述，等明說 yes；同意存檔就寫 `intent.md`。第二輪逐題問 `spec.md` 的題，每題要例子，寫進 `## 補問`
- **`spec`**：把 `intent.md` 照現況寫成規格——Problem Statement、story（AC → FR → NFR → 邊界情況 → Question）、Boundaries、Success Metrics、Out of Scope；寫不出來的列成 `- Q-<n>`，不問任何人。跑 `skills/spec/scripts/check_spec.py` 自檢
- **`plan`**：定 seam 與技術題（問使用者），設計 Domain Model、Database Schema、API 契約並排對過，寫技術決定與每條 AC 的測試層級，排依賴圖、垂直切片成票；切法點頭才寫 `tasks.md`
- **`implement`**：一張票一個 session。每條 `涵蓋 AC` 先寫打在 seam 上、名稱帶 AC 編號的驗收測試，看它紅得對；規則的單元測試先紅；最少的程式碼轉綠、綠燈下整理；閘門綠、看測試數；一張票一個 commit。不合回主線
- **`verify`**：新的 session 重跑這張票的驗收測試、已完成的票與閘門，貼原始輸出；逐條 AC 對到一個看過紅的測試；檢查既有測試沒被改弱。只在票節記一行，不改程式
- **`review`**：新的 context 對照 AC、`plan.md` 與票節審 diff（沒做到、做多、偏離），再依 diff 碰到什麼跑五軸、簡化、安全、效能；有 Critical／Required 退回 `implement`，通過就合回主線、合併後重跑閘門
- **`ship`**：全部票 review 過、主線閘門綠之後，跑 CI、觀測、遷移、ADR、文件、版本與上線前檢查；Go 才把 `docs/` 三份現況檔與 `docs/specs/<feature>/spec.md` 寫回，`git mv` 到 `specs/sleeping/`，commit 標題固定 `docs: archive <date>-<feature>`

### 由入口 DELEGATE

- **`story-splitting`**：把太大的 story 切成各自還能交付價值的小 story，寫 `splitting.md`
- **`data-models`**：設計這次的聚合與表，`## Domain Model` 進 `plan.md`、表寫成 `contracts/database.dbml`；先跟 `docs/` 比對，高影響的修改與刪除先問。做法借自 aixbdd 的 `data-plan`
- addyosmani 原文：`idea-refine`、`spec-driven-development`、`planning-and-task-breakdown`、`api-and-interface-design`、`context-engineering`、`test-driven-development`、`incremental-implementation`、`source-driven-development`、`doubt-driven-development`、`debugging-and-error-recovery`、`code-review-and-quality`、`code-simplification`、`security-and-hardening`、`performance-optimization`、`ci-cd-and-automation`、`observability-and-instrumentation`、`deprecation-and-migration`、`git-workflow-and-versioning`、`shipping-and-launch`——各自的用途見 `description`；本專案只補 `## When to Use in ai-bdd` 與職責卡
- 作者自己的：`architecture-decision-records`（ADR 的追問、編號、supersede）、`documentation`（README、API 說明、行內註解）

### ai-bdd 層

- **`feature-mapping`**：把一段需求攤成「步驟 × 規則 × 例子 × 結果」的文字流程圖，跑三條診斷，看整個 feature 的寬度。不寫檔
- **`example-mapping`**：把一則 story 攤成四色卡，跑四條診斷，看一則 story 的深度。不寫檔
- **`spec-by-example`**：把規格寫成幾條可 demo、只用業務語言的長流程，讓需求方對著讀；定不下來的標 `# [need clarification]`
- **`formulation`**：把 `spec.md` 裡沒被題擋住的 AC 翻成 Gherkin——FR 變 `Rule:`、AC 變 `Example:`、編號變 tag，步驟套封閉文法、每句在 `features/dsl.md` 恰好一列；寫完才拿 `contracts/` grep 設計有沒有滲進場景
- **`gherkin-and-dsl`**：檢查 `.feature` 與 `features/dsl.md`（G1–G9），跑 `check_dsl.py`
- **`behavior-driven-development`**：在指定的 `.feature` 範疇裡用 red／green／refactor 其中一個入口推進一個 slice；〈做票〉寫驗收方式是 BDD 時 `implement` 怎麼做

## 目錄

```
ai-bdd/
├── .claude-plugin/
│   └── plugin.json       manifest：name、description、version、author
├── AGENTS.md             → CLAUDE.md 的 symlink
├── CLAUDE.md             給在這個 repo 工作的 agent：命令、結構、邊界
├── RESOURCES.md          參考來源：方法論的原文、借鏡的 skill 專案
├── docs/
│   ├── bdd.md            BDD 本身是什麼——外部來源轉述
│   ├── example-mapping.md  Example Mapping 原文轉述
│   ├── feature-mapping.md  Feature Mapping 原文轉述
│   ├── tdd.md            TDD 本身是什麼——外部來源轉述
│   ├── sdd.md            Spec-Driven Development 是什麼——外部來源轉述
│   └── ai-sdlc.md        本專案的立場：為什麼是這七步、BDD 為什麼是選用的一層
├── skills/
│   ├── interview-me/
│   ├── idea-refine/
│   ├── spec/
│   ├── spec-driven-development/
│   ├── story-splitting/
│   ├── plan/
│   ├── planning-and-task-breakdown/
│   ├── data-models/
│   ├── api-and-interface-design/
│   ├── implement/
│   ├── verify/
│   ├── review/
│   ├── ship/
│   │   （以及 DELEGATE 的 addyosmani 原文與 documentation、architecture-decision-records）
│   ├── feature-mapping/
│   ├── example-mapping/
│   ├── spec-by-example/
│   ├── formulation/
│   ├── gherkin-and-dsl/
│   ├── behavior-driven-development/
├── tests/                skill 腳本的 stdlib unittest
└── README.md
```

skill 目錄是扁平的，兩層與步驟的分組只放在上面的表與 `CLAUDE.md`：skill 名稱在執行時是全域、
扁平的，而 `claude plugin validate` 不會遞迴進巢狀目錄。

目錄名就是 skill 的識別名，frontmatter 的 `description` 決定它什麼時候被觸發——兩者都要寫對。
寫或改 skill 之前先讀 `~/.claude/skills/create-skill-rules/`。

`commands/`、`agents/`、`hooks/` 是 plugin 慣例目錄，放進去就會被自動載入；目前都還沒有，
有第一個真正的能力時再建。

## 驗證

```bash
claude plugin validate .                                          # 閘門
python3 ~/.claude/skills/create-skill-rules/scripts/audit_skill.py skills/<name>   # 單一 skill 的機械稽核
python3 -m unittest discover -s tests                             # skill 腳本的單元測試
```

`--strict` 在這裡過不了，這是刻意的取捨：它只會因為一個警告失敗——plugin 根目錄的
`CLAUDE.md` 在安裝後不會載入。這個 repo 同時是 plugin 本身與開發它的地方，那份檔案在後者
有它的用處。閘門用一般的 `validate`。

## 安裝

這個 repo 是單一 plugin，不是 marketplace，要從某個 marketplace 的條目引用：

```json
{
  "name": "ai-bdd",
  "source": { "source": "github", "repo": "<owner>/ai-bdd" }
}
```

然後：

```bash
claude plugin install ai-bdd@<marketplace-name>
```
