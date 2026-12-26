# 再跑、變動、舊版

`spec.md` 已經存在（再跑），或要改一個已經交付的 feature（變動）時，判 `spec` 改的方式對不對。

## R1 修補，不重寫 —— `MUST`

`intent.md` 改過之後再跑：每一題問題在新的 `intent.md` 裡找答案，答到了就寫成 FR／AC、整題刪掉（`questions.md` Q3）；
其餘照舊，從頭走一次流程只動新增或改動的部分。

## R2 編號不重排 —— `MUST NOT`

新的 FR／AC 接著編號。刪一條就留空號。`.feature` 的 `@example-<n>.<m>` 掛在上面，重排會讓 tag 安靜地指到另一條規則。

Good：已有 FR-1、FR-3（FR-2 刪過），新增的是 FR-4。

Bad：刪掉 FR-2 之後把 FR-3 改號成 FR-2。

## R3 有 `plan.md` 時，每個改動記修訂 —— `MUST`

動到 FR／AC 的每一條，在 `### 版本修訂歷史` 表尾記一列：改了什麼、**為什麼**、誰。`.feature`、票或程式碼已經照舊版寫了，
下游（`plan`；有 ai-bdd 層時還有寫 `.feature` 的人）靠這幾列知道要改哪裡。沒有 `plan.md` 的不記；delta 的變動標記本身不算修訂，標記之後再改才記。

Bad：只記「FR-1 改了」——沒有為什麼，之後有人會改回去。

## R4 變動：寫 delta，不複製現況 —— `MUST`

同目錄還沒有 `spec.md`、而 `docs/specs/<feature>/spec.md` 存在，這是一次變動。照 `../references/spec-format.md`〈Delta〉寫：

1. `**基於**：V<n>（<交付目錄>）`——現況的 `**版本**`（沒寫算 V1）與它第一行 ship 標頭記的目錄
2. `## Current Behavior`：從現況讀受影響的 story／FR，摘要並指向編號
3. User Stories 只列受影響的 story、有變的條目，每一條帶（新增）（修改）（刪除）；修改附 `原本：`，刪除附 `理由：`
4. Boundaries 只列差異；Success Metrics 寫「不能變的」

Good：`- **FR-1**（修改）: 當館員借出一本書時，系統 MUST …，順延最多 7 天`，下一行 `原本：…`。

Bad：把整份現況抄進來再改——下游分不出哪幾條是這次的，`ship` 也無從判斷要併什麼；或漏了標記，`check_spec.py`
第 20 項會報「沒有變動標記」。

標記就是下游的交接：`plan` 照它切票、`ship` 照它併回現況；有 ai-bdd 層時也照它改 `.feature`。現況檔本身一個字都不改。

## R5 舊版 `spec.md` 改成新的節序 —— `SHOULD`

照 `../references/spec-format.md` 的順序改名併節，**不改規則的內容**：

| 舊的 | 新的 |
| --- | --- |
| Background、Goals | 濃縮成 Problem Statement 一句話 |
| Scope 的表 | 拿掉 |
| Persona | 拿掉；story 的 `身為 P-<n>（角色）` 改成 `身為<角色>` |
| 跨 story 的 NFR、Constraints | `## Boundaries`（NFR 寫成 Always） |
| 每條假設 | 一題問題 |
| Non-Goals | `## Out of Scope` |
| Domain Concepts | 刪掉 |
| Edge Cases | 刪掉；「（沒有 AC）」的那幾條確認已經有問題 |
| `### 原文`、`**狀態**`、`**結束方式**`、`← …` 來源標記 | 拿掉 |

補上缺的節。每則 story 照 aixbdd 排版改，編號與內容不變：

- `### US-<n> · <slug>` 改成 `### 使用者故事 <n> - <標題> (Priority: Pn)`，下一行 `**slug**：\`<slug>\``；`**優先級**：P1 —— 理由` 的理由搬到 `**為何為此優先級**`
- `**獨立驗證**` 改名 `**獨立驗證方式**`（沒有就補，ST2）
- `#### AC`、`#### FR`、`#### NFR` 改成粗體的 `**驗收情境**：`、`**功能需求（FR）**：`、`**非功能需求（NFR）**：`；AC 的 Given／When／Then 三行併成一行的編號清單
- FR 寫成 `- **FR-<n>**: 系統 MUST …`，`the system shall` 改成 MUST，條件不變
- 補 `**邊界情況**：`（`boundary-sweep.md`）
