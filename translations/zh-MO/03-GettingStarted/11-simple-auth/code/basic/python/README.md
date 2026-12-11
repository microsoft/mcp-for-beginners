# 保護 MCP 端點

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

將本機 MCP 用戶端連接至受簽發者提供的權杖保護的伺服器。

## 你將學到的內容

設定權杖驗證，並區分身分驗證與權杖簽發。

## 先決條件

使用 CPython **3.13.17**, **mcp==2.3.0**, 及 **PyJWT==2.15.1**.
你需要一個可信任的簽發者，能為此本機資源簽發存取權杖。
如需 JWT、RS256 和 JWKS 術語的說明，請參閱 [JWT 實驗](../../jwt-lab/python/README.md).

## 設定及執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，請使用 `source .venv/bin/activate` 及
`[ -e .env ] || cp .env.example .env`。複製步驟會保留現有的
`.env` 檔案。
將 `OAUTH_ISSUER` 及 `OAUTH_JWKS_URL` 設為你信任的簽發者及其公開
金鑰集 URL，並設定
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
向該簽發者取得 RS256 存取權杖，並指定受眾/資源
為 `MCP_RESOURCE` 及精確範圍 `mcp:read`。將權杖放入 `MCP_ACCESS_TOKEN`.
在本機開發環境以外的情況下，請對簽發者及 JWKS 使用 HTTPS。

```powershell
python server.py
```

在另一個終端機中，使用相同的環境執行 `python client.py` 。
用戶端會探索現代伺服器並呼叫 `get_time`，此呼叫會傳回
帶時區資訊的 UTC 時間戳記。切勿提交 `.env` ，或將供應商 API 金鑰用作
MCP 存取權杖。

## 你將學到的內容

官方 SDK 的 `TokenVerifier` 及 `AuthSettings` 會強制執行身分驗證、
精確範圍及資源綁定。本階段使用共用的
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py)，它會根據 JWKS 檢查 RS256
簽章、簽發者、受眾、必要的身分聲明，以及
到期時間。解決方案階段要求使用 `Admin.Write` 而非 `mcp:read`.
不再使用固定權杖或自訂標頭解析中介軟體。

SDK 會發佈 `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
未經驗證的呼叫會收到 401，並附有 `WWW-Authenticate` 及中繼資料
指標。缺少必要範圍的有效權杖會收到 403。
為指定資源要求權杖符合 RFC 8707。
此範例會使用現有權杖；不會示範互動式
登入、同意或 PKCE。

執行 [共用的 Python 測試](../../../../tests/python/README.md) ，從
存放庫根目錄執行。這些測試會使用僅供本機測試的 JWKS 簽發者及真實 RSA
簽章，而非略過驗證的驗證器。整合外部簽發者需要
憑證及可信任的簽發者。

來源模式： [官方 SDK 授權](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 檢查你是否理解

此範例會簽發存取權杖嗎？不會。它會驗證來自可信任
簽發者的權杖。

## 疑難排解

如果用戶端無法連線，請確認伺服器正在連接埠 8000 上執行。
若收到 401 或 403，請確認權杖的簽發者、受眾、到期時間，以及 `mcp:read`
範圍均符合設定。請勿分享權杖或包含權杖的記錄。

## 摘要

伺服器會先驗證簽發者提供的權杖，再處理要求。

## 下一步

繼續閱讀 [身分驗證解決方案](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->