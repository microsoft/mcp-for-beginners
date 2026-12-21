# 本地 JWT 授權

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本地伺服器，驗證已簽署的教學用 token 及其權限範圍。

## 你將學到

產生 token、呼叫受保護的工具，並了解被拒絕的權限範圍。

## 先決條件

使用 Node.js 26.14.0 LTS。這個本地 HS256 練習會教授 token 驗證及
權限範圍檢查，而非正式環境的 OAuth。請勿公開此服務，亦不要重用其
教學用 token。
請先閱讀 [驗證課程](../../README.md) 。

## 設定及執行

在此目錄中安裝相依項目並進行建置：

```sh
npm ci
npm run build
```

先在 PowerShell 中產生簽署密鑰，再產生有效期較短的 token：

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

產生器會將 token 儲存在被忽略的 `.env.token` 檔案中，而不會
顯示其內容或修改 `.env`。 `.env.token`.
請勿分享 token 或提交該檔案。請使用作業系統的權限設定限制對該檔案的存取。token 會在一小時後到期。
token 會在一小時後到期。
在 POSIX 系統上，產生器會在寫入前設定僅限擁有者存取的權限，
包括取代現有檔案時。在 Windows 上，請自行設定檔案的 ACL；
POSIX 模式位元無法提供 Windows ACL 保護。
在此目錄中開啟第二個終端機並執行 `npm run client`。用戶端會讀取
此 token，並固定 `2026-07-28`;
伺服器會在每個請求中驗證 HS256、到期時間、issuer、audience、使用者及 `User.Read` 權限範圍
。重新啟動伺服器時，請設定相同的 `JWT_SECRET` 值。

伺服器會綁定至 `127.0.0.1:8000/mcp`，拒絕不受信任的 Host/及 Origin 值，
且不會維護工作階段傳輸。 `process-files` 會明確接收其檔案
清單，而不會保存隱藏的每工作階段狀態。用戶端會
回報 `Files processed: 3`：此範例只會計算提供的名稱；不會
讀取那些檔案。在 `src/server.ts`中，將所需的權限範圍由 `User.Read`
改為 `User.Write`，重新建置並重新啟動，以查看 `403`。
完成後，請還原原本的權限範圍並重新建置。

## 概念

JSON Web Token (JWT) 包含發行者及受眾等聲明。
HS256 使用共用密鑰簽署 token；權限範圍則代表一項權限。
此本地練習並非 OAuth 授權伺服器。

## 疑難排解

如果用戶端或 token 檢查指令碼回報 `Run npm run generate first`,
，請在此目錄中執行 `npm run generate` 以建立 `.env.token`，然後重試。

如果用戶端收到 `401`，請使用執行中伺服器所用的相同 `JWT_SECRET`
產生新的 token。如果連線遭拒，請檢查伺服器是否正在執行。
如果連線遭拒，請檢查伺服器是否正在執行。

## 執行回歸測試

在此目錄中執行 `npm test` ，以測試 token 產生及 token 檔案
回歸問題。共用的 JavaScript 驗證測試套件也會執行這些測試。
POSIX 權限測試在 Windows 上會略過，亦不會驗證 Windows ACL。

## 檢查你是否理解

只有有效簽章就足以授予存取權嗎？不。此伺服器也會檢查
token 的聲明及所需的權限範圍。

## 摘要

伺服器會檢查 token 的簽章、聲明及所需的權限範圍。

## 下一步

繼續前往 [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->