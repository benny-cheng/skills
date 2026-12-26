---
name: spec-by-example
description: >
  把 `spec.md` 寫成業務語意的驗收旅程——`specs/ongoing/<date>-<feature>/acceptance/*.feature`，
  幾條可 demo 的長流程、只用業務語言、每條用 `@covers-<n>.<m>` 標出走過的 AC、未定的地方
  就地標 `# [need clarification]`——讓需求方對著能 demo 的流程讀規格。不執行、不訪談、不改 `spec.md`。
  `spec` 之後由使用者手動 `/spec-by-example`，給需求方確認規格符不符合業務。
  觸發詞：「寫驗收旅程」「spec by example」「業務版的 feature」「給業務方看的 feature」
  「把 spec 寫成可以 demo 的流程」「acceptance 旅程」
  「業務語意的 feature」「產生驗收流程」「業務方看得懂的驗收情境」。
  English: write acceptance journeys, specification by example, business-readable
  feature file, demo-able journeys from the spec.
disable-model-invocation: true
---

# 驗收旅程 — 把 `spec.md` 寫成業務方讀得懂的流程

| | |
| --- | --- |
| **職責** | 把規格寫成幾條可 demo、只用業務語言的長流程，讓需求方對著它讀規格 |
| **讀** | `specs/ongoing/<date>-<feature>/spec.md`、`docs/CONTEXT.md`（有的話） |
| **寫** | `specs/ongoing/<date>-<feature>/acceptance/<旅程>.feature` |
| **上游** | 無——讀 `spec.md`，不管它是怎麼寫出來的；使用者手動 `/spec-by-example` |
| **下游** | 無；`# [need clarification]` 的清單回報給使用者 |
| **不做** | 不執行、不訪談、不寫 `spec.md`、不填答案、不寫 `spec.md` 沒有的結果 |

**它是規格，不是測試。** 不執行、沒有 step definition、不進 `features/`。程式版本的
`features/*.feature` 照舊由 `formulation` 寫（由 `plan` DELEGATE），來源照舊只有 `spec.md`。
每條旅程標出它走過哪幾條 AC，每個結果都是 `spec.md` 裡已經有的。

## When to Use

- `spec` 寫完 `spec.md`，要給需求方一份能對著讀的流程，確認符不符合業務
- `spec.md` 修補過，既有旅程要跟著改
- 使用者要一份業務方讀得懂的 feature

## Skill Boundaries

| 情況 | 改用 |
| --- | --- |
| `spec.md` 不存在 | `spec`（它讀 `intent.md`） |
| 要把規格的問題補上答案 | `interview-me`（第二輪問需求方，寫進 `intent.md` 的 `## 補問`），再跑 `spec` |
| 寫可執行的 `features/*.feature` | `formulation` |

## References

- `rules/journey-format.md` — 六條規則、檔名、骨架。**寫之前先讀**
- `examples/借書看到期日.feature` — 對得上 `../spec/examples/minimal-spec.md` 的範例
- `../spec/scripts/check_spec.py` — 第 17 項稽核 `@covers-`。在 `spec`：只跑，不改

## Prerequisites (Ask user)

Check if: `spec.md` 存在，`## User Stories` 底下有 FR 與 AC。不是的話停下來，說先跑 `spec`。

`spec.md` 已經列著的問題（story 的 `#### Question`、`## Open Questions` 的 `- Q-<n>`）不擋本 skill，但旅程走到它們
卡住的地方時，那一行照第 3 步標 `# [need clarification] <題目原文>`（不寫題號，答掉就刪）——有洞的規格寫成旅程，洞不能被流暢的句子蓋住。

## Process

| 步驟 | 做什麼 | 要問使用者嗎 |
| --- | --- | --- |
| 1 | 讀 `spec.md`，挑旅程 | — |
| 2 | 照 `rules/journey-format.md` 寫旅程 | — |
| 3 | 定不下來的，就地標記，列進回報 | 不問——不訪談 |
| 4 | 跑 `check_spec.py`，第 17 項要過 | — |
| 5 | 回報給使用者 | — |

### 1. 讀 `spec.md`，挑旅程

產出：無，只讀——要寫的旅程清單：主流程一條，加少數結果明顯不同的變種

讀 `## Problem Statement`、`## User Stories` 每則的驗收情境、功能需求（FR）與邊界情況（角色取 story 的 `身為`）、
`## Out of Scope`，以及 `docs/CONTEXT.md` 的詞彙——跟 aixbdd `spec-by-example` 讀的東西一樣。邊界情況寫「還沒定」的那幾行，
旅程走到時照第 3 步標 `# [need clarification]`。挑的是**業務方會想看人走一遍的流程**：主流程一條，加少數結果明顯不同的變種。
一條旅程可以跨好幾則 story、好幾條 AC。`spec.md` 是 delta（有 `**基於**`）時，只為它列出的 story 寫旅程，
`@covers-` 可以指現況裡沒變的 AC（`check_spec.py` 拿合併後的集合比）。

### 2. 寫旅程

產出：`acceptance/<旅程>.feature`，每個 `Example:` 上方有 `@covers-`

照 `rules/journey-format.md`。每個 `Example:` 上方 `@covers-` 列出它走過的 AC。

MUST NOT: 寫出 `spec.md` 沒有的結果、規則或例子。旅程不執行，沒有任何東西會在之後
擋下一句「順手補上」的 `Then`——每個 `Then` 寫之前，先指出它是哪一條 AC。指不出來
就不寫，改走第 3 步。

### 3. 定不下來的，就地標記

產出：旅程裡的 `# [need clarification]` 標記，與回報裡同一份清單

寫到一半發現 `spec.md` 推不出來的東西（某個結果沒有 AC、兩條 AC 在同一條流程裡打架、
流程缺一個前置狀態），或走到 `spec.md` 已經列著的一題：

- 旅程裡緊貼那一行標 `# [need clarification] <問題>`；是 `spec.md` 已經列著的題，照抄題目原文，不寫 `Q-<n>`
- 回報裡列同一句，與它在哪個檔、哪條旅程

IMPORTANT: 標記一定要進回報。`spec` 只讀 `intent.md`，看不到旅程；標記要成為 `spec.md` 的問題，得由使用者帶去
`/interview-me` 問需求方、答案進 `intent.md` 的 `## 補問`，再跑 `/spec`。只標在旅程裡、不進回報，洞就安靜地留在一份沒有人會再讀的檔案裡。

MUST NOT: 寫 `spec.md`。它只有 `spec` 一個寫入者。不要自己答、不要問需求方——本 skill 跟 spec 一樣不訪談。

### 4. 跑 `check_spec.py`

產出：`check_spec.py` 的輸出（進回報）

```bash
python3 <ai-bdd>/skills/spec/scripts/check_spec.py <專案根>
```

第 17 項要過：每個 `@covers-` 都指得到 AC，每個 `Example:` 都有 `@covers-`。

### 5. 回報，然後停

產出：給使用者的回報：寫了哪些旅程、`check_spec.py` 的輸出、每一處 `# [need clarification]`

回報後停下，不呼叫 `spec`。告訴使用者：新的標記要成為規格的問題，得帶去 `/interview-me` 問需求方（答案進 `intent.md` 的 `## 補問`）
再跑 `/spec`；需求方讀旅程時說「不對」的地方也走同一條路。

### 再跑：修補，不重寫

`spec.md` 修補過之後再跑：動到的旅程改、`@covers-` 跟著改；答掉的
`# [need clarification]` 刪掉；新的 AC 視需要加一條旅程或併進既有的。沒動到的旅程不碰——
需求方已經讀過它們，重寫等於要他再讀一次。

## Outputs

| 檔 | 哪一步寫 | 格式在哪 |
| --- | --- | --- |
| `specs/ongoing/<date>-<feature>/acceptance/<旅程>.feature`——一個驗收主題一個檔，檔名用業務旅程命名 | 2、3 | `rules/journey-format.md`（骨架與六條規則）；完整範例 `examples/借書看到期日.feature` |

## Verification

交回前逐項確認；任何一項答「否」就不交——修好，或在回報裡明說哪一項沒過：

- [ ] 每個 `Example:` 上方都有 `@covers-`，且每一個都指得到 `spec.md` 的 AC
- [ ] 每個 `Then` 都指得出它是哪一條被 cover 的 AC；指不出來的沒有寫
- [ ] 旅程裡沒有 API、HTTP、欄位名、selector、資料表（`rules/journey-format.md` 第 1 條）
- [ ] 每個 `# [need clarification]` 都列進了回報，寫明在哪個檔、哪條旅程
- [ ] 跑了 `check_spec.py`，第 17 項過，輸出貼在回報裡
- [ ] 沒有寫 `spec.md`，也沒有自己答或去問需求方
- [ ] 再跑時沒動到的旅程沒有被重寫

## After Completion

告訴使用者：寫了幾個檔、幾條旅程、各自 cover 哪些 AC、有沒有 `# [need clarification]`
（有的話列出來），以及它們要帶去 `/interview-me`、再跑 `/spec`。
