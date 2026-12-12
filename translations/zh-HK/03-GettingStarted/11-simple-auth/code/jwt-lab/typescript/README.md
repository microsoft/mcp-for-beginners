# 使用 TypeScript 學習簽署 JWT 聲明

本課程適用於 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此本機練習會簽署並驗證 JSON Web Token (JWT) ，使用固定的
教學用密鑰。它不會啟動 MCP 伺服器，也不會實作 OAuth。請勿使用
該密鑰或產生的 Token 進行真實身份驗證。

## 你將學到的內容

簽署 JWT，並檢視驗證時傳回的聲明。

## 先備知識

使用 Node.js 26.14.0 LTS，並先閱讀
[身份驗證課程](../../../README.md) 。然後在此目錄中
安裝已鎖定版本的相依套件：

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

輸出內容包括產生的 Token 和解碼後的聲明。簽發時間和到期時間
會有所不同。如果驗證失敗，請查看程式列印的錯誤；尋求協助時，請勿
分享真實憑證或 Token。

## 概念

JWT 會攜帶聲明，例如主體和到期時間。其簽章有助偵測這些聲明是否
遭到更改；簽署 Token 並不代表已實作 OAuth 登入。

## 測試你是否理解

你應否使用本實驗的固定密鑰進行真實身份驗證？不應。它
只是教學用途的值。

## 摘要

此範例使用共享密鑰簽署並驗證教學用 Token。

## 下一步

探索 [本機 JWT 授權解決方案](../../../solution/typescript/README.md),
該方案會使用產生的密鑰，並檢查授權範圍。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->