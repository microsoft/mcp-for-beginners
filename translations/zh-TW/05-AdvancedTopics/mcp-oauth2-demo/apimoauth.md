# 使用 Azure 規劃受 OAuth 保護的 MCP 部署

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps 負責託管容器；Azure API Management (APIM) 則是
位於 MCP 端點前方的閘道。

**第 5 階段 · 進階 · 預估 60–120 分鐘**, 不含設定、下載及
雲端佈建。請先完成 [模組 02 安全性](../../02-Security/README.md),
、 [本機 OAuth 課程](README.md)，以及 [模組 09](../../09-CaseStudy/README.md).
APIM 是一個閘道，可在要求抵達
後端之前進行驗證和路由；它不會取代後端的授權檢查。
跨來源資源共用 (CORS) 會控管哪些瀏覽器來源可以讀取
回應；它不能取代授權。
OpenID Connect (OIDC) 是建構於 OAuth 之上的身分識別層。

> [!IMPORTANT]
> 本附錄是部署設計檢查清單，並非經過測試的 Azure
> 部署操作指南。未變更的本機示範尚未
> 準備好接受公開輸入流量。本機測試未使用 Container App、APIM 原則、外部身分
> 提供者或雲端憑證。

## 您將學到

- 辨識公開的 MCP 資源和授權伺服器簽發者。
- 說明閘道和後端所需的檢查。
- 在宣稱部署已可供正式環境使用之前，規劃驗收測試。

## 目標版本和已測試的來源

| 元件 | 目標 |
|---|---|
| MCP 規範 | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | 請參閱 [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Inspector 使用的 Node.js | 26.14.0 |

請從 [本機設定和 Inspector 說明](README.md)開始。實際的
實作才是參考依據，而非另一份組態範例：

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) 會註冊
  問候工具和迴路介面的 Host/與 Origin 允許清單。
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  會區分授權伺服器和資源伺服器篩選器、發布
  受保護資源中繼資料，並驗證簽發者、資源對象和範圍。
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) 會定義
  本機簽發者、資源和連接埠。
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  會測試本機權杖簽發、中繼資料、經驗證的 MCP 呼叫，以及
  傳輸拒絕案例。
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  會檢查用戶端組態，並拒絕錯誤的 JWT 簽發者和對象。

這些測試無法證明閘道會保留相同的行為。
本練習未提供可部署的 APIM 原則。

## 選擇公開資源和簽發者

「 <strong>簽發者</strong> 」用來識別簽署權杖的授權伺服器。
「 <strong>資源對象</strong> 」用來識別權杖可存取的 API。用戶端 ID
用來識別呼叫端應用程式；它不是 MCP 資源對象。

例如，下列項目是設計用的佔位值，並非已部署的端點：

| 設定 | 範例 | 必要的一致性約定 |
|---|---|---|
| 公開 MCP 資源 | `https://mcp.example.com/mcp` | 用戶端的 `resource` 參數、JWT 對象、APIM 對象檢查和後端對象檢查 |
| 授權伺服器簽發者 | `https://login.example.com/tenant` | 提供者中繼資料、JWT 簽發者、APIM 信任設定和後端信任設定 |
| 必要權限 | `mcp.access` | 權杖權限，以及閘道和/後端授權規則 |
| 受保護資源中繼資料 | MCP 挑戰中公布的公開 HTTPS URL | 中繼資料的 `resource` 是公開 MCP 資源； `authorization_servers` 則是受信任的簽發者 |

即使 APIM 連線至不同的私人後端主機名稱，也要使用公開 MCP 資源 URI 作為對象。
請讓這些值保持一致，不要
放寬驗證，以接受用戶端 ID 或其他 API 的權杖。

範例使用本機用戶端憑證授權、記憶體內的用戶端登錄，以及
啟動時產生的簽署金鑰。變更 `DEMO_OAUTH_ISSUER` 或
`DEMO_OAUTH_RESOURCE` 會變更示範位址；但不會整合外部
身分識別提供者、保存金鑰或設定正式環境信任。

正式環境部署前，請先實作並驗證專用的授權伺服器
整合，並加入持續性的金鑰輪替和憑證管理。互動式用戶端需要使用含
PKCE 的 OAuth 2.1 授權碼流程、授權回應簽發者驗證，以及符合目前用戶端註冊
要求的設定，並優先採用 CIMD，而非已棄用的 DCR。本機機器對機器
示範未實作這些互動流程。請遵循
目前的 MCP 授權要求
[。](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 準備 Container App 邊界

請為這個自訂 Java 伺服器使用獨立的容器應用程式。託管容器
不會自動加入或升級 MCP 授權。

1. 請依照 [README](README.md)在本機建置並驗證專案，接著
   在具備 Docker 的環境中建置 [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) 。容器
   執行不在本機 Maven 測試的涵蓋範圍內。
2. 規劃將輸入流量目標連接埠設為 **8081**, 以符合此範例。其預設值
   `SERVER_ADDRESS=127.0.0.1` 無法透過容器連接埠轉送連線。
   在容器內繫結至 `SERVER_ADDRESS=0.0.0.0` 是輸入流量所
   必需的，但這並不代表應用程式已準備好供公開使用。
3. 保留 SDK 標頭驗證器。將僅供本機使用的允許清單替換為
   經審查且明確列出的後端/閘道 Host 值，以及核准的瀏覽器 Origin
   以符合所選拓撲。不要移除驗證，也不要使用不受限制的
   萬用字元來讓路由運作。只有信任由你控管的
   閘道所轉送的標頭。
4. 優先採用 APIM 可連線的私人後端，或將後端輸入流量限制在
   預期的閘道網路。不要僅為了簡化閘道設定，就讓 Container App
   可從公用網路連線。
5. 在公開邊界要求使用 HTTPS，並驗證後端 TLS 憑證。
   請將憑證存放在受控祕密或 Key Vault 中，而非映像層、
   命令或原始程式檔。
6. 在增加複本之前，先解決金鑰持續性和提供者整合問題。
   未變更的示範使用各程序各自的簽署金鑰，這些金鑰並非共用的身分識別
   服務，且會在重新啟動時變更。

如需支援的託管和輸入流量選項，請參閱
[Container Apps 上的 MCP](https://learn.microsoft.com/azure/container-apps/mcp-overview)
和 [Container Apps 輸入流量](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## 設定 APIM 邊界

使用 APIM 保護並路由現有的 MCP HTTP 端點。不要假設
啟用受控 MCP 功能就會升級後端通訊協定。

**在兩個邊界都進行驗證.** 設定適當的權杖驗證
原則，在路由工具要求之前檢查受信任的簽章、簽發者、到期時間、公開 MCP 對象
和必要權限。依據提供者實際使用的範圍或應用程式權限宣告格式進行比對。即使 APIM 已驗證同一項要求，仍要保留後端 JWT 和
權限驗證。
仍須啟用。

APIM 的 `validate-jwt` 原則可使用提供者的 OpenID Connect 探索
文件來尋找簽署金鑰。請使用實際提供者支援的中繼資料
和金鑰輪替設定。此示範未啟用 OIDC 探索：
不要假設 `/.well-known/openid-configuration` 存在，也不要將
授權伺服器探索與 MCP 受保護資源中繼資料混為一談。

**確保探索功能可供存取.** 路由受保護資源中繼資料時，不要
要求用戶端正在嘗試取得的存取權杖。保留 401
`WWW-Authenticate` 挑戰及其中的 `resource_metadata` URL。挑戰
和中繼資料都必須包含可連線的公開 HTTPS URL，而不是迴路介面或
私人容器位址。如果 APIM 在要求抵達
後端之前就拒絕要求，APIM 自行回傳的 401 必須提供適當的中繼資料挑戰。
將授權伺服器探索和權杖端點排除在 MCP 工具
路由的存取權杖要求之外；權杖端點仍須使用其
提供者要求的用戶端驗證。

組合式本機示範會使用本機簽發者來建立中繼資料挑戰，
因為兩個角色共用同一個來源。若要將授權伺服器
與 MCP 資源分開，必須調整該邏輯，並透過閘道進行測試；
只變更位址屬性並不足夠。

**保留通訊協定行為.** 轉送 POST `/mcp`、包含
每個要求 `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`的 JSON 本文，以及
必要的內容交涉標頭。保留 JSON-RPC 錯誤和串流
POST 回應；不要以登入 HTML 取代回應、等到完成才緩衝進度，
或設定不合適的逾時。不要加入啟動交握、
工作階段標頭或可恢復的 GET 傳輸。不要在呼叫端之間共用快取已驗證的
MCP 結果。

**不要轉送不相關的權杖.** 同一個以 MCP 資源為對象的 Bearer
權杖可以經由 APIM 傳送至其 MCP 後端，並在後端再次驗證。
這是針對同一邏輯資源的閘道轉送，不代表可以接受
為其他 API 簽發的權杖，或將權杖轉送至下游服務。取得
具備個別授權且目標正確的憑證，以呼叫下游服務。
絕不可停用後端驗證或取代對象檢查，
只為了讓權杖通過驗證。

請參閱 [在 APIM 中保護 MCP 存取](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
和 [validate-jwt 原則參考](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## 部署驗收檢查清單

請針對公開閘道執行下列檢查，並在宣稱部署正常運作之前記錄實際使用的命令
和輸出：

- 缺少權杖時應回傳 401，並附上可連線的受保護資源中繼資料
  挑戰；中繼資料須指出公開資源和受信任的簽發者。
- 錯誤的簽發者、對象、權限、過期權杖和無效簽章
  都會遭 APIM 和後端拒絕。沒有任何其他路由可以略過檢查。
- 已授權且使用目前通訊協定的用戶端可探索伺服器、列出並呼叫
  `hello`，且經由 APIM 收到預期的問候訊息。
- 原始回應會保留 `resultType`；不支援的版本會遭拒絕；
  Origin/和 Host 保護措施，以及僅允許 POST 的行為仍然有效。
- 若使用串流，必須保留進度和完成狀態。閘道快取、
  CORS、錯誤原則和逾時不會改變 MCP 契約。
- 重新啟動、簽署金鑰輪替和複本測試會維持預期的
  授權行為，且不會在記錄中暴露權杖。

本機 Java 和 Inspector 的測試結果僅適用於本機範例，不能
證明 Azure 部署的行為。請依據你自行設定的部署，驗證 Azure 資源、路由、原則、
提供者信任設定和部署成本。

## 檢查與下一步

如果閘道驗證了權杖，後端可以略過自己的對象和
權限檢查嗎？不可以。請在兩個邊界都套用並驗證授權。
本附錄是設計練習，不是部署操作指南。請返回
[進階主題索引](../README.md) 以選擇其他第 5 階段主題。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->