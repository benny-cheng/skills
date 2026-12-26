---
name: review
description: >
  一張票 verify 過了，review 用新的 context 判斷它該不該進主線：diff 有沒有做到這張票的 AC、有沒有做多、有沒有偏離
  `plan.md` 的技術決定，再 DELEGATE `code-review-and-quality` 做五軸審查。通過就由本 skill 合回主線、在合併後的程式碼上重跑閘門；
  有 Critical 或 Required 就退回 `implement`。不改產品程式碼、不改 `spec.md`／`plan.md`。SDD 七步流程的 review 步驟，每張票一次。
  觸發詞：「review 03」「審這張票」「這張票可以合了嗎」「對照 plan 看 diff」「合回主線」。
  English: review ticket N, is this ticket ready to merge, check the diff against the plan, merge the ticket back.
disable-model-invocation: true
---

# review — 該不該進主線

| | |
| --- | --- |
| **職責** | 對照 `spec.md` 的 AC、`plan.md` 的決定與票節審一張票的 diff，委派五軸審查；通過就合回主線、合併後重跑閘門 |
| **讀** | `tasks.md`（這張票的票節，含 `**verify**:`）、`spec.md`（這張票的 FR／AC）、`plan.md`（技術決定、三份設計、`## Commands`）、`contracts/`、這張票的 commit（`git show`） |
| **寫** | `tasks.md` 裡這張票的票節：`**review**:` 一行、合回時閘門那格的勾、`#### 缺口` 的列（合回時、或技術決定類的 finding）；合回主線的 commit（fast-forward） |
| **上游** | `verify`（同一張票通過之後） |
| **下游** | 下一張票的 `implement`；全部票合回之後是 `ship`；有 Critical／Required 時退回 `implement <票號>` |
| **不做** | 不改產品程式碼與測試（合回時解衝突除外）、不改 `spec.md`／`plan.md`、不勾驗收條件、不重跑 `verify` 的 AC 對帳 |

**review 回答的不是「測試過了沒」（那是 `verify`），是「這是不是我們要的那個改動」。** 用新的 session 或新的 subagent 看，
是因為寫程式的 context 帶著寫的時候的假設；看不到那段對話的人，才看得出 diff 自己有沒有說清楚。

## When to Use

- 一張票 `**verify**:` 通過了，要決定能不能合回主線
- `implement` 照 review 的退回補完、`verify` 再過之後，再審一次
- 審過的票要合回主線（每張票都在自己的 branch 上）

## Skill Boundaries

| 情況 | 改用 |
| --- | --- |
| 還沒有 `**verify**:` 通過那一行 | `verify` |
| 要修 finding | `implement`——本 skill 只指出來 |
| 只要一般的程式碼審查，不對照 `spec.md`／`plan.md`、不合回 | `code-review-and-quality`（單獨叫用） |
| finding 指向需求本身（AC 錯了、兩條 FR 打架） | 記進回報，使用者帶去 `/interview-me` 再跑 `spec` |
| finding 指向技術決定本身（seam、契約、schema 不對） | 記進票節 `#### 缺口`，使用者跑 `/plan` |
| `plan.md` 的驗收方式是 BDD | 照 `../../README.md`〈ai-bdd 層〉review 那一列：另對照場景，合回前判 `@review` |

## References

- `../code-review-and-quality/SKILL.md` — 第 2 步 DELEGATE，五軸審查與 Critical／Required／Optional／Nit
- `../code-simplification/SKILL.md`、`../security-and-hardening/SKILL.md`、`../performance-optimization/SKILL.md` — 第 2 步依 diff 碰到什麼 DELEGATE
- `../plan/references/tasks-format.md` — 接合點的種類與同時跑；`**驗證**` 的閘門
- 「用沒看過對話的 context 審」借自 AI-native SDLC playbook 的 subagents 與 PR review，見 `RESOURCES.md`

## Prerequisites (Ask user)

1. **哪一張票**：`review <票號>`。沒帶就列出 `ticket/*` branch，讀各自 branch 上的 `tasks.md`（`git show ticket/<票號>:<feature 目錄>/tasks.md`——還沒合回的票，它的勾與紀錄只在自己的 branch 上），取最後一行 `**verify**:` 是通過、而且在它之後還沒有 `**review**:` 的第一張，講出來讓對方改
2. 這張票的最後一行 `**verify**:` 是通過。不是就停下，說先跑 `verify`
3. **驗收方式**：`plan.md` `## Testing Decisions` 沒有 `**驗收方式**`（改版前寫的 plan）→ 停下，請使用者跑 `/plan` 補上，再從 `implement` 重走這張票——不然有 `.feature` 的票會被當成 TDD 驗

---

## Process

| 步驟 | 做什麼 | 產出 |
| --- | --- | --- |
| 1 | 對照規格與計畫 | 做到／做多／偏離三張清單 |
| 2 | 五軸審查 | 各支 DELEGATE 的 findings |
| 3 | 判定 | 不過時票節的 `**review**:` 一行；通過時進第 4 步 |
| 4 | 合回主線（通過時） | 票節的 `**review**:` 通過與閘門那格的勾；主線上這張票的 commit |

### 1. 對照規格與計畫

產出：三張清單，每一列指到 diff 的檔與行

| 清單 | 怎麼找 | 嚴重度 |
| --- | --- | --- |
| **沒做到** | 逐條 `涵蓋 AC` 與票節驗收條件：diff 裡有沒有讓它成立的產品程式碼（不只是測試） | Critical |
| **做多了** | diff 裡指不出來自哪條 AC、哪個驗收條件或 `plan.md` 哪一個決定的行為、欄位、endpoint、設定 | Required |
| **偏離計畫** | 模組放錯（`## Implementation Decisions` 說這個模組不負責它）、seam 換了、契約或表的形狀跟 `contracts/`（沒有 HTTP 時是 `plan.md` 的 `## API 契約`）不一樣、規則寫在 handler／mapper／presenter、規則只靠儲存層（主鍵、UNIQUE、`INSERT OR IGNORE`）守住而 domain 沒有測試（`plan.md` 沒這樣決定時）、引進 `## Tech Stack` 沒列的依賴或工具 | Required |

- 暫定行為（票節 `#### 缺口` 記的、有測試釘住的）不算做多
- 屬於後面某張票 `涵蓋 AC` 的行為還沒做，不算沒做到，也不算 finding
- `plan.md` 自己兩句互相矛盾（模組表說主鍵守住、Domain Model 說聚合保證）：不算 `implement` 的錯，記進 `#### 缺口`，回報給使用者跑 `/plan`
- 票節 `#### 缺口` 已經記下的偏離，照它判：有測試釘住的暫定選擇 → 不算；只寫了卻照樣偏離 → 照上表

### 2. 五軸審查

產出：各支 DELEGATE 的 findings，各標 Critical／Required／Optional／Nit

DELEGATE 下面幾支。能開 subagent 時在 subagent 裡跑，只交這幾樣——不交這個 session 的對話：repo 路徑、這張票的 commit、
票節的 `涵蓋 AC`、後面各票的 `涵蓋 AC` 與 `接合點`、`plan.md` 的 `## Tech Stack`、`## Code Style`、`## Boundaries`，
與要跑哪幾支。屬於別張票 `涵蓋 AC` 的 finding 不算 Critical／Required，降成 Nit 寫明是哪張票的：

| DELEGATE | 什麼時候 |
| --- | --- |
| `../code-review-and-quality/SKILL.md` | 每張票：五軸（正確、可讀、架構、安全、效能） |
| `../code-simplification/SKILL.md` | 每張票：找得到更簡單、行為不變的寫法時記成 Optional；不在這裡改 |
| `../security-and-hardening/SKILL.md` | diff 碰到使用者輸入、驗證授權、session、個資、外部服務或新的依賴 |
| `../performance-optimization/SKILL.md` | diff 碰到迴圈裡的查詢、沒有上限的集合、熱路徑，或 NFR 有效能數字 |

### 3. 判定

產出：不過時票節 `**review**:` 一行；給使用者的回報

| 有 | 判 |
| --- | --- |
| 任何 Critical 或 Required | 不過，退回 `implement` |
| 只有 Optional／Nit | 通過；Optional 與 Nit 列在回報裡，不擋。委派的 skill 標 FYI 的當 Nit |

```markdown
**review**: 2026-12-27 通過（Optional 2、Nit 1，見回報）
**review**: 2026-12-27 不過——AC-1.2 只有測試沒有實作（Critical）；新增的 `GET /habits/export` 指不出 AC（Required）
```

再審時新增一行，不改舊的。

- **不過**：寫那一行，在這張票的 branch 上 `git commit --amend --no-edit`——`implement` 開工時工作區才乾淨
- **通過**：這裡先不寫，進第 4 步。通過那一行在合併後的閘門綠了才寫，跟閘門那格的勾一起 amend、緊接著合回——
  它出現在主線上就是這張票完成了（`../plan/references/tasks-format.md`〈完成〉），所以只能在合得進去的那一刻寫

### 4. 合回主線（通過時）

產出：主線上這張票的 commit（fast-forward）；停下時是票節 `#### 缺口` 一列與給使用者的回報

每張票都在自己的 branch 上（`implement` 前置確認）。順序做的票 rebase 通常沒有衝突，照樣走完四點：

1. **把主線拉進票的 branch**：在票的 branch（或它的 worktree）上 `git rebase main`，衝突在這裡解——用 rebase 不用 merge，merge 會多一個反方向的
   merge commit，打破「一張票一個 commit」
2. **照接合點的種類解**（`../plan/references/tasks-format.md`〈接合點與同時跑〉）：

   | 種類 | 怎麼解 |
   | --- | --- |
   | `tasks.md` | 兩邊改的一定是不同票節：取聯集，這張票的票節用 worktree 的、其餘用主線的。衝突落在同一票節：主線只改了這張票 `**驗證**` 的命令文字（`plan` 再跑改的，`plan.md` `## Further Notes` 有那一列）→ 命令文字用主線的，勾與 `**verify**:`／`**review**:` 行用 branch 的；其他 → 有人改了不歸他的行，停下回報 |
   | `產生` | 不手動合：解完原始檔，照 `plan.md` `## Commands` 的產碼命令重新產生 |
   | `追加` | **以宣告為單位**取聯集——切點常落在函式中間，共用的 `return`、`}`、契約的 `"500"` 接一次會漏、接兩次會重複；兩張票照抄的同一個 `components` 留一份。接完先編譯，再 `git diff main` 確認沒刪掉主線任何一行，最後查重複宣告 |
   | 沒列到，但這張票對那個檔的整份改動都只是新增頂層宣告 | 當 `追加` 解，在 `#### 缺口` 記「沒列到的接合點：<檔>」 |
   | `爭用`，或其他沒列到的衝突 | **停下回報**，不自己判——切票時沒預料到的耦合，要回 `plan` 重排 |

   停下時：`git rebase --abort`，branch 回到這張票自己的 commit；在 `#### 缺口` 記一列（衝突的檔、跟哪張票撞、為什麼不是
   `產生`／`追加`），加一行 `**review**: <日期> 不過——合回時衝突：<檔>，跟 <票號> 撞`，`amend` 進這張票的 commit；告訴使用者跑 `/plan` 重排，重排完跑 `/review <票號>` 從這一步第 1 點重來（自動挑票會跳過它：最後一行已是 review 不過）
3. **在合併後的程式碼上重跑閘門**：已完成的票（〈完成〉）加這張票的驗收測試、閘門，有測試快取就繞過，數帶 AC 編號的名稱或 tag（不信 runner 的總數）。綠了才寫票節的
   `**review**: <日期> 通過（…；合併後驗收 N 個、閘門綠）`、勾 `**驗證**` 的閘門那格、`amend`，再到**主線的工作目錄**確認乾淨、
   在 `main` 上，`git merge --ff-only ticket/<票號>`。ff 失敗（這中間另一張票先合回了）就回到第 1 點，重跑閘門綠了才再合；
   這次紅了、又不是下表三種之一，就加一行 `**review**: <日期> 不過——重新合回時閘門紅：<哪裡>`、`amend`，退回 `implement`。合回後有 worktree 先 `git worktree remove <路徑>`，再 `git branch -d ticket/<票號>`——branch 還 checkout 在 worktree 裡時刪不掉

   合完 git 沒報衝突、閘門卻紅，常見三種，都在 `#### 缺口` 記一列，讓 `plan` 補成接合點：

   | 情況 | 怎麼辦 |
   | --- | --- |
   | 兩張票各自新建了同名的輔助函式、替身或變數 | 兩份**一模一樣**就刪這張票的、用另一張的；不一樣才改這張票那份的名字 |
   | 另一張票新加了必填的組裝欄位，這張票新寫的程式或測試沒帶 | 補上 |
   | 另一張票讓一個介面長大，這張票新建的實作或 stub 沒有那個方法 | 補上那個方法（`追加`） |

   這三種補法都不動任何斷言，所以不必重跑 `verify` 的 AC 對帳；要改測試的期望值才合得起來 → 停下，`#### 缺口` 記一列、
   加一行 `**review**: <日期> 不過——合回時要改期望值：<測試>`、`amend`，退回 `implement`，之後重走 `verify`
4. 先準備好的先合；同時準備好的票號小的先合。後合的那張回到第 1 點（`--ff-only` 失敗就是這種情況）

IMPORTANT: git 合得乾淨不等於合對了——兩張票各自新建同一個 package，git 不報衝突，編譯卻壞在重複宣告；所以閘門跑在**合併後**。

## Outputs

| 檔 | 哪一步寫 | 格式在哪 |
| --- | --- | --- |
| `tasks.md`——只改這張票的票節：`**review**:` 一行、閘門那格的勾、合回時的 `#### 缺口` 列；都 amend 進這張票的 commit | 3、4 | 本 skill 第 3、4 步 |
| 主線上這張票的 commit | 4 | fast-forward，一張票一個 commit |

## Verification

交回前逐項確認；任何一項答「否」就不交——修好，或在回報裡明說哪一項沒過：

- [ ] 開工前這張票最後一行 `**verify**:` 是通過
- [ ] 每條 `涵蓋 AC` 都對照過 diff 裡的產品程式碼；做多與偏離的每一列都指到檔與行，說得出違反 `plan.md` 哪一句
- [ ] 五軸審查與簡化在沒有這個 session 對話的 context 裡跑；碰到輸入／授權／依賴的跑了安全、碰到熱路徑的跑了效能；每個 finding 都標了嚴重度
- [ ] 有 Critical／Required 就判不過、沒有合回；不過的 `**review**:` 都 amend 進了這張票的 commit；通過那一行只在合併後的閘門綠了、緊接著合回前寫
- [ ] 合回時衝突照種類解，碰到 `爭用` 或沒列到的衝突停下來回報；閘門在合併後的程式碼上重跑過、測試數不是 0、綠了才合回
- [ ] 沒有改產品程式碼與測試（解衝突與合併後補的三種情況除外）；`tasks.md` 的 diff 只落在這張票的票節

## After Completion

告訴對方：

1. 通過或不過；三張清單與五軸 findings，各自的嚴重度
2. 合回了沒；解了哪些衝突、各是哪一種；合併後的閘門命令、測試數與結果
3. 下一張票是哪一張（`tasks.md` 裡 Blocked by 剛被解開的那張，〈完成〉的定義見 `../plan/references/tasks-format.md`）

不過 → `/implement <票號>`，帶著 `**review**:` 那一行。退回的原因只在 `plan.md`（程式碼沒有要改的）→ 使用者跑 `/plan`；它改了這張票的驗收命令就 `/verify <票號>`，沒改就直接 `/review <票號>`。全部票都合回 → `/ship`。
