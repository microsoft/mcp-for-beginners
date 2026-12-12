# 在 Python 中，探索不等於信任

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

驗證本機登錄清單、固定使用者核准的工具定義，
並將工具輸出保留為引述資料。請先閱讀 [實驗室概覽](../../README.md)
。

## 先決條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/Linux 上，請使用 `source .venv/bin/activate` 取代。唯一的
固定版本是 MCP SDK 2.3.0。結構描述檢查使用 `jsonschema`，而 SDK
已經安裝了它。

## 執行

```powershell
python -W error client.py
```

用戶端會驗證這三份清單中的 `fixtures`，啟動 `server.py` 透過 stdio 執行三次，並輸出 JSON 報告。請將結果與
進行比較
[預期輸出](../../README.md#run-the-lab).

選修內容為 Beta，且為選用。每次執行都會在可用的
`127.0.0.1` 埠號上啟動測試 fixture，然後將其停止：

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `trust_gate.py` | 清單驗證、套件核對、以來源為鍵的允許清單、定義雜湊、工具閘門，以及引述輸出 |
| `server.py` | 此 `MCPServer` 測試 fixture。使用 `--variant trusted` 或 `--variant changed` 選修內容則由 `loopback_http` 提供服務於 `127.0.0.1` 並搭配 AI Catalog 和 Server Card。 |
| `client.py` | 三次執行的逐步說明 |
| `server_card.py` | Beta 選修內容的卡片擷取、驗證，以及與 `server/discover` |
| `server_card_elective.py` | 針對一種卡片變體執行選修內容 |
| `skill_gate.py` | Skills 選修內容的主機端閘門：資訊清單檢查、綁定來源的核准、延遲驗證讀取，以及 `allowed-tools` 授予 |
| `fixtures/skills.json` | 三個已記錄的 `skills/list` 快照：受信任狀態、新增檔案，以及描述變更 |
| `test_discover_vs_trust.py` | 37 個離線測試 |
| `fixtures/` | 有效清單、無效清單、命名空間錯誤的清單，以及帶有其 `mcp-name` 標記 |
| `schema/` | 固定版本的登錄檔和 Server Card 結構描述、其授權條款，以及 [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) 包含 URL、提交版本和 SHA-256 雜湊 |

## 驗證

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

預期有 37 個測試通過。也可以使用
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

測試除了 `127.0.0.1` 之外不會使用網路，也不需要憑證，而測試 fixture
絕不會寫入任何位置。大多數測試會連線到程序內伺服器。選修內容的
測試會在可用的 loopback 埠上啟動 HTTP fixture，而文件所述的腳本
測試會以子程序執行 `client.py` 和 `server_card_elective.py` ，並將
警告視為錯誤。

| 測試類別 | 驗證內容 |
| --- | --- |
| `ListingTests` | 有效清單會通過。無效清單未通過固定版本的結構描述，而命名空間錯誤的清單則因命名空間和擁有權而未通過。相似的命名空間、套件不相符、錯誤的 npm 或 OCI 標記、版本範圍，以及變更過的結構描述位元組都會遭到拒絕。 |
| `DiscoveryIsNotPermissionTests` | 探索到的工具必須列入允許清單後才能呼叫。 `readOnlyHint` 不會授予核准。核准取決於設定的來源，而非 `serverInfo`. |
| `ToolPoisoningTests` | 未變更的定義會通過。描述變更、新工具或僅註解變更，都會在有人核准前遭到阻擋。變更過的輸出和注入文字會連同其來源保留為引述資料。 |
| `ServerCardElectiveTests` | Beta 選修內容：正確的卡片符合 `server/discover` 且不授予任何權限；有差異的卡片則不如 `server/discover`；無效卡片未通過結構描述驗證，非 loopback 的純 HTTP 會遭拒，而目錄項目必須恰好包含以下其中一項 `url` 或 `data`. |
| `DocumentedScriptsTests` | 兩個腳本都會使用 `-W error`執行，不會寫入 stderr，並輸出關鍵結果。 |

返回 [實驗室概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->