# 使用 Azure 規劃受 OAuth 保護的 MCP 部署

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps 用來託管容器；Azure API Management (APIM) 則是位於其 MCP 端點前方的
閘道。

**第 5 階段 · 進階 · 預估 60–120 分鐘**, 不含設定、下載
和雲端佈建。請先完成 [模組 02：安全性](../../02-Security/README.md),
、 [本機 OAuth 課程](README.md)，以及 [模組 09](../../09-CaseStudy/README.md).
APIM 是一個閘道，可在要求抵達
後端之前先驗證並路由要求；它無法取代後端的授權檢查。
跨來源資源共享 (CORS) 會控制哪些瀏覽器來源可以讀取
回應；它不能取代授權。
OpenID Connect (OIDC) 是建構於 OAuth 之上的身分識別層。

> [!IMPORTANT]
> 本附錄是部署設計檢查清單，並非經過測試的 Azure
> 部署操作指南。未經修改的本機示範尚未
> 準備好接受公開入口流量。本機測試未使用任何 Container App、APIM 原則、外部身分識別
> 提供者或雲端認證。

## 您將學到什麼

- 找出公開 MCP 資源及授權伺服器簽發者。
- 說明閘道和後端所需的檢查。
- 在宣稱部署已可供正式環境使用前，規劃驗收測試。

## 目標版本與已測試的來源

| 元件 | 目標 |
|---|---|
| MCP 規格 | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | 請參閱 [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Inspector 使用的 Node.js | 26.14.0 |

請從 [本機設定與 Inspector 操作說明](README.md)開始。實際的
實作才是參考依據，而不是另一個設定範例：

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) 會註冊
  問候工具與迴路介面 Host/和 Origin 允許清單。
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  會區分授權伺服器與資源伺服器篩選器、發布
  受保護資源中繼資料，並驗證簽發者、資源對象與範圍。
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) 會定義
  本機簽發者、資源與連接埠。
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  會測試本機權杖簽發、中繼資料、已驗證的 MCP 呼叫，以及
  傳輸拒絕案例。
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  會檢查用戶端設定，並拒絕錯誤的 JWT 簽發者與對象。

這些測試無法證明閘道會保留相同行為。
本練習未提供可部署的 APIM 原則。

## 選擇公開資源與簽發者

「 <strong>簽發者</strong> 」用來識別簽署權杖的授權伺服器。
「 <strong>資源對象</strong> 」用來識別權杖可存取的 API。用戶端 ID
則用來識別呼叫應用程式；它不是 MCP 資源對象。

例如，下列內容是設計用的佔位值，並非已部署的端點：

| 設定 | 範例 | 必須一致的項目 |
|---|---|---|
| 公開 MCP 資源 | `https://mcp.example.com/mcp` | 用戶端的 `resource` 參數、JWT 對象、APIM 對象檢查及後端對象檢查 |
| 授權伺服器簽發者 | `https://login.example.com/tenant` | 提供者中繼資料、JWT 簽發者、APIM 信任設定及後端信任設定 |
| 必要權限 | `mcp.access` | 權杖權限，以及閘道和/後端授權規則 |
| 受保護資源中繼資料 | MCP 挑戰中公布的公開 HTTPS URL | 中繼資料的 `resource` 是公開 MCP 資源； `authorization_servers` 則是受信任的簽發者 |

即使 APIM 連線到不同的私人後端主機名稱，仍請使用公開 MCP 資源 URI 作為對象。不要透過
放寬驗證，允許用戶端 ID 或不相關 API 的權杖，而應讓這些值保持一致。
請保持這些值一致，不要

範例使用本機用戶端認證授權類型、記憶體內用戶端登錄，以及
在啟動時產生的簽署金鑰。變更 `DEMO_OAUTH_ISSUER` 或
`DEMO_OAUTH_RESOURCE` 會變更示範位址；但不會整合外部身分識別提供者、保存金鑰或設定正式環境信任。
不會整合外部身分識別提供者、保存金鑰或設定正式環境信任。

在部署之前，請先實作並驗證專用的授權伺服器
整合，包括持續性的金鑰輪替與認證管理。
互動式用戶端需要使用含 PKCE 的 OAuth 2.1 授權碼流程、
授權回應簽發者驗證，以及最新的用戶端註冊
要求，並優先使用 CIMD，而非已淘汰的 DCR。本機機器對機器
示範並未實作這些互動流程。請遵循
[目前的 MCP 授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 準備 Container App 邊界

請為這個自訂 Java 伺服器使用獨立的容器應用程式。託管容器
不會自動加入或升級 MCP 授權。

1. 使用 [README](README.md)在本機建置並驗證專案，接著
   在具備 Docker 的環境中建置 [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) 。容器
   執行並未涵蓋在本機 Maven 測試中。
2. 請規劃入口流量的目標連接埠為 **8081**, ，以符合此範例。其預設值
   `SERVER_ADDRESS=127.0.0.1` 無法透過容器連接埠轉送連線。
   在容器內繫結至 `SERVER_ADDRESS=0.0.0.0` 是入口流量
   所需條件，但不代表應用程式已準備好供公開使用。
3. 保留 SDK 標頭驗證器。請以
   經審查且明確指定的後端/閘道 Host 值及核准的瀏覽器 Origin
   允許清單，取代僅供本機使用的允許清單，並配合所選拓撲設定。不要移除驗證，也不要使用不受限制的
   萬用字元來讓路由運作。只有來自你控制的
   閘道，才可信任轉送標頭。
4. 優先使用 APIM 可連線的私人後端，或將後端入口流量限制在
   預期的閘道網路。不要只為了簡化閘道設定，就讓 Container App 可從公開網路
   連線。
5. 在公開邊界要求 HTTPS，並驗證後端 TLS 憑證。
   將認證存放於受控祕密或 Key Vault 中，不要放在映像層、
   命令或原始程式檔中。
6. 新增複本之前，先解決金鑰保存與提供者整合問題。
   未經修改的示範使用每個程序各自的簽署金鑰；這些金鑰不是共用的身分識別
   服務，並且會在重新啟動時變更。

如需支援的託管與入口流量選項，請參閱
[Container Apps 上的 MCP](https://learn.microsoft.com/azure/container-apps/mcp-overview)
和 [Container Apps 入口流量](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## 設定 APIM 邊界

使用 APIM 保護並路由現有的 MCP HTTP 端點。不要假設
啟用受控 MCP 功能就會升級後端通訊協定。

**在兩個邊界都進行驗證.** 設定適當的權杖驗證
原則，在路由工具要求之前檢查受信任的簽章、簽發者、有效期限、公開 MCP 對象
及必要權限。請配合提供者實際使用的範圍或應用程式權限宣告格式。即使 APIM 已驗證同一個要求，仍須保留後端 JWT 與
權限驗證。
即使 APIM 已驗證同一個要求，仍須保留後端 JWT 與權限驗證。

APIM 的 `validate-jwt` 原則可使用提供者的 OpenID Connect 探索
文件來尋找簽署金鑰。請使用實際提供者支援的中繼資料
與金鑰輪替設定。此示範未啟用 OIDC 探索：
請勿假設 `/.well-known/openid-configuration` 存在，也不要將
授權伺服器探索與 MCP 受保護資源中繼資料混為一談。

**確保探索端點可連線.** 路由受保護資源中繼資料時，不要
要求用戶端正在嘗試取得的存取權杖。保留 401
`WWW-Authenticate` 挑戰及其 `resource_metadata` URL。該挑戰
及中繼資料必須包含可連線的公開 HTTPS URL，而不是迴路介面或
私人容器位址。如果 APIM 在要求抵達後端之前就拒絕要求，
APIM 本身的 401 必須提供適當的中繼資料挑戰。
授權伺服器探索與權杖端點應位於 MCP 工具
路由的存取權杖要求範圍之外；權杖端點仍須使用其
提供者要求的用戶端驗證。

合併式本機示範會使用本機簽發者建構中繼資料挑戰，
因為兩種角色共用同一個來源。若要將授權伺服器
與 MCP 資源分開，就必須調整這段邏輯，並透過
閘道進行測試；僅變更位址屬性並不足夠。

**保留通訊協定.** 轉送 POST `/mcp`，包括 JSON 主體
每個要求各自的 `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`，以及
必要的內容交涉標頭。保留 JSON-RPC 錯誤與串流式 POST
回應，不要以登入 HTML 取代，不要將進度緩衝到完成後才傳送，
也不要設定不合適的逾時。不要加入啟動交握、
工作階段標頭或可恢復的 GET 傳輸。請勿在呼叫者之間共用快取已驗證的
MCP 結果。

**不要轉送不相關的權杖.** 同一個綁定 MCP 資源的 Bearer
權杖可以經由 APIM 傳送至其 MCP 後端，並在該處再次驗證。
這是針對同一邏輯資源的閘道轉送，並不代表可以接受
為其他 API 簽發的權杖，或將該權杖轉送至下游服務。請為下游呼叫取得
經獨立授權且目標正確的認證。
絕不要停用後端驗證，也不要為了讓權杖
通過驗證而取代對象檢查。

請參閱 [在 APIM 中保護 MCP 存取](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
以及 [validate-jwt 原則參考](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## 部署驗收檢查清單

請針對公開閘道執行下列檢查，並記錄實際使用的命令
與輸出，再宣稱部署可正常運作：

- 缺少權杖時會回傳含有可連線受保護資源中繼資料
  挑戰的 401；中繼資料會識別公開資源與受信任的簽發者。
- 錯誤的簽發者、對象、權限、已過期的權杖及無效簽章
  都會由 APIM 與後端拒絕。沒有任何替代路由可略過檢查。
- 具授權且使用目前通訊協定的用戶端可探索伺服器、列出並呼叫
  `hello`，並透過 APIM 收到預期的問候訊息。
- 原始回應會保留 `resultType`；不支援的版本會遭到拒絕；
  Origin/與 Host 防護及僅允許 POST 的行為仍然有效。
- 如有使用串流，進度與完成狀態都會保留。閘道快取、
  CORS、錯誤原則與逾時不會改變 MCP 合約。
- 重新啟動、簽署金鑰輪替及複本測試都能維持預期的
  授權行為，且不會在記錄中暴露權杖。

本機 Java 與 Inspector 測試結果僅適用於本機範例；它們無法
證明 Azure 部署行為。請依據你自行設定的部署，驗證 Azure 資源、路由、原則、
提供者信任設定及部署成本。

## 檢查與下一步

如果閘道驗證了權杖，後端是否可以略過自身的對象與
權限檢查？不可以。請在兩個邊界都套用並驗證授權。
本附錄是設計練習，而非部署操作指南。請返回
[進階主題索引](../README.md) ，選擇另一個第 5 階段主題。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->