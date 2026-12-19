# 閘道政策：授權閘道實際轉發的請求

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

許多 MCP 部署會在伺服器前方設置閘道。閘道會路由
流量、限制速率及授權流量，而且通常不會解析 JSON。自
2026-07-28 起，HTTP 用戶端會將 JSON-RPC 方法、工具或資源名稱，
以及選定的工具引數複製到 HTTP 標頭，讓閘道可以
以低成本執行這些操作。這些標頭是用戶端提出的聲明，並非事實。在本實驗中，
你會建立一個閘道，驗證標頭是否與本文相符、驗證
權杖，然後根據權杖及其轉發的本文進行授權，絕不只依據
標頭。

想像一棟辦公大樓的前台。訪客貼紙上寫着「3 樓，
與 Sam 開會。」保安會確認貼紙與訪客紀錄中的預約相符，
檢查你的身份證，並根據預約及身份證作出決定。
貼紙與預約不符，就要回到接待處；單靠貼紙
永遠無法打開任何門。

## 學習目標

- 檢查 `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`及 `Mcp-Param-*`
  是否與 JSON-RPC 本文相符，並在不符時以 HTTP 400 拒絕，且 `-32020`.
- 以 `x-mcp-header`註記非機密工具引數，並了解
  規格禁止的註記。
- 將身份驗證 (簽章、簽發者、受眾、到期時間) 與
  授權 (範圍)分開處理，並證明投影的標頭永遠不會授予存取權。
- 傳回 `403 insufficient_scope` 挑戰，然後執行有界限的逐步驗證，
  要求所需範圍的聯集，並處理使用者拒絕的情況。
- 傳遞 W3C `traceparent`, `tracestate`，以及 `baggage` 經 MCP 跳轉至
  下游供應商，並在途中移除敏感資料。
- 以新的請求 ID 和相同的操作鍵，重試回應遺失的寫入，
  讓寫入只執行一次。

## 先備條件

完成 [受 OAuth 保護的 MCP 問候](../mcp-oauth2-demo/README.md),
[路由 MCP 工具請求](../mcp-routing/README.md)，以及
[無狀態請求及明確句柄](../../03-GettingStarted/17-stateless-core/README.md).
此 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
介紹了本實驗所依據的標頭及 RFC 9207 檢查。

| 語言 | 執行環境 | 固定版本的 SDK | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` 及 `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解決方案](solution/typescript/README.md) |

你不需要雲端訂閱、真實的身份提供者或正式環境憑證。所有內容都會在
上執行， `127.0.0.1` 並使用本機簽發者，其簽署
金鑰刻意公開，因此切勿重複使用。本課程最後的 Azure API Management 政策
是可選且未經測試的延伸內容。

## 請求流程

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

每個解決方案都包含相同的四個部分：

| 部分 | Python | TypeScript | 功能 |
| --- | --- | --- | --- |
| 閘道 | `gateway.py` | `src/gateway.ts` | 驗證、進行身份驗證與授權、記錄追蹤跨度，並轉發其檢查過的確切位元組。 |
| MCP 伺服器 | `server.py` | `src/server.ts` | 提供 `get_forecast(region)` 及 `book_slot(operation_key, region, slot)`，重新檢查範圍，並呼叫供應商。 |
| 主機用戶端 | `client.py` | `src/client.ts` | 對應標頭、逐步提升範圍、傳遞追蹤內容，並安全地重試遺失的回應。 |
| 實驗簽發者 | `tokens.py` | `src/tokens.ts` | 簽發並驗證 HS256 權杖，並執行模擬同意及代碼交換。 |

## 執行實驗

在 [`solution/python`](solution/python/README.md)中，安裝固定版本的 SDK 並
執行主機用戶端。它會在可用的迴路連接埠上啟動供應商、MCP 伺服器及閘道
。

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

預期輸出：

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| 輸出 | 說明 |
| --- | --- |
| `tools/list` | 兩個工具都未被排除，因此兩者的 `x-mcp-header` 註記均有效。 |
| `same_trace` | 伺服器的追蹤跨度與主機共用追蹤 ID。 |
| `provider hop` | 主機傳送了 `tenant=contoso,user.email=alice@example.com`。只有允許清單中的 `tenant` 成員到達供應商。 |
| `step-up consent` | 權杖具有 `forecast:read`。 `book_slot` 挑戰要求 `slots:book`，而用戶端則要求兩者的聯集。 |
| `book_slot` | 預約提交後，閘道丟棄了第一個回應。重試時使用新的請求 ID 和相同的操作鍵，因此資料儲存區重播了預約，而非建立第二筆預約。 |

TypeScript 解決方案只有測試。在
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## 檢查路由標頭是否與本文相符

Streamable HTTP 用戶端會在每個 POST 請求中傳送這些標頭。閘道可以
在不解析 JSON 的情況下讀取這些標頭，因此必須先驗證它們是否屬實。

| 標頭 | 本文來源 | 適用於 |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | 每個請求 |
| `Mcp-Method` | `method` | 每個請求 |
| `Mcp-Name` | `params.name` | `tools/call` 及 `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

沒有命名任何內容的方法，例如 `tools/list` 或 `server/discover`，沒有
`Mcp-Name`，而閘道會接受它：

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

從有效請求開始，只更改一項內容，閘道便會拒絕該請求
且不會轉發任何內容。這些是相同的負面案例，
[2.x 安全性範例](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
會傳送至其伺服器：

| 對有效請求所作的更改 | 結果 | Python 測試 |
| --- | --- | --- |
| 移除 `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| 傳送 `Mcp-Method: tools/list` 並附上 `tools/call` 本文 | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| 傳送 `tools/call` 但不附上 `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| 傳送 `resources/read` 並附上 `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| 移除 `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| 傳送 `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` 並附上 `data.supported` | `test_older_protocol_version_rejected_400_32022` |

上述有效的 `tools/list` 請求，不帶 `Mcp-Name`，即為
`test_tools_list_without_mcp_name_passes`.

對於 `resources/read`, `Mcp-Name` 會攜帶 URI，例如
`Mcp-Name: forecast://regions`。無法以純 ASCII 傳輸的值會使用
這個 `=?base64?...?=` 哨兵值，閘道會在比較前將其解碼。

閘道會按照固定順序執行檢查；每項失敗都會在
任何內容被轉發之前終止請求：

1. 拒絕瀏覽器 `Origin` (403)、非 JSON 本文 (415)或超過
   64 KB 的本文 (413).
2. 驗證承載者權杖 (401).
3. 解析一個 JSON-RPC 請求 (`-32700` 或 `-32600`).
4. 拒絕重複的路由標頭、缺少 `MCP-Protocol-Version`
   (`-32020`)或閘道不支援的版本 (`-32022`).
5. 檢查 `Mcp-Method` 及 `Mcp-Name` 是否與本文相符 (`-32020`).
6. 在閘道政策中查找工具或方法。未列出的任何項目都會被
   403 `access_denied`.
7. 檢查每個 `Mcp-Param-*` 標頭是否與工具引數相符 (`-32020`).
8. 檢查範圍 (403 `insufficient_scope`).
9. 記錄閘道追蹤跨度，並轉發已驗證的位元組。

與本文不符的標頭會導致 HTTP 400 及 JSON-RPC 錯誤，
例如：

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## 使用 `Mcp-Param-Region`

對應非機密引數 `Mcp-Param-{Name}`
伺服器可以要求用戶端將工具引數複製到

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` 標頭中。預報地區並非機密，因此 Python 伺服器會為它加上註記：
`Mcp-Param-Region: north` 然後傳回此屬性結構描述，用戶端每次呼叫時都會傳送

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

規格規定，註記值為空、不是 RFC 9110 權杖，或與另一註記不區分大小寫時重複，
均屬無效。註記用於
也屬無效， `number`, `object`或 `array` 參數上也無效，屬性
經由 `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
或 `$ref`可到達時亦然。用戶端必須從工具清單中移除帶有無效註記的工具。
Python SDK 更進一步，會拒絕註冊該工具。

> [!IMPORTANT]
> 代理伺服器、負載平衡器及記錄檔都可能看到標頭值。切勿註記
> 密碼、API 金鑰、權杖或個人資料。規格指出，伺服器
> <strong>不應</strong> 這樣做。

閘道亦會轉發它不認識的 `Mcp-Param-*` 標頭，正如
規格所要求，但該標頭絕不會影響政策決策。

## 先驗證身份，再根據本文授權

閘道會執行兩項獨立檢查，並以測試個別涵蓋每種
失敗情況。

<strong>身份驗證</strong> 回答「誰正在呼叫？」閘道會驗證
簽章、 `iss`, `aud`及 `exp`。即使來自其他簽發者的權杖包含所有範圍，仍會驗證失敗；
為其他資源簽發的權杖亦會驗證失敗，
因為受眾必須是此閘道的 URL。兩者均會收到 401 `invalid_token`.
沒有權杖的請求會收到 401，不附錯誤代碼，並附上 `scope` 及
`resource_metadata` ，讓用戶端知道該從何處開始：

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

<strong>授權</strong> 回答「此呼叫者可以執行本文要求的操作嗎？」閘道會
從本文讀取工具名稱， (並先確認標頭與之相符，) 然後
查找所需範圍。 `slots:admin` 隱含 `slots:book`，因為
伺服器必須考慮範圍階層。缺少範圍時，會傳回一個挑戰，列出該操作所需的
所有範圍：

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

投影的標頭絕不會授權。若請求標頭命名為
`get_forecast` 但本文呼叫的是 `book_slot` ，則會在執行任何
範圍邏輯之前通過標頭檢查。呼叫者的身份只來自權杖中的 `sub`
聲明。閘道會忽略 `clientInfo` ，並只轉發允許清單中的
標頭，因此像 `X-User: admin` 這樣的標頭永遠不會到達伺服器。

MCP 伺服器會重新驗證相同的權杖並重新檢查範圍，因此即使請求
繞過閘道，也無法執行超出權杖允許範圍的操作。伺服器呼叫供應商時，
會使用自己的憑證，絕不使用使用者的權杖。

## 缺少範圍時逐步提升權限

主機收到 `403 insufficient_scope`時，會：

1. 讀取 `scope` 挑戰中的範圍。
2. 要求先前要求的範圍與挑戰所列範圍的聯集。Python 中的
   「來自」 `union_scopes()` 會 `mcp.client.auth.utils` 執行此操作。
3. 執行同意流程。實驗簽發者會呼叫同意回呼函式，測試可將其設定為
   批准、拒絕，或只授予部分範圍。
4. 驗證 `iss` 授權回應中的發行者是否與已記錄的發行者一致
   然後才兌換授權碼 (RFC 9207).
5. 使用新權杖和新的請求 ID，將原始請求重試一次。

用戶端對每部伺服器和每項操作只允許進行一次權限提升。如果用戶
拒絕，則用戶端會引發 `StepUpDeclined`，保留現有權杖，並且
不會再為該操作提示用戶。舊權杖已允許的呼叫會繼續正常運作。如果發行者只授予部分範圍，重試
會再次失敗，用戶端會停止，不會陷入循環。
。

> [!NOTE]
> 實驗室發行者不支援瀏覽器重新導向、PKCE、探索或用戶端
> 註冊。它只展示同意、聯集、 `iss`和重試邏輯。請使用
> 完整授權碼流程，請使用 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
> 或真正的身分提供者。

## 跨 MCP 跳轉傳遞追蹤

主機會在請求的 `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

每一跳都會以相同的追蹤 ID 和新的 span ID 啟動子 span：

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

閘道和伺服器的 span 是同級 span，因為閘道會原封不動地轉發
本文，因此 `_meta.traceparent` 仍然指向主機 span。若要讓
閘道成為伺服器的父 span，就必須改寫剛剛驗證過的本文。
。

在提供者跳轉中，伺服器會透過標準 HTTP 標頭傳送追蹤資訊。它
只會在 `tracestate` 已解析時才轉發 `traceparent` ，而且只保留
允許清單中的 baggage 鍵。它會剝除以分號分隔的成員屬性
，因為鍵的允許清單並未授權這些屬性。這會移除
`user.email` 作為獨立成員，以及作為 `tenant`上的屬性。格式錯誤的
`traceparent` 不會令呼叫失敗。伺服器會啟動新的追蹤，並移除
`tracestate`，這是 W3C Trace Context 的要求。

## 回應遺失時重試，不會造成第二次副作用

在 2026-07-28，損壞的回應串流遺失了正在處理的請求。當時沒有
重播 `Last-Event-ID` 。用戶端必須使用新的
請求 ID 重新傳送請求，因此你的應用程式必須確保重試安全。

測試閘道會轉發一個 `book_slot` 呼叫，讓預訂完成提交，然後
傳回空的事件串流。用戶端收不到回應，並引發
`ResponseLost`。接着，它會在新的 JSON-RPC ID 下，使用相同的參數（包括相同的
`operation_key`）再次傳送請求。預訂儲存區以呼叫者
和操作鍵作為索引，因此會傳回首次建立的預訂，並使用 `replayed: true`
，而不會再次預訂。相符的測試顯示，使用新的鍵會預訂兩次；另一項測試則顯示，使用相同的鍵但傳入不同參數會失敗。
。

> [!TIP]
> 在第一次嘗試前，為每個用戶意圖只產生一次操作鍵，並在該意圖的每次重試中重用。
> 。

## 規範性要求與實驗室做法

| 規則 | 級別 | 來源 | 實驗室證據 |
| --- | --- | --- | --- |
| 每個請求都傳送 `Mcp-Method` ，並在 `Mcp-Name` 上傳送 `tools/call`, `resources/read`，以及 `prompts/get` | 必須 | [標準請求標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | 路由測試 |
| 缺少路由標頭或標頭不符時，以 400 拒絕，並 `-32020` | 必須 | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 路由測試 |
| 依賴映射標頭的中介層，若缺少版本或版本較舊，應拒絕請求 | 應該 | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 版本測試 |
| 伺服器可以為參數加上註釋；用戶端會映射這些註釋，並移除註釋無效的工具 | 可以 / 必須 | [工具參數中的自訂標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` 測試 |
| 不要為敏感參數加上註釋 | 不應該 | [工具： `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` 是唯一加上註釋的值 |
| 根據本文驗證標頭值；轉發不認識的 `Mcp-Param-*` 標頭 | 必須 | [伺服器對自訂標頭的處理方式](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` 測試 |
| 驗證 `Origin` 標頭；若標頭無效，則以 403 拒絕 | 必須 | [安全性與端點](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin 測試 |
| 驗證權杖的 audience；若權杖無效或已過期，則傳回 401 | 必須 | [權杖處理](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | 驗證測試 |
| 不要將用戶端的權杖傳遞給上游 API | 絕不可 | [安全性考量](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 提供者憑證測試 |
| 傳回 403，並附上 `insufficient_scope`, `scope`以及 `resource_metadata`，在同一個挑戰中列出所有所需的範圍 | 應該 | [執行階段的權限範圍不足錯誤](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | 範圍測試 |
| 考慮範圍階層 | 必須 | [權限提升授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` 測試 |
| 請求範圍的聯集，最多重試數次，並追蹤嘗試次數 | 應該 | [權限提升授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | 權限提升測試 |
| 在兌換授權碼前，驗證是否存在的 `iss` 標頭 | 必須 | [授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 測試 |
| 若存在， `traceparent`, `tracestate`，並 `baggage` 符合 W3C 格式 | 必須 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | 追蹤測試 |
| 從損壞的串流重新發出請求，並使用新的請求 ID | 必須 | [變更記錄項目 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | 回應遺失測試 |
| 拒絕未知工具、只轉發允許清單中的標頭、篩選 baggage、使用操作鍵 | 實作方式 | 本實驗室 | 所有測試組 |

## 將檢查對應至 Azure API Management (可選)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) 以 Azure API
Management 原則呈現相同的檢查，並遵循
[設定 APIM 邊界](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
它使用 `validate-jwt` 進行驗證，使用
`preserveContent: true`剖析本文，並比較 `Mcp-Method`, `Mcp-Name`和
`Mcp-Param-Region` 本文，檢查已驗證權杖中的範圍，並
使用 `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` 轉發請求。這是尚未測試的選修項目，並未部署或執行。請先在非生產環境的 API Management 執行個體中測試
> ，再依賴它。Python 和 TypeScript 測試是行為參考。
> 。

## 你會注意到的 SDK 差異

- **無效的註釋:** Python 會在你註冊工具時引發 `InvalidSignature` 。
  工具。TypeScript 2.4.0 會記錄警告，但仍會註冊，因此
  TypeScript 測試會檢查閘道本身的註釋掃描器。
- **路由檢查:** Python 的 `classify_inbound_request()` 會執行檢查 `Mcp-Name`.
  。TypeScript SDK 會在內部進行存在性和名稱檢查，因此
  `src/gateway.ts` 會自行執行這些檢查。
- **缺少權杖時的挑戰:** 兩個實驗室閘道在
  權杖缺失時都不會傳送錯誤代碼，這符合 RFC 6750 第 3.1 節的建議。TypeScript SDK 自身的
  功能 `requireBearerAuth` 會加入 `invalid_token`.
- **拓撲:** Python 會將閘道、伺服器和提供者分別作為三個
  迴環監聽器執行。TypeScript 只會在迴環位址執行閘道，並在程序內呼叫
  伺服器和提供者。

## 驗證行為

Python 在 `test_gateway.py`中有 44 項測試，TypeScript 則在
`test/gateway.test.ts`中有 27 項測試。測試均離線執行，並使用臨時迴環連接埠。

| 準則 | Python 測試 | TypeScript 測試 |
| --- | --- | --- |
| 有效請求中沒有 `Mcp-Name` 會通過 | `test_tools_list_without_mcp_name_passes` | 「tools/list 不含 Mcp-Name 時會通過」 |
| `Mcp-Name` 是 `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | 未移植 |
| 缺少或不相符的 `Mcp-Method` 會收到 400，並且 `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | 「缺少 Mcp-Method 時會以 400 和 -32020 拒絕」、「Mcp-Method 與本文不一致時會拒絕」 |
| 缺少或不相符的 `Mcp-Name` 會遭拒絕且不會轉發 | `test_missing_mcp_name_on_tools_call_rejected` | 「Mcp-Name 與本文不一致時會遭拒絕且不會轉發」、「不含 Mcp-Name 的 tools/call 會遭拒絕且不會轉發」 |
| 會檢查通訊協定版本 | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | 「缺少通訊協定版本時會回傳 -32020，較舊版本則會回傳 -32022」 |
| 重複的標頭、 `Origin`和 GET 都會遭拒絕 | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | 「重複的路由標頭會遭拒絕」 |
| 有效的 `Mcp-Param-Region` 註釋會映射並經過驗證 | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | 「列出的結構描述包含 x-mcp-header，且 SDK 用戶端會映射該標頭」 |
| 無效的註釋會遭拒絕 | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | 「有效和無效的 x-mcp-header 註釋」 |
| 標頭與/本文不一致，或缺少 `Mcp-Param` 標頭時會遭拒絕 | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | 「Region 標頭與本文不一致時會遭拒絕且不會轉發」、「缺少 Region 標頭時會遭拒絕」 |
| 不認識的 `Mcp-Param` 標頭會被轉發，但不會授予任何權限 | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | 未移植 |
| 驗證：缺少權杖、發行者、audience、到期時間、簽章 | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | 「缺少權杖時會傳回 401，並附上資源中繼資料且不含錯誤代碼」、「即使包含所有範圍，來自錯誤發行者的權杖仍會收到 401」、「指向其他資源的權杖會收到 401」、「已過期的權杖會收到 401」 |
| 授權：範圍與發行者分開處理 | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | 「缺少範圍時會收到 403 insufficient_scope ，並附上應請求的範圍」 |
| 投影的標頭和 `clientInfo` 不會授予授權 | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | 「投影的標頭不會授予授權：標頭指定允許的工具，但本文指定另一個工具」、「身分來自權杖，而非 clientInfo 或標頭」 |
| 伺服器會重新檢查範圍 | `test_server_rechecks_scope_when_gateway_bypassed` | 「繞過閘道時，伺服器會重新檢查範圍」 |
| 權限提升：挑戰、同意、聯集、重試一次 | `test_step_up_challenge_consent_union_and_single_retry` | 「挑戰、同意、範圍聯集，以及重試一次」 |
| 拒絕權限提升時會保留現有存取權，而且不會陷入循環 | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | 「拒絕時會保留現有存取權，而且不會陷入循環」 |
| 權限提升重試次數有限 | `test_step_up_bounded_when_issuer_grants_subset` | 「發行者只授予部分範圍時，重試次數有限」 |
| RFC 9207 `iss` 會在兌換授權碼前檢查 | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | 「RFC 9207：iss 錯誤或缺失時，會在兌換權杖前停止」 |
| 傳送至提供者的追蹤 ID 相同，且父子連結正確 | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | 「追蹤 ID 相同、span ID 不同、保留 tracestate、移除敏感 baggage」 |
| `tracestate` 已保留、移除敏感 baggage、不轉發用戶權杖 | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | 「追蹤 ID 相同、span ID 不同、保留 tracestate、移除敏感 baggage」 |
| 格式錯誤的 `traceparent` 會啟動新的追蹤 | `test_malformed_traceparent_starts_new_trace_not_rejected` | 「traceparent 格式錯誤時會啟動新的追蹤，而不會令呼叫失敗」 |
| 回應遺失：新的 ID、相同的鍵、一次副作用、沒有 `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | 「新的請求 ID、相同的操作鍵、一次預訂」 |
| 沒有重試次數時，回應遺失會引發 `ResponseLost` | `test_fresh_key_retry_would_double_book` | 「重試次數用盡後，回應遺失會以 ResponseLost 呈現」 |
| 使用新的金鑰會預訂兩次，而重用金鑰並提供新引數則會失敗 | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | 未移植 |
| 與文件所載的示範輸出一致 | `test_documented_demo_output` | 不適用 |

## 本實驗不涵蓋的內容

- 真正的身分提供者、瀏覽器重新導向、PKCE、授權伺服器
  探索、用戶端註冊及更新權杖。
- OpenTelemetry SDK 和匯出器。本實驗會在記憶體中記錄 spans，讓測試
  可以對其作出斷言。
- 閘道上的回應快取。請檢查每項結果的 `cacheScope` ，以確保
  共用中介在快取之前遵從其指示。
- Tasks 擴充功能、速率限制及正式環境的金鑰管理。

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`，以及
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (拒絕無效的 `x-mcp-header` 註冊時) 並
  `src/mcp/client/auth/utils.py` (`union_scopes` 及
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) 及
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- 本實驗採用的模式遵循 `02-Security/samples/cimd-dcr-auth` ，並在此
  儲存庫中實作，且不作任何更改。
- [Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  及 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)及
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

返回 [進階主題課程](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->