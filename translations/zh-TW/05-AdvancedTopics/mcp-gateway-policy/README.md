# 閘道政策：授權閘道實際轉送的請求

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

許多 MCP 部署會在伺服器前方放置閘道。閘道會路由、
限制流量速率並授權流量，通常不會剖析 JSON。自
2026-07-28 起，HTTP 用戶端會將 JSON-RPC 方法、工具或資源名稱，
以及選定的工具引數複製到 HTTP 標頭，讓閘道能以低成本執行這些操作。
這些標頭是用戶端提出的聲明，不是事實。在這個實驗中，
你會建置一個閘道，確認標頭與本文相符、驗證
權杖，接著根據權杖與它所轉送的本文進行授權，絕不只依據
標頭。

想像辦公大樓的接待櫃台。訪客貼紙上寫著「3 樓，
與 Sam 開會。」警衛會確認貼紙與訪客紀錄中的預約相符、
檢查你的身分證，並根據預約和身分證做出判斷。貼紙若與預約不符，
就得回到接待處重新確認；單憑貼紙絕不會讓你進入任何房間。
—

## 學習目標

- 檢查 `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`，以及 `Mcp-Param-*`
  是否與 JSON-RPC 本文相符；若不符，則以 HTTP 400 拒絕，並 `-32020`.
- 使用 `x-mcp-header`標註非機密的工具引數，並辨識規格禁止的
  標註方式。
- 將驗證 (簽章、簽發者、受眾、到期時間) 與
  授權 (範圍)分開處理，並證明投影的標頭絕不會授予存取權。
- 傳回 `403 insufficient_scope` 挑戰，接著執行有界限的升級流程，
  要求範圍的聯集，並處理使用者拒絕的情況。
- 傳遞 W3C `traceparent`, `tracestate`，以及 `baggage` 跨越 MCP 節點，送往
  下游提供者，並在途中移除敏感資訊。
- 若寫入操作的回應遺失，使用新的請求 ID 和相同的
  操作金鑰重試，確保寫入只執行一次。

## 先備知識

完成 [受 OAuth 保護的 MCP 問候範例](../mcp-oauth2-demo/README.md),
[路由 MCP 工具請求](../mcp-routing/README.md)，以及
[無狀態請求與明確控制代碼](../../03-GettingStarted/17-stateless-core/README.md).
此 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
介紹了本實驗延伸使用的標頭與 RFC 9207 檢查。

| 語言 | 執行環境 | 固定版本的 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` 以及 `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解決方案](solution/typescript/README.md) |

你不需要雲端訂閱、真正的身分識別提供者或正式環境的
憑證。所有內容都會在 `127.0.0.1` 上執行，使用本機簽發者；其簽章
金鑰刻意設為公開，因此絕不可重複使用。本課程最後的 Azure API Management 政策
是選修內容，未經測試。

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
| 閘道 | `gateway.py` | `src/gateway.ts` | 驗證、驗證身分、授權、記錄追蹤區段，並轉送它所檢查的確切位元組。 |
| MCP 伺服器 | `server.py` | `src/server.ts` | 公開 `get_forecast(region)` 和 `book_slot(operation_key, region, slot)`、重新檢查範圍，並呼叫提供者。 |
| 主機用戶端 | `client.py` | `src/client.ts` | 鏡像標頭、升級範圍、傳遞追蹤脈絡，並安全地重試遺失的回應。 |
| 實驗簽發者 | `tokens.py` | `src/tokens.ts` | 簽發及驗證 HS256 權杖，並執行模擬同意與代碼交換。 |

## 執行實驗

在 [`solution/python`](solution/python/README.md)中安裝固定版本的 SDK，並
執行主機用戶端。它會在可用的迴路介面埠上啟動提供者、MCP 伺服器和閘道。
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
| `tools/list` | 兩個工具都未被排除，因此兩者的 `x-mcp-header` 標註皆有效。 |
| `same_trace` | 伺服器的追蹤區段與主機共用追蹤 ID。 |
| `provider hop` | 主機傳送了 `tenant=contoso,user.email=alice@example.com`。只有允許清單中的 `tenant` 成員到達提供者。 |
| `step-up consent` | 權杖具有 `forecast:read`。 `book_slot` 挑戰要求 `slots:book`，而用戶端要求兩者的聯集。 |
| `book_slot` | 預約提交後，閘道丟棄了第一個回應。重試使用新的請求 ID 和相同的操作金鑰，因此儲存區重播了該預約，而不是建立第二筆。 |

TypeScript 解決方案只有測試。從
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## 比對路由標頭與本文

Streamable HTTP 用戶端會在每個 POST 上傳送這些標頭。閘道可以
不剖析 JSON 就讀取這些標頭，因此必須先確認它們屬實。

| 標頭 | 本文來源 | 適用於 |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | 每個請求 |
| `Mcp-Method` | `method` | 每個請求 |
| `Mcp-Name` | `params.name` | `tools/call` 以及 `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

不指向任何內容的方法，例如 `tools/list` 或 `server/discover`，不會有
`Mcp-Name`，因此閘道會接受它：

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

從有效請求開始，只改動一項內容，閘道就會在轉送任何內容之前拒絕請求。
這些與
[2.x 安全性範例](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
傳送給其伺服器的負向測試案例相同：

| 對有效請求所做的變更 | 結果 | Python 測試 |
| --- | --- | --- |
| 移除 `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| 傳送 `Mcp-Method: tools/list` 並帶有 `tools/call` 本文 | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| 傳送 `tools/call` 但不帶 `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| 傳送 `resources/read` 並帶有 `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| 移除 `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| 傳送 `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` 並帶有 `data.supported` | `test_older_protocol_version_rejected_400_32022` |

上方的有效 `tools/list` 請求未帶有 `Mcp-Name`，因此
`test_tools_list_without_mcp_name_passes`.

對於 `resources/read`, `Mcp-Name` 會攜帶 URI，例如
`Mcp-Name: forecast://regions`。無法以純 ASCII 傳遞的值會使用
這個 `=?base64?...?=` 哨兵值；閘道會先解碼，再進行比對。

閘道會依固定順序執行檢查，每個失敗都會在轉送任何內容前中止
請求：

1. 拒絕瀏覽器 `Origin` (403)、非 JSON 本文 (415)或超過
   64 KB 的本文 (413).
2. 驗證持有人權杖 (401).
3. 剖析一個 JSON-RPC 請求 (`-32700` 或 `-32600`).
4. 拒絕重複的路由標頭、缺少 `MCP-Protocol-Version`
   (`-32020`)或閘道不支援的版本 (`-32022`).
5. 檢查 `Mcp-Method` 和 `Mcp-Name` 是否與本文相符 (`-32020`).
6. 依據閘道政策查找工具或方法。未列出的項目一律拒絕
   403 `access_denied`.
7. 檢查每個 `Mcp-Param-*` 標頭是否與工具引數相符 (`-32020`).
8. 檢查範圍 (403 `insufficient_scope`).
9. 記錄閘道追蹤區段，並轉送已驗證的位元組。

若標頭與本文不符，則傳回 HTTP 400 和 JSON-RPC 錯誤，
例如：

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## 使用 `Mcp-Param-Region`

鏡像非機密引數 `Mcp-Param-{Name}`
伺服器可以要求用戶端將工具引數複製到

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` 標頭。預報地區並非機密，因此 Python 伺服器會將它標註：
`Mcp-Param-Region: north` 接著傳回這個屬性結構描述，而用戶端會在每次呼叫時傳送

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

規格規定，若標註值為空、不是 RFC 9110 權杖，或與其他標註重複（不區分大小寫），
則該標註無效。若標註用於
，也會無效 `number`, `object`或 `array` 參數，或是位於某個屬性
之下，且經由 `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
或 `$ref`抵達。用戶端必須從工具清單中移除具有無效標註的工具。
Python SDK 更進一步，會拒絕註冊此工具。

> [!IMPORTANT]
> 代理伺服器、負載平衡器和記錄檔都可能看見標頭值。絕不可標註
> 密碼、API 金鑰、權杖或個人資料。規格指出伺服器
> <strong>不應</strong> 這麼做。

閘道也會轉送它不認識的 `Mcp-Param-*` 標頭，如同
規格要求的做法；但此標頭絕不會改變政策判斷。

## 先驗證身分，再根據本文授權

閘道會執行兩項分開的檢查，並針對每一項失敗情況各自
進行測試。

<strong>驗證</strong> 身分回答「呼叫者是誰？」閘道會驗證
簽章、 `iss`, `aud`以及 `exp`。即使權杖包含所有範圍，若來自其他簽發者仍會失敗；
若權杖是為其他資源簽發，也會失敗，因為受眾必須是此閘道的 URL。
兩種情況都會收到 401 `invalid_token`.
沒有權杖的請求會收到 401，不帶錯誤代碼，並附上 `scope` 和
`resource_metadata` 讓用戶端知道應從何處開始：

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

<strong>授權</strong> 回答「此呼叫者可以執行本文要求的操作嗎？」閘道會
從本文讀取工具名稱， (並先確認標頭與之相符) ，再
查找所需的範圍。 `slots:admin` 代表 `slots:book`，因為
伺服器必須考量範圍階層。若缺少範圍，會傳回單一
挑戰，列出操作所需的所有範圍：

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

投影的標頭絕不會授權。若請求的標頭指定
`get_forecast` 但本文呼叫 `book_slot` ，則會在執行任何範圍
邏輯之前因標頭檢查失敗。呼叫者的身分只來自權杖的 `sub`
聲明。閘道會忽略 `clientInfo` ，並只轉送允許清單中的
標頭，因此像 `X-User: admin` 這樣的標頭絕不會抵達伺服器。

MCP 伺服器會重新驗證相同的權杖並再次檢查範圍，因此即使請求
繞過閘道，仍無法執行超出權杖允許範圍的操作。伺服器呼叫
提供者時，會使用自己的憑證，絕不使用使用者的權杖。

## 缺少範圍時升級權限

主機收到 `403 insufficient_scope`時，會：

1. 讀取 `scope` 挑戰中的範圍。
2. 要求先前要求的範圍與挑戰中範圍的聯集。Python 中，
   來自 `union_scopes()` 的 `mcp.client.auth.utils` 會執行這項操作。
3. 執行同意流程。實驗簽發者會呼叫同意回呼，測試可將其設為核准、拒絕，或只授予部分範圍。
   測試可將其設為核准、拒絕，或只授予部分範圍。
4. 驗證 `iss` 授權回應中的發行者是否與記錄的發行者相符
   再兌換授權碼之前 (RFC 9207).
5. 使用新權杖和新的請求 ID，將原始請求重試一次。

用戶
拒絕 `StepUpDeclined`，用戶端會引發
不會再次針對該操作提示用戶。舊權杖已允許的呼叫
仍會繼續運作。如果發行者只授予部分範圍，重試
會再次失敗，而用戶端會停止，不會進入迴圈。

> [!NOTE]
> 實驗室發行者沒有瀏覽器重新導向、PKCE、探索或用戶端
> 註冊功能。它只展示同意、聯集、 `iss`以及重試邏輯。若要完整的授權碼流程，請使用
> 此 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
> 或真實的身分識別提供者。

## 讓追蹤資訊跨越 MCP 跳轉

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

閘道和伺服器 span 是同層級，因為閘道會原封不動地轉送
本文，因此 `_meta.traceparent` 仍指向主機 span。若要讓
閘道成為伺服器的父 span，就必須重寫它剛
驗證過的本文。

在連往提供者的跳轉中，伺服器會透過標準 HTTP 標頭傳送追蹤資訊。它
只會轉送 `tracestate` 在 `traceparent` 剖析後的項目，且只保留
允許清單中的 baggage 索引鍵。它會移除以分號分隔的成員屬性，
因為索引鍵允許清單並未授權這些屬性。這會移除
`user.email` 做為個別成員以及作為屬性時的兩種情況，包含在 `tenant`上的情況。格式錯誤的
`traceparent` 不會讓呼叫失敗。伺服器會開始新的追蹤，並移除
`tracestate`，這是 W3C Trace Context 的要求。

## 回應遺失時重試，但避免產生第二次副作用

在 2026-07-28，損毀的回應串流遺失了進行中的請求。沒有
可供 `Last-Event-ID` 重播的機制。用戶端必須使用新的
請求 ID 重新傳送請求，因此您的應用程式必須確保重試安全。

測試閘道會轉送一個 `book_slot` 呼叫，讓預訂完成提交，
接著傳回空的事件串流。用戶端看不到回應，並引發
`ResponseLost`。接著它會在新的 JSON-RPC ID 下，以相同的參數（包含相同的
`operation_key`）再次傳送請求。預訂儲存區以呼叫者
和操作索引鍵為索引，因此會傳回第一次建立的預訂，並以 `replayed: true`
取代再次建立預訂。相符的測試顯示，使用新的索引鍵會建立兩筆預訂，
另一項測試則顯示，使用相同索引鍵但不同參數會失敗。

> [!TIP]
> 每個用戶意圖只產生一次操作索引鍵，並在第一次
> 嘗試前產生，之後該意圖的每次重試都重複使用此索引鍵。

## 規範要求與實驗室實作

| 規則 | 等級 | 來源 | 實驗室佐證 |
| --- | --- | --- | --- |
| 每個請求都傳送 `Mcp-Method` ，並在 `Mcp-Name` 上傳送 `tools/call`, `resources/read`，以及 `prompts/get` | 必要 | [標準請求標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | 路由測試 |
| 若路由標頭遺漏或不相符，則以 400 拒絕，並 `-32020` | 必須 | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 路由測試 |
| 依賴鏡像標頭的中介者會拒絕缺少版本或版本較舊的情況 | 應該 | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 版本測試 |
| 伺服器可以為參數加上註記；用戶端會鏡像這些註記，並移除註記無效的工具 | 可以 / 必須 | [工具參數中的自訂標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` 測試 |
| 不要為敏感參數加上註記 | 不應 | [工具： `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` 是唯一加上註記的值 |
| 根據本文驗證標頭值；轉送未識別的 `Mcp-Param-*` 標頭 | 必須 | [自訂標頭的伺服器行為](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` 測試 |
| 驗證 `Origin` 標頭，若無效則以 403 拒絕 | 必須 | [安全性與端點](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin 測試 |
| 驗證權杖受眾；無效或過期的權杖傳回 401 | 必須 | [權杖處理](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | 驗證測試 |
| 不要將用戶端的權杖傳遞給上游 API | 不得 | [安全性考量](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 提供者憑證測試 |
| 傳回 403，並附上 `insufficient_scope`, `scope`，以及 `resource_metadata`，在同一個挑戰中列出所有必要範圍 | 應該 | [執行階段的範圍不足錯誤](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | 範圍測試 |
| 考量範圍階層 | 必須 | [逐步提升授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` 測試 |
| 要求範圍聯集、最多重試幾次，並追蹤嘗試次數 | 應該 | [逐步提升授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | 逐步提升測試 |
| 驗證存在的 `iss` 再兌換授權碼之前 | 必須 | [授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 測試 |
| 存在時， `traceparent`, `tracestate`，並 `baggage` 符合 W3C 格式 | 必須 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | 追蹤測試 |
| 串流損毀後，以新的請求 ID 重新發出請求 | 必須 | [變更記錄項目 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | 回應遺失測試 |
| 拒絕未知工具、將轉送的標頭加入允許清單、篩選 baggage、使用操作索引鍵 | 實務 | 本實驗室 | 所有測試群組 |

## 將檢查項目對應至 Azure API Management (選用)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) 以 Azure API
Management 原則概述相同的檢查項目，依循
[設定 APIM 邊界](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
它使用 `validate-jwt` 進行驗證，使用
`preserveContent: true`剖析本文，並比較 `Mcp-Method`, `Mcp-Name`，以及
`Mcp-Param-Region` 與本文，檢查已驗證權杖中的範圍，並
使用 `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` 這是未經測試的選用項目。它未經部署或執行。請先在非正式環境的 API Management 執行個體中測試
> 後再依賴它。
> Python 和 TypeScript 測試是參考行為。

## 您會注意到的 SDK 差異

- **無效的註記:** Python 會在註冊 `InvalidSignature` 時引發
  。TypeScript 2.4.0 會記錄警告，但仍會註冊，因此
  TypeScript 測試會檢查閘道本身的註記掃描器。
- **路由檢查:** Python 的 `classify_inbound_request()` 會檢查 `Mcp-Name`.
  TypeScript SDK 將存在性和名稱檢查保留在內部，因此
  `src/gateway.ts` 會自行執行這些檢查。
- **缺少權杖時的挑戰:** 兩個實驗室閘道在
  權杖缺失時都不會傳送錯誤碼，這符合 RFC 6750 第 3.1 節的建議。TypeScript SDK 自身的
  功能 `requireBearerAuth` 會加入 `invalid_token`.
- **拓撲:** Python 會將閘道、伺服器和提供者分別作為三個
  迴環接聽程式執行。TypeScript 只會在迴環位址上執行閘道，並在程序內呼叫
  伺服器和提供者。

## 驗證行為

Python 在 `test_gateway.py`中有 44 項測試，TypeScript 在
`test/gateway.test.ts`中有 27 項測試。這些測試都離線執行，並使用臨時的迴環連接埠。

| 條件 | Python 測試 | TypeScript 測試 |
| --- | --- | --- |
| 有效請求且沒有 `Mcp-Name` 會通過 | `test_tools_list_without_mcp_name_passes` | 「沒有 Mcp-Name 的 tools/清單會通過」 |
| `Mcp-Name` 是 `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | 未移植 |
| 缺少或不相符的 `Mcp-Method` 會收到 400，且 `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | 「缺少 Mcp-Method 時會以 400 和 -32020 拒絕」、「與本文不一致的 Mcp-Method 會遭拒絕」 |
| 缺少或不相符的 `Mcp-Name` 會遭拒絕且不會轉送 | `test_missing_mcp_name_on_tools_call_rejected` | 「與本文不一致的 Mcp-Name 會遭拒絕且不會轉送」、「沒有 Mcp-Name 的 tools/呼叫會遭拒絕且不會轉送」 |
| 會檢查通訊協定版本 | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | 「缺少通訊協定版本時回傳 -32020，較舊版本則回傳 -32022」 |
| 重複的標頭、 `Origin`以及 GET 都會遭拒絕 | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | 「重複的路由標頭會遭拒絕」 |
| 有效的 `Mcp-Param-Region` 註記會鏡像並經過驗證 | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | 「列出的結構描述包含 x-mcp-header，且 SDK 用戶端會鏡像該項目」 |
| 無效的註記會遭拒絕 | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | 「有效與無效的 x-mcp-header 註記」 |
| 標頭/與本文不符或缺少 `Mcp-Param` 標頭時會遭拒絕 | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | 「與本文不一致的 Region 標頭會遭拒絕且不會轉送」、「缺少 Region 標頭時會遭拒絕」 |
| 未識別的 `Mcp-Param` 標頭會轉送，但不會授予任何權限 | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | 未移植 |
| 驗證：缺少權杖、發行者、受眾、到期時間、簽章 | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | 「缺少權杖時會收到含資源中繼資料且沒有錯誤碼的 401」、「即使具備所有範圍，錯誤發行者的權杖仍會收到 401」、「適用於其他資源的權杖會收到 401」、「過期的權杖會收到 401」 |
| 授權：範圍與發行者分開處理 | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | 「缺少範圍時會收到 403 insufficient_scope 並附上要請求的範圍」 |
| 投影標頭和 `clientInfo` 不會授予授權 | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | 「投影標頭不會授權：標頭指定一個允許的工具，但本文指定另一個工具」、「身分來自權杖，而非 clientInfo 或標頭」 |
| 伺服器會重新檢查範圍 | `test_server_rechecks_scope_when_gateway_bypassed` | 「繞過閘道時，伺服器會重新檢查範圍」 |
| 逐步提升：挑戰、同意、聯集、重試一次 | `test_step_up_challenge_consent_union_and_single_retry` | 「挑戰、同意、範圍聯集，以及重試一次」 |
| 拒絕逐步提升時會保留現有存取權，且不會進入迴圈 | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | 「拒絕時會保留現有存取權，且不會進入迴圈」 |
| 逐步提升的重試次數有上限 | `test_step_up_bounded_when_issuer_grants_subset` | 「發行者只授予部分範圍時，重試次數有上限」 |
| RFC 9207 `iss` 會在交換授權碼前檢查 | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | 「RFC 9207：iss 錯誤或缺失時，會在權杖交換前停止」 |
| 連往提供者時，追蹤 ID 相同且父子連結正確 | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | 「追蹤 ID 相同、span ID 不同、保留 tracestate、捨棄敏感 baggage」 |
| `tracestate` 已保留，敏感 baggage 已捨棄，且未轉送用戶權杖 | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | 「追蹤 ID 相同、span ID 不同、保留 tracestate、捨棄敏感 baggage」 |
| 格式錯誤的 `traceparent` 會開始新的追蹤 | `test_malformed_traceparent_starts_new_trace_not_rejected` | 「格式錯誤的 traceparent 會開始新的追蹤，而不會讓呼叫失敗」 |
| 回應遺失：新 ID、相同索引鍵、一次副作用，沒有 `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | 「新的請求 ID、相同的操作索引鍵、一筆預訂」 |
| 重試次數耗盡時，遺失的回應會引發 `ResponseLost` | `test_fresh_key_retry_would_double_book` | 「重試次數耗盡時，遺失的回應會以 ResponseLost 呈現」 |
| 使用新的金鑰會預訂兩次，而重複使用金鑰並搭配新參數則會失敗 | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | 未移植 |
| 與文件記載的示範輸出相符 | `test_documented_demo_output` | 不適用 |

## 此實驗室未涵蓋的內容

- 真實的身分識別提供者、瀏覽器重新導向、PKCE、授權伺服器
  探索、用戶端註冊及重新整理權杖。
- OpenTelemetry SDK 和匯出器。此實驗室會將 spans 記錄在記憶體中，讓測試
  能夠對其進行斷言。
- 閘道的回應快取。請檢查每個結果的 `cacheScope` 在
  共用的中介快取它之前。
- Tasks 擴充功能、速率限制及正式環境的金鑰管理。

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`，以及
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (會拒絕無效的 `x-mcp-header` 在註冊時) 並且
  `src/mcp/client/auth/utils.py` (`union_scopes` 以及
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) 以及
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- 此實驗室的模式遵循 `02-Security/samples/cimd-dcr-auth` 在此
  儲存庫中的做法，且不對其進行變更。
- [Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  以及 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)，以及
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

返回 [進階主題課程](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->