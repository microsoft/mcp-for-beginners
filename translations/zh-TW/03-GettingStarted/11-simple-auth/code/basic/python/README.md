# 保護 MCP 端點

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

將本機 MCP 用戶端連線至由簽發者提供權杖保護的伺服器。

## 您將學到什麼

設定權杖驗證，並區分驗證與權杖簽發。

## 先決條件

使用 CPython **3.13.17**, **mcp==2.3.0**, 和 **PyJWT==2.15.1**.
您需要一個受信任的簽發者，能為此本機資源簽發存取權杖。
如需 JWT、RS256 和 JWKS 術語的說明，請參閱 [JWT 實驗課程](../../jwt-lab/python/README.md).

## 設定並執行

在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，請使用 `source .venv/bin/activate` 並
`[ -e .env ] || cp .env.example .env`。複製步驟會保留現有的
`.env` 檔案。
設定 `OAUTH_ISSUER` 和 `OAUTH_JWKS_URL` 為您信任的簽發者及其公開
金鑰集 URL，並設定
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
向該簽發者取得 RS256 存取權杖，並將 audience/resource 設定
為 `MCP_RESOURCE` 以及精確的範圍 `mcp:read`。將它放入 `MCP_ACCESS_TOKEN`.
在本機開發環境之外，請對簽發者和 JWKS 使用 HTTPS。

```powershell
python server.py
```

執行 `python client.py` 並在第二個終端機中使用相同的環境。
用戶端會探索新版伺服器並呼叫 `get_time`，此呼叫會傳回
具有時區資訊的 UTC 時間戳記。絕不要提交 `.env` ，也不要將供應商 API 金鑰用作
MCP 存取權杖。

## 您將學到的內容

官方 SDK 的 `TokenVerifier` 和 `AuthSettings` 會強制執行驗證，
精確的範圍與資源綁定。本階段使用共用的
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py)，它會檢查 RS256
簽章，以及 JWKS、簽發者、audience、必要的身分識別宣告和
到期時間。解答階段要求使用 `Admin.Write` 而非 `mcp:read`.
不再使用固定權杖或自訂標頭解析中介軟體。

SDK 會發布 `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
未經驗證的呼叫會收到 401，回應中包含 `WWW-Authenticate` 以及中繼資料
指標。具有有效權杖但缺少必要範圍的呼叫會收到 403。
依照 RFC 8707，要求權杖時需指定確切的資源。
此範例會使用現有權杖；不會示範互動式
登入、同意或 PKCE。

請從 [共用的 Python 測試](../../../../tests/python/README.md) 在
儲存庫根目錄執行。測試會使用僅供本機測試的 JWKS 簽發者，並採用真正的 RSA
簽章，而非略過驗證的驗證器。整合外部簽發者需要
憑證和受信任的簽發者。

來源範例： [官方 SDK 授權](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 確認您是否理解

此範例會簽發存取權杖嗎？不會。它會驗證來自受信任
簽發者的權杖。

## 疑難排解

如果用戶端無法連線，請確認伺服器正在連接埠 8000 上執行。
若收到 401 或 403，請確認權杖的簽發者、audience、到期時間和 `mcp:read`
範圍皆符合設定。請勿分享權杖或包含權杖的記錄。

## 摘要

伺服器會先驗證簽發者提供的權杖，再處理請求。

## 接下來

繼續閱讀 [驗證解答](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->