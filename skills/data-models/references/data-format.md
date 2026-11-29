# 資料模型的骨架

照抄即可。讀這份的時機：`data-models` 寫 `## Domain Model` 與 `contracts/database.dbml` 之前。整份 `plan.md` 的
順序見 `../../plan/references/plan-format.md`。

範例是圖書館借還書（照 `../../spec/examples/minimal-spec.md`：FR-1 到期日、FR-2 續借、FR-3 逾期擋續借）。

## 變更標記

每個聚合與表標一個：

| 標記 | 意思 | 寫在哪 |
| --- | --- | --- |
| `新增` | `docs/` 裡沒有 | 聚合的 `原本是什麼、為什麼改` 寫「（新）」；表照常寫進 DBML |
| `修改` | `docs/` 裡有，這次改了 | 寫原本是什麼、為什麼改；表寫進 DBML 時是**改完的樣子** |
| `刪除` | 這次拿掉 | 聚合寫為什麼不要了；表**不進** DBML，只在 `## Database Schema` 的摘要表 |
| `不變` | 碰到但沒改 | 不寫進產物 |

`修改` 一定要寫原本是什麼：`archive` 照它記修訂紀錄，下一個 feature 的人靠那張表判斷某個決定還算不算數。

---

## Domain Model

骨架同 `../../archive/references/domain-model-format.md`，標題降一級：`# Domain Model` 變成 `## Domain Model`
（拿掉 `## 聚合` 那一層，聚合用 `### <聚合名>`）、`## 跨聚合的規則` 變成 `###`。只寫這次新增、修改、刪除的
聚合。`archive` 做完時照它併進 `docs/DOMAIN-MODEL.md`。

```markdown
## Domain Model

### <聚合名>

**是什麼**: 一句話
**邊界**: 哪些東西跟它一起變更、哪些不是
**來源**: FR-N
**變更**: 新增／修改／刪除
**原本是什麼、為什麼改**: <修改、刪除才寫；新增寫「（新）」>

**不變條件**（任何時刻都必須為真）

| 條件 | 來源 | 被誰保證 |
| --- | --- | --- |

### 跨聚合的規則

不屬於任何單一聚合的。寫明為什麼放不進去。
```

- `被誰保證` **只寫哪個聚合**（或哪條跨聚合的規則），不寫資料庫索引、鎖——那些寫在 DBML 欄位的 `note`

範例：

```markdown
## Domain Model

### 借閱

**是什麼**: 一本書的一次借出，從館員借出到讀者還書
**邊界**: 到期日、續借過沒、歸還時間跟它一起變；讀者證的有效與否不是——那屬於縣裡的讀者證系統
**來源**: FR-1、FR-2
**變更**: 新增
**原本是什麼、為什麼改**: （新）——第一個 feature，`docs/DOMAIN-MODEL.md` 還不存在

**不變條件**（任何時刻都必須為真）

| 條件 | 來源 | 被誰保證 |
| --- | --- | --- |
| 一筆借閱最多續借一次 | FR-2 | 借閱聚合 |
| 到期日只由借出日或續借算出，不被直接改寫 | FR-1、FR-2 | 借閱聚合 |

### 跨聚合的規則

- 名下有任何一筆逾期未還的借閱，就不能續借任何一筆 ← FR-3。放不進借閱聚合：要看同一位讀者的**其他**借閱，
  一筆借閱看不到別筆
```

---

## `contracts/database.dbml`

[DBML](https://dbml.dbdiagram.io/docs/)，可以直接貼進 dbdiagram.io 看圖。只放這次新增與修改的表：

```dbml
Project <feature> {
  database_type: '<PostgreSQL／MySQL／…>'
  Note: '<date>-<feature> 新增與修改的表。系統現況在 docs/DATABASE-SCHEMA.md。'
}

Table <表名> {
  <欄位> <型別> [<pk／not null／unique／default: …>, note: '來源 FR-N']
  <欄位> <型別> [<約束>, note: '來源 FR-N；守住：<Domain Model 的一條不變條件>']

  indexes {
    (<欄位>, <欄位>) [note: '<為什麼>；來源 FR-N']
  }

  Note: '屬於<聚合名>聚合。變更：新增／修改'
}

Ref: <表>.<欄位> > <表>.<欄位>
```

- **一張表屬於一個聚合**，寫在 `Note`
- 欄位的 `note` 一定有 `來源`；守住某條不變條件的欄位或約束，加 `守住：`。資料庫守不住的不變條件不硬寫
- `archive` 併進 `docs/DATABASE-SCHEMA.md` 時，拿掉 `守住：` 與 `Note` 裡的聚合與變更，`來源` 前面加 `<date>-<feature>`

範例：

```dbml
Project library {
  database_type: 'PostgreSQL'
  Note: '2026-09-14-library 新增與修改的表。系統現況在 docs/DATABASE-SCHEMA.md。'
}

Table loans {
  id uuid [pk, note: '來源 FR-1']
  reader_card_no text [not null, note: '來源 FR-1']
  book_id text [not null, note: '來源 FR-1']
  lent_on date [not null, note: '來源 FR-1']
  due_on date [not null, note: '來源 FR-1、FR-2']
  renewed boolean [not null, default: false, note: '來源 FR-2；守住：一筆借閱最多續借一次（布林只有一次可翻）']
  returned_at timestamptz [null, note: '來源 FR-3']

  indexes {
    (reader_card_no, returned_at) [note: '續借時查這位讀者名下還沒還的借閱；來源 FR-3']
  }

  Note: '屬於借閱聚合。變更：新增'
}
```

「到期日不被直接改寫」沒有出現在 `守住：`：資料庫守不住它，靠借閱聚合只開借出與續借兩個入口。

---

## `plan.md` 的 `## Database Schema`

表本身在 DBML，這一節只指路、列變更：

```markdown
## Database Schema

見 `contracts/database.dbml`。

| 表 | 變更 | 屬於哪個聚合 | 原本是什麼、為什麼改 |
| --- | --- | --- | --- |
| loans | 新增 | 借閱 | （新） |
```

記憶體儲存、還沒有資料庫的專案，整節寫「（無）——<為什麼>」，不建 DBML。
