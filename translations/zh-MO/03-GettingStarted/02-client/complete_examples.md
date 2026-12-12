# 獨立 MCP 客戶端範例

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這些獨立範例補充了 [客戶端教學](./README.md).
選擇一種語言，查看客戶端如何探索伺服器並呼叫其工具。
各範例提供的操作並不完全相同。

## 您將學到的內容

識別傳輸方式、啟動客戶端，以及檢視其工具結果。

## 先決條件

完成 [第一個伺服器](../01-first-server/README.md) 及
[第一個客戶端](./README.md) 課程。安裝所選範例所需的語言執行環境及
相依項目。Java 會連接至已在執行的伺服器；其他範例則會透過標準輸入及
輸出啟動伺服器，亦即
輸出 (stdio).

## 可用的客戶端

### 1. Java 客戶端 (`client_example_java.java`)

- <strong>傳輸方式</strong>: 可串流 HTTP
- <strong>目標伺服器</strong>: `http://127.0.0.1:8080/mcp`
- <strong>功能</strong>:
  - 現代化探索及伺服器功能
  - 工具清單
  - 計算器操作 (加、減、乘、除、說明)
  - 列印工具結果

**執行方式:**

此檔案宣告 `SDKClient` 並使用官方現代化 Java SDK 2.2.0。
啟動 Java 第一個伺服器，然後在此目錄中使用 Java 25
及 Maven 3.9.16 編譯此獨立副本。此 PowerShell 範例會使用暫存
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

完成後，移除該特定暫存目錄。
輸出包含可用工具，以及計算器操作和
說明工具的結果。

### 2. C# 客戶端 (`client_example_csharp.cs`)

- <strong>傳輸方式</strong>: stdio (標準輸入/輸出)
- <strong>目標伺服器</strong>: 已編譯的 .NET 第一個伺服器，使用 `dotnet`
- <strong>功能</strong>:
  - 透過 stdio 傳輸方式自動啟動伺服器
  - 工具清單
  - 此 `add` 工具 (C# SDK 會將該方法發佈 `Add` 為 `add`)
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

工具清單及 `Add 5 + 3 = Sum 8` 會顯示在輸出中。
選擇新的 `csharp-example` 目錄，以免覆寫現有檔案。

### 3. TypeScript 客戶端 (`client_example_typescript.ts`)

- <strong>傳輸方式</strong>: stdio (標準輸入/輸出)
- <strong>目標伺服器</strong>: 來自以下位置的 TypeScript 伺服器： `01-first-server/solution/typescript`
- <strong>功能</strong>:
  - 工具清單及 `add` 工具
  - 資源範本清單及讀取 `greeting://World`
  - 提示清單及 `review-code` 提示
  - 關閉連線，讓程序結束

**執行方式:** 搭配 Node.js 26.14.0 使用時，客戶端會使用
`node build/index.js`啟動伺服器，因此請在 first-server TypeScript 專案中執行。
請確認 `src/client_example_typescript.ts` 在複製前不存在：

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

輸出包含 `Add 5 + 3 = 8`、問候語資源及審查提示。
副本會保留在 first-server 專案的 `src` 目錄中。

### 4. Python 客戶端 (`client_example_python.py`)

- <strong>傳輸方式</strong>: stdio (標準輸入/輸出)  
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
結構化結果的確切表示方式取決於 SDK。

## 各實作之間的主要差異

| 語言 | 傳輸方式 | 伺服器啟動方式 | 執行方式 | SDK |
| --- | --- | --- | --- | --- |
| Java | 可串流 HTTP | 外部 | 同步 | Java MCP SDK |
| C# | stdio | 自動 | Async/await | .NET MCP SDK |
| TypeScript | stdio | 自動 | Async/await | Node MCP SDK |
| Python | stdio | 自動 | AsyncIO | Python MCP SDK |

## 測試一下您的理解

哪個範例需要另外啟動伺服器？Java 客戶端；stdio
客戶端會啟動自己的伺服器。

## 摘要

這些客戶端示範如何透過 HTTP 或 stdio 探索工具並呼叫工具。

## 接下來

繼續閱讀 [LLM 客戶端課程](../03-llm-client/README.md).

## 疑難排解

### 常見問題

1. <strong>連線被拒絕</strong>: 對於 Java，請檢查伺服器及端點。
2. <strong>找不到模組</strong>: 為您的語言安裝所需的 MCP SDK
3. <strong>權限遭拒</strong>: 檢查 stdio 傳輸方式的檔案權限
4. <strong>找不到工具</strong>: 確認伺服器已實作預期的工具

### 除錯提示

1. **在 MCP SDK 中** 啟用詳細記錄
2. <strong>檢查伺服器記錄</strong> 查看錯誤訊息
3. <strong>確認工具名稱及簽章</strong> 在客戶端與伺服器之間相符
4. **先使用 MCP Inspector** 驗證伺服器功能

## 相關文件

- [主要客戶端教學](./README.md)
- [MCP 伺服器範例](../01-first-server/README.md)
- [MCP 與 LLM 整合](../03-llm-client/README.md)
- [官方 MCP 文件](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->