---
name: ship
description: >
  一個 feature 的票全部 review 過、合回主線之後交付：先過上線前檢查（DELEGATE `shipping-and-launch`），再把 `spec.md` 與 `plan.md` 講定、已經做出來的東西併進專案的真實來源——
  `docs/DOMAIN-MODEL.md`（聚合、不變條件）、`docs/DATABASE-SCHEMA.md`（資料表）、
  `docs/TECH.md`（Tech Stack、Commands、Project Structure、Code Style、Boundaries），並把交付的 `spec.md` 寫成
  `docs/specs/<feature>/spec.md`（這個 feature 現在的規格）——再把整個
  `specs/ongoing/<date>-<feature>/` 用 `git mv` 搬進 `specs/sleeping/`（做完的任務與它的歷程）。只動 ai-bdd 維護的區塊，
  不訪談、不改需求、不改程式碼。SDD 七步流程的 ship 步驟，一個 feature 一次。
  觸發詞：「ship」「交付」「上線」「歸檔」「archive」「這個 feature 做完了」「票都合回了，下一步」「更新 docs」
  「把現況寫回文件」「收尾」「搬到 sleeping」「更新 DOMAIN-MODEL」「更新 TECH.md」「更新現況規格」。
  English: ship this feature, launch checklist, archive this feature, the feature is done, update the docs,
  write back the current state, move it to sleeping.
disable-model-invocation: true
---

# ship — 交付，寫回現況

| | |
| --- | --- |
| **職責** | 確認整個 feature 可以交付（全部票 review 過、主線閘門綠、上線前檢查），再把它併進專案的真實來源：`docs/` 三份現況檔照它增修、`docs/specs/<feature>/spec.md` 寫成它現在的規格，再把它的目錄搬進 `specs/sleeping/` |
| **讀** | `specs/ongoing/<date>-<feature>/` 的 `spec.md`、`plan.md`（技術決定、`## Domain Model`、`## Database Schema` 的變更摘要）、`contracts/database.dbml`、`tasks.md`（全部勾完、每張都有 `**review**:` 通過）、`docs/` 既有的三份檔與 `docs/specs/<feature>/spec.md` |
| **寫** | `docs/DOMAIN-MODEL.md`、`docs/DATABASE-SCHEMA.md`、`docs/TECH.md` 裡 ai-bdd 維護的區塊；`docs/specs/<feature>/spec.md`（第一次整份寫，之後併 delta）；`git mv` 這個 feature 的目錄到 `specs/sleeping/` |
| **上游** | `review`（讓最後一張票合回主線的那一次之後） |
| **下游** | 無；要改這個 feature 時開新的 `specs/ongoing/<date>-<feature>/`，`specs/sleeping/` 的不搬回來 |
| **不做** | 不訪談、不改 `spec.md`／票節、不改程式碼、不替使用者部署、不碰 `docs/CONTEXT.md`（專案自己維護的詞彙）、不動區塊外的內容、不判斷實作對不對 |

**只搬已經講定、已經做出來的東西。** `docs/` 是系統現在長怎樣；這一步不做任何新決定。
兩個地方各管一件事：`specs/sleeping/<date>-<feature>/` 是**做完的任務**——意圖、規格、計畫、票，當時怎麼想的；
`docs/specs/<feature>/spec.md` 是**現況**——這個 feature 現在照哪份規格運作，標著 `**版本**：V<n>`；第一次交付寫 V1，之後每次
變動把 delta 併進來、版本加一。
`spec.md`／`plan.md` 跟 `docs/` 的現況衝突時（`TECH.md` 說 Go 1.23、這次的 `plan.md` 說 1.24），不自己選——停下回報。
`plan.md` 裡來源標記是 `代演 …（待 <誰> 驗收）` 的條目：連標記照抄進 `docs/`，回報裡逐條列出——讀現況的人才看得出哪些還沒有真人認可。

## When to Use

- 一個 feature 的票全部 review 過、合回主線，要交付、把它寫回現況
- 一次對既有 feature 的變動做完了，要把現況換新、把這次的目錄搬進 `specs/sleeping/`

## Skill Boundaries

| 情況 | 改用 |
| --- | --- |
| 還有票沒勾完、或沒有 `**review**:` 通過 | `implement` → `verify` → `review` 把那張票走完 |
| 要改詞彙 | 專案自己改 `docs/CONTEXT.md`；ai-bdd 只讀它 |
| 要改聚合或資料表 | `plan`（由 `data-models` 寫在 `plan.md` 的 `## Domain Model` 與 `contracts/database.dbml`） |
| 要改一個已經在 `specs/sleeping/` 的 feature | 開新的 `specs/ongoing/<date>-<feature>/` 與 `intent.md`，再跑 `spec` |
| 要判斷一張票是不是真的滿足規格 | `verify`、`review`（每張票一次，在本 skill 之前） |
| `plan.md` 的驗收方式是 BDD | 照 `../../README.md`〈ai-bdd 層〉ship 那一列：另確認狀態 tag 並翻 `@done` |

## References

- `references/docs-format.md` — `docs/` 三份檔的骨架、區塊標記、修訂紀錄。**改 `docs/` 之前先讀**
- `references/domain-model-format.md` — `docs/DOMAIN-MODEL.md` 與 `plan.md` `## Domain Model` 共用的骨架
- `../data-models/references/data-format.md` — `plan.md` 的 `## Domain Model`、`## Database Schema` 與 `contracts/database.dbml` 長什麼樣
- `../plan/references/tech-format.md` — `plan.md` 技術決定各節的格式，`docs/TECH.md` 照它
- 第 0 步 DELEGATE：`../ci-cd-and-automation/SKILL.md`、`../observability-and-instrumentation/SKILL.md`、`../deprecation-and-migration/SKILL.md`、
  `../architecture-decision-records/SKILL.md`、`../documentation/SKILL.md`、`../git-workflow-and-versioning/SKILL.md`、`../shipping-and-launch/SKILL.md`

## Prerequisites (Ask user)

Check if: 這個 feature 在 `specs/ongoing/` 底下；`tasks.md` 列的每張票（作廢的除外）驗收條件都勾完、最後一行
`**review**:` 是通過。任何一項不成立就停下，說還差哪張票——還沒做完的東西寫進現況，`docs/` 就不再是系統真正的樣子。

Check if: `plan.md` 有 `**驗收方式**`。沒有（改版前寫的 plan）就停下，請使用者跑 `/plan` 補上——不然 `@done` 這類只有 BDD 才有的收尾會被跳過。

Check if: `spec.md` 還有 `- Q-<n>`（story 的 `#### Question` 或 `## Open Questions`）。有就停下列出來，問使用者要先答掉
再跑 `spec`，還是照現況歸檔——照現況歸檔時，那幾題原樣留在 `docs/specs/<feature>/spec.md`，讀現況的人看得到哪裡還沒定。

Check if: `docs/specs/<feature>/spec.md` 已經存在時，`spec.md` 是 delta，`**基於**：V<n>` 的 `<n>` 等於現況的 `**版本**`
（沒寫算 V1）——`check_spec.py` 第 20 項就是這個比對，跑它、看它全過。不一樣（別的變動先歸檔了）或 `spec.md` 不是 delta，
就停下：這次的差異是在舊的現況上寫的，併進去會蓋掉別人的交付。請使用者在新的現況上重跑 `/spec`，再跑 `/plan` 對齊。
`docs/specs/<feature>/spec.md` 不存在時，`spec.md` 不該有 `**基於**`，有就停下問。`specs/sleeping/<date>-<feature>/` 已經存在也停下：同一天同一個 feature 兩次交付，目錄名撞了。

---

## Process

| 步驟 | 做什麼 | 要問使用者嗎 |
| --- | --- | --- |
| 0 | 上線前檢查：主線閘門綠、CI、觀測、遷移、文件與 ADR、版本，DELEGATE `shipping-and-launch` 判 Go／No-Go | 有 No-Go 項時要 |
| 1 | 先查區塊與現況規格有沒有被手改過，再讀 `spec.md`、`plan.md` 與 `docs/` 現況，列出要改的條目 | 手改過、沒有區塊的舊檔、或衝突時要 |
| 2 | 增修 `docs/` 三份檔，記修訂紀錄；寫 `docs/specs/<feature>/spec.md` | — |
| 3 | `git mv` 到 `specs/sleeping/`，跟第 2 步同一個 commit | — |

### 0. 上線前檢查

產出：主線閘門的結果、各支 DELEGATE 的結果、Go／No-Go 與回滾計畫，寫進回報；需要時 ADR、文件、changelog 各自的 commit

1. 在主線上跑 `plan.md` `## Commands` 的閘門與全部票的驗收測試，繞過快取、看測試數——每張票各自綠過，不保證它們放在一起還綠
2. 照下表逐支 DELEGATE，碰不到的寫「不適用」與一句理由，不是跳過不寫：

   | DELEGATE | 做什麼 |
   | --- | --- |
   | `../ci-cd-and-automation/SKILL.md` | CI 跑的是同一個閘門；這個 feature 新加的檢查（新的測試目錄、產碼）有沒有進 CI |
   | `../observability-and-instrumentation/SKILL.md` | `## Risks` 與 NFR 要看得到的行為有日誌、指標或告警 |
   | `../deprecation-and-migration/SKILL.md` | delta 有（刪除）的行為、或改了資料表：舊使用者與舊資料怎麼遷、什麼時候拿掉 |
   | `../architecture-decision-records/SKILL.md` | `plan.md` 裡「重大決定考慮過的選項」與 `## Further Notes`「技術決定的修訂」，值得留紀錄的寫成 ADR |
   | `../documentation/SKILL.md` | 使用者或開發者看得到的改變（README、API 說明、設定）有沒有跟上；`docs/` 三份現況檔是第 2 步的事，不在這裡 |
   | `../git-workflow-and-versioning/SKILL.md` | 版本號怎麼跳、changelog、tag |
   | `../shipping-and-launch/SKILL.md` | 最後：拿上面各支的結果、`spec.md` 的 Boundaries 與 NFR、`plan.md` 的 `## Risks`，跑上線前檢查清單與回滾計畫，判 Go／No-Go |

   專案沒有部署環境（函式庫、本機工具）時，部署相關的項寫「不適用」
3. 閘門紅、或有 No-Go 項 → 停下回報，不往第 1 步走：交付一個還不能上線的 feature，`docs/` 就寫進了不存在的現況
4. ADR、文件、changelog 是專案的檔，各支照自己的規則寫，跟第 3 步的 `docs: archive` commit 分開提交

部署本身照專案自己的流程，由使用者決定什麼時候做；本 skill 不替他部署。

### 1. 讀，列出要改的

產出：無，只讀——一張要改的條目表（檔、區塊、原本、改成、來源）

**先查手改，再比 `spec.md`／`plan.md`。** 手改過的區塊跟它們不一樣，照字面比會被列成「改回 spec」——
靜靜地丟掉別人的修改。查法見 `references/docs-format.md`〈手改過沒有〉；兩件事同時成立時以手改為準：

| 碰到 | 怎麼辦 |
| --- | --- |
| 區塊被手改過 | **停**，列出差異問使用者要保留哪個。答「保留手改」：區塊照現在的樣子不動，`修訂紀錄` 記一列「保留手改：<區塊>（<手改的 commit>）」——這次的 `docs: archive` commit 因此碰到這份檔，成為下一次的比對基準，下一次不會在同一行再停。`plan.md` 不改：下一個 feature 的技術決定從 `docs/TECH.md` 抄，自然跟上 |
| `docs/specs/<feature>/spec.md` 跟最近一次 `docs: archive` commit 裡的同一份不一樣 | **停**，列出差異問使用者：手改的內容要先改進 `intent.md` 再跑 `spec`，還是照這次交付的 `spec.md` 覆蓋 |
| 檔存在、一個 ai-bdd 區塊都沒有，內容卻是舊版 ai-bdd 寫的（從 `specs/domain-model.md` 搬來的 `DOMAIN-MODEL.md`） | **停**，問要不要先把每個聚合包進一個區塊（區塊名＝聚合名）、檔頭加「由 `ship` 維護」那一行，單獨一個 commit。不包就照「沒有這個區塊」在檔尾加——同一個聚合會寫兩次 |

再填這張表：

| `docs/` 的檔 | 從哪裡來 | 怎麼比 |
| --- | --- | --- |
| `DOMAIN-MODEL.md` | `plan.md` `## Domain Model` | 新的聚合加進去；改了既有聚合的，照那個聚合的「原本是什麼、為什麼改」記修訂紀錄 |
| `DATABASE-SCHEMA.md` | `contracts/database.dbml`，與 `plan.md` `## Database Schema` 的變更摘要 | 新表加區塊；修改的表照 DBML 裡改完的樣子重寫那個區塊；刪除的表拿掉區塊。三種都照摘要表的「原本是什麼、為什麼改」記修訂紀錄。搬進去時拿掉欄位 `note` 的 `守住：` 與表 `Note` 裡的聚合與變更（聚合歸屬只記在 `DOMAIN-MODEL.md`），`來源` 前面加 `<date>-<feature>` |
| `specs/<feature>/spec.md` | 第一次：這次交付的 `spec.md`；變動：現況加上這次的 delta | 第一次不比條目，整份寫成 V1；變動照〈併 delta〉逐條套。`<feature>` 是目錄名去掉開頭的 `<date>-` |
| `TECH.md` | `plan.md` `## Tech Stack` 到 `## Boundaries` | 只改跟現況不一樣的條目——多數 feature 這五節跟 `TECH.md` 一字不差，那就不動。`## Commands` 的 `替代閘門（本環境）` 不寫進去：它是那次環境的變通，不是專案的現況 |

把要改的條目先攤成一張表（檔、區塊、原本、改成、來源），再動手。

### 2. 增修 `docs/`

產出：改過的 `docs/` 三份檔（各自追加一列修訂紀錄），與 `docs/specs/<feature>/spec.md`

照 `references/docs-format.md`〈區塊標記〉：檔不存在就新建，存在就只改 ai-bdd 的區塊、沒有就在檔尾
加。每份改過的檔在 `修訂紀錄` 區塊追加一列。

MUST: 只改 `<!-- ai-bdd:begin … -->` 到 `<!-- ai-bdd:end … -->` 之間的內容。區塊外是專案自己的文件，
有人在維護；改到它就是替別人做決定。唯一例外是第 1 步使用者答應的「把舊檔包成區塊」：只加標記與檔頭那一行，
內容一字不改。

MUST: 區塊的內容跟上一次 `docs: archive` commit 寫的不一樣（有人手改過）時停下回報，不覆蓋——第 1 步查過了，
這裡只照使用者的答案做。

| 碰到 | 怎麼辦 |
| --- | --- |
| `spec.md`／`plan.md` 跟 `docs/` 現況衝突（同一條，兩邊說法不同，而它們沒有記這是一次改動） | **停**，列出兩邊原文問使用者——可能是 spec 抄錯，也可能是現況過期 |
| `plan.md` 某節寫「（無）」 | 對應的那份檔不動，回報裡說明 |

**現況規格只由本 skill 寫。** 第一行永遠是這行標頭，記最近一次交付的目錄：

```markdown
<!-- 由 ship 維護：<date>-<feature> 交付的規格；歷程在 specs/sleeping/<date>-<feature>/。要改請改 intent.md 再跑 /spec -->
```

- **第一次交付**（現況不存在）：這次的 `spec.md` 原樣複製，加標頭，`**最後更新**` 下一行寫 `**版本**：V1`
- **變動**（`spec.md` 有 `**基於**`）——**併 delta**，取自 addyosmani 的「交付後併回原 spec、版本加一」：
  - User Stories：（新增）的條目加進同一則 story（整則新的 story 照完整版加在最後）；（修改）的取代現況同編號那一條；（刪除）的拿掉。
    標記、`原本：`、`理由：` 都不進現況。邊界情況、Boundaries 同理
  - `## Current Behavior` 與 Success Metrics 的「不能變的」不進現況；Problem Statement 不換——它講的是這個 feature 為什麼存在
  - delta 的 Success Metrics 與 Out of Scope 追加到現況的同一節；Open Questions、`#### Question` 照 delta 的現況寫
  - `**版本**` 加一、`**最後更新**` 改成今天、標頭換成這次的目錄；`### 版本修訂歷史` 表尾加一列
    `| V<n+1> | <今天> | <delta 的 Problem Statement> | <為什麼> | <date>-<feature> |`

不加區塊標記：它的修訂史就是 `### 版本修訂歷史`（一次交付一列）與 git log。

### 3. 搬進 `specs/sleeping/`

產出：`specs/sleeping/<date>-<feature>/`（`git mv` 過來）與一個 `docs: archive <date>-<feature>` commit

```bash
mkdir -p specs/sleeping   # 第一次 ship 時還不存在，git mv 會失敗
git mv specs/ongoing/<date>-<feature> specs/sleeping/<date>-<feature>
```

MUST: 用 `git mv`，不用複製再刪——`git log --follow` 靠它追到搬家前的歷史。

目錄裡的東西一個字都不改：`spec.md`、`plan.md`、`tasks.md` 就是這個 feature 交付了什麼、
為什麼這樣決定的紀錄，不另寫一份交付紀錄。

第 2 步與第 3 步放在同一個 commit：`docs/` 的現況與 feature 搬進 `sleeping/` 是同一件事，分開提交
中間就有一個「現況已更新、feature 卻還在進行中」的狀態。

MUST: commit 標題固定寫 `docs: archive <date>-<feature>`——下一次查手改時，靠它認出哪個 commit 是
本 skill 寫的。skill 改名叫 `ship` 之前的專案歷史也是這個標題，所以不改。

`docs/` 不必改時（修正只動了 FR 與 `plan.md` 裡不進 `docs/` 的部分），這個 commit 只有
搬家；這次交付了什麼的紀錄就是 `spec.md` 的 `### 版本修訂歷史`，不為了留痕去改 `docs/`。

## Outputs

| 檔 | 哪一步寫 | 格式在哪 |
| --- | --- | --- |
| `docs/DOMAIN-MODEL.md` | 2 | `references/domain-model-format.md` |
| `docs/DATABASE-SCHEMA.md`、`docs/TECH.md` | 2 | `references/docs-format.md` |
| `docs/specs/<feature>/spec.md` | 2 | `../spec/references/spec-format.md`；標頭、版本與併 delta 見〈2. 增修 `docs/`〉 |
| `specs/sleeping/<date>-<feature>/` | 3 | 從 `specs/ongoing/` `git mv` 過來，內容不變 |

MUST NOT: 寫 `docs/` 底下這三份與 `docs/specs/` 以外的任何檔（包括 `docs/CONTEXT.md`），或改 `specs/` 底下任何檔的內容。

## Verification

交回前逐項確認；任何一項答「否」就不交——修好，或在回報裡明說哪一項沒過：

- [ ] 開工前每張票都勾完、都有 `**review**:` 通過；主線閘門在這個 session 跑過、綠、測試數不是 0
- [ ] 第 0 步每支 DELEGATE 都有結果（含「不適用」與理由）；`shipping-and-launch` 判 Go、有回滾計畫
- [ ] `docs/` 只改了三份檔與 `docs/specs/<feature>/spec.md`，只改了區塊裡的內容；`docs/CONTEXT.md` 沒有被碰
- [ ] `docs/specs/<feature>/spec.md`：第一次是原樣複製加標頭與 V1；變動是 delta 逐條併入、版本加一、修訂歷史加一列；手改過的先停下問了
- [ ] 併完 delta 後，對新的現況跑 `check_spec.py` 的解析（`frs_in_spec`）：AC 編號集合等於舊現況 − 刪除 + 新增
- [ ] 每條寫進 `docs/` 的內容都指得出來自 `spec.md` 或 `plan.md` 的哪一節、保留了來源
- [ ] 改過的檔都在 `修訂紀錄` 追加了一列
- [ ] 先查了手改才填表；衝突、手改過的區塊、沒有區塊的舊檔都停下來問了，沒有自己選
- [ ] commit 標題是 `docs: archive <date>-<feature>`
- [ ] feature 目錄是 `git mv` 搬的，目錄裡的檔一個字都沒改；`docs/` 的改動與搬家在同一個 commit
- [ ] 沒有改程式碼、`spec.md`、`plan.md`、票節
- [ ] `DOMAIN-MODEL.md` 照 `plan.md` `## Domain Model`、`DATABASE-SCHEMA.md` 照 `contracts/database.dbml` 與變更摘要（拿掉了 `守住：` 與表 `Note` 裡的聚合與變更）

## After Completion

告訴對方：

1. 主線閘門與上線前檢查的結果，Go／No-Go 與回滾計畫
2. `docs/` 改了哪幾份、哪些區塊；哪幾份沒動、為什麼；`docs/specs/<feature>/spec.md` 是新建（V1）還是併了 delta（V<n>→V<n+1>）
3. 有沒有停下來問的衝突或手改過的區塊
4. 這個 feature 已搬到 `specs/sleeping/<date>-<feature>/`；之後要改它，開新的 `specs/ongoing/<date>-<feature>/` 與 `intent.md`，再跑 `/spec`
5. `docs/` 只放結構（聚合、資料表、技術現況；詞彙在專案自己維護的 `docs/CONTEXT.md`）；行為的現況——規則怎麼算——住在測試
   與 `docs/specs/<feature>/spec.md`；`specs/sleeping/` 留的是這次怎麼做出來的
