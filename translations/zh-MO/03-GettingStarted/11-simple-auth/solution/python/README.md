# 驗證具範圍限制的 OAuth 存取權杖

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個本機 MCP 伺服器，接受由受信任發行者簽發的具範圍限制權杖。

## 你將學到甚麼

驗證權杖的簽章和聲明，並要求指定的權限範圍。

## 必要條件

使用 CPython **3.13.17**, **mcp==2.3.0**, 及 **PyJWT==2.15.1**.
你需要一個受信任的發行者，能為此本機資源簽發存取權杖。
如需了解 JWT、RS256 和 JWKS 的術語，請參閱
[JWT 實驗](../../code/jwt-lab/python/README.md).

## 設定並執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate` 及
`[ -e .env ] || cp .env.example .env`。複製步驟會保留現有的
`.env` 檔案。
設定 `OAUTH_ISSUER`, `OAUTH_JWKS_URL`，以及 `MCP_RESOURCE` 為你受信任的
授權伺服器和本機端點。此資源必須是
`http://127.0.0.1:8000/mcp` 以執行此啟動命令。
取得存取權杖，並設定該資源/受眾和完全相符的權限範圍
`Admin.Write`；設定 `MCP_ACCESS_TOKEN`。驗證器要求 `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`，以及以空格分隔的 `scope` 字串。
發行者設定必須與權杖中的確切發行者 URL 一致。
在本機開發環境以外，請對發行者和 JWKS 使用 HTTPS。

```powershell
python server.py
```

在另一個使用相同環境的終端機中，執行 `python client.py`.
結果會包含目前時間，並帶有 `+00:00` UTC 時差。
切勿提交 `.env`. `util.py` 會驗證權杖；它不再產生
權杖，也不會將憑證寫入 `.env`.

## 你學到和驗證的內容

伺服器會透過已設定的 JWKS URL 驗證 RS256 簽章，
發行者、受眾、到期時間、身分聲明，以及完全相符的權限範圍。
SDK `AuthSettings(validate_token_resource=True)` 會加入資源綁定。
SDK 提供 RFC 9728 受保護資源中繼資料和 401 挑戰；
RFC 8707 會將已簽發的權杖綁定至此資源。
伺服器不會將存取權杖轉發至其他服務。

此 [基本階段](../../code/basic/python/README.md) 共用此驗證器，但
要求 `mcp:read`；本階段示範不同的授權政策。
此 [JWT 實驗](../../code/jwt-lab/python/README.md) 會講解簽章，而非
OAuth 簽發。兩個階段都不能取代真正的授權伺服器。

請從 [共用的 Python 測試](../../../tests/python/README.md) 執行
儲存庫根目錄。測試會啟動真正的 HTTP 接聽程式，並測試僅供測試使用的 JWKS
發行者、格式錯誤的 bearer 標頭、無效簽章、發行者/受眾/到期時間
錯誤、完全相符的權限範圍檢查、中繼資料、UTC 時間戳記，以及 Host/Origin 檢查。
這些離線測試無法證明與外部發行者整合或互動式
登入/PKCE 的運作；這些功能需要另行設定授權伺服器。

原始碼範例： [官方 SDK 授權](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 檢查你是否理解

此伺服器會簽發權杖嗎？不會。它會驗證由已設定的
授權伺服器提供的存取權杖。

## 疑難排解

如果用戶端無法連線，請確認伺服器正在連接埠 8000 上執行。
如果出現 401 或 403，請確認權杖的發行者、受眾、到期時間和
`Admin.Write` 權限範圍均與設定相符。請勿分享權杖或包含權杖的記錄
檔案。

## 摘要

伺服器會驗證由發行者提供的權杖，並強制執行所需的權限範圍。

## 下一步

繼續前往 [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->