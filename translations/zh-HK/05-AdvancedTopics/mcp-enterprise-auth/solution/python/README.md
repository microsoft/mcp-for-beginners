# 企業級 Python 驗證

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行使用者委派、用戶端憑證擴充功能，以及企業管理式
授權，並以本機 IdP、本機 MCP 授權伺服器及兩個
本機 MCP 伺服器。請先閱讀 [課程概覽](../../README.md) 。

> [!CAUTION]
> 這些是教學用測試 fixture，並非正式環境程式碼。它們會使用
> 在記憶體中產生的一次性 ES256 金鑰簽署 token、使用固定時鐘，並透過函式呼叫處理
> 「HTTP」要求。它們不會發布 JWKS、不會輪換
> 金鑰、不會安全地儲存密碼，也不會開啟 socket。實際部署時請使用你的身分識別提供者及
> MCP SDK 的 OAuth 支援。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/／Linux，請啟用 `source .venv/bin/activate` 代替。
唯一固定版本的是 MCP SDK 2.3.0。它亦會安裝 PyJWT 及 `cryptography`，而
測試 fixture 會用它來簽署 token。若要使用 pytest 執行測試，亦請安裝
`"pytest>=9.2.0,<10"`。標準庫的 `unittest` 執行程式亦可使用。

## 執行

```powershell
python -W error demo.py
```

示範會執行八個情境，並輸出一份 JSON 報告。報告絕不會
包含 token。請將它與
[預期輸出](../../README.md#expected-output).

若要重新產生 `../../transcripts`中的 HTTP 對話記錄，請執行：

```powershell
python -W error demo.py --write-transcripts
```

測試會將已提交的對話記錄與最新輸出比較，因此每當你更改 fixture 時，
都要重新產生。

## 驗證

```powershell
python -W error -m pytest -q
```

或者，不使用 pytest：

```powershell
python -W error -m unittest -v test_enterprise_auth
```

預期有 33 個測試通過。測試不需要網絡：其中一個測試會停用 socket 並
執行所有情境。每項測試結束時都會進行 audit，檢查每個已發出或
已接受的 token 是否符合從設定中取得的限制，因此若某個流程擴大了
存取權限，執行該流程的測試便會失敗。請參閱
[驗證行為](../../README.md#verify-the-behavior) ，了解各項測試對應
至每項準則。

## 此目錄的內容

| 檔案 | 用途 |
| --- | --- |
| `idp.py` | 企業 IdP。為使用者登入，然後將 ID token 交換為 ID-JAG (RFC 8693) ，並套用群組政策。 |
| `authorization_server.py` | MCP 授權伺服器，使用包含路徑的 issuer。支援 `authorization_code` 配合 PKCE， `refresh_token`, `client_credentials`，以及用於 ID-JAG 的 JWT bearer grant。除非有設定，否則不接受 refresh token。 |
| `resource_server.py` | MCP 伺服器 HTTP 層。檢查 `typ`, `iss`, `aud`、scope 及 `Mcp-Method` 和 `Mcp-Name` 標頭，並提供受保護資源中繼資料。 |
| `discovery.py` | 按照 SEP-2351 的次序建構中繼資料 URL，並檢查中繼資料 `issuer`. |
| `client.py` | 三個用戶端：使用者委派、服務及 EMA 代理程式。亦包括 RFC 9207 檢查、擴充功能協商、後備方案，以及按 issuer 編列的憑證。 |
| `world.py` | 將各方連接至單一記憶體內環境，按主機及路徑轉送要求，並拒絕任何不屬於自己的主機。 |
| `tokens.py` | 僅供教學使用的 JWT 簽署及驗證輔助工具。 |
| `wire.py` | 小型、具 HTTP 形式的要求及回應類型。 |
| `asgi.py` | ASGI adapter，讓 MCP SDK 的 OAuth providers 可在程序內呼叫這些 fixture。 |
| `demo.py` | 執行情境、輸出報告及呈現對話記錄。 |
| `test_enterprise_auth.py` | 測試。 |

## 試用不同的 fixture 設定

`world.build_world()` 接受關鍵字引數，可一次更改一項設定。
例如，關閉授權伺服器中繼資料內的 ID-JAG profile
並為 EMA 代理程式提供後備用戶端。在此目錄中：

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

預期輸出：

```text
200 ['fallback:authorization_code']
```

若沒有 `fallback=`，代理程式會在 `ExtensionUnavailable` 發出任何 token 要求之前引發
。其他設定請參閱 `build_world` 中的 `world.py` ，例如
及 `metadata_location`, `issue_refresh_tokens`, `include_iss`，和
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->