# 本機 Bearer 驗證

本課程適用於 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行受 Bearer 憑證保護的本機伺服器。

## 你將學到

在請求中傳送教學用權杖，並觀察無效權杖遭拒的情況。

## 先備條件

使用 Node.js 26.14.0 LTS。這是本機教學用憑證，不是 OAuth
授權伺服器，也不是正式環境的驗證設計。遠端部署
需要使用 HTTPS，並遵循規範中的授權流程。
請先參閱 [驗證課程](../../../README.md) 。

## 設定並執行

在此目錄中安裝相依套件並建置範例：

```sh
npm ci
npm run build
```

在 PowerShell 中產生隨機教學用權杖並啟動伺服器：

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

私下複製畫面顯示的權杖；請勿提交權杖或分享終端機輸出。
在此目錄中開啟另一個 PowerShell 終端機，設定
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` 並執行
`npm run client`.
固定版本的用戶端會探索伺服器並呼叫 `get-current-time`.
輸出會列出該工具並包含目前的 UTC 時間；時間會有所不同。
伺服器只繫結至 `127.0.0.1:8000`，會檢查 Host 和 Origin，並驗證
每個請求中的 Bearer 憑證。它不會建立 MCP 工作階段。

變更用戶端的環境變數值，以確認 `401 Unauthorized`。缺少
憑證，以及未帶有 `Bearer` 前綴的憑證，也會遭到拒絕。

## 概念

Bearer 憑證會授予出示該憑證者存取權。請妥善保密。
此範例會比對本機權杖；不會簽發或驗證 OAuth 權杖。

## 疑難排解

如果用戶端無法連線，請確認伺服器仍在執行、兩個
終端機使用相同的權杖，而且連接埠 8000 未被其他程序占用。

## 確認你是否理解

這個教學用權杖是正式環境的 OAuth 實作嗎？不是。此範例
使用本機 Bearer 憑證，並未實作授權伺服器。

## 摘要

用戶端會在每個請求中向伺服器傳送本機教學用權杖。

## 下一步

繼續閱讀 [驗證解決方案](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->