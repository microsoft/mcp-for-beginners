# 獨立 MCP 用戶端範例

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這些獨立範例補充了 [用戶端教學課程](./README.md).
選擇一種語言，查看用戶端如何探索伺服器並呼叫其工具。
各個範例提供的操作並不完全相同。

## 你將學到的內容

識別傳輸方式、啟動用戶端，以及檢視工具結果。

## 先決條件

完成 [第一個伺服器](../01-first-server/README.md) 及
[第一個用戶端](./README.md) 課程。安裝所選範例所需的語言執行環境及
相依項目。Java 會連接至已經
執行中的伺服器；其他範例則會透過標準輸入和
輸出 (stdio).

## 可用的用戶端

### 1. Java 用戶端 (`client_example_java.java`)

- <strong>傳輸方式</strong>: Streamable HTTP
- <strong>目標伺服器</strong>: `http://127.0.0.1:8080/mcp`
- <strong>功能</strong>:
  - 新式探索及伺服器功能
  - 工具清單
  - 計算機操作 (add、subtract、multiply、divide、help)
  - 列印工具結果

**執行方式:**

檔案宣告了 `SDKClient` 並使用官方新式 Java SDK 2.2.0。
啟動 Java 第一個伺服器，然後在此目錄使用 Java 25
及 Maven 3.9.16 編譯這個獨立副本。此 PowerShell 範例會使用暫存
輸出目錄，而不會取代解決方案原始碼：

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

完成後，移除該個特定的暫存目錄。
輸出包括可用工具，以及計算機
操作和 help 工具的結果。

### 2. C# 用戶端 (`client_example_csharp.cs`)

- <strong>傳輸方式</strong>: Stdio (標準輸入/輸出)
- <strong>目標伺服器</strong>: 已編譯的 .NET 第一個伺服器，使用以下方式啟動： `dotnet`
- <strong>功能</strong>:
  - 透過 stdio 傳輸方式自動啟動伺服器
  - 工具清單
  - 該 `add` 工具 (C# SDK 將該方法發佈 `Add` 為 `add`)
  - 從中擷取文字結果 `CallToolResult`

**執行方式:** 使用 .NET SDK 10.0.404。在此目錄中建置伺服器，
然後在範例旁建立主控台專案：

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

工具清單和 `Add 5 + 3 = Sum 8` 會顯示在輸出中。
選擇一個新的 `csharp-example` 目錄，以免覆寫現有檔案。

### 3. TypeScript 用戶端 (`client_example_typescript.ts`)

- <strong>傳輸方式</strong>: Stdio (標準輸入/輸出)
- <strong>目標伺服器</strong>: 來自以下位置的 TypeScript 伺服器： `01-first-server/solution/typescript`
- <strong>功能</strong>:
  - 工具清單及 `add` 工具
  - 資源範本清單及讀取 `greeting://World`
  - 提示清單及 `review-code` 提示
  - 關閉連線，讓程序結束

**執行方式:** 使用 Node.js 26.14.0 時，用戶端會透過
`node build/index.js`啟動伺服器，因此請在 first-server TypeScript 專案中執行。
複製前請確認 `src/client_example_typescript.ts` 不存在：

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

輸出包括 `Add 5 + 3 = 8`、問候語資源及 review 提示。
副本會保留在 first-server 專案的 `src` 目錄中。

### 4. Python 用戶端 (`client_example_python.py`)

- <strong>傳輸方式</strong>: Stdio (標準輸入/輸出)  
- <strong>目標伺服器</strong>: 來自以下位置的 Python 伺服器： `01-first-server/solution/python`
- <strong>功能</strong>:
  - Async/用於操作的 await 模式
  - 工具探索及 `add` 和 `subtract` 工具
  - 資源範本清單及讀取 `greeting://World`

**執行方式:** 在此目錄中使用 CPython 3.13.17 及虛擬環境
並安裝 MCP Python SDK。請參閱
[Python 第一個伺服器指南](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

輸出會列出工具、加法和減法的結果，以及問候語。
結構化結果的確切呈現方式視乎 SDK 而定。

## 各實作方式的主要差異

| 語言 | 傳輸方式 | 伺服器啟動 | 執行方式 | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | 外部 | 同步 | Java MCP SDK |
| C## | Stdio | 自動 | Async/await | .NET MCP SDK |
| TypeScript | Stdio | 自動 | Async/await | Node MCP SDK |
| Python | Stdio | 自動 | AsyncIO | Python MCP SDK |

## 檢查你是否理解

哪個範例需要另外啟動伺服器？Java 用戶端；stdio
用戶端會自行啟動伺服器。

## 摘要

這些用戶端示範如何透過 HTTP 或 stdio 進行探索及呼叫工具。

## 下一步

繼續學習 [LLM 用戶端課程](../03-llm-client/README.md).

## 疑難排解

### 常見問題

1. <strong>連線被拒</strong>: 使用 Java 時，請檢查伺服器及端點。
2. <strong>找不到模組</strong>: 安裝適用於你所用語言的 MCP SDK
3. <strong>權限遭拒</strong>: 檢查 stdio 傳輸方式的檔案權限
4. <strong>找不到工具</strong>: 確認伺服器有實作預期的工具

### 除錯提示

1. <strong>啟用詳細記錄</strong> （在你的 MCP SDK 中）
2. <strong>檢查伺服器記錄</strong> 查看錯誤訊息
3. <strong>確認工具名稱及簽章</strong> 在用戶端和伺服器之間相符
4. **先使用 MCP Inspector 測試** 以驗證伺服器功能

## 相關文件

- [主要用戶端教學課程](./README.md)
- [MCP 伺服器範例](../01-first-server/README.md)
- [MCP 與 LLM 整合](../03-llm-client/README.md)
- [官方 MCP 文件](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->