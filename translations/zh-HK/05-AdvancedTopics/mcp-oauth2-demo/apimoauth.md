# 使用 Azure 規劃受 OAuth 保護的 MCP 部署

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps 負責託管容器；Azure API Management (APIM) 則是
位於其 MCP 端點前方的閘道。

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載及
雲端佈建。請先完成 [模組 02 安全性](../../02-Security/README.md),
、 [本機 OAuth 課程](README.md)，以及 [模組 09](../../09-CaseStudy/README.md).
APIM 是一個閘道，可在要求到達
後端之前進行驗證和路由；它不會取代後端的授權檢查。
跨來源資源共享 (CORS) 用來控制哪些瀏覽器來源可以讀取
回應；它不能取代授權。
OpenID Connect (OIDC) 是建基於 OAuth 的身分識別層。

> [!IMPORTANT]
> 本附錄是一份部署設計檢查清單，並非經測試的 Azure
> 部署指南。未作修改的本機示範並未
> 準備好接受公開輸入流量。本機測試並未測試任何 Container App、APIM 政策、外部身分識別
> 提供者或雲端認證。

## 你將學到

- 識別公開 MCP 資源和授權伺服器簽發者。
- 說明閘道和後端所需的檢查。
- 在宣稱部署已可供正式使用之前，規劃驗收測試。

## 目標版本和已測試來源

| 元件 | 目標版本 |
|---|---|
| MCP 規格 | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | 請參閱 [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Inspector 所用的 Node.js | 26.14.0 |

請先參閱 [本機設定和 Inspector 指示](README.md)。實際的
實作才是參考依據，而非另一個設定範例：

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) 會註冊
  問候工具和迴圈位址 Host/來源允許清單。
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  會分開授權伺服器和資源伺服器篩選器、發布
  受保護資源中繼資料，並驗證簽發者、資源受眾和範圍。
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) 會定義
  本機簽發者、資源和連接埠。
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  會測試本機權杖簽發、中繼資料、已驗證的 MCP 呼叫，以及
  傳輸拒絕案例。
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  會檢查用戶端設定，並拒絕錯誤的 JWT 簽發者和受眾。

這些測試無法證明閘道會保留相同的行為。
本練習不會提供可部署的 APIM 政策。

## 選擇公開資源和簽發者

「 <strong>簽發者</strong> 」用來識別簽署權杖的授權伺服器。
「 <strong>資源受眾</strong> 」用來識別權杖可存取的 API。用戶端 ID
用來識別發出呼叫的應用程式；它不是 MCP 資源受眾。

例如，以下只是設計佔位值，並非已部署的端點：

| 設定 | 範例 | 必須一致的項目 |
|---|---|---|
| 公開 MCP 資源 | `https://mcp.example.com/mcp` | 用戶端的 `resource` 參數、JWT 受眾、APIM 受眾檢查和後端受眾檢查 |
| 授權伺服器簽發者 | `https://login.example.com/tenant` | 提供者中繼資料、JWT 簽發者、APIM 信任和後端信任 |
| 必要權限 | `mcp.access` | 權杖權限，以及閘道和/後端授權規則 |
| 受保護資源中繼資料 | MCP 挑戰中公布的公開 HTTPS URL | 中繼資料的 `resource` 是公開 MCP 資源； `authorization_servers` 則指出受信任的簽發者 |

即使 APIM 連接至不同的私人後端主機名稱，仍應使用公開 MCP 資源 URI 作為受眾。
請保持這些值一致，不要
放寬驗證，讓用戶端 ID 或不相關 API 的權杖也能通過。

範例使用本機用戶端認證授權流程、記憶體內用戶端登錄檔，
以及在啟動時產生的簽署金鑰。變更 `DEMO_OAUTH_ISSUER` 或
`DEMO_OAUTH_RESOURCE` 會變更示範位址；但不會整合外部
身分識別提供者、保存金鑰或設定正式環境信任。

在部署之前，請先實作並驗證專用的授權伺服器
整合，並具備持續的金鑰輪替和認證管理。
互動式用戶端需要使用 OAuth 2.1 授權碼流程及
PKCE、授權回應簽發者驗證，以及最新的用戶端註冊
要求，並優先採用 CIMD，而非已棄用的 DCR。本機機器對機器
示範並未實作這些互動流程。請遵循
[目前的 MCP 授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 準備 Container App 邊界

此自訂 Java 伺服器應使用獨立的容器應用程式。託管容器
不會自動加入或升級 MCP 授權。

1. 使用 [README](README.md)在本機建置並驗證專案，然後
   在具備 Docker 的環境中建置 [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) 。容器
   執行不在本機 Maven 測試涵蓋範圍內。
2. 規劃與此範例相符的輸入目標連接埠： **8081**, 其預設
   `SERVER_ADDRESS=127.0.0.1` 無法透過容器連接埠轉送存取。
   在容器內綁定至 `SERVER_ADDRESS=0.0.0.0` 是輸入流量
   所需條件，但並不代表應用程式已準備好供公開使用。
3. 保留 SDK 標頭驗證器。將僅供本機使用的允許清單，替換為
   經審核且明確指定的後端/閘道 Host 值及適用於所選拓撲的核准瀏覽器 Origin
   值。不要移除驗證，或使用不受限制的
   萬用字元來令路由正常運作。只信任來自你所控制閘道的轉送標頭。
   。
4. 優先選用 APIM 可連接的私人後端，或將後端輸入流量限制在
   指定的閘道網絡內。不要只為了簡化閘道設定，便讓 Container App
   可從公網存取。
5. 在公開邊界強制使用 HTTPS，並驗證後端 TLS 憑證。
   將認證存放在受管理的機密或 Key Vault 中，不要放在映像層、
   命令或原始程式碼檔案內。
6. 在增加複本之前，先解決金鑰持續性和提供者整合問題。
   未作修改的示範使用每個程序各自的簽署金鑰；這些金鑰不是共用的身分識別
   服務，並會在重新啟動時變更。

如需支援的託管和輸入流量選項，請參閱
[Container Apps 上的 MCP](https://learn.microsoft.com/azure/container-apps/mcp-overview)
和 [Container Apps 輸入流量](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## 設定 APIM 邊界

使用 APIM 保護並路由至現有的 MCP HTTP 端點。不要假設
啟用受管理的 MCP 功能便會升級後端通訊協定。

**在兩個邊界都進行驗證.** 設定適當的權杖驗證
政策，在路由工具要求之前檢查受信任的簽章、簽發者、到期時間、公開 MCP 受眾
和必要權限。須配合提供者實際使用的範圍或應用程式權限宣告格式。即使 APIM 已驗證相同要求，仍須保留後端 JWT 和
權限驗證。
。

APIM 的 `validate-jwt` 政策可使用提供者的 OpenID Connect 探索
文件來尋找簽署金鑰。使用實際提供者支援的中繼資料
和金鑰輪替設定。此示範不會啟用 OIDC 探索：
不要假設 `/.well-known/openid-configuration` 存在，也不要將授權伺服器探索與 MCP 受保護資源中繼資料混淆。
。

**確保探索端點可連線.** 路由受保護資源中繼資料時，不要
要求用戶端正嘗試取得的存取權杖。保留 401
`WWW-Authenticate` 挑戰及其中的 `resource_metadata` URL。該挑戰
和中繼資料必須包含可連線的公開 HTTPS URL，而非迴圈位址或
私人容器位址。如果 APIM 在要求到達後端之前便拒絕
要求，APIM 本身傳回的 401 必須提供適當的中繼資料挑戰。
授權伺服器探索和權杖端點應設於 MCP 工具
路由的存取權杖要求之外；權杖端點仍須使用其
提供者的用戶端驗證。

合併的本機示範會使用本機簽發者建立中繼資料挑戰，
因為兩個角色共用同一來源。若將授權伺服器
與 MCP 資源分開，就必須調整該邏輯並透過
閘道進行測試；只變更位址屬性並不足夠。

**保留通訊協定.** 轉送 POST `/mcp`、包括
每個要求的 `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`JSON 主體，以及
必要的內容協商標頭。保留 JSON-RPC 錯誤和串流
POST 回應，不要以登入 HTML 取代、緩衝進度直至完成，或設定不合適的逾時時間。不要新增啟動交握、
工作階段標頭或可恢復的 GET 傳輸。不要在不同呼叫者之間共用快取已驗證的
MCP 結果。
。

**不要轉送不相關的權杖.** 同一個綁定至 MCP 資源的 Bearer
權杖可以經 APIM 傳送至其 MCP 後端，並在後端再次驗證。
這是同一邏輯資源的閘道轉送，不代表可以接受
為其他 API 簽發的權杖，或將權杖轉送至下游服務。取得
另行授權且目標正確的認證，以供下游呼叫使用。
絕不要停用後端驗證，或更改受眾檢查，
來令權杖通過。

請參閱 [在 APIM 中保護 MCP 存取](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
和 [validate-jwt 政策參考](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## 部署驗收檢查清單

請在公開閘道執行以下檢查，並記錄實際使用的命令
和輸出，然後才描述部署已正常運作：

- 缺少權杖時會傳回 401，並附上可連線的受保護資源中繼資料
  挑戰；中繼資料會識別公開資源和受信任的簽發者。
- 錯誤的簽發者、受眾、權限、已過期的權杖和無效簽章
  均會被 APIM 和後端拒絕。沒有其他路徑可以略過檢查。
- 獲授權且使用目前通訊協定的用戶端可探索伺服器、列出及呼叫
  `hello`，並透過 APIM 收到預期的問候訊息。
- 原始回應會保留 `resultType`；不支援的版本會被拒絕；
  Origin/和 Host 保護措施及只允許 POST 的行為仍然有效。
- 如有使用串流，進度和完成狀態均會保留。閘道快取、
  CORS、錯誤政策和逾時設定不會改變 MCP 合約。
- 重新啟動、簽署金鑰輪替和複本測試均能保留預期的
  授權行為，且不會在記錄中暴露權杖。

本機 Java 和 Inspector 的結果只適用於本機範例；並不能
證明 Azure 部署行為。請根據你自行設定的部署，驗證 Azure 資源、路由、政策、
提供者信任和部署成本。

## 檢查及下一步

如果閘道驗證了權杖，後端是否可以略過本身的受眾和
權限檢查？不可以。請在兩個邊界套用並驗證授權。
本附錄是設計練習，而非部署指南。請返回
[進階主題索引](../README.md) ，選擇另一個階段 5 主題。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->