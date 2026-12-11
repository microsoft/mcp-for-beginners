# 本機 Bearer 驗證

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行受 Bearer 憑證保護的本機伺服器。

## 你將學到的內容

隨請求傳送教學用權杖，並觀察無效權杖被拒絕。

## 先決條件

使用 Node.js 26.14.0 LTS。這是本機教學用憑證，並非 OAuth
授權伺服器，亦非正式環境的驗證設計。遠端部署
需要使用 HTTPS 及規格所述的授權流程。
請先閱讀 [驗證課程](../../../README.md) 。

## 設定並執行

在此目錄中安裝相依套件並建置範例：

```sh
npm ci
npm run build
```

在 PowerShell 中產生隨機教學用權杖，並啟動伺服器：

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

請私下保存顯示的權杖；不要將其提交至版本庫，也不要分享終端機輸出。
在此目錄中的另一個 PowerShell 終端機中，設定
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` 並執行
`npm run client`.
固定版本的用戶端會探索伺服器並呼叫 `get-current-time`.
輸出會列出該工具，並包含目前的 UTC 時間；時間會有所不同。
伺服器只繫結至 `127.0.0.1:8000`，檢查 Host 和 Origin，並驗證
每個請求中的 Bearer 憑證。它不會建立 MCP 工作階段。

更改用戶端的環境變數值，以驗證 `401 Unauthorized`。缺少
的憑證，以及不含該 `Bearer` 前綴的憑證亦會被拒絕。

## 概念

Bearer 憑證會授予任何出示它的人存取權。請妥善保密。
此範例會比對本機權杖；不會簽發或驗證 OAuth 權杖。

## 疑難排解

如果用戶端無法連線，請檢查伺服器是否仍在執行、兩個
終端機是否使用相同的權杖，以及連接埠 8000 是否未被其他程序佔用。

## 檢查你是否理解

教學用權杖是否屬於正式環境的 OAuth 實作？不是。此範例
使用本機 Bearer 憑證，並未實作授權伺服器。

## 摘要

用戶端會在每個請求中向伺服器傳送本機教學用權杖。

## 下一步

繼續閱讀 [驗證方案](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->