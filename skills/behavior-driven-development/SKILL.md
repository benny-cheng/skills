---
name: behavior-driven-development
description: >
  在一個已經寫好的 `.feature`（或它的一段）裡，用 red／green／refactor 三個入口之一，一次
  一個 slice 推進實作：red 只建立對應這個 slice 的失敗訊號、green 只補目前 failure 需要的
  最小程式、refactor 只在綠燈保護下整理。不產 `.feature`、不改場景文字、不翻狀態 tag、
  不跨出指定範疇；規格有洞就停下回交。ai-bdd 層：`plan.md` 驗收方式是 BDD 時，`implement` 做票照〈做票〉用它，或使用者手動叫 `/behavior-driven-development`。
  觸發詞：「先讓它紅」「讓這個場景紅」「讓這個場景變綠」「紅綠重構」「bdd red」「bdd green」
  「bdd refactor」「這個 scenario 做到綠」「在綠燈下整理 step definition」「一個 slice 一個 slice 做」。
  English: red green refactor, make this scenario fail first, make this scenario pass,
  refactor under green, drive one scenario at a time, bdd red, bdd green, bdd refactor.
disable-model-invocation: true
---

# BDD — 一個 slice，一個入口

| | |
| --- | --- |
| **職責** | 在指定的 `.feature` 範疇裡，用 red／green／refactor 其中一個入口，一次一個 slice 把場景推進到那個入口的完成條件 |
| **讀** | 指定的 `.feature`（`@ready` 或 `@wip`）、`plan.md` 的技術決定、既有的 step definition／測試／產品程式碼；做票時加上那張票節 |
| **寫** | step definition、測試、產品程式碼；做票時 `.feature` 第一行的 `@wip` |
| **上游** | `implement` 做票時遇到對到票 AC 的 `.feature`（經 `../../README.md`〈ai-bdd 層〉進〈做票〉），或使用者手動叫 `/behavior-driven-development` |
| **下游** | 回報給呼叫它的人，並建議下一次從哪個入口繼續 |
| **不做** | 不寫 `specs/` 底下任何檔案、不產或改 `.feature` 的文字、不改 `spec.md`／`plan.md`、除了〈做票〉的 `@wip` 不翻狀態 tag、不勾票、不跨出指定範疇、單獨叫用時一次不進兩個入口 |

**每次只進一個入口，同一時刻只處理一個 slice。** 紅燈是用來驅動的，不是事後補的：沒看過
對應這個 slice 的失敗，就沒有理由寫下一行產品程式碼。

## When to Use

- `implement` 做一張票、`plan.md` 的驗收方式是 BDD：照〈做票〉，場景就是票的驗收測試
- 使用者手動叫 `/behavior-driven-development`：只推進一個場景的某一步，不做整張票。三個入口都可以用

本 skill 設了 `disable-model-invocation: true`，模型不會自己觸發它：它的觸發詞跟
`implement` 重疊，兩個都能被觸發時，使用者看不出模型挑了哪一個。

## Skill Boundaries

| 情況 | 改用 |
| --- | --- |
| 還沒有 `.feature` | `formulation`（spec 之後、implement 之前） |
| 要做完**一整張票**：跑專案閘門、勾驗收條件、commit | `implement`——它管票，本 skill 管票裡的場景；`verify`、`review` 之後才合回、翻 `@review` |
| 要改場景的文字、例子或規則 | 使用者改 `intent.md` 再跑 `spec`；本 skill 不碰 `.feature` |
| 要決定 seam、模組、契約 | `plan` |
| 要決定先做哪張票 | `plan` |

跟 `implement` 的分界：**它回答「這張票做完了沒」，本 skill 回答「這個 slice 在這個入口
做到位了沒」。** 做票時只做那張票 `涵蓋 AC` 對到的場景，不順手做下一張的。

## References

- `rules/slice.md` — 什麼是一個 slice、先做哪一個、什麼時候算做完、Scenario Outline 怎麼算
- `rules/red.md` — `red` 入口。**進 red 之前讀**
- `rules/green.md` — `green` 入口。**進 green 之前讀**
- `rules/refactor.md` — `refactor` 入口。**進 refactor 之前讀**
- `references/inner-loop.md` — green 補產品程式碼時規則放哪一層、怎麼接到 seam
- `references/step-definitions.md` — 寫或整理 step definition 的做法
- `../formulation/references/step-grammar.md` — 步驟的封閉文法；新步驟要照它寫

## Prerequisites (Ask user)

做票時範疇與入口由〈做票〉定，不必問。使用者手動叫 `/behavior-driven-development` 時：

Ask user: 以下兩項不明確就先問，不要自己挑。

1. **範疇**：哪一個 `.feature`，或它的哪一段（一個 `Rule:`、幾個 `@example-N.M`）。
   範疇決定「順手多做」的界線在哪——沒有它，每個相鄰的場景看起來都該一起做
2. **入口**：`red`、`green` 還是 `refactor`。三者的完成條件不同，猜錯入口等於做錯事

Check if: 指定的 `.feature` 存在，而且狀態 tag 是 `@ready` 或 `@wip`。是 `@draft` 就停下——
那份檔被人手動暫停了（`../formulation/references/state-tags.md`），照它做出來的行為可能已經不算數。

---

## Process

| 步驟 | 做什麼 | 讀哪個 rule |
| --- | --- | --- |
| 1 | 對齊範疇與入口 | — |
| 2 | 盤點測試入口與既有抽象 | — |
| 3 | 選下一個 slice | `rules/slice.md` |
| 4 | 照入口把這個 slice 做到完成條件 | `rules/red.md`／`green.md`／`refactor.md` |
| 5 | 還有下一個 slice 就回到 3，否則停 | `rules/slice.md` |
| 6 | 回報 | — |

### 1. 對齊範疇與入口

產出：這次的範疇（一個 `.feature`、一條 `Rule:` 或幾個 `@example-N.M`）與入口

讀指定的 `.feature` 範疇、`plan.md` 的 `## Implementation Decisions` 與 `## Testing Decisions`
（seam 在哪一層、每個例子在哪一層測）。做票時範疇是票節 `涵蓋 AC` 對到的 `@example-N.M`。

### 2. 盤點測試入口與既有抽象

產出：最窄的重跑命令；可沿用的 step definition、fixture、替身與落點

動手之前先看專案現在有什麼：

| 盤點什麼 | 為什麼 |
| --- | --- |
| **最窄的重跑命令**——能只跑一個場景嗎？一條 `Rule`？一個檔？ | 回饋越窄，失敗越好歸因。實測場：`go test -count=1 ./test/acceptance/ -v -godog.format=progress -godog.tags=@example-2.1`，看輸出的場景數不是 0；`Scenario Outline` 最窄只能到整張 `Examples:` 表 |
| 既有的 step definition（實測場 `make steps`） | 同一句話兩種寫法就是兩支函式，而它們會分岔 |
| 既有的 fixture、測試替身、建態的 helper | `Given` 要擺的狀態，多半已經有人擺過 |
| 測試與產品程式碼的落點 | 沿用既有結構，不另起一套平行目錄 |

SHOULD NOT: 把「先跑整包比較保險」當預設。跑不到單一場景時，選最小可接受的範圍，並在回報
裡寫明用了哪個範圍、為什麼不能更窄。

### 3. 選下一個 slice

產出：下一個要做的 slice（一個 `@example-N.M`）

照 `rules/slice.md`：一個 slice 是一個 `Example:`（一個 `@example-N.M`）；範疇內先做能形成
最小、最獨立回饋的那一個。

### 4. 照入口推進

產出：這個 slice 達到入口的完成條件（見下表最右欄）

| 入口 | 起點 | 可以動 | 完成條件 |
| --- | --- | --- | --- |
| `red` | 這個 slice 還沒有對應的失敗 | step definition 骨架、fixture、斷言、讓測試跑得起來的最小通路 | 窄範圍重跑，看到**對應這個 slice** 的失敗：`step is undefined` 或斷言失敗，不是 parse error 或別處的錯 |
| `green` | 這個 slice 現在是紅的，而且看過那個失敗 | 讓目前這個失敗消失所需的最小程式 | 這個 slice 單獨綠，範疇內原本綠的仍然綠 |
| `refactor` | 範疇內全綠 | 重複的 step、型別轉換的邊界、支撐層的命名與結構 | 整理前後各跑一次，結果相同且全綠 |

MUST: 入口的起點不成立就不要開始，改回報該先進哪個入口。`green` 沒有紅燈可依、
`refactor` 不在綠燈下，做出來的東西都沒有任何測試在保護。

### 5. 下一個 slice，或停

產出：回到第 3 步，或停下的原因（下表其中一項）

當前 slice 達到完成條件、範疇內還有下一個、而且沒有碰到下表任何一項，就回到第 3 步，
**用同一個入口**做下一個。

| 碰到 | 怎麼辦 |
| --- | --- |
| 場景跟規則打架、少一個邊界、`Then` 推不出來 | **停**。回報是哪個場景、缺什麼；做票時記進票節的 `#### 缺口`。只是少一個邊界時，照 `implement` 的〈暫定行為〉選一個、用測試釘住後繼續，不是整張票停下 |
| 要讓它綠，得改範疇外的場景或別張票的行為 | **停**，回報耦合在哪 |
| 失敗訊號混在一起、分不出是哪個 slice 的 | **停下修紅燈的品質**，不要再鋪下一個 |
| 該換入口了（紅完要綠、綠完要整理） | **停**，在回報裡建議下一個入口——換入口是下一次呼叫的事 |

MUST NOT: 為了讓場景綠而改 `.feature` 的任何文字。場景是需求方同意過的驗收條件；
改它來換進度，等於沒有人同意過那條規格。

### 6. 回報

產出：給呼叫者的回報，內容見〈After Completion〉


## 做票：驗收方式是 BDD 時的 `implement`

`plan.md` 的驗收方式是 BDD、`implement` 做一張票時（`features/` 裡掛 `@example-N.M` 的場景對到票節 `涵蓋 AC` 的 `AC-N.M`），`implement` 的六步照走，
只換掉下面幾處：

| `implement` 的步驟 | 驗收方式是 BDD 時 |
| --- | --- |
| 開工 | 涵蓋的 `.feature` 第一行 `@ready` → `@wip`；已經是 `@wip`（別張涵蓋同一檔的票先開工了）就不動。`@draft` 就停下（`../formulation/references/state-tags.md`） |
| 2 測試先紅 | 不另寫驗收測試：場景就是。照 `red` 入口（`rules/red.md`）把每個對到的場景接上 step definition，紅得對才往下；寫法照 `references/step-definitions.md` |
| 3 轉綠 | 照 `green` 入口一個場景一個場景轉綠，規則先進 domain、單元測試先紅（`references/inner-loop.md`） |
| 4 整理 | 照 `refactor` 入口，在綠燈下整理重複的步驟、轉換與支撐層 |
| 5 這張票綠 | 驗收測試命令是票節 `**驗證**` 的 tag 運算式（`@example-N.M` 組成）。「或」每個 runner 寫法不同，寫錯會選到 0 個場景照樣成功：數輸出裡帶這些 tag 的場景，逐條對上 `涵蓋 AC`，不信 runner 的總數 |

做票時三個入口依序做完，每個入口仍守它自己的完成條件；單獨叫用時才是一次一個入口。`@review` 不在這裡翻——
`review` 合回之後才判（`../formulation/references/state-tags.md`）。

---

## Outputs

| 檔 | 哪一步寫 | 格式在哪 |
| --- | --- | --- |
| step definition | 4 | `references/step-definitions.md`、`../formulation/references/step-grammar.md` |
| 測試（含內迴圈的單元測試） | 4 | `references/inner-loop.md` |
| 產品程式碼 | 4（green、refactor） | `references/inner-loop.md`；落在專案既有的結構裡 |
| `.feature` 第一行的 `@wip`（只在〈做票〉） | 〈做票〉開工 | `../formulation/references/state-tags.md` |

MUST: 不寫 `specs/` 底下任何檔案、不改 `.feature` 的文字——票節的勾選與 `#### 缺口` 是 `implement` 的；狀態 tag 只有〈做票〉的 `@wip` 歸這裡。

## Verification

交回前逐項確認；任何一項答「否」就不交——修好，或在回報裡明說哪一項沒過：

- [ ] 這次只進了一個入口；做過的每個 slice 都在指定範疇內
- [ ] `red`：每個 slice 都用窄範圍重跑看過對應它的失敗，命令與失敗訊息在回報裡；沒有補產品行為
- [ ] `green`：每個 slice 的補碼都從看過的那個失敗出發；每個 slice 各自有一次獨立的綠燈，命令與結果在回報裡
- [ ] `refactor`：整理前後各跑一次且結果相同；沒有改變任何場景驗的行為
- [ ] 寫新步驟前查過既有的 step definition，沒有同一句話兩種寫法
- [ ] `.feature` 的文字、`spec.md`、`plan.md` 都沒有被改；狀態 tag 只在〈做票〉改過 `@wip`
- [ ] 碰到規格的洞或範疇外的耦合時停下來回報了，沒有自己決定

## After Completion

告訴對方：

1. 進的是哪個入口、範疇是什麼
2. 做了哪幾個 slice，各自的重跑命令與結果（紅的貼失敗訊息，綠的貼通過）
3. 動了哪些檔（step definition／測試／產品程式碼各一句）
4. 停下來的原因：做完了、碰到上表哪一項、或該換入口
5. 建議下一次從哪個入口、哪個 slice 繼續
