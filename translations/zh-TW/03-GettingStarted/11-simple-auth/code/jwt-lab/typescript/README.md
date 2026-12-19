# 使用 TypeScript 學習簽署 JWT 聲明

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個本機練習會簽署並驗證 JSON Web Token (JWT) ，使用固定的
教學用密鑰。它不會啟動 MCP 伺服器，也不會實作 OAuth。請勿將
這個密鑰或產生的權杖用於實際驗證。

## 你將學到

簽署 JWT，並檢視驗證傳回的聲明。

## 先備知識

使用 Node.js 26.14.0 LTS，並先閱讀
[驗證課程](../../../README.md) 。在此目錄中，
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

輸出內容包含產生的權杖和解碼後的聲明。簽發時間和到期
時間會有所不同。如果驗證失敗，請檢查程式印出的錯誤；尋求協助時，請勿
分享真實憑證或權杖。

## 概念

JWT 會承載聲明，例如主體和到期時間。其簽章有助於偵測這些聲明是否
遭到變更；簽署權杖並不等於實作 OAuth 登入。

## 確認你是否理解

你應該將這個實驗室的固定密鑰用於實際驗證嗎？不應該。它
只是教學用值。

## 摘要

此範例使用共用密鑰簽署並驗證教學用權杖。

## 接下來

探索 [本機 JWT 授權解決方案](../../../solution/typescript/README.md),
，它會使用產生的密鑰並檢查授權範圍。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->