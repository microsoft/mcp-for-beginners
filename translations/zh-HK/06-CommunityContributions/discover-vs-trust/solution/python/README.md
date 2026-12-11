# 在 Python 中，發現不等於信任

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

驗證本機登錄清單，固定使用經使用者批准的工具定義，
並將工具輸出保留為引述資料。請先閱讀 [實驗室概覽](../../README.md)
。

## 先決條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/在 Linux 上，請改用 `source .venv/bin/activate` 啟用。唯一的
固定版本依賴項是 MCP SDK 2.3.0。schema 檢查會使用 `jsonschema`，而 SDK
已經安裝了它。

## 執行

```powershell
python -W error client.py
```

用戶端會驗證 `fixtures`中的三份清單，並啟動 `server.py` 並透過
stdio 各執行三次，然後輸出 JSON 報告。請與
[預期輸出](../../README.md#run-the-lab).

選修項目為 Beta，而且屬可選內容。每次執行都會在可用的
`127.0.0.1` 連接埠上啟動測試 fixture，然後停止它：

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `trust_gate.py` | 清單驗證、套件核對、以來源為鍵的允許清單、定義雜湊、工具閘門，以及引述輸出 |
| `server.py` | 該 `MCPServer` 測試 fixture。使用 `--variant trusted` 或 `--variant changed` 透過 stdio 執行。至於選修項目， `loopback_http` 會在 `127.0.0.1` 上提供 AI Catalog 和 Server Card。 |
| `client.py` | 三次執行的操作示範 |
| `server_card.py` | Beta 選修項目的卡片擷取、驗證，以及與 `server/discover` |
| `server_card_elective.py` | 以一種卡片變體執行選修項目 |
| `skill_gate.py` | Skills 選修項目的主機端閘門：資訊清單檢查、綁定來源的批准、延遲驗證讀取，以及 `allowed-tools` 授權 |
| `fixtures/skills.json` | 三份已記錄的 `skills/list` 快照：受信任版本、加入檔案後的版本，以及描述變更後的版本 |
| `test_discover_vs_trust.py` | 37 項離線測試 |
| `fixtures/` | 有效清單、無效清單、命名空間錯誤的清單，以及其 `mcp-name` 標記 |
| `schema/` | 本機套件中繼資料 [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) Registry 和 Server Card 的固定 schema、其授權條款，以及附有 URL、commit 和 SHA-256 雜湊的 |

## 驗證

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

預期會有 37 項測試通過。你也可以使用
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

執行。測試除 `127.0.0.1` 以外不會使用網絡，亦不需要憑證，而測試 fixture
不會寫入任何位置。大部分測試會連接至程序內伺服器。選修項目的
測試會在可用的 loopback 連接埠上啟動 HTTP fixture，而文件所述的腳本
測試會將 `client.py` 和 `server_card_elective.py` 作為子程序執行，並將
警告視為錯誤。

| 測試類別 | 驗證內容 |
| --- | --- |
| `ListingTests` | 有效清單會通過。無效清單不符合固定的 schema，而命名空間錯誤的清單則會因命名空間和擁有權問題而失敗。相似的命名空間、套件不相符、錯誤的 npm 或 OCI 標記、版本範圍，以及變更過的 schema 位元組都會被拒絕。 |
| `DiscoveryIsNotPermissionTests` | 已發現的工具在加入允許清單前不可呼叫。 `readOnlyHint` 不代表已獲批准。批准取決於已設定的來源，而非 `serverInfo`. |
| `ToolPoisoningTests` | 未變更的定義會通過。描述變更、新增工具或只變更註解，都會被阻止，直至有人批准為止。變更過的輸出和注入文字會連同其來源保留為引述資料。 |
| `ServerCardElectiveTests` | Beta 選修項目：準確的卡片符合 `server/discover` 而且不會授予任何權限；有偏差的卡片則不及 `server/discover`；無效卡片不符合 schema；非 loopback 的純 HTTP 會被拒絕；而目錄項目必須剛好有一項 `url` 或 `data`. |
| `DocumentedScriptsTests` | 兩個腳本都會在 `-W error`下執行，不會向 stderr 寫入任何內容，並會輸出主要結果。 |

返回 [實驗室概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->