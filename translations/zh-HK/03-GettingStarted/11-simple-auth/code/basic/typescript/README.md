# 本機 Bearer 身份驗證

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行受 Bearer 憑證保護的本機伺服器。

## 你會學到甚麼

隨請求傳送教學用 token，並觀察無效 token 如何被拒絕。

## 先決條件

使用 Node.js 26.14.0 LTS。這是本機教學用途的憑證，並非 OAuth
授權伺服器或正式環境的身份驗證設計。遠端部署
需要使用 HTTPS，並遵循規格中的授權流程。
請先參閱 [身份驗證課程](../../../README.md) 。

## 設定及執行

在此目錄中安裝相依項目並建置範例：

```sh
npm ci
npm run build
```

在 PowerShell 中產生隨機的教學用 token，然後啟動伺服器：

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

私下複製顯示的 token；不要將它提交至版本庫，也不要分享終端機輸出。
在此目錄中開啟第二個 PowerShell 終端機，設定
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` 並執行
`npm run client`.
已固定版本的用戶端會探索伺服器並呼叫 `get-current-time`.
輸出會列出該工具，並包含目前的 UTC 時間；時間會有所不同。
伺服器只會繫結至 `127.0.0.1:8000`，檢查 Host 和 Origin，並驗證
每個請求中的 Bearer 憑證。它不會建立 MCP 工作階段。

更改用戶端的環境變數值，以驗證 `401 Unauthorized`。缺少
憑證，以及不含 `Bearer` 前綴的憑證，也會被拒絕。

## 概念

Bearer 憑證會授予出示憑證的人存取權。請妥善保密。
此範例會比對本機 token；它不會簽發或驗證 OAuth token。

## 疑難排解

如果用戶端無法連線，請檢查伺服器是否仍在執行、兩個
終端機是否使用相同的 token，以及連接埠 8000 是否被其他程序佔用。

## 檢查你是否理解

這個教學用 token 是正式環境的 OAuth 實作嗎？不是。此範例
使用本機 Bearer 憑證，並沒有實作授權伺服器。

## 摘要

用戶端會在每個請求中向伺服器傳送本機教學用 token。

## 下一步

繼續閱讀 [身份驗證解答](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->