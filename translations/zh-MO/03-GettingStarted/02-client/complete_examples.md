# 獨立 MCP 用戶端範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這些獨立範例補充 [用戶端教學](./README.md).
選擇一種語言，了解用戶端如何探索伺服器並呼叫其工具。
並非所有範例都提供相同操作。

## 學習內容

識別傳輸方式、啟動用戶端，並檢視其工具結果。

## 先決條件

完成 [首個伺服器](../01-first-server/README.md) 及
[首個用戶端](./README.md) 課程。安裝所選範例所需的語言執行環境及
依賴項。Java 會連線至已在
執行的伺服器；其他範例則透過標準輸入和
輸出 (stdio).

## 可用用戶端

### 1. Java 用戶端 (`client_example_java.java`)

- <strong>傳輸方式</strong>: 可串流 HTTP
- <strong>目標伺服器</strong>: `http://127.0.0.1:8080/mcp`
- <strong>功能</strong>:
  - 現代化探索功能和伺服器能力
  - 工具清單
  - 計算器操作 (加、減、乘、除、說明)
  - 顯示工具結果

**執行方法:**

檔案宣告了 `SDKClient` 並使用官方的現代 Java SDK 2.2.0。
啟動 Java 首個伺服器，然後在此目錄使用 Java 25
和 Maven 3.9.16 編譯這份獨立副本。此 PowerShell 範例會使用暫存
輸出目錄，而不會取代解決方案原始程式碼：

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

完成後，請刪除該特定暫存目錄。
輸出包含可用工具，以及計算器
操作和說明工具的結果。

### 2. C# 用戶端 (`client_example_csharp.cs`)

- <strong>傳輸方式</strong>: stdio (標準輸入/輸出)
- <strong>目標伺服器</strong>: 使用以下命令啟動的已編譯 .NET 首個伺服器 `dotnet`
- <strong>功能</strong>:
  - 透過 stdio 傳輸自動啟動伺服器
  - 工具清單
  - 該 `add` 工具 (C# SDK 將該方法公開 `Add` 為 `add`)
  - 從中擷取文字結果 `CallToolResult`

**執行方法:** 請使用 .NET SDK 10.0.404。在此目錄中建置伺服器，
然後在範例旁建立主控台專案：

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

工具清單及 `Add 5 + 3 = Sum 8` 會顯示在輸出中。
選擇新的 `csharp-example` 目錄，以免覆寫現有檔案。

### 3. TypeScript 用戶端 (`client_example_typescript.ts`)

- <strong>傳輸方式</strong>: stdio (標準輸入/輸出)
- <strong>目標伺服器</strong>: TypeScript 伺服器，來自 `01-first-server/solution/typescript`
- <strong>功能</strong>:
  - 工具清單及 `add` 工具
  - 資源範本清單及讀取 `greeting://World`
  - 提示清單及 `review-code` 提示
  - 關閉連線，讓程序結束

**執行方法:** 使用 Node.js 26.14.0 執行，用戶端會使用
`node build/index.js`啟動伺服器，因此請從首個伺服器的 TypeScript 專案執行。
確認 `src/client_example_typescript.ts` 在複製前不存在：

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

輸出包含 `Add 5 + 3 = 8`、問候資源和審閱提示。
副本會保留在首個伺服器專案的 `src` 目錄中。

### 4. Python 用戶端 (`client_example_python.py`)

- <strong>傳輸方式</strong>: stdio (標準輸入/輸出)  
- <strong>目標伺服器</strong>: Python 伺服器，來自 `01-first-server/solution/python`
- <strong>功能</strong>:
  - 非同步/用於操作的 await 模式
  - 工具探索及 `add` 和 `subtract` 工具
  - 資源範本清單及讀取 `greeting://World`

**執行方法:** 在此目錄中執行，請使用 CPython 3.13.17 和虛擬環境
並安裝 MCP Python SDK。請參閱
[Python 首個伺服器指南](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

輸出會列出工具、加法和減法的結果，以及問候訊息。
結構化結果的確切呈現方式取決於 SDK。

## 各實作的主要差異

| 語言 | 傳輸方式 | 伺服器啟動 | 執行方式 | SDK |
| --- | --- | --- | --- | --- |
| Java | 可串流 HTTP | 外部 | 同步 | Java MCP SDK |
| C## | stdio | 自動 | 非同步/await | .NET MCP SDK |
| TypeScript | stdio | 自動 | 非同步/await | Node MCP SDK |
| Python | stdio | 自動 | AsyncIO | Python MCP SDK |

## 理解程度檢查

哪個範例需要另外啟動伺服器？Java 用戶端；stdio
用戶端會啟動其伺服器。

## 總結

這些用戶端示範如何透過 HTTP 或 stdio 探索及呼叫工具。

## 下一步

繼續學習 [LLM 用戶端課程](../03-llm-client/README.md).

## 疑難排解

### 常見問題

1. <strong>連線被拒</strong>: 對於 Java，請檢查伺服器和端點。
2. <strong>找不到模組</strong>: 安裝適用於你所用語言的必要 MCP SDK
3. <strong>權限遭拒</strong>: 檢查 stdio 傳輸的檔案權限
4. <strong>找不到工具</strong>: 確認伺服器已實作預期的工具

### 除錯提示

1. <strong>啟用詳細記錄</strong> 在你的 MCP SDK 中
2. <strong>檢查伺服器記錄</strong> 查看錯誤訊息
3. <strong>確認工具名稱和簽署</strong> 在用戶端和伺服器之間相符
4. **先使用 MCP Inspector 測試** 以驗證伺服器功能

## 相關文件

- [主要用戶端教學](./README.md)
- [MCP 伺服器範例](../01-first-server/README.md)
- [MCP 與 LLM 整合](../03-llm-client/README.md)
- [官方 MCP 文件](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->