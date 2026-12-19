# 選做練習：透過標準輸入輸出進行本機程式碼查找

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 及 **mcp==2.3.0**, 與
[Python 用戶端設定](../README.md)中的設定相同。你亦需要 Git。

建立一個供短暫使用的 Git 存放庫，明確選取該存放庫，並使用 MCP
用戶端探索及呼叫本機查找工具。無需雲端帳戶。
安裝指定版本的相依套件後，這項練習無需網絡連線。

## 準備一個供短暫使用的存放庫

在此目錄中，選擇一個 <strong>全新且空白的</strong> 資料夾。以下範例會在系統的暫存目錄中建立一個名為
的資料夾 `lookup-fixture` ，並只將隨附的範例複製
到該資料夾。如果該路徑已存在，請選擇另一個路徑。

PowerShell：

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS 或 Linux：

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

用戶端會以所選目錄啟動 `server.py` ，傳送實際的
`server/discover`，列出 `find_symbol`，並以此呼叫它： `parse_config`。
結果會指出其定義位於第 1 行，而呼叫位於
`load_config`中的第 6 行。嘗試編輯這個供短暫使用的 `example.py` ，然後重新執行用戶端。
完成後，只移除你建立的供短暫使用的資料夾。

## 了解限制

- 選取資料夾並不等於設置沙盒。伺服器程序擁有啟動它的使用者所具有的作業
  系統權限。請使用供短暫使用的資料夾，
  在執行任何伺服器前先檢查它，並在有需要時採用作業系統層級的隔離。
- 此測試素材只會讀取 `example.py` ，不會建立索引或快取。
  其他本機程式碼查找伺服器可能會寫入索引或快取。 `git init`
  本身會寫入一個 `.git` 目錄。
- 此用戶端不會連接至模型。連接模型的用戶端可能會將
  傳回的原始碼行傳送至其服務供應商。啟用這類整合前，請先檢查資料和權限；
  切勿傳送密碼等機密資料。
- 此工具會解析 Python 語法，但不會執行檔案。它會報告直接的
  名稱呼叫，而非完整或已驗證的呼叫圖：別名、方法、
  動態呼叫、匯入及執行階段行為均須另行分析。
  函式裝飾器和預設值中的呼叫會歸屬於所屬的
  函式；如果沒有函式，則歸屬於模組範圍。它最多讀取 64 KiB，
  並會拒絕符號連結形式的 `example.py`.

執行 [共用的 Module 03 Python 測試](../../../../tests/python/README.md)
以測試工具探索、呼叫及錯誤處理。作為社群範例，
[Sem](https://github.com/Ataraxy-Labs/sem) 是一個開源的程式碼查找
伺服器，會將相關概念應用於實際存放庫。此練習並不要求使用它，亦
不代表對它作出認可。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->