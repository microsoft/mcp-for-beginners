# 本機 JWT 授權

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機伺服器，以檢查已簽署的教學用權杖及其範圍。

## 你將學到的內容

產生權杖、呼叫受保護的工具，並了解被拒絕的範圍。

## 先決條件

使用 Node.js 26.14.0 LTS。這個本機 HS256 練習會教你驗證權杖及
檢查範圍，而非正式環境 OAuth。請勿公開此練習或重用其
教學用權杖。
請先閱讀 [驗證課程](../../README.md) 。

## 設定及執行

在此目錄中安裝相依套件並建置：

```sh
npm ci
npm run build
```

在 PowerShell 中產生簽署密鑰，然後產生短效權杖：

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

產生器會將權杖儲存在已忽略的 `.env.token` 檔案中，而不會
列印權杖或變更 `.env`。再次產生權杖會取代 `.env.token`.
請勿分享權杖或提交該檔案。請使用作業系統的權限
限制對該檔案的存取。權杖會在一小時後到期。
在 POSIX 系統上，產生器會在寫入前設定只有擁有者可存取的權限，
包括取代現有檔案時。在 Windows 上，請自行設定檔案的 ACL；
POSIX 模式位元無法提供 Windows ACL 保護。
在此目錄的另一個終端機中，執行 `npm run client`。用戶端會讀取
此權杖，而伺服器會固定使用 `2026-07-28`;
，並在每個請求中驗證 HS256、到期時間、簽發者、對象、使用者及 `User.Read` 範圍
。重新啟動伺服器時，請設定相同的 `JWT_SECRET` 。

伺服器會繫結至 `127.0.0.1:8000/mcp`，拒絕不受信任的 Host/及 Origin 值，
而且不會維護工作階段傳輸。 `process-files` 會明確收到其檔案
清單，而不會保留隱藏的每個工作階段狀態。用戶端會
回報 `Files processed: 3`：此範例只會計算提供的名稱，不會
讀取那些檔案。在 `src/server.ts`中，將必要範圍從 `User.Read`
改為 `User.Write`，重新建置並重新啟動，即可觀察 `403`。完成後，請還原原本的
範圍並重新建置。

## 概念

JSON Web Token (JWT) 包含簽發者及對象等宣告。
HS256 使用共用密鑰為權杖簽署；範圍則用來識別權限。
此本機練習並非 OAuth 授權伺服器。

## 疑難排解

如果用戶端或權杖檢查指令碼回報 `Run npm run generate first`,
，請執行 `npm run generate` ，在此目錄中建立 `.env.token`，然後再試一次。

如果用戶端收到 `401`，請使用執行中伺服器所用的相同 `JWT_SECRET`
產生新權杖。如果連線遭拒，請檢查伺服器是否正在執行。
。

## 執行回歸測試

在此目錄中執行 `npm test` ，以測試權杖產生及權杖檔案
的回歸情況。共用的 JavaScript 驗證套件也會執行這些測試。
Windows 上會略過 POSIX 權限測試，而且該測試不會驗證 Windows ACL。

## 檢查你是否理解

只有有效簽章就能授予存取權嗎？不能。此伺服器亦會檢查
權杖的宣告及必要範圍。

## 摘要

伺服器會檢查權杖的簽章、宣告及必要範圍。

## 下一步

繼續學習 [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->