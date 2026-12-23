# skills

一個 Claude Code plugin，也是只收錄自己的 marketplace。安裝：

```
/plugin marketplace add benny-cheng/skills
/plugin install benny-cheng@skills
```

內容分兩部分：**ai-bdd** 工作流程（以下說明的都是它），以及不屬於流程的**通用工程技能**——
審查、簡化、除錯、安全、效能、可觀測性、CI/CD、上線與淘汰，取自 addyosmani/agent-skills；
以及 pstack 的設計、調查、講解與寫作技能（`architect`、`arena`、`how`、`why` 等，只能手動叫用）。
各自的用途見 `skills/<name>/SKILL.md` 的 `description`。

## ai-bdd

用 BDD（Behavior-Driven Development）把需求一路帶到程式碼——
先把需求問清楚，寫成規格與驗收旅程，再翻成可執行的 Gherkin，切成票，一張一張做到綠。

> **狀態：早期。** DISCOVERY、SPEC、PLAN、IMPLEMENT 已有 skill；REVIEW、VERIFY 尚未實作。

流程是六步，每一步裡用的方法是 BDD：

**DISCOVERY → SPEC → PLAN → IMPLEMENT → REVIEW → VERIFY**

| 步驟 | Skill |
| --- | --- |
| DISCOVERY | `discovery` |
| SPEC | `spec`、`feature-mapping`、`example-mapping`、`spec-by-example`、`story-splitting` |
| PLAN | `plan`（定 seam，設計 Domain Model／Database Schema／API 契約，委派 `formulation` 寫 `.feature`，依賴圖、垂直切片成票、排序與 Checkpoint；寫 `plan.md`、`contracts/` 與 `tasks.md`）、`data-models`（由 `plan` 委派寫聚合與 `contracts/database.dbml`）、`api-and-interface-design`（由 `plan` 委派寫 API 契約）、`formulation`（由 `plan` 委派寫可執行 `.feature` 與 `features/dsl.md`）、`gherkin-and-dsl`（由 `formulation` 委派檢查 `.feature` 與 DSL） |
| IMPLEMENT | `implement`（一張票：測試層先紅、閘門、合回）、`behavior-driven-development`（由 `implement` 委派 green／refactor，模型不自動觸發）、`archive`（票全部合回後：寫回 `docs/` 現況、搬進 `specs/sleeping/`） |
| REVIEW／VERIFY | 尚未實作 |

`skill-rules` 不在流程裡：它是本專案撰寫與稽核 skill 的房規。另有五個 addyosmani 原文技能也不在流程裡，
只能手動叫用：`incremental-implementation`、`test-driven-development`、`context-engineering`、
`source-driven-development`、`doubt-driven-development`。哪幾步對應 BDD 的哪個實踐、
哪幾步是本專案自己加的，見 [docs/ai-sdlc.md](docs/ai-sdlc.md)。

## 中間產物：誰產生、誰接著用

每一步只讀上一步實際寫出來的檔案。`<feature>` 指 `specs/ongoing/<date>-<feature>/`。

| 中間產物 | 位置 | 誰產生 | 誰接著用（用來做什麼） |
| --- | --- | --- | --- |
| `interview-log.md`（訪談紀錄，只追加：`## 原文`、`## Session`、`## 問答`、`## Confirmed Decisions`、`## Remaining Open Items`） | `<feature>/` | `discovery`（原文逐字、關係人、粗切 story、逐題的問答原話、結束方式） | `spec`：照抄原文、從已答的題寫規則（問答不抄，規則不標來源）；`plan`：讀技術面向的答案；`status.py`：算進度 |
| `spec.md`（`待對焦`） | `<feature>/` | `spec`（唯一的寫入者） | `feature-mapping`：攤整個 feature 的流程、找缺的替代流程與反例；`example-mapping`：攤四色卡、跑診斷、問就緒；`spec-by-example`：寫驗收旅程；`story-splitting`：重切 story |
| `spec.md` 的補問題（寫規格時發現的洞，受影響 story 的 `#### Question` 或 `## Open Questions` 一題 `- Q-<n>：…`，題號暫時、答掉就刪） | `<feature>/spec.md` | `spec`、`feature-mapping`、`spec-by-example`、`example-mapping`（未就緒時） | `spec`：狀態改回 `澄清中`、停；`discovery`：只讀，在紀錄用自己的題號追加一題先問 |
| `splitting.md`（切分紀錄） | `<feature>/` | `story-splitting` | `spec`：照切法寫 story，FR 編號不重編 |
| 驗收旅程 `*.feature`（不執行） | `<feature>/acceptance/` | `spec-by-example` | 需求方：對著旅程判就緒；`example-mapping`：提就緒問句；`formulation`：只借用語 |
| `spec.md`（`已對焦`） | `<feature>/` | `example-mapping`（只寫需求方的決定） | `plan`：寫三份設計，再委派 `formulation` 寫可執行 `.feature`、寫技術決定 |
| `spec.md` `## Domain Concepts`（只有 `### 詞彙`；聚合與不變條件在 `plan.md`） | `<feature>/spec.md` | `spec`（第 4 步，先讀 `docs/CONTEXT.md`） | `spec-by-example`、`formulation`：用詞對齊；`data-models`：設計 Domain Model 的起點；`archive`：併進 `docs/CONTEXT.md` |
| 可執行 `.feature`（`@ready`／`@draft`） | `features/` | `formulation`（由 `plan` 委派） | `plan`：每個 AC 的測試層級、每張票涵蓋哪些場景；`implement`：讓場景由紅變綠 |
| `features/dsl.md`（步驟句型詞彙表：句型、參數、Data Table、預設值、業務語言的實作語意） | `features/` | `formulation`；`gherkin-and-dsl` 檢查 | `implement`：每支 step definition 照它命中的那一列寫，對到 `contracts/` |
| `plan.md`（技術決定：Tech Stack、Commands、Project Structure、Code Style、Boundaries、Implementation／Testing Decisions；三份設計：Domain Model、Database Schema 與 API 契約的變更摘要；依賴圖、風險、要不要並行與接合點） | `<feature>/` | `plan`（seam 經使用者確認；有洞加進 `## 缺口`） | `plan`：讀三份設計切票、每張票列碰到的 operation 與表、抄模組、內迴圈、驗證命令，高風險排前面；`implement`：照著寫程式；`archive`：聚合併進 `docs/DOMAIN-MODEL.md`、技術現況併進 `docs/TECH.md` |
| `contracts/database.dbml`（這次新增與修改的表，DBML） | `<feature>/contracts/` | `data-models`（由 `plan` 委派） | `api-and-interface-design`：對著表設計 API；`plan`：每張票列碰到的表；`implement`：照它寫 migration；`archive`：併進 `docs/DATABASE-SCHEMA.md` |
| `contracts/api.yaml`（這次新增與改動的 operation，OpenAPI；沒有 HTTP 時不建） | `<feature>/contracts/` | `plan`（照 `api-and-interface-design` 交回的片段） | `plan`：每張票列碰到的 operation；`implement`：把票涵蓋的 operation 照抄進 `api/openapi.yaml` |
| `tasks.md`（一波一節、一張票一個票節：行為、模組、大小、Blocked by、接合點、驗收條件、驗證命令；波與波之間是檢查點） | `<feature>/` | `plan` 建立；`implement` 只改自己的票節：勾驗收條件、記檢查點、寫 `#### 缺口` | `implement`：挑下一張票、判斷能不能跟別張同時做、開新一波前跑檢查點，一張票一個 session；`plan` 再跑時把設計的洞在設計裡補上（記進 `## Further Notes`）；屬於需求的才進 `## 缺口` 交回 `spec` |
| 產品程式碼、step definition、`@review` tag、票節勾選 | 專案程式碼、`features/` | `implement` | `archive`：確認全部做完；REVIEW／VERIFY（尚未實作，目前人工對照） |
| `docs/DOMAIN-MODEL.md`、`docs/DATABASE-SCHEMA.md`、`docs/TECH.md`（專案現況，只動 ai-bdd 區塊） | 專案 `docs/` | `archive` | 下一個 feature 的 `plan`：聚合、表與技術現況從這裡讀 |
| `specs/sleeping/<date>-<feature>/`（做完的 feature 整個目錄） | `specs/sleeping/` | `archive`（`git mv`） | 要修正時，`spec` 喚醒、搬回 `specs/ongoing/`、狀態改回 `澄清中` |

## 每個 skill：職責與流程

下面摘自每個 skill 的職責卡與流程總表；完整的讀寫檔案、規則與 Verification 在各自的 `skills/<name>/SKILL.md`。

### DISCOVERY

#### `discovery`

**職責**：把一段需求（想法或別人寫的 PRD）收成逐字原文與粗切 story，再一題一題問到猜得中需求方的反應，每個答案逐題記下，最後讓需求方對一段意圖陳述說 yes

- **上游**：無（可單獨使用）；`spec` 開了補問題、把狀態改回 `澄清中` 時再跑
- **下游**：`spec`（從已答的題寫 FR／AC），由使用者叫
- **不做**：不寫 FR／AC／Gherkin／規則草稿、不自己填答案、不改寫 `## 原文`、不寫 `spec.md` 的其他節、不寫 `plan.md`／`.feature`、不翻 `待對焦`

0. 建檔：原文逐字、粗切 story、最多四題、改到需求方點頭
1. 開場其餘：掃原文找隱含假設、補核心關係人、識別角色——問出來的都開成『待答』題；寫一句開場假設與信心
2. 算前沿，過「值不值得問」；能自己查的事實派 sub-agent 查；照影響排序
3. 問影響最大的那一題：上下文、一句問題、猜測的答案與理由
4. 答案回來：記下、確認夠具體、更新信心、看停下來的訊號 → 回到 2
5. 停的條件成立：收尾核對 → 意圖陳述 → 需求方說 yes → 結束方式，停

### SPEC

#### `spec`

**職責**：把已答的問答寫成規格：要做成什麼、不做什麼，帶到需求方說「就緒」

- **上游**：`discovery`
- **下游**：`feature-mapping` ＋ `example-mapping` ＋ `spec-by-example`（判就緒）→ `已對焦` → 交回，使用者接著叫 `plan`
- **不做**：不訪談、不填答案、不改 `### 原文`、不標來源也不抄問答、不自己寫 `已對焦`、不寫 `.feature` 也不呼叫 `formulation`、不寫 `docs/`、不寫技術決定與 seam、不排風險與並行（都是 `plan`）、不切票

1. 寫需求部分（`待對焦`）：原文、背景與目標、Scope、每則 story 的 AC → FR → NFR → Question、Edge Cases
2. 收尾檢查，必要時重切 story
3. 自檢 `check_spec.py`
4. 詞彙 → `spec.md` 的 `## Domain Concepts`（聚合與不變條件留給 `plan`）
5. `feature-mapping` 與 `example-mapping` 診斷 → `spec-by-example` 寫旅程 → 就緒問句
6. 需求方答「就緒」→ `已對焦` → 交回，停
7. 有洞（不就緒、說不出來自哪一題、旅程有 `# [need clarification]`）→ 開補問題、狀態改回 `澄清中`，停

#### `feature-mapping`

**職責**：把整個 feature 攤成「規則 × 例子 × 步驟 × 結果」的列，逐步找出缺的流程與反例，寫成補問

- **上游**：`spec`（第 5 步第一個呼叫）；也可單獨使用
- **下游**：`example-mapping`（照樣跑完，兩張圖的洞一次交給 `discovery`）
- **不做**：不訪談、不改 US／FR／AC、不寫狀態、不判就緒、不寫 Gherkin、不產出 `feature-map.md`

1. 認模式：流程內或單獨
2. 排主流程：從 `### 原文` 抽出整個 feature 的步驟順序
3. 攤列：每條 AC 一列，依 FR 分組，對齊到主流程
4. 跑三條診斷
5. 流程內：缺口寫進補問；印地圖與結果，交回 `spec`

#### `example-mapping`

**職責**：把一則 story 攤成四色卡地圖、跑四條診斷，把就緒問句交給使用者

- **上游**：`spec`（`spec.md` 寫完、`feature-mapping` 跑完後呼叫）；也可單獨使用
- **下游**：就緒 → `spec` 交回，使用者接著叫 `plan`；未就緒 → `spec`〈有洞〉
- **不做**：不替使用者判就緒、不把紅卡問到收斂、不切 story、不寫 Gherkin、不產出 `example-map.md`

1. 認模式：流程內或單獨
2. 攤卡，在終端印出地圖
3. 跑四條診斷
4. 就緒判定：給判讀、提就緒問句、依回答寫狀態

#### `spec-by-example`

**職責**：把 `待對焦` 的規格寫成幾條可 demo、只用業務語言的長流程，讓需求方對著它判就緒

- **上游**：`spec` 第 5 步（`example-mapping` 跑完診斷之後）
- **下游**：`example-mapping` 提就緒問句；有 `# [need clarification]` → `spec`〈有洞〉
- **不做**：不執行、不訪談、不改 FR／AC／狀態、不填答案、不寫 `spec.md` 沒有的結果

1. 讀 `spec.md`，挑旅程
2. 照 `rules/journey-format.md` 寫旅程
3. 定不下來的，就地標記並同時在 `spec.md` 加一題補問題
4. 跑 `check_spec.py`，第 17 項要過
5. 交回 `spec` 或 `example-mapping`

#### `story-splitting`

**職責**：把一則太大的 story 切成數則**各自都還能交付價值**的小 story，並寫下切分依據

- **上游**：`discovery`（粗切）、`spec`（`已對焦` 前重切）；也可單獨使用
- **下游**：回到呼叫它的 skill；`spec.md` 改完由 `plan` 委派 `formulation` 寫成 `.feature`
- **不做**：不排順序、不估點數、不寫規格、`spec.md` 已經 `已對焦` 時不切

1. 過 INVEST（Small 除外），Valuable 不成立就先修、不切
2. 判斷是真的大（規則太多），還是規則講得太粗
3. 優先沿規則切
4. 規則切不動時，換九種模式
5. 有好幾種切法時，過規則零再套規則一、二
6. 逐則驗收是不是垂直切片

### PLAN

#### `plan`

**職責**：把一份已對焦的規格變成計畫與票：定 seam，設計 Domain Model、Database Schema、API 契約三份並排對過，委派 `formulation` 寫 `.feature`，定技術決定，排依賴圖，垂直切片成一疊 tracer bullet，排好順序與 Checkpoint、能不能並行

- **上游**：`spec`（`已對焦` 之後）
- **下游**：`implement <票號>`（一張票一個全新 session）；〈設計〉把聚合與表委派給 `data-models`、API 契約委派給 `api-and-interface-design`、`.feature` 委派給 `formulation`
- **不做**：不改 `spec.md`、不自己寫或改 `.feature`（只經 `formulation`）、不動 `api/openapi.yaml`、不寫 migration、不訪談需求、不寫程式

1. Step 1 收集：讀 `spec.md` 與專案現況
2. 設計：seam 攤給使用者確認 → `data-models`（Domain Model、`contracts/database.dbml`）→ `api-and-interface-design`（`contracts/api.yaml`），三份並排對一次 → 委派 `formulation` 寫 `.feature`（只交 `spec.md` 與 seam）→ grep 場景裡有沒有表名與 operation
3. Step 2 依賴圖
4. Step 3 垂直切片、Step 4 寫任務、Step 5 排序與 Checkpoint
5. ASK 切法：攤給使用者，點頭才寫 `tasks.md`（`plan.md` 在前面各步已寫好），停，交 `/implement <票號>`

#### `data-models`

**職責**：設計這次的聚合與資料表：Domain Model（聚合、不變條件、跨聚合規則）寫進 `plan.md`，表寫成 `contracts/database.dbml`（DBML）；先跟 `docs/` 比對，逐項標新增／修改／刪除，高影響的修改與刪除先問使用者。做法借自 aixbdd 的 `data-plan`

- **上游**：`plan`（定了 seam 之後委派；也可單獨叫用，單獨時只給建議、不寫檔）
- **下游**：回 `plan`，它接著委派 `api-and-interface-design`
- **不做**：不改 `spec.md`、不寫 migration、不動 `docs/`、不設計 API、不訪談需求；`disable-model-invocation`

1. 盤點：跟 `docs/DOMAIN-MODEL.md`、`docs/DATABASE-SCHEMA.md` 比，每個聚合與表標變更；高影響的問使用者
2. 寫 `## Domain Model`
3. 寫 `contracts/database.dbml` 與 `## Database Schema` 的變更摘要
4. 對一次：每條不變條件有聚合守住、每張表屬於一個聚合、每個欄位指得出 FR

#### `api-and-interface-design`

**職責**：設計不容易被誤用的 API 與介面（REST、GraphQL、OpenAPI、程式碼層契約）。內容照 addyosmani/agent-skills 原樣保留，本專案只補職責卡、使用時機與 Skill Boundaries

- **上游**：`plan`（〈設計〉在 `data-models` 之後委派，輸入是 FR／AC、Domain Model、`contracts/database.dbml`、既有 `api/openapi.yaml`）
- **下游**：交回 `plan`，由 `plan` 把 OpenAPI 片段寫成 `contracts/api.yaml`
- **不做**：不寫檔、不動 `api/openapi.yaml`（單獨叫用時只給設計建議）；`disable-model-invocation`，只由 `plan` 委派或手動 `/api-and-interface-design`

#### `formulation`

**職責**：把已對焦的 `spec.md` 翻成 Gherkin `.feature`：FR 變 `Rule:`、AC 變 `Example:`、編號變 tag，步驟套一組封閉文法

- **上游**：`plan`（三份設計之後委派，只交 `spec.md` 與 seam；也可單獨叫用）
- **下游**：回 `plan`；覆蓋缺口由 `plan` 記進 `## 缺口` 交回 `spec`
- **不做**：不訪談、不發明例子、不寫 `spec.md`、不寫 step definition、不讀 `plan.md`

1. 讀四樣東西，只做 `已對焦` 的 feature
2. FR → `Rule:`、AC → `Example:`、編號 → tag；歸象限、看三種結果、取場景名
3. 每個步驟套四種形狀之一，在 `features/dsl.md` 恰好對到一列
4. 句子只差資料的例子收成 `Scenario Outline`
5. 一則 story 一個 `.feature`，DSL 的新列一起寫
6. 跑 `check_spec.py`、產覆蓋表，委派 `gherkin-and-dsl` 檢查

#### `gherkin-and-dsl`

**職責**：檢查 `.feature` 與 `features/dsl.md`：每個步驟恰好命中一列 DSL、Gherkin 只講業務、DSL 足以直接寫 step definition。做法借自 aixbdd 的 `gherkin-and-dsl` 與 `dsl-refine`

- **上游**：`formulation`（第 6 步委派，當場修意思不變的）；也可單獨叫用，單獨時只回報
- **下游**：回 `formulation`
- **不做**：不改 `spec.md`、不改 tag、不新增或刪除 Example、不改規則的意思、不寫 step definition

1. 認模式：流程內或單獨
2. 跑 `check_dsl.py`
3. 照 G1–G9 判：Rule 原子、一個 When、不露技術、句型共用看意思、Data Table、參數寫法、Then 驗權威狀態、DSL 五欄、不過度抽象
4. 流程內修、單獨回報

### IMPLEMENT

#### `implement`

**職責**：把一張票做到綠：測試層先紅、委派 `behavior-driven-development` 轉綠與整理、閘門綠、勾驗收條件、合回主線

- **上游**：`plan`（票切好之後）
- **下游**：`behavior-driven-development`（第 3、4 步委派）；全部票做完之後是 `archive`
- **不做**：不改 `spec.md`、不改 `.feature` 的例子、不寫 `plan.md`、不改 `tasks.md` 裡這張票的票節以外的任何一行、不做 `plan.md` 的設計沒做的設計決定

1. 讀票，標 `@wip`
2. 測試層先紅：場景都接上 step definition，沒有 undefined step
3. green：一個場景一個場景轉綠
4. refactor：在綠燈下整理
5. 外迴圈綠，閘門綠
6. 收尾：勾驗收條件、寫缺口、判斷 `@review`
7. 合回主線（只在 worktree 裡做時）

#### `behavior-driven-development`

**職責**：在指定的 `.feature` 範疇裡，用 red／green／refactor 其中一個入口，一次一個 slice 把場景推進到那個入口的完成條件

- **上游**：`implement`（第 3 步委派 green、第 4 步委派 refactor，範疇是票的涵蓋場景），或使用者手動叫 `/behavior-driven-development`
- **下游**：回報給呼叫它的人，並建議下一次從哪個入口繼續
- **不做**：不產或改 `.feature`、不改 `spec.md`／`plan.md`、不翻狀態 tag、不勾票、不跨出指定範疇、一次不進兩個入口

1. 對齊範疇與入口
2. 盤點測試入口與既有抽象
3. 選下一個 slice
4. 照入口把這個 slice 做到完成條件
5. 還有下一個 slice 就回到 3，否則停
6. 回報

#### `archive`

**職責**：把一個做完的 feature 併進專案的真實來源：`docs/` 四份現況檔照它增修，再把它的目錄搬進 `specs/sleeping/`

- **上游**：`implement`（讓最後一張票完成的那次合回之後）
- **下游**：無；要修正時由 `spec` 喚醒，搬回 `specs/ongoing/`
- **不做**：不訪談、不改 `spec.md`／票節／`.feature`、不改程式碼、不改寫 `docs/CONTEXT.md` 既有的段落、不動區塊外的內容、不判斷實作對不對

1. 讀這個 feature 的 `spec.md`、`plan.md` 與 `docs/` 現況，列出要改的條目
2. 增修 `docs/` 四份檔，記修訂紀錄
3. `git mv` 到 `specs/sleeping/`，跟第 2 步同一個 commit
### 不在流程裡

#### `skill-rules`

**職責**：定本專案 skill 的房規（結構、frontmatter、規則關鍵字），並對現成 skill 逐項稽核

- **上游**：無（不在流程裡；寫或改任何 skill 之前讀）
- **下游**：無
- **不做**：不跑 eval 迴圈、不最佳化觸發率（都是 `skill-creator`）；職責重疊時不自己決定合併或劃界

稽核一個 skill：

1. 機械檢查：`audit_skill.py`
2. 人工判斷：照 `rules/quality-checklist.md`

寫一個新 skill：

1. 確認它不該是一段提示詞或一個 command
2. 先寫 `description`
3. 寫 `## Skill Boundaries`，職責跟既有 skill 重疊時問使用者
4. 寫流程、產物與 `## Verification`
5. 需要子目錄才建，並在 SKILL.md 指路
6. 跑稽核

#### `incremental-implementation`

**職責**：把一個改動切成薄片，每片實作、測試、驗證、commit。內容照 addyosmani/agent-skills 原樣保留，本專案只補職責卡、使用時機與 Skill Boundaries

- **上游／下游**：無（不在流程裡；`disable-model-invocation`，只能手動 `/incremental-implementation`）
- **不做**：照 `tasks.md` 做票用 `implement`（一票一 commit 已取自本文）

#### `test-driven-development`

**職責**：先寫會失敗的測試再改程式；修 bug 先寫重現測試。內容照 addyosmani/agent-skills 原樣保留，本專案只補職責卡、使用時機與 Skill Boundaries

- **上游／下游**：無（不在流程裡；`disable-model-invocation`，只能手動 `/test-driven-development`）
- **不做**：流程內用 `implement`／`behavior-driven-development`，測試層以 `plan.md` 的 Testing Decisions 為準

#### `context-engineering`

**職責**：整理 agent 的 context：rules 檔、context 打包、長 session 的管理。內容照 addyosmani/agent-skills 原樣保留，本專案只補職責卡、使用時機與 Skill Boundaries

- **上游／下游**：無（不在流程裡；`disable-model-invocation`，只能手動 `/context-engineering`）
- **不做**：不改流程靠產物交接 context 的方式、不寫 `docs/` 現況

#### `source-driven-development`

**職責**：寫框架、套件相關的程式前先查官方文件，附來源，查不到的明說。內容照 addyosmani/agent-skills 原樣保留，本專案只補職責卡、使用時機與 Skill Boundaries

- **上游／下游**：無（不在流程裡；`disable-model-invocation`，只能手動 `/source-driven-development`）
- **不做**：不自己換套件或升版本、不改 `plan.md` 的 Tech Stack

#### `doubt-driven-development`

**職責**：不顯而易見的決定定案前，交給全新 context 的 reviewer 反向檢驗。內容照 addyosmani/agent-skills 原樣保留，本專案只補職責卡、使用時機與 Skill Boundaries

- **上游／下游**：無（不在流程裡；`disable-model-invocation`，只能手動 `/doubt-driven-development`）
- **不做**：不是 REVIEW 步（尚未實作）；沒有授權不呼叫外部 CLI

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
│   └── ai-sdlc.md        本專案的立場：為什麼是這六步
├── skills/
│   ├── discovery/
│   ├── spec/
│   ├── feature-mapping/
│   ├── example-mapping/
│   ├── spec-by-example/
│   ├── formulation/
│   ├── gherkin-and-dsl/
│   ├── story-splitting/
│   ├── plan/
│   ├── data-models/
│   ├── api-and-interface-design/
│   ├── implement/
│   ├── behavior-driven-development/
│   ├── archive/
│   ├── incremental-implementation/
│   ├── test-driven-development/
│   ├── context-engineering/
│   ├── source-driven-development/
│   ├── doubt-driven-development/
│   └── skill-rules/
├── tests/                skill 腳本的 stdlib unittest
└── README.md
```

skill 目錄是扁平的，步驟分組只放在上面的表與 `CLAUDE.md`：skill 名稱在執行時是全域、
扁平的，而 `claude plugin validate` 不會遞迴進巢狀目錄。

目錄名就是 skill 的識別名，frontmatter 的 `description` 決定它什麼時候被觸發——兩者都要寫對。
寫或改 skill 之前先讀 `skills/skill-rules/`。

`commands/`、`agents/`、`hooks/` 是 plugin 慣例目錄，放進去就會被自動載入；目前都還沒有，
有第一個真正的能力時再建。

## 驗證

```bash
claude plugin validate .                                          # 閘門
python3 skills/skill-rules/scripts/audit_skill.py skills/<name>   # 單一 skill 的機械稽核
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
