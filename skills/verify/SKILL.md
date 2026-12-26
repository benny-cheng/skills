---
name: verify
description: >
  `implement` 說一張票做完了，verify 拿證據確認：在新的 session 重跑這張票的驗收測試與專案的驗證閘門、貼原始輸出、
  測試數不是 0，逐條 `涵蓋 AC` 指出哪個測試在保護它、那個測試看過紅，斷言沒有被改弱。不寫產品程式碼、不修測試，
  只在票節記一行結果；不過就退回 `implement`。SDD 七步流程的 verify 步驟，每張票一次。
  觸發詞：「verify 03」「驗這張票」「這張票真的做完了嗎」「確認測試都過」「拿證據」「跑閘門給我看」。
  English: verify ticket N, prove the ticket is done, run the gate, check every acceptance criterion has a test.
disable-model-invocation: true
---

# verify — 拿證據，不拿感覺

| | |
| --- | --- |
| **職責** | 在新的 session 重跑一張票的驗收測試與閘門，逐條 AC 對到一個看過紅的測試，斷言沒被改弱；過了交 `review`，不過退回 `implement` |
| **讀** | `tasks.md`（這張票的票節）、`spec.md`（這張票的 AC）、`plan.md` 的 `## Commands` 與 `## Testing Decisions`、這張票的 commit（`git show`，本文寫著每條 AC 看過的紅） |
| **寫** | `tasks.md` 裡這張票的票節：`**verify**:` 一行，amend 進這張票的 commit |
| **上游** | `implement`（同一張票做完之後） |
| **下游** | `review <票號>`（通過時）；`implement <票號>`（不過時） |
| **不做** | 不寫產品程式碼、不改測試、不改 `spec.md`／`plan.md`、不勾驗收條件、不判斷程式寫得好不好（那是 `review`）、不合回主線 |

**沒有輸出就沒有通過。** 「應該會過」「我剛剛跑過」都不算；verify 的回報裡每個結論都要能指到一段貼出來的命令輸出。
用新的 session 跑，是因為做的人帶著「它應該是對的」的假設，那個假設正是要被檢查的東西。

## When to Use

- `implement` 回報一張票做完，要在交給 `review` 之前確認
- `review` 退回、`implement` 補完之後，再驗一次
- 想知道某張票的 AC 現在還有沒有測試保護（例如改了前面的程式碼之後）

## Skill Boundaries

| 情況 | 改用 |
| --- | --- |
| 測試紅了要修、AC 沒有測試要補 | `implement`——本 skill 只指出來 |
| 程式碼寫得好不好、有沒有做多、偏離 `plan.md` | `review` |
| 紅的原因是規格過期或規則打架 | 記進回報，使用者帶去 `/interview-me` 再跑 `spec` |
| 整個 feature 要交付 | `ship` |
| `plan.md` 的驗收方式是 BDD | 照 `../../README.md`〈ai-bdd 層〉verify 那一列：驗收測試是場景，另跑兩支檢查 |

## References

- `../plan/references/tasks-format.md` — 票節的 `**驗證**`、驗收測試怎麼帶 AC 編號、檢查點
- `../plan/references/tech-format.md` — `## Commands` 的閘門要能失敗
- `../debugging-and-error-recovery/SKILL.md` — 第 1 步命令紅時 DELEGATE，只用到重現與定位
- 「證據來自工具鏈」借自 AI-native SDLC playbook 的 Give Claude a feedback loop，見 `RESOURCES.md`

## Prerequisites (Ask user)

1. **哪一張票**：`verify <票號>`。沒帶就列出 `ticket/*` branch，讀各自 branch 上的 `tasks.md`（`git show ticket/<票號>:<feature 目錄>/tasks.md`——還沒合回的票，它的勾與紀錄只在自己的 branch 上），取驗收條件全勾、而 `**verify**:` 與 `**review**:` 兩種行裡的最後一行不是 `**verify**:` 通過的第一張（還沒驗過、上次驗不過、或驗過之後被 review 退回），講出來讓對方改
2. **在哪裡跑**：在這張票的 branch 上跑（在 worktree 裡做的，就在那個 worktree）；工作區要乾淨（有沒 commit 的改動 → 停下，退回 `implement`）
3. **驗收方式**：`plan.md` `## Testing Decisions` 沒有 `**驗收方式**`（改版前寫的 plan）→ 停下，請使用者跑 `/plan` 補上，再從 `implement` 重走這張票——不然有 `.feature` 的票會被當成 TDD 驗

---

## Process

| 步驟 | 做什麼 | 產出 |
| --- | --- | --- |
| 1 | 重跑 | 驗收測試、主線已完成的票、閘門三個命令的原始輸出與測試數 |
| 2 | AC 對帳 | 每條 `涵蓋 AC` → 保護它的測試、它看過的紅 |
| 3 | 斷言沒被改弱 | 這張票對既有測試的改動清單 |
| 4 | 記結果 | 票節的 `**verify**:` 一行與回報 |

### 1. 重跑

產出：下面三個命令的原始輸出（貼進回報）與各自的測試數；命令照票節 `**驗證**`；它的 runner、旗標或篩選語法跟 `plan.md` `## Commands` 不一樣時，用 `## Commands` 的 runner 與旗標套上這張票的篩選（`涵蓋 AC`），回報裡寫出來

```bash
<票節驗證：這張票的驗收測試>       # 篩選只選 涵蓋 AC
<已完成的票的驗收測試>             # tasks-format〈完成〉；各票節 **驗證** 的篩選接成一個「或」；還沒有這種票就省略
<票節驗證：閘門>
```

- runner 有測試快取就繞過（`go test -count=1` 這類）——快取的綠不是這一次的綠
- MUST: 數輸出裡名稱（TDD）或 tag（BDD）帶 `涵蓋 AC` 編號的測試，逐條對上 `涵蓋 AC`；runner 印的總數不算——`node --test` 會把沒選中的檔也算成通過的測試，tag 運算式的「或」寫錯會選到 0 個場景，兩種都照樣 exit 0。記的測試數是數出來的那個，不是 runner 印的
- 還沒有已完成的票時，第二個命令不跑，回報與 `**verify**:` 寫「已完成的票：無」
- 閘門的每一段都要真的跑到；看不到某一段的輸出（lint 沒跑、產碼檢查被跳過），就當它沒過
- 任何一個命令紅：DELEGATE `../debugging-and-error-recovery/SKILL.md` 的重現與定位（reproduce → localize），只做到說得出
  「哪個測試、因為什麼原因紅」為止，寫進回報——修是 `implement` 的事，本 skill 不改程式

### 2. AC 對帳

產出：一張表——每條 `涵蓋 AC`、保護它的測試名稱、那個測試看過的紅

| 檢查 | 不成立時 |
| --- | --- |
| 每條 `涵蓋 AC` 都有至少一個名稱帶它編號的驗收測試 | 不過：哪條 AC 沒有測試 |
| 測試的 Given／When／Then 用的是 AC 例子的值（讀測試本文，對 `spec.md` 的原話） | 不過：測試驗的是另一件事 |
| 這張票 commit 本文那條 AC 的一行寫得出這個測試看過的紅（斷言或產品行為，不是編譯錯誤或 404） | 不過：沒證據證明這個測試抓得到錯 |
| 票節勾了的驗收條件裡不是 AC 的（例如釘住暫定行為的），各指得出一個測試或使用者看過的手動項 | 不過：哪一條勾了卻沒有測試 |

突變驗證——暫時把產品程式碼裡那條規則改壞、跑那個測試、看它紅，再 `git checkout` 改回來、確認工作區乾淨。
下面幾種**一律自己做，不信 commit 本文**：

- 零值例子（期望值剛好是零值）
- 本文寫的紅是產品丟的例外——Then 的斷言沒跑到
- 期望值是成立、成功、存在的斷言：把規則改成「一律成立」，看它紅——驗 Given 的前置狀態有沒有真的被用到
- 本文沒有那一行，或拿不準

### 3. 斷言沒被改弱

產出：這張票的 commit 對**既有**測試檔的改動清單，每一處判「正當」或「改弱」

`git show <這張票的 commit> -- <測試目錄>`，只看既有測試被改的地方：

| 改動 | 判 |
| --- | --- |
| 期望值被改、測試被刪或加了 skip，而票節 `#### 缺口` 沒有一列說明是哪條 `spec.md` 修訂推翻了它 | 改弱：不過 |
| 改名、改註解，期望值不變 | 正當 |
| 期望值照 `spec.md` 修訂改了，`#### 缺口` 有那一列 | 正當 |

### 4. 記結果

產出：票節 `**驗證**` 之後一行，與給使用者的回報

```markdown
**verify**: 2026-12-27 通過（驗收 4 個、已完成的票 11 個、閘門綠；AC-1.1、AC-1.2 各有測試且看過紅；突變驗證 AC-1.2）
**verify**: 2026-12-27 不過——AC-1.2 沒有測試；`TestAC_1_1` 的期望值被改、`#### 缺口` 沒有說明
```

- 不過時寫出**每一條**不過的理由，不是第一條；退回 `implement`
- 再驗時新增一行，不改舊的——退回幾次留得下來
- 寫完 `git add <feature 目錄>/tasks.md && git commit --amend --no-edit`：票在自己的 branch 上、還沒進主線，amend 不影響別人；
  `implement` 被退回時開工的工作區才是乾淨的

## Outputs

| 檔 | 哪一步寫 | 格式在哪 |
| --- | --- | --- |
| `tasks.md`——只加這張票票節的 `**verify**:` 一行，amend 進這張票的 commit | 4 | 本 skill 第 4 步 |

## Verification

交回前逐項確認；任何一項答「否」就不交——修好，或在回報裡明說哪一項沒過：

- [ ] 該跑的命令都在這個 session 跑過（還沒有已完成的票時是兩個），原始輸出貼在回報裡；測試數是數帶 AC 編號的名稱或 tag 數出來的，每個都不是 0
- [ ] 每條 `涵蓋 AC` 對到一個名稱帶它編號、用它例子的值、看過紅的測試；對不上的每一條都寫進了理由
- [ ] 這張票對既有測試的每一處改動都判過；改弱的寫進了理由
- [ ] 沒有改任何產品程式碼或測試；做過突變驗證的都改回來了，工作區乾淨
- [ ] 票節只加了一行 `**verify**:`，沒有勾或改別的行；這一行 amend 進了這張票的 commit，工作區乾淨

## After Completion

告訴對方：

1. 通過或不過；不過的每一條理由
2. 三個命令、測試數與結果
3. AC 對帳表

通過 → 下一步 `/review <票號>`，開一個新的 session。不過 → `/implement <票號>`，帶著 `**verify**:` 那一行。
