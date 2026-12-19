# Microsoft Entra ID 與 MCP 授權

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
本地 Python 練習使用 Python **3.13.17**, `mcp` **2.3.0**, 及
`azure-identity` **1.27.0**. 受保護的
[Java 範例](../mcp-oauth2-demo/README.md) 使用 Java **25.0.5.1+2**,
Spring AI **2.1.0**, 及 MCP Java SDK **2.2.0**.

**第 3 階段 · 中級 · 預計需時 60–120 分鐘**, 不包括設定、
下載及雲端佈建。請先完成 [模組 02 安全性](../../02-Security/README.md),
[簡單驗證](../../03-GettingStarted/11-simple-auth/README.md),
及 [本地 OAuth 課程](../mcp-oauth2-demo/README.md).

Microsoft Entra ID 是身分識別提供者。它會簽發權杖，而另一個經
適當設定的 MCP 伺服器可驗證該權杖；單是註冊應用程式並不會
保護端點。

以下流程會用到這些術語：

| 術語 | 意思 |
| --- | --- |
| 簽發者 | 簽發權杖的授權伺服器 |
| 對象 | 權杖所針對的資源 |
| 範圍或角色 | 為某項操作要求或授予的權限 |
| JWT | 包含已簽署聲明（例如簽發者和對象）的 JSON Web Token |
| OIDC | OpenID Connect，一種建基於 OAuth 的身分識別層 |
| SSRF | 伺服器端請求偽造，即誘使伺服器擷取非預期目的地的內容 |
| PKCE | Proof Key for Code Exchange，將授權碼綁定至提出請求的用戶端 |
| CIMD | 用戶端 ID 中繼資料文件，用於發布用戶端註冊資訊 |
| DCR | 動態用戶端註冊，是目前 MCP 規格中已棄用的註冊機制 |

## 學習目標

- 區分公開及機密 OAuth 用戶端與 MCP 伺服器。
- 規劃遠端 MCP 資源的 Entra 註冊。
- 在每項操作中驗證對象、簽發者、範圍及應用程式角色。
- 將 MCP 授權與下游 Foundry 憑證分開。
- 在需要憑證的部署前測試本地授權界限。

## 角色與流程

MCP 伺服器是受保護資源。MCP 用戶端會取得該資源的存取權杖。
Entra ID 是外部身分識別及授權
提供者；模型並非上述任何一種元件。

桌面或瀏覽器應用程式通常是 <strong>公開用戶端</strong>, 無論其
MCP 伺服器是在本地還是遠端。它無法安全地儲存用戶端密碼。
具備受保護憑證的守護程式則是 <strong>機密用戶端</strong>. 伺服器
的位置本身並不能決定用戶端類型。

對於互動式 HTTP 用戶端：

1. 讀取伺服器的 401 挑戰及 RFC 9728 受保護資源中繼資料。
2. 透過經驗證的 OAuth/OIDC 中繼資料探索所選的授權伺服器。
3. 使用預先註冊的用戶端，或在提供者支援時使用 CIMD。
4. 要求使用授權碼加 PKCE S256，並採用 state 保護及
   RFC 8707 `resource` 資源指示器以指定此 MCP 資源。
5. 兌換授權碼前，若授權回應中有簽發者，請將其與記錄的簽發者
   `iss` 完全比對。如果中繼資料表示支援簽發者
   功能，亦須拒絕缺少 `iss` 該項資料的情況。
6. 在權杖請求中加入相同的資源指示器。
7. 在每個 MCP HTTP 請求中傳送與對象綁定的存取權杖。

比較授權回應中的簽發者前，切勿將其正規化。
按簽發該憑證的授權伺服器儲存憑證，而非只按
伺服器的顯示名稱。DCR 已棄用；如為相容性而繼續使用，
請使用正確的 `application_type` 並與簽發者綁定的註冊方式。

Entra 應用程式註冊及支援的權杖參數取決於你的
租用戶及所選流程。請根據最新的 Entra 和 MCP 指引驗證整合；不要僅因為
一般 OAuth bearer 權杖能夠運作，便聲稱符合通訊協定規範。
一般 OAuth bearer 權杖能夠運作，便聲稱符合通訊協定規範。

## 謹慎設定遠端資源

註冊資源應用程式，並公開範圍精確的委派
權限及/或應用程式角色。另行註冊用戶端，並設定適當的公開
或/機密類型，以及精確的重新導向 URI。除非已明確實作並
測試多租用戶信任政策，否則請使用租用戶專屬的受信任簽發者。
測試多租用戶信任政策，否則請使用租用戶專屬的受信任簽發者。

資源伺服器必須使用簽發者的受信任金鑰驗證 JWT 簽章，以及驗證簽發者、
預期對象、時間聲明，以及每個工具所需的範圍或角色。
只接受來自熟悉租用戶的任何權杖並
不足夠。請安全地快取金鑰並支援輪替；擷取中繼資料失敗時，切勿停用簽章
或有效期驗證。

透過 MCP 應用程式或閘道發布正確的受保護資源中繼資料及實用的挑戰。
單是 Entra 應用程式註冊，並不會為你的 MCP 端點發布 RFC 9728 中繼資料。
單是 Entra 應用程式註冊，並不會為你的 MCP 端點發布 RFC 9728 中繼資料。

## 傳輸及應用程式控制

遠端端點須透過 HTTPS 提供服務。本地 HTTP 則須綁定至 `127.0.0.1` 並
根據明確的允許清單驗證 Host 和 Origin，以減低 DNS
重新綁定風險。將 OAuth/CIMD 中繼資料擷取視為 SSRF 邊界，包括
重新導向及 DNS 重新解析檢查。

不要將傳入的 Foundry 或 Graph 權杖轉交給 MCP，也不要將 MCP 權杖
原封不動地轉交給下游資源。請取得獨立的授權下游
憑證。如要充當 OAuth 代理伺服器，必須在上游流程前取得每位用戶端的使用者同意；
已有的上游同意 Cookie 並不足夠。

MCP 是無狀態的：用戶端中繼資料並非身分識別。當應用程式在
請求之間儲存狀態時，須將存取權限綁定至已驗證的呼叫者，並在
每次使用時重新檢查授權。第 5 階段的 [安全檢查清單](../mcp-security/README.md)
會更詳細探討控制代碼及多次往返請求。

## 實踐授權界限

使用 [受 OAuth 保護的 MCP 問候範例](../mcp-oauth2-demo/README.md) 了解中繼資料、
與資源綁定的權杖、簽發者/及對象強制執行，以及現代工具呼叫。
其程序內授權伺服器是本地機器對機器測試裝置，
**並非 Entra ID**, 亦未實作瀏覽器 PKCE 或 CIMD。

此 [Foundry 橋接程式](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
使用 `DefaultAzureCredential` 連接個別的雲端服務，並使用官方的現代 MCP 用戶端處理本地子程序。其測試會模擬 Foundry，
並在無需憑證的情況下測試核准及清理界限。
並在無需憑證的情況下測試核准及清理界限。

本地練習不涵蓋即時 Entra 登入、租用戶同意、外部
授權伺服器探索或 Azure 部署。這些項目需要已設定的
租用戶及資源。請先完成這些測試，再聲稱部署已由 Entra ID
保護。

## 練習

記錄你預定使用的簽發者、MCP 資源 URI/對象、委派範圍或
應用程式角色、重新導向 URI 及用戶端類型。測試錯誤簽發者、錯誤
對象、過期權杖、缺少範圍、中繼資料變更及被拒絕的同意。
切勿將真實權杖貼到原始碼、筆記本、測試裝置或問題文字中。

如要進行本地檢查，請重新查看 OAuth 範例的 `mvn clean verify` 指令。
其測試應以 `BUILD SUCCESS` 結束，並示範與資源綁定的
授權，且無需 Entra 租用戶。如果本地檢查失敗，請先參考 Maven
錯誤及 OAuth 課程的疑難排解步驟，再繼續。

## 檢查你的理解

來自你租用戶的有效權杖，是否會自動授權使用所有 MCP 工具？
不會。伺服器亦必須驗證指定對象，並檢查每項操作所需的範圍
或角色。本地練習不會驗證即時 Entra 部署。
本地練習不會驗證即時 Entra 部署。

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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->