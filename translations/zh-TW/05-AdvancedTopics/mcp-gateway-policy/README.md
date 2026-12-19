# 閘道政策：授權閘道實際轉送的請求

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

許多 MCP 部署會在伺服器前方放置閘道。閘道會路由、
限制流量速率並授權流量，而且通常不會剖析 JSON。自
2026-07-28 起，HTTP 用戶端會將 JSON-RPC 方法、工具或資源名稱，
以及選定的工具引數複製到 HTTP 標頭，讓閘道能
以低成本執行這些工作。這些標頭是用戶端提出的聲明，而非事實。在這個實驗中，
你將建置一個閘道，驗證標頭與主體相符、驗證
權杖，接著根據權杖和它要轉送的主體進行授權，絕不只根據
標頭做判斷。

想像辦公大樓的接待櫃台。你的訪客貼紙上寫著「3 樓，
與 Sam 開會。」警衛會確認貼紙上的資訊是否與訪客
登記簿中的預約相符、檢查你的身分證，並根據預約和身分證
做出判斷。貼紙資訊與預約不符時，你得回接待處重新確認；
單靠貼紙也永遠無法開門。

## 學習目標

- 檢查 `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`，並 `Mcp-Param-*`
  與 JSON-RPC 主體比對；若不相符，則以 HTTP 400 拒絕，並 `-32020`.
- 使用非機密的工具引數註記 `x-mcp-header`，並辨識
  規格禁止的註記。
- 將驗證 (簽章、簽發者、受眾、到期時間) 與
  授權 (範圍)分開處理，並證明投影出的標頭絕不會授予存取權。
- 回傳 `403 insufficient_scope` 挑戰，接著執行有界限的逐步升權流程，
  要求所需範圍的聯集，並處理使用者拒絕的情況。
- 攜帶 W3C `traceparent`, `tracestate`，並 `baggage` 穿過 MCP 跳點送至
  下游提供者，並在途中移除敏感資料。
- 使用新的請求 ID 和相同的
  操作鍵，重試回應遺失的寫入，讓寫入只執行一次。

## 先備條件

完成 [受 OAuth 保護的 MCP 問候範例](../mcp-oauth2-demo/README.md),
[路由 MCP 工具請求](../mcp-routing/README.md)，以及
[無狀態請求與明確控制代碼](../../03-GettingStarted/17-stateless-core/README.md).
「 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
介紹了本實驗會沿用的標頭和 RFC 9207 檢查。

| 語言 | 執行環境 | 固定版本的 SDK | 操作說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` 和 `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解答](solution/typescript/README.md) |

你不需要雲端訂閱、實際的身分識別提供者或正式環境憑證。所有項目都會在
上執行， `127.0.0.1` 並使用本機簽發者；其簽署金鑰刻意設為公開，因此絕不可重複使用。課程
最後的 Azure API Management 政策是選修內容，未經測試。
（選修內容。）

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

每個解答都包含相同的四個部分：

| 部分 | Python | TypeScript | 功能 |
| --- | --- | --- | --- |
| 閘道 | `gateway.py` | `src/gateway.ts` | 驗證、執行授權、記錄追蹤跨度，並轉送它所檢查的原始位元組。 |
| MCP 伺服器 | `server.py` | `src/server.ts` | 公開 `get_forecast(region)` 和 `book_slot(operation_key, region, slot)`、重新檢查範圍，並呼叫提供者。 |
| 主機用戶端 | `client.py` | `src/client.ts` | 同步標頭、提升所需範圍、傳遞追蹤內容，並安全地重試遺失的回應。 |
| 實驗用簽發者 | `tokens.py` | `src/tokens.ts` | 簽發並驗證 HS256 權杖，並執行模擬的同意與程式碼交換。 |

## 執行實驗

從 [`solution/python`](solution/python/README.md)安裝固定版本的 SDK，並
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
| `tools/list` | 兩個工具都未被排除，因此兩者的 `x-mcp-header` 註記皆有效。 |
| `same_trace` | 伺服器的追蹤跨度與主機共用追蹤 ID。 |
| `provider hop` | 主機送出了 `tenant=contoso,user.email=alice@example.com`。只有列入允許清單的 `tenant` 成員抵達提供者。 |
| `step-up consent` | 權杖具有 `forecast:read`。 `book_slot` 挑戰要求 `slots:book`，而用戶端要求了兩者的聯集。 |
| `book_slot` | 閘道在預約完成後丟棄了第一個回應。重試使用新的請求 ID 和相同的操作鍵，因此儲存區重新傳回原預約，而不是再建立一筆預約。 |

TypeScript 解答只有測試。從
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## 將路由標頭與主體比對

Streamable HTTP 用戶端每次 POST 都會傳送這些標頭。閘道可以
不剖析 JSON 就讀取它們，因此必須先確認標頭所述為真。

| 標頭 | 主體來源 | 必須出現在 |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | 每個請求 |
| `Mcp-Method` | `method` | 每個請求 |
| `Mcp-Name` | `params.name` | `tools/call` 和 `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

不指稱任何內容的方法，例如 `tools/list` 或 `server/discover`，不會有
`Mcp-Name`，因此閘道會接受它：

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

從有效請求開始，只更動一項內容，閘道就會在轉送任何資料之前拒絕它。這些也是
相同的負向測試案例，
[2.x 安全性範例](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
會將它們傳送給伺服器：

| 對有效請求所做的變更 | 結果 | Python 測試 |
| --- | --- | --- |
| 移除 `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| 傳送 `Mcp-Method: tools/list` 並附上 `tools/call` 主體 | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| 傳送 `tools/call` 但不附上 `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| 傳送 `resources/read` 並附上 `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| 移除 `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| 傳送 `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` 並附上 `data.supported` | `test_older_protocol_version_rejected_400_32022` |

上方的有效 `tools/list` 請求，且不含 `Mcp-Name`，是
`test_tools_list_without_mcp_name_passes`.

對於 `resources/read`, `Mcp-Name` 會攜帶 URI，例如
`Mcp-Name: forecast://regions`。無法以純 ASCII 傳輸的值會使用
這個 `=?base64?...?=` 哨兵值，閘道會先解碼，再進行比對。

閘道會依固定順序執行檢查，每項檢查失敗都會讓
請求在轉送任何資料前停止：

1. 拒絕瀏覽器 `Origin` (403)、非 JSON 主體 (415)或超過
   64 KB 的主體 (413).
2. 驗證 bearer 權杖 (401).
3. 剖析單一 JSON-RPC 請求 (`-32700` 或 `-32600`).
4. 拒絕重複的路由標頭、缺少 `MCP-Protocol-Version`
   (`-32020`)的情況，或閘道不支援的版本 (`-32022`).
5. 檢查 `Mcp-Method` 和 `Mcp-Name` 是否與主體相符 (`-32020`).
6. 在閘道政策中查詢工具或方法。未列出的項目一律
   403 `access_denied`.
7. 檢查每個 `Mcp-Param-*` 標頭是否與工具引數相符 (`-32020`).
8. 檢查範圍 (403 `insufficient_scope`).
9. 記錄閘道追蹤跨度，並轉送已驗證的位元組。

標頭與主體不符時，會回傳 HTTP 400 和 JSON-RPC 錯誤，
例如：

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## 使用 `Mcp-Param-Region`

同步非機密引數 `Mcp-Param-{Name}`
伺服器可以要求用戶端將工具引數複製到

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` 標頭中。預報地區並非機密，因此 Python 伺服器會為它加上註記：
`Mcp-Param-Region: north` 接著回傳此屬性結構描述，而用戶端會在每次呼叫時傳送

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

規格規定，註記值為空、不是 RFC 9110 token，或與其他註記不區分大小寫時重複，
都屬無效。註記用於
也無效， `number`, `object`用於 `array` 參數也無效，屬性若透過
存取也一樣 `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
或 `$ref`。用戶端必須將具有無效註記的工具從工具清單中移除。
Python SDK 更進一步，會拒絕註冊該工具。

> [!IMPORTANT]
> Proxy、負載平衡器和記錄檔都能看到標頭值。絕不可將
> 密碼、API 金鑰、權杖或個人資料加上註記。規格指出，伺服器
> <strong>不應</strong> 這麼做。

閘道也會轉送它不認得的 `Mcp-Param-*` 標頭，這是
規格所要求的；但該標頭絕不會改變政策判斷。

## 先驗證，再根據主體授權

閘道會執行兩項彼此獨立的檢查，並以測試分別涵蓋各項失敗情況。
各自獨立測試。

<strong>驗證</strong> 回答「呼叫者是誰？」閘道會驗證
簽章、 `iss`, `aud`以及 `exp`。即使另一個簽發者的權杖包含所有範圍，仍會驗證失敗；
為其他資源簽發的權杖也會失敗，因為受眾必須是此閘道的 URL。
兩者都會得到 401 `invalid_token`.
沒有權杖的請求會得到 401，不含錯誤代碼，並附上 `scope` 和
`resource_metadata` ，讓用戶端知道該從何處開始：

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

<strong>授權</strong> 回答「此呼叫者是否可以執行主體所要求的操作？」閘道會
從主體讀取工具名稱 (並先確認標頭與其相符，) 再
查詢所需的範圍。 `slots:admin` 代表 `slots:book`，因為
伺服器必須考量範圍階層。缺少範圍時會發出單一
挑戰，列出此操作所需的所有範圍：

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

投影出的標頭絕不會授權。若請求標頭指定
`get_forecast` 但主體呼叫 `book_slot` ，會在執行
任何範圍邏輯之前，先因標頭檢查失敗。呼叫者的身分只取自權杖中的 `sub`
聲明。閘道會忽略 `clientInfo` ，並且只轉送允許清單中的
標頭，因此像 `X-User: admin` 這樣的標頭不會傳到伺服器。

MCP 伺服器會重新驗證相同的權杖並再次檢查範圍，因此即使請求繞過閘道，也無法執行超出權杖允許範圍的操作。
伺服器呼叫提供者時，會使用自己的憑證，絕不使用使用者的權杖。
（）

## 範圍不足時逐步升權

主機收到 `403 insufficient_scope`時，會：

1. 讀取 `scope` 挑戰中的
2. 要求先前要求的範圍與挑戰中所列範圍的聯集。
   在 Python 中， `union_scopes()` 來自 `mcp.client.auth.utils` 會執行這項操作。
3. 執行同意流程。實驗用簽發者會呼叫同意回呼函式，測試可將其設定為
   同意、拒絕，或只授予部分範圍。
4. 驗證 `iss` 是否與記錄的簽發者相符
   再兌換授權碼前 (RFC 9207).
5. 使用新權杖和新的請求 ID，將原始請求重試一次。

用戶每個伺服器和操作最多只能進行一次升級授權。如果用戶
拒絕，用戶端會引發 `StepUpDeclined`，保留現有權杖，並且
不會再次提示該操作。舊權杖已允許的呼叫
會繼續運作。如果簽發者只授予部分範圍，重試
仍會失敗，用戶端會停止，而不會陷入循環。

> [!NOTE]
> 實驗室簽發者不支援瀏覽器重新導向、PKCE、探索或用戶端
> 註冊。它只展示同意、聯集、 `iss`和重試邏輯。若要完整的授權碼流程，請使用
> 此 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
> 或實際的身分識別提供者。

## 讓追蹤資訊跨越 MCP 跳躍

主機會將 W3C 追蹤內容放入請求的 `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

每個跳躍都會以相同的追蹤 ID 和新的 span ID 啟動子 span：

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

閘道和伺服器 span 是同層 span，因為閘道會原封不動地轉送
本文，因此 `_meta.traceparent` 仍然指向主機 span。若要讓
閘道成為伺服器的父 span，就必須改寫剛才驗證過的本文。
。

在提供者跳躍中，伺服器會透過標準 HTTP 標頭傳送追蹤資訊。它
只會在解析後才轉送 `tracestate` ，而且只會保留 `traceparent` 允許清單中的 baggage 索引鍵。它會移除以分號分隔的成員屬性
，因為索引鍵允許清單未授權這些屬性。這會移除
作為獨立成員，以及作為屬性出現在
`user.email` 上的情況。格式錯誤的 `tenant`不會導致呼叫失敗。伺服器會開始新的追蹤，並移除
`traceparent` ，這是 W3C Trace Context 的要求。
`tracestate`。

## 回應遺失時重試，但不產生第二次副作用

在 2026-07-28，損壞的回應串流遺失了進行中的請求。沒有
可供 `Last-Event-ID` 重播。用戶端必須以新的
請求 ID 再次傳送請求，因此您的應用程式必須確保重試安全。

測試閘道會轉送一個 `book_slot` 呼叫，讓預訂完成提交，
然後傳回空的事件串流。用戶端看不到回應，並引發
`ResponseLost`。接著，它會以新的 JSON-RPC ID 傳送相同的引數，包括相同的
`operation_key`。預訂儲存區以呼叫者
和操作索引鍵為鍵，因此會傳回第一次預訂的結果，並 `replayed: true`
而不是再次預訂。相符的測試顯示，使用新索引鍵會預訂兩次；另一項測試則顯示，使用不同引數重用索引鍵會失敗。
。

> [!TIP]
> 在第一次嘗試前，為每個用戶意圖產生一次操作索引鍵，
> 並在該意圖的每次重試中重用它。

## 規範要求與實驗室實作

| 規則 | 層級 | 來源 | 實驗室驗證 |
| --- | --- | --- | --- |
| 在每個請求上傳送 `Mcp-Method` ，並在 `Mcp-Name` 上傳送 `tools/call`, `resources/read`，以及 `prompts/get` | 必要 | [標準請求標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | 路由測試 |
| 若路由標頭缺少或不相符，則以 400 和 `-32020` | 必須 | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 路由測試 |
| 依賴鏡像標頭的中介者，應拒絕缺少或較舊版本的標頭 | 應 | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 版本測試 |
| 伺服器可以為參數加上註釋；用戶端會鏡像這些註釋，並略過註釋無效的工具 | 可以 / 必須 | [工具參數中的自訂標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` 測試 |
| 不要為敏感參數加上註釋 | 不應 | [工具： `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` 是唯一加上註釋的值 |
| 根據本文驗證標頭值；轉送不認識的 `Mcp-Param-*` 標頭 | 必須 | [自訂標頭的伺服器行為](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` 測試 |
| 驗證 `Origin` 標頭；若無效則以 403 拒絕 | 必須 | [安全性與端點](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin 測試 |
| 驗證權杖 audience；若權杖無效或已過期，則傳回 401 | 必須 | [權杖處理](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | 驗證測試 |
| 不要將用戶端的權杖傳遞給上游 API | 不得 | [安全性考量](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 提供者憑證測試 |
| 傳回 403，並附上 `insufficient_scope`, `scope`，以及 `resource_metadata`，在單一 challenge 中列出所有必要範圍 | 應 | [執行階段的權限範圍不足錯誤](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | 範圍測試 |
| 納入範圍階層的考量 | 必須 | [升級授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` 測試 |
| 請求範圍聯集，最多重試幾次，並追蹤嘗試次數 | 應 | [升級授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | 升級授權測試 |
| 在兌換授權碼前驗證存在的 `iss` 標頭 | 必須 | [授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 測試 |
| 若存在， `traceparent`, `tracestate`，並且 `baggage` 須符合 W3C 格式 | 必須 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | 追蹤測試 |
| 以新的請求 ID 重新發出因串流中斷而失敗的請求 | 必須 | [變更記錄項目 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | 回應遺失測試 |
| 拒絕未知工具、將轉送的標頭列入允許清單、篩選 baggage、使用操作索引鍵 | 實務作法 | 本實驗室 | 所有測試群組 |

## 將檢查對應至 Azure API Management (選用)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) 示範以 Azure API
Management 原則實作相同檢查，遵循
[設定 APIM 邊界](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
它使用 `validate-jwt` 進行驗證，使用
`preserveContent: true`解析本文，比對 `Mcp-Method`, `Mcp-Name`，以及
`Mcp-Param-Region` 與本文，從已驗證的權杖檢查範圍，並
使用 `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` 轉送請求。這是未經測試的選用內容，未曾部署或執行。請先在非正式環境的 API Management 執行個體中測試
> 後再依賴它。Python 和 TypeScript 測試是行為的參考依據。
> 。

## 您會注意到的 SDK 差異

- **無效的註釋:** Python 會在註冊 `InvalidSignature` 工具時引發
  。TypeScript 2.4.0 會記錄警告，但仍會註冊，因此
  TypeScript 測試會檢查閘道本身的註釋掃描器。
- **路由檢查:** Python 的 `classify_inbound_request()` 會檢查 `Mcp-Name`.
  。TypeScript SDK 將存在性和名稱檢查保留為內部處理，因此
  `src/gateway.ts` 會自行執行這些檢查。
- **缺少權杖時的 challenge:** 兩個實驗室閘道在
  權杖缺失時都不會傳送錯誤碼，符合 RFC 6750 第 3.1 節的建議。TypeScript SDK 自己的
  實作 `requireBearerAuth` 會加入 `invalid_token`.
- **拓撲:** Python 會在三個 loopback 監聽器上執行閘道、伺服器和提供者。TypeScript 只在 loopback 上執行閘道，並在程序內呼叫
  伺服器和提供者。
  。

## 驗證行為

Python 在 `test_gateway.py`中有 44 項測試，TypeScript 在
`test/gateway.test.ts`中有 27 項測試。這些測試不需連線，並使用臨時的 loopback 連接埠。

| 檢查項目 | Python 測試 | TypeScript 測試 |
| --- | --- | --- |
| 有效請求未帶 `Mcp-Name` 會通過 | `test_tools_list_without_mcp_name_passes` | 「tools/list without Mcp-Name passes」 |
| `Mcp-Name` 是 `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | 未移植 |
| 缺少或不相符的 `Mcp-Method` 會以 400 拒絕，並 `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | 「missing Mcp-Method is rejected with 400 and -32020」、「Mcp-Method that disagrees with the body is rejected」 |
| 缺少或不相符的 `Mcp-Name` 會遭拒絕且不會轉送 | `test_missing_mcp_name_on_tools_call_rejected` | 「Mcp-Name that disagrees with the body is rejected and not forwarded」、「tools/call without Mcp-Name is rejected and not forwarded」 |
| 會檢查通訊協定版本 | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | 「missing protocol version is -32020 and an older one is -32022」 |
| 重複的標頭、 `Origin`和 GET 都會遭拒絕 | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | 「a repeated routing header is rejected」 |
| 有效的 `Mcp-Param-Region` 註釋會被鏡像並驗證 | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | 「the listed schema carries x-mcp-header and the SDK client mirrors it」 |
| 無效的註釋會遭拒絕 | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | 「valid and invalid x-mcp-header annotations」 |
| 標頭/本文不相符或缺少 `Mcp-Param` 標頭時會遭拒絕 | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | 「a Region header that disagrees with the body is rejected and not forwarded」、「a missing Region header is rejected」 |
| 不認識的 `Mcp-Param` 標頭會被轉送，但不會授予任何權限 | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | 未移植 |
| 驗證：權杖缺失、簽發者、audience、到期時間、簽章 | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | 「a missing token gets 401 with resource metadata and no error code」、「a token from the wrong issuer gets 401 even with every scope」、「a token for another resource gets 401」、「an expired token gets 401」 |
| 授權：範圍與簽發者分開處理 | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | 「a missing scope gets 403 insufficient_scope 並附上要請求的範圍」 |
| 投影標頭和 `clientInfo` 不會授予權限 | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | 「projected headers don't authorize: headers name an allowed tool, the body names another」、「identity comes from the token, not clientInfo or a header」 |
| 伺服器會再次檢查範圍 | `test_server_rechecks_scope_when_gateway_bypassed` | 「the server re-checks scopes when the gateway is bypassed」 |
| 升級授權：challenge、同意、聯集、重試一次 | `test_step_up_challenge_consent_union_and_single_retry` | 「challenge, consent, union of scopes, and one retry」 |
| 拒絕升級授權後會保留現有存取權，且不會陷入循環 | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | 「a refusal keeps existing access and doesn't loop」 |
| 升級授權的重試次數有限 | `test_step_up_bounded_when_issuer_grants_subset` | 「retries are bounded when the issuer grants only a subset」 |
| RFC 9207 `iss` 會在兌換授權碼前檢查 | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | 「RFC 9207: a wrong or missing iss stops before the token exchange」 |
| 傳至提供者時追蹤 ID 相同，且父子連結正確 | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | 「same trace ID, new span IDs, tracestate kept, sensitive baggage dropped」 |
| `tracestate` 會保留 tracestate、移除敏感 baggage，且不會轉送用戶權杖 | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | 「same trace ID, new span IDs, tracestate kept, sensitive baggage dropped」 |
| 格式錯誤的 `traceparent` 會啟動新的追蹤 | `test_malformed_traceparent_starts_new_trace_not_rejected` | 「a malformed traceparent starts a new trace instead of failing the call」 |
| 回應遺失：新 ID、相同索引鍵、單一副作用、沒有 `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | 「new request ID, same operation key, one booking」 |
| 沒有剩餘重試次數時，遺失的回應會引發 `ResponseLost` | `test_fresh_key_retry_would_double_book` | 「重試次數用盡時，遺失的回應會以 ResponseLost 呈現」 |
| 使用新的金鑰會預訂兩次；重複使用金鑰但帶入新參數則會失敗 | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | 未移植 |
| 與文件記載的示範輸出相符 | `test_documented_demo_output` | 不適用 |

## 此實驗室未涵蓋的內容

- 實際的身分識別提供者、瀏覽器重新導向、PKCE、授權伺服器
  探索、用戶端註冊和重新整理權杖。
- OpenTelemetry SDK 和匯出器。此實驗室會將跨度記錄在記憶體中，讓測試
  可以對它們進行斷言。
- 閘道上的回應快取。檢查每個結果的 `cacheScope` 在
  共享中介快取它之前。
- Tasks 擴充功能、速率限制和正式環境的金鑰管理。

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`，以及
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (會拒絕無效的 `x-mcp-header` 在註冊時) 以及
  `src/mcp/client/auth/utils.py` (`union_scopes` 以及
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) 以及
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- 此實驗室的模式遵循 `02-Security/samples/cimd-dcr-auth` 此
  儲存庫中的做法，且不對其進行變更。
- [可串流 HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  以及 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)以及
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

返回 [進階主題課程](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->