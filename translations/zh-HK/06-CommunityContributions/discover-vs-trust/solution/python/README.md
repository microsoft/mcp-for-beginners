# Python 中的「探索」不等於信任

> 本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

驗證本機登錄庫清單，固定使用者核准的工具定義，
並將工具輸出保留為引述資料。請先閱讀 [實驗室概覽](../../README.md)
。

## 先決條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS／/Linux 上，請使用 `source .venv/bin/activate` 取代。唯一的
固定版本為 MCP SDK 2.3.0。結構描述檢查使用 `jsonschema`，而 SDK 亦
已安裝。

## 執行

```powershell
python -W error client.py
```

用戶端會驗證以下三份清單中的 `fixtures`，並啟動 `server.py` 透過
stdio 執行三次，並輸出 JSON 報告。請將其與
[預期輸出](../../README.md#run-the-lab).

選修部分屬於 Beta，並非必修。每次執行都會在一個可用的
`127.0.0.1` 埠啟動測試 fixture，然後將其停止：

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `trust_gate.py` | 清單驗證、套件核對、以來源為鍵的允許清單、定義雜湊、工具閘門，以及引述輸出 |
| `server.py` | 此 `MCPServer` 測試 fixture。使用以下指令執行 `--variant trusted` 或 `--variant changed` 透過 stdio。至於選修部分， `loopback_http` 會在 `127.0.0.1` 提供 AI Catalog 和 Server Card。 |
| `client.py` | 三次執行的操作說明 |
| `server_card.py` | Beta 選修部分的卡片擷取、驗證，以及與 `server/discover` |
| `server_card_elective.py` | 以一種卡片變體執行選修部分 |
| `skill_gate.py` | Skills 選修部分的主機端閘門：資訊清單檢查、綁定來源的核准、按需驗證讀取，以及 `allowed-tools` 授予 |
| `fixtures/skills.json` | 三個已記錄的 `skills/list` 快照：可信、加入檔案，以及描述已變更 |
| `test_discover_vs_trust.py` | 37 個離線測試 |
| `fixtures/` | 有效清單、無效清單、命名空間錯誤的清單，以及帶有其 `mcp-name` 標記的本機套件中繼資料 |
| `schema/` | 固定版本的 registry 和 Server Card 結構描述、其授權條款，以及 [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) 附有 URL、commit 和 SHA-256 雜湊值的 |

## 驗證

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

預期有 37 個測試通過。你亦可以使用以下指令執行測試：
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

測試不會連接以下項目以外的網絡： `127.0.0.1` 亦不需要憑證，而測試 fixture
絕不會寫入任何位置。大部分測試會連接至程序內伺服器。選修部分的
測試會在可用的 loopback 埠啟動 HTTP fixture，而文件所述指令碼的
測試會以 `client.py` 及 `server_card_elective.py` 作為子程序執行，並將
警告視為錯誤。

| 測試類別 | 驗證內容 |
| --- | --- |
| `ListingTests` | 有效清單會通過。無效清單不符合固定版本的結構描述，而命名空間錯誤的清單則因命名空間和擁有權問題而失敗。類似的命名空間、套件不匹配、錯誤的 npm 或 OCI 標記、版本範圍，以及變更過的結構描述位元組都會被拒絕。 |
| `DiscoveryIsNotPermissionTests` | 已探索的工具必須列入允許清單，才可呼叫。 `readOnlyHint` 不代表已獲核准。核准取決於已設定的來源，而非 `serverInfo`. |
| `ToolPoisoningTests` | 未變更的定義會通過。描述變更、新增工具，或只變更註釋，都會被阻擋，直至使用者核准為止。變更過的輸出和注入文字會保留為附有來源資訊的引述資料。 |
| `ServerCardElectiveTests` | Beta 選修部分：準確的卡片會與 `server/discover` 相符且不會授予任何權限；有偏差的卡片則不敵 `server/discover`；無效卡片不符合結構描述；非 loopback 的純 HTTP 會被拒絕，而目錄項目必須且只可有以下其中一項： `url` 或 `data`. |
| `DocumentedScriptsTests` | 兩個指令碼均可使用 `-W error`執行，不會向 stderr 寫入任何內容，並會輸出關鍵結果。 |

返回 [實驗室概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->