# `spec.md` 的骨架

`spec` 寫它時讀這份；`formulation`、`plan` 讀它寫出來的東西。寫好的樣子見 `../examples/minimal-spec.md`。
格式為什麼長這樣，見 [`docs/ai-sdlc.md`](../../../docs/ai-sdlc.md)〈`spec.md` 為什麼長這樣〉。
這份只講**長什麼樣**；每一條寫得對不對的判準在 `../rules/`。

- **只寫要做成什麼。** Tech Stack、seam、模組、契約、測試層級在 `plan.md`（`../../plan/references/plan-format.md`）。
- **一個 feature 一份**：`specs/ongoing/<date>-<feature>/spec.md`，跟 `intent.md` 同目錄，裝這個 feature 的全部 story。
- **照現況寫。** `intent.md` 撐得住的寫成規格，撐不住的就地列成問題；沒有狀態欄、沒有簽核門檻。
- **一個寫入者**：`spec`，只從 `intent.md` 寫。其他 skill 只讀。
- **沒有內容的節保留標題、寫為什麼空。** 空著的節跟被刪掉的節在檔上長得一樣，意思完全不同。

---

## 章節順序

順序固定，不因內容少而調換或省略標題。

| 章節 | 裝什麼 | `intent.md` 來源 |
| --- | --- | --- |
| `## Document Overview` | 最後更新、`**基於**`；`### 版本修訂歷史`、`### 核心關係人` | — |
| `## Problem Statement` | 一句話：誰、遇到什麼問題、為什麼現在要解 | Outcome、Why now |
| `## User Stories` | `### 使用者故事 <n> - <標題> (Priority: Pn)`、`**slug**`，底下驗收情境、功能需求（FR）、非功能需求（NFR）、邊界情況、`#### Question` | User、規則與例子 |
| `## Boundaries` | Always／Ask first／Never | Constraint |
| `## Success Metrics` | 上線後怎麼判斷值不值 | Success |
| `## Out of Scope` | 延後或不做、為什麼；接受的風險 | Out of scope |
| `## Further Notes` | 放不進其他節、接手的人會想知道的 | — |
| `## Open Questions` | 不屬於任何 story 的未答題 | — |

沒有詞彙表：詞彙只住專案自己維護的 `docs/CONTEXT.md`，`spec` 只讀它、照它的用詞寫。

---

## Document Overview

```markdown
## Document Overview

**最後更新**：2026-09-20

### 版本修訂歷史

| 版本 | 日期 | 改了什麼 | 為什麼 | 誰 |
| --- | --- | --- | --- | --- |
| 0.3 | 2026-09-20 | FR-1 到期日從「借出後第 14 個開館日」改成「借出當天加 14 天、遇休館日順延」 | 碰上連假時 14 個開館日會拖到快三週 | 館長 |

### 核心關係人

| 關係人 | 負責什麼 | 決策權 |
| --- | --- | --- |
| 館長 | 需求方，日常館務與採購 | 預算內、不動讀者權益的事可自行決定 |
| 館務會議 | 全體館員 | 動到借閱規則或預算外支出；每月開一次 |
```

- 第一次做的 feature 沒有 `**基於**` 也沒有 `**版本**`；改一個已交付的 feature 寫的是 delta，見〈Delta：改一個已交付的 feature〉。
  `**版本**：V<n>` 只出現在 `archive` 寫的現況 `docs/specs/<feature>/spec.md`。
- **修訂歷史**：同目錄有 `plan.md` 之後，動到 FR／AC 的每個改動留一列（`.feature`、票或程式碼已照舊版寫）；之前不記。
  「為什麼」不可省——只記改了什麼，之後有人會改回去。
- **核心關係人**照 `intent.md` 寫：User 與意圖檔點名的人各一列；沒說的欄寫「（意圖檔沒說）」。`plan` 原樣抄進 `plan.md`。
  「決策權」分得出定案與提案，下游才不會拿沒表決過的東西寫規格。

MUST: 文件裡每個「該問誰」都指向這張表的某個關係人。指到表外＝那個人沒登記，是洞；列題時就補一列。

MUST NOT: 在這一節列「誰卡著哪幾題」。每一題自己寫了該問誰，再列一份就是同一件事兩份。

## Problem Statement

```markdown
## Problem Statement

借書全靠櫃台手寫登記本，讀者不知道書哪天要還、逾期的書也沒有人追，館長想趁這次換系統讓每本借出的書都有到期日。
```

- **一句話**，從使用者的角度：誰、遇到什麼問題、為什麼是現在。不寫解法——解法是下面的 story
- 照 Outcome 與 Why now 濃縮；Why now 意圖檔沒說，就只寫問題，不補一個理由

## User Stories

````markdown
### 使用者故事 1 - 借書看到期日 (Priority: P1)

**slug**：`due-date`

身為讀者，我想借書時就知道哪天要還，以便排好時間回來還

**為何為此優先級**：沒有它，續借與逾期都沒有日期可算

**獨立驗證方式**：只交付這一則時，用 AC-1.1、AC-1.2 就能 demo「借出就有到期日、遇休館順延」

涵蓋 FR-1。

**驗收情境**：

1. **AC-1.1** **Given** 一位讀者持有效讀者證、2026-10-08 不是休館日，**When** 館員在 2026-09-24 借給他一本書，**Then** 到期日是 2026-10-08（驗 FR-1）

**功能需求（FR）**：

- **FR-1**: 當館員借出一本書時，系統 MUST 把到期日定為借出當天加 14 天，遇休館日順延到下一個開館日

**非功能需求（NFR）**：

- **NFR-1**: 櫃台刷書到印出借書單不超過 2 秒

**邊界情況**：

- 當第 14 天剛好休館時，系統 MUST 順延到下一個開館日（AC-1.2）
- 館方臨時公告的休館日：還沒定（見 #### Question）
- 空值、併發、重複、權限：不適用——`intent.md`：借出只由館員在櫃台操作

#### Question

- Q-1：館方臨時公告的休館日算不算休館日
  - **影響**：AC-1.2、AC-1.3 的休館日從哪裡來定不下來
  - **該問誰**：館長
````

排版取自 aixbdd `specify` 的範本，多兩樣它沒有的東西：`**slug**` 行與行首的 `AC-n.m`／`FR-n`——`.feature` 的檔名與
`@example-n.m`／`@rule-n` tag 靠它們對到這裡。

- **標題** `### 使用者故事 <n> - <標題> (Priority: P1)`：`<n>` 整份從 1 起編，引用時寫「使用者故事 <n>」。Priority 是
  P1／P2／P3，`intent.md` 沒說就寫 `(Priority: 意圖檔沒說)` 並列一題（`../rules/story-slicing.md` ST1）
- **slug** 緊接在標題下一行：kebab-case，**也是它的 `.feature` 檔名**，整份唯一；`check_spec.py` 精確比對標題與這一行
- **身為**後面直接寫角色名（讀者、館員），同一個角色整份只用一個名字（ST3）
- **為何為此優先級**一句話，決定 `plan` 的切片順序；**獨立驗證方式**：只交付這一則時拿哪幾條 AC 就能 demo，`plan` 切票時從這裡讀（ST2）
- **分組順序固定**：驗收情境 → 功能需求（FR）→ 非功能需求（NFR）→ 邊界情況 → `#### Question`。先例子後規則，需求方最讀得懂具體情境
- **驗收情境**是編號清單，一條一行：`**AC-<n>.<m>** **Given** …，**When** …，**Then** …（驗 FR-<n>）`。三段都要有，一條 AC 只驗一條 FR
- **FR** 寫成 `- **FR-<n>**: 系統 MUST …`，觸發條件照 EARS 的結構寫在前面（當…時／如果…則／在…期間；六個 pattern 見
  [`docs/sdd.md`](../../../docs/sdd.md)〈EARS〉）；需求方明說「最好」才用 SHOULD。每條 FR 至少一條 AC
- **NFR** 寫成 `- **NFR-<n>**: …`，只服務這則 story 的放這裡，跨 story 的寫成 `## Boundaries` 的 Always；沒有就寫「（無）」加為什麼
- **邊界情況** 是五類邊界（失敗、併發、空值、重複、權限）掃完的結果，一行一個：「當 X 時，系統 MUST Y（AC-n.m）」；
  還沒有 AC 的寫「還沒定（見 #### Question）」，`intent.md` 說過不適用的寫「不適用——<那一行>」。不寫題號，判準見
  `../rules/boundary-sweep.md`

### `#### Question`

這則 story 還沒答的題，一題一項，寫法見〈Open Questions〉與 `../rules/questions.md`；沒有就寫「（空）——這則 story 沒有還沒答的題」。

### 一條 FR 服務多則 story

住主要的那則，其他則宣告依賴；驗它的 AC 跟著住主要的那則（編號跟著 FR、`.feature` 一則一檔，搬 AC 會讓
`@example-<n>.<m>` 對不上）：

```markdown
### 使用者故事 2 - 每天看逾期清單 (Priority: P2)

**slug**：`overdue-list`

身為館員，我想每天開館時看到哪些書逾期了

**另外依賴**：FR-5（定義在使用者故事 1 底下，例子 AC-5.2、AC-5.3）
```

住的那則開頭的說明寫明它也驗了哪些別則的動作。

## Delta：改一個已交付的 feature

`specs/ongoing/<date>-<feature>/` 還沒有 `spec.md`、`docs/specs/<feature>/spec.md` 已經存在時，`spec` 寫的是 **delta**——
只寫這次的差異（取自 addyosmani `spec-driven-development` 的 delta spec）。現況檔不動，交付時 `archive` 把差異併回去、版本加一。
完整的樣子見 `../examples/delta-spec.md`。

```markdown
## Document Overview

**最後更新**：2027-01-05
**基於**：V1（2026-09-14-library）

## Problem Statement

連假時到期日順延太多天，館長想讓連假中借出的書到期日不超過三週。

## Current Behavior

使用者故事 1 的 FR-1：借出當天加 14 天，遇休館日一路順延到第一個開館日（現況 AC-1.1～1.3）。

## User Stories

### 使用者故事 1 - 借書看到期日 (Priority: P1)

**slug**：`due-date`

**驗收情境**：

1. **AC-1.4**（新增） **Given** …，**When** …，**Then** …（驗 FR-1）

**功能需求（FR）**：

- **FR-1**（修改）: 當館員借出一本書時，系統 MUST …，順延最多 7 天
  - 原本：當館員借出一本書時，系統 MUST 把到期日定為借出當天加 14 天，遇休館日順延到下一個開館日
```

- **`**基於**：V<n>（<交付目錄>）`**：現況檔的 `**版本**`（沒寫算 V1）與它 archive 標頭記的交付目錄。`check_spec.py` 第 20 項
  比對版本：現況已經往前走了（別的變動先歸檔），就要在新的現況上重寫
- **`## Current Behavior`** 排在 Problem Statement 後面：受影響的 story／FR 現在怎麼運作，指向現況的編號、一兩句摘要，不抄全文
- **User Stories 只列受影響的 story**，標題與 slug 跟現況同一則（對到同一個 `.feature`）；只列有變的 FR、NFR、AC，每一條在編號後面
  帶 **（新增）**、**（修改）**或 **（刪除）**。修改的下一行寫 `原本：…`；刪除的寫 `理由：…`。整則新的 story 每一條都標（新增）。
  新增的編號接現況最大的號，現況的編號不重排
- **邊界情況** 只列這次有變的那幾類
- **Boundaries** 只列差異，每行帶（新增）（修改）（刪除）；沒列的沿用現況
- **Success Metrics** 底下多一小段 **不能變的**：這次不能壞掉的現況 FR／AC（addyosmani 的 what must NOT change）
- **核心關係人**照抄現況的表，這次多點名的人加列；Out of Scope、Further Notes、Open Questions 照完整版寫
- 沒有 `Status:`：目錄就是狀態——在 `specs/ongoing/` 是還沒交付，搬進 `specs/sleeping/` 就是交付了

## 編號規則

- **FR、NFR 編號全域唯一**：住在哪則 story 都可以，但不得有兩個 `FR-1`
- **`AC-<n>.<m>` 的 `<n>` 等於它驗的 FR**，與行尾「（驗 FR-<n>）」一致；`check_spec.py` 第 12 項擋缺標記與打架
- **寫下就定版，之後不重排。** 刪一條就留空號（只剩 `FR-1`、`FR-3`）——空號看得出來，重排會讓引用靜默指錯
- **FR 搬到別則 story**：編號不變、AC 跟著搬，在修訂歷史留一列

接縫：`FR-<n>` ↔ `.feature` 的 `@rule-<n>`，`AC-<n>.<m>` ↔ `@example-<n>.<m>`。兩份產物各用自己的詞，接縫寫明對應。

## Boundaries

```markdown
## Boundaries

- **Always**：借閱紀錄保存至少一年
- **Ask first**：動到借閱規則（借期、續借次數）——要館務會議通過
- **Never**：自助借還書機——去年館務會議否決
```

- 需求方定的、我們改不了的業務限制，分三級。`plan.md` 的 `## Boundaries` 是另一回事：那是技術上的規矩
- **跨 story 的品質屬性寫成 Always，要有數字**；`intent.md` 只有形容詞的，列一題要數字，不自己填
- **舉得出具體例子（誰、什麼狀況、結果）的是行為**，寫成 FR，不是 Boundaries
- 某一級沒有就寫「（無）」

## Success Metrics

上線後怎麼判斷值不值：AC 管對不對，Metrics 管值不值。照 `intent.md` 的 Success 寫；沒有數字的照抄，不自己定門檻。

## Out of Scope

```markdown
## Out of Scope

- 電子書借閱 —— 不做：館方沒有授權
- 預約排隊 —— 延後：要先有通知管道

接受的風險：
- 熱門的書被同一人一借再借，其他讀者排不到
```

一行一項，寫明**延後**還是**不做**、為什麼；接受的風險列在後面。延後的是下一版要撿回來的，混在一起就找不到。

## Further Notes

試過但放棄的做法、跟另一個進行中的工作會撞在哪、某個決定當時的疑慮。沒有就寫「（無）——…」。

MUST NOT: 把該進其他節的東西丟進來——下游沒有東西讀這一節。說得出它該進哪一節，就進那一節。

## Open Questions

`spec` 寫規格時發現、還沒人答的題。屬於某則 story 的寫在那則的 `#### Question`，其餘（範圍、角色、Boundaries）寫在這裡，
寫法相同；沒有就寫「（無）」並接一句為什麼空。

```markdown
- Q-2：到期日當天申請續借算不算「到期前」
  - **影響**：AC-2.1 的前置狀態定不下來
  - **該問誰**：館長
```

| 欄位 | 寫什麼 |
| --- | --- |
| `- Q-<n>：` | 要問的事，一句話；題號暫時 |
| `**影響**` | 什麼定不下來（哪條 FR、AC、story） |
| `**該問誰**` | `### 核心關係人` 表裡的某個關係人 |

什麼時候加一題、掛在哪、答掉怎麼處理：`../rules/questions.md`。

---

## 沒有腳本檢查的規則

下面幾條 `check_spec.py` 看不到，寫的人自己守、審的人特別看：

- 「該問誰」指向 `### 核心關係人` 表內的人
- 同一個角色整份只用一個名字
- 每則 story 的獨立驗證方式指得出 AC；邊界情況的每一行指得出 AC、Question 或 `intent.md`
- `**另外依賴**` 那一行指的 FR 存在
- FR 編號不重複——重複的 `**FR-1**` 會被併成一條，覆蓋率看起來剛好對上
- AC 的 Given／When／Then 三行齊全——它只比對 `AC-<n>.<m>` 的編號有沒有 tag，不看底下寫了什麼
- AC 的 Given／When／Then 與 `.feature` 的場景一致
- 每條 FR／AC 都來自 `intent.md`（`../rules/traceability.md`）
