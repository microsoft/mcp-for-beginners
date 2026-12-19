# 瞭解已簽署的 JWT 宣告

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

簽署並驗證本機教學用權杖，無須啟動 MCP 伺服器。

## 你將學到什麼

辨識常見的 JWT 宣告，並說明簽章驗證的內容。

## 先備條件

使用 CPython **3.13.17** 與 **PyJWT[crypto]==2.15.1**.
周邊的 MCP 範例使用 **mcp==2.3.0**; 這個先備條件實驗不會
提供 MCP 端點。

## 設定並執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
程式會產生一組臨時 RSA 金鑰、簽署一個有效期限為五分鐘的 RS256 JWT，
並在列印宣告前驗證簽章、簽發者、受眾和有效期限。
金鑰和權杖不會寫入磁碟。

輸出是一個包含以下內容的 Python 字典： `iss` (簽發者), `aud` (預期的
受眾), `sub` (主體), `client_id`, `scope`, `iat` (簽發時間)，以及
`exp` (有效期限)。每次執行時，時間都會改變。

## 你將學到什麼

JSON Web Token (JWT) 包含宣告：例如誰簽發了權杖，以及
權杖的預期對象。RS256 是一種簽章演算法，使用私密金鑰
進行簽署，並使用公開金鑰進行驗證。JWKS 是一組已發布的公開金鑰，
驗證者可用它來檢查簽章。

JWT 簽署示範的是完整性，不是 OAuth 登入或授權
伺服器。範例產生的金鑰僅供學習使用；請勿使用此實驗
為受保護的伺服器簽發權杖。
此 [基本 MCP 伺服器](../../basic/python/README.md) 則會信任
外部簽發者的 JWKS，並要求權杖須綁定資源的存取權杖。

請從 [共用的 Python 測試](../../../../tests/python/README.md) 在
存放庫根目錄執行，測試此實驗和真實 HTTP 驗證器的失敗案例。
此實驗未實作互動式登入和 PKCE。

參考資料： [PyJWT 用法](https://pyjwt.readthedocs.io/en/stable/usage.html).

## 疑難排解

如果 Python 無法匯入 `jwt` 或 `cryptography`，請啟用虛擬環境
並重新執行 `python -m pip install -r requirements.txt` （請在此目錄中執行）。

## 確認你是否理解

簽署 JWT 是否就實作了 OAuth 登入？不是。簽署示範的是完整性；
登入和授權需要額外的機制。

## 摘要

JWT 簽章可保護宣告，使其遭竄改時能被發現；但它不會
實作登入。

## 下一步

繼續閱讀 [基本 MCP 伺服器](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->