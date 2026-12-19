# 在 Python 中，發現不等於信任

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

驗證本機 registry 清單，固定使用經人員批准的工具定義，
並將工具輸出保留為引述資料。請先閱讀 [實驗室概覽](../../README.md)
。

## 先決條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請使用 `source .venv/bin/activate` 代替啟用。唯一的
固定版本是 MCP SDK 2.3.0。結構描述檢查使用 `jsonschema`，而 SDK
已經安裝了它。

## 執行

```powershell
python -W error client.py
```

用戶端會驗證以下位置中的三份清單 `fixtures`，並啟動 `server.py` ，透過
執行三次 stdio，並輸出 JSON 報告。請與
[預期輸出](../../README.md#run-the-lab).

選修內容為 Beta，且屬可選。每次執行都會在可用的
`127.0.0.1` 埠上啟動 fixture，然後將其停止：

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `trust_gate.py` | 清單驗證、套件對帳、以來源為鍵的允許清單、定義雜湊、工具閘控，以及引述輸出 |
| `server.py` | 該 `MCPServer` fixture。使用 `--variant trusted` 或 `--variant changed` 透過 stdio 執行。至於選修內容， `loopback_http` 會在 `127.0.0.1` 提供 AI Catalog 和 Server Card。 |
| `client.py` | 三次執行的示範 |
| `server_card.py` | Beta 選修內容的卡片擷取、驗證，以及與 `server/discover` |
| `server_card_elective.py` | 執行選修內容，使用一種卡片變體 |
| `skill_gate.py` | Skills 選修內容的主機端閘控：資訊清單檢查、綁定來源的批准、延遲載入的已驗證讀取，以及 `allowed-tools` 授權 |
| `fixtures/skills.json` | 三份記錄的 `skills/list` 快照：受信任、加入檔案，以及描述已變更 |
| `test_discover_vs_trust.py` | 37 項離線測試 |
| `fixtures/` | 有效清單、無效清單、錯誤命名空間的清單，以及帶有其 `mcp-name` 標記 |
| `schema/` | 固定版本的 registry 和 Server Card 結構描述、其授權條款，以及 [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) 包含 URL、提交版本及 SHA-256 雜湊的資料 |

## 驗證

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

預期 37 項測試全部通過。你亦可以使用
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

測試除了 `127.0.0.1` 之外不會使用網絡，亦不需要任何憑證，而 fixture
絕不會在任何位置寫入資料。大部分測試都會連接至程序內伺服器。選修內容的
測試會在可用的 loopback 埠啟動 HTTP fixture，而文件所示的指令碼
測試會執行 `client.py` 和 `server_card_elective.py` 作為子程序，並將
警告視為錯誤。

| 測試類別 | 驗證內容 |
| --- | --- |
| `ListingTests` | 有效清單會通過。無效清單不符合固定版本的結構描述，而錯誤命名空間的清單則因命名空間及擁有權不符而失敗。相似的命名空間、套件不匹配、錯誤的 npm 或 OCI 標記、版本範圍，以及已變更的結構描述位元組都會被拒絕。 |
| `DiscoveryIsNotPermissionTests` | 已發現的工具必須列入允許清單，才可呼叫。 `readOnlyHint` 不會授予批准。批准取決於已設定的來源，而非 `serverInfo`. |
| `ToolPoisoningTests` | 未變更的定義會通過。描述已變更、新增工具，或只更改註解，都會被阻止，直至有人批准為止。已變更的輸出和注入文字會繼續作為引述資料，並保留其來源。 |
| `ServerCardElectiveTests` | Beta 選修內容：準確的卡片符合 `server/discover` 且不授予任何權限；資料不一致的卡片則不符合 `server/discover`，無效卡片不符合結構描述，非 loopback 的純 HTTP 會被拒絕，而目錄項目必須且只可包含以下其中一項 `url` 或 `data`. |
| `DocumentedScriptsTests` | 兩個指令碼均會執行 `-W error`，不會向 stderr 寫入任何內容，並會輸出關鍵結果。 |

返回 [實驗室概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->