# 三份設計的骨架

照抄即可。讀這份的時機：`plan`〈設計〉寫 `## API 契約`、並排對照三份設計之前，Step 2 寫 `## 依賴圖` 之前。
整份 `plan.md` 的順序見 `plan-format.md`。`## Domain Model`、`## Database Schema` 與 `contracts/database.dbml`
由 `data-models` 寫，骨架在 `../../data-models/references/data-format.md`。

範例是圖書館借還書（照 `../../spec/examples/minimal-spec.md`：FR-1 到期日、FR-2 續借、FR-3 逾期擋續借）。
來源標記照 `tech-format.md`〈來源標記：五選一〉；**需求依據**另外指 FR／AC 或 `Q-<n>`，那是「這一項為了哪條規則存在」，
跟「這個決定是誰定的」是兩件事。

空著的節保留標題，寫為什麼空（「（無）——這個 feature 不存任何資料」）。

---

## API 契約

有 HTTP 對外介面時，契約寫成同目錄的 `contracts/api.yaml`：一份 OpenAPI 文件，**只放這次新增與改動的** `paths` 與
`components`；`plan.md` 的 `## API 契約` 只寫一行「見 `contracts/api.yaml`」，加一張 operation 摘要表。沒有 HTTP 時，
不建 `contracts/api.yaml`，程式碼層的介面契約（埠的方法、輸入、輸出、錯誤）直接寫在 `## API 契約`。兩種都由
`api-and-interface-design` 設計，`plan` 寫下來。

**每個 operation 指得出它服務哪幾條 AC**——OpenAPI 寫在 `description`，程式碼層契約寫在方法後面。指不出 AC
的 operation 是猜的，不進契約。

`implement` 做一張票時，把它涵蓋的 operation 與用到的 `components` 從 `contracts/api.yaml` 照抄進專案的
`api/openapi.yaml`；`contracts/api.yaml` 是來源，搬的時候不改形狀。

**引用既有的 `components`**：新 operation 要用 `api/openapi.yaml` 已經有的定義（錯誤格式、共用的 response）時，照樣寫
`$ref: '#/components/…'`，**不在本檔重複宣告**——搬進 `api/openapi.yaml` 之後它就解析得到。檔尾 `components` 底下留一行註解，
列出這幾個沿用的名字與它們住在哪（「`Problem`、`BadRequest` 沿用 `api/openapi.yaml`」）。代價是本檔單獨拿去驗證時這幾個 `$ref`
解析不到；為了能單獨驗證而在本檔再宣告一份，搬的時候就會撞名或悄悄分家。

`plan.md` 的摘要表：

```markdown
## API 契約

見 `contracts/api.yaml`。

| operationId | 方法與路徑 | 變更 | 服務哪幾條 AC |
| --- | --- | --- | --- |
| lendBook | POST /loans | 新增 | AC-1.1–1.3 |
| renewLoan | POST /loans/{loanId}/renewal | 新增 | AC-2.1、AC-3.1 |
```

範例（`contracts/api.yaml`）：

```yaml
openapi: 3.0.3
info:
  title: library — 2026-09-14-library 新增與改動的 operation
  version: 0.0.0
paths:
  /loans:
    post:
      operationId: lendBook
      description: |
        館員借出一本書，回到期日。服務 AC-1.1、AC-1.2、AC-1.3
        不冪等、沒有 idempotency key：不可重試。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/LendRequest'
      responses:
        '201':
          description: 借出成功
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Loan'
  /loans/{loanId}/renewal:
    post:
      operationId: renewLoan
      description: |
        讀者在到期日前續借一次。服務 AC-2.1、AC-3.1
        不冪等、沒有 idempotency key：不可重試。
      parameters:
        - name: loanId
          in: path
          required: true
          schema:
            type: string
            format: uuid
      responses:
        '200':
          description: 續借成功，回新的到期日（AC-2.1）
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Loan'
        '409':
          description: 名下有逾期未還的書，拒絕續借，到期日不變（AC-3.1）
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'
components:
  schemas:
    LendRequest:
      type: object
      required: [readerCardNo, bookId]
      properties:
        readerCardNo: { type: string }
        bookId: { type: string }
    Loan:
      type: object
      required: [id, dueOn, renewed]
      properties:
        id: { type: string, format: uuid }
        dueOn: { type: string, format: date }
        renewed: { type: boolean }
    Error:
      type: object
      required: [error]
      properties:
        error:
          type: object
          required: [code, message]
          properties:
            code: { type: string, example: OVERDUE_LOANS }
            message: { type: string }
```

範例（沒有 HTTP，同一個借書行為寫成驅動埠，寫在 `plan.md`）：

```markdown
## API 契約

`借閱服務`（驅動埠）

- `借出(讀者證號, 書號) -> 借閱` —— 回到期日。服務 AC-1.1–1.3
- `續借(借閱編號) -> 借閱` —— 回新的到期日；名下有逾期時回 `有逾期未還` 錯誤，到期日不變。服務 AC-2.1、AC-3.1
```

---

## 三份並排對照

〈設計〉寫完 `## Domain Model`、`contracts/database.dbml`、API 契約之後，並排對一次：

| 對什麼 | 對不上的樣子 |
| --- | --- |
| 每條不變條件有一個聚合守住，資料庫守得住的有一個約束 | 不變條件的 `被誰保證` 空著；能用約束守卻沒有對應欄位的 `守住：` |
| 每張表屬於一個聚合 | 一張表的 `Note` 寫了兩個聚合，或沒寫 |
| 每個 operation 最多寫一個聚合，除非一條跨聚合的規則說要 | 一個 operation 同時改兩個聚合，`### 跨聚合的規則` 卻沒有那一條 |

對不上通常表示某一份的判斷錯了，先找出是哪一份，不要不判斷就挑一份去遷就另一份。錯在設計 → 這一步就改掉那一份，
對不上的地方與怎麼改的記進 `## Further Notes` 的「技術決定的修訂」；錯在需求（規則沒說、或兩條 FR 打架）→ `## 缺口`
一列，交回 `spec`。

範例：不變條件「一筆借閱最多續借一次」有聚合、也有 `renewed` 守住，但 `contracts/api.yaml` 沒有「第二次續借」的錯誤回應——
FR-2 說限一次，卻沒有一條 AC 寫第二次續借會怎樣。這是需求的洞：`## 缺口` 一列，交回 `spec`。

---

## 依賴圖

節點是**模組與契約**，不是票：哪個先存在，別的才寫得出來。用文字樹，子節點依賴它的父節點：

```markdown
## 依賴圖

- 讀者證系統的查詢埠（`## Implementation Decisions`）
- 借閱聚合（算到期日、續借一次）
  - `contracts/database.dbml` 的 `loans` 表與它的 migration
    - 借閱 repository
  - `contracts/api.yaml` 的 `lendBook`、`renewLoan`
    - HTTP handler（用到讀者證查詢埠與借閱 repository）
```

`plan` 切票時把它當**約束**：一張票不得排在它依賴的節點之前（Step 5）；照圖切不出可 demo 的票，是圖錯了，
回 Step 2 改圖（Step 3）。波次與 checkpoint 排在 `tasks.md`。
