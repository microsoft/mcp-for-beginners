# Python 中的企業級驗證

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行使用者委派、用戶端憑證擴充功能，以及企業管理
授權，並連接本機 IdP、本機 MCP 授權伺服器，以及兩個
本機 MCP 伺服器。請先閱讀 [課程概覽](../../README.md) 再開始。

> [!CAUTION]
> 這些只是教學用的測試裝置，並非生產環境程式碼。它們使用
> 在記憶體中產生的一次性 ES256 金鑰簽署 token，使用固定時鐘，並透過函式呼叫
> 模擬「HTTP」請求。它們不會發布 JWKS、輪換
> 金鑰、安全地儲存秘密資料，或開啟 socket。實際部署時，請使用你的身分識別提供者及
> MCP SDK 的 OAuth 支援。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/Linux，請使用 `source .venv/bin/activate` 代替。
唯一固定的版本是 MCP SDK 2.3.0。它亦會安裝 PyJWT 和 `cryptography`，而這些套件
會由測試裝置用來簽署 token。若要使用 pytest 執行測試，亦請安裝
`"pytest>=9.2.0,<10"`。標準程式庫的 `unittest` 執行器亦可使用。

## 執行

```powershell
python -W error demo.py
```

示範會執行八個情境，並輸出一份 JSON 報告。報告不會
包含任何 token。請將其與
[預期輸出](../../README.md#expected-output).

若要重新產生 HTTP 傳輸記錄至 `../../transcripts`，請執行：

```powershell
python -W error demo.py --write-transcripts
```

有一項測試會將已提交的傳輸記錄與新產生的輸出進行比較，因此每次變更測試裝置時，請重新產生這些記錄。
因此每次變更測試裝置時，請重新產生這些記錄。

## 驗證

```powershell
python -W error -m pytest -q
```

或者，不使用 pytest：

```powershell
python -W error -m unittest -v test_enterprise_auth
```

預期會有 33 項測試通過。測試不需要網絡：其中一項會停用 socket，並
執行所有情境。每項測試結束時都會進行稽核，根據組態中的限制檢查每個已簽發或
已接受的 token，因此若某流程擴大了
存取權限，執行該流程的測試便會失敗。請參閱
[驗證行為](../../README.md#verify-the-behavior) ，了解各項測試對應
的準則。

## 此目錄的內容

| 檔案 | 用途 |
| --- | --- |
| `idp.py` | 企業 IdP。讓使用者登入，然後將 ID token 交換為 ID-JAG，並受 (RFC 8693) 群組政策規管。 |
| `authorization_server.py` | 使用含路徑 issuer 的 MCP 授權伺服器。支援 `authorization_code` 搭配 PKCE 的 `refresh_token`, `client_credentials`，以及 ID-JAG 的 JWT bearer 授權授予流程。除非已設定，否則不接受 refresh token。 |
| `resource_server.py` | MCP 伺服器的 HTTP 層。檢查 `typ`, `iss`, `aud`、範圍，以及 `Mcp-Method` 和 `Mcp-Name` 標頭，並提供受保護資源中繼資料。 |
| `discovery.py` | 按照 SEP-2351 的次序建立中繼資料 URL，並檢查中繼資料 `issuer`. |
| `client.py` | 三種用戶端：使用者委派、服務，以及 EMA 代理程式。亦包括 RFC 9207 檢查、擴充功能協商、後備方案，以及以 issuer 為鍵的憑證。 |
| `world.py` | 將各方連接至同一個記憶體內的環境，按主機及路徑轉送請求，並拒絕任何不屬於它的主機。 |
| `tokens.py` | 僅供教學用途的 JWT 簽署及驗證輔助工具。 |
| `wire.py` | 類似 HTTP 的小型請求及回應類型。 |
| `asgi.py` | ASGI 介接器，讓 MCP SDK 的 OAuth 提供者可在同一程序內呼叫測試裝置。 |
| `demo.py` | 執行情境、輸出報告，並產生傳輸記錄。 |
| `test_enterprise_auth.py` | 測試。 |

## 試用不同的測試裝置設定

`world.build_world()` 可接收關鍵字引數，讓你每次只變更一項設定。
例如，在授權伺服器中繼資料中停用 ID-JAG 設定檔
，並為 EMA 代理程式提供後備用戶端。在此目錄中執行：

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

預期輸出：

```text
200 ['fallback:authorization_code']
```

若沒有 `fallback=`，代理程式會引發 `ExtensionUnavailable` ，在發出
任何 token 請求之前。請參閱 `build_world` 中的 `world.py` ，了解其他設定，例如
，例如 `metadata_location`, `issue_refresh_tokens`, `include_iss`，以及
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->