# 在 TypeScript 中學習簽署 JWT 聲明

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本機練習會簽署並驗證 JSON Web Token (JWT) ，使用固定的
教學用密鑰。它不會啟動 MCP 伺服器或實作 OAuth。請勿使用
該密鑰或產生的權杖進行真實驗證。

## 你將學到的內容

簽署 JWT，並查看驗證時傳回的聲明。

## 先決條件

請使用 Node.js 26.14.0 LTS，並先參閱
[驗證課程](../../../README.md) 。然後在此目錄中，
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

輸出包含一個產生的權杖和解碼後的聲明。簽發和到期
時間會有所不同。如果驗證失敗，請查看程式輸出的錯誤；請勿在尋求協助時
分享真實憑證或權杖。

## 概念

JWT 會攜帶聲明，例如主體和到期時間。其簽章有助偵測這些聲明是否
遭到更改；簽署權杖並不代表實作了 OAuth 登入。

## 檢查你是否理解

你應否將這個實驗室的固定密鑰用於真實驗證？不應。它
只是教學用途的值。

## 摘要

此範例使用共用密鑰簽署並驗證教學用權杖。

## 下一步

探索 [本機 JWT 授權解決方案](../../../solution/typescript/README.md),
它使用產生的密鑰，並檢查授權範圍。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->