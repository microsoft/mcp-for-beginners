# Python 中的企業驗證

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行用戶委派、客戶端憑證擴充功能，以及企業管理式
授權，並使用本機 IdP、本機 MCP 授權伺服器及兩個
本機 MCP 伺服器。請先閱讀 [課程概覽](../../README.md) 。

> [!CAUTION]
> 這些是教學用測試資料，並非正式環境程式碼。它們會使用在記憶體中產生的
> 一次性 ES256 金鑰簽署 token，使用固定時鐘，並透過函式呼叫來模擬
> 「HTTP」請求。它們不會發佈 JWKS、不會輪換
> 金鑰、不會安全地儲存密碼，亦不會開啟 socket。正式部署時，請使用你的身分提供者及
> MCP SDK 的 OAuth 支援。

## 先決條件與設定

請使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請使用 `source .venv/bin/activate` 取代。
唯一固定的版本是 MCP SDK 2.3.0。它亦會安裝 PyJWT 和 `cryptography`，供
測試資料用來簽署 token。若要使用 pytest 執行測試，亦請安裝
`"pytest>=9.2.0,<10"`。標準程式庫的 `unittest` 執行器亦可使用。

## 執行

```powershell
python -W error demo.py
```

此示範會執行八個情境，並輸出一份 JSON 報告。報告絕不會
包含 token。請將它與
[預期輸出](../../README.md#expected-output).

若要重新產生 HTTP transcripts，請在 `../../transcripts`中執行：

```powershell
python -W error demo.py --write-transcripts
```

有一項測試會將已提交的 transcripts 與新輸出進行比較，因此每次更改測試資料時，
都要重新產生它們。

## 驗證

```powershell
python -W error -m pytest -q
```

或者，不使用 pytest：

```powershell
python -W error -m unittest -v test_enterprise_auth
```

預期會有 33 項測試通過。測試毋須連線至網絡：其中一項測試會停用 socket，並
執行每個情境。每項測試結束時都會進行稽核，根據設定中的限制檢查每個已簽發或
已接受的 token，因此任何會擴大存取權限的流程，都會令執行該流程的測試失敗。請參閱
驗證行為
[。](../../README.md#verify-the-behavior) 查看各項準則所對應的測試
。

## 此目錄的內容

| 檔案 | 用途 |
| --- | --- |
| `idp.py` | 企業 IdP。為使用者登入，然後將 ID token 兌換為 ID-JAG (（RFC 8693）) ，並套用群組政策。 |
| `authorization_server.py` | 使用帶有路徑的 issuer 的 MCP 授權伺服器。支援 `authorization_code` 採用 PKCE 的 `refresh_token`, `client_credentials`，以及適用於 ID-JAG 的 JWT bearer grant。除非經設定，否則不會接受 refresh token。 |
| `resource_server.py` | MCP 伺服器 HTTP 層。檢查 `typ`, `iss`, `aud`，以及 `Mcp-Method` 及 `Mcp-Name` 標頭，並提供受保護資源中繼資料。 |
| `discovery.py` | 按照 SEP-2351 指定的次序建立中繼資料 URL，並檢查中繼資料 `issuer`. |
| `client.py` | 三個客戶端：用戶委派、服務及 EMA 代理程式。亦包括 RFC 9207 檢查、擴充功能協商、後備方案，以及以 issuer 為索引的憑證。 |
| `world.py` | 將各方連接至同一個記憶體內的環境，按主機及路徑轉送請求，並拒絕任何不屬於自身的主機。 |
| `tokens.py` | 僅供教學使用的 JWT 簽署及驗證輔助工具。 |
| `wire.py` | 外形類似 HTTP 的精簡請求及回應類型。 |
| `asgi.py` | ASGI 配接器，讓 MCP SDK 的 OAuth 提供者可在程序內呼叫這些測試資料。 |
| `demo.py` | 執行情境、輸出報告及呈現 transcripts。 |
| `test_enterprise_auth.py` | 測試。 |

## 嘗試不同的測試設定

`world.build_world()` 接受關鍵字引數，每次只更改一項設定。
例如，停用授權伺服器中繼資料內的 ID-JAG profile，
並為 EMA 代理程式設定一個後備客戶端。在此目錄中：

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

預期輸出：

```text
200 ['fallback:authorization_code']
```

若沒有 `fallback=`，代理程式會在 `ExtensionUnavailable` 之前發出
請參閱 `build_world` 中的 `world.py` 以查看其他設定，
例如 `metadata_location`, `issue_refresh_tokens`, `include_iss`。
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->