# Python 中的企業授權

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行使用者委派、用戶端憑證擴充功能，以及企業管理
授權，並在本機 IdP、本機 MCP 授權伺服器和兩個
本機 MCP 伺服器上。請先閱讀 [課程概覽](../../README.md) 。

> [!CAUTION]
> 這些是教學用測試夾具，不是正式環境程式碼。它們會使用
> 在記憶體中產生的一次性 ES256 金鑰簽署權杖、使用固定時鐘，並透過函式呼叫
> 模擬「HTTP」要求。它們不會發布 JWKS、不會輪替
> 金鑰、不會安全地儲存密碼，也不會開啟通訊端。實際部署時，請使用您的身分識別提供者和
> MCP SDK 的 OAuth 支援。

## 先決條件與設定

請使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請使用 `source .venv/bin/activate` 啟用。
唯一固定的版本是 MCP SDK 2.3.0。它也會安裝 PyJWT 和 `cryptography`，
測試夾具會用它來簽署權杖。若要使用 pytest 執行測試，也請安裝
`"pytest>=9.2.0,<10"`。Python 標準函式庫的 `unittest` 執行器也可以使用。

## 執行

```powershell
python -W error demo.py
```

此示範會執行八種情境，並輸出一份 JSON 報告。報告中絕不
包含權杖。請將它與
[預期輸出](../../README.md#expected-output).

若要重新產生 `../../transcripts`中的 HTTP 逐字稿，請執行：

```powershell
python -W error demo.py --write-transcripts
```

有一項測試會將已提交的逐字稿與最新輸出進行比較，因此每當您變更測試夾具時，
都要重新產生逐字稿。

## 驗證

```powershell
python -W error -m pytest -q
```

或者，不使用 pytest：

```powershell
python -W error -m unittest -v test_enterprise_auth
```

預期會有 33 項測試通過。測試不需要網路：其中一項測試會停用通訊端，並
執行所有情境。每項測試結束時都會進行稽核，依據設定中的限制檢查每個已核發或
已接受的權杖，因此任何會擴大存取權限的流程，都會使執行該流程的測試
失敗。請參閱
[驗證行為](../../README.md#verify-the-behavior) ，了解各項測試對應到
哪些條件。

## 此目錄的內容

| 檔案 | 用途 |
| --- | --- |
| `idp.py` | 企業 IdP。讓使用者登入，接著將 ID 權杖交換為 ID-JAG (RFC 8693) ，並套用群組政策。 |
| `authorization_server.py` | 使用含路徑簽發者的 MCP 授權伺服器。支援 `authorization_code` 搭配 PKCE， `refresh_token`, `client_credentials`以及 ID-JAG 的 JWT bearer 授權。除非已設定，否則不核發重新整理權杖。 |
| `resource_server.py` | MCP 伺服器 HTTP 層。檢查 `typ`, `iss`, `aud`、範圍，以及 `Mcp-Method` 和 `Mcp-Name` 標頭，並提供受保護資源中繼資料。 |
| `discovery.py` | 依 SEP-2351 規定的順序建立中繼資料 URL，並驗證中繼資料。 `issuer`. |
| `client.py` | 三種用戶端：使用者委派、服務，以及 EMA 代理程式。也包含 RFC 9207 檢查、擴充功能交涉、回退機制，以及以簽發者為索引的憑證。 |
| `world.py` | 將各方組合成一個記憶體內的環境，依主機和路徑轉送要求，並拒絕任何不屬於自己的主機。 |
| `tokens.py` | 僅供教學使用的 JWT 簽署與驗證輔助工具。 |
| `wire.py` | 簡易的 HTTP 類型要求與回應。 |
| `asgi.py` | ASGI 配接器，讓 MCP SDK 的 OAuth 提供者可以在程序內呼叫測試夾具。 |
| `demo.py` | 執行情境、輸出報告，並產生逐字稿。 |
| `test_enterprise_auth.py` | 測試。 |

## 嘗試不同的測試夾具設定

`world.build_world()` 可接受關鍵字引數，讓您一次變更一項設定。
例如，關閉授權伺服器中繼資料內的 ID-JAG 設定檔
並為 EMA 代理程式提供回退用戶端。在此目錄中：

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

預期輸出：

```text
200 ['fallback:authorization_code']
```

若沒有 `fallback=`，代理程式會引發 `ExtensionUnavailable` ，且在
送出任何權杖要求之前。請參閱 `build_world` 中的 `world.py` 其他設定，例如
以及 `metadata_location`, `issue_refresh_tokens`, `include_iss`，以及
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->