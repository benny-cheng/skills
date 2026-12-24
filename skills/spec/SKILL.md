---
name: spec
description: >
  讀一份意圖檔 `intent.md`（Outcome、User、Why now、Success、Constraint、Out of scope），照現況寫一份給人讀的完整
  `spec.md`——背景與目標、角色、範圍、story、FR／AC、假設與限制；寫不出來的就地列成問題，不問任何人。
  只寫要做成什麼，不寫技術決定；詞彙寫進 `## Domain Concepts`。BDD 六步流程的 SPEC 步驟。
  觸發詞：「寫 spec」「to spec」「把意圖寫成規格」「intent 寫好了，接下來」
  「寫成 FR 跟 AC」「這個 feature 的規格」「spec.md」「寫詞彙表」「更新 spec」。
  English: write the spec, turn the intent into a spec, to spec, write FRs and
  acceptance criteria, update the spec, write the glossary.
disable-model-invocation: true
---

# SPEC — 把意圖寫成規格

| | |
| --- | --- |
| **職責** | 把 `intent.md` 照現況寫成規格：要做成什麼、不做什麼；寫不出來的列成問題 |
| **讀** | `specs/ongoing/<date>-<feature>/intent.md`；再跑時既有的 `spec.md`；`docs/CONTEXT.md`、`docs/specs/<feature>/spec.md`（有的話） |
| **寫** | 同目錄的 `specs/ongoing/<date>-<feature>/spec.md`（唯一的寫入者） |
| **上游** | 無——讀 `intent.md`，不管它是怎麼寫出來的 |
| **下游** | 無——寫好的 `spec.md` 誰要用誰讀 |
| **不做** | 不訪談、不問使用者任何需求問題、不填 `intent.md` 沒有的答案、不寫 `intent.md`、不寫任何 `.feature`（驗收旅程是 `spec-by-example` 的事）、不寫 `docs/`、不寫技術決定與 seam、不切票 |

**照現況寫，不問。** `intent.md` 撐得住的寫成規格，撐不住的在受影響 story 的 `#### Question`（或 `## Open Questions`）
列一題 `- Q-<n>：…`，照實寫什麼定不下來。不當場問使用者：問題已經在訪談那一步問過了，這裡再問一輪，答案就散在
這次對話裡、不在任何檔案上。要補，使用者改 `intent.md`，再跑一次本 skill。

**不准編。** `spec.md` 不標來源，「意圖檔說過的」與「agent 補的」在檔上長得一樣，沒有腳本擋得住；所以每一條
FR／AC 都要說得出是 `intent.md` 哪一行，說不出來就不寫、列成問題（`references/spec-format.md`〈不追溯，但不准編〉）。

## 使用時機

- 有了 `intent.md`，要寫成規格
- `intent.md` 改過了（補了答案、改了範圍），要更新 `spec.md`
- 要定這個 feature 的詞彙（寫在 `spec.md`，做完時由 `archive` 併進 `docs/`）
- 要改一個已經交付的 feature：開一個新的 `specs/ongoing/<date>-<feature>/`（`<feature>` 跟 `docs/specs/<feature>/` 同名），
  `intent.md` 寫這次的變動。`specs/sleeping/` 是做完的歷程，不搬回來

## Skill Boundaries

| 情況 | 改用 |
| --- | --- |
| 還沒有 `intent.md`，需求還說不清楚 | `interview-me` |
| 想先把需求攤成圖、找缺的流程與例子 | `feature-mapping`、`example-mapping` |
| 規格寫好了，要給需求方一份能對著讀的流程，確認符不符合業務 | `spec-by-example` |
| 要把 FR 與 AC 寫成可執行的 `.feature` | `plan` |
| 要決定 seam、模組、契約、測試層級、聚合、schema | `plan`（寫在 `plan.md`） |
| 要排風險、並行、切票 | `plan` |

產出是 `spec.md`，**不是** `intent.md`（只讀）、`acceptance/`、`plan.md`、`docs/` 底下任何檔案、程式碼。

## 參考檔案

- `references/spec-format.md` — `spec.md` 的骨架、不追溯但不准編、編號規則、問題的寫法
- `examples/minimal-spec.md` — 一份寫好的 `spec.md`
- `../story-splitting/SKILL.md` — 第 2 步要重切 story 時 DELEGATE
- `../formulation/scripts/check_spec.py` — 交件前自檢（第 3 步）。**在隔壁 skill**：本 skill 只跑它，不改它

---

## 前置確認（Ask user）

只有一項：**是哪一個 feature 的 `intent.md`**。`specs/ongoing/` 底下只有一個 `intent.md` 就用它，不問；
有好幾個而使用者沒指名時問一次。

NEVER: 沒有 `intent.md` 時開始，或拿對話裡的描述代替它。規格要對得上一份有人說過 yes 的意圖；沒有它，
寫出來的每一條都是猜的。告訴使用者先跑 `/interview-me` 並同意存檔，然後停。

## 流程

每一步都寫成一串動作，開頭的詞說明這一步在做什麼：

| 詞 | 意思 |
| --- | --- |
| `READ` | 讀檔，不寫 |
| `WRITE` | 寫進 `spec.md`（本 skill 不寫別的檔） |
| `CHECK` | 對照一條規則判是或否；不成立就照那一行寫的去處 |
| `RUN` | 跑腳本，輸出留到回報 |
| `DELEGATE` | 讀另一個 skill 的 `SKILL.md`，照它做完再回來；只用在第 2 步 |
| `STOP` | 回報後結束這一輪，不往下做 |

每一步第一行是**產出**，最後一行是**做完的樣子**與下一步；做完的樣子不成立，就不往下走。

### 1. 寫需求部分

產出：`spec.md`——需求各節、`## Scope`、FR／AC、`## Edge Cases`；寫不出來的列成問題

1. READ `references/spec-format.md`，骨架照抄；`examples/minimal-spec.md` 是寫好的樣子。
2. READ `intent.md`。
   CHECK 同目錄還沒有 `spec.md`、而 `docs/specs/<feature>/spec.md` 存在（這是一次變動）→ WRITE 把它複製成 `spec.md`，
   拿掉第一行 archive 標頭，在 `**最後更新**` 下一行寫 `**基於**：<標頭記的 <date>-<feature>>`，`### 版本修訂歷史` 表尾加一列
   `| — | <今天> | 基於 <date>-<feature> 起頭 | <intent.md 的 Outcome> | — |`——這次的改動接在它下面，下游靠它分出哪幾列是這次的；之後照〈再跑：修補，不重寫〉
   修補，下面第 3–7 項只用在這次新增或改動的部分。
3. WRITE 照下表把每一樣寫到它的位置；沒有的節照骨架的順序插進去，寫為什麼空。寫進規格時不標來源：

   | `intent.md` | `spec.md` |
   | --- | --- |
   | Outcome、Why now | `### Background`、`### Goals` |
   | User | `### Persona` 的 `#### P-<n>`；五欄裡意圖檔沒說的寫「（意圖檔沒說）」 |
   | Success | `## Success Metrics` |
   | Constraint | `## Assumptions / Constraints`；是品質屬性的進 `## Non-Functional Requirements` |
   | Out of scope | `### Non-Goals` |
   | 描述了一個會改變行為的規則或具體例子 | 所屬 story 底下的 `**FR-<n>**` 與 `- **AC-<n>.<m>**` |

4. WRITE `## User Stories`：從 Outcome 與 User 切出 story（`### US-<n> · <slug>`、「身為…」一句）。
   優先級意圖檔沒說時寫 `**優先級**：（意圖檔沒說）` 並列一題問題。
5. CHECK 每條 FR 與 AC 都說得出是 `intent.md` 哪一行（不寫在檔上，但要說得出）；有 `**基於**` 時，沿用基準沒改的那幾條
   追到上一次交付，新增或改動的追到這次的 `intent.md`。說不出來 → 列成問題，不寫那條規則。
6. CHECK 每條 AC 的值都照 `intent.md` 寫的例子；要**新算一個數字**才寫得出來的 → 列成問題。
7. WRITE `## Edge Cases`：失敗、併發、空值、重複、權限邊界一類一類找，每一條指向涵蓋它的 AC；
   找不到 AC 的寫「（沒有 AC）」並列一題問題（`references/spec-format.md`〈Edge Cases〉）。

IMPORTANT: 意圖檔通常只有六行，問題會很多。這是正常的現況，不是寫失敗了——照實列，不要為了讓規格看起來完整而補規則。

MUST NOT: `intent.md` 只有結論、沒有例子時，從結論編一個例子。那條 FR 的 AC 寫不出來，就列成問題。

#### 問題

寫的時候發現的洞，在受影響 story 的 `#### Question`（不屬於任何 story 就 `## Open Questions`）加一題，格式照
`references/spec-format.md`〈寫規格時發現的洞〉：`- Q-<n>：<要問的事>`（題號接 `spec.md` 最大的號），底下
`**影響**`（什麼定不下來）、`**該問誰**`。本文說「列成問題」都是這個動作。

**做完的樣子**：每條 FR／AC 都說得出來自 `intent.md` 哪一行、每個 AC 的值都對得到例子、每則 story 有優先級
或一題問題、`## Scope` 寫了、五類邊界都找過；寫不出來的都列成了問題。→ 第 2 步

### 2. 收尾檢查

產出：重切過的 `## User Stories`（需要時）；不成立的列成問題

1. CHECK **角色**：`### Persona` 的每個角色至少被一條 FR 的主詞或一則 story 的 `身為` 用到，FR 與 story
   用到的角色都在 `### Persona` 裡。不成立 → 列成問題。
2. CHECK **型別**：每則 story 底下的 FR 要嘛全是改變世界的（命令），要嘛全是只讀的（查詢）。不成立 →
   DELEGATE `../story-splitting/SKILL.md`，沿型別切開——`.feature` 一檔只能是 `@command` 或 `@query`。
3. CHECK **大小**：一則 story 的 FR 多到講的已經不是同一件事（三條以上各自獨立的規則就要懷疑）→ 同上，先切。
4. WRITE 重切的結果寫進 `## User Stories`；`## Scope` 的表跟著改。

**同目錄有 `plan.md` 之後不再重切**：`.feature` 與票已經掛在舊的切法上。要重切只能列一題問題，並記修訂。

**做完的樣子**：三項都成立，或不成立的都切了、列成了問題。→ 第 3 步

### 3. 自檢

產出：`check_spec.py` 的輸出（進回報）、照它修過的 `spec.md`

1. RUN `python3 <ai-bdd>/skills/formulation/scripts/check_spec.py <專案根>`。
2. CHECK 抓到的每一條：寫錯了 → 修 `spec.md`；`intent.md` 裡沒有 → 列成問題。
3. CHECK 再跑時 `.feature` 已經存在，覆蓋比對會報這一輪新增或改動的 AC「漏了」。**只有這幾條**是
   預期的：之後由 `plan` 補，不列成問題、也不跳過。

它**查不出**一條規則是不是編的——那是第 1 步第 5 項的事。

**做完的樣子**：除了上面預期的「漏了」，全過；輸出留著貼進回報。→ 第 4 步

### 4. 詞彙

產出：`## Domain Concepts` 的 `### 詞彙`；有爭議的詞列成問題

1. READ `docs/CONTEXT.md`（專案的現況詞彙；沒有就是第一個 feature）。
2. WRITE `## Domain Concepts` 的 `### 詞彙`：`intent.md` 裡定義過的詞，一詞一列。欄位固定，
   `archive` 才能原樣追加進 `docs/CONTEXT.md`：

   | 詞 | 定義 | 為什麼要定義 |
   | --- | --- | --- |
   | 到期日 | 借出當天加 14 天，遇休館日順延到下一個開館日 | 「兩週內還」的兩週不是 14 個開館日 |

   最後一欄不是裝飾——不需要解釋為什麼要定義的詞，通常本來就沒有歧義。
3. CHECK 詞義有爭議、或跟 `docs/CONTEXT.md` 裡同一個詞的定義不同 → 列成問題。**只轉錄，不裁決。**

MUST NOT: 寫 `docs/CONTEXT.md` 或 `docs/` 底下任何檔案。詞彙等這個 feature 做完，由 `archive` 併進去。

**做完的樣子**：`### 詞彙` 寫了（沒有內容的寫為什麼空）；有爭議的詞列成了問題。→ 第 5 步

### 5. 交回，然後停

產出：給使用者的回報

1. RUN `check_spec.py`：除了第 3 步說的覆蓋比對「漏了」，其餘全過。
2. STOP 照〈完成後〉回報，然後結束這一輪。

MUST NOT: 呼叫 `spec-by-example`、`plan`、`formulation`，或接著做下一步。下一步由使用者決定：答掉問題、改 `intent.md`
再跑本 skill、叫 `/spec-by-example` 寫驗收旅程給需求方確認，或帶著問題叫 `/plan`。

MUST NOT: 寫任何技術決定——Tech Stack、seam、模組、契約、測試層級。那些在 `plan.md`；`spec.md` 要讓需求方整份讀得懂。

**做完的樣子**：`check_spec.py` 只剩預期的「漏了」；回報後停下。

### 再跑：修補，不重寫

`intent.md` 改過之後再跑本 skill，**修補**既有的 `spec.md`，從第 1 步重跑：

1. READ 新的 `intent.md`；每一題問題在它裡面找答案，答到了就寫成 FR／AC，整題刪掉（題號不留、也不被引用）。
2. WRITE 新的 FR／AC 接著編號，**不重排**——`.feature` 的 `@example-n.m` 掛在上面，重排會讓 tag 安靜地
   指到另一條規則。
3. WRITE 同目錄已有 `plan.md`、或 `spec.md` 有 `**基於**` 的，改動的每一條在 `### 版本修訂歷史` 記一列（改了什麼、為什麼）——
   `.feature` 與程式碼已經照舊版寫了，`formulation` 與 `plan` 靠這幾列知道要改哪裡；兩者都沒有的不記。
4. CHECK 舊版 `spec.md` 照 `references/spec-format.md` 的順序改名併節，不改規則的內容：拿掉 `### 原文`、
   `**狀態**`、`**結束方式**`、每行的 `← …` 來源標記；補上缺的節。

## 產物

| 檔 | 哪一步寫 | 格式在哪 |
| --- | --- | --- |
| `specs/ongoing/<date>-<feature>/spec.md`（含 `## Scope`、`## Domain Concepts`） | 1–4 | `references/spec-format.md`；寫好的樣子 `examples/minimal-spec.md` |

MUST: 只新增或修改上表的產物，**不修改專案既有的任何其他檔案**——`intent.md` 一個字都不動，`docs/` 底下也不碰。

## Verification

交回前逐項確認；任何一項答「否」就不交——修好，或在回報裡明說哪一項沒過：

- [ ] 每條 FR／AC 都說得出是 `intent.md` 哪一行；檔上沒有 `←`，`Q-<n>` 只出現在還沒答的題（`check_spec.py` 第 19 項）
- [ ] 每條 AC 的值都來自 `intent.md` 的例子；只有結論沒有例子的 FR 列成了問題，沒有編一個
- [ ] 每一題問題都寫了影響與該問誰
- [ ] 沒有對使用者提任何需求問題；`intent.md` 沒有被改過
- [ ] 跑了 `check_spec.py`，輸出貼在回報裡；沒過的只有覆蓋比對裡這一輪新改、`.feature` 還沒跟上的 AC
- [ ] `spec.md` 裡沒有任何技術決定（Tech Stack、seam、模組、契約、測試層級）
- [ ] 再跑時 FR／AC 編號沒有重排；有 `plan.md` 或 `**基於**` 時改動的每一條都記了修訂
- [ ] 這是一次變動（`docs/specs/<feature>/spec.md` 存在）時，`spec.md` 從它複製、寫了 `**基於**`
- [ ] 詞彙寫在 `## Domain Concepts`；`docs/` 底下沒有任何檔案被碰
- [ ] 沒有呼叫 `spec-by-example`、`plan` 或 `formulation`，也沒有寫任何 `.feature`

## 完成後

告訴對方：

1. `spec.md` 寫了幾則 story、幾條 FR、幾條 AC；收尾檢查重切了哪幾則、為什麼
2. 還有幾題問題，各自擋住什麼（列題目，不列答案）
3. `check_spec.py` 跑出什麼——過了就說「全過」，抓到就說抓到哪幾條、怎麼處理
4. `## Domain Concepts` 新增或改了哪些詞彙；`## Edge Cases` 有幾條找不到 AC
5. 下一步的選項：補 `intent.md` 再跑 `/spec`；叫 `/spec-by-example` 寫驗收旅程給需求方確認；或帶著問題叫 `/plan`
   （問題會進 `plan.md` 的 `## 缺口`）
