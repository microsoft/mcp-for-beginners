# 保護 MCP 端點

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

將本機 MCP 用戶端連接至由發行者提供的權杖保護的伺服器。

## 你將學到的內容

設定權杖驗證，並區分身份驗證與權杖簽發。

## 先決條件

使用 CPython **3.13.17**, **mcp==2.3.0**, 及 **PyJWT==2.15.1**.
你需要一個受信任的發行者，能夠為此本機資源簽發存取權杖。
如需了解 JWT、RS256 及 JWKS 術語，請參閱 [JWT 實驗](../../jwt-lab/python/README.md).

## 設定及執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate` 和
`[ -e .env ] || cp .env.example .env`。複製步驟會保留現有的
`.env` 檔案。
設定 `OAUTH_ISSUER` 和 `OAUTH_JWKS_URL` 為受信任的發行者及其公開
金鑰集 URL，並設定
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
從該發行者取得 RS256 存取權杖，並設定 audience/resource 為
至 `MCP_RESOURCE` 以及確切的 scope `mcp:read`。將它放入 `MCP_ACCESS_TOKEN`.
在本機開發環境以外，請對發行者及 JWKS 使用 HTTPS。

```powershell
python server.py
```

執行 `python client.py` 在第二個終端機中，使用相同的環境。
用戶端會探索新式伺服器並呼叫 `get_time`，它會傳回
具時區意識的 UTC 時間戳記。切勿提交 `.env` 或使用提供者 API 金鑰作為
MCP 存取權杖。

## 你將學到的內容

官方 SDK 的 `TokenVerifier` 及 `AuthSettings` 會強制執行身份驗證、
確切的 scope 及資源綁定。此階段使用共用的
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py)，它會根據 JWKS 檢查 RS256
簽章、發行者、受眾、必要身份聲明，以及
到期時間。解答階段要求使用 `Admin.Write` 而非 `mcp:read`.
不再保留固定權杖或自訂標頭解析中介軟件。

SDK 會發佈 `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
未經身份驗證的呼叫會收到 401，並附有 `WWW-Authenticate` 及一個中繼資料
指標。具備有效權杖但不含必要 scope 的呼叫會收到 403。
依照 RFC 8707，要求取得適用於確切資源的權杖。
此範例會使用現有權杖；不會示範互動式
登入、同意或 PKCE。

執行 [共用 Python 測試](../../../../tests/python/README.md) 位於
儲存庫根目錄。測試會使用本機、僅供測試的 JWKS 發行者及真正的 RSA
簽章，而非繞過驗證器。整合外部發行者需要
憑證及受信任的發行者。

來源模式： [官方 SDK 授權](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 檢查你是否理解

此範例會簽發存取權杖嗎？不會。它會驗證來自受信任的
發行者所簽發的權杖。

## 疑難排解

如果用戶端無法連線，請確認伺服器正在連接埠 8000 執行。
如收到 401 或 403，請確認權杖的發行者、受眾、到期時間及 `mcp:read`
scope 與設定相符。不要分享權杖或包含權杖的記錄。

## 摘要

伺服器會先驗證由發行者提供的權杖，然後才處理請求。

## 下一步

繼續閱讀 [身份驗證解答](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->