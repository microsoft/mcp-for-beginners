# 透過 stdio 進行本機程式碼查找的選用練習

本課程採用 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 和 **mcp==2.3.0**, 如同
[Python 用戶端設定](../README.md)。你還需要 Git。

建立一個臨時 Git 存放庫，明確指定該存放庫，並使用 MCP
用戶端探索並呼叫本機查找工具。無須雲端帳戶。
安裝指定版本的相依套件後，練習不需要網路連線。

## 準備臨時存放庫

在這個目錄中，選擇一個 <strong>全新且空的</strong> 資料夾。以下範例會建立一個
名為 `lookup-fixture` 的資料夾，位置在系統暫存目錄中，並將
隨附的範例複製到其中。若該路徑已存在，請改選其他路徑。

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

用戶端會以所選目錄啟動 `server.py` ，傳送真正的
`server/discover`，列出 `find_symbol`，並針對 `parse_config`呼叫該工具。
結果會指出其定義位於第 1 行，且第 6 行有一個呼叫，兩者都在
`load_config`中。試著編輯這個臨時 `example.py` ，然後重新執行用戶端。
完成後，只移除你建立的臨時資料夾。

## 了解使用界線

- 選取資料夾並不等於沙箱隔離。伺服器程序具有
  啟動它的使用者所擁有的作業系統權限。請使用臨時資料夾、執行前檢查任何伺服器，並視需要採用作業系統層級的隔離。
  啟動前檢查任何伺服器，並視需要採用作業系統層級的隔離。
- 這個範例只會讀取 `example.py` ，不會建立索引或快取。
  其他本機程式碼查找伺服器可能會寫入索引或快取。 `git init`
  本身會寫入 `.git` 目錄。
- 這個用戶端不會連線至模型。連線至模型的用戶端可能會將
  傳回的原始碼行傳送給其服務提供者。啟用這類整合前，請先檢查資料和權限；不要傳送機密資料。
  啟用這類整合前，請先檢查資料和權限；不要傳送機密資料。
- 此工具會剖析 Python 語法，但不會執行檔案。它會回報直接的
  名稱呼叫，而非完整或經驗證的呼叫圖：別名、方法、
  動態呼叫、匯入和執行階段行為都需要另行分析。
  函式裝飾器和預設值中的呼叫會歸屬於外層
  函式；若沒有外層函式，則歸屬於模組範圍。它最多會讀取 64 KiB，
  並拒絕符號連結的 `example.py`.

執行 [共用的 Module 03 Python 測試](../../../../tests/python/README.md)
以測試工具探索、呼叫和錯誤處理。社群提供的範例還有
[Sem](https://github.com/Ataraxy-Labs/sem) 是一個開源的程式碼查找
伺服器，將相關概念應用於實際存放庫。此練習不要求使用，也不代表推薦
此伺服器。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->