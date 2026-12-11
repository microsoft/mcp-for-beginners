# Python 中的工具設計

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

建置一個訂單工作台，其中的工具可供模型選擇，且用戶端可以
在信任這些工具前先檢查它們。請先閱讀 [課程概覽](../../README.md) 。

## 先備條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請啟用 `source .venv/bin/activate` 。
`requirements.txt` 固定 MCP SDK 2.3.0，以及 Pydantic 和 `jsonschema`
它所解析出的版本，讓產生的結構描述以及
`tool_pins.json` 中的雜湊值保持穩定。

## 執行

```powershell
python -W error demo.py
python pin_tools.py --check
```

此示範會連線至 `server.py` 和 `untrusted_server.py` 這兩個程序內服務，並輸出
JSON 報告。請將它與 [預期輸出](../../README.md#run-the-lab).
固定版本檢查會輸出 `All 4 tool definitions match their pins.` 並以
代碼 0 結束。如果任何工具定義或工具順序有所變更，則會以代碼 1 結束。

例如，若要透過 stdio 執行訂單工作台（如使用 MCP Inspector），請使用：

```powershell
python server.py
```

如果你刻意變更工具的名稱、標題、描述、結構描述或註解，
請檢視新的定義，然後執行 `python pin_tools.py` 以改寫
`tool_pins.json`.

## 驗證

```powershell
python -W error -m unittest -v test_tool_design
```

預期會有 37 項測試通過。大多數測試會直接連線至程序內伺服器。其中一項
會啟動 `server.py` 兩次（以 stdio 子程序的方式），確認工具清單在重新啟動後仍然
相同。網路測試會封鎖 DNS 查詢、非迴圈回送位址的
通訊端連線和 URL 擷取，同時檢查遠端 `$ref` 值。

如果已安裝 `pytest` ，即可執行相同的測試套件：

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->