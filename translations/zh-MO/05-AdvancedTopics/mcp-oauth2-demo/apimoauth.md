# 使用 Azure 規劃受 OAuth 保護的 MCP 部署

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps 負責託管容器；Azure API Management (APIM) 則是
位於其 MCP 端點前方的閘道。

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載及
雲端資源佈建。請先完成 [模組 02 安全性](../../02-Security/README.md),
、 [本機 OAuth 課程](README.md)，以及 [模組 09](../../09-CaseStudy/README.md).
APIM 是一個閘道，可在要求到達
後端前進行驗證和路由；但它不能取代後端的授權檢查。
跨來源資源共享 (CORS) 用以控制哪些瀏覽器來源可以讀取
回應；它不能取代授權。
OpenID Connect (OIDC) 是建基於 OAuth 的身分識別層。

> [!IMPORTANT]
> 本附錄是一份部署設計檢查清單，而非經測試的 Azure
> 部署操作指南。未經修改的本機示範並未
> 準備好接受公開入口流量。本機測試並未使用 Container App、APIM 政策、外部身分
> 提供者或雲端憑證。

## 你將學到甚麼

- 識別公開 MCP 資源和授權伺服器簽發者。
- 說明閘道和後端必須執行的檢查。
- 在將部署稱為已可供正式環境使用前，先規劃驗收測試。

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
| Inspector 使用的 Node.js | 26.14.0 |

請先參閱 [本機設定和 Inspector 指引](README.md)。實際的
實作才是參考依據，而非另一個設定範例：

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) 會註冊
  問候工具及迴路限定的 Host/和 Origin 允許清單。
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  會分開授權伺服器和資源伺服器篩選器、發佈
  受保護資源中繼資料，並驗證簽發者、資源受眾和範圍。
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) 會定義
  本機簽發者、資源和連接埠。
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  會測試本機權杖簽發、中繼資料、經驗證的 MCP 呼叫，以及
  傳輸拒絕情況。
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  會檢查客戶端設定，並拒絕不正確的 JWT 簽發者和受眾。

這些測試無法證明閘道會保留相同的行為。
本練習不會提供可部署的 APIM 政策。

## 選擇公開資源和簽發者

「 <strong>簽發者</strong> 」用以識別簽署權杖的授權伺服器。
「 <strong>資源受眾</strong> 」用以識別權杖可存取的 API。客戶端 ID
用以識別呼叫應用程式；它不是 MCP 資源受眾。

例如，以下只是設計佔位值，並非已部署的端點：

| 設定項目 | 範例 | 必須一致的項目 |
|---|---|---|
| 公開 MCP 資源 | `https://mcp.example.com/mcp` | 客戶端的 `resource` 參數、JWT 受眾、APIM 受眾檢查及後端受眾檢查 |
| 授權伺服器簽發者 | `https://login.example.com/tenant` | 提供者中繼資料、JWT 簽發者、APIM 信任設定及後端信任設定 |
| 所需權限 | `mcp.access` | 權杖權限，以及閘道和/後端的授權規則 |
| 受保護資源中繼資料 | MCP 挑戰中公佈的公開 HTTPS URL | 中繼資料的 `resource` 是公開 MCP 資源； `authorization_servers` 則命名受信任的簽發者 |

即使 APIM 連線至不同的私人後端主機名稱，也要使用公開 MCP 資源 URI 作為受眾。
請保持這些值一致，不要
放寬驗證以接受客戶端 ID 或其他 API 的權杖。

範例使用本機用戶端憑證授權、記憶體內的用戶端登錄，以及啟動時產生的簽署金鑰。更改
或 `DEMO_OAUTH_ISSUER` 會
`DEMO_OAUTH_RESOURCE` 更改示範的位址；但不會整合外部身分
提供者、持久保存金鑰，或設定正式環境的信任。

正式環境部署前，請先實作並驗證專用的授權伺服器
整合，並採用持久的金鑰輪換和憑證管理。
互動式客戶端需要使用含 PKCE 的 OAuth 2.1 授權碼流程、
驗證授權回應中的簽發者，並符合現行的客戶端註冊
要求；應優先採用 CIMD，而非已棄用的 DCR。本機機器對機器
示範並未實作這些互動流程。請遵循
[現行 MCP 授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 準備 Container App 邊界

此自訂 Java 伺服器應使用獨立的容器應用程式。託管容器
不會自動新增或升級 MCP 授權。

1. 請按照 [README](README.md)在本機建置並驗證專案，然後
   在具備 Docker 的環境中建置 [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) 。容器
   執行並不在本機 Maven 測試的涵蓋範圍內。
2. 請規劃將入口目標連接埠設為 **8081**, 以符合此範例。其預設
   `SERVER_ADDRESS=127.0.0.1` 無法透過容器連接埠轉送存取。
   在容器內使用 `SERVER_ADDRESS=0.0.0.0` 繫結是入口流量
   所必需的，但這並不代表應用程式已準備好供公開使用。
3. 保留 SDK 標頭驗證器。將僅供本機使用的允許清單替換為
   經審核且明確列出的後端/閘道 Host 值和核准的瀏覽器 Origin
   ，以配合所選拓撲。請勿移除驗證，也不要使用不受限制的
   萬用字元來讓路由運作。只信任來自你所控制
   閘道的轉送標頭。
4. 優先選用 APIM 可連線的私人後端，或將後端入口限制在
   預期的閘道網絡。不要只為了簡化閘道設定，便讓 Container App 公開
   可連線。
5. 在公開邊界要求使用 HTTPS，並驗證後端 TLS 憑證。
   將憑證存放在受控機密或 Key Vault 中，不要放在映像層、
   命令或原始碼檔案內。
6. 新增複本前，先解決金鑰持久性和提供者整合問題。
   未經修改的示範會為每個處理序使用不同的簽署金鑰；這些金鑰不是共用的身分
   服務，並會在重新啟動時變更。

有關支援的託管和入口選項，請參閱
[Container Apps 上的 MCP](https://learn.microsoft.com/azure/container-apps/mcp-overview)
和 [Container Apps 入口](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## 設定 APIM 邊界

使用 APIM 保護並路由現有的 MCP HTTP 端點。不要假設
啟用受管理的 MCP 功能便會升級後端協定。

**在兩個邊界都進行驗證.** 設定適當的權杖驗證
政策，在路由工具要求前檢查受信任的簽章、簽發者、到期時間、公開 MCP 受眾
和所需權限。配合提供者實際使用的範圍或應用程式權限宣告格式。即使 APIM 已驗證同一個要求，
仍要啟用後端 JWT 和
權限驗證。

APIM 的 `validate-jwt` 政策可使用提供者的 OpenID Connect 探索
文件尋找簽署金鑰。請使用實際提供者支援的中繼資料
和金鑰輪換設定。此示範並未啟用 OIDC 探索：
不要假設 `/.well-known/openid-configuration` 存在，也不要將
授權伺服器探索與 MCP 受保護資源中繼資料混淆。

**確保探索端點可供存取.** 路由受保護資源中繼資料時，不要
要求客戶端正在嘗試取得的存取權杖。保留 401
`WWW-Authenticate` 挑戰及其 `resource_metadata` URL。該挑戰
和中繼資料必須包含可連線的公開 HTTPS URL，不可使用迴路限定或
私人容器位址。如果 APIM 在要求到達
後端前便拒絕要求，APIM 自己的 401 必須提供適當的中繼資料挑戰。
授權伺服器探索和權杖端點應位於 MCP 工具
路由存取權杖要求範圍之外；但權杖端點仍須使用其
提供者所要求的客戶端驗證。

合併的本機示範會以本機簽發者建立中繼資料挑戰，
因為這兩個角色共用同一個來源。將授權伺服器
與 MCP 資源分開，需要調整相關邏輯，並透過
閘道進行測試；只更改位址屬性並不足夠。

**保留協定.** 轉送 POST `/mcp`、包括
每個要求的 `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`JSON 本文，以及
必要的內容協商標頭。保留 JSON-RPC 錯誤和串流
POST 回應，不要改為登入 HTML、緩衝進度直至
完成，或套用不合適的逾時設定。不要新增啟動握手、
工作階段標頭或可恢復的 GET 傳輸。不要在呼叫者之間共用快取已驗證的
MCP 結果。

**不要轉送無關的權杖.** 同一個受 MCP 資源限制的 Bearer
權杖可經 APIM 傳送至其 MCP 後端，並在該處再次驗證。
這是同一邏輯資源的閘道轉送，不代表可以接受為其他 API 簽發的
權杖，或將其轉送至下游服務。請取得已獲授權且目標正確的憑證，供下游呼叫使用。
取得可供下游呼叫使用的憑證。
絕不可停用後端驗證或取代受眾檢查，只為了令權杖
獲得接受。

請參閱 [在 APIM 保護 MCP 存取](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
及 [validate-jwt 政策參考](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## 部署驗收檢查清單

請在公開閘道上執行以下檢查，並記錄實際的命令
和輸出，然後才描述部署已可正常運作：

- 缺少權杖時會傳回 401，並附上可連線的受保護資源中繼資料
  挑戰；中繼資料會識別公開資源和受信任的簽發者。
- APIM 和後端都會拒絕錯誤的簽發者、受眾、權限、過期權杖
  及無效簽章。沒有任何其他路由可略過檢查。
- 已獲授權且使用現行協定的客戶端可探索伺服器、列出並呼叫
  `hello`問候工具，並透過 APIM 收到預期的問候回應。
- 原始回應會保留 `resultType`；不支援的版本會被拒絕；
  Origin/和 Host 保護及僅允許 POST 的行為仍然有效。
- 如有使用串流，進度和完成狀態會予以保留。閘道快取、
  CORS、錯誤政策和逾時設定不會改變 MCP 合約。
- 重新啟動、簽署金鑰輪換和複本測試都能保留預期的
  授權行為，且不會在記錄中洩露權杖。

本機 Java 和 Inspector 測試結果只適用於本機範例；並不能
證明 Azure 部署的行為。請根據你自行設定的部署，驗證 Azure 資源、路由、政策、
提供者信任和部署成本。

## 檢查與下一步

如果閘道已驗證權杖，後端是否可以略過自己的受眾和
權限檢查？不可以。必須在兩個邊界都執行並驗證授權。
本附錄是設計練習，而非部署操作指南。請返回
[進階主題索引](../README.md) ，選擇另一個階段 5 主題。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->