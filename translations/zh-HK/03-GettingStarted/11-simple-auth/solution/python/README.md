# 驗證具範圍限制的 OAuth 存取權杖

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個本機 MCP 伺服器，接收由可信任簽發者簽發的具範圍限制權杖。

## 你將學到的內容

驗證權杖的簽章和聲明，並要求指定範圍。

## 先決條件

使用 CPython **3.13.17**, **mcp==2.3.0**, 和 **PyJWT==2.15.1**.
你需要一個可信任的簽發者，能為這個本機資源簽發存取權杖。
如需了解 JWT、RS256 和 JWKS 的術語，請參閱
[JWT 實驗課程](../../code/jwt-lab/python/README.md).

## 設定及執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate` 以及
`[ -e .env ] || cp .env.example .env`。複製步驟會保留現有的
`.env` 檔案。
設定 `OAUTH_ISSUER`, `OAUTH_JWKS_URL`，以及 `MCP_RESOURCE` ，以配合你信任的
授權伺服器和本機端點。資源必須是
`http://127.0.0.1:8000/mcp` 才能使用此啟動命令。
取得存取權杖，並使用該資源/作為受眾，並使用完全相同的範圍
`Admin.Write`；設定 `MCP_ACCESS_TOKEN`。驗證器要求 `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`，以及以空格分隔的 `scope` 字串。
簽發者設定必須與權杖中的簽發者 URL 完全一致。
在本機開發環境以外，請使用 HTTPS 連接簽發者和 JWKS。

```powershell
python server.py
```

在另一個使用相同環境的終端機中，執行 `python client.py`.
結果包含目前時間，以及 `+00:00` UTC 時差。
切勿提交 `.env`. `util.py` 會驗證權杖；它不再產生
權杖或將憑證寫入 `.env`.

## 你將學到及驗證的內容

伺服器透過已設定的 JWKS URL 驗證 RS256 簽章、
簽發者、受眾、有效期、身份聲明，以及是否完全符合指定範圍。
SDK `AuthSettings(validate_token_resource=True)` 會加入資源綁定。
SDK 會提供 RFC 9728 受保護資源中繼資料和 401 質詢；
RFC 8707 會將已簽發的權杖綁定至此資源。
伺服器不會將存取權杖轉發至其他服務。

「 [基本階段](../../code/basic/python/README.md) 會使用此驗證器，但
要求 `mcp:read`；此階段示範不同的授權政策。
「 [JWT 實驗課程](../../code/jwt-lab/python/README.md) 會說明簽章，而非
OAuth 簽發。兩個階段都不能取代真正的授權伺服器。

請從 [共用的 Python 測試](../../../tests/python/README.md) 執行，位置為
存放庫根目錄。這些測試會啟動真正的 HTTP 監聽器，並使用僅供測試的 JWKS
簽發者、格式錯誤的 bearer 標頭、無效簽章，以及簽發者/受眾/有效期
失敗、精確範圍檢查、中繼資料、UTC 時間戳記，以及 Host/Origin 檢查。
這些離線測試不會驗證外部簽發者整合或互動式
登入/PKCE；這些都需要另行設定授權伺服器。

程式碼模式： [官方 SDK 授權](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 測試一下你是否理解

此伺服器會簽發權杖嗎？不會。它會驗證由已設定的
授權伺服器簽發的存取權杖。

## 疑難排解

如果用戶端無法連線，請檢查伺服器是否正在連接埠 8000 上執行。
如果收到 401 或 403，請確認權杖的簽發者、受眾、有效期，以及
`Admin.Write` 範圍是否符合設定。請勿分享權杖或包含
權杖的記錄。

## 摘要

伺服器會驗證由簽發者提供的權杖，並強制要求指定範圍。

## 下一步

繼續學習 [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->