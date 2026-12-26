---
name: spec
description: >
  讀一份意圖檔 `intent.md`（Outcome、User、Why now、Success、Constraint、Out of scope），照現況寫一份給人讀的完整
  `spec.md`——一句話的問題、story 與 FR／AC、Boundaries、成功指標、不做什麼；寫不出來的就地列成問題，不問任何人。
  只寫要做成什麼，不寫技術決定。SDD 七步流程的 spec 步驟。
  觸發詞：「寫 spec」「to spec」「把意圖寫成規格」「intent 寫好了，接下來」
  「寫成 FR 跟 AC」「這個 feature 的規格」「spec.md」「更新 spec」。
  English: write the spec, turn the intent into a spec, to spec, write FRs and
  acceptance criteria, update the spec.
disable-model-invocation: true
---

# spec — 把意圖寫成規格

| | |
| --- | --- |
| **職責** | 把 `intent.md` 照現況寫成規格：要做成什麼、不做什麼；寫不出來的列成問題 |
| **讀** | `specs/ongoing/<date>-<feature>/intent.md`；再跑時既有的 `spec.md`；`docs/CONTEXT.md`（取用詞）、`docs/specs/<feature>/spec.md`（有的話） |
| **寫** | 同目錄的 `specs/ongoing/<date>-<feature>/spec.md`（唯一的寫入者） |
| **上游** | 無——讀 `intent.md`，不管它是怎麼寫出來的 |
| **下游** | 無——寫好的 `spec.md` 誰要用誰讀 |
| **不做** | 不訪談、不問使用者任何需求問題、不填 `intent.md` 沒有的答案、不寫 `intent.md`、不寫任何 `.feature`、不寫 `docs/`、不寫技術決定與 seam、不切票 |

**照現況寫，不問；不准編。** `intent.md` 撐得住的寫成規格，撐不住的就地列一題 `- Q-<n>：…`。要補就回 discovery：
`/interview-me` 拿這些題問需求方、答案寫進 `intent.md` 的 `## 補問`，再跑一次本 skill。每一條都要說得出是 `intent.md` 哪一行——`spec.md` 不標來源，沒有腳本擋得住編出來的規則。

## When to Use

- 有了 `intent.md`，要寫成規格
- `intent.md` 改過了（`## 補問` 有了答案、改了範圍），要更新 `spec.md`
- 要改一個已經交付的 feature：開一個新的 `specs/ongoing/<date>-<feature>/`（`<feature>` 跟 `docs/specs/<feature>/` 同名），
  `intent.md` 寫這次的變動。`specs/sleeping/` 是做完的歷程，不搬回來

## Skill Boundaries

| 情況 | 改用 |
| --- | --- |
| 還沒有 `intent.md`，需求還說不清楚 | `interview-me` |
| `spec.md` 列著題，要問需求方 | `interview-me`（第二輪，答案寫進 `intent.md` 的 `## 補問`） |
| 想先把需求攤成圖、要驗收旅程給需求方確認、要可執行的 `.feature` | 不在 SDD 核心，見 `../../README.md`〈ai-bdd 層〉 |
| 要決定 seam、模組、契約、聚合、schema；要切票 | `plan` |

## References

| 讀哪一份 | 什麼時候 |
| --- | --- |
| `references/spec-format.md` | `spec.md` 的骨架：8 節的順序、每節的範例與欄位。Phase 1 開始寫之前 |
| `examples/minimal-spec.md` | 一份寫好的 `spec.md` |
| `examples/delta-spec.md` | 一份寫好的 delta：改一個已交付的 feature（Phase 1 判定是變動時） |
| `rules/traceability.md` | 每一條的來源、推論的界線、不編例子、沒有假設（Phase 2、4） |
| `rules/story-slicing.md` | 優先級、獨立驗證、角色、型別、大小（Phase 3） |
| `rules/boundary-sweep.md` | 五類邊界與 `**邊界情況**`（Phase 4） |
| `rules/questions.md` | 問題怎麼寫、掛在哪（任何時候列一題之前） |
| `rules/rerun.md` | 再跑、變動、舊版 `spec.md`（Phase 1） |
| `../story-splitting/SKILL.md` | Phase 3 要重切時 DELEGATE |
| `scripts/check_spec.py` | Phase 5 自檢；有 `.feature` 時也比對兩者的覆蓋 |
| `../spec-driven-development/SKILL.md` | 本 skill 的做法來源（目標、範圍、邊界、成功標準先於程式）；照它想，產物照 `references/spec-format.md`，不寫 `SPEC.md` |

## Prerequisites (Ask user)

只有一項：**是哪一個 feature 的 `intent.md`**。`specs/ongoing/` 底下只有一個就用它，不問；有好幾個而使用者沒指名時問一次。

NEVER: 沒有 `intent.md` 時開始，或拿對話裡的描述代替它——寫出來的每一條都是猜的。告訴使用者先跑 `/interview-me`
並同意存檔，然後停。

## Process

動詞：`READ` 讀檔不寫；`WRITE` 寫進 `spec.md`（本 skill 不寫別的檔）；`CHECK` 對照一條規則判是或否，不成立照那一行的去處；
`RUN` 跑腳本；`DELEGATE` 照另一個 skill 做完再回來；`STOP` 回報後結束這一輪。「列一題」照 `rules/questions.md`。

| Phase | 做什麼 | 判準 |
| --- | --- | --- |
| 1 定位 | 新做、變動或再跑 | `rules/rerun.md` |
| 2 框架 | 意圖六項寫進各節 | `rules/traceability.md` |
| 3 切 story | 切 story、優先級、獨立驗證、型別與大小 | `rules/story-slicing.md` |
| 4 例子與規則 | AC → FR → NFR，掃五類邊界寫成邊界情況 | `rules/traceability.md`、`rules/boundary-sweep.md` |
| 5 自檢、交回 | `check_spec.py`，回報，停 | — |

### 1. 定位

產出：知道這次是新做、變動還是再跑；變動時是從現況複製來的 `spec.md`

1. READ `intent.md`、`references/spec-format.md`；`docs/CONTEXT.md` 有的話，照它的用詞寫。
2. CHECK 同目錄已有 `spec.md` → 再跑：照 `rules/rerun.md` R1–R3 修補；它是舊版節序 → 先照 R5 改名併節。
3. CHECK 同目錄沒有 `spec.md`、`docs/specs/<feature>/spec.md` 存在 → 變動：照 R4 寫 delta（`**基於**：V<n>`、Current Behavior、
   只列有變的條目並標新增／修改／刪除）；`examples/delta-spec.md` 是寫好的樣子。
4. 兩者都不是 → 新做：照骨架寫 8 節。

### 2. 框架

產出：`## Document Overview`、`## Problem Statement`、`## Boundaries`、`## Success Metrics`、`## Out of Scope`

1. WRITE 照下表把每一樣寫到它的位置，不標來源；沒有內容的節保留標題、寫為什麼空：

   | `intent.md` | `spec.md` |
   | --- | --- |
   | Outcome、Why now | `## Problem Statement`（一句話） |
   | User 與點名的人 | `### 核心關係人`；User 另外是 story 的 `身為` |
   | Constraint | `## Boundaries`（Always／Ask first／Never；品質屬性寫成 Always） |
   | Success | `## Success Metrics` |
   | Out of scope | `## Out of Scope` |

2. CHECK 每一條都過 `rules/traceability.md` T1、T2、T5；說不出來的不寫，列一題。

### 3. 切 story

產出：`## User Stories` 的 story 標題、優先級與為何為此優先級、獨立驗證方式、`身為…`；需要時重切過

1. WRITE 從 Outcome 與 User 切出 story：`### 使用者故事 <n> - <標題> (Priority: Pn)`、`**slug**`、`身為<角色>，我想…，以便…`、`**為何為此優先級**`。
2. CHECK `rules/story-slicing.md` ST1、ST3。
3. CHECK ST4、ST5 → 不成立就 DELEGATE `../story-splitting/SKILL.md`；同目錄有 `plan.md` 時照 ST6，不切、列一題。
4. 寫完 Phase 4 的 AC 後回來 WRITE `**獨立驗證方式**`，CHECK ST2。

### 4. 例子與規則

產出：每則 story 的 AC → FR → NFR → `#### Question`；五類邊界各有 AC 或問題

1. WRITE 每則 story：AC（照 `intent.md` 的例子，Given／When／Then 齊全）、FR（EARS）、只服務這則的 NFR。
2. CHECK `rules/traceability.md` T1–T4：說不出來源、要新算數字、只有結論沒有例子 → 列一題，不寫那條。
3. CHECK `rules/boundary-sweep.md`：五類各找一次，每類有 AC 或一題。

IMPORTANT: 意圖檔通常只有六行（頂多加幾條 `## 例子`），問題會很多。照實列，不要為了讓規格看起來完整而補規則（`rules/questions.md` Q5）。

### 5. 自檢、交回

產出：`check_spec.py` 的輸出、照它修過的 `spec.md`、給使用者的回報

1. RUN `python3 <ai-bdd>/skills/spec/scripts/check_spec.py <專案根>`。抓到的：寫錯了修 `spec.md`；`intent.md` 裡沒有的列一題。
   再跑時 `.feature` 已經存在，覆蓋比對會報這一輪新增或改動的 AC「漏了」——**只有這幾條**是預期的，之後由使用者重跑 ai-bdd 層補上。
   它查不出一條規則是不是編的，那是 Phase 2、4 的 CHECK。
2. STOP 照〈After Completion〉回報，結束這一輪。

MUST NOT: 呼叫 `plan` 或任何別的步驟，或接著做下一步。下一步由使用者決定。

MUST NOT: 寫任何技術決定——Tech Stack、seam、模組、契約、測試層級。那些在 `plan.md`；`spec.md` 要讓需求方整份讀得懂。

## Outputs

| 檔 | 哪一步寫 | 格式在哪 |
| --- | --- | --- |
| `specs/ongoing/<date>-<feature>/spec.md` | 1–4 | `references/spec-format.md`；寫好的樣子 `examples/minimal-spec.md` |

MUST: 只新增或修改上表的產物，**不修改專案既有的任何其他檔案**——`intent.md` 一個字都不動，`docs/` 底下也不碰。

## Verification

交回前逐項確認；任何一項答「否」就不交——修好，或在回報裡明說哪一項沒過：

- [ ] 8 節照骨架的順序都在，空的寫了為什麼空
- [ ] 每一條都說得出是 `intent.md` 哪一行；檔上沒有 `←`，`Q-<n>` 只出現在還沒答的題；沒有寫成假設的東西（T1、T5）
- [ ] 每條 AC 的值都來自 `intent.md` 的例子，Given／When／Then 齊全；只有結論沒有例子的 FR 列成了問題（T3、T4）
- [ ] 每則 story 有優先級與理由（或一題問題）、獨立驗證方式指得出 AC，同一個角色只用一個名字（ST1–ST3）
- [ ] 五類邊界都找過，每類有 AC、一題問題，或 `intent.md` 說過不適用（BS1、BS2）
- [ ] 每一題問題都寫了影響與該問誰，該問誰在 `### 核心關係人` 表裡（Q2）
- [ ] 沒有對使用者提任何需求問題；`intent.md` 沒有被改過；`docs/` 底下沒有任何檔案被碰
- [ ] 跑了 `check_spec.py`，輸出貼在回報裡；沒過的只有覆蓋比對裡這一輪新改、`.feature` 還沒跟上的 AC
- [ ] `spec.md` 裡沒有任何技術決定
- [ ] 再跑時編號沒有重排；有 `plan.md` 時改動的每一條都記了修訂；變動時寫的是 delta，每一條都有變動標記（R2–R4）
- [ ] 沒有呼叫 `plan` 或任何別的步驟，也沒有寫任何 `.feature`

## After Completion

告訴對方：

1. `spec.md` 寫了幾則 story、幾條 FR、幾條 AC；重切了哪幾則、為什麼
2. 還有幾題問題，各自擋住什麼（列題目，不列答案）
3. `check_spec.py` 跑出什麼——過了就說「全過」，抓到就說抓到哪幾條、怎麼處理
4. 五類邊界各自的結果：哪幾類有 AC、哪幾類列成了問題、哪幾類 `intent.md` 說不適用
5. 下一步的選項：還有題時 `/interview-me` 拿這些題問需求方，再跑 `/spec`；
   或帶著問題叫 `/plan`——它只替沒被擋的 AC 切票（`references/spec-format.md`〈Q 擋什麼〉），題進 `plan.md` 的 `## 缺口`
