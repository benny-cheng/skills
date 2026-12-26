---
name: gherkin-and-dsl
description: >
  檢查 `.feature` 與 `features/dsl.md` 能不能同時讓需求方讀懂、讓人照著寫 step definition 不必腦補：
  跑 `check_dsl.py` 確認每個步驟恰好命中 DSL 的一列，再照標準判 Rule 是否原子、Example 是否只有一個 When、
  Gherkin 有沒有露出技術細節、句型該不該共用、Data Table 用得對不對、Then 有沒有驗到權威狀態、DSL 每列五欄齊不齊。
  由 `formulation` 寫完 `.feature` 後 DELEGATE，當場修；單獨叫用時只回報、不改檔。
  觸發詞：「檢查 feature 檔」「gherkin 寫得好不好」「DSL 對不對」「步驟句型收斂」「step 對不到 DSL」
  「這句 Given 太胖」「Then 夠不夠嚴」「審 .feature」。
  English: review the feature files, check gherkin against the DSL, audit step phrases, tighten Given/When/Then,
  is every step covered by the DSL.
disable-model-invocation: true
---

# GHERKIN AND DSL — 讀得懂，也寫得出測試

| | |
| --- | --- |
| **職責** | 檢查 `.feature` 與 `features/dsl.md`：每個步驟恰好命中一列 DSL，Gherkin 只講業務，DSL 足以直接寫 step definition |
| **讀** | `features/*.feature`、`features/dsl.md`、`spec.md` 的 FR／AC 與 `docs/CONTEXT.md`（對照用詞） |
| **寫** | 流程內：`features/<story-slug>.feature` 與 `features/dsl.md`，只修 `formulation` 這一輪寫的；單獨：不寫檔 |
| **上游** | `formulation`（第 6 步 DELEGATE）；也可單獨使用 `/gherkin-and-dsl` |
| **下游** | 回 `formulation` |
| **不做** | 不改 `spec.md`、不新增或刪除 Example、不改 `@rule-`／`@example-` tag、不改規則的意思、不寫 step definition |

**修句子，不修規則。** 這一步能做的是收斂句型、拆胖句子、補齊 DSL 的列；一改就會變更意思的（拆 Rule、加例子、
換斷言），交回 `formulation`，由它交回 `spec`。

## When to Use

- `formulation` 寫完 `.feature` 與 DSL，要檢查一次（DELEGATE 進來）
- 想知道既有的 `.feature` 寫得好不好、步驟對不對得到 DSL
- step definition 寫到一半發現某句看不出要驗什麼

## Skill Boundaries

| 情況 | 改用 |
| --- | --- |
| 要把 `spec.md` 翻成 `.feature`、新增場景 | `formulation` |
| 要改 FR、AC | `spec` |
| 要寫 step definition、讓場景變綠 | `implement` |
| 要稽核 `spec.md` 本身、`.feature` 與 `spec.md` 的覆蓋 | `spec` 的 `scripts/check_spec.py` |

## References

- `rules/standards.md` — G1–G9，判一份 `.feature` 與 DSL 合不合格。**第 3 步之前先讀**
- `references/dsl-format.md` — `features/dsl.md` 的骨架、五欄、實作語意怎麼用業務語言寫、範例
- `scripts/check_dsl.py` — 機械檢查：命中零列、命中多列、重複的句型、Data Table 用在不支援的列、沒人用的列
- aixbdd 的 `gherkin-and-dsl` 與 `dsl-refine`（Waterball Software Academy，Apache-2.0）——DSL 詞彙表與五欄、
  每個步驟恰好命中一列、Then 不只看回應、Rule 原子化與一個 Act 的判準；文字是本專案自己寫的

## Prerequisites (Ask user)

Check if: `features/` 底下有 `.feature`、而且有 `features/dsl.md`。沒有就停下：要先由 `formulation` 寫，這裡沒有東西可查。

---

## Process

| 步驟 | 做什麼 | 要問使用者嗎 |
| --- | --- | --- |
| 1 | 認模式：流程內或單獨 | — |
| 2 | 跑 `check_dsl.py` | — |
| 3 | 照 `rules/standards.md` 逐條判 | — |
| 4 | 流程內：修；單獨：回報 | — |

### 1. 兩種模式

產出：這次是流程內還是單獨，以及要看哪幾個 `.feature`

| 模式 | 範圍 | 找到問題時 |
| --- | --- | --- |
| 流程內 | `formulation` 這一輪寫或改的 `.feature`，與 DSL 裡它們用到的列 | 能修的當場修，不能修的交回 `formulation` |
| 單獨 | 使用者指定的 `.feature`，沒指定就全部 | 只回報，**不寫任何檔案** |

### 2. 機械檢查

產出：`check_dsl.py` 的輸出

```bash
python3 <skill>/scripts/check_dsl.py <專案根>
```

它只管拓樸：命中零列是 DSL 漏了，命中多列是句型重疊或重複。句子的意思一不一致、一列寫得夠不夠，它看不出來——那是第 3 步。

### 3. 照標準判

產出：問題清單——每一條寫哪個檔哪一行、違反 G 幾、為什麼、能不能在這裡修

1. READ `rules/standards.md` 與 `references/dsl-format.md`。
2. 逐個 Example 走一次 G1–G7，逐列 DSL 走一次 G8，最後用 G9 看有沒有抽象過頭。

判準：能不能在這裡修，看修完**意思變不變**。收斂成同一個句型、把一句拆成兩句、補齊 DSL 的欄——意思不變，可以修。
拆 Rule（G1）、多一個 Example、換一個斷言——意思變了，不在這裡修。

### 4. 修，或回報

產出：流程內是改好的 `.feature` 與 `features/dsl.md`，加上交回 `formulation` 的清單；單獨是給使用者的回報

- 流程內：修完重跑第 2 步，直到沒有失敗；改句型時 `.feature` 與 DSL 一起改，不只改一邊。意思會變的交回 `formulation`
- 單獨：把第 2、3 步的結果攤給使用者，說哪些要回 `/formulation` 改、哪些其實是 `spec.md` 的洞

MUST NOT: 改 `@rule-`／`@example-` tag、新增或刪除 Example。覆蓋稽核靠 tag 對回 `spec.md`；這裡動了，`check_spec.py`
對到的就不再是需求方點過頭的那一份。

---

## Outputs

| 檔 | 哪一步寫 | 格式在哪 |
| --- | --- | --- |
| `features/<story-slug>.feature`——流程內才寫，只改句子 | 4 | `../formulation/SKILL.md`〈步驟文法〉、`rules/standards.md` |
| `features/dsl.md`——流程內才寫 | 4 | `references/dsl-format.md` |

## Verification

- [ ] 跑了 `check_dsl.py`，沒有失敗；輸出貼在回報裡，沒人用的列照實列出
- [ ] 每個 Example 走過 G1–G7，每列 DSL 走過 G8
- [ ] 沒有改 tag、沒有新增或刪除 Example、沒有改 `spec.md`
- [ ] 單獨叫用時沒有寫任何檔案

## After Completion

告訴對方：`check_dsl.py` 的結果（幾個步驟、幾列、幾個沒人用）、找到幾個問題各違反哪一條、修了幾個、交回
`formulation` 幾個（其中幾個其實是 `spec.md` 的洞）。流程內回 `formulation` 第 6 步；單獨叫用就停。
