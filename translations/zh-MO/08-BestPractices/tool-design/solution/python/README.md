# 以 Python 設計工具

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

建立一個訂單工作台，模型可在其中選擇工具，而用戶端亦可
在信任工具之前先行檢查。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件及設定

請使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請改用 `source .venv/bin/activate` 來啟用。
`requirements.txt` 固定使用 MCP SDK 2.3.0，以及它所解析出的 Pydantic 和 `jsonschema`
版本，確保產生的結構描述及
`tool_pins.json` 中的雜湊值保持穩定。

## 執行

```powershell
python -W error demo.py
python pin_tools.py --check
```

示範程式會連接至 `server.py` 及 `untrusted_server.py` 同一程序內的服務，並輸出
JSON 報告。請將其與 [預期輸出](../../README.md#run-the-lab).
固定版本檢查會輸出 `All 4 tool definitions match their pins.` ，並以代碼 0 結束
。如果任何工具定義或工具順序有所變更，則會以代碼 1 結束。

如要透過 stdio 執行訂單工作台，例如使用 MCP Inspector，請使用：

```powershell
python server.py
```

如果你刻意更改工具的名稱、標題、描述、結構描述或註解，
請檢視新的定義，然後執行 `python pin_tools.py` 以重寫
`tool_pins.json`.

## 驗證

```powershell
python -W error -m unittest -v test_tool_design
```

預期有 37 項測試通過。大部分測試會直接連接至程序內的伺服器。有一項測試會
啟動 `server.py` 兩次，作為 stdio 子程序，以檢查工具清單在重新啟動後是否
保持相同。網絡測試會在檢查遠端
值時，阻止 DNS 查詢、非迴路連接的 socket 連線及 URL 擷取。 `$ref` 值。

如果你已 `pytest` 安裝，便會執行相同的測試套件：

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->