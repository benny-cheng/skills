---
name: data-models
description: >
  從一份 `spec.md` 設計這次的資料模型：Domain Model（聚合、不變條件、跨聚合規則）寫進 `plan.md`，
  資料表寫成 `contracts/database.dbml`（DBML：表、欄位、索引、約束，每張表屬於哪個聚合、每個欄位守住哪條不變條件）。
  先跟 `docs/DOMAIN-MODEL.md`、`docs/DATABASE-SCHEMA.md` 比對，逐項標新增／修改／刪除；高影響的修改與刪除先問使用者。
  由 `plan` 在定了 seam 之後 DELEGATE；單獨叫用時只給建議、不寫檔。不寫 migration、不訪談需求。
  觸發詞：「設計資料模型」「data model」「schema 怎麼定」「資料表怎麼設計」「domain model 怎麼切」「聚合怎麼定」
  「不變條件放哪」「寫 dbml」「這張表屬於哪個聚合」。
  English: design the data model, design the database schema, write the dbml, define the aggregates and invariants,
  which aggregate owns this table.
disable-model-invocation: true
---

# DATA MODELS — 聚合與資料表

| | |
| --- | --- |
| **職責** | 把一份規格裡的資料設計成聚合與資料表：每條不變條件有聚合守住，資料庫守得住的有約束；每張表屬於一個聚合 |
| **讀** | `spec.md` 的 FR／AC、`## Boundaries`、story 的非功能需求（NFR）；`docs/CONTEXT.md`、`docs/DOMAIN-MODEL.md`、`docs/DATABASE-SCHEMA.md`（有的話）；專案既有的 migration 與 repository；`plan` 傳來的 seam |
| **寫** | 流程內：`specs/ongoing/<date>-<feature>/plan.md` 的 `## Domain Model` 與 `## Database Schema`（變更摘要）、`specs/ongoing/<date>-<feature>/contracts/database.dbml`；單獨：不寫檔，設計只印在終端 |
| **上游** | `plan`（〈設計〉在 seam 之後 DELEGATE）；也可單獨使用 `/data-models` |
| **下游** | 回 `plan`，接著 DELEGATE `api-and-interface-design` |
| **不做** | 不改 `spec.md`、不寫 migration、不動 `docs/`（`ship` 的事）、不設計 API、不寫 `.feature`、不訪談需求 |

**先有聚合，再有表。** 表是聚合的存法：先問「哪些東西一起變更、哪條規則任何時刻都要成立」，再問「怎麼存」。
反過來從表開始，聚合就變成表的別名，不變條件找不到主人。

**只寫這次新增與改動的。** `contracts/database.dbml` 跟 `contracts/api.yaml` 一樣只放這個 feature 碰到的表；
系統的資料現況在 `docs/DATABASE-SCHEMA.md`，由 `ship` 在 feature 做完時併進去。

## When to Use

- `plan` 定了 seam，要設計這次的聚合與資料表
- `plan` 再跑：`spec.md` 修補過，聚合或表要跟上
- 單獨想看一份需求該切成哪幾個聚合、表怎麼存，不排計畫

## Skill Boundaries

| 情況 | 改用 |
| --- | --- |
| 要改 FR、AC、詞彙 | `spec` |
| 要設計 API 契約 | `api-and-interface-design`（`plan` 在本 skill 之後 DELEGATE） |
| 要寫 migration、repository | `implement`，照 `contracts/database.dbml` 寫 |
| 要把做完的 feature 併進 `docs/DOMAIN-MODEL.md`／`docs/DATABASE-SCHEMA.md` | `ship` |
| 要排計畫、切票 | `plan` |

## References

- `references/data-format.md` — `## Domain Model` 與 `## Database Schema` 在 `plan.md` 裡的骨架、`contracts/database.dbml`
  的 DBML 骨架、變更標記、圖書館借還書範例。**第 3 步之前先讀**
- `../ship/references/domain-model-format.md`、`../ship/references/docs-format.md` — `docs/` 現況的格式，第 2 步比對時讀
- aixbdd 的 `data-plan`（Waterball Software Academy）——逐項標新增／修改／刪除／不變、高影響改動先停下確認、用 DBML 當資料模型的格式

## Prerequisites (Ask user)

Check if: 流程內時 `plan` 已經定了 seam。不成立就停下，交回 `plan`。`spec.md` 還列著問題的 story，只設計它的 FR／AC
撐得住的部分；被問題卡住的不變條件不設計，回報給 `plan` 進 `## 缺口`——那時設計的聚合，守的是一份還不存在的規則。單獨叫用時只要一段需求描述。

---

## Process

| 步驟 | 做什麼 | 要問使用者嗎 |
| --- | --- | --- |
| 1 | 認模式：流程內或單獨 | — |
| 2 | 盤點：跟 `docs/` 的現況比，每個聚合與表標變更 | 高影響的修改與刪除要問 |
| 3 | 寫 `## Domain Model` | — |
| 4 | 寫 `contracts/database.dbml` 與 `## Database Schema` 的變更摘要 | — |
| 5 | 自己對一次，交回 `plan` | — |

### 1. 兩種模式

產出：這次是流程內還是單獨

| 模式 | 輸入 | 輸出 |
| --- | --- | --- |
| 流程內 | `plan` 〈設計〉DELEGATE，傳來 `spec.md` 與 seam | 寫 `plan.md` 兩節與 `contracts/database.dbml`，回 `plan` |
| 單獨 | 一段需求描述，或一份 `spec.md` | 同樣的設計印在終端，**不寫任何檔案** |

### 2. 盤點變更

產出：每個碰到的聚合與表的變更標記；高影響改動的使用者回覆

1. READ `docs/DOMAIN-MODEL.md`、`docs/DATABASE-SCHEMA.md`（沒有就是第一個 feature，全部是新增）與專案既有的 migration。
2. 從 FR／AC 的用詞（對照 `docs/CONTEXT.md`）列出這次碰到的聚合與表，每一項標一個變更：`新增`、`修改`、`刪除`、`不變`。`不變` 的不寫進
   產物，只用來確認沒漏看。
3. ASK 高影響的 `修改` 與 `刪除`：改了既有資料的生命週期、唯一鍵、關聯方向、對外看得到的欄位，或換了儲存方式。攤出
   「原本是什麼、要改成什麼、為什麼、既有資料怎麼辦」，使用者確認了才寫，行尾標 `← 使用者 <日期>`。

這是技術決定的確認，不是需求訪談。談的時候發現需求有洞（規則沒說、兩條 FR 打架），交回 `plan` 記進 `## 缺口`，
**不要順手問掉**。

**做完的樣子**：每個碰到的聚合與表都有變更標記；高影響的改動使用者確認過。→ 3

### 3. 寫 `## Domain Model`

產出：`plan.md` 的 `## Domain Model`（單獨叫用時印在終端）

1. READ `references/data-format.md`。
2. WRITE `plan.md` 的 `## Domain Model`：這次新增或改動的聚合、不變條件、跨聚合的規則。`被誰保證` 只寫聚合；
   `修改` 寫「原本是什麼、為什麼改」，`刪除` 寫為什麼不要了。

判準：這條規則**跨 feature 仍然成立**才是不變條件；只在某次操作要滿足的，留在 FR 與 `.feature` 的 `Rule:`。

**做完的樣子**：每條不變條件指得出 FR 與守住它的聚合。→ 4

### 4. 寫 `contracts/database.dbml`

產出：`contracts/database.dbml`、`plan.md` 的 `## Database Schema`（單獨叫用時印在終端）

1. WRITE `contracts/database.dbml`：這次新增與修改的表，每張表的 `Note` 寫屬於哪個聚合與變更，每個欄位的 `note` 寫
   來源 FR，守住不變條件的欄位或約束加上守住哪一條。
2. WRITE `plan.md` 的 `## Database Schema`：一行指向 `contracts/database.dbml`，加一張變更摘要表——每張新增、修改、
   刪除的表一列。刪除的表不在 DBML 裡，只在這張表。
3. 記憶體儲存、還沒有資料庫的專案：不建 DBML，`## Database Schema` 寫「（無）——<為什麼>」。

MUST NOT: 在這一步寫 migration 或改專案既有的 schema。`contracts/database.dbml` 是來源，`implement` 做票時才照它寫 migration。

**做完的樣子**：DBML 每張表屬於一個聚合；摘要表列齊新增、修改、刪除。→ 5

### 5. 對一次，交回

產出：給 `plan` 的回報；需求的洞交回 `plan` 記進 `## 缺口`

CHECK 每一項，不成立就回第 3 或第 4 步改：

- 每條不變條件有一個聚合守住；資料庫守得住的（唯一、非空、外鍵、check），DBML 裡有對應的約束
- 每張表屬於一個聚合；屬於兩個聚合的表，代表聚合邊界或表的切法有一邊錯了
- 每個欄位指得出 FR；指不出的欄位是猜的，拿掉

改不掉、錯在需求的，交回 `plan` 記進 `## 缺口`。流程內回 `plan` 〈設計〉的下一步；單獨叫用時把設計印出來就停。

---

## Outputs

| 檔 | 哪一步寫 | 格式在哪 |
| --- | --- | --- |
| `specs/ongoing/<date>-<feature>/plan.md`——只寫 `## Domain Model` 與 `## Database Schema` | 3、4 | `references/data-format.md` |
| `specs/ongoing/<date>-<feature>/contracts/database.dbml`——這次新增與修改的表，沒有資料庫時不建 | 4 | `references/data-format.md` |

## Verification

- [ ] 沒有改 `spec.md`、`docs/`、專案的 migration
- [ ] 每個碰到的聚合與表都標了變更；高影響的修改與刪除使用者確認過
- [ ] 每條不變條件有聚合守住，資料庫守得住的有約束；每張表屬於一個聚合；每個欄位指得出 FR
- [ ] 刪除的表只出現在 `## Database Schema` 的摘要表，沒有留在 DBML 裡

## After Completion

告訴對方：幾個聚合（新增／修改／刪除）、幾張表（同上）、幾條不變條件由資料庫約束守住、幾條只靠聚合；問過使用者的
高影響改動有哪些；交回 `## 缺口` 的有幾條。
