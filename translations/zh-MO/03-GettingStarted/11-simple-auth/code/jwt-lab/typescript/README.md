# 使用 TypeScript 學習已簽署的 JWT 聲明

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此本機練習會簽署並驗證 JSON Web Token (JWT) ，並使用固定的
教學用密鑰。它不會啟動 MCP 伺服器或實作 OAuth。請勿將
此密鑰或產生的權杖用於實際身份驗證。

## 你將學到的內容

簽署 JWT，並檢視驗證後傳回的聲明。

## 先決條件

使用 Node.js 26.14.0 LTS，並先閱讀
[身份驗證課程](../../../README.md) 。然後從此目錄
安裝已鎖定的相依套件：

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

輸出包含已產生的權杖和解碼後的聲明。簽發時間和到期
時間會有所不同。如果驗證失敗，請檢查程式顯示的錯誤；尋求協助時，請勿
分享真實的憑證或權杖。

## 概念

JWT 會承載聲明，例如主體和到期時間。其簽章有助於偵測這些聲明
是否遭到更改；簽署權杖並不等於實作 OAuth 登入。

## 檢查你是否理解

你應該將本實驗室的固定密鑰用於實際身份驗證嗎？不應。它
只用作教學示例。

## 摘要

此示例使用共用密鑰簽署並驗證教學用權杖。

## 下一步

探索 [本機 JWT 授權方案](../../../solution/typescript/README.md),
該方案會使用產生的密鑰，並檢查授權範圍。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->