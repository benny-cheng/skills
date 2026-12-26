---
name: plan
description: >
  spec 說要做成什麼，plan 說用什麼做、怎麼排、切成哪幾張票：定 seam，設計 Domain Model、Database Schema、API 契約
  （寫成 `contracts/`），定技術決定與每條 AC 在哪一層測，排依賴圖、切成 tracer bullet，
  切法點頭才寫 `tasks.md`。不改 `spec.md`、不寫程式。SDD 七步流程的 plan 步驟。
  觸發詞：「寫 plan」「執行計畫」「技術設計」「決定 seam」「驗收測試打在哪一層」「API 契約要怎麼定」
  「這個 feature 動哪些模組」「schema 怎麼定」「domain model 怎麼切」「聚合怎麼定」「依賴圖」
  「這批有什麼風險」「哪裡最危險」「這批要怎麼切」「拆成幾張票」「切票」「拆成 tasks」「先做哪一個」
  「排實作順序」「這些票誰卡誰」「要不要並行」「哪幾張可以同時做」「接合點有哪些」
  「spec 寫好了下一步」。
  English: write the plan, technical design, decide the acceptance test seam, define the API contract,
  design the database schema, design the domain model, dependency graph, what are the risks,
  break the plan into tasks, slice the work into tickets, vertical slices, what order should I build these,
  which tickets can run in parallel, list the join points.
disable-model-invocation: true
---

# plan — 用什麼做、怎麼排、切成哪幾張票

| | |
| --- | --- |
| **職責** | 把一份規格變成計畫與票：定 seam，設計聚合、資料表、API 契約並排對過，定技術決定與每條 AC 的測試層級，排依賴圖，切成一疊 tracer bullet、排好順序與 checkpoint |
| **讀** | `spec.md`、`docs/TECH.md`、`docs/DOMAIN-MODEL.md`、`docs/DATABASE-SCHEMA.md`、`api/openapi.yaml`（有的話）、專案既有的結構與程式碼；再跑時同目錄既有的 `plan.md` 與 `tasks.md` |
| **寫** | `specs/ongoing/<date>-<feature>/plan.md`、`specs/ongoing/<date>-<feature>/contracts/api.yaml`、`specs/ongoing/<date>-<feature>/tasks.md`（一張票一個票節）；`specs/ongoing/<date>-<feature>/contracts/database.dbml` 由 DELEGATE 的 `data-models` 寫 |
| **上游** | 無；使用者手動 `/plan`，讀同目錄的 `spec.md` |
| **下游** | `implement <票號>`（一張票一個全新 session）；`data-models`、`api-and-interface-design` 由〈設計〉DELEGATE |
| **不做** | 不改 `spec.md`、不寫 `.feature`（驗收方式選 BDD 時由使用者另跑，見 README〈ai-bdd 層〉）、不動 `api/openapi.yaml`、不寫 migration、不訪談需求、不寫程式、不動開工了的票（只准補 `接合點`／`Blocked by`／`大小`，`## Commands` 改了時改 `**驗證**` 的命令文字）、不派工 |

**Plan Mode：只寫 `plan.md`、`contracts/` 與 `tasks.md`；票寫進 `tasks.md` 就有人照著開工，所以切法先攤給使用者。**

## When to Use

- `spec.md` 寫好了，要設計 API、schema、domain model、排計畫、切成票
- `spec.md` 修補過，`plan.md` 與 `tasks.md` 要跟上
- 技術設計沒變，但票切得不對或順序要調，只重切票（〈再跑〉「只重切」那一條）
- 一批工作大到一個 session 做不完，要拆給多個 session 接力或同時做

## Skill Boundaries

| 情況 | 改用 |
| --- | --- |
| 還沒有 `spec.md` | `spec`（它讀同目錄的 `intent.md`） |
| **要改 FR、AC、story、範圍** | `spec`——不是這裡 |
| 驗收方式選了 BDD，要把 AC 寫成 `.feature` | plan 寫完、implement 之前由使用者另跑，見 README〈ai-bdd 層〉 |
| 要把太大的 **story** 切小 | `story-splitting`——它切的是需求，本 skill 切的是實作 |
| 只要 API 設計的建議，不寫 `plan.md` | `api-and-interface-design`（單獨叫用） |
| 只要聚合與資料表的建議，不寫 `plan.md` | `data-models`（單獨叫用） |
| 要把契約搬進 `api/openapi.yaml`、寫 migration、寫測試與產品程式碼、實際做某一張票 | `implement` |
| 派幾個 agent、誰做哪一張 | 不在本 skill；這裡只講哪幾張**可以**同時做 |

## References

- `references/plan-format.md` — `plan.md` 的骨架（整份的節序）、`## Overview`、`## Risks`、`## Parallel Work`、
  `## 缺口` 怎麼寫、範例。**〈設計〉開始寫 `plan.md` 之前先讀**
- `references/design-format.md` — `## API 契約` 與 `contracts/api.yaml`、`## 依賴圖` 的骨架、三份並排對照、範例。
  **〈設計〉寫 API 契約之前先讀**
- `references/tech-format.md` — 技術決定七節的骨架、四選一的來源標記、範例。**〈設計〉寫技術決定之前先讀**
- `references/tasks-format.md` — `tasks.md` 的骨架、誰寫哪幾行、契約與資料表、接合點與同時跑、大小、驗證、檢查點、
  三條切票規則、驗收條件要能失敗、wide refactor 的例外。**Step 3 切票之前先讀**
- `../data-models/SKILL.md` — 〈設計〉DELEGATE，設計 `## Domain Model` 與 `contracts/database.dbml`
- `../api-and-interface-design/SKILL.md` — 〈設計〉DELEGATE，設計 API 契約
- `../planning-and-task-breakdown/SKILL.md` — 本 skill 的骨架（依賴圖、垂直切片、驗收條件、檢查點）；照它切，產物照 `references/`，不寫 `tasks/plan.md`。
  也借了 mattpocock `to-tickets`，見 `RESOURCES.md`；本專案在 Step 2 之前插一步〈設計〉

## Prerequisites (Ask user)

Check if: 同目錄有 `spec.md`，`## User Stories` 底下有 FR 與 AC。不成立就停下，說先跑 `spec`。

`spec.md` 還列著的題不擋本 skill：每一題照抄題目原文進 `plan.md` 的 `## 缺口`（不抄題號：答掉的題整項刪掉，引用就斷了），連同它擋的編號。擋什麼只照
`../spec/references/spec-format.md`〈Q 擋什麼〉——被擋的 AC 不切票，其餘照常做。

---

## Process

每一步都寫成一串動作，開頭的詞說明這一步在做什麼：

| 詞 | 意思 |
| --- | --- |
| `READ` | 讀檔，不寫 |
| `WRITE` | 寫進 `plan.md` 的一節、`contracts/api.yaml`，或最後寫 `tasks.md`（本 skill 不寫別的檔） |
| `CHECK` | 對照一條規則判是或否；不成立就照那一行寫的去處 |
| `DELEGATE` | 讀另一個 skill 的 `SKILL.md`，照它做完再回來；只用在〈設計〉 |
| `ASK` | 問使用者，等他回答 |
| `STOP` | 回報後結束這一輪，不往下做 |

每一步第一行是**產出**，最後一行是**做完的樣子**與下一步；做完的樣子不成立，就不往下走。

| 步驟 | 做什麼 | 要問使用者嗎 |
| --- | --- | --- |
| Step 1 收集 | 唯讀：一次讀完整批與專案現況 | — |
| 設計 | seam → `data-models` → `api-and-interface-design` → 並排對照 → 技術決定七節 → AC 在 seam 上驗得到嗎 | 要，seam 攤給使用者確認 |
| Step 2 依賴圖 | 節點是模組與契約；Risks | — |
| Step 3 垂直切片 | 最薄的完整路徑先，其餘依 FR；wide refactor 用 expand–contract | — |
| Step 4 寫任務 | 每張票的行為、驗收條件、驗證命令、Blocked by、模組、契約、資料表、接合點、大小 | — |
| Step 5 排序與 Checkpoint | 高風險在前、每 2–3 張票一個 checkpoint；要不要並行 | 要，問要不要並行 |
| ASK 切法 | 把票的清單攤給使用者：粒度、Blocked by、合併或再拆 | 要，點頭才寫 |
| WRITE | 寫 `tasks.md`、補 `## Overview` → 停 | — |

### Step 1 收集

產出：無，只讀——知道每一份輸入有沒有

1. READ 照下表一次讀完；只讀，不寫任何檔、不寫程式：

   | 讀什麼 | 為了什麼 |
   | --- | --- |
   | `spec.md` 的 `## User Stories` | 每條 FR 與 AC——seam 要看過具體的 AC 才推得出來，測試層級要逐個 AC 標，票要指得出涵蓋哪幾條；風險要指得出從哪條規則長出來 |
   | `spec.md` FR／AC 的用詞、`docs/CONTEXT.md`（有的話） | 聚合、表、operation、票的標題照這些詞，不另起一套 |
   | `spec.md` 的 `## Boundaries`、story 的非功能需求（NFR） | 需求方定的限制與品質屬性，`## Tech Stack`、`## Boundaries`、`## Risks` 的來源 |
   | `spec.md` 的每一題 `- Q-<n>` | 照抄進 `## 缺口`，連同它擋的編號；被擋的 AC 不切票 |
   | 既有的驗收測試（有的話） | 已經在跑的驗收測試打在哪一層——seam 優先沿用；專案已有 `features/`、`features/dsl.md` 與 step definition 時，驗收方式預設提 BDD |
   | `docs/TECH.md`（有的話） | 技術現況：Tech Stack 到 Boundaries 從這裡抄，逐條確認現在還成立，標 `← 專案 docs/TECH.md` |
   | `docs/DOMAIN-MODEL.md`、`docs/DATABASE-SCHEMA.md`（有的話） | 既有的聚合與表——這次是新增還是改動；改動要寫「原本是什麼、為什麼改」 |
   | `api/openapi.yaml`（有的話） | 既有的契約——`contracts/api.yaml` 只放新增與改動的，錯誤格式與命名照它 |
   | 專案的 Makefile、README、`CLAUDE.md`、架構文件、既有程式碼 | `## Commands`、`## Project Structure`、`## Code Style` 的來源，標 `← 專案 <路徑>`；找既有的 seam；哪些檔是產生的、哪些介面會長大；前置整理（prefactoring）的機會 |
   | 同目錄既有的 `plan.md`、`tasks.md`（再跑時） | 哪些票開工了——見〈再跑：重切，不重編〉 |

**一次讀完整批，不分批**——契約、schema、聚合、接合點、風險與依賴天生跨 story，只有並排才看得見衝突；分批切會各自長出一套順序，實作時才發現互相卡住。

**做完的樣子**：上表每一列讀過；沒有的檔（第一個 feature 沒有 `docs/`、專案沒有 `api/openapi.yaml`）知道它沒有。→ 〈設計〉

### 設計

產出：使用者確認的 seam；`plan.md` 的 `## Domain Model`、`## Database Schema` 與 `contracts/database.dbml`（經 `data-models`）、`## API 契約` 與
`contracts/api.yaml`；技術決定七節；`## 缺口` 與 `## Further Notes` 的列

addyosmani 的 Step 2 之前插這一步——依賴圖的節點是模組與契約，契約與 schema 還沒定，圖就只能猜。

#### 決定 seam —— 驗收測試打在哪一層

seam 是驗收測試**打進系統的哪一層**（HTTP handler、application service、domain），會長成驗收測試的形狀——先定它，因為
`## Testing Decisions` 照它寫、每條 AC 對著它驗。API 契約寫成 `contracts/api.yaml` 還是程式碼層契約，看有沒有 HTTP 對外介面，不看 seam。

| 規則 | 為什麼 |
| --- | --- |
| 優先用既有 seam | 每多一個 seam 就多一套測試替身與資料建構 |
| 取**最高**的那一層 | 越高越接近使用者真正做的事，也越不綁實作細節 |
| 整個變更的理想數量是**一個** | 兩個 seam 代表這批行為的入口不只一個，多半是切分沒切乾淨 |
| 需要新 seam 就在**你能做到的最高點**提出 | 往下挪一層通常是為了好寫，代價是驗到的東西離使用者更遠 |

1. ASK 把 seam 攤出來確認再寫（只重切時跳過，見〈再跑〉）。技術題在這裡一次問完——seam、驗收方式（TDD：驗收測試寫成程式碼；BDD：先寫 `.feature` 再紅綠整理，見 `references/tech-format.md`〈Testing Decisions〉）、模組邊界、介面與型別契約、
   排序契約／決定性、既有資產與測試慣例裡，專案現況推不出來的那幾題，附上你的判斷與理由，讓使用者一輪答完：

   | 使用者 | 標什麼 |
   | --- | --- |
   | 確認或改了 | `← 使用者 <日期>` |
   | 沒回答 | `← 推論`，`## Further Notes` 的「推論的技術決定」記一條「<哪一題> 沒問過」 |

MUST NOT: 把技術題的討論變成需求訪談。發現需求有洞寫進 `## 缺口` 交回 `spec`，**不要順手問掉**——這一步沒有寫
`spec.md` 的權限，順口問到的需求答案只活在這一次對話裡。

IMPORTANT: seam 一旦寫進 `plan.md` 就往下傳——implement 照著打，review 把「沒人同意過的 seam」當成 finding。

#### 資料模型與 API 契約

三份的順序固定：Domain Model 與 Database Schema → API 契約。格式在 `../data-models/references/data-format.md` 與
`references/design-format.md`。

2. DELEGATE `../data-models/SKILL.md`（只重切時跳過，見〈再跑〉）：交給它 `spec.md` 與剛定的 seam。它寫 `## Domain Model`、
   `## Database Schema` 的變更摘要與 `contracts/database.dbml`，高影響的修改與刪除由它問使用者；它交回的需求洞 WRITE 進 `## 缺口`。
3. DELEGATE `../api-and-interface-design/SKILL.md`（只重切時跳過，見〈再跑〉）：交給它這次的 FR／AC、`api/openapi.yaml`
   與剛寫的 Domain Model、`contracts/database.dbml`；它交回 OpenAPI 片段（有 HTTP 對外介面時）或程式碼層介面契約（沒有時）。OpenAPI 片段 WRITE 成
   `contracts/api.yaml`，`## API 契約` 寫一行指向它與 operation 摘要表；程式碼層契約直接寫進 `## API 契約`。每個 operation
   寫出它服務哪幾條 AC。
4. CHECK 三份並排對一次（判準表見 `references/design-format.md`〈三份並排對照〉）：每條不變條件有一個聚合、資料庫
   守得住的有一個約束；每張表屬於一個聚合；每個 operation 最多寫一個聚合，除非一條跨聚合的規則說要。
   對不上 → 先判斷錯在哪：錯在某一份設計 → 這一步就找出是哪一份、改掉它，對不上的地方與怎麼改的記進
   `## Further Notes` 的「技術決定的修訂」；錯在需求（規則沒說、或兩條 FR 打架）→ `## 缺口` 交回 `spec`。
   不要不判斷就挑一份去遷就另一份。
5. CHECK 每個 operation 指得出 AC。指不出 → 刪掉那個 operation；AC 要求的行為沒有 operation → 補上，或是需求的洞就
   進 `## 缺口`。

MUST NOT: 在這一步改 `api/openapi.yaml` 或寫 migration。`contracts/` 是契約與 schema 的來源；`implement` 做票時
才照抄進專案。

#### 技術決定

6. READ `references/tech-format.md`。
7. WRITE 七節：`## Tech Stack`、`## Commands`、`## Project Structure`、`## Code Style`、`## Boundaries`、
   `## Implementation Decisions`、`## Testing Decisions`。前五節（技術現況）照舊完整寫出——`plan.md` 自成一體；
   `## Implementation Decisions` 寫動哪些模組（含每個模組不負責什麼）、程式碼層的介面與埠、架構決定、互動與架構圖、
   重大決定考慮過的選項、NFR 怎麼落地，**不放** API 契約與 schema；沒有 NFR 或 AC 要求的失敗處理不在這裡定，進 `## 缺口`；
   `## Testing Decisions` 寫驗收方式、seam 與每個 AC 在哪一層測——選 BDD 時 `## Tech Stack` 列場景 runner、`## Commands` 的「跑驗收測試」寫它的 tag 運算式。每條行尾標來源（四選一）；可以用 `推論`，但每一條同時
   列進 `## Further Notes` 的「推論的技術決定」。

#### AC 在 seam 上驗得到嗎

8. CHECK 逐條 AC 問：它的 Then 在剛定的 seam 上**看得到**嗎？例如 seam 是 HTTP API，「借書單印出到期日」
   「櫃台刷書機嗶一聲」是設備端的行為，HTTP 回應裡看不到。

   | 結果 | 怎麼做 |
   | --- | --- |
   | 看得到 | 照常，`## Testing Decisions` 的測試層級表標它在哪一層 |
   | seam 上看不到、在另一層看得到 | 測試層級表標那一層，寫為什麼不在 seam 上；不改 AC 的措辭——那是 `spec` 的 |
   | 哪一層都看不到 | `## 缺口` 一列，交回 `spec`：這條 AC 驗不了，要需求方決定是換一個驗法還是拿掉 |

   MUST NOT: 把驗不到的 AC 默默標成手動測試。

**做完的樣子**：seam 使用者確認過（或標了 `推論` 並記進 Further Notes）；三份設計都寫了、並排對過，設計這邊對不上的
當場改了並記進 Further Notes、需求那邊的進了 `## 缺口`；技術決定七節都在；每條 AC 對照過 seam。→ Step 2

### Step 2 依賴圖

產出：`plan.md` 的 `## 依賴圖`、`## Risks`

1. WRITE `## 依賴圖`（格式 `references/design-format.md`〈依賴圖〉）：節點是模組與契約，不是票——哪個先存在，別的
   才寫得出來。建構順序照圖由下而上：地基先做。
2. WRITE `## Risks`（格式 `references/plan-format.md`〈Risks〉）：規格沒說、但實作一定會撞到的。每條指出從哪條規則
   長出來、標影響程度、寫它影響圖上哪些節點。

**做完的樣子**：圖上每個節點是模組或契約；每條風險指得出規則、標了影響程度。→ Step 3

### Step 3 垂直切片

產出：票的清單草稿（還不寫 `tasks.md`）；關卡沒過時是 `## Overview` 與回報，不切票；圖錯了時是 `## Further Notes` 的修訂

先過一道關，不過就 WRITE `## Overview`（〈WRITE〉第 2 步）、照〈After Completion〉回報、STOP，**不切票**：

1. CHECK 扣掉 `## 缺口` 擋住的編號之後還剩不剩 AC → 一條都不剩，告訴使用者先回 `/interview-me` 問那些題、再跑 `/spec`。
   還有剩就只替剩下的切；被擋的 AC 設計還會變，替它切的票，`**契約**`、`**資料表**`、`**驗證**` 抄的都是會變的東西。
然後 READ `references/tasks-format.md`，切：

2. 切出**最薄的完整路徑**當第一張票：碰到每一層、邏輯最少。它證明的是接線，不是行為。專案已經有骨架就跳過。
   專案還是空的、要照一個樣板（使用者在 seam ASK 指定的 skeleton）起頭時：搬樣板是 `00` 前置整理（不交付行為，只證明樣板在新位置
   照樣綠），最薄的完整路徑是 `01`，也是第一張碰到這批 FR 的票——搬樣板證明不了這批行為的接線。
3. 其餘依 `spec.md` 的 FR 切，一張票一組相關的 AC。每張票守三條規則（〈三條切票規則〉）：
   **垂直**——穿過所有層；**自己可 demo**——做完當下就能展示；**塞得進一個全新 session**。每張票問一次「做完之後
   我能 demo 什麼」——先讀那則 story 的 `**獨立驗證方式**`——答不出來就是水平切片，重切。
   `spec.md` 有 `**基於**`（delta，改一個已經交付的 feature）：照變動標記切票——（新增）、（修改）的 AC 照常切；（刪除）的切一張
   「拿掉這個行為」的票（刪程式碼與測試）；delta 沒列的已經交付，不切。Success Metrics 的「不能變的」寫進票的驗證，當回歸。
4. 現有結構容不下這批行為時，切一張 `00` 前置整理排在最前：「make the change easy, then make the easy change.」
   兩張以上的票都需要一個還不存在的 package、共用的測試輔助函式或同一張還不存在的表時，指定一張票擁有它
   （通常是 `00`），其他票 `Blocked by` 它——各自新建，合回時會撞成重複宣告。
5. CHECK 這批有沒有一個機械性改動（改欄位名、換共用型別）影響面擴散到全 codebase、沒有任何垂直切片能綠 → 改用
   expand–contract：expand 一張、migrate 依 blast radius 每批一張、contract 一張（〈wide refactor 的例外〉）。
6. CHECK 照 `## 依賴圖` 切不出可 demo 的票（圖要求的先後把一條行為拆成兩半）→ 圖錯了：回 Step 2 改圖，記進
   `## Further Notes` 的「技術決定的修訂」。

**做完的樣子**：每張票答得出能 demo 什麼；需要前置整理的有 `00`；wide refactor 照 expand–contract 排了。→ Step 4

### Step 4 寫任務

產出：每張票每一欄的草稿（還不寫 `tasks.md`）；需求的洞進 `## 缺口`

每張票照 `references/tasks-format.md` 的票節擬出每一欄（這一步還不寫檔，〈ASK 切法〉點頭後才寫）：

| 欄位 | 從哪來 |
| --- | --- |
| `交付什麼行為` | 使用者角度做完之後什麼會動，不是分層清單 |
| `涵蓋 AC` | 這張票的 `AC-N.M` |
| `Blocked by` | 這張票的驗收條件，在那張票做完之前有沒有可能綠 |
| `接合點` | 這張票會改、別張票也可能改的檔：**路徑**＋種類（`產生`／`追加`／`爭用`／`新建`），從 `## Implementation Decisions`、`contracts/database.dbml`、`## API 契約` 推（〈接合點與同時跑〉） |
| `模組` | 照抄 `## Implementation Decisions`「動哪些模組」裡這張票碰的那幾個，不寫檔案路徑 |
| `契約` | 這張票涵蓋的 `## API 契約` operation（`operationId`；程式碼層契約寫埠的方法），沒有就「無」 |
| `資料表` | 這張票要建或改的 `contracts/database.dbml` 表，沒有就「無」 |
| `大小` | XS／S／M／L／XL（〈大小〉） |
| `內迴圈` | `## Testing Decisions` 的測試分層 |
| 驗收條件 | 每條在起點 commit 上是紅的（〈驗收條件要能失敗〉）；講業務規則的那條行尾標 `← AC-N.M`，只有 FR 文字、沒有 AC 例子的標 `← FR-N` |
| `**驗證**` | 這張票的驗收測試命令（篩選由 `涵蓋 AC` 組成）與閘門命令，都從 `## Commands` 抄（〈驗證〉） |

1. CHECK 有 `contracts/api.yaml`、而這張票有 `**契約**` → 驗收條件照抄
   `- [ ] 搬進 api/openapi.yaml 的 operation 與 contracts/api.yaml 一致`；程式碼層契約（沒有 HTTP 對外介面）不加這一條。
2. CHECK 大小。MUST NOT: 交出 L 或 XL 的票——回 Step 3 再拆。agent 在 S 與 M 做得最好；L 以上的訊號（一個全新
   session 做不完、驗收條件三條寫不完、碰到兩個互不相干的子系統、標題裡有「和」）見〈大小〉。
3. CHECK 漏列的接合點：會長大的介面連同它的測試 stub、依賴檔、migration 目錄與序號這幾類最常漏（清單見〈接合點與
   同時跑〉）。`追加` 與 `爭用` 拿不準時標 `爭用`。
4. CHECK 講業務規則的驗收條件：標得出 `← AC-N.M`，或用 `← FR-N` 那條 FR 自己的字詞、不多做一個 FR 沒做的選擇？
   標不出、或要多選一個（「跨 00:00 的補繳歸到付款後那天」而 FR 只說「當天」）→ 那是需求的洞：不寫進票，
   寫進 `## 缺口` 交回 `spec`。

IMPORTANT: 接合點要寫**路徑**，不是模組名——寫「HTTP 層」，合回的人只能自己編路徑，試跑中漏掉的正是合回時出事的那幾個檔。

判準：指著票裡的任何一句話，說得出它來自 `spec.md` 的哪條 FR 或 AC、`plan.md` 的哪一個技術決定
嗎？說不出來就是這一步在發明東西。

**做完的樣子**：每張票每一欄都有（沒有就「無」），沒有 L 與 XL，每條驗收條件在起點是紅的。→ Step 5

### Step 5 排序與 Checkpoint

產出：票的順序與檢查點（草稿）；`plan.md` 的 `## Parallel Work`

1. 排順序：blockers 在前；一張票不得排在它依賴的 `## 依賴圖` 節點之前（票碰的模組、operation 或表，在圖上的父節點
   要由同一張或 `Blocked by` 指得到的票做出來）。`## Risks` 影響程度「高」的票，在 `Blocked by` 允許的範圍內往前排——
   越早撞到越便宜。每張票做完，系統都還是好的。
2. ASK 這批票要不要同時做（只重切時跳過，見〈再跑〉）。答案記進 `plan.md` 的 `## Parallel Work`，行尾 `← 使用者 <日期>`：

   | 回答 | 寫什麼 |
   | --- | --- |
   | **不要**（預設） | 只寫那一行；`tasks.md` 的 `**可以同時開始**` 寫「不適用」，`接合點` 照樣列——合回時怎麼解，順序做的票一樣用得到 |
   | **要** | 接合點表：每張票 `接合點` 的聯集，路徑、種類、為什麼會共用（`references/plan-format.md`〈Parallel Work〉）。**先定契約，再並行**：共用同一份契約的票等 `## API 契約` 定了才同時做 |

3. 分波：答「要」時，`Blocked by` 都完成、沒有共同的 `爭用` 接合點、沒有兩張都要新建的東西的票同一波；答「不要」時
   每 2–3 張票一波。每一波之後放一個檢查點，不並行時每 2–3 張票一個（〈檢查點〉）——停下來驗系統還是好的，再往下；命令照
   `## Commands`。

**做完的樣子**：沒有一張票排在它依賴的節點之前；高風險的票在允許的範圍內排在前面；`## Parallel Work` 記了使用者的回答；
每一波（或每 2–3 張票）之後有檢查點。→ ASK 切法

### ASK 切法

產出：使用者對切法點頭（或要改的地方，回 Step 3／4／5）

MUST: 寫 `tasks.md` 之前先把票的清單攤給使用者看——編號、標題、大小、Blocked by、接合點、交付什麼行為、哪幾張可以同時
開始、檢查點落在哪（再跑時只攤重切的票與新票，開工了的票不再問）——並問三件事：

1. 粒度對不對（太粗／太細）
2. Blocked by 是不是真的卡住，還是只是「先做比較順」
3. 有沒有該合併或該再拆的

使用者說要改 → 回 Step 3／4／5 重切，再攤一次、再問一次。**點頭之前不寫 `tasks.md`。**

代演時（`references/stand-in-mode.md`），點頭的原話與 `代演 開發者 <日期>（待 <誰> 驗收）` 寫在 `tasks.md`
開頭三行之後的一行（有「沒有前置整理」那一行時接在它後面）；seam 確認、要不要並行照 `references/tech-format.md` 的來源標記寫代演。

IMPORTANT: **切太細是這一步最常見的失效**，而且不會自己被發現——一疊原子化的小票看起來很專業，卻丟掉了「這幾件事其實是同一件」；
為了並行把一件事切成兩張 `爭用` 同一段邏輯的票，換到的是零：它們照樣不能同時做。

### WRITE

產出：`tasks.md`、`plan.md` 的 `## Overview`、給使用者的回報

1. WRITE `tasks.md`，照 `references/tasks-format.md`：開頭三行，然後一波一節、依賴序寫票節，每張票的 `#### 缺口`
   寫「（無）」；`## 缺口` 裡「擋：無」、這張票卻一定得選一邊的題，寫進它的 `**待決**`（spec-format〈Q 擋什麼〉）；
   波與波之間放檢查點那一行。`tasks.md` 已存在時照〈再跑〉就地改，不整份重寫：開工了的票只動
   `接合點`／`Blocked by`／`大小`，新票接在最大編號之後；`#### 缺口` 寫「（無）」只用於新票。
2. WRITE `plan.md` 的 `## Overview`：上面都寫完才寫，一段摘要，點名三份設計各新增了什麼、切成幾張票，不做新決定。
3. STOP 照〈After Completion〉回報，告訴使用者下一步是 `/implement <第一張票的編號>`。

**做完的樣子**：`tasks.md` 照骨架寫好、使用者點過頭；`plan.md` 每一節都在；回報後停下。

---

## 再跑：重切，不重編

addyosmani 的「不覆寫還有沒勾的計畫」：`tasks.md` 有人照著開工了，整份重寫等於丟掉一份只存在那裡的進度。

`plan.md` 已經存在時照新的 `spec.md` 改，不另開一份——〈設計〉第 2、3 步照新的規格改 `contracts/`；票切出去之後改了 seam、介面、schema、聚合、API 契約，
記進 `## Further Notes` 的「技術決定的修訂」。

`tasks.md` 已經存在時：

- 驗收條件已經有勾的票**不動**——有人做過了，改它等於改掉一份已經驗過的約定。判斷看主線上的票節，**也看每個
  `ticket/<票號>` branch 上的票節**（`git show ticket/<票號>:<feature 目錄>/tasks.md`）：有 branch 的票就算開工了
- 票節的欄位各有主人：`接合點`、`Blocked by`、`大小` 歸本 skill，開工了的票也只准改這三欄（多半是補漏列的接合點）；
  `## Commands` 改了時，另准改開工了的票 `**驗證**` 的命令文字（勾不動），在 `## Further Notes` 記一列——不然那張票照著舊命令跑；
  驗收條件的勾、`**驗證**` 的勾、`**檢查點**:`、`#### 缺口` 歸 `implement`，本 skill 不動（唯二例外是下兩條在列尾加的
  標記）——兩邊改的是不同行，合回時才不會互相蓋掉
- 還沒開始的票照新設計重切：可以改、合併、再拆；作廢的票留著、標題後加「（作廢：<原因>）」，編號不重用，新票接在最大
  編號之後。重切的票一樣過〈ASK 切法〉
- 票節 `#### 缺口` 裡 `implement`、`review` 記下的洞（還沒合回的票，讀它 branch 上的票節）：屬於設計的，這一輪在設計裡補上、記進 `## Further Notes` 的「技術決定的修訂」；
  屬於需求的，進 `plan.md` 的 `## 缺口` 交回 `spec`。兩種都在票節那一條後面標「→ 已記入 plan.md」；那一列還只在 branch 上時不改 branch，改在 `## Further Notes` 記「已處理：<票號> 的 <那一列>」
- 只重切：`spec.md` 在 `plan.md` 的日期之後沒改，新的輸入只有 `tasks.md` 的 `#### 缺口` 列 → 跳過〈設計〉的
  seam ASK、`data-models` 與 API 兩個 DELEGATE、Step 5 的並行 ASK（記下的回答照舊成立），屬於設計的列當場補上，從 Step 3 開始
- 修補之後：舊票 `#### 缺口` 裡已經被 `spec.md` 的修補回答了的列（判準：改過的那條 FR／AC 正是那一列在等的），
  在列尾標「→ 已回答（`spec.md` <FR／AC 編號>）」，交給新票做；不標，下一個讀缺口的人會再猜一次

## 不改規格：有洞怎麼辦

MUST NOT: 在這一步新增、刪除或改寫任何 FR、AC、story、範圍。需求只在 `spec.md` 裡；這裡再決定一次，只會產生一份跟規格不一樣的規格。

判準：指著 `plan.md` 或 `tasks.md` 裡的任何一句話，說得出它是為了 `spec.md` 的哪條 FR 或 NFR 嗎？說不出來就是這一步
僭越了。

AC 驗不到、三份設計對不上、依賴圖切不出票，去處寫在〈設計〉第 4、8 步與 Step 3 第 6 步。其餘寫計畫時才發現的：

| 種類 | 例子 | 怎麼處理 |
| --- | --- | --- |
| **技術選擇** | 哪個 library、欄位叫什麼 | `## Further Notes` 的「留給 implement 的技術選擇」 |
| **執行上的選擇** | 某個檢查要不要加 | 留給 implement 決定 |
| **需求的洞** | 某條規則在某個情況下該怎麼做，沒人說過；兩條 FR 對同一個介面假設不一樣 | `## 缺口`，標它擋的編號；告訴使用者用 `/interview-me` 問需求方、再跑 `spec` |

## 常見的藉口與紅旗

| 藉口 | 實際上 |
| --- | --- |
| 「邊做邊想就好」 | 那就是返工與一團亂的來源；切票時十分鐘，省下實作時好幾個小時 |
| 「票很明顯，不用寫」 | 照樣寫下來。寫出來的票才看得見藏著的依賴與被忘掉的邊界情況 |
| 「我記得住」 | context 有限。寫下來的計畫活得過 session 邊界與 compaction |
| 「舊的 `tasks.md` 過期了，整份換掉」 | 沒勾的票可能正在另一個 worktree 裡做；照〈再跑〉重切，不重編 |

---

## Outputs

| 檔 | 哪一步寫 | 格式在哪 |
| --- | --- | --- |
| `specs/ongoing/<date>-<feature>/plan.md` | 設計、Step 2–5、WRITE（`## Overview` 最後寫；Step 3 關卡沒過時提早寫） | `references/plan-format.md`（整份節序）；技術決定七節 `references/tech-format.md`；`## API 契約` 與 `## 依賴圖` `references/design-format.md` |
| `specs/ongoing/<date>-<feature>/contracts/api.yaml` | 設計第 3 步（有 HTTP 對外介面時） | `references/design-format.md` |
| `specs/ongoing/<date>-<feature>/contracts/database.dbml` | 設計第 2 步，由 DELEGATE 的 `data-models` 寫 | `../data-models/references/data-format.md` |
| `specs/ongoing/<date>-<feature>/tasks.md` | WRITE（〈ASK 切法〉點頭後） | `references/tasks-format.md`：開頭三行（來源、哪幾張可以同時開始）、一波一節、一張票一個票節（`00` 前置整理有才寫） |

MUST: 只寫入 `specs/ongoing/<date>-<feature>/` 的 `plan.md`、`contracts/` 與 `tasks.md`，**不修改專案既有的任何檔案**，包括 `spec.md` 與 `api/openapi.yaml`。

## Verification

交回前逐項確認；任何一項答「否」就不交——修好，或在回報裡明說哪一項沒過：

- [ ] `spec.md`、`api/openapi.yaml`、`features/` 與任何程式碼沒有新增、刪除或改寫
- [ ] seam 攤給使用者確認過，回覆記在回報裡；談 seam 時發現的需求洞進了 `## 缺口`，沒有順口問掉
- [ ] 三份設計並排對過；錯在設計的當場改了、記進 `## Further Notes`；錯在需求的進了 `## 缺口` 交回 `spec`；API 契約每個 operation 指得出 AC
- [ ] 技術決定七節都在（空的寫了為什麼空），`## Implementation Decisions` 裡沒有 API 契約與 schema；模組表每列有「不負責」、架構圖的方框都在模組表或外部系統裡、每條 NFR 落成了一列處理方式；每條行尾有來源，每條 `← 推論` 同時列在 `## Further Notes`
- [ ] 每條 AC 都對照過 seam、標了測試層級；沒有任何票涵蓋 `## 缺口` 擋住的 AC
- [ ] `## 依賴圖` 的節點是模組與契約；`## Risks` 每條指得出從哪條規則長出來、標了影響程度
- [ ] 每張票答得出能 demo 什麼；每一欄都在（沒有就「無」），模組照抄、沒有檔案路徑，接合點是路徑加種類；沒有 L 與 XL；
      指著票裡的任何一句話，說得出它來自哪條 FR 或 AC、`plan.md` 的哪一個技術決定
- [ ] 每張票的 `**驗證**` 有閘門命令，有 `涵蓋 AC` 的另有驗收測試命令、篩選跟 `涵蓋 AC` 一一對應；有 `contracts/api.yaml`
      時，有契約的票驗收條件裡有「搬進 api/openapi.yaml 的 operation 與 contracts/api.yaml 一致」，程式碼層契約的票沒有
- [ ] 順序：沒有一張票排在它依賴的 `## 依賴圖` 節點之前，影響程度「高」的票在 `Blocked by` 允許的範圍內排在前面；每一波
      （不並行時每 2–3 張票）之後有檢查點；`## Parallel Work` 記了使用者的回答；`**可以同時開始**` 的票之間沒有共同的 `爭用`
      接合點、沒有兩張都要新建的東西
- [ ] 寫 `tasks.md` 之前把切法攤給使用者、問過粒度／Blocked by／合併或再拆三件事，使用者點了頭
- [ ] 再跑時，驗收條件已有勾的票只動了 `接合點`／`Blocked by`／`大小`，編號沒有重排或重用

## After Completion

告訴對方：

1. **seam 是哪一層**、使用者確認了沒還是推的；技術題問了幾題、幾題標 `推論`
2. **三份設計**：幾個聚合（新增／改動）、幾張表、幾個 operation，有沒有 `contracts/api.yaml`（還是程式碼層契約）；並排時對不上幾處、其中幾處當場改了設計、幾處交回 `spec`
3. 動哪些模組、幾個決定標了 `推論`；幾條 AC 在 seam 上驗不到、幾條改在別層測、幾條交回 `spec`
4. 幾條風險、幾條影響程度「高」
5. 幾張票、第一張是哪一張（以及**為什麼是它**）、有沒有前置整理；幾個檢查點
6. 要不要並行；要的話哪幾張可以同時開始、哪幾張邏輯上獨立卻因為 `爭用` 或新建的東西排成先後
7. `## 缺口` 有幾條、擋住哪幾條 AC

下一步 `/implement <票號>`，一張票一個全新 session；同時做的票各開一個 worktree。驗收方式選了 BDD 時，先照
README〈ai-bdd 層〉寫 `.feature`，再 `/implement`。`## 缺口` 擋住的 AC 要等
`/interview-me` 問過、`/spec` 再跑，之後重跑 `/plan` 替它們補票。AC 全被擋（這一輪沒有切票）時只有後半句。
