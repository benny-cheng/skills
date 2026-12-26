# 再跑、變動、舊版

`spec.md` 已經存在（再跑），或要改一個已經交付的 feature（變動）時，判 `spec` 改的方式對不對。

## R1 修補，不重寫 —— `MUST`

`intent.md` 改過之後再跑：每一題問題在新的 `intent.md` 裡找答案，答到了就寫成 FR／AC、整題刪掉（`questions.md` Q3）；
其餘照舊，從頭走一次流程只動新增或改動的部分。

## R2 編號不重排 —— `MUST NOT`

新的 FR／AC 接著編號。刪一條就留空號。`.feature` 的 `@example-<n>.<m>` 掛在上面，重排會讓 tag 安靜地指到另一條規則。

Good：已有 FR-1、FR-3（FR-2 刪過），新增的是 FR-4。

Bad：刪掉 FR-2 之後把 FR-3 改號成 FR-2。

## R3 有 `plan.md` 或 `**基於**` 時，每個改動記修訂 —— `MUST`

動到 FR／AC 的每一條，在 `### 版本修訂歷史` 表尾記一列：改了什麼、**為什麼**、誰。`.feature`、票或程式碼已經照舊版寫了，
`formulation` 與 `plan` 靠這幾列知道要改哪裡。兩者都沒有的不記。

Bad：只記「FR-1 改了」——沒有為什麼，之後有人會改回去。

## R4 變動：從現況複製，寫 `**基於**` —— `MUST`

同目錄還沒有 `spec.md`、而 `docs/specs/<feature>/spec.md` 存在，這是一次變動：

1. 把它複製成 `spec.md`，拿掉第一行 archive 標頭
2. 在 `**最後更新**` 下一行寫 `**基於**：<標頭記的 <date>-<feature>>`
3. `### 版本修訂歷史` 表尾加一列 `| — | <今天> | 基於 <date>-<feature> 起頭 | <intent.md 的 Outcome> | — |`
4. 之後照 R1 修補；這次的改動記在那一列下面（R3）

`archive` 交付前拿 `**基於**` 比對現況，`formulation`、`plan` 只看「基於…起頭」之後的列——少了任何一樣，下游就分不出哪些是這次的。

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
