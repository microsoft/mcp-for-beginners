# Microsoft Entra ID 與 MCP 授權

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
本機 Python 練習使用 Python **3.13.17**, `mcp` **2.3.0**, 和
`azure-identity` **1.27.0**. 受保護的
[Java 範例](../mcp-oauth2-demo/README.md) 使用 Java **25.0.5.1+2**,
Spring AI **2.1.0**, 以及 MCP Java SDK **2.2.0**.

**第 3 階段 · 中級 · 預估 60–120 分鐘**, 不含設定、
下載與雲端佈建。請先完成 [模組 02 安全性](../../02-Security/README.md),
[簡易驗證](../../03-GettingStarted/11-simple-auth/README.md),
以及 [本機 OAuth 課程](../mcp-oauth2-demo/README.md).

Microsoft Entra ID 是身分識別提供者。它會簽發權杖，而另一個經過
設定的 MCP 伺服器可驗證這些權杖；僅註冊應用程式並不會
保護端點。

以下流程會使用這些術語：

| 術語 | 意義 |
| --- | --- |
| 簽發者 | 簽發權杖的授權伺服器 |
| 受眾 | 權杖預定提供給的資源 |
| 範圍或角色 | 針對某項作業所要求或授予的權限 |
| JWT | JSON Web Token，包含簽發者與受眾等已簽章聲明 |
| OIDC | OpenID Connect，一種建構於 OAuth 之上的身分識別層 |
| SSRF | 伺服器端要求偽造，意指誘使伺服器擷取非預期目的地的內容 |
| PKCE | Proof Key for Code Exchange，將授權碼綁定至提出要求的用戶端 |
| CIMD | 用戶端 ID 中繼資料文件，用於發布用戶端註冊資訊 |
| DCR | 動態用戶端註冊，為目前 MCP 規格中已棄用的註冊機制 |

## 學習目標

- 區分 MCP 伺服器與公開及機密 OAuth 用戶端。
- 規劃遠端 MCP 資源的 Entra 註冊。
- 在每項作業中驗證受眾、簽發者、範圍與應用程式角色。
- 將 MCP 授權與下游 Foundry 認證分開。
- 在需要認證的部署之前，測試本機授權邊界。

## 角色與流程

MCP 伺服器是受保護的資源。MCP 用戶端會取得該資源的
存取權杖。Entra ID 是外部身分識別與授權
提供者；模型不屬於上述任何元件。

桌面或瀏覽器應用程式通常是 <strong>公開用戶端</strong>, 無論其
MCP 伺服器位於本機或遠端。它無法安全地儲存用戶端密碼。
具有受保護認證的背景常駐程式則是 <strong>機密用戶端</strong>. 伺服器
的位置本身無法決定用戶端的類型。

針對互動式 HTTP 用戶端：

1. 讀取伺服器的 401 挑戰與 RFC 9728 受保護資源中繼資料。
2. 透過經驗證的 OAuth/OIDC 中繼資料探索選定的授權伺服器。
3. 使用預先註冊的用戶端，或在提供者支援時使用 CIMD。
4. 使用授權碼搭配 PKCE S256，並採用 state 保護及
   RFC 8707 `resource` 為此 MCP 資源提供的指示值。
5. 兌換授權碼之前，若授權回應中有
   `iss` 欄位，請將其與記錄的簽發者完全比對。若中繼資料宣告支援 issuer 欄位，則缺少
   的情況也應拒絕。 `iss` 也應拒絕。
6. 在權杖要求中使用相同的資源指示值。
7. 在每個 MCP HTTP 要求中傳送受眾綁定的存取權杖。

比對授權回應的簽發者之前，不要先將其正規化。
依簽發授權伺服器儲存認證，而不只是依
伺服器的顯示名稱。DCR 已棄用；若為了相容性而繼續維護，
請使用正確的 `application_type` 且綁定簽發者的註冊方式。

Entra 應用程式註冊與支援的權杖參數會依
租用戶及選定的流程而有所不同。請依據目前的
Entra 與 MCP 指引驗證整合；不要僅因為一般 OAuth bearer 權杖可運作，
就宣稱符合通訊協定。

## 審慎設定遠端資源

註冊資源應用程式，並公開範圍明確且精簡的委派
權限與/或應用程式角色。另行註冊用戶端，並選擇適當的公開
或/機密類型，以及精確的重新導向 URI。除非已明確實作並
測試多租用戶信任原則，否則請使用
特定租用戶的受信任簽發者。

資源伺服器必須使用簽發者的受信任金鑰驗證 JWT 簽章，並驗證簽發者、
預期受眾、時間聲明，以及各項工具所需的範圍或角色。
僅接受來自熟悉租用戶的任何權杖並不足夠。請安全地快取金鑰並支援金鑰輪替；
不要在無法擷取中繼資料時停用簽章
或有效期限驗證。

透過 MCP 應用程式或閘道發布正確的受保護資源中繼資料，並提供實用的挑戰。
僅註冊 Entra 應用程式並不會為你的 MCP 端點
發布 RFC 9728 中繼資料。

## 傳輸與應用程式控制

遠端端點請使用 HTTPS。若使用本機 HTTP，請繫結至 `127.0.0.1` 並
根據明確的允許清單驗證 Host 與 Origin，以降低 DNS
重新綁定的風險。請將 OAuth CIMD 中繼資料擷取視為 SSRF 邊界，包括/重新導向與 DNS 重新解析檢查。
重新導向與 DNS 重新解析檢查。

不要將傳入的 Foundry 或 Graph 權杖直接傳給 MCP，也不要將 MCP 權杖
原封不動地傳給下游資源。請取得另一組經授權的下游
認證。若充當 OAuth Proxy，請在上游流程前強制要求每位用戶端使用者同意；
現有的上游同意 Cookie 並不足夠。

MCP 是無狀態的：用戶端中繼資料不代表身分識別。若應用程式在
要求之間儲存狀態，請將存取權綁定至已驗證的呼叫者，並在每次使用時
重新檢查授權。第 5 階段的 [安全性檢查清單](../mcp-security/README.md)
會進一步探討控制代碼與多次往返要求。

## 練習設定授權邊界

使用 [受 OAuth 保護的 MCP 問候範例](../mcp-oauth2-demo/README.md) 學習中繼資料、
資源綁定權杖、簽發者/／受眾強制檢查，以及新式工具呼叫。
其中的程序內授權伺服器是本機機器對機器測試替身，
**並非 Entra ID**, 也未實作瀏覽器 PKCE 或 CIMD。

這個 [Foundry 橋接程式](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
使用 `DefaultAzureCredential` 進行獨立的雲端連線，並使用官方的新式 MCP 用戶端來啟動本機子程序。其測試會模擬 Foundry，
並在不使用認證的情況下測試核准與清理邊界。
並在不使用認證的情況下測試核准與清理邊界。

本機練習不涵蓋 Entra 即時登入、租用戶同意、外部
授權伺服器探索或 Azure 部署。這些都需要
已設定的租用戶與資源。請先完成這些測試，再宣稱部署
已受到 Entra ID 保護。

## 練習

記錄預定的簽發者、MCP 資源 URI/受眾、委派範圍或
應用程式角色、重新導向 URI 與用戶端類型。測試錯誤的簽發者、錯誤的
受眾、過期權杖、缺少範圍、中繼資料變更，以及遭拒的同意。
切勿將真實權杖貼到原始碼、筆記本、測試替身或問題文字中。

如需本機檢查，請重新查看 OAuth 範例的 `mvn clean verify` 命令。
其測試應以 `BUILD SUCCESS` 結束，並展示不需 Entra 租用戶的資源綁定
授權。若本機檢查失敗，請先參考 Maven
錯誤與 OAuth 課程的疑難排解步驟，再繼續進行。

## 確認你是否理解

來自你租用戶的有效權杖，是否會自動授權使用所有 MCP 工具？
不會。伺服器還必須驗證預期受眾，並檢查每項作業所需的範圍
或角色。本機練習不會驗證
Entra 的實際部署。

## 參考資料

- [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 安全性最佳做法](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft 身分識別平台](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry Entra 驗證](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## 接下來

**上一頁:** [OAuth](../mcp-oauth2-demo/README.md) ·
**下一頁:** [測試 MCP 實作](../../03-GettingStarted/08-testing/README.md),
然後進行部署。
重新參閱 [Foundry 代理程式整合](../mcp-foundry-agent-integration/README.md)
（第 5 階段）。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->