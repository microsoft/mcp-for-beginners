# 選做練習：透過 stdio 進行本機程式碼查找

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 及 **mcp==2.3.0**, 與
[Python 用戶端設定](../README.md)相同。你亦需要 Git。

建立一個可棄置的 Git 儲存庫，明確選取該儲存庫，並使用 MCP
用戶端探索及呼叫本機查找工具。無需雲端帳戶。
安裝指定版本的依賴項後，練習無需網絡連線。

## 準備可棄置的儲存庫

在此目錄中，選擇一個 <strong>全新且空白的</strong> 資料夾。以下範例會建立一個名為
的資料夾 `lookup-fixture` 並將
中附帶的範例複製到該資料夾。如果該路徑已存在，請另選一個路徑。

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

用戶端會啟動 `server.py` 並指定所選目錄，傳送真正的
`server/discover`、列出 `find_symbol`，並呼叫它來查找 `parse_config`。
結果會指出其定義位於第 1 行，而一個呼叫位於
`load_config`內的第 6 行。試試編輯這個可棄置的 `example.py` ，然後重新執行用戶端。
完成後，只移除你建立的可棄置資料夾。

## 了解限制

- 選取資料夾並不等於建立沙盒。伺服器程序具有啟動它的使用者所擁有的作業
  系統權限。請使用可棄置的資料夾，
  執行任何伺服器前先檢查它，並在有需要時採用作業系統層級的隔離措施。
- 此測試範例只會讀取 `example.py` ，不會建立索引或快取。
  其他本機程式碼查找伺服器可能會寫入索引或快取。 `git init`
  本身會寫入一個 `.git` 目錄。
- 此用戶端不會連接模型。連接模型的用戶端可能會將
  傳回的原始碼行傳送給其服務提供者。啟用此類整合前，請先檢查資料及權限；
  切勿傳送機密資料。
- 此工具會解析 Python 語法，但不會執行檔案。它會回報直接
  名稱呼叫，而非完整或經驗證的呼叫圖：別名、方法、
  動態呼叫、匯入及執行時行為都需要另行分析。
  函數裝飾器及預設值中的呼叫會歸屬於外層
  函數；若沒有外層函數，則歸屬於模組範圍。它最多讀取 64 KiB，
  並會拒絕符號連結的 `example.py`.

執行 [共用的 Module 03 Python 測試](../../../../tests/python/README.md)
以測試探索、呼叫及錯誤處理。作為社群範例，
[Sem](https://github.com/Ataraxy-Labs/sem) 是一個開源程式碼查找
伺服器，將相關概念應用於真實儲存庫。此練習並不要求使用它，亦不代表
對它作出認可。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->