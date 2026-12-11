# 了解已簽署的 JWT 聲明

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

無需啟動 MCP 伺服器，即可簽署並驗證本地教學用權杖。

## 你將學到的內容

識別常見的 JWT 聲明，並說明簽章驗證的內容。

## 先決條件

使用 CPython **3.13.17** 及 **PyJWT[crypto]==2.15.1**.
周邊的 MCP 範例使用 **mcp==2.3.0**; 本先決條件實驗不會
提供 MCP 端點。

## 設定及執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

在 macOS 或 Linux 上，使用以下命令啟用： `source .venv/bin/activate`.
程式會產生一個臨時 RSA 金鑰，簽署一個有效期五分鐘的 RS256 JWT，
並在印出聲明前驗證簽章、發行者、受眾及有效期。
金鑰和權杖不會寫入磁碟。

輸出是一個 Python 字典，包含 `iss` (發行者), `aud` (預期
受眾), `sub` (主體), `client_id`, `scope`, `iat` (簽發時間)及
`exp` (有效期)。每次執行時，時間都會有所不同。

## 你將學到的內容

JSON Web Token (JWT) 包含聲明：例如誰簽發了權杖，以及
權杖的預期對象。RS256 是一種簽章演算法，使用私密金鑰
簽署，並使用公開金鑰驗證。JWKS 是一組已發布的公開金鑰，
驗證者可用來檢查簽章。

JWT 簽署可展示完整性，但不代表實作了 OAuth 登入或授權
伺服器。範例中產生的金鑰只供學習使用；請勿使用本實驗
為受保護的伺服器簽發權杖。
而 [基本 MCP 伺服器](../../basic/python/README.md) 則信任一個
外部發行者的 JWKS，並要求使用與資源綁定的存取權杖。

請從 [共用的 Python 測試](../../../../tests/python/README.md) 在
儲存庫根目錄執行，以測試本實驗及真實 HTTP 驗證器的失敗情況。
本實驗未實作互動式登入及 PKCE。

參考資料： [PyJWT 用法](https://pyjwt.readthedocs.io/en/stable/usage.html).

## 疑難排解

如果 Python 無法匯入 `jwt` 或 `cryptography`，請啟用虛擬環境
並從此目錄重新執行 `python -m pip install -r requirements.txt` 。

## 檢查你是否理解

簽署 JWT 是否等同實作 OAuth 登入？不是。簽署用來展示完整性；
登入及授權需要額外的機制。

## 摘要

JWT 簽章可防止聲明遭到未經察覺的修改；但它並不
實作登入。

## 下一步

繼續了解 [基本 MCP 伺服器](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->