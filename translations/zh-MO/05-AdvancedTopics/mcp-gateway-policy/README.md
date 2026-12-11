# 閘道政策：只根據閘道實際轉發的請求授權

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

許多 MCP 部署都會在伺服器前面放置閘道。閘道負責路由、
限制速率及授權流量，通常不會解析 JSON。自
2026-07-28 起，HTTP 用戶端會將 JSON-RPC 方法、工具或資源名稱，
以及選定的工具引數複製到 HTTP 標頭，讓閘道可以
低成本地執行這些操作。這些標頭只是用戶端提出的聲明，並非事實。在本實驗中，
你會建立一個閘道，驗證標頭與主體相符、驗證
權杖，然後根據權杖及它所轉發的主體進行授權，絕不單憑
標頭作出決定。

想像辦公大樓的接待處。訪客貼紙上寫着「3 樓，
與 Sam 開會。」警衛會核對貼紙是否與訪客登記簿上的預約相符，
檢查你的身份證，並根據預約資料和身份證作出決定。
貼紙與預約資料不符，就要回到接待處處理；
單憑貼紙絕不會開啟任何門。

## 學習目標

- 檢查 `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`，並 `Mcp-Param-*`
  與 JSON-RPC 主體核對；如不相符，則以 HTTP 400 拒絕請求，並 `-32020`.
- 為非機密的工具引數加上 `x-mcp-header`註釋，並識別規格禁止的
  註釋。
- 將身份驗證 (簽署、發行者、受眾、到期時間) 與
  授權 (範圍)分開處理，並證明投影出的標頭絕不會授予存取權。
- 返回 `403 insufficient_scope` 挑戰，然後執行有界的逐步升級流程，
  要求範圍的聯集，並處理使用者拒絕的情況。
- 傳遞 W3C `traceparent`, `tracestate`，並 `baggage` 經 MCP 跳轉傳送至
  下游供應商，並在途中移除敏感資料。
- 以新的請求 ID 和相同的操作鍵，重試回應遺失的寫入操作，
  令寫入只執行一次。

## 先決條件

完成 [受 OAuth 保護的 MCP 問候流程](../mcp-oauth2-demo/README.md),
[路由 MCP 工具請求](../mcp-routing/README.md)，以及
[無狀態請求和明確控制代碼](../../03-GettingStarted/17-stateless-core/README.md).
此 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
介紹了本實驗會用到的標頭及 RFC 9207 核查。

| 語言 | 執行環境 | 固定版本的 SDK | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` 及 `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解決方案](solution/typescript/README.md) |

你不需要雲端訂閱、真實的身份提供者或正式環境憑證。所有內容都會在
本機 `127.0.0.1` 執行，並使用本機發行者，其簽署
金鑰特意設為公開，因此切勿重複使用。本課程結尾的 Azure API Management 政策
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

每個解決方案都有相同的四個部分：

| 部分 | Python | TypeScript | 功能 |
| --- | --- | --- | --- |
| 閘道 | `gateway.py` | `src/gateway.ts` | 驗證、授權、記錄一個 span，並轉發已核對的原始位元組。 |
| MCP 伺服器 | `server.py` | `src/server.ts` | 提供 `get_forecast(region)` 和 `book_slot(operation_key, region, slot)`，重新核查範圍，並呼叫供應商。 |
| 主機用戶端 | `client.py` | `src/client.ts` | 同步標頭、逐步升級範圍、傳遞追蹤脈絡，並安全地重試回應遺失的請求。 |
| 實驗發行者 | `tokens.py` | `src/tokens.ts` | 簽發及驗證 HS256 權杖，並模擬同意和代碼交換流程。 |

## 執行實驗

在 [`solution/python`](solution/python/README.md)中安裝固定版本的 SDK，並
執行主機用戶端。它會在可用的回送連接埠上啟動供應商、MCP 伺服器及閘道。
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

| 輸出 | 顯示內容 |
| --- | --- |
| `tools/list` | 兩個工具都沒有被排除，因此兩者的 `x-mcp-header` 註釋均有效。 |
| `same_trace` | 伺服器的 span 與主機共用同一個追蹤 ID。 |
| `provider hop` | 主機傳送了 `tenant=contoso,user.email=alice@example.com`。只有允許清單中的 `tenant` 成員到達供應商。 |
| `step-up consent` | 權杖具有 `forecast:read`。該 `book_slot` 挑戰要求 `slots:book`，而用戶端則要求兩者的範圍聯集。 |
| `book_slot` | 預約完成後，閘道丟棄了第一個回應。重試時使用新的請求 ID 和相同的操作鍵，因此儲存區重播了該預約，而非再次建立預約。 |

TypeScript 解決方案只有測試。在
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## 核對路由標頭與主體

Streamable HTTP 用戶端會在每個 POST 請求中傳送這些標頭。閘道可以
不解析 JSON 便讀取這些標頭，因此必須先驗證它們是否屬實。

| 標頭 | 主體來源 | 適用於 |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | 每個請求 |
| `Mcp-Method` | `method` | 每個請求 |
| `Mcp-Name` | `params.name` | `tools/call` 及 `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

像 `tools/list` 或 `server/discover`這類不指定任何內容的方法，沒有
`Mcp-Name`，閘道會接受它：

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

以有效請求為起點，只更改一項內容，閘道就會拒絕請求，
而不會轉發任何內容。以下是相同的負面測試案例，
[2.x 安全性範例](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
會將它們傳送到伺服器：

| 對有效請求作出的更改 | 結果 | Python 測試 |
| --- | --- | --- |
| 移除 `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| 傳送 `Mcp-Method: tools/list` 以及一個 `tools/call` 主體 | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| 傳送 `tools/call` 不帶 `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| 傳送 `resources/read` 帶有 `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| 移除 `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| 傳送 `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` 帶有 `data.supported` | `test_older_protocol_version_rejected_400_32022` |

上述有效的 `tools/list` 請求沒有 `Mcp-Name`，因此是有效的
`test_tools_list_without_mcp_name_passes`.

對於 `resources/read`, `Mcp-Name` 會承載 URI，例如
`Mcp-Name: forecast://regions`。無法以純 ASCII 傳輸的值會使用
這個 `=?base64?...?=` 佔位值；閘道會先解碼，再進行核對。

閘道會按固定次序執行檢查；每次失敗都會在
轉發任何內容前終止請求：

1. 拒絕瀏覽器 `Origin` (403)、非 JSON 主體 (415)或超過
   64 KB 的主體 (413).
2. 驗證承載者權杖 (401).
3. 解析一個 JSON-RPC 請求 (`-32700` 或 `-32600`).
4. 拒絕重複的路由標頭、缺少 `MCP-Protocol-Version`
   (`-32020`)的情況，或閘道不支援的版本 (`-32022`).
5. 核對 `Mcp-Method` 及 `Mcp-Name` 是否與主體相符 (`-32020`).
6. 在閘道政策中查找工具或方法。未列出的項目一律會被拒絕。
   403 `access_denied`.
7. 核對每個 `Mcp-Param-*` 標頭與工具引數是否相符 (`-32020`).
8. 核查範圍 (403 `insufficient_scope`).
9. 記錄閘道 span，並轉發已驗證的位元組。

如標頭與主體不符，則返回 HTTP 400 和 JSON-RPC 錯誤，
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

`tools/list` 標頭中。預報地區並非機密，因此 Python 伺服器會為它加上註釋：
`Mcp-Param-Region: north` 然後返回以下屬性結構描述，用戶端會在每次呼叫時傳送

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

規格規定，若註釋值為空、不是 RFC 9110 token，或與其他註釋不區分大小寫地重複，
該註釋即屬無效。以下情況中的註釋也
屬無效： `number`, `object`某個 `array` 參數，或透過
到達的屬性 `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
或 `$ref`。用戶端必須從工具清單中移除帶有無效註釋的工具。
Python SDK 更進一步，會拒絕註冊該工具。

> [!IMPORTANT]
> 代理伺服器、負載平衡器及記錄都能看到標頭值。切勿為
> 密碼、API 金鑰、權杖或個人資料加上註釋。規格指出，伺服器
> <strong>不應</strong> 這樣做。

閘道也會轉發它不認識的 `Mcp-Param-*` 標頭，正如
規格所要求，但該標頭絕不會改變政策決定。

## 先驗證身份，再根據主體授權

閘道會分開執行兩項檢查，並各自有測試涵蓋其失敗情況。
。

<strong>身份驗證</strong> 回答「誰在呼叫？」閘道會驗證
簽署、 `iss`, `aud`及 `exp`。即使另一發行者的權杖包含所有範圍，仍會驗證失敗；
若權杖是為另一資源簽發，也會驗證失敗，因為受眾必須是此閘道的 URL。兩種情況都會返回 401
， `invalid_token`.
沒有權杖的請求會返回 401，不附帶錯誤代碼，並附上 `scope` 及
`resource_metadata` ，讓用戶端知道從何處開始：

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

<strong>授權</strong> 回答「此呼叫者可以執行主體要求的操作嗎？」閘道會
從主體讀取工具名稱 (（先確認標頭與之相符），) 然後
查找所需的範圍。 `slots:admin` 包含 `slots:book`，因為
伺服器必須考慮範圍階層。若缺少範圍，會返回一個
挑戰，列出操作所需的所有範圍：

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

投影出的標頭絕不會用於授權。若請求標頭指定
`get_forecast` ，但主體呼叫 `book_slot` ，就會在執行
任何範圍邏輯前，因標頭核對失敗。呼叫者的身份只來自權杖的 `sub`
聲明。閘道會忽略 `clientInfo` ，並只轉發允許清單內的
標頭，因此像 `X-User: admin` 這樣的標頭不會傳到伺服器。

MCP 伺服器會重新驗證同一個權杖並再次核查範圍，因此即使請求繞過閘道，也不能執行超出權杖許可範圍的操作。
伺服器呼叫供應商時，會使用自己的憑證，絕不使用用戶的權杖。
。

## 範圍不足時逐步升級

主機收到 `403 insufficient_scope`後，會：

1. 從挑戰中讀取 `scope` 。
2. 請求先前要求的範圍與挑戰所列範圍的聯集。
   在 Python 中， `union_scopes()` 來自 `mcp.client.auth.utils` 會執行此操作。
3. 執行同意流程。實驗發行者會呼叫同意回呼函式，測試可設定其結果為核准、拒絕，或只授予部分範圍。
   。
4. 驗證 `iss` 授權回應中的內容是否符合已記錄的 issuer
   然後才兌換該 code (RFC 9207).
5. 使用新的 token 和 request ID，將原始請求重試一次。

客戶端允許每個伺服器和操作進行一次升級授權。如果使用者
拒絕，客戶端會引發 `StepUpDeclined`，保留現有 token，並且
不會再次為該操作提示。舊 token 已經
允許的呼叫會繼續正常運作。如果 issuer 只授予部分 scopes，重試
會再次失敗，客戶端亦會停止，而不會循環重試。

> [!NOTE]
> 實驗室 issuer 不支援瀏覽器重新導向、PKCE、探索或客戶端
> 註冊。它只展示 consent、union、 `iss`以及重試邏輯。請使用
> 完整授權碼流程可參考 [CIMD 授權範例](../../02-Security/samples/cimd-dcr-auth/README.md)
> 或真正的 identity provider。

## 跨越 MCP hop 傳遞 trace

主機會將 W3C trace context 放入請求的 `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

每個 hop 都會以相同的 trace ID 和新的 span ID 開始 child span：

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

gateway 和 server spans 是同級，因為 gateway 會原樣轉發
body，所以 `_meta.traceparent` 仍然指向 host span。若要令
gateway 成為 server 的 parent，就必須改寫剛才
驗證過的 body。

在 provider hop 上，server 會透過標準 HTTP headers 傳送 trace。它會
轉發 `tracestate` 但僅在 `traceparent` 已解析時，並且只保留
刪除以分號分隔的 member properties
因為 key allowlist 並未授權這些 properties。這會移除
`user.email` 作為獨立 member，以及作為 `tenant`上的 property。格式錯誤的
`traceparent` 不會導致呼叫失敗。server 會開始新的 trace，並丟棄
`tracestate`，這是 W3C Trace Context 的要求。

## 重試遺失的回應，避免產生第二次副作用

在 2026-07-28，損壞的回應串流會令進行中的請求遺失。沒有
重播。 `Last-Event-ID` 客戶端必須使用新的
request ID 重新傳送請求，因此應用程式必須確保重試安全。

測試 gateway 會轉發一個 `book_slot` 呼叫，讓預訂完成提交，並
然後傳回空的 event stream。客戶端收不到回應，並引發
`ResponseLost`。接着，它會以相同參數（包括相同的
`operation_key`），但使用新的 JSON-RPC ID，重新傳送請求。預訂儲存區以呼叫者
和操作 key 作為索引，因此會傳回首次預訂，並附上 `replayed: true`
，而非再次預訂。相應測試顯示，使用新 key 會預訂兩次；另一項測試則顯示，以不同參數重用 key 會失敗。
。

> [!TIP]
> 每個 user intent 只產生一次操作 key，並在首次
> 嘗試前產生；同一 intent 的每次重試均重用該 key。

## 規範要求與實驗室做法

| 規則 | 級別 | 來源 | 實驗室證據 |
| --- | --- | --- | --- |
| 在每個請求中傳送 `Mcp-Method` ，並在 `Mcp-Name` 上傳送 `tools/call`, `resources/read`，以及 `prompts/get` | 必要 | [標準請求標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | 路由測試 |
| 缺少或不匹配的路由標頭會以 400 拒絕，並 `-32020` | MUST | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 路由測試 |
| 依賴鏡像標頭的中介元件，遇到缺失或較舊版本時應予拒絕 | SHOULD | [伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 版本測試 |
| 伺服器可為參數加註；客戶端會鏡像這些加註，並丟棄具有無效加註的工具 | MAY / MUST | [工具參數中的自訂標頭](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` 測試 |
| 不要為敏感參數加註 | SHOULD NOT | [工具： `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` 是唯一經加註的值 |
| 根據 body 驗證標頭值；轉發未識別的 `Mcp-Param-*` 標頭 | MUST | [自訂標頭的伺服器行為](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` 測試 |
| 驗證 `Origin` 標頭，並以 403 拒絕無效值 | MUST | [安全性與端點](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin 測試 |
| 驗證 token 的 audience；無效或過期的 token 會回傳 401 | MUST | [Token 處理](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | 驗證測試 |
| 不要將客戶端的 token 傳遞至上游 API | MUST NOT | [安全性考量](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Provider 認證資料測試 |
| 回傳 403，並附上 `insufficient_scope`, `scope`，以及 `resource_metadata`，在一次 challenge 中列出所有所需 scopes | SHOULD | [執行階段的 scope 不足錯誤](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Scope 測試 |
| 將 scope 階層納入考慮 | MUST | [升級授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` 測試 |
| 請求 scopes 的聯集，最多重試少數幾次，並記錄嘗試次數 | SHOULD | [升級授權流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | 升級授權測試 |
| 驗證已提供的 `iss` 才兌換 code | MUST | [授權回應驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 測試 |
| 如有提供， `traceparent`, `tracestate`，並且 `baggage` 遵循 W3C 格式 | MUST | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Trace 測試 |
| 以新的 request ID 重新發出因串流損壞而中斷的請求 | MUST | [變更記錄項目 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | 回應遺失測試 |
| 拒絕未知工具、將轉發標頭加入 allowlist、篩選 baggage，並使用操作 key | 做法 | 本實驗 | 所有測試組別 |

## 將檢查項目對應至 Azure API Management (可選)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) 以 Azure API Management policy 示範相同的檢查項目
遵循
[設定 APIM 邊界](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
它使用 `validate-jwt` 進行驗證，使用
`preserveContent: true`解析 body、比較 `Mcp-Method`, `Mcp-Name`，以及
`Mcp-Param-Region` 與 body，從已驗證的 token 檢查 scopes，並
使用 `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` 屬未經測試的選修項目，未曾部署或執行。請先在非生產環境的 API Management instance 中測試
> 再依賴它。Python 和 TypeScript 測試才是參考行為。
> 。

## 你會留意到的 SDK 差異

- **無效的加註:** Python 會在註冊 `InvalidSignature` 時引發
  工具。TypeScript 2.4.0 會記錄警告但仍然註冊，因此
  TypeScript 測試會檢查 gateway 自身的 annotation scanner。
- **路由檢查:** Python 的 `classify_inbound_request()` 會檢查 `Mcp-Name`.
  TypeScript SDK 將其存在性和名稱檢查保留在內部，因此
  `src/gateway.ts` 會自行執行這些檢查。
- **缺少 token 的 challenge:** 兩個實驗室 gateway 在
  token 缺失時不會傳送錯誤代碼，這符合 RFC 6750 第 3.1 節的建議。TypeScript SDK 自身的
  自身的 `requireBearerAuth` 會加入 `invalid_token`.
- **拓撲:** Python 會在三個 loopback listener 上分別執行 gateway、server 和 provider。TypeScript 只會在 loopback 上執行 gateway，並呼叫
  server 和 provider（於同一個 process 中執行）。
  。

## 驗證行為

Python 在 `test_gateway.py`中有 44 項測試，而 TypeScript 在
`test/gateway.test.ts`中有 27 項測試。這些測試離線執行，並使用臨時 loopback ports。

| 準則 | Python 測試 | TypeScript 測試 |
| --- | --- | --- |
| 有效請求且沒有 `Mcp-Name` 會通過 | `test_tools_list_without_mcp_name_passes` | 「沒有 Mcp-Name 的 tools/清單會通過」 |
| `Mcp-Name` 是位於 on 上的 URI `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | 未移植 |
| 缺少或不匹配的 `Mcp-Method` 會回傳 400，且 `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | 「缺少 Mcp-Method 時會被拒絕並回傳 400 和 -32020」、「與 body 不一致的 Mcp-Method 會被拒絕」 |
| 缺少或不匹配的 `Mcp-Name` 會被拒絕且不會轉發 | `test_missing_mcp_name_on_tools_call_rejected` | 「與 body 不一致的 Mcp-Name 會被拒絕且不會轉發」、「沒有 Mcp-Name 的 tools/呼叫會被拒絕且不會轉發」 |
| 會檢查 protocol version | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | 「缺少 protocol version 時會回傳 -32020，較舊版本會回傳 -32022」 |
| 重複的標頭、 `Origin`，以及 GET 均會被拒絕 | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | 「重複的路由標頭會被拒絕」 |
| 有效的 `Mcp-Param-Region` annotation 會被鏡像並驗證 | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | 「列出的 schema 帶有 x-mcp-header，且 SDK 客戶端會鏡像該值」 |
| 無效的 annotation 會被拒絕 | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | 「有效和無效的 x-mcp-header annotations」 |
| 標頭/body 不一致或缺少 `Mcp-Param` 標頭會被拒絕 | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | 「與 body 不一致的 Region 標頭會被拒絕且不會轉發」、「缺少 Region 標頭時會被拒絕」 |
| 未識別的 `Mcp-Param` 標頭會被轉發，但不會授予任何權限 | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | 未移植 |
| 驗證：缺少 token、issuer、audience、到期時間、簽署 | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | 「缺少 token 時會回傳帶有 resource metadata 且沒有錯誤代碼的 401」、「即使具備所有 scopes，來自錯誤 issuer 的 token 仍會回傳 401」、「用於其他 resource 的 token 會回傳 401」、「過期的 token 會回傳 401」 |
| 授權：scopes，與 issuer 分開 | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | 「缺少 scope 時會回傳 403 insufficient_scope ，並附上要請求的 scope」 |
| 投影標頭和 `clientInfo` 不會授權 | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | 「投影標頭不會授權：標頭指定一個允許的工具，但 body 指定另一個」、「身份來自 token，而非 clientInfo 或標頭」 |
| 伺服器會重新檢查 scopes | `test_server_rechecks_scope_when_gateway_bypassed` | 「略過 gateway 時，伺服器仍會重新檢查 scopes」 |
| 升級授權：challenge、consent、union、重試一次 | `test_step_up_challenge_consent_union_and_single_retry` | 「challenge、consent、scope 聯集，以及一次重試」 |
| 拒絕升級授權會保留現有 access，且不會循環 | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | 「拒絕授權會保留現有 access，且不會循環」 |
| 升級授權的重試次數設有上限 | `test_step_up_bounded_when_issuer_grants_subset` | 「issuer 只授予部分 scopes 時，重試次數會設有上限」 |
| RFC 9207 `iss` 會在 code exchange 前檢查 | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | 「RFC 9207：iss 錯誤或缺失時，會在 token exchange 前停止」 |
| 至 provider 的 trace ID 相同，且 parent links 正確 | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | 「trace ID 相同、span IDs 不同、保留 tracestate、丟棄敏感 baggage」 |
| `tracestate` 保留 tracestate、丟棄敏感 baggage，不轉發 user token | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | 「trace ID 相同、span IDs 不同、保留 tracestate、丟棄敏感 baggage」 |
| 格式錯誤的 `traceparent` 會開始新的 trace | `test_malformed_traceparent_starts_new_trace_not_rejected` | 「格式錯誤的 traceparent 會開始新的 trace，而非令呼叫失敗」 |
| 回應遺失：新 ID、相同 key、單一副作用、不含 `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | 「新的 request ID、相同操作 key、一次預訂」 |
| 沒有可用重試次數時，遺失的回應會引發 `ResponseLost` | `test_fresh_key_retry_would_double_book` | 「重試次數用盡時，遺失的回應會以 ResponseLost 呈現」 |
| 使用新的鍵會預約兩次，而重用鍵並提供新引數則會失敗 | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | 未移植 |
| 與記錄的示範輸出相符 | `test_documented_demo_output` | 不適用 |

## 本實驗不涵蓋的內容

- 真實的身份提供者、瀏覽器重新導向、PKCE、授權伺服器
  探索、用戶端註冊及重新整理權杖。
- OpenTelemetry SDK 和匯出器。本實驗會將 spans 記錄在記憶體中，讓測試
  可以對其進行斷言。
- 閘道上的回應快取。請在每個結果的 `cacheScope` 標頭
  被共用的中介快取之前檢查。
- Tasks 擴充功能、速率限制及正式環境的金鑰管理。

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`，以及
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (會拒絕無效的 `x-mcp-header` 於註冊時) 並
  `src/mcp/client/auth/utils.py` (`union_scopes` 以及
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) 並
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- 本實驗的模式遵循 `02-Security/samples/cimd-dcr-auth` 本
  儲存庫中的做法，且不作任何更改。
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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->