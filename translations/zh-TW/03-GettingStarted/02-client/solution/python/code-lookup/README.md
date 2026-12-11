# 選擇性練習：透過 stdio 在本機查詢程式碼

本課程採用 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 與 **mcp==2.3.0**, 如同
[Python 用戶端設定](../README.md)中的設定。你還需要 Git。

建立一個供練習使用的 Git 儲存庫，明確選取它，並使用 MCP
用戶端探索並呼叫本機查詢工具。無需雲端帳戶。
安裝指定版本的相依套件後，練習不需要網路連線。

## 準備一個供練習使用的儲存庫

在此目錄中，選擇一個 <strong>全新且空的</strong> 資料夾。這些範例會建立一個名為
的資料夾 `lookup-fixture` 於系統的暫存目錄中，並將
隨附的範例複製到其中。如果該路徑已存在，請選擇其他路徑。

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

用戶端會以選取的目錄啟動 `server.py` ，傳送實際的
`server/discover`，列出 `find_symbol`，並呼叫它來查詢 `parse_config`。
結果會指出其定義位於第 1 行，而呼叫位於第 6 行，且都在
`load_config`中。試著編輯這個供練習使用的 `example.py` ，然後重新執行用戶端。
完成後，只移除你建立的供練習使用的資料夾。

## 了解使用範圍界線

- 選取資料夾並不代表已進行沙箱隔離。伺服器程序擁有啟動它的使用者
  所具備的作業系統權限。請使用供練習的資料夾，
  在執行任何伺服器前先檢查它，並視需要採用作業系統層級的隔離。
- 此測試範例只會讀取 `example.py` ，不會建立索引或快取。
  其他本機程式碼查詢伺服器可能會寫入索引或快取。 `git init`
  本身會寫入 `.git` 目錄。
- 此用戶端不會連線至模型。連線至模型的用戶端可能會將
  回傳的原始碼行傳送給其服務提供者。啟用此類整合前，請檢查資料和權限；
  請勿傳送機密資訊。
- 此工具會解析 Python 語法，但不會執行檔案。它會回報直接的
  名稱呼叫，而非完整或經過驗證的呼叫圖：別名、方法、
  動態呼叫、匯入和執行階段行為都需要另外分析。
  函式裝飾器和預設值中的呼叫會歸屬於外層
  函式；若沒有外層函式，則歸屬於模組範圍。它最多讀取 64 KiB，
  並拒絕符號連結的 `example.py`.

執行 [共用的 Module 03 Python 測試](../../../../tests/python/README.md)
以測試探索、呼叫和錯誤處理。作為社群範例，
[Sem](https://github.com/Ataraxy-Labs/sem) 是一個開源的程式碼查詢
伺服器，會將相關概念應用於實際儲存庫。此練習不需要它，
也不代表本練習對它表示認可。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->