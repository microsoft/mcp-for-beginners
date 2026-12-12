# 了解已簽署的 JWT 宣告

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

簽署並驗證本機教學用權杖，無需啟動 MCP 伺服器。

## 你將學到什麼

辨識常見的 JWT 宣告，並說明簽章可驗證什麼。

## 先備條件

使用 CPython **3.13.17** 和 **PyJWT[crypto]==2.15.1**.
周邊的 MCP 範例使用 **mcp==2.3.0**; 這個先修實驗不會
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
程式會產生暫時性的 RSA 金鑰，簽署有效期五分鐘的 RS256 JWT，
並在印出宣告前驗證簽章、簽發者、預期對象和到期時間。
金鑰和權杖不會寫入磁碟。

輸出是一個 Python 字典，其中包含 `iss` (簽發者), `aud` (預期
對象), `sub` (主體), `client_id`, `scope`, `iat` (簽發時間)，以及
`exp` (到期時間)。每次執行時，時間都會不同。

## 你將學到什麼

JSON Web 權杖 (JWT) 會攜帶宣告：例如權杖由誰簽發，以及
預期由誰使用。RS256 是一種簽章演算法，使用私密金鑰
進行簽署，並使用公開金鑰進行驗證。JWKS 是一組公開發布的公開金鑰，
驗證者可用來檢查簽章。

JWT 簽署可示範完整性，但不代表 OAuth 登入或授權
伺服器。範例產生的金鑰僅供學習；請勿使用此實驗
為受保護的伺服器簽發權杖。
此 [基本 MCP 伺服器](../../basic/python/README.md) 則信任
外部簽發者的 JWKS，並要求使用綁定資源的存取權杖。

從 [共用的 Python 測試](../../../../tests/python/README.md) 在
儲存庫根目錄執行，以測試此實驗和實際 HTTP 驗證器的失敗案例。
此實驗未實作互動式登入和 PKCE。

參考資料： [PyJWT 使用方式](https://pyjwt.readthedocs.io/en/stable/usage.html).

## 疑難排解

如果 Python 無法匯入 `jwt` 或 `cryptography`，請啟用虛擬環境
並從此目錄 `python -m pip install -r requirements.txt` 重新執行。

## 確認你是否理解

簽署 JWT 是否就實作了 OAuth 登入？不是。簽署可示範完整性；
登入和授權還需要其他機制。

## 摘要

JWT 簽章可防止宣告遭到未察覺的竄改；但它並未
實作登入。

## 接下來

繼續了解 [基本 MCP 伺服器](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->