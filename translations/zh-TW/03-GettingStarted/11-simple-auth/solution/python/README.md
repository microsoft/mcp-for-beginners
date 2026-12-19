# 驗證受限範圍的 OAuth 存取權杖

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行接受來自受信任簽發者之受限範圍權杖的本機 MCP 伺服器。

## 學習內容

驗證權杖的簽章與宣告，並要求特定範圍。

## 先決條件

使用 CPython **3.13.17**, **mcp==2.3.0**, 和 **PyJWT==2.15.1**.
您需要一個受信任的簽發者，能為此本機資源簽發存取權杖。
關於 JWT、RS256 和 JWKS 術語，請參閱
[JWT 實驗](../../code/jwt-lab/python/README.md).

## 設定並執行

從此目錄執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate` 和
`[ -e .env ] || cp .env.example .env`。複製步驟會保留現有的
`.env` 檔案。
設定 `OAUTH_ISSUER`, `OAUTH_JWKS_URL`，並設定 `MCP_RESOURCE` 為受信任的
授權伺服器和本機端點。此資源必須是
`http://127.0.0.1:8000/mcp` 才能使用此啟動命令。
取得具有該資源/受眾和完全相符的範圍
`Admin.Write`；設定 `MCP_ACCESS_TOKEN`。驗證器要求 `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`，以及以空格分隔的 `scope` 字串。
保持簽發者設定與權杖中的簽發者 URL 完全一致。
在本機開發環境之外，請對簽發者與 JWKS 使用 HTTPS。

```powershell
python server.py
```

在另一個使用相同環境的終端機中，執行 `python client.py`.
結果包含目前時間，並帶有 `+00:00` UTC 偏移量。
切勿提交 `.env`. `util.py` 會驗證權杖；它不再產生
權杖或將憑證寫入 `.env`.

## 您將學到並驗證的內容

伺服器會透過設定的 JWKS URL 驗證 RS256 簽章、
簽發者、受眾、到期時間、身分宣告，以及範圍的完全相符情形。
SDK `AuthSettings(validate_token_resource=True)` 會加入資源綁定。
SDK 提供 RFC 9728 受保護資源中繼資料與 401 挑戰；
RFC 8707 會將簽發的權杖綁定至此資源。
伺服器不會將存取權杖轉送至其他服務。

此 [基本階段](../../code/basic/python/README.md) 使用相同的驗證器，但
要求 `mcp:read`；本階段示範不同的授權政策。
此 [JWT 實驗](../../code/jwt-lab/python/README.md) 說明簽章，而非
OAuth 權杖簽發。這兩個階段都不能取代實際的授權伺服器。

執行 [共用的 Python 測試](../../../tests/python/README.md) 從
存放庫根目錄執行。這些測試會使用實際的 HTTP 監聽器和僅供測試的 JWKS
簽發者、格式錯誤的 Bearer 標頭、無效簽章、簽發者/受眾/到期時間
錯誤、範圍完全相符檢查、中繼資料、UTC 時間戳記，以及 Host/Origin 檢查。
這些離線測試無法驗證外部簽發者整合或互動式
登入/PKCE；這些都需要另外設定授權伺服器。

來源模式： [官方 SDK 授權](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 理解確認

這個伺服器會簽發權杖嗎？不會。它會驗證來自已設定之
授權伺服器的存取權杖。

## 疑難排解

如果用戶端無法連線，請確認伺服器正在連接埠 8000 上執行。
若收到 401 或 403，請確認權杖的簽發者、受眾、到期時間，以及
`Admin.Write` 範圍符合設定。請勿分享權杖或包含
該權杖的記錄。

## 摘要

伺服器會驗證簽發者提供的權杖，並強制要求必要範圍。

## 接下來

繼續閱讀 [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->