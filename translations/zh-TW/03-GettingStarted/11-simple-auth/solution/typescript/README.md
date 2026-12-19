# 本機 JWT 授權

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機伺服器，檢查已簽署的教學用權杖及其範圍。

## 您將學到什麼

產生權杖、呼叫受保護的工具，並探索被拒絕的範圍。

## 先決條件

使用 Node.js 26.14.0 LTS。這個本機 HS256 練習會教你驗證權杖及
範圍檢查，而不是正式環境的 OAuth。請勿公開此服務，也不要重複使用其
教學用權杖。
請先閱讀 [驗證課程](../../README.md) 。

## 設定並執行

在此目錄中安裝相依項目並建置：

```sh
npm ci
npm run build
```

在 PowerShell 中產生簽署密鑰，接著產生短效權杖：

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

產生器會將權杖儲存在遭忽略的 `.env.token` 檔案中，而不會
將其輸出或變更 `.env`。產生另一個權杖會取代 `.env.token`.
請勿分享權杖或提交該檔案。請使用
作業系統的權限限制該檔案的存取權。權杖會在一小時後到期。
在 POSIX 系統上，產生器會在寫入前設定僅限擁有者存取的權限，
包括取代現有檔案時。在 Windows 上，請自行設定檔案的 ACL；
POSIX 模式位元無法提供 Windows ACL 保護。
在此目錄的另一個終端機中，執行 `npm run client`。用戶端會讀取
此權杖，並固定 `2026-07-28`;
伺服器會在每個請求上驗證 HS256、到期時間、簽發者、受眾、使用者及 `User.Read` 範圍
。重新啟動伺服器時，請設定相同的 `JWT_SECRET` 。

伺服器會繫結至 `127.0.0.1:8000/mcp`，拒絕不受信任的 Host/和 Origin 值，
且不會維護工作階段傳輸。 `process-files` 會明確接收其檔案
清單，而非保存隱藏的每工作階段狀態。用戶端會
回報 `Files processed: 3`：此範例會計算提供的名稱數量；不會
讀取那些檔案。在 `src/server.ts`中，將必要範圍從 `User.Read`
改為 `User.Write`，重新建置並重新啟動，即可觀察 `403`。完成後，還原原本的
範圍並重新建置。

## 概念

JSON Web Token (JWT) 會包含簽發者和受眾等宣告。
HS256 使用共用密鑰簽署權杖；範圍代表一項權限。
這個本機練習不是 OAuth 授權伺服器。

## 疑難排解

如果用戶端或權杖檢查指令碼回報 `Run npm run generate first`,
，請從此目錄執行 `npm run generate` 以建立 `.env.token`，然後重試。

如果用戶端收到 `401`，請使用與執行中伺服器相同的 `JWT_SECRET`
產生新權杖。若連線
遭拒。

## 執行回歸測試

執行 `npm test` 以執行權杖產生和權杖檔案
回歸測試。共用的 JavaScript 驗證測試套件也會執行這些測試。
POSIX 權限測試在 Windows 上會略過，且不會驗證 Windows ACL。

## 測試你的理解

只有有效的簽章就足以授予存取權嗎？不。此伺服器也會檢查
權杖的宣告及必要範圍。

## 摘要

伺服器會檢查權杖的簽章、宣告及必要範圍。

## 接下來

繼續閱讀 [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->