# 閘道政策：授權閘道實際轉送的請求

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

許多 MCP 部署會在伺服器前面放置閘道。閘道會路由
流量限制及授權流量，通常不會剖析 JSON。自
2026-07-28 起，HTTP 用戶端會將 JSON-RPC 方法、工具或資源名稱
以及選定的工具引數複製到 HTTP 標頭，讓閘道可以
以低成本完成這些工作。這些標頭是用戶端提出的聲明，而非事實。在這個實驗中，
你會建立一個閘道，驗證標頭與本文相符、驗證
權杖，然後根據權杖和它轉送的本文進行授權，絕不會單靠
標頭授權。

想像辦公大樓的接待處。你的訪客貼紙寫着「3 樓，
與 Sam 開會。」保安會核對貼紙與訪客登記簿中的預約是否相符，
檢查你的身份證，並根據預約和身份證作出決定。
貼紙與預約資料不符，就會要你返回接待處；單憑
貼紙永遠不能打開任何門。

## 學習目標

- 核對 `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`，以及 `Mcp-Param-*`
  是否與 JSON-RPC 本文相符；如不符，便以 HTTP 400 拒絕，並 `-32020`.
- 為非機密工具引數加上 `x-mcp-header`註解，並識別規格禁止的
  註解。
- 將身份驗證 (簽署、簽發者、受眾、到期時間) 與
  授權 (範圍)分開處理，並證明投影標頭永遠不會授予存取權。
- 傳回 `403 insufficient_scope` 挑戰，然後執行有界限的逐步提升，
  要求所需範圍的聯集，並處理使用者拒絕的情況。
- 將 W3C `traceparent`, `tracestate`追蹤上下文，以及 `baggage` 跨越 MCP 跳點傳送至
  下游提供者，並在途中移除敏感資料。
- 如果寫入的回應遺失，使用新的請求 ID 和相同的
  操作索引鍵重試，確保寫入只會執行一次。

## 先備條件

完成 [受 OAuth 保護的 MCP greeting](../mcp-oauth2-demo/README.md),
[路由 MCP 工具請求](../mcp-routing/README.md)，以及
[無狀態請求和明確控制代碼](../../03-GettingStarted/17-stateless-core/README.md).
中的 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
介紹了本實驗將沿用的標頭及 RFC 9207 檢查。

| 語言 | 執行環境 | 固定版本的 SDK | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` 和 `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解決方案](solution/typescript/README.md) |

你不需要雲端訂閱、真正的身份提供者或正式環境憑證。所有內容都會在
上執行， `127.0.0.1` 並使用本機簽發者；其簽署
金鑰刻意設為公開，因此切勿重複使用。本課程最後的 Azure API Management 政策
是選做項目，未經測試。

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
| 閘道 | `gateway.py` | `src/gateway.ts` | 驗證、驗證身份、授權、記錄追蹤跨度，並轉送它所檢查的原始位元組。 |
| MCP 伺服器 | `server.py` | `src/server.ts` | 提供 `get_forecast(region)` 和 `book_slot(operation_key, region, slot)`，重新檢查範圍，並呼叫提供者。 |
| 主機用戶端 | `client.py` | `src/client.ts` | 複製標頭、逐步提升範圍、傳播追蹤上下文，並安全地重試遺失的回應。 |
| 實驗簽發者 | `tokens.py` | `src/tokens.ts` | 簽發及驗證 HS256 權杖，並執行模擬同意和代碼交換。 |

## 執行實驗

在 [`solution/python`](solution/python/README.md)中安裝固定版本的 SDK，並
執行主機用戶端。它會在可用的迴環連接埠上啟動提供者、MCP 伺服器和閘道。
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

| 輸出 | 顯示內容 |
| --- | --- |
| `tools/list` | 兩個工具都沒有被排除，因此兩者的 `x-mcp-header` 註解都有效。 |
| `same_trace` | 伺服器的追蹤跨度與主機共用追蹤 ID。 |
| `provider hop` | 主機傳送了 `tenant=contoso,user.email=alice@example.com`。只有列入允許清單的 `tenant` 成員到達提供者。 |
| `step-up consent` | 權杖包含 `forecast:read`。 `book_slot` 挑戰要求 `slots:book`，而用戶端要求了兩者的聯集。 |
| `book_slot` | 預約完成提交後，閘道丟棄了第一個回應。重試使用新的請求 ID 和相同的操作索引鍵，因此儲存區重播了預約，而不是建立第二筆預約。 |

TypeScript 解決方案只有測試。在
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## 中核對路由標頭與本文

Streamable HTTP 用戶端會在每個 POST 請求中傳送以下標頭。閘道可以
不用剖析 JSON 就讀取這些標頭，因此必須先證明它們屬實。

| 標頭 | 本文來源 | 必須出現在 |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | 每個請求 |
| `Mcp-Method` | `method` | 每個請求 |
| `Mcp-Name` | `params.name` | `tools/call` 和 `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

沒有指明任何內容的方法，例如 `tools/list` 或 `server/discover`，就沒有
`Mcp-Name`，而閘道會接受它：

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

從有效請求開始，只修改一項內容，閘道便會在轉送任何內容之前拒絕該請求
。以下是相同的負面測試案例，
[2.x 安全性範例](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
會將它們傳送至伺服器：

| 對有效請求作出的修改 | 結果 | Python 測試 |
| --- | --- | --- |
| 移除 `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| 傳送 `Mcp-Method: tools/list` 並附上 `tools/call` 本文 | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| 傳送 `tools/call` 但不附上 `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| 傳送 `resources/read` 並附上 `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| 移除 `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| 傳送 `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` 並附上 `data.supported` | `test_older_protocol_version_rejected_400_32022` |

上述有效的 `tools/list` 請求沒有 `Mcp-Name`，因此
`test_tools_list_without_mcp_name_passes`.

對於 `resources/read`, `Mcp-Name` 會攜帶 URI，例如
`Mcp-Name: forecast://regions`。無法以純 ASCII 傳送的值會使用
這個 `=?base64?...?=` 哨兵值，而閘道會在比較前將其解碼。

閘道會按固定次序執行檢查，而每次檢查失敗都會停止
請求，避免轉送任何內容：

1. 拒絕瀏覽器請求 `Origin` (403)、非 JSON 本文 (415)或超過
   64 KB 的本文 (413).
2. 驗證 bearer 權杖 (401).
3. 剖析一個 JSON-RPC 請求 (`-32700` 或 `-32600`).
4. 拒絕重複的路由標頭、缺少的 `MCP-Protocol-Version`
   (`-32020`)，或閘道不支援的版本 (`-32022`).
5. 核對 `Mcp-Method` 和 `Mcp-Name` 是否與本文相符 (`-32020`).
6. 根據閘道政策查找工具或方法。未有列出的項目一律會被
   403 `access_denied`.
7. 檢查每個 `Mcp-Param-*` 標頭是否與工具引數相符 (`-32020`).
8. 檢查範圍 (403 `insufficient_scope`).
9. 記錄閘道追蹤跨度，並轉送已驗證的位元組。

標頭與本文不符時，會傳回 HTTP 400 和 JSON-RPC 錯誤，
例如：

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## 使用 `Mcp-Param-Region`

複製非機密引數 `Mcp-Param-{Name}`
伺服器可以要求用戶端將工具引數複製到

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` 標頭中。預報地區並非機密資料，因此 Python 伺服器會為它加上註解：
`Mcp-Param-Region: north` 然後傳回這個屬性結構描述，而用戶端會在每次呼叫中傳送

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

規格規定，註解值為空、不是 RFC 9110 權杖，或與另一個註解
不區分大小寫地重複時，該註解便屬無效。註解用於
某個 `number`, `object`或 `array` 參數，或用於透過
存取的屬性 `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
或 `$ref`時，也屬無效。用戶端必須將帶有無效註解的工具從工具清單中移除。
Python SDK 更進一步，會拒絕註冊該工具。

> [!IMPORTANT]
> 代理伺服器、負載平衡器和記錄檔都可能看到標頭值。切勿為
> 密碼、API 金鑰、權杖或個人資料加上註解。規格指出伺服器
> <strong>不應</strong> 這樣做。

閘道亦會轉送它不認識的 `Mcp-Param-*` 標頭，正如
規格要求一樣，但該標頭永遠不會影響政策決定。

## 先驗證身份，再根據本文授權

閘道會執行兩項獨立檢查，而測試會分別涵蓋每項檢查
本身的失敗情況。

<strong>身份驗證</strong> 回答「誰在呼叫？」閘道會驗證
簽署、 `iss`, `aud`和 `exp`。即使權杖包含所有範圍，來自其他簽發者的權杖仍會失敗；
而簽發予其他資源的權杖也會失敗，因為受眾必須是這個閘道的 URL。
兩種情況都會收到 401 `invalid_token`.
沒有權杖的請求會收到 401，但不會有錯誤代碼，並附上 `scope` 和
`resource_metadata` ，讓用戶端知道從哪裏開始：

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

<strong>授權</strong> 回答「這個呼叫者可以執行本文要求的操作嗎？」閘道會
從本文讀取工具名稱， (並在確認標頭與其相符後) 再
查找所需範圍。 `slots:admin` 代表 `slots:book`，因為
伺服器必須考慮範圍階層。缺少範圍時，會傳回單一
挑戰，列出該操作所需的所有範圍：

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

投影標頭永遠不會授予授權。當請求標頭指出
`get_forecast` 但本文呼叫 `book_slot` 時，便會在執行任何
範圍邏輯之前因標頭檢查失敗。呼叫者的身份只會來自權杖中的 `sub`
聲明。閘道會忽略 `clientInfo` ，並只轉送允許清單中的
標頭，因此像 `X-User: admin` 這樣的標頭永遠不會到達伺服器。

MCP 伺服器會重新驗證相同的權杖並重新檢查範圍，因此即使請求
繞過閘道，也不能執行超出權杖允許範圍的操作。伺服器呼叫提供者時，
會使用自己的憑證，絕不會使用使用者的權杖。

## 缺少範圍時逐步提升權限

主機收到 `403 insufficient_scope`時，會：

1. 讀取 `scope` 挑戰中的內容。
2. 要求先前要求的範圍與挑戰所列範圍的聯集。Python 中的
   會從 `union_scopes()` 讀取 `mcp.client.auth.utils` 並完成這項工作。
3. 執行同意流程。實驗簽發者會呼叫同意回呼，測試可以設定它
   為同意、拒絕，或只授予部分範圍。
4. 驗證 `iss` 授權回應中的發行者是否與記錄的發行者一致
   才兌換授權碼 (RFC 9207).
5. 使用新 token 和新的 request ID，將原始請求重試一次。

用戶每個伺服器和操作最多只能進行一次升級授權。如果用戶
拒絕，客戶端會引發 `StepUpDeclined`，保留現有 token，並且
不會再就該操作提示用戶。舊 token 已允許的呼叫仍會繼續運作。如果發行者只授予部分範圍，重試
會再次失敗，客戶端亦會停止，而不是繼續循環。
用戶每個伺服器和操作最多只能進行一次升級授權。如果用戶

> [!NOTE]
> 實驗室發行者不支援瀏覽器重新導向、PKCE、探索或客戶端
> 註冊。它只展示同意、聯集 `iss`和重試邏輯。請使用
> 完整授權碼流程可使用 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
> 或真正的身份提供者。

## 跨越 MCP 跳轉傳遞追蹤

主機會在請求的 `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

每個跳轉都會以相同的追蹤 ID 和新的 span ID 開始一個子 span：

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

gateway 和 server 的 spans 是同級，因為 gateway 會原樣轉送
本文，因此 `_meta.traceparent` 仍指向主機 span。若要讓
gateway 成為 server 的父項，它就必須改寫剛才已
驗證的本文。

在 provider 跳轉中，server 會透過標準 HTTP 標頭傳送追蹤資料。它
只會在 `tracestate` 已解析時轉送 `traceparent` ，並且只保留
允許清單中的 baggage keys。它會移除以分號分隔的成員屬性
，因為 key 允許清單並未授權這些屬性。這會移除
`user.email` 作為獨立成員，以及作為 `tenant`的屬性的情況。格式錯誤的
`traceparent` 不會令呼叫失敗。Server 會開始新的追蹤，並按 W3C Trace Context 的要求移除
`tracestate`。

## 回應遺失時重試，避免產生第二次副作用

在 2026-07-28，損壞的回應串流令進行中的請求遺失。沒有
重播。客戶端必須使用新的 `Last-Event-ID` request ID 再次傳送請求，因此你的應用程式必須確保重試安全。
測試 gateway 會轉送一個

呼叫，讓預訂完成，然後 `book_slot` 傳回空的事件串流。客戶端看不到回應，並引發
。之後，它會使用相同的參數（包括相同的
`ResponseLost`），但以新的 JSON-RPC ID 傳送相同請求。預訂儲存區以呼叫者
`operation_key`和操作 key 作為索引，因此會傳回第一次的預訂，並使用
而不是再次預訂。相符的測試顯示，使用新的 key 會預訂兩次；另一個測試則顯示，使用相同 key 配上不同參數會失敗。 `replayed: true`
每次用戶意圖只產生一次操作 key，並在第一次
嘗試前產生；該意圖的每次重試都重用此 key。

> [!TIP]
> 每次用戶意圖只產生一次操作 key，並在第一次
> 嘗試前產生；該意圖的每次重試都重用此 key。

## 規範要求與實驗室實作

| 規則 | 級別 | 來源 | 實驗室證據 |
| --- | --- | --- | --- |
| 每個請求都傳送 `Mcp-Method` ，並在 `Mcp-Name` 上傳送 `tools/call`, `resources/read`，以及 `prompts/get` | 必須 | [標準請求標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | 路由測試 |
| 若缺少路由標頭或標頭不符，則以 400 拒絕，並 `-32020` | 必須 | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 路由測試 |
| 依賴鏡像標頭的中介層，若版本缺失或較舊，應予以拒絕 | 應該 | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 版本測試 |
| 伺服器可以為參數加上註解；客戶端會鏡像這些註解，並捨棄註解無效的工具 | 可以 / 必須 | [工具參數中的自訂標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` 測試 |
| 不要為敏感參數加上註解 | 不應該 | [工具： `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` 是唯一加上註解的值 |
| 根據本文驗證標頭值；轉送未識別的 `Mcp-Param-*` 標頭 | 必須 | [自訂標頭的伺服器行為](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` 測試 |
| 驗證 `Origin` 標頭，無效時以 403 拒絕 | 必須 | [安全性與端點](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin 測試 |
| 驗證 token 的 audience；token 無效或已過期時傳回 401 | 必須 | [Token 處理](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | 驗證測試 |
| 不要將客戶端的 token 傳遞至上游 API | 不得 | [安全性考量](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Provider 憑證測試 |
| 傳回 403，並附上 `insufficient_scope`, `scope`和 `resource_metadata`，在同一個 challenge 中列出所有所需範圍 | 應該 | [執行階段的範圍不足錯誤](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | 範圍測試 |
| 考慮範圍階層 | 必須 | [升級授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` 測試 |
| 請求範圍的聯集，最多重試數次，並追蹤嘗試次數 | 應該 | [升級授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | 升級授權測試 |
| 驗證是否存在的 `iss` 再兌換授權碼 | 必須 | [授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 測試 |
| 如有提供， `traceparent`, `tracestate`和 `baggage` 須符合 W3C 格式 | 必須 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | 追蹤測試 |
| 使用新的 request ID，從已損壞的串流重新發出請求 | 必須 | [變更記錄項目 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | 回應遺失測試 |
| 拒絕未知工具、將轉送標頭列入允許清單、篩選 baggage、使用操作 key | 實作方式 | 本實驗室 | 所有測試組別 |

## 將檢查項目對應至 Azure API Management (可選)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) 以 Azure API Management policy 示範相同的檢查項目，遵循
設定 APIM 邊界
[的設定](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
它使用 `validate-jwt` 進行驗證，使用
`preserveContent: true`剖析本文，比較 `Mcp-Method`, `Mcp-Name`，以及
`Mcp-Param-Region` 和本文，從已驗證的 token 檢查範圍，並
使用 `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` 轉送請求。這是未經測試的選修內容，並未部署或執行。請先在非生產環境的 API Management 執行個體中測試
> ，再依賴它。Python 和 TypeScript 測試才是參考行為。
> 轉送請求。這是未經測試的選修內容，並未部署或執行。請先在非生產環境的 API Management 執行個體中測試

## 你會留意到的 SDK 差異

- **註解無效:** Python 會在你註冊工具時引發 `InvalidSignature` 。TypeScript 2.4.0 會記錄警告，但仍會註冊，因此
  TypeScript 測試會檢查 gateway 自己的註解掃描器。
  TypeScript 測試會檢查 gateway 自己的註解掃描器。
- **路由檢查:** Python 的 `classify_inbound_request()` 會進行檢查。 `Mcp-Name`.
  TypeScript SDK 會在內部檢查是否存在及名稱，因此
  `src/gateway.ts` 會自行執行這些檢查。
- **缺少 token 的 challenge:** 兩個實驗室 gateway 在
  token 缺失時都不會傳送錯誤代碼，這符合 RFC 6750 第 3.1 節的建議。TypeScript SDK 自身的
  檢查 `requireBearerAuth` 會加入 `invalid_token`.
- **拓撲:** Python 會以三個 loopback listener 執行 gateway、server 和 provider。TypeScript 只會在 loopback 上執行 gateway，並在同一個程序內呼叫
  server 和 provider。
  server 和 provider。

## 驗證行為

Python 在 `test_gateway.py`中有 44 個測試；TypeScript 在
`test/gateway.test.ts`中有 27 個測試。這些測試均離線執行，並使用臨時的 loopback 埠。

| 準則 | Python 測試 | TypeScript 測試 |
| --- | --- | --- |
| 有效請求中沒有 `Mcp-Name` 會通過 | `test_tools_list_without_mcp_name_passes` | 「tools/list without Mcp-Name passes」 |
| `Mcp-Name` 是 `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | 未移植 |
| 缺少或不符的 `Mcp-Method` 會得到 400，而且 `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | 「missing Mcp-Method is rejected with 400 and -32020」、「Mcp-Method that disagrees with the body is rejected」 |
| 缺少或不符的 `Mcp-Name` 會遭拒絕，且不會被轉送 | `test_missing_mcp_name_on_tools_call_rejected` | 「Mcp-Name that disagrees with the body is rejected and not forwarded」、「a tools/call without Mcp-Name is rejected and not forwarded」 |
| 會檢查通訊協定版本 | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | 「missing protocol version is -32020 and an older one is -32022」 |
| 重複標頭、 `Origin`和 GET 均會遭拒絕 | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | 「a repeated routing header is rejected」 |
| 有效的 `Mcp-Param-Region` 註解會被鏡像並驗證 | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | 「the listed schema carries x-mcp-header and the SDK client mirrors it」 |
| 無效註解會遭拒絕 | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | 「valid and invalid x-mcp-header annotations」 |
| 標頭/與本文不符，或缺少 `Mcp-Param` 標頭時會遭拒絕 | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | 「a Region header that disagrees with the body is rejected and not forwarded」、「a missing Region header is rejected」 |
| 未識別的 `Mcp-Param` 標頭會被轉送，但不會授予任何權限 | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | 未移植 |
| 驗證：缺少 token、發行者、audience、到期時間或簽章 | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | 「a missing token gets 401 with resource metadata and no error code」、「a token from the wrong issuer gets 401 even with every scope」、「a token for another resource gets 401」、「an expired token gets 401」 |
| 授權：範圍與發行者分開處理 | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | 「a missing scope gets 403 insufficient_scope 並附上要求提供的範圍」 |
| 投影的標頭和 `clientInfo` 不會授權 | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | 「projected headers don't authorize: headers name an allowed tool, the body names another」、「identity comes from the token, not clientInfo or a header」 |
| Server 會重新檢查範圍 | `test_server_rechecks_scope_when_gateway_bypassed` | 「the server re-checks scopes when the gateway is bypassed」 |
| 升級授權：challenge、同意、聯集、重試一次 | `test_step_up_challenge_consent_union_and_single_retry` | 「challenge, consent, union of scopes, and one retry」 |
| 拒絕升級授權會保留現有存取權，且不會循環 | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | 「a refusal keeps existing access and doesn't loop」 |
| 升級授權的重試次數有限 | `test_step_up_bounded_when_issuer_grants_subset` | 「retries are bounded when the issuer grants only a subset」 |
| RFC 9207 `iss` 會在兌換授權碼前檢查 | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | 「RFC 9207: a wrong or missing iss stops before the token exchange」 |
| 傳送至 provider 時使用相同的追蹤 ID，並設定正確的父項連結 | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | 「same trace ID, new span IDs, tracestate kept, sensitive baggage dropped」 |
| `tracestate` 會保留，敏感的 baggage 會移除，亦不會轉送用戶 token | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | 「same trace ID, new span IDs, tracestate kept, sensitive baggage dropped」 |
| 格式錯誤的 `traceparent` 會開始新的追蹤 | `test_malformed_traceparent_starts_new_trace_not_rejected` | 「a malformed traceparent starts a new trace instead of failing the call」 |
| 回應遺失時：新 ID、相同 key、一次副作用，沒有 `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | 「new request ID, same operation key, one booking」 |
| 重試次數用盡後，遺失回應會引發 `ResponseLost` | `test_fresh_key_retry_would_double_book` | 「重試次數用盡後，遺失回應會以 ResponseLost 呈現」 |
| 使用新鍵會預訂兩次，而重用鍵但提供新引數則會失敗 | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | 未移植 |
| 與文件所示的示範輸出一致 | `test_documented_demo_output` | 不適用 |

## 此實驗不涵蓋的內容

- 真實的身分識別提供者、瀏覽器重新導向、PKCE、授權伺服器
  探索、用戶端註冊及重新整理權杖。
- OpenTelemetry SDK 和匯出器。此實驗會將 spans 記錄在記憶體中，讓測試
  可以對它們作出斷言。
- 閘道上的回應快取。請檢查每個結果的 `cacheScope` ，並確保
  共享中介快取該結果之前已完成檢查。
- Tasks 擴充功能、速率限制及正式環境的金鑰管理。

## 來源依據

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`，以及
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (會拒絕無效的 `x-mcp-header` （於註冊時）) ，並
  `src/mcp/client/auth/utils.py` (`union_scopes` 以及
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) 及
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- 此實驗的模式遵循 `02-Security/samples/cimd-dcr-auth` 在這個
  程式碼庫中，且不作任何修改。
- [可串流 HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  以及 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)及
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

返回 [進階主題課程](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->