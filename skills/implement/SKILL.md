---
name: implement
description: >
  照 `tasks.md` 的票一張一個 session 做到綠：這張票涵蓋的每條 AC 先寫一個打在 seam 上、會紅的驗收測試，
  規則先寫會紅的單元測試，再寫最少的產品程式碼讓它綠、在綠燈下整理，跑專案的驗證閘門，勾掉票節的驗收條件、
  一張票一個 commit。不改 `spec.md`、不改 `plan.md`、不改斷言去遷就程式碼。SDD 七步流程的 implement 步驟。
  觸發詞：「做第 N 張票」「開始實作」「implement 03」「把這張票做綠」「照 plan 做」「下一張票」。
  English: implement ticket N, make the ticket green, work the plan, test first, next ticket.
disable-model-invocation: true
---

# implement — 一張票，從紅到綠

| | |
| --- | --- |
| **職責** | 把一張票做到綠：每條 AC 的驗收測試與每條規則的單元測試先紅，最少的程式碼轉綠，綠燈下整理，閘門綠，勾驗收條件、commit |
| **讀** | `tasks.md`（開頭三行與這張票的 `### <票號>` 票節）、`spec.md`（這張票的 FR／AC）、`plan.md`（技術決定、三份設計與執行計畫）、`contracts/api.yaml` 與 `contracts/database.dbml`（這張票的 operation 與表）、專案的架構文件 |
| **寫** | 產品程式碼、測試、`api/openapi.yaml` 與 migration、`tasks.md` 裡這張票的票節（勾選、`**檢查點**:`、`#### 缺口`） |
| **上游** | `plan`（票切好之後） |
| **下游** | `verify <票號>`（同一張票，新的 session） |
| **不做** | 不改 `spec.md`、不寫 `plan.md`、不改 `tasks.md` 裡這張票的票節以外的任何一行、不做 `plan.md` 的技術決定沒做的設計決定、不合回主線（`review` 通過之後才合） |

**外迴圈先紅，內迴圈先紅，然後才寫程式。** 外迴圈是打在 seam 上的驗收測試，一條 AC 至少一個；內迴圈是 domain 與
use case 的單元測試。兩圈都先看到紅，寫的每一行才有理由。發現技術決定的洞就記下來，不順手補。

## When to Use

- `tasks.md` 切好了，要做第一張（或下一張 Blocked by 都完成了的）票
- 幾張票同時做，每張各開一個 session 與 worktree
- `verify` 或 `review` 退回這張票，要補上它們點名的地方

## Skill Boundaries

| 情況 | 改用 |
| --- | --- |
| `plan.md` 沒有技術決定（seam、埠、契約） | `plan` |
| 要改 operation、`components` 或表的形狀 | `plan`（改 `contracts/api.yaml`／`contracts/database.dbml`）——本 skill 只照抄 |
| 還沒有 `tasks.md`；票之間的順序、要不要再切、哪幾張能同時做 | `plan` |
| 做完了，要確認每條 AC 都有測試保護、閘門真的綠 | `verify` |
| 要判斷 diff 有沒有做到、做多、偏離 plan；合回主線 | `review` |
| 要改規則或例子 | `/interview-me` 問需求方（答案進 `intent.md`）再跑 `spec`；本 skill 不碰 `spec.md` |
| `plan.md` 的驗收方式是 BDD | 照 `../../README.md`〈ai-bdd 層〉implement 那一列：場景就是這張票的驗收測試，其餘步驟不變。任何一條 `涵蓋 AC` 沒有對到的場景就停下：`.feature` 裡註解說跳過了那個例子 → 那是規格的洞，回報給使用者帶去 `/interview-me`、再跑 `/spec`；否則說先寫 `.feature`。不混用：一張票的驗收測試全是場景 |

## References

- `../plan/references/tasks-format.md` — 票的欄位，驗收條件為什麼要能失敗，驗收測試怎麼帶 AC 編號，接合點與同時跑
- `../plan/references/tech-format.md` — `plan.md` 的技術決定各節裝什麼
- `../data-models/references/data-format.md` — `## Domain Model` 與 `contracts/database.dbml` 裝什麼
- `../plan/references/design-format.md` — `## API 契約` 與 `contracts/api.yaml` 裝什麼
- 專案自己的架構文件（分層、轉換、錯誤分類都照它，本 skill 不另訂）
- 紅綠重構與「一次一個」借自 addyosmani `incremental-implementation`、`test-driven-development`，見 `RESOURCES.md`

---

## Prerequisites (Ask user)

1. **哪一張票**：`implement <票號>`。沒帶就取主線 `tasks.md` 裡第一張 Blocked by 都完成了（`../plan/references/tasks-format.md`〈完成〉）、
   自己還沒完成、也還沒有 `ticket/<票號>` branch 的票（有 branch 就是有人在做或等 verify／review），講出來讓對方改。
   被退回的票直接 `implement <票號>`，在它的 branch 上做
2. **驗收方式**：`plan.md` `## Testing Decisions` 沒有 `**驗收方式**` 那一行（改版前寫的 plan）→ 停下，請使用者跑 `/plan` 補上——
   不然專案明明有 `.feature` 也會被當成 TDD 做
3. **驗證閘門**：依序找票節 `**驗證**`（寫「（問使用者）」不算）→ `plan.md` `## Commands` → 專案 README／Makefile
   → 問——「做完」的定義就是這個命令綠，不能猜
4. **檢查點**：這張票上方有 `**檢查點**`、票節卻沒有 `**檢查點**:` 那一行、開工說明也沒帶來 → 在主線上照檢查點
   跑一次（已完成的票的驗收測試、閘門），結果給使用者看，點頭才開工，並把那一行寫進票節。一波只跑一次
   （`../plan/references/tasks-format.md`〈檢查點〉）

- NEVER: `plan.md` 沒有技術決定時開始——seam、埠的形狀、錯誤分類都在那裡；沒有它，這一步會自己設計出沒有測試驗得到的東西
- MUST: 一個 session 一張票——撿起票的人只看過票節與 `plan.md`，這是 `plan` 切票的上界
- MUST: 一張票一個 branch，名字固定 `ticket/<票號>`（`verify`、`review` 靠它找票），不直接 commit 到主線——審過的才進主線，合回是 `review` 的事
- SHOULD: 跟別張票同時做時一張票一個 worktree；跟正在做的票有共同的 `爭用` 接合點、或兩張都要新建同一個東西，就不要同時開
- MUST: 開工時工作區乾淨；一張票一個 commit，只 stage 這張票動到的檔——合回與回滾都以它為單位

---

## Process

| 步驟 | 做什麼 | 產出 |
| --- | --- | --- |
| 1 | 讀票 | 知道這張票要哪幾條 AC 變綠、測在哪一層 |
| 2 | 測試先紅 | 每條 `涵蓋 AC` 一個紅得對的驗收測試；契約搬進專案 |
| 3 | 轉綠 | 一次一條 AC：規則的單元測試先紅，最少的產品程式碼讓兩圈都綠 |
| 4 | 綠燈下整理 | 整理過、仍全綠的程式碼；沒有要整理的寫「無」 |
| 5 | 這張票綠，閘門綠 | 兩個命令的結果與測試數 |
| 6 | 收尾 | 票節勾選與缺口、釘住暫定行為的測試、commit |

每一步 DELEGATE 的 skill（讀它的 `SKILL.md`、照它做完再回來；它們的產物格式以本 skill 為準）：

| 步驟 | DELEGATE | 什麼時候 |
| --- | --- | --- |
| 1 | `../context-engineering/SKILL.md` | 開工時：只載入這張票需要的檔與規則，不整包讀 |
| 2、3 | `../test-driven-development/SKILL.md` | 每個測試都先紅；修 bug 的票照它的 Prove-It |
| 3、4 | `../incremental-implementation/SKILL.md` | 一次一條 AC、每一小步都跑測試，不一次寫完 |
| 2、3 | `../api-and-interface-design/SKILL.md` | 票節有 `**契約**`、要實作 operation 或埠時：照 `contracts/` 的形狀，錯誤與命名照它 |
| 3 | `../source-driven-development/SKILL.md` | 用到框架或 library 的 API 時：先查官方文件，不憑記憶寫 |
| 3、4 | `../doubt-driven-development/SKILL.md` | 碰到 `plan.md` 沒定、不得不做的非顯然決定（暫定行為、技術細節）時：先用新的 context 反駁一次再定 |

### 1. 讀票

產出：無，只讀——知道這張票要哪幾條 AC 變綠、各測在哪一層、碰哪些檔

- `tasks.md` 的 `### <票號>` 票節：交付的行為、`涵蓋 AC`、內迴圈的單元測試、驗收條件、`**驗證**`
- `plan.md`：`## Implementation Decisions`、`## Testing Decisions`、`## Project Structure`、`## Code Style`——動哪些模組、
  埠的形狀、seam 在哪層、每個 AC 在哪層測、程式碼放哪、長什麼樣
- `plan.md` 三份設計裡這張票碰的部分：`## Domain Model` 的聚合與不變條件、票節 `**資料表**` 在 `contracts/database.dbml`
  的表、`**契約**` 在 `contracts/api.yaml`（或 `## API 契約` 的程式碼層契約）的 operation
- `spec.md`：只讀這張票的 FR 與 AC，看規則的原話
- 這張票的 `**待決**`：照暫選的那邊做，不另選；有行為的用測試釘住（答案翻盤時是測試變紅，不是行為悄悄變）；
  回報裡列出來，讓使用者帶去 `/interview-me`
- `Blocked by` 各票節 `#### 缺口` 裡點名這張票的列（「留給 03」）——前一個 session 的猜測，用這張票的第一個紅驗證，不直接信
- 改既有 feature 的票（`spec.md` 有 `**基於**`）：另讀**接合點或模組跟這張票重疊的所有舊票**的 `#### 缺口`——包括
  `specs/sleeping/<基於括號裡的交付目錄>/tasks.md` 裡上一次交付的票（只讀）
- 被 `verify` 或 `review` 退回時：先讀票節裡它們記的那一行，只補它點名的地方

沒有 `涵蓋 AC` 的票（前置整理）：第 2 步用驗收條件寫的單元測試當紅，第 5 步只跑閘門。

### 2. 測試先紅

產出：每條 `涵蓋 AC` 至少一個驗收測試，打在 `plan.md` 的 seam 上（測試層級表標了別層的，打在那一層），名稱帶 AC 編號
（`../plan/references/tasks-format.md`〈驗證〉）；有 `contracts/api.yaml` 時 `api/openapi.yaml` 與重新產生的碼

- 測試的 Given／When／Then 照 AC 的原話：值照抄 AC 的例子，不另挑；AC 的日期沒寫年份時用 `plan.md` `## Testing Decisions` 的測試時鐘
- Given 的前置狀態要真的影響結果：期望值是成立、成功、存在時，想一下「一律回成立」的實作會不會也綠——會就補一個斷言或例子讓它紅
- **紅得對**：失敗在斷言或產品行為上——「期望到期日 10/8，得到零值」。編譯錯誤、import 錯誤、路由 404 都不算：
  那只證明接線不存在，不是這張票的紅。為了紅得對而寫的空型別、回零值的空殼、**回錯誤**的 handler 空殼算接線，不算產品程式碼。
  產品程式碼丟的例外算紅，但 Then 的斷言沒跑到——轉綠後照零值例子做一次突變驗證
- MUST: 沒看到紅就不寫程式——一寫就綠的測試，斷言沒抓到這張票要做的事
- 全部驗收測試都紅得對了才進第 3 步——測試層沒對齊就改產品程式碼，綠了也說不出是哪個斷言在保護它
- 例外：**零值例子**（期望值剛好是零值，起點就綠）可帶著綠進第 3 步；轉綠後做一次突變驗證——把產品程式碼改壞，
  看它變紅——回報寫出改壞了什麼、怎麼變紅
- 修 bug 的票：先寫重現 bug 的測試、看它因為對的原因紅、commit，之後不改這個測試

**契約從 `contracts/api.yaml` 搬進來**（票節有 `**契約**`、同目錄有 `contracts/api.yaml` 時；程式碼層契約沒有要搬的，埠照它的方法寫）：

- 把那幾個 operation 與它們用到的 `components` 從 `contracts/api.yaml` 照抄進 `api/openapi.yaml`，再重新產碼
- 前面的票已搬進的 component：跟 `contracts/api.yaml` 一樣 → 不再搬；不一樣 → 記進票節 `#### 缺口`、停下回報，交回 `plan`
- MUST NOT: 搬的時候改形狀（欄位、型別、必填、狀態碼、錯誤碼）——在 `api/openapi.yaml` 改了，`contracts/api.yaml` 與專案的契約從此分家而沒有人發現。
  要改就記進 `#### 缺口`、停下回報：`plan` 再跑時改好 `contracts/api.yaml` 再搬；屬於需求的才進 `## 缺口` 交回 `spec`
- 票節有 `**資料表**` 時，migration 照 `contracts/database.dbml` 裡那幾張表寫：欄位、型別、約束、索引一樣，`note` 與 `Note` 不進 migration。
  它是產品程式碼，第 3 步 repository 需要時才寫；要改表的形狀同上，回 `plan`

### 3. 轉綠

產出：每條 `涵蓋 AC` 的驗收測試綠、背後規則的單元測試綠，規則在 domain

一次一條 AC，照 `涵蓋 AC` 的順序：

1. 這條 AC 背後的規則先寫一個會紅的單元測試（`plan.md` 測試層級表的「內迴圈」欄；有分支的規則寫成 table-driven），看它紅
2. 寫最少的產品程式碼讓單元測試綠，規則放 domain
3. 接到 seam，讓這條 AC 的驗收測試綠；跑一次前面已綠的，沒有被改壞
4. 下一條

- MUST NOT: 在 handler、mapper、presenter 裡放規則。判準：刪掉這段，哪個 domain 單元測試會紅？沒有，它是接線；有，它放錯層了
- MUST NOT: 改測試的期望值、刪測試、跳過測試讓它綠——紅的時候改程式，不改斷言。期望值錯了是規格的洞，記進 `#### 缺口`、停下回報
- 第 3 步只補目前這個紅需要的程式碼；看到下一條 AC 也需要的東西，等做到那一條再寫

### 4. 綠燈下整理

產出：整理過、仍全綠的程式碼；沒有要整理的就跳過，回報寫「無」

- 在全綠的保護下整理這張票留下的重複、轉換與支撐層；每改一步跑一次，紅了就退回上一步
- 只整理這張票碰過的程式碼；別處的壞味道記進 `#### 缺口`，不順手改

### 5. 這張票綠，閘門綠

產出：下面兩個命令的結果與各自的測試數，寫進回報

```bash
<票節驗證：這張票的驗收測試>    # 例 go test -count=1 ./test/acceptance/ -v -run 'AC_1_1|AC_1_2'
<票節驗證：閘門>                # 例 make verify
```

- MUST: 數輸出裡名稱（TDD）或 tag（BDD）帶 `涵蓋 AC` 編號的測試，逐條對上 `涵蓋 AC`；runner 印的總數不算——`node --test` 會把沒選中的檔也算成通過的測試，tag 運算式的「或」寫錯會選到 0 個場景，兩種都照樣 exit 0
- MUST: 兩個都綠才算做完——閘門含 fmt、產碼過期、lint、`-race`，任一項紅而只回報「測試綠了」是這一步最常見的「完成」謊言
- 新的埠要讓產碼工具產一次，否則「generated code is stale」

### 6. 收尾

產出：`tasks.md` 這張票的票節（勾選、`#### 缺口`）、釘住暫定行為的測試、這張票的 commit

**勾驗收條件與 `**驗證**`**

- 只勾驗過的——要寫得出是哪個測試驗的，沒有測試就不勾；`**驗證**` 的手動項要使用者看過才勾
- `**驗證**` 的閘門那格不勾：`review` 合回時在合併後的程式碼上綠了才勾。第 5 步的閘門結果寫進回報

**暫定行為**（票節或 `plan.md` 的 `## 缺口`、`spec.md` 的洞，以及實作時才發現、規格沒說、不得不選一個的邊界）

- 先在 `spec.md` 找一次——FR 原文或 AC 例子已經回答的，照它做，不是暫定
- 只能選不跟任何 FR、AC 衝突的那一個
- 記進票節 `#### 缺口`，選一個，**用一個測試釘住**，註解寫明它是暫定、等哪一題（引題目原文或 `#### 缺口` 那一列）——
  沒釘住的暫定行為會在答案出來之後被當成規格

**技術細節**（`plan.md` 沒寫的：時鐘放哪個 package、時區住哪一層）

- 照專案的架構文件推得出來的，照做，不算設計決定
- 推不出來的照暫定行為處理；`plan` 再跑時補成技術決定；屬於需求的才進 `## 缺口` 交回 `spec`

**接合點核對**——各記一列進 `#### 缺口`，讓 `plan` 補上或收回，不必等合回撞到

- 列了 `爭用` 的檔，那段邏輯實際落在別的檔：列的是哪個檔、實際在哪個檔
- 這張票動到、別張票也會動、但票節與 `tasks.md` 都沒列的檔：「沒列到的接合點：<檔>（<種類>）」
- 列了卻根本沒動的：「列了沒動：<檔>」

**commit**：只 stage 這張票動到的檔，一張票一個 commit；被退回後補的改動 `amend` 進同一個 commit（票在自己的 branch 上，
還沒進主線）。commit 訊息本文每條 `涵蓋 AC` 一行，寫保護它的測試與第 2 步看到的紅——`verify` 在新的 session 只讀得到這裡；
被退回後補的改動動到哪條 AC 的測試，amend 時就改寫那一行（`git log -1 --format=%B > <暫存檔>`、改那一行、`git commit --amend -F <暫存檔>`；不開編輯器，也不用 `--no-edit`），
不然 `verify` 會信一行過期的證據：

```text
AC-1.1 ← TestAC_1_1_到期日：紅在斷言，期望 10/8 得到零值
AC-1.2 ← TestAC_1_2_休館順延：零值例子；突變驗證：拿掉順延，期望 10/9 得到 10/8
```

### 不越界

- MUST NOT: 改 `spec.md`、`plan.md`；`tasks.md` 只改這張票票節裡歸 `implement` 的行（`../plan/references/tasks-format.md`〈誰寫哪幾行〉）——
  在 implement 改掉驗收條件，等於沒有人同意過那條規格；同時做的 session 各寫各的票節才不互相覆寫
- 例子跟規則打架、規則有洞、少一個邊界：記進票節 `#### 缺口`、回報，照現在的規格做。設計的洞由 `plan` 再跑時補上；
  屬於需求的才進 `## 缺口` 交回 `spec`
- 前面的票寫的程式碼可以改——這張票需要時就改，條件是那些票的測試照樣綠。改不動、或改了會讓 `plan.md` 的技術決定不成立 →
  記進 `#### 缺口` 回報，不改那張票的驗收條件或票節
- 前面的票的測試寫的是被 `spec.md` 修訂推翻的規則（改既有 feature 時常見）：

  | 推翻了什麼 | 怎麼做 |
  | --- | --- |
  | 只有測試名或註解（期望值照新規則仍成立） | 改名、改註解，期望值不動；這張票的 `#### 缺口` 記一列 |
  | 期望值也是（新規則下它該紅） | 這張票的驗收條件本來就要改掉它：照新規則改期望值，先看它紅、再讓它綠；`#### 缺口` 記一列哪張票的哪個測試 |

## Outputs

| 檔 | 哪一步寫 | 格式在哪 |
| --- | --- | --- |
| 驗收測試與單元測試 | 2、3 | `plan.md` `## Testing Decisions`；名稱帶 AC 編號見 `../plan/references/tasks-format.md`〈驗證〉 |
| 產品程式碼（這張票穿過的每一層） | 3、4 | `plan.md` `## Project Structure`、`## Code Style`；專案的架構文件 |
| `api/openapi.yaml`（plan 寫了 OpenAPI 契約時） | 2 | 照抄 `contracts/api.yaml` |
| migration（票節有 `**資料表**` 時） | 3 | `contracts/database.dbml` |
| `tasks.md`——只改這張票的票節 | 前置確認 4、6 | `../plan/references/tasks-format.md` |

## Verification

交回前逐項確認；任何一項答「否」就不交——修好，或在回報裡明說哪一項沒過：

- [ ] 每條 `涵蓋 AC` 有驗收測試、名稱帶它的編號；寫程式前看過它紅得對（斷言或產品行為，不是編譯錯誤或 404）；零值例子有突變驗證
- [ ] 每條有分支的規則的單元測試先看過紅；handler、mapper、presenter 裡沒有規則
- [ ] 這張票的驗收測試綠、閘門綠，兩個命令、結果與測試數都在回報裡，測試數不是 0
- [ ] 沒有為了變綠而改期望值、刪測試或跳過測試
- [ ] `spec.md`、`plan.md` 沒有被改；`tasks.md` 的 diff 只落在這張票的票節；票節只勾了有測試驗過的驗收條件
- [ ] 每個暫定行為都有一個測試釘住，註解寫明等哪一題的答案
- [ ] 有 `contracts/api.yaml` 時，`api/openapi.yaml` 裡這張票的 operation 與 `components` 跟它一致；migration 跟
  `contracts/database.dbml` 一致；要改形狀的記進了 `#### 缺口`，沒有在專案裡改
- [ ] 這張票是自己 branch 上的一個 commit，只含這張票動到的檔，本文每條 `涵蓋 AC` 一行看過的紅；這個 session 只做了一張票

## After Completion

告訴對方這幾件事：

1. 票號、每條 `涵蓋 AC` 各由哪個測試保護、各自看過的紅是什麼（`verify` 照這一條對帳）
2. 這張票的驗收測試與閘門的命令、結果、測試數
3. 新增了哪些檔、動了哪一層（一句話，不是檔案清單）
4. 票節勾了哪幾條、哪一條沒勾與為什麼；票節 `#### 缺口` 記了什麼；暫定的決定各被哪個測試釘住

下一步 `/verify <票號>`，開一個新的 session。
