# 使用 Azure 規劃受 OAuth 保護的 MCP 部署

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps 用於託管容器；Azure API Management (APIM) 則是
位於其 MCP 端點前方的閘道。

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載
及雲端佈建。請先完成 [模組 02 安全性](../../02-Security/README.md),
、 [本機 OAuth 課程](README.md)、以及 [模組 09](../../09-CaseStudy/README.md).
APIM 是一個閘道，可在要求到達
後端之前進行驗證及路由；它不能取代後端的授權檢查。
跨來源資源共享 (CORS) 會控制哪些瀏覽器來源可以讀取
回應；它不能取代授權。
OpenID Connect (OIDC) 是建基於 OAuth 的身分識別層。

> [!IMPORTANT]
> 本附錄是部署設計檢查清單，並非經測試的 Azure
> 部署步驟。本機示範未作任何修改，並未
> 準備好接受公開入口流量。本機測試並未使用 Container App、APIM 政策、外部身分
> 提供者或雲端認證。

## 你將學到

- 識別公開的 MCP 資源及授權伺服器簽發者。
- 說明閘道和後端所需的檢查。
- 在將部署稱為已可投入生產環境前，規劃驗收測試。

## 目標版本及經測試的來源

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

請先參閱 [本機設定及 Inspector 指示](README.md)。實際的
實作才是參考依據，而非另一個設定範例：

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) 會註冊
  問候工具及僅供迴圈介面使用的 Host/和 Origin 允許清單。
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  會分開授權伺服器與資源伺服器篩選器、發布
  受保護資源中繼資料，並驗證簽發者、資源受眾及範圍。
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) 會定義
  本機簽發者、資源及連接埠。
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  會測試本機權杖簽發、中繼資料、已驗證的 MCP 呼叫及
  傳輸拒絕案例。
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  會檢查用戶端設定，並拒絕錯誤的 JWT 簽發者及受眾。

這些測試不能證明閘道會保留相同的行為。
本練習不會提供可部署的 APIM 政策。

## 選擇公開資源及簽發者

「 <strong>簽發者</strong> 」用以識別簽署權杖的授權伺服器。
「 <strong>資源受眾</strong> 」用以識別權杖可存取的 API。用戶端 ID
用以識別呼叫應用程式；它並非 MCP 資源受眾。

例如，以下是設計用的佔位值，並非已部署的端點：

| 設定 | 範例 | 必須一致的項目 |
|---|---|---|
| 公開 MCP 資源 | `https://mcp.example.com/mcp` | 用戶端的 `resource` 參數、JWT 受眾、APIM 受眾檢查及後端受眾檢查 |
| 授權伺服器簽發者 | `https://login.example.com/tenant` | 提供者中繼資料、JWT 簽發者、APIM 信任及後端信任 |
| 必要權限 | `mcp.access` | 權杖權限以及閘道和/後端授權規則 |
| 受保護資源中繼資料 | MCP 挑戰所公布的公開 HTTPS URL | 中繼資料的 `resource` 是公開 MCP 資源； `authorization_servers` 則列出受信任的簽發者 |

即使 APIM 連接至不同的私人後端主機名稱，仍應使用公開 MCP 資源 URI 作為受眾。請保持這些值一致，不要
放寬驗證，改為接受用戶端 ID 或其他無關 API 的權杖。
範例使用本機用戶端認證授權、記憶體內的用戶端登錄檔

及於啟動時產生的簽署金鑰。變更
或 `DEMO_OAUTH_ISSUER` 會變更示範位址；但不會整合外部
`DEMO_OAUTH_RESOURCE` 身分提供者、保存金鑰或設定生產環境信任。
在部署前，請實作並驗證專用的授權伺服器

整合方案，並採用持久化金鑰輪換及認證管理。
互動式用戶端需要使用 PKCE 的 OAuth 2.1 授權碼流程、
授權回應簽發者驗證，以及最新的用戶端註冊
要求；應優先使用 CIMD，而非已棄用的 DCR。本機機器對機器
示範並未實作這些互動流程。請遵循
目前的 MCP 授權要求
[。](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 準備 Container App 邊界

此自訂 Java 伺服器應使用獨立的容器應用程式。託管容器
不會自動加入或升級 MCP 授權。

1. 使用 [README](README.md)在本機建置及驗證專案，然後
   在具備 Docker 的環境中建置 [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) 。本機 Maven 測試並未涵蓋容器
   執行。
2. 規劃將入口目標連接埠設為 **8081**, 以配合此範例。其預設值
   `SERVER_ADDRESS=127.0.0.1` 無法透過容器連接埠轉送存取。
   在容器內繫結至 `SERVER_ADDRESS=0.0.0.0` 是入口流量所必需，
   但這不代表應用程式已準備好供公開使用。
3. 保留 SDK 標頭驗證器。將僅供本機使用的允許清單，改為使用
   經審核且明確列出的後端/閘道 Host 值及核准的瀏覽器 Origin
   以配合所選拓撲。不要移除驗證，也不要使用不受限制的
   萬用字元來令路由生效。只信任來自你控制的
   閘道所轉送的標頭。
4. 優先使用 APIM 可連接的私人後端，或將後端入口限制於
   指定的閘道網絡。不要只為簡化閘道設定，就讓 Container App 可從公開網絡
   存取。
5. 在公開邊界要求使用 HTTPS，並驗證後端 TLS 憑證。
   將認證儲存在受管理的密碼或 Key Vault 中，不要放在映像層、
   命令或原始碼檔案內。
6. 在增加複本前，先解決金鑰持久性及提供者整合問題。
   未修改的示範中，每個程序各自使用的簽署金鑰並非共用的身分
   服務，而且會在重新啟動時變更。

如需支援的託管及入口選項，請參閱
[Container Apps 上的 MCP](https://learn.microsoft.com/azure/container-apps/mcp-overview)
及 [Container Apps 入口](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## 設定 APIM 邊界

使用 APIM 保護及路由現有的 MCP HTTP 端點。不要假設
啟用受管理的 MCP 功能便會升級後端協定。

**在兩個邊界都進行驗證.** 設定適當的權杖驗證
政策，在路由工具要求前檢查受信任的簽章、簽發者、有效期、公開 MCP 受眾
及必要權限。配合提供者實際使用的範圍或應用程式權限宣告格式。即使 APIM 已驗證相同要求，仍須保留後端 JWT 及
權限驗證。
APIM 的

政策可使用提供者的 OpenID Connect 探索 `validate-jwt` 文件來尋找簽署金鑰。使用實際提供者支援的中繼資料
及金鑰輪換設定。此示範並未啟用 OIDC 探索：
不要假設
存在，也不要將 `/.well-known/openid-configuration` 授權伺服器探索與 MCP 受保護資源中繼資料混為一談。
確保探索端點可供存取

**路由受保護資源中繼資料時，不要.** 要求用戶端必須先提供正嘗試取得的存取權杖。保留 401
挑戰及其
`WWW-Authenticate` URL。此挑戰 `resource_metadata` 及中繼資料必須包含可存取的公開 HTTPS URL，而非迴圈介面或
私人容器位址。如果 APIM 在要求到達後端前便拒絕要求，
APIM 本身發出的 401 必須提供適當的中繼資料挑戰。
讓授權伺服器探索及權杖端點不受 MCP 工具
路由的存取權杖要求限制；不過，權杖端點仍須使用其
提供者所要求的用戶端驗證。
本機整合示範會以本機簽發者建立中繼資料挑戰，

因為兩個角色共用同一個來源。將授權伺服器
與 MCP 資源分開時，必須調整該邏輯，並透過
閘道進行測試；單靠變更位址屬性並不足夠。
保留協定

**轉送 POST.** 、包括 `/mcp`在內的 JSON 主體、每個要求的
以及 `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`必要的內容協商標頭。保留 JSON-RPC 錯誤及串流
POST 回應；不要以登入 HTML 取代回應、緩衝進度直至
完成，或設定不合適的逾時。不要加入啟動交握、
工作階段標頭或可恢復的 GET 傳輸。不要在呼叫者之間共用快取已驗證的
MCP 結果。
不要轉送無關的權杖

**同一個綁定至 MCP 資源的 bearer.** 權杖可經 APIM 轉送至其 MCP 後端，並由後端再次驗證。
這是為單一邏輯資源進行的閘道轉送，並不代表可以接受
為其他 API 簽發的權杖，或將其轉送至下游服務。應為下游呼叫取得
另行授權且目標正確的認證。
絕不可停用後端驗證或取代受眾檢查，以令權杖
獲得接受。
請參閱

在 APIM 中保護 MCP 存取 [及](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
validate-jwt 政策參考 [。](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## 部署驗收檢查清單

請針對公開閘道執行以下檢查，並記錄實際使用的命令
及輸出，然後才將部署描述為運作正常：

- 缺少權杖時會回傳 401，並附上可存取的受保護資源中繼資料
  挑戰；中繼資料會識別公開資源及受信任的簽發者。
- APIM 和後端都會拒絕錯誤的簽發者、受眾、權限、過期權杖
  及無效簽章。沒有任何替代路由可以略過檢查。
- 已獲授權且使用目前協定的用戶端可探索伺服器、列出並呼叫
  `hello`，並透過 APIM 收到預期的問候回應。
- 原始回應會保留 `resultType`；不支援的版本會被拒絕；
  Origin/Host 保護及只允許 POST 的行為仍然有效。
- 如有使用串流，進度及完成狀態均會保留。閘道快取、
  CORS、錯誤政策及逾時不會改變 MCP 合約。
- 重新啟動、簽署金鑰輪換及複本測試均會保留預期的
  授權行為，且不會在記錄中暴露權杖。

本機 Java 及 Inspector 的測試結果只適用於本機範例，不能
證明 Azure 部署的行為。請根據你實際設定的部署，驗證 Azure 資源、路由、政策、
提供者信任及部署成本。

## 檢查及下一步

如果閘道驗證了權杖，後端是否可以略過自身的受眾及
權限檢查？不可以。請在兩個邊界套用並驗證授權。
本附錄是設計練習，並非部署步驟。返回
[進階主題索引](../README.md) ，選擇另一個階段 5 主題。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->