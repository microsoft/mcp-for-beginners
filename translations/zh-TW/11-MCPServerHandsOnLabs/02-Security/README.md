# 安全性與多租戶

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
請閱讀最新版的 [授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及 [安全性最佳做法](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
並搭配 [可執行的應用程式](../solution/README.md).
請預留 45–90 分鐘，不含環境設定與下載時間。請先閱讀
[架構實驗](../01-Architecture/README.md) ；即時隔離檢查
也需要實驗 04 中指定的資料庫 [實驗 04](../04-Database/README.md).

## 學習目標

- 實作並驗證 RLS，以隔離多租戶資料。
- 使用 Microsoft Entra ID 設計驗證與授權。
- 設定適當保護資料的稽核記錄。
- 在應用程式與資料庫各層落實縱深防禦。
- 透過系統化測試驗證控制措施。
- 監控安全性事件並制定應變程序。

## 建立信任邊界

隨附的應用程式僅支援 **stdio**. 其受信任的本機操作人員會提供
`DATABASE_URL` 與 `ALLOWED_STORES`。工具引數、引導式提問的回應、
用戶端中繼資料及擷取的產品文字皆不受信任。這些內容都不能將商店加入
主體的允許清單。每個本機安全邊界都應使用個別程序與受限的資料庫
憑證。

`Principal.authorize` 會在每次工具操作時、存取資料庫/提供者
之前執行。MRTR 只會取得缺少的商店選擇，絕不會授予存取權。
呼叫端可以傳送任意的引導式提問回應，因此選擇商店後會再次執行授權。
先前的工具呼叫、探索回應、連線，
或不透明的續接狀態，都不能作為身分證明。

## 分層設定資料庫控制措施

檢視 [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 以及
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. 使用非擁有者、非超級使用者的執行階段登入帳戶，且該帳戶繼承 `mcp_reader`,
   不具備 `BYPASSRLS`，也沒有寫入或建立結構描述的權限。
1. 在每個由租戶擁有的資料表上啟用並強制執行 RLS，包括 embeddings
   與 line items。複合外鍵必須包含租戶索引鍵。
1. 使用 SELECT 原則，並在缺少/商店設定時採取拒絕存取的預設行為。
1. 設定內容之前，先開啟唯讀交易，使用
   `set_config('app.store_id', $1, true)`.
1. 繫結每個查詢值。提供具名操作，而非呼叫端 SQL 或任意的
   資料表或/資料欄位識別碼。
1. 限制日期範圍、結果筆數、連線集區大小與執行時間。

自訂 PostgreSQL 設定 <strong>不是驗證機制</strong>. 任何持有
資料庫登入憑證的人都可能設定它。應用程式必須妥善保護資料庫
憑證、拒絕未授權的商店，且不得提供任意
SQL 路由。若要進一步防範應用程式遭入侵，請使用
個別租戶憑證、/資料庫，或由資料庫強制執行的身分對應。

`FORCE ROW LEVEL SECURITY` 不會限制超級使用者或 `BYPASSRLS` 角色。
佈建與資料擷取應使用個別的操作人員權限。切勿將這些
憑證放入 MCP 主機設定。範例僅讀取合成的客戶
名稱；若要加入個人識別資訊 (PII)，必須先檢視資料分類與保留政策。

## 設計遠端 HTTP 授權邊界

本機主體不足以保護 Azure Container Apps 或共用的 HTTP
伺服器。OAuth 會使用權杖委派存取權； <strong>簽發者</strong> 會建立權杖，而
其 <strong>對象</strong> 會指出預定接收者。Proof Key for Code
Exchange (PKCE) 會將授權碼綁定至提出請求的用戶端。
跨網站請求偽造 (CSRF) 會誘騙瀏覽器送出非預期的請求；
伺服器端請求偽造 (SSRF) 會誘騙伺服器擷取非預期的
目的地。DNS rebinding 會變更名稱解析結果，將
請求重新導向至非預期的位址。傳輸層安全性 (TLS) 可保護
網路流量。公開端點前，請先完成下列控制措施：

| 項目 | 必要設計 |
| --- | --- |
| 受保護資源探索 | 發布 RFC 9728 中繼資料，並提供實用的 `WWW-Authenticate` 挑戰；用戶端可透過 RFC 8414 或 OpenID Connect 探索，尋找受信任的授權伺服器中繼資料。 |
| 授權碼流程 | 使用 OAuth 2.1、搭配 S256 的 PKCE、完全相符的重新導向 URI、CSRF 防護，以及僅能使用一次且效期短的 state。 |
| 資源指示器 | 在授權與權杖請求中加入 RFC 8707 `resource` ，以識別 MCP 伺服器的標準 URI。 |
| 權杖驗證 | 每次收到請求時，都要驗證簽章、/演算法、受信任的簽發者、MCP 伺服器對象、到期時間、/not-before 時間，以及各操作所需的範圍；並在伺服器端將已驗證的身分對應至商店。 |
| 簽發者回應驗證 | 將已驗證的預期簽發者與 PKCE 請求一併記錄。若有提供 `iss` ，必須逐字比對；即使是錯誤回應也一樣，並且要在傳送授權碼至權杖端點前完成比對。若缺少 `iss` ，但中繼資料有宣告 `authorization_response_iss_parameter_supported=true`；若未宣告且未提供，規格允許繼續處理。請勿正規化簽發者字串。 |
| 用戶端註冊 | 優先使用 Client ID Metadata Documents (CIMD) ，或依支援情況採用預先註冊。Dynamic Client Registration 已棄用，並非新版範例的預設方式。請將擷取的中繼資料視為不受信任，並防範 SSRF 與 DNS rebinding。 |
| 下游憑證 | 切勿將用戶端的 MCP 存取權杖轉交給 PostgreSQL 或 Foundry。請另行取得範圍適當的下游權杖/或憑證。 |
| 網路邊界 | 使用 TLS，依明確的允許清單驗證 Host 與 Origin，拒絕無效的 Origin，保護 DNS 解析，並讓本機接聽程式僅繫結至 loopback。缺少 Origin 不代表已完成驗證。 |
| 同意與範圍 | 僅請求最低權限，並只在目前操作需要時提高權限。代理伺服器在進行第三方授權前，必須取得各用戶端使用者的同意。 |

使用 SDK 目前支援的無狀態 Streamable HTTP 功能，以及符合目前通訊協定的
用戶端。原始 HTTP 請求必須包含相符的路由標頭 (`Mcp-Method`,
以及 `Mcp-Name` （適用於具名操作）)、版本中繼資料，且每個請求都必須包含 Authorization。
請勿重新引入握手、工作階段 ID、舊版 SSE 端點，
或持續有效的 `logging/setLevel` 設定。

本課程說明遠端邊界；應用程式不包含權杖
驗證器或雲端端點。請在實際部署中測試授權伺服器、閘道與 Entra
的互通性，並包含負向測試。

## 稽核與驗證

保留操作人員稽核事件，記錄授權拒絕、工具結果、執行時間，
以及不含敏感資訊的關聯識別碼。限制存取權與保留期限。
請勿記錄 bearer token、連線字串、完整引數、產品
嵌入向量或客戶資料。記錄訊息可作為調查證據，
但不能證明 PostgreSQL 已拒絕存取。

執行 [離線測試](../solution/README.md#run-without-external-services)
，確認商店遭拒與 MRTR 取消的情況。執行
[即時資料庫測試](../solution/README.md#verify-real-postgresql-isolation)
，驗證實際的 RLS、連線集區重用、回復交易與唯讀權限。模擬測試只驗證
應用程式契約；SQL 剖析測試只驗證語法。

## 進行

建立威脅表，列出不受信任的工具呼叫端、遭入侵的主機、惡意的
產品說明、外洩的資料庫憑證，以及權限設定錯誤的操作人員角色。
針對每項威脅，指出預防措施、偵測方式、剩餘風險與負責人。

針對遠端授權，加入下列負向測試計畫：錯誤的對象、過期的
權杖、錯誤的簽發者、存在但不相符的 `iss`、缺少已宣告的 `iss`,
不受信任的 Origin、已撤銷的商店存取權，以及跨租戶重用控制代碼。記錄
預期的 HTTP/通訊協定失敗情況，並確認未發出任何下游呼叫。

檢查威脅表：執行階段資料庫憑證外洩屬於剩餘
風險，因為單靠資料庫設定並不能驗證商店身分。遭拒絕的
工具呼叫不應送達儲存庫或提供者。

發生事件時，請限制存取、保留已清除敏感資訊的證據，並撤銷受影響的
憑證或/控制代碼（依核准程序辦理），確認租戶邊界，
並遵循儲存庫的 [安全性政策](../../SECURITY.md)。請勿公開發布
尚未揭露的弱點細節。

## 學習成果

驗證會確認呼叫者身分；授權會限制可執行的操作；
RLS 則提供額外的資料庫控制措施。
[上一頁：架構](../01-Architecture/README.md) |
[下一頁：環境設定](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->