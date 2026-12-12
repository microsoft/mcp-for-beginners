# Python 中的企業驗證

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在本機 IdP、本機 MCP 授權伺服器及兩個本機 MCP 伺服器上執行使用者委派、用戶端憑證擴充功能，以及企業管理
授權。請先閱讀
課程概覽 [課程概覽](../../README.md) 。

> [!CAUTION]
> 這些是教學用測試夾具，並非正式環境程式碼。它們會使用在記憶體中產生的一次性 ES256 金鑰簽署權杖，
> 使用固定時鐘，並透過函式呼叫處理
> 「HTTP」請求。它們不會發布 JWKS、不會輪替金鑰、不會安全地儲存機密，
> 也不會開啟通訊端。在實際部署中，請使用你的身分識別提供者
> 及 MCP SDK 的 OAuth 支援。

## 先決條件及設定

請使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux 上，請使用 `source .venv/bin/activate` 代替。
唯一固定版本的依賴項是 MCP SDK 2.3.0。它亦會安裝 PyJWT 及 `cryptography`，而
測試夾具會用它們簽署權杖。若要使用 pytest 執行測試，亦請安裝
`"pytest>=9.2.0,<10"`。標準程式庫的 `unittest` 執行器亦可使用。

## 執行

```powershell
python -W error demo.py
```

示範會執行八個情境，並列印一份 JSON 報告。報告絕不會
包含權杖。請將報告與
[預期輸出](../../README.md#expected-output).

若要重新產生 `../../transcripts`中的 HTTP 逐字稿，請執行：

```powershell
python -W error demo.py --write-transcripts
```

有一項測試會比較已提交的逐字稿與最新輸出，因此每當你變更測試夾具時，
都要重新產生逐字稿。

## 驗證

```powershell
python -W error -m pytest -q
```

或者，不使用 pytest：

```powershell
python -W error -m unittest -v test_enterprise_auth
```

預期有 33 項測試通過。這些測試不需要網絡：其中一項測試會停用通訊端，並
執行所有情境。每項測試結束時都會進行稽核，根據設定中的限制檢查每個已簽發或
已接受的權杖，因此任何擴大存取權限的流程，都會令執行該流程的測試失敗。請參閱
驗證行為
[驗證行為](../../README.md#verify-the-behavior) ，了解各項測試如何對應
至每項準則。

## 此目錄包含的內容

| 檔案 | 用途 |
| --- | --- |
| `idp.py` | 企業 IdP。為使用者登入，然後將 ID 權杖交換為 ID-JAG (RFC 8693) ，並受群組政策約束。 |
| `authorization_server.py` | 具有含路徑 issuer 的 MCP 授權伺服器。支援 `authorization_code` 搭配 PKCE 的 `refresh_token`, `client_credentials`，以及用於 ID-JAG 的 JWT bearer grant。除非有設定，否則不會接受 refresh token。 |
| `resource_server.py` | MCP 伺服器 HTTP 層。檢查 `typ`, `iss`, `aud`、scope 及 `Mcp-Method` 和 `Mcp-Name` 標頭，並提供受保護資源中繼資料。 |
| `discovery.py` | 按照 SEP-2351 的順序建立中繼資料 URL，並檢查中繼資料 `issuer`. |
| `client.py` | 三種用戶端：使用者委派、服務及 EMA 代理程式。亦包括 RFC 9207 檢查、擴充功能協商、後備方案，以及按 issuer 識別的憑證。 |
| `world.py` | 將各方連接至同一個記憶體內的環境，按主機和路徑路由請求，並拒絕任何不屬於自己的主機。 |
| `tokens.py` | 僅供教學使用的 JWT 簽署及驗證輔助工具。 |
| `wire.py` | 簡易的 HTTP 形式請求及回應類型。 |
| `asgi.py` | ASGI 配接器，讓 MCP SDK 的 OAuth 提供者可在程序內呼叫測試夾具。 |
| `demo.py` | 執行情境、列印報告及呈現逐字稿。 |
| `test_enterprise_auth.py` | 測試。 |

## 試用不同的測試夾具設定

`world.build_world()` 接受可逐項變更設定的關鍵字引數。
例如，關閉授權伺服器中繼資料內的 ID-JAG 設定檔，
並為 EMA 代理程式設定後備用戶端。在此目錄中：

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

預期輸出：

```text
200 ['fallback:authorization_code']
```

若沒有 `fallback=`，代理程式會在 `ExtensionUnavailable` 發出任何權杖請求之前引發
。請參閱 `build_world` 中的 `world.py` ，了解其他設定，例如
例如 `metadata_location`, `issue_refresh_tokens`, `include_iss`，以及
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->