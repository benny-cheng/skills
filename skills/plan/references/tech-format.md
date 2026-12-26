# `plan.md` 技術決定的骨架

照抄即可。讀這份的時機：`plan`〈設計〉，seam 確認過、準備寫技術決定的時候。

技術決定接在 `## Overview` 之後、`## Domain Model` 之前，七節，順序固定（整份的順序見
`plan-format.md`）。它回答「用什麼做、怎麼驗」；要做成什麼在 `spec.md`，聚合、表、API 契約在三份設計
（`../../data-models/references/data-format.md`、`design-format.md`，表與 OpenAPI 本身在 `contracts/`），怎麼排、哪裡危險、能不能並行在 `plan.md` 的執行計畫。

```markdown
## Tech Stack
## Commands
## Project Structure
## Code Style
## Boundaries
## Implementation Decisions
## Testing Decisions
```

空著的節保留標題，寫為什麼空（「（無）——還沒有程式碼」）；空清單與沒想過在檔案上長得一樣。

---

## 技術決定怎麼寫

上面骨架七節的寫法。

**每份 `plan.md` 自成一體。** `## Tech Stack`、`## Commands`、`## Project Structure`、`## Code Style`
跟這個 feature 無關，每份照樣寫——讀者不必去翻別的檔。專案自己有這些文件（`CLAUDE.md`、
`docs/ARCHITECTURE.md`、Makefile）時照它們寫，標 `← 專案 <路徑>`；有 `docs/TECH.md`（前面的 feature
做完時 `ship` 寫的現況）就從它抄過來，逐條確認現在還成立再寫，標 `← 專案 docs/TECH.md`。這次
要改的條目照常標它自己的來源——`ship` 做完時照它更新 `docs/TECH.md`。它們是寫的當下的快照：專案之後改了，舊的 `plan.md` 不會跟著改。

**技術決定改了要留紀錄**：票已經切出去之後，任何動到 seam、介面、schema 的改動都在 `plan.md` 的
`## Further Notes` 記一列（日期、改了什麼、為什麼）——實作者可能已經照舊的做了一半。

## 來源標記：四選一

`## Tech Stack`、`## Commands`、`## Project Structure`、`## Code Style` 的每一條、
`## Boundaries` 三張清單的每一條、
`## Implementation Decisions` 的每條決定、`## Testing Decisions` 的 Seam 決定與框架，
行尾都要標來源，四選一：

| 標記 | 意思 |
| --- | --- |
| `spec <章節或編號>` | 同目錄 `spec.md` 這樣寫：指它的章節（`← spec Boundaries`）或編號（`← spec NFR-1`、`← spec FR-3`） |
| `專案 <路徑>` | 從專案既有的檔讀來的事實（`← 專案 Makefile`、`← 專案 docs/ARCHITECTURE.md`）——Commands、Project Structure、Code Style 多半是這種 |
| `使用者 <日期>` | 使用者在 `plan` 這一步直接答的技術選擇（seam 與其他技術題、要不要並行）；代演時寫 `代演 <角色> <日期>（待 <誰> 驗收）`。**比 `推論` 優先**——問得到就問、標這個。答的若是**需求**（某條規則該怎麼做）而不是技術選擇，不收：寫進 `## 缺口` 交回 `spec` |
| `推論` | 以上都不是，是從別的地方推導出來的 |

寫法：行尾加 `← <標記>`，例如：

```markdown
- **動哪些模組**：只新增借閱模組；讀者證驗證沿用既有的讀者證系統 ← spec Boundaries
```

MUST: 這個標記不是裝飾。少了它，「這個決定是從某條 FR 或某題答案推出來的」跟
「這個決定是寫的人順手定的」在 `plan.md` 上長得一模一樣——完整範例見本文最後的
〈範例：技術決定〉。整份文件的來源欄全是 `推論` 時，代表 seam ASK 的技術題沒有真的
問過。`推論` 可以用，但每一條同時列進 `plan.md` `## Further Notes` 的「推論的技術決定」。

**已知缺口**：技術決定的來源標記目前沒有 script 檢查——`check_spec.py` 只讀 `spec.md`，不讀 `plan.md`。
等 `review` 做鏈稽核時接手。

`## 缺口` 與 `## Further Notes` 不在這條規則的範圍內——它們記的正是還沒有來源的東西。

`## Testing Decisions` 只有 **Seam** 的決定在範圍內，**「每個 AC 的
測試層級」那張表不在**——它的單位是 AC，不是決定，而且它的標記永遠只可能是
`推論`：沒有任何 PRD 或澄清答案答得出「這條 AC 需不需要資料庫」。一格永遠
同一個值就沒有鑑別力，鑑別力正是下面這條 MUST 說這個標記存在的理由。

在範圍內的那條 **Seam** 決定，標記寫在那張表的 `來源` 欄，只寫標記本身、
不加 `←`——那一欄就是「行尾」在表格裡的位置。

唯一的豁免：**值本身就是在宣告「這裡沒有東西」（不論後面有沒有接一句為什麼
空），那就已經說明了來源狀態**——「沒問過」、「（無資料）」、「（無）」都是
這種值，不再疊 `←` 標記。其餘每一欄都要標。


---

## Tech Stack

四個具名區塊，每條照樣標來源：

```markdown
## Tech Stack

**語言與框架**
- Go 1.23，驗收測試用 `go test` ← 使用者 2026-09-15

**主要依賴**（名字與版本）
- oapi-codegen v2.4，從 `api/openapi.yaml` 產 HTTP 介面 ← 專案 go.mod

**不准引入的依賴**
- 不引入需要商業授權的套件 ← 使用者 2026-09-15

**既有資產要沿用的**
- HTTP 層沿用既有的 chi router，不另起一套 ← 推論
```

**跟 `spec.md` 的 `## Boundaries` 怎麼分邊：限制的來源在不在我們的控制範圍內。** `spec.md` 的那一節是需求方定的業務限制，這裡是技術上的規矩。

| 這一條 | 進哪一節 |
| --- | --- |
| 館務會議否決自助借還書機 | `spec.md` `## Boundaries`——外部決定的，我們改不了 |
| 縣裡的讀者證系統只開放查詢介面 | `spec.md` `## Boundaries`——外部既成事實 |
| 不准引入需要授權費的套件 | `## Tech Stack`——我們自己的規矩 |
| 沿用既有的 router 不另起 | `## Tech Stack`——我們自己的選擇 |

判準是**誰有權改它**，不是它有多硬。外部限制改不了，只能記下來；自己的偏好
改得了，所以要寫清楚「現在的決定是什麼」，讓下一個人知道破例要先問誰。

MUST NOT: 在這一節寫「已經決定好的技術事項」——那是 `## Implementation Decisions`。
判準：這一條是在說**這個 feature 要怎麼做**（決定），還是在說**任何做法都不准
越過的線**（偏好與禁令）？

## Commands

完整、可以直接貼進終端機的命令，帶旗標，不是工具名：

```markdown
## Commands

- 建置：`go build ./...` ← 專案 Makefile
- 單元測試：`go test -race ./internal/... ./pkg/...` ← 專案 Makefile
- 跑驗收測試：`go test -count=1 ./test/acceptance/ -v -run '<AC 篩選，用 | 分隔>'` ← 專案 Makefile
- 閘門：`make verify` ← 專案 Makefile
- 產碼：`make gen` ← 專案 Makefile
```

`跑驗收測試` 要寫出 runner 的篩選語法（「或」怎麼寫），並帶會**逐個印出測試名稱**的旗標——寫錯的篩選常常
選到 0 個測試、照樣成功結束，而 runner 印的總數靠不住（`node --test` 會把沒選中的檔也算成通過），要數的是名稱。
驗收方式選 BDD 時，這一行是場景 runner 加 tag 運算式（`@example-1.1 or @example-1.2` 這類，「或」照那個 runner 的語法），
`## Tech Stack` 列出這個 runner。閘門跑的是建置、單元測試與**主線上已存在的**驗收測試——還沒做的票還沒有測試，
不會讓閘門紅。閘門的每一段都要**能失敗**：只印結果的檢查
（`gofmt -l .` 有檔沒排版也照樣 exit 0）要包成會失敗的形式（`test -z "$(gofmt -l .)"`）。專案的閘門
找得到、但在這個環境跑不起來時，照寫它（標來源），另寫一行 `替代閘門（本環境）` 標 `← 推論`，並在
`## Further Notes` 記為什麼——這行只為這次的環境寫，`ship` 不把它寫進 `docs/TECH.md`。
`跑驗收測試` 與 `閘門` 兩行一定要有——`plan` 的 Step 4 把它們抄進每張票的 `**驗證**`，`implement`
照著跑。專案裡找不到閘門命令就寫「（沒有——要問使用者）」，並在 `## 缺口` 記一條；
不要猜一個看起來合理的命令。

## Project Structure

程式碼、測試、文件各住哪，一行一個目錄加一句話。只寫這個 feature 會碰到、或新程式碼該放的
那幾層：

```markdown
## Project Structure

- `internal/domain/` → 業務規則，不依賴任何框架 ← 專案 docs/ARCHITECTURE.md
- `internal/application/` → use case 與埠 ← 專案 docs/ARCHITECTURE.md
- `internal/interfaces/http/` → handler、mapper、presenter，只做轉接 ← 專案 docs/ARCHITECTURE.md
- `test/acceptance/` → 驗收測試，打在 seam 上 ← 專案 docs/ARCHITECTURE.md
```

## Code Style

命名與格式的慣例，**加一段專案裡真實的程式碼當例子**——一段真的程式碼勝過三段描述。
例子從專案既有的檔挑，標它的路徑；不要為了示範自己寫一段。

```markdown
## Code Style

- 錯誤包成 `apperrors.Error{Kind, MessageKey, Where}.Wrap(err)`，不直接回傳底層錯誤 ← 專案 internal/application/errors/
- 介面命名用角色名（`VersionService`），不加 `I` 前綴 ← 專案 internal/application/port/in/

例子（`internal/application/usecase/query/get_version.go`）：

    func (h getVersionHandler) Handle(ctx context.Context, _ GetVersion) (GetVersionResult, error) {
        v, err := h.versions.Version(ctx)
        if err != nil {
            return GetVersionResult{}, apperrors.Error{
                Kind:       apperrors.KindUnavailable,
                MessageKey: "version.unavailable",
                Where:      "usecase.GetVersion",
            }.Wrap(fmt.Errorf("read build version: %w", err))
        }
        return GetVersionResult{Value: v}, nil
    }
```

專案是全新的、還沒有任何程式碼時，例子寫「（無——還沒有程式碼）」，慣例照 `## Tech Stack`
的語言社群慣例寫並標 `← 推論`。

## Boundaries

三張清單。**這一節等於每個 feature 自帶一份 agent 約束**。

```markdown
## Boundaries

**總是要做**
- 到期日一律用日曆日計算，不帶時刻 ← 使用者 2026-09-15

**要先問**
- 動到既有讀者證系統的介面 —— 問館長 ← 推論（那是縣裡已上線的系統）

**絕對不做**
- 加入自助借還書機相關的任何流程 ← spec Boundaries（館務會議否決）
```

**三個分類的判準是誰承擔後果：** 自己做、問了再做、做了要負責的事不做。

| 分類 | 意思 | 判準 |
| --- | --- | --- |
| `總是要做` | 不用問就照做 | 做錯的後果落在這個 feature 內，而且改得回來 |
| `要先問` | 可以做，但動手前要有人點頭 | 做錯會影響這個 feature 以外的東西 |
| `絕對不做` | 不論理由 | 已經有人否決過，或後果不可逆 |

MUST: 每一條照樣標來源。`要先問` 的條目要寫**該問誰**——寫「要先問」而不寫問誰，
等於把一件事掛起來而沒有人接。該問誰要指向 `spec.md` `### 核心關係人` 表裡的某個關係人才算數（`../../spec/references/spec-format.md`
〈Document Overview〉），**不要在這裡抄一份**。

MUST NOT: 把 `spec.md` `## Out of Scope` 裡「不做」的能力搬進 `絕對不做`。
兩者不同：Out of Scope 是**這次不做**，`絕對不做` 是**做了要負責**。
下一期可能會做的東西進 Out of Scope；下一期也不准做的才進這裡。

**空著的分類保留標題並寫為什麼空。** 三張清單都空的 feature 是存在的（純查詢、
沒有副作用），但那要寫出來——空清單與沒想過在檔案上長得一樣。

```markdown
**絕對不做**
（無）——這個 feature 是純查詢，沒有做了要負責的副作用
```

## Implementation Decisions

已經決定好的技術事項。每一條都要指得出理由，不准憑空——`推論` 合法，但推論
本身要指得出是從什麼推來的。標記寫法見 `## 來源標記：四選一`。

**動哪些模組**

| 模組 | 新增／修改 | 負責 | 不負責 | 來源 |
| --- | --- | --- | --- | --- |

`不負責` 寫最容易被誤以為歸它的那一兩件事，以及實際上歸誰（「不驗讀者證——那是讀者證系統」）。兩張票各自以為
某件事歸自己，就會各做一次；這一欄是切票時判斷「這件事該在哪張票」的依據。

- **介面**：那些模組對外的形狀（函式名、參數、回傳型別）、程式碼層的埠 ← <標記>
- **架構決定**：分層、交易邊界、同步或事件驅動 ← <標記>
- **互動**：跨模組的呼叫順序 ← <標記>

**架構圖**：執行時，請求從哪裡進來、經過哪些模組、碰到哪些外部系統。用文字畫（等寬字），不用圖片。

```
<入口：櫃台／網站／排程> → [<模組 A>] → [<模組 B>] → <外部系統>
                              │ <介面或 operation>
                              ↓
                           [<儲存>]
```

- 方框只能是上面「動哪些模組」表裡的模組、`## Tech Stack`／`## Boundaries` 裡的外部系統與儲存；圖上出現表裡沒有的模組，
  代表表漏了或圖多畫了，先對齊再往下
- 箭頭標它走的介面或 `operationId`，跟 `## API 契約`、「介面」那一條用同一個名字
- 它畫的是**執行時怎麼流**；`## 依賴圖` 畫的是**建構時誰先存在**——兩張不互相替代
- 只有一個模組、沒有外部系統時寫「（無）——只有 <模組>，沒有跨模組的流」

**重大決定的選項**：改起來貴的決定（架構、儲存方式、外部依賴、交易邊界）多寫三行——考慮過哪些選項、選了哪個、
其他的為什麼不選。只寫真的比較過的選項；沒有比較過就照實寫「只考慮過這一個」，不要事後補出幾個陪襯。

```markdown
- **架構決定**：<決定> ← <標記>
  - 選項：<A>｜<B>｜<C>
  - 不選 <B>：<為什麼>；不選 <C>：<為什麼>
```

**NFR 怎麼落地**：`spec.md` story 的每條 NFR 與 `## Boundaries` 裡的限制（含寫成 Always 的品質屬性），落成具體的處理方式。

| 情況 | 怎麼處理 | 守哪條 | 來源 |
| --- | --- | --- | --- |

- 一列一個情況（外部系統沒回應、資料要留多久、誰看得到什麼），`守哪條` 指回 NFR 或限制
- 沒有任何 NFR 要求、AC 也沒說的失敗情況（重試幾次、降級成什麼）**不在這裡定**——那是會被需求方看見的行為，寫進
  `## 缺口` 交回 `spec`；agent 自己定的重試與降級，就是沒人同意過的規格
- `spec.md` 沒有 NFR 時寫「（無）——`spec.md` 沒有非功能需求」

API 契約、schema、聚合不寫在這裡——它們各自是一節，`## API 契約`、`## Database Schema`、`## Domain Model`，見 `design-format.md` 與
`../../data-models/references/data-format.md`。

MUST NOT: 在這一節寫具體檔案路徑與程式碼片段——它們過期得比什麼都快。`plan.md` 的
`## Parallel Work` 接合點是例外：合回時要對著檔案解衝突，那裡必須寫路徑。
例外：prototype 產出的、比散文更精確地編碼了某個決定的片段（狀態機、schema、
型別形狀），可以內嵌並註明來自 prototype，只留決定的部分。

MUST NOT: 在這裡做新決定。推不出來的寫進 `## 缺口`（需求的洞，交回 `spec`）或
`## Further Notes`（留給 implement 的技術選擇），不要順手決定掉——那正是規格失效的方式。

## Testing Decisions

**驗收方式**：TDD ← 使用者 <日期>

- **TDD**：驗收測試寫成程式碼測試，名稱帶 AC 編號；`implement` 直接紅 → 綠 → 整理
- **BDD**：驗收測試是 `features/` 的可執行 `.feature`，場景 tag `@example-N.M` 就是 AC 編號；plan 寫完、implement 之前
  先寫 `.feature`（README〈ai-bdd 層〉），`implement` 再紅 → 綠 → 整理。`## Tech Stack` 要列場景 runner，不能寫成不准裝

選哪個是使用者在 seam ASK 答的技術選擇；沒問到就照專案現況（已有 `features/` 與 step definition → BDD，否則 TDD），標 `推論`。
任何一張票有了 `ticket/<票號>` branch 之後就不改——已完成的票的驗收命令是另一種寫法，`verify` 接不成一個命令。要換就開新的 feature。

**框架與位置**

- 驗收：`go test`，在 `test/acceptance/`，測試名稱帶 AC 編號 ← 專案 Makefile
- 測試時鐘：<AC 的日期沒寫年份、或規則看「今天」時，測試固定用哪一天、哪個時區；沒有就寫「（無）」>
- 單元：`go test`，table-driven，測試檔跟程式碼同目錄 ← 專案 docs/ARCHITECTURE.md
- 覆蓋率要求：<有就寫數字與來源；沒有就寫「（無）」> 

**Seam**（驗收測試打在哪一層）

| seam | 是既有的還是新的 | 為什麼是這一層 | 來源 |
| --- | --- | --- | --- |
| `application.WorkoutService` | 既有 | 規則全在 domain 與 application，HTTP 只是轉發 | 推論 |

判準見 `../SKILL.md`〈設計〉的〈決定 seam〉那張表，**不要在這裡抄一份**。
seam 一旦寫在這裡就會往下傳：implement 照著打，review 把沒人同意過的 seam
當成 finding。

**每個 AC 的測試層級**

一個 AC 一行；驗收測試的名稱帶這個編號。幾個 AC 會收成同一個 table-driven 測試時，編號寫範圍。

| AC | 內迴圈（unit） | 需要資料庫 |
| --- | --- | --- |
| 2.1 進度不可倒退 | 單調遞增判斷 | ✗ |
| 6.1 查詢回傳完整內容 | — | ✓ 要讀得到前一次寫入 |

`需要資料庫` 的判準：這個 AC 要驗的行為**本身跨越一次操作的邊界**嗎？
不是「有沒有資料要存」——多數 AC 在同一次操作內就驗完了。

`—` 代表沒有內迴圈（純轉發、純投影），那是正常的。

**Prior art**

專案裡已經有的同類測試，寫路徑與一句話。新測試跟著它們的形狀寫，不另創。

## 範例：技術決定

````markdown
## Tech Stack

**語言與框架**
- （無資料）——需求方沒有指定，技術選型由實作端決定

**主要依賴**（名字與版本）
- （無）——虛構教學專案，還沒有任何依賴

**不准引入的依賴**
- 不引入需要連外部服務的依賴，館裡網路只連縣網 ← spec Boundaries

**既有資產要沿用的**
- 讀者證驗證沿用縣裡已上線的讀者證系統，不另起一套帳號 ← spec Boundaries

## Commands

- （沒有——要問使用者）：虛構教學專案沒有建置與測試命令

## Project Structure

- （無）——還沒有程式碼

## Code Style

- （無——還沒有程式碼）

## Boundaries

**總是要做**
- 到期日一律用日曆日計算，不帶時刻 ← 推論

**要先問**
- 動到既有讀者證系統的介面 —— 問館長 ← spec Boundaries（縣裡已上線的系統）

**絕對不做**
- 加入自助借還書機相關的任何流程 ← spec Boundaries（去年館務會議否決）

## Implementation Decisions

**動哪些模組**

| 模組 | 新增／修改 | 負責 | 不負責 | 來源 |
| --- | --- | --- | --- | --- |
| 借閱 | 新增 | 借出、續借、算到期日、判斷名下有沒有逾期 | 驗讀者證有沒有效——那是讀者證系統；休館日由誰維護——沿用館裡既有的行事曆 | 推論 |
| 讀者證系統 | 不改 | — | 這次不動它的介面：改它是「要先問」且還沒問 | 推論 |

- **介面**：`算到期日(起算日, 休館日) -> 到期日`——從 FR-1 與 AC-1.1–1.3 推來：它們只拿起算日與哪幾天休館決定一個日期，沒有第三個輸入；FR-2 的續借拿原到期日當起算日呼叫同一個 ← 推論
**架構圖**

```
館員（櫃台） ──lendBook／renewLoan──→ [借閱] ──查讀者證有沒有效──→ 讀者證系統（縣裡，不改）
                                        │
                                        ├──讀休館日──→ 館裡既有的行事曆
                                        ↓
                                  [館內關聯式資料庫]
```

- **架構決定**：借閱紀錄存在館內的關聯式資料庫 ← 推論
  - 選項：館內關聯式資料庫｜雲端資料庫｜沿用手寫登記本的掃描檔
  - 不選雲端資料庫：館裡網路只連縣網，不能接外部服務（spec Boundaries）；不選掃描檔：FR-3 要查同一位讀者的其他借閱，掃描檔查不了

**NFR 怎麼落地**

| 情況 | 怎麼處理 | 守哪條 | 來源 |
| --- | --- | --- | --- |
| 借閱已歸還 | 紀錄保留一年以上再清，不在歸還時刪 | NFR-2 | 推論 |
| 讀者證系統沒有回應 | （不在這裡定）——要讓館員先借出還是拒絕借出，是需求方的決定：`## 缺口` 一列交回 `spec` | — | — |

## Testing Decisions

**Seam**（驗收測試打在哪一層）

| seam | 是既有的還是新的 | 為什麼是這一層 | 來源 |
| --- | --- | --- | --- |
| `application.借閱` | 新 | 借還書原本只有手寫登記本，沒有既有 seam 可掛；FR-1（到期日）與 FR-2、FR-3（續借與拒絕續借）在這裡合流，一個 seam 覆蓋兩則 story 的全部 AC——比只打 `算到期日` 高一層（不然漏掉 FR-3 那條分支），比櫃台與網站畫面低一層（不必為了驗收多開一個假物件） | 推論 |

**每個 AC 的測試層級**

| AC | 內迴圈（unit） | 需要資料庫 |
| --- | --- | --- |
| 1.1–1.3 到期日邊界（平日／遇休館／連續休館） | 起算日加 14 天再跳過休館日 | ✗ 休館日用假物件餵 |
| 2.1 續借延 14 天 | — | ✓ 要讀到借書時前一次寫入的到期日 |
| 3.1 有逾期就拒絕續借 | 名下有沒有逾期的判斷 | ✓ 要讀到同一位讀者其他借閱的紀錄 |

**Prior art**

（無）——虛構教學專案，沒有既有同類驗收測試可比照，新測試不套用任何既有形狀。

（`## Domain Model` 之後各節略，見 `design-format.md` 與 `plan-format.md`）
````
