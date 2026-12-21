# 了解已簽署的 JWT 聲明

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

無需啟動 MCP 伺服器，即可簽署並驗證本機教學用 token。

## 你將學到甚麼

識別常見的 JWT 聲明，並解釋簽章可驗證甚麼。

## 先備條件

使用 CPython **3.13.17** 及 **PyJWT==2.15.1[crypto]==2.15.1**.
周邊的 MCP 範例使用 **mcp==2.3.0**; 這個先備知識實驗室不會
提供 MCP 端點。

## 設定及執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
程式會產生一個短暫的 RSA 金鑰，簽署一個有效期為五分鐘的 RS256 JWT，
並在列印聲明前驗證簽章、簽發者、受眾及到期時間。
金鑰和 token 不會寫入磁碟。

輸出內容是一個 Python 字典，包含 `iss` (簽發者), `aud` (預定的
受眾), `sub` (主體), `client_id`, `scope`, `iat` (簽發時間)，以及
`exp` (到期時間)。每次執行時，時間都會不同。

## 你會學到甚麼

JSON Web Token (JWT) 包含聲明，即有關誰簽發 token 及其
預定對象的陳述。RS256 是一種簽章演算法，使用私鑰
進行簽署，並使用公鑰進行驗證。JWKS 是一組已發佈的公鑰，
驗證方可用來檢查簽章。

JWT 簽署示範的是完整性，而非 OAuth 登入或授權
伺服器。範例產生的金鑰只供學習用途；請勿使用此實驗室
為受保護的伺服器簽發 token。
相反， [基本 MCP 伺服器](../../basic/python/README.md) 則會信任
外部簽發者的 JWKS，並要求使用綁定至資源的存取 token。

請從 [共用的 Python 測試](../../../../tests/python/README.md) 存放庫根目錄執行，以檢查此實驗室及真實 HTTP 驗證器的失敗情況。
互動式登入及 PKCE 並未在此實驗室中實作。
參考資料：

PyJWT 用法 [疑難排解](https://pyjwt.readthedocs.io/en/stable/usage.html).

## 疑難排解

如果 Python 無法匯入 `jwt` 或 `cryptography`，請啟用虛擬環境
並重新執行 `python -m pip install -r requirements.txt` 此目錄中的指令。

## 檢查你是否理解

簽署 JWT 是否等同實作 OAuth 登入？不是。簽署示範的是完整性；
登入及授權還需要其他機制。

## 摘要

JWT 簽章可防止聲明在未被察覺的情況下遭到修改；它並不
會實作登入。

## 下一步

繼續了解 [基本 MCP 伺服器](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->