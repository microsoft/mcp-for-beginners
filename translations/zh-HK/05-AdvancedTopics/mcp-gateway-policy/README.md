# 閘道政策：授權閘道實際轉送的請求

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

許多 MCP 部署會在伺服器前面設置閘道。閘道會路由
流量、限制流量速率並授權流量，通常不會剖析 JSON。自
2026-07-28 起，HTTP 用戶端會將 JSON-RPC 方法、工具或資源名稱，
以及選定的工具引數複製到 HTTP 標頭，讓閘道可以
以低成本執行這些工作。這些標頭是用戶端提出的聲明，並非事實。在這個實驗中，
你會建立一個閘道，證明標頭與本文相符、驗證
權杖，然後根據權杖和它轉送的本文進行授權，絕不單憑
標頭作決定。

想像辦公大廈的接待處。你的訪客貼紙上寫着「3 樓，
與 Sam 開會。」保安會核對貼紙是否與訪客紀錄中的預約相符、檢查你的身分證，並根據預約和身分
證作出決定。如果貼紙與預約資料不符，你就要返回接待處；貼紙本身
永遠不能用來開門。
貼紙本身永遠不能用來開門。

## 學習目標

- 核對 `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`，以及 `Mcp-Param-*`
  與 JSON-RPC 本文是否相符；如有不符，便以 HTTP 400 拒絕請求，並 `-32020`.
- 為非機密工具引數加上 `x-mcp-header`，並識別規格禁止的
  註釋。
- 將驗證 (簽署、簽發者、受眾、有效期) 與
  授權 (範圍)分開處理，並證明投影標頭絕不會授予存取權。
- 傳回 `403 insufficient_scope` 挑戰，然後執行有界的逐步提升流程，以
  要求所需範圍的聯集，並處理使用者拒絕的情況。
- 攜帶 W3C `traceparent`, `tracestate`及 `baggage` 跨越 MCP 跳點，傳送至
  下游供應者，途中移除敏感的附帶資料。
- 以新的請求 ID 和相同的
  作業鍵重試回應遺失的寫入，讓寫入只會執行一次。

## 先決條件

完成 [受 OAuth 保護的 MCP 問候流程](../mcp-oauth2-demo/README.md),
[路由 MCP 工具請求](../mcp-routing/README.md)，以及
[無狀態請求與明確控制代碼](../../03-GettingStarted/17-stateless-core/README.md).
而 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
介紹了本實驗所依據的標頭和 RFC 9207 檢查。

| 語言 | 執行環境 | 固定版本 SDK | 操作指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` 及 `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解決方案](solution/typescript/README.md) |

你不需要雲端訂閱、真實的身分識別提供者或正式環境憑證。所有內容都會在
本機環境中執行，並使用 `127.0.0.1` 本機簽發者，其簽署
金鑰刻意設為公開，因此切勿重用。本課程最後的 Azure API Management 政策
是可選的練習，未經測試。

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

每個解決方案都有相同的四個部分：

| 部分 | Python | TypeScript | 功能 |
| --- | --- | --- | --- |
| 閘道 | `gateway.py` | `src/gateway.ts` | 驗證、授權、記錄追蹤跨度，並轉送已檢查的原始位元組。 |
| MCP 伺服器 | `server.py` | `src/server.ts` | 提供 `get_forecast(region)` 和 `book_slot(operation_key, region, slot)`、重新檢查範圍，並呼叫供應者。 |
| 主機用戶端 | `client.py` | `src/client.ts` | 複製標頭、逐步提升範圍、傳播追蹤內容，並安全地重試回應遺失的請求。 |
| 實驗簽發者 | `tokens.py` | `src/tokens.ts` | 簽發及驗證 HS256 權杖，並執行模擬同意和代碼交換。 |

## 執行實驗

在 [`solution/python`](solution/python/README.md)中安裝固定版本的 SDK，並
執行主機用戶端。它會在可用的迴路連接埠上啟動供應者、MCP 伺服器和閘道。
預期輸出：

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
| `tools/list` | 兩個工具都沒有被排除，因此兩者的 `x-mcp-header` 註釋均有效。 |
| `same_trace` | 伺服器的跨度與主機共用相同的追蹤 ID。 |
| `provider hop` | 主機傳送了 `tenant=contoso,user.email=alice@example.com`。只有獲允許清單列出的 `tenant` 成員會到達供應者。 |
| `step-up consent` | 權杖包含 `forecast:read`。 `book_slot` 挑戰要求 `slots:book`，而用戶端要求兩者的聯集。 |
| `book_slot` | 閘道在預約提交後丟棄了第一個回應。重試使用新的請求 ID 和相同的作業鍵，因此儲存區重播了該預約，而沒有建立第二個預約。 |

TypeScript 解決方案只有測試。在
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## 核對路由標頭與本文

Streamable HTTP 用戶端會在每個 POST 請求中傳送這些標頭。閘道可以
在不剖析 JSON 的情況下讀取它們，因此必須先證明它們屬實。

| 標頭 | 本文來源 | 適用於 |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | 每個請求 |
| `Mcp-Method` | `method` | 每個請求 |
| `Mcp-Name` | `params.name` | `tools/call` 和 `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

不指明任何內容的方法，例如 `tools/list` 或 `server/discover`，沒有
`Mcp-Name`，閘道會接受該請求：

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

從有效請求開始，只要改動一項內容，閘道就會拒絕請求
而不轉送任何內容。這些是相同的負面測試案例，
[2.x 安全性範例](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
會傳送至其伺服器：

| 對有效請求所作的更改 | 結果 | Python 測試 |
| --- | --- | --- |
| 移除 `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| 傳送 `Mcp-Method: tools/list` 時帶有 `tools/call` 本文 | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| 傳送 `tools/call` 時不帶 `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| 傳送 `resources/read` 時帶有 `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| 移除 `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| 傳送 `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` 時帶有 `data.supported` | `test_older_protocol_version_rejected_400_32022` |

上述有效的 `tools/list` 請求沒有 `Mcp-Name`，因此
`test_tools_list_without_mcp_name_passes`.

對於 `resources/read`, `Mcp-Name` 會帶有 URI，例如
`Mcp-Name: forecast://regions`。無法以純 ASCII 傳送的值會使用
這個 `=?base64?...?=` 哨兵值，閘道會在比較前解碼。

閘道會按固定次序執行檢查，每項檢查失敗都會在請求
轉送任何內容之前中止處理：

1. 拒絕瀏覽器 `Origin` (403)、非 JSON 本文 (415)，或超過
   64 KB 的本文 (413).
2. 驗證承載權杖 (401).
3. 剖析單一 JSON-RPC 請求 (`-32700` 或 `-32600`).
4. 拒絕重複的路由標頭、缺少 `MCP-Protocol-Version`
   (`-32020`)，或閘道不支援的版本 (`-32022`).
5. 核對 `Mcp-Method` 和 `Mcp-Name` 是否與本文相符 (`-32020`).
6. 在閘道政策中查找工具或方法。未列出的項目一律
   403 `access_denied`.
7. 拒絕。核對每個 `Mcp-Param-*` 標頭是否與工具引數相符 (`-32020`).
8. 檢查範圍 (403 `insufficient_scope`).
9. 記錄閘道跨度，並轉送已驗證的位元組。

如標頭與本文不符，便傳回 HTTP 400 和 JSON-RPC 錯誤，
例如：

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## 使用 `Mcp-Param-Region`

複製非機密引數 `Mcp-Param-{Name}`
伺服器可以要求用戶端將工具引數複製到一個

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` 標頭中。預測地區並非機密，因此 Python 伺服器會為它加上註釋：
`Mcp-Param-Region: north` 然後傳回此屬性結構描述，而用戶端會在每次呼叫時傳送

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

規格規定，註釋值為空、不是 RFC 9110 token，或與其他註釋重複（不區分大小寫），
均屬無效。註釋用於
時同樣 `number`, `object`無效；若用於 `array` 參數或透過
取得的屬性，也同樣無效。用戶端必須從工具清單中移除帶有無效註釋的工具。Python SDK 更進一步，會拒絕註冊該工具。 `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
或 `$ref`取得的屬性。用戶端必須從工具清單中移除帶有無效註釋的工具。
Python SDK 更進一步，會拒絕註冊該工具。

> [!IMPORTANT]
> 代理伺服器、負載平衡器和記錄系統都可能看到標頭值。切勿為
> 密碼、API 金鑰、權杖或個人資料加上註釋。規格指出，伺服器
> <strong>不應</strong> 這樣做。

閘道亦會轉送它不認識的 `Mcp-Param-*` 標頭，正如
規格所要求，但該標頭絕不會改變政策決定。

## 先驗證，再根據本文授權

閘道會執行兩項獨立檢查，並分別以測試涵蓋每項
檢查的失敗情況。

<strong>驗證</strong> 回答「誰正在呼叫？」閘道會驗證
簽署、 `iss`, `aud`及 `exp`。即使權杖包含所有範圍，來自其他簽發者的權杖仍會失敗；
而為其他資源簽發的權杖也會失敗，因為受眾必須是此閘道的 URL。這兩種情況都會傳回 401，
因為受眾必須是此閘道的 URL。這兩種情況都會傳回 401 `invalid_token`.
沒有權杖的請求會收到 401，不帶錯誤代碼，但會附上 `scope` 及
`resource_metadata` ，讓用戶端知道應從何處開始：

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

<strong>授權</strong> 回答「此呼叫者可否執行本文要求的操作？」閘道會
從本文讀取工具名稱， (確認標頭與工具名稱相符後，) 再
查找所需範圍。 `slots:admin` 表示 `slots:book`，因為
伺服器必須考慮範圍階層。缺少範圍時，系統會傳回單一
挑戰，列出該操作所需的所有範圍：

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

投影標頭絕不會授權。如果請求的標頭指明
`get_forecast` 而本文呼叫 `book_slot` ，
便會在執行任何範圍邏輯之前，因標頭檢查而失敗。呼叫者的身分只來自權杖的 `sub`
聲明。閘道會忽略 `clientInfo` ，並且只轉送獲允許清單列出的
標頭，因此像 `X-User: admin` 這樣的標頭永遠不會到達伺服器。

MCP 伺服器會重新驗證相同的權杖並重新檢查範圍，因此即使請求繞過閘道，仍不能執行超出權杖允許範圍的操作。當
伺服器呼叫供應者時，會使用自己的憑證，絕不使用使用者的權杖。
當伺服器呼叫供應者時，會使用自己的憑證，絕不使用使用者的權杖。

## 缺少範圍時逐步提升權限

主機收到 `403 insufficient_scope`時，會：

1. 讀取 `scope` 挑戰中的
2. 範圍。
   要求先前已要求的範圍與挑戰中範圍的聯集。在 Python 中， `union_scopes()` 來自 `mcp.client.auth.utils` 會執行此操作。
3. 執行同意流程。實驗簽發者會呼叫同意回呼，測試可以將其設定為
   同意、拒絕，或只授予部分範圍。
4. 驗證 `iss` 授權回應中的簽發者是否與已記錄的簽發者一致
   然後才兌換授權碼 (RFC 9207).
5. 以新 token 和新的請求 ID，重試一次原始請求。

客戶端對每個伺服器和操作只容許一次提升授權。如果使用者
拒絕，客戶端會引發 `StepUpDeclined`，保留現有 token，並且
不會再就該操作提示使用者。舊 token 已允許的呼叫
會繼續正常運作。如果簽發者只授予部分範圍，重試
會再次失敗，客戶端亦會停止，而不會進入循環。

> [!NOTE]
> 實驗用簽發者沒有瀏覽器重新導向、PKCE、探索或客戶端
> 註冊功能，只會展示同意、聯集、 `iss`和重試邏輯。使用
> 完整授權碼流程請使用 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
> 或真實的身分提供者。

## 在 MCP 跳轉期間傳遞追蹤資訊

主機會在請求的 `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

每一跳都會以相同的追蹤 ID 和新的 span ID 開始子 span：

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

閘道和伺服器 span 是同級 span，因為閘道會原樣轉送
本文，所以 `_meta.traceparent` 仍然指向主機 span。如要讓
閘道成為伺服器的父 span，就必須改寫剛才已
驗證的本文。

在前往提供者的跳轉中，伺服器會在標準 HTTP 標頭中傳送追蹤資訊。它
只會在 `tracestate` 已解析的情況下轉送 `traceparent` ，並且只保留
允許清單中的 baggage key。它會剝除以分號分隔的成員屬性，
因為 key 允許清單並未授權這些屬性。這會移除
`user.email` 作為獨立成員以及作為屬性出現在 `tenant`上的兩種情況。格式錯誤的
`traceparent` 不會令呼叫失敗。伺服器會開始新的追蹤，並按 W3C Trace Context 的要求
`tracestate`將其丟棄。

## 重試遺失回應的請求，而不會造成第二次副作用

在 2026-07-28，損壞的回應串流令進行中的請求遺失。沒有
重播功能。客戶端必須以新的 `Last-Event-ID` 請求 ID 再次傳送請求，因此你的應用程式必須確保重試安全。
測試閘道會轉送一個

呼叫，讓預約完成提交， `book_slot` 然後傳回空的事件串流。客戶端收不到回應，並引發
。接着，它會以新的 JSON-RPC ID，傳送相同的引數，包括相同的
`ResponseLost`。預約儲存區以呼叫者
`operation_key`和操作 key 作為索引，因此會傳回第一筆預約，並以
代替再次預約。配對測試顯示，使用新的 key 會預約兩次；另一項測試則顯示，以不同引數重用 key 會失敗。 `replayed: true`
每次使用者意圖只產生一次操作 key，並在首次
嘗試前產生；該意圖的每次重試都重用此 key。

> [!TIP]
> 每次使用者意圖只產生一次操作 key，並在首次
> 嘗試前產生；該意圖的每次重試都重用此 key。

## 規範性要求與實驗室做法

| 規則 | 級別 | 來源 | 實驗室證據 |
| --- | --- | --- | --- |
| 每個請求都傳送 `Mcp-Method` ，並在 `Mcp-Name` 上傳送 `tools/call`, `resources/read`，以及 `prompts/get` | 必須 | [標準請求標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | 路由測試 |
| 缺少路由標頭或標頭不符時，以 400 拒絕，並 `-32020` | 必須 | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 路由測試 |
| 依賴鏡像標頭的中介層，若標頭缺失或版本較舊，便會拒絕 | 應該 | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 版本測試 |
| 伺服器可以為參數加上註釋；客戶端會鏡像這些註釋，並丟棄註釋無效的工具 | 可以 / 必須 | [工具參數中的自訂標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` 測試 |
| 不要為敏感參數加上註釋 | 不應該 | [工具： `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` 是唯一加上註釋的值 |
| 根據本文驗證標頭值；轉送未識別的 `Mcp-Param-*` 標頭 | 必須 | [自訂標頭的伺服器行為](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` 測試 |
| 驗證 `Origin` 標頭；若無效則以 403 拒絕 | 必須 | [安全性與端點](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin 測試 |
| 驗證 token 的受眾；若 token 無效或已過期，則傳回 401 | 必須 | [Token 處理](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | 身份驗證測試 |
| 不要將客戶端的 token 傳遞給上游 API | 不得 | [安全性考量](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 提供者憑證測試 |
| 以 403 傳回 `insufficient_scope`, `scope`，並 `resource_metadata`在一個 challenge 中列出所有需要的範圍 | 應該 | [執行階段的權限範圍不足錯誤](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | 範圍測試 |
| 考慮範圍階層 | 必須 | [提升授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` 測試 |
| 請求範圍聯集、最多重試幾次，並追蹤嘗試次數 | 應該 | [提升授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | 提升授權測試 |
| 兌換授權碼前，驗證是否存在的 `iss` 是否有效 | 必須 | [授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 測試 |
| 如有提供， `traceparent`, `tracestate`，並 `baggage` 遵循 W3C 格式 | 必須 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | 追蹤測試 |
| 以新的請求 ID，重新發出因串流損壞而中斷的請求 | 必須 | [變更記錄項目 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | 回應遺失測試 |
| 拒絕未知工具、將轉送的標頭加入允許清單、篩選 baggage、使用操作 key | 做法 | 本實驗 | 所有測試組別 |

## 將檢查對應至 Azure API Management (選用)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) 以 Azure API
Management policy 示範相同的檢查，並遵循
[設定 APIM 邊界](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
它使用 `validate-jwt` 進行身份驗證，並以
`preserveContent: true`解析本文、比較 `Mcp-Method`, `Mcp-Name`，以及
`Mcp-Param-Region` 與本文，檢查已驗證 token 中的範圍，並
以 `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` 屬於未經測試的選做項目，並未部署或執行。請先在非正式環境的 API Management 執行個體中測試
> ，再依賴它。Python 和 TypeScript 測試是參考行為。
> Python 和 TypeScript 測試是參考行為。

## 你會注意到的 SDK 差異

- **無效註釋:** Python 會在你註冊工具時引發 `InvalidSignature` 。
  TypeScript 2.4.0 會記錄警告，但仍然註冊工具，因此
  TypeScript 測試會檢查閘道本身的註釋掃描器。
- **路由檢查:** Python 的 `classify_inbound_request()` 會檢查 `Mcp-Name`.
  TypeScript SDK 會在內部處理其存在性和名稱檢查，因此
  `src/gateway.ts` 會自行執行這些檢查。
- **缺少 token 時的 challenge:** 當
  token 缺失時，兩個實驗室閘道都不會傳送錯誤碼，這符合 RFC 6750 第 3.1 節的建議。TypeScript SDK 本身的
  功能 `requireBearerAuth` 會加入 `invalid_token`.
- **拓撲:** Python 會將閘道、伺服器和提供者分別作為三個
  loopback 監聽器執行。TypeScript 只會在 loopback 上執行閘道，並在程序內呼叫
  伺服器和提供者。

## 驗證行為

Python 在 `test_gateway.py`中有 44 項測試，而 TypeScript 在
`test/gateway.test.ts`中有 27 項測試。這些測試無需連線，並使用暫時的 loopback 連接埠。

| 準則 | Python 測試 | TypeScript 測試 |
| --- | --- | --- |
| 沒有 `Mcp-Name` 的有效請求會通過 | `test_tools_list_without_mcp_name_passes` | 「tools/清單不帶 Mcp-Name 仍會通過」 |
| `Mcp-Name` 是 `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | 未移植 |
| 缺少或不匹配的 `Mcp-Method` 會傳回 400，並且 `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | 「缺少 Mcp-Method 時會以 400 和 -32020 拒絕」、「Mcp-Method 與本文不一致時會遭拒」 |
| 缺少或不匹配的 `Mcp-Name` 會遭拒，且不會轉送 | `test_missing_mcp_name_on_tools_call_rejected` | 「Mcp-Name 與本文不一致時會遭拒，且不會轉送」、「沒有 Mcp-Name 的 tools/呼叫會遭拒，且不會轉送」 |
| 會檢查通訊協定版本 | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | 「缺少通訊協定版本時傳回 -32020，較舊版本則傳回 -32022」 |
| 重複的標頭、 `Origin`和 GET 都會遭拒 | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | 「重複的路由標頭會遭拒」 |
| 有效的 `Mcp-Param-Region` 註釋會被鏡像並驗證 | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | 「列出的 schema 帶有 x-mcp-header，而 SDK 客戶端會鏡像它」 |
| 無效註釋會遭拒 | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | 「有效和無效的 x-mcp-header 註釋」 |
| 標頭/本文不匹配或缺少 `Mcp-Param` 標頭時會遭拒 | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | 「Region 標頭與本文不一致時會遭拒，且不會轉送」、「缺少 Region 標頭時會遭拒」 |
| 未識別的 `Mcp-Param` 標頭會被轉送，但不會授予任何權限 | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | 未移植 |
| 身份驗證：token、簽發者、受眾、到期時間、簽章缺失或無效 | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | 「缺少 token 時會以 401 回應，附帶資源中繼資料且沒有錯誤碼」、「即使具備所有範圍，錯誤簽發者的 token 仍會收到 401」、「適用於其他資源的 token 會收到 401」、「已過期的 token 會收到 401」 |
| 授權：範圍與簽發者分開處理 | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | 「缺少範圍時會傳回 403 insufficient_scope ，並附上要請求的範圍」 |
| 投影的標頭和 `clientInfo` 不會授權 | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | 「投影的標頭不會授權：標頭指定一個允許的工具，而本文指定另一個工具」、「身分來自 token，而非 clientInfo 或標頭」 |
| 伺服器會重新檢查範圍 | `test_server_rechecks_scope_when_gateway_bypassed` | 「繞過閘道時，伺服器會重新檢查範圍」 |
| 提升授權：challenge、同意、聯集、重試一次 | `test_step_up_challenge_consent_union_and_single_retry` | 「challenge、同意、範圍聯集，以及重試一次」 |
| 拒絕提升授權會保留現有存取權，且不會進入循環 | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | 「拒絕時會保留現有存取權，且不會進入循環」 |
| 提升授權重試次數有限 | `test_step_up_bounded_when_issuer_grants_subset` | 「簽發者只授予部分範圍時，重試次數會有限制」 |
| RFC 9207 `iss` 會在兌換授權碼前檢查 | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | 「RFC 9207：iss 錯誤或缺失時，會在兌換 token 前停止」 |
| 前往提供者的追蹤 ID 相同，且父子連結正確 | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | 「追蹤 ID 相同、span ID 不同、保留 tracestate、丟棄敏感 baggage」 |
| `tracestate` 已保留，敏感 baggage 已丟棄，使用者 token 未有轉送 | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | 「追蹤 ID 相同、span ID 不同、保留 tracestate、丟棄敏感 baggage」 |
| 格式錯誤的 `traceparent` 會開始新的追蹤 | `test_malformed_traceparent_starts_new_trace_not_rejected` | 「traceparent 格式錯誤時會開始新的追蹤，而不會令呼叫失敗」 |
| 回應遺失：新 ID、相同 key、一次副作用、沒有 `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | 「新的請求 ID、相同操作 key、只建立一筆預約」 |
| 沒有剩餘重試次數時，遺失的回應會引發 `ResponseLost` | `test_fresh_key_retry_would_double_book` | 「重試次數用盡時，遺失的回應會以 ResponseLost 顯示」 |
| 使用全新金鑰會建立兩筆預訂，而重用金鑰但使用新引數則會失敗 | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | 未移植 |
| 符合文件所示的示範輸出 | `test_documented_demo_output` | 不適用 |

## 此實驗不涵蓋的內容

- 真實的身分識別提供者、瀏覽器重新導向、PKCE、授權伺服器
  探索、用戶端註冊及重新整理權杖。
- OpenTelemetry SDK 和 exporter。此實驗會在記憶體中記錄 spans，讓測試
  可以對它們進行斷言。
- 閘道的回應快取。檢查每個結果的 `cacheScope` 在
  共用的中介快取之前。
- Tasks 擴充功能、速率限制及正式環境的金鑰管理。

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`，以及
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (拒絕無效的 `x-mcp-header` 在註冊時) 並
  `src/mcp/client/auth/utils.py` (`union_scopes` 及
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) 以及
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- 此實驗的模式遵循 `02-Security/samples/cimd-dcr-auth` 此
  存放庫中的模式，而不會修改它。
- [可串流 HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  及 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)，以及
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

返回 [進階主題課程](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->