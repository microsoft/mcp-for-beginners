# 以 Python 設計工具

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

建立一個訂單服務台，其工具可供模型選擇，並可由用戶端
在信任這些工具之前先行檢查。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS//Linux 上，請改用 `source .venv/bin/activate` 來啟用。
`requirements.txt` 會固定 MCP SDK 2.3.0，以及 Pydantic 和 `jsonschema`
其解析出的版本，讓產生的結構描述及其中的雜湊值
`tool_pins.json` 保持穩定。

## 執行

```powershell
python -W error demo.py
python pin_tools.py --check
```

示範程式會連接至 `server.py` 及 `untrusted_server.py` 程序內，並輸出
一份 JSON 報告。請將它與 [預期輸出](../../README.md#run-the-lab).
固定版本檢查會輸出 `All 4 tool definitions match their pins.` 並以
代碼 0 結束。如果任何工具定義或工具次序有變，程式會以代碼 1 結束。

如要透過 stdio 執行訂單服務台，例如使用 MCP Inspector，請使用：

```powershell
python server.py
```

如果你有意更改工具的名稱、標題、描述、結構描述或註解，
請檢視新定義，然後執行 `python pin_tools.py` 以重新產生
`tool_pins.json`.

## 驗證

```powershell
python -W error -m unittest -v test_tool_design
```

預期 37 項測試全部通過。大部分測試會直接連接至程序內伺服器。其中一項測試
會啟動 `server.py` 兩次，作為 stdio 子程序，以檢查工具清單在
重新啟動後是否相同。網絡測試會阻止 DNS 查詢及非迴路連接的
套接字連線和 URL 擷取，同時檢查遠端 `$ref` 值。

如果你已安裝 `pytest` ，程式會執行相同的測試套件：

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->