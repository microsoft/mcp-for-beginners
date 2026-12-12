# Microsoft Entra ID 與 MCP 授權

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
本機 Python 練習使用 Python **3.13.17**, `mcp` **2.3.0**, 以及
`azure-identity` **1.27.0**. 受保護的
[Java 範例](../mcp-oauth2-demo/README.md) 使用 Java **25.0.5.1+2**,
Spring AI **2.1.0**, 以及 MCP Java SDK **2.2.0**.

**第 3 階段 · 中級 · 預估 60–120 分鐘**, 不含設定、
下載及雲端資源佈建。請先完成 [模組 02：安全性](../../02-Security/README.md),
[簡易驗證](../../03-GettingStarted/11-simple-auth/README.md),
以及 [本機 OAuth 課程](../mcp-oauth2-demo/README.md).

Microsoft Entra ID 是身分識別提供者。它會核發權杖，並由另外
設定的 MCP 伺服器進行驗證；僅註冊應用程式並不會
保護端點。

以下流程會使用這些術語：

| 術語 | 意義 |
| --- | --- |
| 簽發者 | 簽發權杖的授權伺服器 |
| 受眾 | 權杖預定用於的資源 |
| 範圍或角色 | 針對某項操作所要求或授予的權限 |
| JWT | JSON Web Token，包含簽發者與受眾等經簽署的宣告 |
| OIDC | OpenID Connect，建構於 OAuth 之上的身分識別層 |
| SSRF | 伺服器端要求偽造，意指誘使伺服器擷取非預期目的地的內容 |
| PKCE | Proof Key for Code Exchange，將授權碼綁定至提出要求的用戶端 |
| CIMD | 用戶端 ID 中繼資料文件，用於發布用戶端註冊資訊 |
| DCR | 動態用戶端註冊，在目前的 MCP 規格中已棄用的註冊機制 |

## 學習目標

- 區分公開與機密 OAuth 用戶端和 MCP 伺服器。
- 規劃遠端 MCP 資源的 Entra 註冊。
- 在每項操作中驗證受眾、簽發者、範圍及應用程式角色。
- 將 MCP 授權與下游 Foundry 認證資訊分開。
- 在需要認證資訊的部署之前，先測試本機授權邊界。

## 角色與流程

MCP 伺服器是受保護的資源。MCP 用戶端會取得該資源的
存取權杖。Entra ID 是外部身分識別與授權
提供者；模型不屬於上述任何元件。

桌面或瀏覽器應用程式通常是 <strong>公開用戶端</strong>, 無論其
MCP 伺服器是本機或遠端皆然。它無法安全地儲存用戶端密碼。
具備受保護認證資訊的常駐程式則是 <strong>機密用戶端</strong>. 伺服器
的位置本身無法決定用戶端的類型。

對於互動式 HTTP 用戶端：

1. 讀取伺服器的 401 挑戰，以及 RFC 9728 受保護資源中繼資料。
2. 透過經驗證的 OAuth 探索所選授權伺服器的/OIDC 中繼資料。
3. 使用預先註冊的用戶端；若提供者支援，也可使用 CIMD。
4. 使用授權碼搭配 PKCE S256，並採用 state 保護及
   RFC 8707 `resource` 資源指示器，指定此 MCP 資源。
5. 兌換授權碼之前，請將任何存在的授權回應
   `iss` 與記錄的簽發者完全比對。如果中繼資料宣告支援簽發者，缺少
   就必須 `iss` 也拒絕。
6. 在權杖要求中加入相同的資源指示器。
7. 在每個 MCP HTTP 要求中傳送受眾綁定的存取權杖。

比對前，請勿正規化授權回應中的簽發者。
請依簽發授權伺服器儲存認證資訊，而不只是依
伺服器的顯示名稱。DCR 已棄用；若為了相容性而維護 DCR，
請使用正確的 `application_type` 且綁定簽發者的註冊方式。

Entra 應用程式註冊及支援的權杖參數，取決於您的
租用戶及所選流程。請依據目前的 Entra 與 MCP 指引驗證整合；
不要僅因為通用 OAuth Bearer 權杖可運作，
就宣稱符合通訊協定。

## 審慎設定遠端資源

註冊資源應用程式，並公開範圍精確的委派
權限/或應用程式角色。另行註冊用戶端，並指定
適當的公開或/機密類型，以及精確的重新導向 URI。除非已明確實作並
測試多租用戶信任原則，否則請使用
特定租用戶的可信任簽發者。

資源伺服器必須使用簽發者的可信任金鑰驗證 JWT 簽章、
簽發者、預期受眾、時間宣告，以及每項工具所需的範圍或角色。
只接受來自熟悉租用戶的任何權杖
並不足夠。請安全地快取金鑰並支援金鑰輪替；若中繼資料擷取失敗，
也不要停用簽章或有效期限驗證。

透過 MCP 應用程式或閘道發布正確的受保護資源中繼資料，並提供實用的
挑戰。單靠 Entra 應用程式註冊，並不會為您的 MCP 端點發布
RFC 9728 中繼資料。

## 傳輸與應用程式控制

使用 HTTPS 提供遠端端點。對於本機 HTTP，請繫結至 `127.0.0.1` 並
根據明確的允許清單驗證 Host 和 Origin，以降低 DNS
重新繫結的風險。將 OAuth/CIMD 中繼資料擷取視為 SSRF 邊界，包括
重新導向及 DNS 重新解析檢查。

不要將傳入的 Foundry 或 Graph 權杖轉傳給 MCP，也不要將 MCP 權杖
原封不動地傳給下游資源。請取得另一組經授權的下游
認證資訊。若要充當 OAuth 代理伺服器，請在上游流程之前取得每位用戶端的使用者同意；
僅有現存的上游同意 Cookie 並不足夠。

MCP 是無狀態的：用戶端中繼資料並非身分識別。若應用程式在
要求之間儲存狀態，請將存取權綁定至已驗證的呼叫者，並在每次使用時重新檢查
授權。第 5 階段的 [安全性檢查清單](../mcp-security/README.md)
會更詳細探討控制代碼及多輪往返要求。

## 練習授權邊界

使用 [受 OAuth 保護的 MCP 問候範例](../mcp-oauth2-demo/README.md) 學習中繼資料、
資源綁定權杖、簽發者/與受眾強制檢查，以及新式工具呼叫。
其程序內授權伺服器是本機的機器對機器測試用具，
**並非 Entra ID**, 也未實作瀏覽器 PKCE 或 CIMD。

此 [Foundry 橋接程式](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
使用 `DefaultAzureCredential` 來處理獨立的雲端連線，並使用官方的新式 MCP 用戶端來啟動本機子程序。
其測試會模擬 Foundry，並在不使用認證資訊的情況下測試核准與清理邊界。
其測試會模擬 Foundry，並在不使用認證資訊的情況下測試核准與清理邊界。

本機練習不涵蓋 Entra 即時登入、租用戶同意、外部授權
伺服器探索或 Azure 部署。這些作業需要已設定好的
租用戶及資源。將部署描述為受 Entra ID 保護之前，請先完成這些
測試。

## 練習

記錄您預定使用的簽發者、MCP 資源 URI/受眾、委派範圍或
應用程式角色、重新導向 URI 及用戶端類型。測試錯誤的簽發者、錯誤的
受眾、過期權杖、缺少範圍、中繼資料變更及拒絕同意。
絕不要將真實權杖貼到原始碼、筆記本、測試固定資料或問題描述中。

若要進行本機檢查，請重新查看 OAuth 範例的 `mvn clean verify` 命令。
其測試應以 `BUILD SUCCESS` 結束，並展示不需要 Entra 租用戶的資源綁定
授權。若本機檢查失敗，請先參考 Maven
錯誤訊息及 OAuth 課程的疑難排解步驟，再繼續進行。

## 確認您是否理解

來自您租用戶的有效權杖，是否會自動授權使用每項 MCP 工具？
不會。伺服器還必須驗證預期受眾，並檢查每項操作所需的範圍
或角色。本機練習不會驗證
Entra 即時部署。

## 參考資料

- [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 安全性最佳實務](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft 身分識別平台](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry Entra 驗證](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## 接下來

**上一個:** [OAuth](../mcp-oauth2-demo/README.md) ·
**下一個:** [測試 MCP 實作](../../03-GettingStarted/08-testing/README.md),
接著進行部署。
重新查看 [Foundry 代理程式整合](../mcp-foundry-agent-integration/README.md)
（第 5 階段）。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->