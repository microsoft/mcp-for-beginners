# 在 Python 中，發現不等於信任

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

驗證本機 registry 列表，固定人員核准的工具定義，
並將工具輸出保留為引述資料。請先閱讀 [實驗室概覽](../../README.md)
。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上，/Linux 上，使用 `source .venv/bin/activate` 則可代替。唯一的
固定版本為 MCP SDK 2.3.0。結構描述檢查使用 `jsonschema`，而 SDK
已經安裝了它。

## 執行

```powershell
python -W error client.py
```

客戶端會驗證 `fixtures`中的三個列表，啟動 `server.py` 並透過
stdio 執行三次，並輸出 JSON 報告。請將其與
[預期輸出](../../README.md#run-the-lab).

選修項目為 Beta，屬可選內容。每次執行都會在可用的
`127.0.0.1` 連接埠啟動測試環境，然後將其停止：

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `trust_gate.py` | 列表驗證、套件核對、以來源為鍵的白名單、定義雜湊、工具閘門，以及引述輸出 |
| `server.py` | 該 `MCPServer` 測試環境。使用 `--variant trusted` 或 `--variant changed` 透過 stdio 執行。至於選修項目， `loopback_http` 會在 `127.0.0.1` 上提供 AI 目錄和伺服器卡片。 |
| `client.py` | 三次執行流程導覽 |
| `server_card.py` | Beta 選修項目的卡片擷取、驗證，以及與 `server/discover` |
| `server_card_elective.py` | 為一種卡片變體執行選修項目 |
| `skill_gate.py` | Skills 選修項目的主機端閘門：manifest 檢查、與來源綁定的核准、延遲載入的已驗證讀取，以及 `allowed-tools` 授權 |
| `fixtures/skills.json` | 三個已記錄的 `skills/list` 快照：可信任狀態、新增檔案，以及已變更的描述 |
| `test_discover_vs_trust.py` | 37 項離線測試 |
| `fixtures/` | 有效列表、無效列表、命名空間錯誤的列表，以及帶有其 `mcp-name` 標記的本機套件中繼資料 |
| `schema/` | 固定版本的 registry 和 Server Card 結構描述、其授權條款，以及 [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) 附有 URL、提交版本及 SHA-256 雜湊值 |

## 驗證

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

預期 37 項測試全部通過。你亦可以使用
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

測試不會使用超出 `127.0.0.1` 以外的網絡，也不需要憑證，而且測試環境
不會寫入任何位置。大部分測試會連線至程序內伺服器。選修項目的
測試會在可用的 loopback 連接埠啟動 HTTP 測試環境，而文件所述的腳本
測試會執行 `client.py` 及 `server_card_elective.py` 作為子程序，並將
警告視為錯誤。

| 測試類別 | 驗證內容 |
| --- | --- |
| `ListingTests` | 有效列表會通過。無效列表不符合固定版本的結構描述，而命名空間錯誤的列表則會因命名空間及擁有權問題而失敗。相似的命名空間、套件不符、錯誤的 npm 或 OCI 標記、版本範圍，以及已變更的結構描述位元組都會遭拒。 |
| `DiscoveryIsNotPermissionTests` | 發現的工具必須加入白名單後才能呼叫。 `readOnlyHint` 不代表已獲核准。核准依據已設定的來源，而非 `serverInfo`. |
| `ToolPoisoningTests` | 未變更的定義會通過。描述有變更、新增工具，或僅註釋有變更時，在人員核准前都會被阻止。已變更的輸出和注入文字會連同其來源保留為引述資料。 |
| `ServerCardElectiveTests` | Beta 選修項目：準確的卡片符合 `server/discover` 且不會授予任何權限；有差異的卡片則不及 `server/discover`；無效卡片不符合結構描述；非 loopback 位址上的純 HTTP 會遭拒；而目錄項目必須且只可包含以下其中一項： `url` 或 `data`. |
| `DocumentedScriptsTests` | 兩個腳本均會使用 `-W error`執行，不會寫入 stderr，並會輸出重要結果。 |

返回 [實驗室概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->