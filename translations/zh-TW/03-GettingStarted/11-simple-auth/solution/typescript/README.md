# 本機 JWT 授權

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機伺服器，驗證已簽署的教學用權杖及其範圍。

## 你將學到什麼

產生權杖、呼叫受保護的工具，並探索範圍遭拒的情況。

## 先備條件

使用 Node.js 26.14.0 LTS。這個本機 HS256 練習旨在教導權杖驗證與
範圍檢查，而非正式環境的 OAuth。請勿公開此伺服器，也不要重複使用其
教學用權杖。
請先閱讀 [驗證課程](../../README.md) 。

## 設定與執行

在此目錄中安裝相依套件並建置：

```sh
npm ci
npm run build
```

在 PowerShell 中產生簽署密鑰，接著產生有效期限較短的權杖：

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

產生器會將權杖儲存在遭忽略的 `.env.token` 檔案中，而不會
將它列印出來或變更 `.env`。再次產生權杖會取代 `.env.token`.
請勿分享權杖或提交該檔案。請使用作業系統的權限設定，限制對該檔案的存取。權杖會在一小時後過期。
在 POSIX 系統上，產生器會在寫入前設定僅限擁有者存取的權限，
即使是取代現有檔案也一樣。在 Windows 上，請自行設定檔案的 ACL；
POSIX 模式位元無法提供 Windows ACL 保護。
在此目錄中開啟第二個終端機，執行
。用戶端會讀取 `npm run client`此權杖，並固定
伺服器會在每次請求時驗證 HS256、到期時間、簽發者、受眾、使用者及 `2026-07-28`;
範圍 `User.Read` 。重新啟動伺服器時也要設定相同的
每次請求都會驗證。重新啟動伺服器時也要設定相同的 `JWT_SECRET` 。

伺服器會繫結至 `127.0.0.1:8000/mcp`，拒絕不受信任的 Host/與 Origin 值，
且不會維護工作階段傳輸。 `process-files` 會明確收到其檔案
清單，而非持續保存隱藏的個別工作階段狀態。用戶端會
回報 `Files processed: 3`：此範例會計算提供的名稱數量；它不會
讀取那些檔案。在 `src/server.ts`中，將必要範圍從 `User.Read`
變更為 `User.Write`，重新建置並重新啟動，即可觀察到 `403`。完成後，還原原本的
範圍並重新建置。

## 概念

JSON Web Token (JWT) 包含簽發者與受眾等宣告。
HS256 使用共用密鑰簽署權杖；範圍則用來識別權限。
這個本機練習並不是 OAuth 授權伺服器。

## 疑難排解

如果用戶端或權杖檢查指令碼回報 `Run npm run generate first`,
，請在此目錄中執行 `npm run generate` 以建立 `.env.token`，然後重試。

如果用戶端收到 `401`，請使用執行中伺服器所用的相同 `JWT_SECRET`
產生新權杖。如果連線遭拒，請確認伺服器正在執行。
。

## 執行回歸測試

在此目錄中執行 `npm test` 以測試權杖產生與權杖檔案的
回歸問題。共用的 JavaScript 驗證套件也會執行這些測試。
POSIX 權限測試在 Windows 上會略過，也不會驗證 Windows ACL。

## 確認你是否理解

只有有效簽章就能授予存取權嗎？不能。此伺服器也會檢查
權杖的宣告及必要範圍。

## 摘要

伺服器會檢查權杖的簽章、宣告及必要範圍。

## 接下來

請繼續學習 [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->