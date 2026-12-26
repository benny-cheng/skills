# story 切得對不對

判 `## User Stories` 的每一則：有沒有交付順序、能不能單獨 demo、角色說不說得出、該不該再切。
骨架與欄位在 `../references/spec-format.md`〈User Stories〉。

## ST1 優先級有理由，意圖檔沒說就列題 —— `MUST`

標題尾的 `(Priority: P1／P2／P3)` 加 `**為何為此優先級**：<一句話>`，決定 `plan` 的切片順序。`intent.md` 的 Why now 或 Success 明顯指向某一則（例：「最近想養成讀書習慣」「讀書 streak 到 30 天」）時，那就是出處，
照它排並在 `**為何為此優先級**` 引那一句。都沒說就寫
`(Priority: 意圖檔沒說)` 並列一題，不自己排。幾則都沒說時只列一題，寫在 `## Open Questions`；`**影響**` 不列 AC 或 FR——
優先級不改任何 AC 的真假，不擋任何場景（`../references/spec-format.md`〈Q 擋什麼〉）。

Good：`### 使用者故事 1 - 借書看到期日 (Priority: P1)`、`**為何為此優先級**：這個 feature 要解的就是借出去的書沒有到期日`

Bad：只有 `(Priority: P2)`——沒有理由，`plan` 排序時不知道它為什麼在後面；或意圖檔沒提，自己排了 P1。

## ST2 獨立驗證方式指得出 AC —— `MUST`

`**獨立驗證方式**：只交付這一則時，用 AC-x.y、AC-x.z 就能 demo「…」`。從 AC 推，不新增行為。指不出任何一條 AC 能單獨
demo，就是這則 story 切得不對——它依賴的東西還沒交付，或它只是一層而不是一條路徑。

Good：`**獨立驗證方式**：用 AC-2.1、AC-3.1 就能 demo「到期前續借一次、名下有逾期就不能續」`

Bad：`**獨立驗證方式**：等使用者故事 1 做完後一起驗`——那就不是獨立的，回 ST4／ST5 重切。

例外：這則的 AC 全被 Q 擋著（`intent.md` 沒給例子），寫 `**獨立驗證方式**：還沒有 AC（見 #### Question）`——缺的是例子，不是切法。

## ST3 角色說得出，同一個角色只用一個名字 —— `MUST`

story 的 `身為` 與 FR 的主詞用到的角色，都在 `intent.md` 的 User 或例子裡說得出。同一個角色整份只用一個名字。
會影響規則真假的身分條件（持有效讀者證）寫進 AC 的 Given，不寫進角色名。不成立 → 列一題。

Good：整份都寫「讀者」；有效讀者證寫在 AC 的 Given。

Bad：使用者故事 1 寫「讀者」、使用者故事 2 寫「借書人」、FR-3 寫「會員」——三個名字，下游會把它當成三種人，長出三套測試輔助與三支 step definition。

## ST4 一則 story 不混命令與查詢 —— `MUST`

每則 story 底下的 FR 要嘛全是改變世界的（命令），要嘛全是只讀的（查詢）——混在一起的 story 通常是兩則（有 ai-bdd 層時更硬：`.feature` 一檔只能是 `@command` 或 `@query`）。
不成立 → DELEGATE `../../story-splitting/SKILL.md`，沿型別切開。

Good：「續借」一則（命令），「查我借了哪些書」另一則（查詢）。

Bad：一則 story 同時有「續借」與「列出我的借閱紀錄」兩條 FR。

## ST5 一則 story 講的是同一件事 —— `SHOULD`

FR 多到講的已經不是同一件事（三條以上各自獨立的規則就要懷疑）→ DELEGATE `story-splitting`，先切。重切的結果寫回 `## User Stories`。

## ST6 同目錄有 `plan.md` 之後不重切 —— `MUST NOT`

`.feature` 與票已經掛在舊的切法上。要重切只能列一題，並記修訂（`rerun.md`）。
