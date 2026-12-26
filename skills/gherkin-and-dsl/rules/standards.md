# Gherkin 與 DSL 的標準

判一份 `.feature` 與 `features/dsl.md` 合不合格用的。兩件事要同時成立：**需求方讀得懂 Gherkin**，**寫 step definition
的人照 DSL 寫、不必腦補**。`formulation` 的步驟文法（四種形狀與那張規則表）仍然適用，這裡只補它沒管到的。

## G1 Rule 只驗一個能單獨失敗的面向 —— `MUST`

判準：只改壞其中一個結果，這條 Rule 還可能通過嗎？可能 → 它驗了兩個面向。

- 標題同時有成功與失敗、接受與拒絕、回應與狀態不變，多半還能再拆
- 多個 Then 只有在**共同證明同一件業務事實**時才留在同一個 Example
- 我們的 Rule 是 FR 一對一（`@rule-<n>` 的追溯靠它），所以**不在 `.feature` 裡拆**：FR 不夠原子就是 `spec.md` 的洞，回報交回 `spec`

## G2 一個 Example 一個 When —— `SHOULD`

一個 Example 驗一個業務動作；第二個 When 通常是第二個 Example。例外只有一種：序列本身產生新的行為
（`../../formulation/examples/3-deliver-course.md`），那時在 Example 上留一行註解說為什麼。狀態守衛用 Given 擺，不用前一個 When 走出來。

## G3 Gherkin 只講業務 —— `MUST NOT`

不出現 endpoint、HTTP 方法與狀態碼、表名、欄位名、按鈕、selector、fixture 名稱。DSL 的實作語意欄也一樣
（見 `../references/dsl-format.md`〈實作語意：只用業務語言〉）。

## G4 句型共用看意思，不看字 —— `MUST`

- 意思完全一樣的步驟用同一個句型——兩種寫法就是兩支 step definition，遲早分岔
- 字一樣、意思不一樣的，改寫成兩個看得出差別的句型；不要讓同一列背兩種實作語意
- 一句裡夾兩個動作或兩個斷言就拆開：失敗時才指得出是哪一半壞了

## G5 Data Table 只在兩種情況用 —— `SHOULD`

多列資料；或一句其實帶了三個以上欄位的摘要。其餘用句中參數。

## G6 參數的寫法 —— `SHOULD`

- 句中業務世界本來就有的字串（讀者證號 `"R-001"`、人名、狀態名）加雙引號；數字（`1`）與系統配發、只用來定址的 ID
  （`課程 <id>`）不加；Data Table 的值一律不加引號。界線與理由見 `../../formulation/references/step-grammar.md`〈引號〉
- 參數名用繁體中文，跟 `spec.md` FR／AC 的用詞與 `docs/CONTEXT.md` 一致

## G7 Then 不只看回應 —— `MUST`

業務事實類的 Then，對應的 DSL 列至少同時驗 `呈現結果` 與 `權威狀態`；拒絕類再驗 `不該發生`：狀態沒被失敗的操作改壞。
AC 沒說回應（成敗、訊息）時，`呈現結果` 欄寫「（AC 沒說）」，只驗 `權威狀態`——補一個回應等於替需求方決定。
只看回應的 Then，會讓「回了成功但沒寫進去」的實作通過。

## G8 DSL 的每一列五欄都在 —— `MUST`

`DSL 句型`、`Gherkin 參數`、`Data Table 參數`、`預設參數`、`實作語意`；沒有的寫「無」或「不支援」。
`預設參數` 只放不講清楚就容易猜錯的值，不放實作細節。

## G9 什麼時候停止抽象 —— `SHOULD NOT`

再共用、再抽 `Background`、再收 `Scenario Outline` 會讓下面任一件發生時，就停：Rule 不再原子、Example
標題失去資料情境、Data Table 寬到讀不動、Outline 混了其實不同的規則、Gherkin 為了好實作而露出技術細節。
