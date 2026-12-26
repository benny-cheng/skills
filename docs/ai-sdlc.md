# AI-SDLC — 為什麼這條流程長這樣

這份文件記錄**本專案的主張**：一條給 AI 協作用的開發生命週期，為什麼需要
七步、每一步為什麼存在、BDD 為什麼是疊在上面的選用一層（2026-12-26 以前是六步，記在〈六步，以及哪幾段是 BDD〉）。

它跟 [bdd.md](./bdd.md) 的分工：那份轉述 BDD 這套方法本身，
不提本專案；這份是本專案的立場，會隨實跑演進。

---

## 為什麼需要一條生命週期

如果寫程式的是一個人，很多東西可以留在腦子裡：上週為什麼那樣決定、這個欄位
是誰要求的、那個看起來多餘的判斷擋的是什麼。**換成 agent，這些全部留不住。**

三件事會壞，而且壞的方式不一樣：

| 壞的東西 | 為什麼 | 補法 |
| --- | --- | --- |
| **脈絡活不過一個 session** | context window 會結束、會被壓縮、會被清空 | 產物就是記憶。沒寫進檔案的決定等於沒發生 |
| **agent 會漂移** | 它會為了讓流程往前走而補一個合理的猜測，而猜測看起來跟事實一樣 | 審查是結構的一部分，不是選配 |
| **無邊界的工作做不完** | 一次交付太大的任務，agent 會在中途失去脈絡然後開始猜 | 工作要切到「一個全新 session 做得完」 |

BDD 三個實踐一個都沒解決這三件事——**它們不是 BDD 的缺口，是 BDD 的範圍之外**。
BDD 談的是人跟人之間怎麼建立共識，這裡多出來的問題是**協作對象換成了會失憶的
機器**。

---

## 六步，以及哪幾段是 BDD

> 2026-12-26 起是七步，BDD 是疊在上面、選用的一層，見下文〈2026-12-26：核心改成完整的 SDD，BDD 是選用的一層〉。
> 這一節記的是之前的切法：BDD 焊在 plan 與 implement 裡，review、verify 還沒有 skill。

```
discovery  →  spec  →  plan  →  implement  →  review  →  verify
└──── BDD ────┘       ✗       └─ BDD ─┘        ✗          ✗
（brainstorming）（to spec）（to plan）                （未實作）  （未實作）
```

**帶 BDD 的那三格不等於 BDD。** discovery 問到的是意圖（要什麼、為誰、為什麼現在、怎樣算成功）——這件事
本身不是 Discovery，卻是 Discovery（把需求逼成規則與例子）真正要用的輸入；spec 把意圖寫成 `spec.md`、把撐不住的列成問題，BDD 的 Formulation（`formulation` 產的 `.feature`）
則挪到 plan 裡、三份設計之後。只有 implement 跟
Automation 重合，因為 Automation 的產物本來就是程式碼而不是膠水層（見
[bdd.md](./bdd.md) §③）。BDD 的覆蓋也不連續：**plan 是夾在中間的洞**。

| 步驟 | 存在的理由 | BDD 對應 |
| --- | --- | --- |
| **discovery** | brainstorming：`interview-me`（addyosmani 原文）一次一題、每題附猜測的答案，問到猜得中需求方的反應，最後要他對意圖陳述明說 yes，存成 `intent.md`。**不寫規則、不寫 `spec.md`**。需求進來時是模糊的，而 agent 對模糊的預設反應是猜 | Discovery 的前半 ＋ 額外 |
| **spec** | to spec：只讀 `intent.md`，照現況寫一份給人讀的完整 `spec.md`——背景與目標、範圍，story 底下的 AC → FR → NFR（不標來源，`spec`），`intent.md` 撐不住的列在 story 的 `#### Question`＋業務語意的驗收旅程（`acceptance/*.feature`，不執行，`spec-by-example`）。不問任何人 | 額外 |
| **plan** | to plan：設計（Domain Model／Database Schema 委派 `data-models`、API 契約委派 `api-and-interface-design`，寫成 `contracts/`）＋可執行規格（BDD 的 Formulation，三份設計之後委派 `formulation`，只交 `spec.md` 與 seam）＋執行計畫（依賴、風險、順序、要不要並行、接合點）＋把工作切到一個 fresh session 做得完，並宣告誰卡誰、誰能同時做（`plan` 一個 skill 寫 `plan.md` 與 `tasks.md`） | Formulation；其餘**無**——BDD 明確沒有排序指引 |
| **implement** | 用外迴圈驅動內迴圈，把行為做出來；一張票一個 session，做完把 `.feature` 翻到 `@review`（`implement`） | Automation |
| **review** | 這變更真的滿足它宣稱的情境嗎？鏈斷了嗎？全新的 reviewer 對照 `spec.md`／`.feature` 審整批 | **無**——治理不在三個實踐裡 |
| **verify** | 最後一次驗證：閘門、全部情境、鏈稽核都有輸出當證據才算交付；紅的是 bug 還是規格過期？ | Automation 之後的持續活動 |

review 排在 verify 前面：review 抓到的修完，最後一次驗證才算數。反過來的話，驗證完再改
就沒有人驗了。

**六塊不屬於 BDD 的東西（discovery 的意圖陳述、spec 照現況寫規格並把洞列成問題、
plan 的技術設計與切票、review、verify 的交付證據）都不是補丁。** 它們回答的是「協作對象
會失憶」帶來的問題，而 BDD 從來沒有那個問題要解。

### 用 SDD 的眼光看同一條流程

換成 SDD 的說法（[sdd.md](./sdd.md)），這條流程可以讀成六個階段。這是本專案自己的切法，不是
Spec Kit、Kiro 或 Tessl 的定義：

| SDD 階段 | 本專案的 skill | 產物 |
| --- | --- | --- |
| 1. 需求定義 | `interview-me` → `spec` → `spec-by-example`（需求方確認；`feature-mapping`、`example-mapping` 隨時可畫圖） | `intent.md`、`spec.md` |
| 2. 結構設計 | `plan`：seam、Domain Model（委派 `data-models`）、技術決定 | `plan.md` |
| 3. 接口契約 | `plan`：Database Schema（委派 `data-models`）、API 契約（委派 `api-and-interface-design`） | `contracts/database.dbml`、`contracts/api.yaml` |
| 4. 任務拆解 | `plan`：依賴圖、垂直切片、排序 | `tasks.md` |
| 5. 代碼生成 | `implement`（綠燈與重構委派 `behavior-driven-development`） | 程式碼、step definition、`api/openapi.yaml` |
| 6. 驗證和交付 | review、verify（未實作） | — |

**2、3、4 由同一個 skill 指揮。** 切票要直接看依賴圖與三份設計，拆成三個使用者叫的步驟就多兩次交接，每次交接都是意圖
可能流失的地方；所以 `plan` 在自己那一步裡委派 `data-models` 與 `api-and-interface-design`。契約只住在 `contracts/`，
`implement` 照抄進 `api/openapi.yaml`、照 DBML 寫 migration；只想討論聚合、表或 API、不寫檔時，單獨叫
`/data-models` 或 `/api-and-interface-design` 拿建議。

SDD 的六階段裡沒有一格對應 BDD 的 Formulation：可執行的 `.feature` 由 `plan` 在第 3 階段之後委派
`formulation` 寫，只交 `spec.md` 與 seam，所以場景只用業務語言。

---

## 三種模式，三條紀律

六步之所以站得住，是因為前三步各自只有一種主要的工作模式：

| 步驟 | 模式 | 只做 | 不做 |
| --- | --- | --- | --- |
| **discovery**（`interview-me`） | agent 問、需求方答 | 一次問一題、每題附猜測、用他的話重述意圖、等明說 yes、存 `intent.md` | 不寫 FR／AC、不寫 Gherkin、不設計、不自己填答案 |
| **spec**（`spec`／`spec-by-example`） | agent 寫、需求方審 | `intent.md` → `spec.md` 的 FR／AC → `acceptance/` 驗收旅程 | 不訪談、不寫技術決定，撐不住的就在 story 的 `#### Question` 列一題、照實留著 |
| **plan**（`plan`） | agent 定與切、工程師確認 seam、審切法與計畫 | `spec.md` → seam → 三份設計（`contracts/`）→ `.feature`（委派 `formulation`）→ 技術決定 → 依賴、風險與接合點 → tracer bullet ＋ blocking edges | `plan` 不改 `spec.md`、只經 `formulation` 動 `.feature`，有洞記進 `## 缺口` 並交回 `spec` |

三條互相支撐：spec 能「不訪談」是因為 discovery 留下了需求方說過 yes 的 `intent.md`；plan 能
「不改需求」是因為 spec 把要做成什麼與還沒定的事都寫在 `spec.md`；discovery 能只問不寫，是因為 spec
只從 `intent.md` 寫。任何一條破了，下一條就守不住。

出處是 Matt Pocock 的 `to-spec`：「The spec is a record of decisions already
made, not a place where new ones get made.」

**這條紀律對人是選配，對 agent 是必需。** 人在寫規格時發現有洞，會停下來去問；
agent 會補一個合理的答案然後繼續，而那個答案看起來跟真的一樣。擋這件事的是「每條
FR／AC 必須說得出來源」——`intent.md` 的哪一行。

2026-10-02 到 11-29，這條是機械的：每條 FR／AC 行尾標 `← Q-<n>` 或 `← PRD §n`，`check_spec.py` 第 14 項抓沒標的，
並確認 `← Q-<n>` 在 `spec.md` 抄進來的問答表裡是已答。2026-11-29 拿掉了：一份 todo list 試跑的 `spec.md` 634 行裡
將近一半是問答的副本，每條規則行尾拖一串索引，需求方讀不下去。需求方的話：「我覺得這個 spec 有太多雜訊了」
「這一份 spec 應該是完整的 spec，好像不應該再出現 QXX 什麼的東西」。之後 `spec.md` 不追溯，問答只留在
`interview-log.md`（2026-12-23 起連它也拿掉，只剩 `intent.md`）；代價是「需求方說過的」與「agent 補的」在規格上長得一樣，**這條紀律回到只靠規則與人審**——
`check_spec.py` 第 19 項只擋標記寫回來，擋不了編。還沒答的題仍然寫在 `spec.md`（story 的 `#### Question`），題號是暫時的、
答掉就刪。

### 2026-12-23：技能之間只靠檔案交接

需求方的話：「我覺得技能和技能之間要比較少耦合比較好」「discovery 產生 intent.md 丟給 spec 產生 spec.md 丟給 plan
產生 plan.md + tasks.md 這樣會不會更好」「interview 已經問問題的話, 這邊就不要再問了吧」「spec.md 就是收到目前需求去寫的
現況是如何就照實寫」。原則是每個 skill 只認得它讀的那一個檔的格式，不知道上一步是誰、不委派下一步、不在對話裡交接：

```
interview-me → intent.md → spec → spec.md → plan → plan.md ＋ tasks.md → implement
```

- 自寫的 `discovery` 拿掉，discovery 直接用 addyosmani 的 `interview-me`（原樣收錄）。它的意圖陳述原文存在
  `docs/intent/`，這裡改存 `specs/ongoing/<date>-<feature>/intent.md`：跟同一個 feature 的其他產物放在一個能整個刪掉的目錄
- `interview-log.md`、`status.py`、`spec.md` 的 `### 原文` 一起拿掉。`spec` 只讀 `intent.md`、照現況寫，撐不住的列成
  `- Q-<n>`，不問任何人；使用者補了 `intent.md` 再跑一次
- 狀態欄與 `已對焦` 門檻拿掉。「能不能開工」改成看得到的事實：`formulation` 看那則 story 底下還有沒有 `- Q-<n>`，
  有就標 `@draft` 或跳過；`plan` 照抄每一題進 `## 缺口`，被卡住的 story 不切成票（2026-12-26 改成只擋題點名的 AC，見下）
- 技術題（seam、模組邊界、契約、既有資產、測試慣例）不再由訪談順便問，改由 `plan` 在 seam ASK 一次問完
- `feature-mapping`、`example-mapping` 從 spec 的第 5 步拿出來，變成隨時可用的獨立工具：輸入任何一段需求文字，
  在對話裡印圖與缺口，不寫檔、不開問題
- `spec-by-example` 不再由 `spec` 第 5 步委派，改成 `spec` 之後由使用者手動跑的確認步驟（2026-12-25）：它的讀者是需求方、
  時間點在規格寫完之後，下游也沒有誰非要 `acceptance/` 不可（`formulation` 只借用語）。代價是旅程找到的洞不再
  自動進 `spec.md`，要使用者帶回 `intent.md` 再跑 `/spec`——跟需求方任何其他反饋走同一條路
- `archive` 除了搬進 `specs/sleeping/`，另把交付的 `spec.md` 寫成 `docs/specs/<feature>/spec.md`。需求方：「sleeping 屬於
  已經完成的任務 -> docs/specs 描述目前現況」

代價：逐題的原話與誰答的不再落檔，`intent.md` 是唯一的證據，而它只有六行；「需求方說過的」與「agent 補的」只能拿
規格對著那六行人工查。`spec.md` 因此會列出很多題——這是要的：照現況寫，洞擺在檔上，而不是被一份訪談紀錄
默默撐住。下面〈以前：為什麼 discovery 只記問答〉是這之前的做法，留著當歷史。

### 2026-12-25：改既有 feature 開新目錄，不喚醒

需求方的話：「ongoing 就是正在做、sleeping 就是完成、sleeping 的不喚醒；新的變動一樣從 ongoing 做，完成後放到 sleeping，
更新 docs/specs 對齊現況」。

以前改一個做完的 feature，要把 `specs/sleeping/` 的目錄 `git mv` 回 `specs/ongoing/`——「完成」的東西又變回「正在做」，
上一次交付的歷程也被這次的修補蓋掉。現在每次變動是一個新目錄：`spec` 複製 `docs/specs/<feature>/spec.md` 當起點、寫
`**基於**`，照新的 `intent.md` 修補並記修訂；`archive` 交付時比對 `**基於**`，沒被別的變更換掉才整份覆蓋現況。

想法取自 addyosmani `spec-driven-development` 的 delta spec（原 spec 永遠描述現況、delta 描述變化、上線後併回）。
沒有照抄它只寫差異的格式：那要 `plan`、`formulation`、`check_spec.py` 多認得一種格式，`archive` 還得靠模型判斷把差異
併回去。改成「完整的新版 ＋ 修訂歷史」：差異已經分散在修訂歷史、git diff 與 `.feature` 覆蓋比對報的缺口裡。

### 2026-12-26：改成只寫差異的 delta

隔天就改回 addyosmani 的做法。完整新版的代價實際算下來比預期高：`plan`、`formulation` 都得在修訂歷史裡數到「基於…起頭」
那一列才知道哪些是這次的，需求方讀一份兩百行的新版也找不到改了哪三行。現在 `spec.md` 只寫差異——`**基於**：V<n>`、
`## Current Behavior`、只列受影響的 story，每條 FR／AC 帶（新增）（修改）（刪除）（逐條標動作的做法取自 aixbdd `truth-delta`
的 ADD／MODIFY／DELETE）——Success Metrics 加「不能變的」。現況 `docs/specs/<feature>/spec.md` 標 `**版本**`，`archive`
併一次加一。

昨天擔心的兩件事各有解：多認得一種格式的是 `check_spec.py`，它只比編號集合（現況 − 刪除 + 新增），不合併文字，
第 20 項同時擋掉標記指錯、版本已經往前走；`archive` 併文字仍靠模型，但併完拿同一套編號集合核對。sleeping 照舊不喚醒。

### 2026-12-26：洞回 discovery 補，Q 只擋它影響的 AC

拿 habit tracker 從 discovery 跑到 plan，一張票都切不出來。兩個原因疊在一起：六行的 `intent.md` 沒有例子，`spec` 又不准編，
寫不出 AC 的規則只能列成題；而一題 Q 會擋掉整則 story（`formulation`）甚至整份 spec（`plan`），同一條規則還在四個地方各寫一套。

改法兩件。第一，洞的回頭路是 discovery 本身：`/interview-me` 第二輪拿 `spec.md` 的題逐一問需求方、每題要一個例子，
寫進 `intent.md` 的 `## 補問`，「還沒想過」也照記——以前叫使用者自己改 `intent.md`，需求方其實沒被問到，答案是使用者猜的。
`spec` 仍然只讀 `intent.md`，每一步只讀上一份檔案的邊界沒破。第二，一題 Q 只擋它 `**影響**` 列出的編號，定義只寫在
`spec-format.md`〈Q 擋什麼〉，其他地方引用它；沒被擋的 AC 照常寫成場景、切票。`formulation` 因此不再寫 `@draft`：
被擋的 AC 只留註解，寫出來的檔整份都是講定的。

### 2026-12-26：核心改成完整的 SDD，BDD 是選用的一層

```
discovery → spec → plan → implement → verify → review → ship
                         └──── 每張票一次 ────┘   一個 feature 一次
```

之前的六步把 BDD 焊在核心裡：`plan` 委派 `formulation` 寫 `.feature`、`implement` 靠場景與狀態 tag 才跑得動，
不想寫 Gherkin 的專案整條流程用不了；review、verify 也一直是「未實作」。改法是把核心做成一條完整、不依賴 BDD 的
Spec-Driven Development，骨架照 addyosmani 的生命週期（`using-agent-skills`）：每一步一個入口 skill，入口在自己的步驟裡
DELEGATE addyosmani 原文——spec 照 `spec-driven-development`、plan 照 `planning-and-task-breakdown`、implement 用
TDD 與 incremental implementation、verify 用除錯的重現與定位、review 用五軸審查、ship 用上線檢查清單。

BDD 變成使用者自己插在步驟之間的一層（`spec-by-example`、`formulation`……）。核心不認識這些 skill 的名字，只看產物在不在：
`features/` 有對到這張票 AC 的場景，就照 README〈ai-bdd 層〉那一列做。兩層共用的語言是 AC 編號——驗收測試的名字帶
`AC-1.2`，場景的 tag 是 `@example-1.2`。這樣 BDD 層可以整層拿掉，核心照跑；也可以只在某幾個 feature 用。

三個隨之而來的決定：

- **verify 在 review 前面，而且每張票一次。** 之前 review 排在 verify 前，理由是「review 修完的要再驗」。改成每張票的
  inner loop 之後，這個顧慮由迴圈本身處理：review 退回 → implement 補 → verify 再驗 → review 再審。verify 先跑，
  review 的人才不必花力氣在「測試到底過了沒」，只看「這是不是我們要的改動」——AI-native SDLC playbook 的 feedback loop
  與 verifier subagent 也是這個分工。
- **合回主線從 implement 搬到 review 通過之後。** 審過的才進主線；implement 只做到一個 commit。
- **閘門按票選測試，不按 `.feature` 的狀態 tag。** 一個檔常被幾張票涵蓋，按檔選會把還沒做的票拉進閘門（錯紅），
  或在檔被寫回 `@ready` 時把做好的場景踢出去（藏住退步）。狀態 tag 只剩給人看的用途。

`archive` 改名 `ship`、前面多一步上線前檢查；寫回 `docs/` 的 commit 標題仍是 `docs: archive <date>-<feature>`，
舊專案歷史裡的基準才找得到。

### 以前：為什麼 discovery 只記問答（2026-11-14 到 12-23）

2026-11-14 之前 discovery 邊問邊把答案寫成 `spec.md` 的 FR／AC。改成只記問答，有兩種做法：

- **完全不寫檔，問完一次交給 spec**：對話最乾淨，但 session 中途斷掉或被壓縮，前面的答案就
  沒了——「脈絡活不過一個 session」是這份文件開頭的第一條
- **只寫問答紀錄**（採用）：規則只在 spec 寫一次，問答落檔所以 session 斷了
  接得上，每條規則查得回是哪一題答的

代價是 spec 要從紀錄重建規則，紀錄裡沒寫下的例子它寫不出 AC。所以 discovery 的記錄紀律
從「當場寫成規則」換成「當場記下答案原話與例子」。

問答紀錄起初是另一份 `discovery.md`。2026-11-18 先併進 `spec.md`（`## Open Questions` 與 `## 原文`），由 `discovery`
建檔、寫問答那幾節——一份檔兩個寫入者，`discovery` 還是在寫規格。需求方的話：「discovery 好像還是很奇怪，他應該是
單純的問問題，然後再把東西丟給 spec，產出 spec.md」「如果怕忘記可以參考 aixbdd clarify 的作法」。同一天改成
`discovery` 只寫一份只追加的訪談紀錄 `interview-log.md`（格式借自 aixbdd `clarify` 的 clarify-log：Session、逐題的問答、
Confirmed Decisions、Remaining Open Items），`spec` 是 `spec.md` 唯一的寫入者：照抄原文、把紀錄的每一題整理成
`## Open Questions`（題號不變）、再寫規則。同一個答案因此在兩處，是刻意的：紀錄是證據、不改，`spec.md` 的表是
給規則引用的整理版，對不上時以紀錄的原話為準。`check_spec.py` 照舊只讀 `spec.md`；`spec` 寫規格時發現的洞開在
`spec.md`，`discovery` 只讀、在紀錄追加同號的題去問。

同一天 `clarify`（逐題收斂紅卡）併進 `discovery`：兩個 skill 都在問需求方，分成兩個只多一次交接。
`discovery` 改成 interview-me 的問法——一次一題、每題附上下文與猜測的答案、問到猜得中需求方的反應為止——
`clarify` 留下來的是答不出來時的三堆（可解／阻塞／失效）。當時它是唯一會問需求方的 skill。

### 為什麼是這幾個 skill，不是一個

建檔與追問曾經是兩個 skill（2026-10-02 到 11-13 的 `bdd-capture`）。拆開的理由是
**方向相反的工作模式**：建檔是需求方說、模型記；追問是模型問、需求方答。合在一起，
模型會在記的時候順手補規則——那正是 2026-09-09 到 09-11 三個版本都犯的事，每一次
都靠措辭掩飾。後來擋這件事的防線換了：不再靠 skill 邊界，靠 `check_spec.py` 第 14 項
機械地抓沒有來源的 FR／AC（2026-11-29 又拿掉了，見上〈以前：為什麼 discovery 只記問答〉前一段）。防線換成機械的之後，PRD 就不必再是流程自己維護的產物——
它是需求方帶來的輸入，建檔只是把它逐字收進 `## 原文`——所以 2026-11-13 把建檔併回
discovery 的開場，當成它的第 0 件事。

Discovery 與 Formulation 相鄰，卻是**方向相反的工作模式**：Discovery 是模型
不停追問、使用者回答；Formulation 是模型書寫、使用者審閱。

合成一個 skill 會讓模型在兩種模式間搖擺，而實務上的結果幾乎總是**跳過追問直接
開始寫**——因為書寫比追問「看起來更有生產力」。跳過 Discovery 正是 BDD 最常見
的失敗模式：付出了膠水層的維護成本，卻沒得到任何發現價值。

spec 底下還要再拆成兩個 skill，理由又不一樣：`.feature` 是三方真正**拿來對
答案**的那一份，需要一個從頭到尾負責的擁有者；封閉步驟文法、tag、覆蓋盤點
這三件事，全部只服務這一份產物。把它跟「把問答寫成 `spec.md`」塞進同一個
skill，等於要求同一次判斷既收斂**語意**（這句話夠不夠、對不對）又收斂**語法**
（這句話能不能跑），兩者混在一起，語法細節會拖著語意判斷跑。

技術決定放在 plan（2026-11-18 起）。2026-11-15 曾照 mattpocock 的 to-spec 把技術設計搬進 `spec.md`，
靠**順序**守界線：技術部分在需求方說「就緒」之後才寫。試跑之後需求方改回：「我這邊也覺得不應該有技術
部分」。界線改靠**檔案**守：`spec.md` 只寫要做成什麼，需求方判就緒時整份都讀得懂；用什麼做、seam、
契約、schema 寫在 `plan.md` 的前半與 `contracts/`。seam 仍是工程判斷，所以由 `plan` 攤給使用者確認。

Formulation 放在 plan 裡、三份設計之後（2026-11-29 起；2026-11-22 到 11-29 曾排在設計之前）。設計直接從 FR／AC
推，不需要先有場景；先定契約，順序就跟 SDD 的「需求 → 設計 → 契約 → 任務」一致。`.feature` 只寫業務行為，
endpoint、表名一個都不出現；真正綁設計的是 step definition，那是 implement 的事。代價是同一個 context 裡已經有
operation 與表名，場景很容易寫成「Then 回應 201」，所以有兩道擋：`plan` 委派時只交 `spec.md` 與 seam、不交設計；
寫完拿 `contracts/` 的表名、欄位、路徑與 `operationId` grep 場景，有就請 `formulation` 改寫。之後 `plan` 再把每個場景對一次 seam，驗不到的 Then（設備端的退錢、畫面顯示）先請
`formulation` 換說法，換不了才交回 `spec`——試跑時這類場景是一路寫到 plan 都沒人擋。

**沒有任何 skill 呼叫下一步。** 每個 skill 都設了 `disable-model-invocation`，每一步由使用者打
`/<skill>`；一個 skill 只在自己那一步裡 DELEGATE 幫手（`spec` 叫 `story-splitting`、`plan` 叫 `formulation`）。試跑時 `spec` 照它當時的指示自己接著跑了 `formulation`，繞過了這個決定。

兩張圖方向相反（2026-12-23 起是獨立工具，不在 spec 裡）：`feature-mapping` 看整個 feature 的**寬度**——流程有沒有斷、
每一步的替代流程與規則的反例寫了沒；`example-mapping` 看一則 story 的**深度**——每條規則有沒有
例子撐住。兩者都只在對話裡印文字圖（不用 Mermaid，終端機只會顯示原始碼）、不另寫檔案，因為圖上每張卡都已經住在使用者給的那段文字裡；
它們新增的是找洞的方法。Feature Mapping 原本是工作坊裡當場追問，這裡只把缺口列出來，由使用者決定拿去
`interview-me` 問、改 `intent.md`，或不管它——圖不知道下一步是誰。

**`plan` 就是 system-analysis（2026-11-20 起），後來照 addyosmani 的流程走。** 需求方：「aixbdd 的 system-analysis 就等於 addyosmani 的 plan」。
先是照 system-analysis 盤點系統介面、排分析順序（Wave）；同日改成直接照 addyosmani 的 planning-and-task-breakdown：
收集、設計、依賴圖、垂直切片、寫任務、排序與 checkpoint，盤點與 Wave 丟掉，`task-breakdown` 併進來；API 契約交給
`api-and-interface-design`（addyosmani 原文）。之前 API 契約與 schema 只是 `plan.md` 裡的散文，domain model
住在 `spec.md`，第二次試跑的 `plan.md` 寫「HTTP 契約以 `api/openapi.yaml` 為唯一來源」，卻沒有一份能拿來對的契約。

**三份設計留在同一個 skill，不拆成 `api-plan`／`data-plan`／`domain-plan`（aixbdd 的做法）。** 聚合邊界、
資料表的切法、operation 的形狀三者互相約束，要並排讀才看得見衝突；拆給三個擁有者，衝突只會在實作時才
浮現。所以聚合與不變條件也從 `spec.md` 移到 `plan.md` 的 `## Domain Model`：聚合邊界是設計判斷，不是需求方的決定。
`spec.md` 的 `## Domain Concepts` 只留詞彙（2026-12-26 連詞彙也拿掉，見〈`spec.md` 為什麼長這樣〉）。

plan 的後半是**執行**：哪裡危險、能不能並行、合回時哪些檔會相撞，以及把工作切到一個 fresh
session 做得完。實作者讀 `plan.md` 的技術決定、三份設計與自己那張票節就夠（票由 `plan` 切到
`tasks.md`，一張票一節，做票的 session 只改自己那一節，讓幾張票能同時做而不互相覆寫）。

---

## agent 能替代什麼，不能替代什麼

| 實踐 | agent 能做 | agent 不能做 |
| --- | --- | --- |
| **Discovery** | 扮演提問者，針對每條規則追問邊界、例外、空值、權限、併發。把「使用者可以上傳檔案」逼成「10MB 剛好／10MB+1 byte／0 byte／副檔名偽裝」。手法是 Example Mapping，四色卡與四條診斷 → `example-mapping` skill | **取代三方對話。** 它沒有業務脈絡的最終裁量權——它問得出問題，答不了 |
| **Formulation** | 草擬 Gherkin、稽核是否命令式化、統一詞彙、找出重複情境 | **確認共識。** 定義裡的 check for agreement 需要一個真的會反對的人 |
| **Automation** | 產 step 骨架、優先比對既有 step 避免重複、指出該拆的 conjunction step | — |

第一列與第二列的界線是這條流程的設計依據：**agent 負責窮盡與稽核，人負責裁量。**
把裁量交給 agent，它不會拒絕，它會給你一個看起來合理的答案。

---

## 可追溯鏈

```
需求方的意圖（intent.md）→ Story → AC／FR → Scenario → Ticket → Step → 程式碼
```

每個箭頭都是一個意圖遺失點。保住這條鏈是這套流程存在的理由——因為鏈的完整性
檢查**幾乎全是機械性的，人只是懶得做**，而機械性的事正好是 agent 做得比人好的。

**第一個箭頭現在不是機械的。** 2026-11-29 起 `spec.md` 不追溯：「需求方的意圖 → FR／AC」這一段，只能拿規格去對
`intent.md` 人工查；之後的箭頭（AC → `@example-` → 票 → step）仍有 tag 與 `check_spec.py` 機械地對。

**產物格式就是介面。** 下游讀的是上游實際吐出什麼，所以格式一改，鏈就斷。
這也是為什麼每一步的產物格式都要先定案再往下做——在紙上設計那個格式是猜的。

### `spec.md` 為什麼長這樣

格式本身在 `skills/spec/references/spec-format.md`，這裡只留理由與歷史。

**2026-12-26：從讀者倒推，收成 8 節。** 一節留不留，看說不說得出誰讀它、讀了做什麼。骨架借了三個地方：
mattpocock `to-spec` 的 Problem Statement、Out of Scope、Further Notes；addyosmani `spec-driven-development` 的三級
Boundaries（Always／Ask first／Never）與 Success Criteria、`## Open Questions`；aixbdd `specify` 把 AC、FR、NFR 收在
story 底下的寫法。`intent.md` 的六項各對到一節：Outcome、Why now 到 Problem Statement，User 到 story 的 `身為`，
Constraint 到 Boundaries，Success 到 Success Metrics，Out of scope 到 Out of Scope。

拿掉的節與理由：

- **Background、Goals、Scope**：Problem Statement 一句話就夠；交付的能力就是 story 本身，Scope 的表只是 story 的索引。
- **Persona**：它的用處是讓 `身為 P-<n>` 有東西可指；直接寫角色名就不需要。會影響規則真假的身分條件本來就該寫進 AC 的 Given。
- **Domain Concepts**：`spec` 不產詞彙。`docs/CONTEXT.md` 從此由專案自己維護、ai-bdd 只讀，`archive` 不再寫它；
  `check_spec.py` 第 18 項取消。代價是新詞沒有自動進 `CONTEXT.md` 的路，要專案自己補。
- **Assumptions**：「沒問過、先當真」在這條流程裡就是一題 Q——`spec` 不准自己假設；寫成假設，它就跟問過的限制長得一樣。
  限制與跨 story 的 NFR 進 Boundaries，NFR 寫成 Always。
- **Edge Cases**：它是一個檢查動作，不是交付物——五類邊界每類的結果不是 AC 就是 Q，兩者都已經有地方住。

story 新增「獨立驗證」一行（取自 aixbdd 的「獨立驗證方式」）：`plan` 切垂直切片時，「做完能 demo 什麼」直接從這裡讀。

**同一天稍晚：story 改照 aixbdd `specify` 的排版。** 標題 `### 使用者故事 <n> - <標題> (Priority: Pn)`、為何為此優先級、
獨立驗證方式、一行的編號清單驗收情境、`- **FR-n**: 系統 MUST …`、邊界情況。需求方讀一則 story 時，優先級、理由、能 demo 什麼都在最上面，
不必往下翻。aixbdd 沒有的兩樣留著：標題下一行的 `**slug**`（`.feature` 檔名），與行首的 `AC-n.m`／`FR-n`（`@example-`／`@rule-`
tag 靠它們對到）——拿掉它們，`check_spec.py` 的雙向覆蓋就沒有東西可比。AC 從 Given／When／Then 三行併成一行，
代價是長 AC 讀起來擠；換到的是需求方一眼掃完一則 story 的所有情境。

**邊界情況回來了，但只當索引。** 上午拿掉 `## Edge Cases` 的理由是它跟 AC、問題重複；改成每則 story 的「邊界情況」之後，
每一行必須指出 AC、指向 `#### Question`，或引 `intent.md` 說不適用——五類掃過的結果留在檔上給需求方看，又不會長出沒有例子的規則。

**之前的設計留下來的部分：**

- **AC 排在 FR 前面。** 需求方最讀得懂「週四借出 → 到期日是兩週後的週四」這種情境，不是 EARS 句型；先例子後規則，
  跟 Example Mapping 先擺綠卡再收斂成藍卡同一個順序。
- **AC 只有一層，而且帶 Given／When／Then。** v2 有兩層：`AC` 給 PM（不含數字）、`EX` 給 formulation（含數字）。
  一層寫不清楚的東西，兩層只會在兩個地方各寫一半，v3 合成一層。單行例子把前置狀態藏起來（讀者證有效嗎？那天休館嗎？），
  `formulation` 寫 `.feature` 時卻必須回答——於是它自己編一個。
- **叫 AC 不叫 Example。** 產物是 PRD，讀者帶著 PRD 的詞彙來；手法的詞彙不覆蓋產物的詞彙。Matt Wynne 把藍卡描述成
  "a business rule or acceptance criterion"，在 Example Mapping 裡 AC 是藍卡；主流 PRD／Jira 用法裡 AC 是那串 Given/When/Then。這裡用 PRD 的。
- **AC 不巢狀在 FR 底下、用粗體項目不用標題。** AC 底下還要掛 Given／When／Then，用標題會走到 H6；不巢狀了，
  就要在行尾自己標「（驗 FR-<n>）」。
- **接縫上兩個名字是設計。** `FR` ↔ `@rule`、`AC` ↔ `@example`：同一份產物裡兩個名字才是缺陷，兩份產物各用母語、
  接縫寫明對應不是。
- **不放問答與原文。** `check_spec.py` 的雙向覆蓋靠比對兩份獨立的表述：`spec.md` 的 FR／AC 與 `.feature` 的場景。
  2026-11-29 以前問答整份抄進 `spec.md`、FR／AC 行尾標 `← Q-<n>`；之後不追溯。2026-12-23 起連紀錄與 `### 原文`
  都拿掉（見〈2026-12-23：技能之間只靠檔案交接〉）。
- **G/W/T 與 `.feature` 字面重複是已知弱點。** `spec.md` 的是談定的，`.feature` 的是可執行的（還要套封閉步驟文法與
  `Rule:`）。沒有東西檢查兩者一致；格式檔最後列了所有沒有腳本檢查的規則。

### SKILL.md 為什麼短

SKILL.md 每次叫用都整份進 context，`references/` 與 `examples/` 只在需要時讀。所以 SKILL.md 裡**每條規則只講一次**，
放在執行它的那一步，只留一句「為什麼」；實測數字與出處歷史放在這裡或 `RESOURCES.md`。同一條規則講四次，改的時候
只改到三處，剩下那處就成了第二套說法（2026-12-26 照這條瘦了 `formulation` 與 `plan`）。

從 `formulation` 搬出來的實測：

- **每條規則看三種結果。** 一批 55 條規則只有 5 條同時有成功與失敗的例子；一個 `@command` 的 feature 四條規則全部沒有
  失敗場景——不是那些 story 不會失敗，是沒有人問過它怎麼失敗。
- **型別 tag 必填。** 第一次真實產出，兩則還有問題的 `.feature` 沒有任何標記，跟沒有問題的長得一模一樣。
- **不用 `規則:`。** 實測 `gherkin/go/v42`：zh-TW 方言的 `規則:` 產生 0 個 Rule 節點，整行被吞進 `Feature.Description`，
  照樣 exit 0（`zh-CN`、`ja` 有這個字）。
- 封閉文法的樣板數實測（208／172 vs 10／3）在 `skills/formulation/examples/anti-patterns.md`。

---

## AI 特有的四條

這四條不是從 BDD 推出來的，是實跑撞出來的：

### 1. 一張票 ＝ 一個 fresh context window

撿起這張票的東西沒看過 spec。這是切分的上界；下界是「票要能自己 demo」。

反面教材有實測紀錄：26 張票依層切，每張票平均跑 20 次 agent，其中四分之三
是返工。

### 2. Fail loud

找不到輸入時要指名說出缺什麼並非零離開碼，**絕不可以從零輸入推導出結論**。

理由是不對稱的：**壞掉的儀表板會被發現然後修好；安靜說「一切正常」的儀表板
會被相信。**

2026-10-02 到 11-29 有一條機械防線：`check_spec.py` 第 14 項拒絕沒有來源的 FR／AC——
一條規則標 `推論` 就是 agent 自己補的，而它在文件上跟問出來的長得一模一樣。為了讓 `spec.md` 讀得下去，
這條防線拿掉了；現在同一件事只剩規則與人審擋得住，這正是本節說的「做錯時沒有人會發現」。

### 3. 這條鏈的特徵性失敗是「靜默地錯」，不是「壞掉」

實跑撞過的四個例子，全部 exit 0、全部看起來健康：

- 儀表板找不到任何產物，卻回報六則 story「已就緒」
- 問題檔全部歸錯 story，覆蓋表照樣有 ✓ 和 —，只是掛在錯的地方
- 重排 Rule 編號不會報錯，只會讓 `@example-1.1` 指向另一條規則
- 解析器靠比對內文剛好加粗的文字，把一行已經壞掉的狀態列讀成有效

**要防的從來不是崩潰。**

### 4. 要驗「請外人看一眼」的機制，就必須真的有外人

流程裡的檢查點（例如切完票攤給人確認）不能由同一個 agent 自己扮演——它會同意
自己的切法。實跑中那個檢查點抓到的是**接縫劃錯位置**（同一個公式出現在兩張票的
內迴圈），而那只有把清單並排讀才看得見；一張一張看，每張都合理。

---

## 這份文件會變

上面每一條都有實跑依據，但依據只有一到兩次。**它是主張，不是定論**——
第二個技術棧、第二種規模的專案跑過之後，該修就修。

`bdd.md` 不一樣：那份除非 Cucumber 改了定義，否則不動。
