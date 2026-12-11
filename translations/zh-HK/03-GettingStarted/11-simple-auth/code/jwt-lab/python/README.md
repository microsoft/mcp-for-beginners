# 學習已簽署的 JWT 聲明

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

簽署並驗證本機教學用 token，無需啟動 MCP 伺服器。

## 你會學到

識別常見的 JWT 聲明，並解釋簽署會驗證甚麼。

## 先決條件

使用 CPython **3.13.17** 及 **PyJWT[crypto]==2.15.1**.
周邊的 MCP 範例使用 **mcp==2.3.0**; 這個先決條件實驗不會
提供 MCP 端點服務。

## 設定及執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate`.
程式會產生一個臨時 RSA 金鑰，簽署一個有效期為五分鐘的 RS256 JWT，
並在列印聲明前，驗證簽署、簽發者、受眾及到期時間。
金鑰和 token 不會寫入磁碟。

輸出是一個 Python 字典，內含 `iss` (簽發者), `aud` (預期的
受眾), `sub` (主體), `client_id`, `scope`, `iat` (簽發時間)，以及
`exp` (到期時間)。每次執行時，時間都會改變。

## 你會學到

JSON Web Token (JWT) 會載有聲明：例如有關誰簽發 token，以及
token 預期給誰使用。RS256 是一種使用私鑰
進行簽署並使用公鑰驗證的簽署演算法。JWKS 是一組已發布的公鑰，
驗證方可用來檢查簽署。

JWT 簽署示範的是完整性，而非 OAuth 登入或授權
伺服器。範例產生的金鑰只供學習之用；請勿使用此實驗
為受保護的伺服器簽發 token。
而 [基本 MCP 伺服器](../../basic/python/README.md) 則會信任一個
外部簽發者的 JWKS，並要求使用與資源綁定的存取 token。

從 [共用的 Python 測試](../../../../tests/python/README.md) 的
儲存庫根目錄執行，以測試此實驗及真實 HTTP 驗證器的失敗情況。
此實驗並未實作互動式登入及 PKCE。

參考資料： [PyJWT 用法](https://pyjwt.readthedocs.io/en/stable/usage.html).

## 疑難排解

如果 Python 無法匯入 `jwt` 或 `cryptography`，請啟用虛擬環境
並在此目錄中 `python -m pip install -r requirements.txt` 重新執行。

## 測試一下你的理解

簽署 JWT 是否代表實作了 OAuth 登入？不是。簽署示範的是完整性；
登入及授權需要其他機制。

## 摘要

JWT 簽署可防止聲明在未被察覺的情況下遭到修改；但它不會
實作登入。

## 下一步

繼續學習 [基本 MCP 伺服器](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->