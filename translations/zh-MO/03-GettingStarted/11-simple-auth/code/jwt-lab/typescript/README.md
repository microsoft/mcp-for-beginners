# 了解 TypeScript 中的已簽署 JWT 聲明

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此本機練習會簽署及驗證 JSON Web Token (JWT) 並使用固定的
教學用密鑰。此練習不會啟動 MCP 伺服器或實作 OAuth。請勿使用
該密鑰或產生的權杖進行真實身分驗證。

## 您將學到的內容

簽署 JWT，並檢視驗證後傳回的聲明。

## 先決條件

使用 Node.js 26.14.0 LTS，並先閱讀
[身分驗證課程](../../../README.md) 。然後在此目錄中，
安裝鎖定版本的相依套件：

```sh
npm ci
```

## 執行程式碼

```sh
npm run build
```

```sh
npm start
```

輸出包含產生的權杖及解碼後的聲明。簽發及到期
時間會有所不同。如果驗證失敗，請檢查程式所列印的錯誤；請勿在求助時
分享真實憑證或權杖。

## 概念

JWT 會承載聲明，例如主體及到期時間。其簽章有助於偵測這些聲明是否遭到
更改；簽署權杖並不代表實作了 OAuth 登入。

## 檢查您是否理解

您應否將本實驗的固定密鑰用於真實身分驗證？不應。它
只是教學用途的值。

## 摘要

此範例使用共用密鑰簽署及驗證教學用權杖。

## 下一步

探索 [本機 JWT 授權解決方案](../../../solution/typescript/README.md),
，該方案會使用產生的密鑰並檢查授權範圍。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->