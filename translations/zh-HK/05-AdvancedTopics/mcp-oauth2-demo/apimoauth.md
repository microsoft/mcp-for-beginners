# 規劃以 OAuth 保護的 Azure MCP 部署

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps 用來託管容器；Azure API Management (APIM) 則是
位於其 MCP 端點前方的閘道。

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載、
及雲端佈建時間。請先完成 [模組 02 的安全性課程](../../02-Security/README.md),
、 [本機 OAuth 課程](README.md)，以及 [模組 09](../../09-CaseStudy/README.md).
APIM 是一個閘道，可在要求到達
後端之前先驗證並路由要求；它不會取代後端的授權檢查。
跨來源資源共享 (CORS) 會控制哪些瀏覽器來源可以讀取
回應；它不能代替授權。
OpenID Connect (OIDC) 是建基於 OAuth 的身分識別層。

> [!IMPORTANT]
> 本附錄是一份部署設計檢查清單，並非經測試的 Azure
> 部署指南。未經修改的本機示範尚未
> 準備好接受公開流量。本機測試並未測試任何 Container App、APIM 政策、外部身分識別
> 提供者或雲端憑證。

## 你將學到

- 識別公開 MCP 資源及授權伺服器簽發者。
- 說明閘道及後端所需的檢查。
- 在將部署稱為已可供正式環境使用之前，規劃驗收測試。

## 目標版本及已測試的來源

| 元件 | 目標版本 |
|---|---|
| MCP 規格 | 2026-07-28 |
| Java LTS 版本 | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | 請參閱 [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Inspector 使用的 Node.js | 26.14.0 |

請從 [本機設定及 Inspector 指示](README.md)開始。實際
實作才是參考依據，而非另一個設定範例：

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) 會註冊
  問候工具及僅限迴環介面的 Host/和 Origin 允許清單。
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  會分開授權伺服器及資源伺服器篩選器、發布
  受保護資源中繼資料，並驗證簽發者、資源 audience 及範圍。
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) 會定義
  本機簽發者、資源及連接埠。
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  會測試本機權杖簽發、中繼資料、已驗證的 MCP 呼叫及
  傳輸拒絕案例。
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  會檢查用戶端設定，並拒絕不正確的 JWT 簽發者及 audience。

這些測試並不能證明閘道會保留相同的行為。
本練習並未提供可部署的 APIM 政策。

## 選擇公開資源及簽發者

「 <strong>簽發者</strong> 」用來識別簽署權杖的授權伺服器。
「 **資源 audience** 」用來識別權杖可存取的 API。用戶端 ID
代表發出呼叫的應用程式；它不是 MCP 資源 audience。

例如，以下是設計佔位值，並非已部署的端點：

| 設定 | 範例 | 必須一致的項目 |
|---|---|---|
| 公開 MCP 資源 | `https://mcp.example.com/mcp` | 用戶端的 `resource` 參數、JWT audience、APIM audience 檢查及後端 audience 檢查 |
| 授權伺服器簽發者 | `https://login.example.com/tenant` | 提供者中繼資料、JWT 簽發者、APIM 信任及後端信任 |
| 必要權限 | `mcp.access` | 權杖權限及閘道與/後端的授權規則 |
| 受保護資源中繼資料 | MCP 挑戰所公布的公開 HTTPS URL | 中繼資料的 `resource` 是公開 MCP 資源； `authorization_servers` 則列出受信任的簽發者 |

請使用公開 MCP 資源 URI 作為 audience，即使 APIM 連接至
不同的私有後端主機名稱亦然。請保持這些值一致，不要
放寬驗證，容許用戶端 ID 或不相關 API 的權杖通過。

此範例使用本機用戶端憑證授權、記憶體內的用戶端登錄
及啟動時產生的簽署金鑰。修改 `DEMO_OAUTH_ISSUER` 或
`DEMO_OAUTH_RESOURCE` 會更改示範位址；但不會整合外部
身分識別提供者、保存金鑰或設定正式環境信任。

在部署前，請先實作並驗證專用的授權伺服器
整合，包括持久的金鑰輪換及憑證管理。互動式用戶端需要使用 OAuth 2.1 授權碼流程及
PKCE、授權回應簽發者驗證，以及現行的用戶端註冊
要求；並優先採用 CIMD，而非已棄用的 DCR。本機機器對機器
示範並未實作這些互動流程。請遵循
現行的 MCP 授權要求
[。](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 準備 Container App 邊界

請為這個自訂 Java 伺服器使用獨立的容器應用程式。託管容器
並不會自動加入或升級 MCP 授權。

1. 使用 [README](README.md)在本機建置及驗證專案，然後
   在具備 Docker 的環境中建置 [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) 。容器
   執行並不在本機 Maven 測試的涵蓋範圍內。
2. 規劃將 Ingress 目標連接埠設為 **8081**, ，以符合此範例。其預設
   `SERVER_ADDRESS=127.0.0.1` 無法透過容器連接埠轉送存取。
   在容器內使用 `SERVER_ADDRESS=0.0.0.0` 繫結是
   Ingress 所必需的，但這不代表應用程式已準備好供公眾使用。
3. 保留 SDK 標頭驗證器。請將僅供本機使用的允許清單，換成
   經審核且明確列出的後端/閘道 Host 值及核准的瀏覽器 Origin，
   以配合所選拓撲。不要移除驗證，亦不要使用不受限制的
   萬用字元來令路由運作。只信任來自
   你所控制閘道的轉送標頭。
4. 優先使用 APIM 可連線的私有後端，或將後端 Ingress 限制於
   指定的閘道網絡。不要只為了簡化閘道設定，就令 Container App 可從公眾
   網絡連線。
5. 在公開邊界要求使用 HTTPS，並驗證後端 TLS 憑證。
   將憑證存放於受管理的秘密或 Key Vault，而非映像層、
   命令或原始程式碼檔案。
6. 在增加複本之前，先解決金鑰持久性及提供者整合問題。
   未經修改的示範程式，每個程序各自使用的簽署金鑰並非共享的身分識別
   服務，而且會在重新啟動時變更。

如需了解支援的託管及 Ingress 選項，請參閱
[Container Apps 上的 MCP](https://learn.microsoft.com/azure/container-apps/mcp-overview)
及 [Container Apps Ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## 設定 APIM 邊界

使用 APIM 保護及路由現有的 MCP HTTP 端點。不要假設
啟用受管理的 MCP 功能就會升級後端通訊協定。

**在兩個邊界進行驗證.** 設定適當的權杖驗證
政策，在路由工具要求之前檢查受信任的簽章、簽發者、到期時間、公開 MCP audience
及必要權限。請配合提供者實際使用的範圍或應用程式權限宣告格式。即使 APIM 已驗證相同要求，
仍須啟用後端 JWT 及
權限驗證。

APIM 的 `validate-jwt` 政策可使用提供者的 OpenID Connect 探索
文件來尋找簽署金鑰。請使用實際提供者支援的中繼資料
及金鑰輪換設定。此示範不會啟用 OIDC 探索：
不要假設 `/.well-known/openid-configuration` 存在，亦不要將
授權伺服器探索與 MCP 受保護資源中繼資料混為一談。

**確保探索端點可連線.** 路由受保護資源中繼資料時，不要
要求用戶端正在嘗試取得的存取權杖。保留 401
`WWW-Authenticate` 挑戰及其 `resource_metadata` URL。挑戰
及中繼資料必須包含可連線的公開 HTTPS URL，而非迴環或
私有容器位址。如果 APIM 在要求到達後端之前就拒絕
要求，APIM 自身的 401 必須提供適當的中繼資料挑戰。
讓授權伺服器探索及權杖端點不受 MCP 工具
路由的存取權杖要求限制；權杖端點仍須使用其
提供者的用戶端驗證。

合併的本機示範會以本機簽發者產生中繼資料挑戰，
因為兩種角色共用同一個來源。將授權伺服器
與 MCP 資源分開時，必須調整該邏輯，並透過
閘道進行測試；只修改位址屬性並不足夠。

**保留通訊協定.** 轉送 POST `/mcp`、包含
每個要求的 `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`JSON 內文，以及
所需的內容協商標頭。保留 JSON-RPC 錯誤及串流
POST 回應；不要以登入 HTML 取代、將進度緩衝至
完成後才傳送，或設定不合適的逾時。不要加入啟動交握、
工作階段標頭或可恢復的 GET 傳輸。不要在不同呼叫者之間共用快取已驗證的
MCP 結果。

**不要轉送不相關的權杖.** 同一個受 MCP 資源綁定的 bearer
權杖可經 APIM 傳送至其 MCP 後端，並在後端再次驗證。
這是針對同一邏輯資源的閘道轉送，並不代表可以接受
為其他 API 簽發的權杖，或將權杖轉送至下游服務。請為下游呼叫取得
經獨立授權且目標正確的憑證。
切勿停用後端驗證，或取代 audience 檢查來令權杖
獲得接受。

請參閱 [在 APIM 保護 MCP 存取](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
及 [validate-jwt 政策參考](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## 部署驗收檢查清單

請針對公開閘道執行以下檢查，並記錄實際使用的命令
及輸出，然後才將部署描述為正常運作：

- 缺少權杖時會傳回 401，並附上可連線的受保護資源中繼資料
  挑戰；中繼資料會識別公開資源及受信任的簽發者。
- APIM 及後端都會拒絕錯誤的簽發者、audience、權限、已過期的權杖
  及無效簽章。沒有任何其他路由可繞過檢查。
- 已獲授權且使用現行通訊協定的用戶端，會探索伺服器、列出並呼叫
  `hello`，並透過 APIM 收到預期的問候回應。
- 原始回應會保留 `resultType`；不支援的版本會遭拒；
  Origin/Host 保護及僅限 POST 的行為仍然有效。
- 如有使用串流，進度及完成狀態會獲得保留。閘道快取、
  CORS、錯誤政策及逾時不會改變 MCP 合約。
- 重新啟動、簽署金鑰輪換及複本測試都會保留預期的
  授權行為，而且不會在日誌中暴露權杖。

本機 Java 及 Inspector 的結果只適用於本機示範；它們不能
證明 Azure 部署的行為。請根據你自行設定的部署，驗證 Azure 資源、路由、政策、
提供者信任及部署成本。

## 檢查及下一步

如果閘道已驗證權杖，後端可否略過自身的 audience 及
權限檢查？不可以。必須在兩個邊界套用並驗證授權。
本附錄是設計練習，並非部署指南。返回
[進階主題索引](../README.md) 以選擇另一個階段 5 主題。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->