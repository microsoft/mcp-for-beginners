# Microsoft Entra ID 與 MCP 授權

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
本機 Python 練習使用 Python **3.13.17**, `mcp` **2.3.0**, 及
`azure-identity` **1.27.0**. 受保護的
[Java 範例](../mcp-oauth2-demo/README.md) 使用 Java **25.0.5.1+2**,
Spring AI **2.1.0**, 及 MCP Java SDK **2.2.0**.

**第 3 階段 · 中級 · 預計需時 60–120 分鐘**, 不包括設定、
下載及雲端資源佈建。請先完成 [第 02 模組：安全性](../../02-Security/README.md),
[簡單驗證](../../03-GettingStarted/11-simple-auth/README.md),
及 [本機 OAuth 課程](../mcp-oauth2-demo/README.md).

Microsoft Entra ID 是一個身分識別提供者。它會發出權杖，而獨立
設定的 MCP 伺服器可驗證這些權杖；單是註冊應用程式並不能
保護端點。

以下流程會用到這些術語：

| 術語 | 意思 |
| --- | --- |
| 簽發者 | 簽發權杖的授權伺服器 |
| 受眾 | 權杖預定供其使用的資源 |
| 範圍或角色 | 為某項操作要求或授予的權限 |
| JWT | JSON Web Token，包含簽發者和受眾等已簽署的聲明 |
| OIDC | OpenID Connect，一種建基於 OAuth 的身分識別層 |
| SSRF | 伺服器端請求偽造，即誘使伺服器擷取非預期目的地的內容 |
| PKCE | Proof Key for Code Exchange，將授權碼綁定至提出請求的用戶端 |
| CIMD | 用戶端 ID 中繼資料文件，用於公開用戶端註冊資料 |
| DCR | 動態用戶端註冊；在目前的 MCP 規格中已棄用的註冊機制 |

## 學習目標

- 區分公開及機密 OAuth 用戶端與 MCP 伺服器。
- 為遠端 MCP 資源規劃 Entra 註冊。
- 在每項操作中驗證受眾、簽發者、範圍及應用程式角色。
- 將 MCP 授權與下游 Foundry 認證資料分開。
- 在依賴認證資料的部署前測試本機授權邊界。

## 角色與流程

MCP 伺服器是受保護的資源。MCP 用戶端會為該資源取得存取權杖。
Entra ID 是外部身分識別及授權
提供者；模型並非以上任何一個元件。

桌面或瀏覽器應用程式通常是 <strong>公開用戶端</strong>, 不論其
MCP 伺服器位於本機還是遠端。它無法安全地儲存用戶端密碼。
具有受保護認證資料的常駐程式是 <strong>機密用戶端</strong>. 伺服器
的位置本身並不能決定用戶端的類型。

對於互動式 HTTP 用戶端：

1. 讀取伺服器的 401 挑戰及 RFC 9728 受保護資源中繼資料。
2. 透過已驗證的 OAuth/OIDC 中繼資料探索所選的授權伺服器。
3. 在提供者支援的情況下，使用預先註冊的用戶端或 CIMD。
4. 要求使用授權碼及 PKCE S256，並提供 state 保護及
   RFC 8707 `resource` 指示符，供此 MCP 資源使用。
5. 兌換授權碼前，將任何存在的授權回應
   `iss` 與記錄的簽發者完全比對。若中繼資料宣告支援簽發者
   支援，若缺少 `iss` 亦應拒絕。
6. 在權杖請求中加入相同的資源指示符。
7. 在每個 MCP HTTP 請求中傳送受眾綁定的存取權杖。

比較授權回應中的簽發者前，請勿將其標準化。
請依簽發授權伺服器儲存認證資料，而不只是依
伺服器的顯示名稱。DCR 已棄用；若為相容性而繼續維護，
請使用正確的 `application_type` 並綁定至簽發者的註冊方式。

Entra 應用程式註冊及支援的權杖參數，視你的
租用戶及所選流程而定。請根據目前的 Entra 及 MCP 指引驗證整合；
不要只因為一般 OAuth 持有人權杖可用，就聲稱符合通訊協定規範。
一般 OAuth 持有人權杖可用。

## 審慎設定遠端資源

註冊資源應用程式，並公開範圍明確的委派
權限及/或應用程式角色。另行註冊用戶端，並指定合適的公開
或/機密類型及精確的重新導向 URI。除非已明確實作並
測試多租用戶信任政策，否則請使用特定租用戶的受信任簽發者。
測試多租用戶信任政策，否則請使用特定租用戶的受信任簽發者。

資源伺服器必須使用簽發者的受信任金鑰驗證 JWT 簽章、
簽發者、預期受眾、時間聲明，以及每項工具所需的範圍或角色。
只接受來自熟悉租用戶的任何權杖並不足夠。
安全地快取金鑰並支援金鑰輪替；中繼資料擷取失敗時，切勿停用簽章
或有效期驗證。

透過 MCP 應用程式或閘道公開正確的受保護資源中繼資料及實用的挑戰。
單是 Entra 應用程式註冊並不會為你的 MCP 端點公開 RFC 9728 中繼資料。
單是 Entra 應用程式註冊並不會為你的 MCP 端點公開 RFC 9728 中繼資料。

## 傳輸與應用程式控制

遠端端點須透過 HTTPS 提供服務。本機 HTTP 則應繫結至 `127.0.0.1` 及
根據明確的允許清單驗證 Host 及 Origin，以減輕 DNS 重新綁定風險。將 OAuth
視為/CIMD 中繼資料擷取的 SSRF 邊界，包括
重新導向及 DNS 重新解析檢查。

不要將傳入的 Foundry 或 Graph 權杖直接傳遞給 MCP，也不要將 MCP 權杖
原封不動地傳遞給下游資源。請取得獨立且經授權的下游
認證資料。若充當 OAuth 代理，請在上游流程前強制要求每位用戶端用戶同意；
已有的上游同意 Cookie 並不足夠。

MCP 是無狀態的：用戶端中繼資料並非身分識別。若應用程式會在
請求之間儲存狀態，請將存取權綁定至已驗證的呼叫者，並在每次使用時重新檢查
授權。第 5 階段的 [安全檢查清單](../mcp-security/README.md)
會更詳細探討控制代碼及多輪往返請求。

## 實踐授權邊界

使用 [受 OAuth 保護的 MCP 問候範例](../mcp-oauth2-demo/README.md) 以了解中繼資料、
以資源為受眾的權杖、簽發者/及受眾強制執行，以及現代工具呼叫。
其程序內授權伺服器是本機機器對機器測試裝置，
**並非 Entra ID**, 亦未實作瀏覽器 PKCE 或 CIMD。

這個 [Foundry 橋接程式](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
使用 `DefaultAzureCredential` 作為獨立的雲端連線，並使用一個
官方現代 MCP 用戶端來執行本機子程序。其測試會模擬 Foundry，
並在不使用認證資料的情況下測試核准及清理邊界。

本機練習不涵蓋即時 Entra 登入、租用戶同意、外部
授權伺服器探索或 Azure 部署。這些都需要已設定的
租用戶及資源。請先完成這些測試，再宣稱部署已受 Entra ID
保護。

## 練習

記錄你預定使用的簽發者、MCP 資源 URI/受眾、委派範圍或
應用程式角色、重新導向 URI 及用戶端類型。測試錯誤的簽發者、錯誤的
受眾、過期權杖、缺少範圍、中繼資料變更及遭拒的同意。
切勿將真實權杖貼到原始碼、筆記本、測試裝置或問題描述中。

若要進行本機檢查，請重新查看 OAuth 範例中的 `mvn clean verify` 指令。
其測試應以 `BUILD SUCCESS` 結束，並展示受資源限制的
授權，且無須使用 Entra 租用戶。如果本機檢查失敗，請先參考 Maven
錯誤及 OAuth 課程的疑難排解步驟，再繼續。

## 檢查你的理解

來自你租用戶的有效權杖，是否會自動授權所有 MCP 工具？
不會。伺服器亦必須驗證預期受眾，並檢查各項操作所需的範圍
或角色。本機練習不會驗證即時 Entra 部署。
本機練習不會驗證即時 Entra 部署。

## 參考資料

- [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 安全最佳做法](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft 身分識別平台](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry Entra 驗證](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## 下一步

**上一頁:** [OAuth](../mcp-oauth2-demo/README.md) ·
**下一頁:** [測試 MCP 實作](../../03-GettingStarted/08-testing/README.md),
然後進行部署。
重新查看 [Foundry 代理程式整合](../mcp-foundry-agent-integration/README.md)
（第 5 階段）。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->