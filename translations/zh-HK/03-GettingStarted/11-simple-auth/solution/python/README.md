# 驗證具範圍限制的 OAuth 存取權杖

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個本機 MCP 伺服器，接受來自受信任簽發者的具範圍限制權杖。

## 你將學到

驗證權杖的簽章和聲明，並要求特定範圍。

## 先決條件

使用 CPython **3.13.17**, **mcp==2.3.0**, 和 **PyJWT==2.15.1**.
你需要一個受信任的簽發者，能為此本機資源簽發存取權杖。
如需了解 JWT、RS256 和 JWKS 術語，請參閱
[JWT 實驗](../../code/jwt-lab/python/README.md).

## 設定及執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，請使用 `source .venv/bin/activate` 和
`[ -e .env ] || cp .env.example .env`。複製步驟會保留現有的
`.env` 檔案。
設定 `OAUTH_ISSUER`, `OAUTH_JWKS_URL`，以及 `MCP_RESOURCE` 以供你信任的
授權伺服器和本機端點使用。此資源必須是
`http://127.0.0.1:8000/mcp` 才能使用此啟動命令。
取得具有該資源/受眾及完全相符範圍的存取權杖
`Admin.Write`；設定 `MCP_ACCESS_TOKEN`。驗證器要求 `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`，以及以空格分隔的 `scope` 字串。
issuer 設定必須與權杖中的確切 issuer URL 一致。
在本機開發環境以外，請使用 HTTPS 連線至 issuer 和 JWKS。

```powershell
python server.py
```

在另一個使用相同環境的終端機中，執行 `python client.py`.
結果包含目前時間，並帶有 `+00:00` UTC 時差。
絕不要提交 `.env`. `util.py` 會驗證權杖；現在不再產生
權杖或將憑證寫入 `.env`.

## 你會學到及驗證的內容

伺服器會透過已設定的 JWKS URL 驗證 RS256 簽章、
issuer、受眾、到期時間、身份聲明，以及是否完全符合指定範圍。
SDK `AuthSettings(validate_token_resource=True)` 會加入資源綁定。
SDK 提供 RFC 9728 受保護資源中繼資料和 401 挑戰；
RFC 8707 會將已簽發的權杖綁定至此資源。
伺服器不會將存取權杖轉發至其他服務。

這個 [基本階段](../../code/basic/python/README.md) 共用此驗證器，但
要求 `mcp:read`；此階段展示不同的授權政策。
這個 [JWT 實驗](../../code/jwt-lab/python/README.md) 會解釋簽章，而非
OAuth 簽發流程。任何一個階段都不能取代真正的授權伺服器。

請從 [共用的 Python 測試](../../../tests/python/README.md) 所在的
程式碼儲存庫根目錄執行。這些測試會使用真正的 HTTP 監聽器和僅供測試使用的 JWKS
issuer、格式錯誤的 bearer 標頭、無效簽章、issuer/受眾/到期時間
錯誤、完全符合範圍的檢查、中繼資料、UTC 時間戳記，以及 Host/Origin 檢查。
這些離線測試不能證明已整合外部 issuer 或互動式
登入/PKCE；這些功能需要另外設定授權伺服器。

來源範例： [官方 SDK 授權](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 檢查你是否理解

此伺服器會簽發權杖嗎？不會。它會驗證來自已設定
授權伺服器的存取權杖。

## 疑難排解

如果用戶端無法連線，請檢查伺服器是否正在連接埠 8000 上執行。
如果出現 401 或 403，請確認權杖的 issuer、受眾、到期時間，以及
`Admin.Write` 範圍是否符合設定。請勿分享權杖或包含
權杖的記錄。

## 摘要

伺服器會驗證由 issuer 提供的權杖，並強制要求指定範圍。

## 下一步

繼續前往 [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->