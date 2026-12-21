# Python 中的企業驗證

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在本機 IdP、本機 MCP 授權伺服器，以及兩個本機 MCP 伺服器上執行使用者委派、用戶端憑證擴充功能與 Enterprise-Managed
Authorization。請先閱讀
課程概覽 [，再開始。](../../README.md) 。

> [!CAUTION]
> 這些是教學用測試裝置，並非正式環境程式碼。它們使用記憶體中產生的
> 臨時 ES256 金鑰簽署權杖、使用固定時鐘，並透過函式呼叫來路由
> 「HTTP」請求。它們不會發布 JWKS、不會輪替
> 金鑰、不會安全地儲存密鑰，也不會開啟通訊端。實際部署時，請使用你的身分提供者以及
> MCP SDK 的 OAuth 支援。

## 先決條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請使用 `source .venv/bin/activate` 啟用。
唯一固定的版本是 MCP SDK 2.3.0。它也會安裝 PyJWT 和 `cryptography`，這些
測試裝置會用來簽署權杖。若要使用 pytest 執行測試，也請安裝
`"pytest>=9.2.0,<10"`。標準函式庫的 `unittest` 執行器也可以使用。

## 執行

```powershell
python -W error demo.py
```

此示範會執行八種情境並輸出一份 JSON 報告。報告中絕不
會包含權杖。請將報告與
[預期輸出](../../README.md#expected-output).

進行比對。若要重新產生 `../../transcripts`中的 HTTP 傳輸記錄，請執行：

```powershell
python -W error demo.py --write-transcripts
```

有一項測試會將已提交的傳輸記錄與新產生的輸出進行比對，因此每當你變更測試裝置時，
都要重新產生這些記錄。

## 驗證

```powershell
python -W error -m pytest -q
```

或者，不使用 pytest：

```powershell
python -W error -m unittest -v test_enterprise_auth
```

預期會有 33 項測試通過。測試不需要網路：其中一項測試會停用通訊端，並
執行所有情境。每項測試結束時都會執行稽核，根據設定中的限制檢查每個已簽發或
已接受的權杖，因此若某個流程擴大了存取範圍，執行該流程的測試就會失敗。請參閱
各項測試對應的
[行為驗證](../../README.md#verify-the-behavior) ，了解測試如何對應
至各項準則。

## 此目錄的內容

| 檔案 | 用途 |
| --- | --- |
| `idp.py` | 企業 IdP。登入使用者，接著將 ID 權杖交換為 ID-JAG (RFC 8693) ，並套用群組原則。 |
| `authorization_server.py` | 採用含路徑簽發者的 MCP 授權伺服器。支援 `authorization_code` 搭配 PKCE 的 `refresh_token`, `client_credentials`，以及用於 ID-JAG 的 JWT bearer 授權授予。除非有設定，否則不提供重新整理權杖。 |
| `resource_server.py` | MCP 伺服器 HTTP 層。檢查 `typ`, `iss`, `aud`、範圍，以及 `Mcp-Method` 與 `Mcp-Name` 標頭，並提供受保護資源中繼資料。 |
| `discovery.py` | 依照 SEP-2351 的順序建立中繼資料 URL，並檢查中繼資料 `issuer`. |
| `client.py` | 三種用戶端：使用者委派、服務，以及 EMA 代理程式。也包含 RFC 9207 檢查、擴充功能協商、回退機制，以及依簽發者識別的憑證。 |
| `world.py` | 將各方連接至同一個記憶體內的環境，依主機和路徑路由請求，並拒絕任何不屬於自己的主機。 |
| `tokens.py` | 僅供教學使用的 JWT 簽署與驗證輔助工具。 |
| `wire.py` | 精簡、類似 HTTP 的請求與回應型別。 |
| `asgi.py` | ASGI 配接器，讓 MCP SDK 的 OAuth 提供者可在同一個處理程序中呼叫測試裝置。 |
| `demo.py` | 執行情境、輸出報告並產生傳輸記錄。 |
| `test_enterprise_auth.py` | 測試。 |

## 嘗試不同的測試裝置設定

`world.build_world()` 接受關鍵字引數，可逐次變更一項設定。
例如，關閉授權伺服器中繼資料內的 ID-JAG 設定檔
並為 EMA 代理程式設定一個回退用戶端。在此目錄中：

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

預期輸出：

```text
200 ['fallback:authorization_code']
```

若沒有 `fallback=`，代理程式會在送出任何 `ExtensionUnavailable` 權杖請求之前引發
。請閱讀 `build_world` 中的 `world.py` ，了解其他設定，例如
與 `metadata_location`, `issue_refresh_tokens`, `include_iss`。
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->