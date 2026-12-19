# MCP 入門

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初學者。 **預估時間:** 45–90 分鐘，不含設定時間。
**先備知識:** [核心概念](../../01-CoreConcepts/README.md) 和基本的
所選語言程式設計知識。

**學習路徑:** [上一課：核心概念](../../01-CoreConcepts/README.md) |
[下一課：建立用戶端](../02-client/README.md).

歡迎踏出 Model Context Protocol 的第一步 (MCP)! 無論你是剛接觸 MCP，還是想加深對它的了解，本指南都會帶你走過必要的設定與開發流程。你將了解 MCP 如何讓 AI 模型與應用程式順暢整合，並學會快速準備好環境，以建置和測試由 MCP 驅動的解決方案。

> 重點摘要：如果你打造 AI 應用程式，就會知道可以為 LLM 加入工具及其他資源 (大型語言模型)，讓 LLM 擁有更多知識。不過，若將這些工具和資源放在伺服器上，任何用戶端都能使用該應用程式和伺服器的功能，/即使沒有 LLM 也可以。

## 概覽

本課程將引導你建置並測試基本的 MCP 伺服器。
下一課會介紹如何連線至該伺服器的用戶端。

Model Context Protocol (MCP) 是一種開放式通訊協定，可標準化應用程式向 LLM 提供脈絡的方式。你可以把 MCP 想成 AI 應用程式的 USB-C 連接埠——它提供標準化方式，讓 AI 模型連線至不同的資料來源和工具。

## 學習目標

完成本課程後，你將能夠：

- 設定 MCP 在 C#、Java、Python、TypeScript 和 Rust 中的開發環境
- 使用特定語言的工具和資源建置本機 MCP 伺服器
- 測試伺服器並排除常見的設定問題

## 設定 MCP 開發環境

開始使用 MCP 之前，請先準備好開發環境，並了解基本工作流程。本節將引導你完成初始設定步驟，確保順利開始使用 MCP。

### 先備條件

開始 MCP 開發之前，請確認你已備妥：

- <strong>開發環境</strong>: 你選擇的語言 (C#、Java、Python、TypeScript 或 Rust)
- **IDE/編輯器**: Visual Studio、Visual Studio Code、IntelliJ、Eclipse、PyCharm 或任何新式程式碼編輯器
- <strong>套件管理工具</strong>: NuGet、Maven/Gradle、pip、npm/yarn 或 Cargo
- **API 金鑰**: 本機伺服器不需要。呼叫 AI
  服務的範例可能需要金鑰；切勿將金鑰提交至原始碼存放庫。

## 基本 MCP 伺服器結構

MCP 伺服器通常包含：

- <strong>伺服器設定</strong>: 設定連接埠、驗證和其他設定
- <strong>資源</strong>: 提供給 LLM 的資料和脈絡
- <strong>工具</strong>: 模型可呼叫的功能
- <strong>提示</strong>: 用於產生或組織文字的範本

在練習中，你將建立伺服器、註冊工具並啟動伺服器，以
處理要求。TypeScript 範例也會註冊問候資源
和程式碼審查提示。

### 一次要求與回應的樣貌

SDK 會為你建構 JSON-RPC 封裝，但閱讀記錄或 Inspector 追蹤時，
若能辨認其結構會很有幫助。以下是 `tools/call` 你將建立的工具的
`add` 要求及其結果。其結構與課程的
相同 [共用線上傳輸逐字稿](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| 欄位 | 意義 |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 訊框格式。回應會重複要求的 `id` ，讓用戶端可以比對兩者。重試時會使用新的 `id`. |
| `method`, `params.name`, `params.arguments` | 操作：呼叫此 `add` 工具並帶入這些引數。 |
| `_meta` › `protocolVersion` | 每個要求都必須包含。若伺服器不支援該版本，會回覆 `-32022` 。 |
| `_meta` › `clientCapabilities` | 每個要求都必須包含，即使內容為空也一樣。伺服器絕不可根據先前的要求推斷功能。 |
| `_meta` › `clientInfo` | 選用。用戶端應送出此欄位。此欄位由用戶端自行回報，未經驗證，因此伺服器不應將其用於安全決策。認證資料應放在傳輸層中，例如 HTTP `Authorization` 標頭，而不是放在此處。 |
| `result.resultType` | 2026-07-28 版結果必須包含。 `complete` 表示這是最終答案。 |
| `result.content` | 工具輸出。即使工具呼叫失敗，仍會傳回結果，其中包含 `isError: true`. |
| `result._meta` › `serverInfo` | 選用。伺服器應送出此欄位；它與 `clientInfo`. |

一樣，都是用戶端自行回報。此要求之前沒有 `initialize` 交握，也沒有工作階段 ID：每個
要求都會帶上自己的版本和功能。透過 HTTP 傳輸時，相同的值
也會同步出現在 `Mcp-Method`, `Mcp-Name`和 `MCP-Protocol-Version`
標頭中，你將在 [HTTP 串流](../06-http-streaming/README.md).
了解完整的每個要求欄位清單，請參閱
[一般欄位： `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## 測試與偵錯

開始測試 MCP 伺服器之前，請先了解可用的工具和偵錯最佳做法。有效的測試能確保伺服器依預期運作，並協助你快速找出及解決問題。以下將說明驗證 MCP 實作的建議方法。

MCP 提供了協助你測試和偵錯伺服器的工具：

- **Inspector 工具**, 這個圖形介面可讓你連線至伺服器，並測試工具、提示和資源。
- **curl**, 你也可以使用 curl 這類命令列工具，或其他能建立並執行 HTTP 指令的用戶端連線至伺服器。

### 使用 MCP Inspector

這個 [MCP Inspector](https://github.com/modelcontextprotocol/inspector) 是一種視覺化測試工具，可協助你：

1. <strong>探索伺服器功能</strong>: 自動偵測可用的資源、工具和提示
2. <strong>測試工具執行</strong>: 嘗試不同的參數，並即時查看回應
3. <strong>檢視伺服器中繼資料</strong>: 檢查伺服器資訊、結構描述和設定

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

請在建置好的 [TypeScript 解決方案](./solution/typescript/README.md).
中執行此命令。在 Inspector 中選取新式通訊協定時代，然後連線至伺服器並
列出其工具。如果你的 npm 登錄中沒有 2.18.0 版，請參閱
這份 [Inspector 課程](../13-mcp-inspector/README.md#installation) ，了解
官方發布版本的替代方案。

這張較舊的 Inspector 0.8.0 螢幕擷圖展示已連線的 stdio 伺服器：
綠色的 <strong>已連線</strong> 指示器清楚可見。其版面配置和索引標籤並非
Inspector 2.18.0 的參考依據。

![Inspector 0.8.0 顯示已連線的 stdio 伺服器，並有綠色的「已連線」指示器。](../../../../translated_images/zh-TW/connected.73d1e042c24075d3.webp)

## 常見設定問題與解決方案

| 問題 | 可能的解決方案 |
|-------|-------------------|
| 連線遭拒 | 確認伺服器正在執行，且連接埠正確 |
| 工具執行錯誤 | 檢查參數驗證和錯誤處理 |
| 驗證失敗 | 確認 API 金鑰和權限 |
| 結構描述驗證錯誤 | 確保參數符合定義的結構描述 |
| 伺服器無法啟動 | 檢查連接埠衝突或缺少相依性 |
| CORS 錯誤 | 設定適當的 CORS 標頭，以允許跨來源要求 |
| 驗證問題 | 確認權杖有效且權限正確 |

## 本機開發

在本機開發時，用戶端可以將伺服器作為子處理程序啟動，並
透過標準輸入和標準輸出 (stdio)交換訊息。
[TypeScript 解決方案](./solution/typescript/README.md) 說明如何建置
並執行伺服器。它會等待從 stdin 傳入的 MCP 訊息，且不會開啟 HTTP 連接埠；
請勿嘗試使用瀏覽器 URL 連線至它。

## 建置你的第一個 MCP 伺服器

我們已介紹 [核心概念](../../01-CoreConcepts/README.md) ，現在是運用所學知識的時候了。

### 伺服器能做什麼

開始編寫程式碼之前，先來回顧伺服器能做什麼：

例如，MCP 伺服器可以：

- 存取本機檔案和資料庫
- 連線至遠端 API
- 執行計算
- 整合其他工具和服務
- 提供互動式使用者介面

很好，了解伺服器能做什麼之後，就開始編寫程式碼吧。

## 練習：建立伺服器

選擇一種語言，並依照各步驟中的對應章節操作。建立伺服器的步驟如下：

- 安裝 MCP SDK。
- 建立專案並設定專案結構。
- 撰寫伺服器程式碼。
- 測試伺服器。

### -1- 建立專案

#### TypeScript

使用已納入存放庫的 [TypeScript 解決方案](solution/typescript/README.md)，或建立新的 ES 模組專案：

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

若使用 Java，請建立 Spring Boot 專案：

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

解壓縮 zip 檔案：

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

將以下完整設定加入你的 *pom.xml* 檔案：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.ai</groupId>
                <artifactId>spring-ai-bom</artifactId>
                <version>2.1.0</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

存放庫中的範例使用 Spring Boot 4.1.2、Spring AI 2.1.0、MCP Java SDK
2.2.0 和 Java 25。不需要使用 snapshot 或 milestone 存放庫。

選取自包含的新式通訊協定，並透過 `/mcp`提供服務，位於
*src/main/resources/application.properties*. 請勿依賴傳輸
預設值，也不要以舊版的工作階段式 Streamable HTTP 模式取代：

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

若要使用本機 HTTP 伺服器，請將存放庫中的
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
複製到專案中相同的套件路徑。它會驗證 Host 和 Origin 標頭，
以確保迴圈存取安全。此伺服器僅為本機範例，不適用於安全的遠端
部署。

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- 新增相依性

建立專案後，接著新增相依性：

#### TypeScript

使用 Node.js 26.14.0 LTS。請安裝拆分式 SDK，而非舊版整合套件：

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

在 macOS 或 Linux 上，請改用 `source venv/bin/activate`
啟用環境。

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- 建立專案檔案

#### TypeScript

此 [解決方案套件](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) 包含可重現的鎖定檔和建置指令碼。請使用其中的 `tsconfig.json`建立 `src/index.ts`並使用 `npm run build`.

#### 建置。

Python <em>在編輯器中建立名為</em> server.py

#### 的檔案。

.NET (安裝必要的 NuGet 套件):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### 本課程使用 .NET 10 SDK

Java

#### Java Spring Boot 專案會自動建立專案結構。

Rust *Rust 專案在執行/時預設會建立* src/main.rs `cargo init`。開啟該檔案並刪除預設程式碼。

### -4- 建立伺服器程式碼

#### TypeScript

匯入新式伺服器和服務進入點。將註冊項目放在工廠函式中；服務進入點會加入探索功能、每個要求的中繼資料和線上傳輸結果欄位。

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

若使用 Java，請建立核心伺服器元件。首先，修改主要應用程式類別：

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

建立計算器服務 *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>選用的 Java 診斷元件</summary>

這些新增項目無法讓伺服器達到正式環境所需的安全性；
遠端部署需要額外的控制措施。

建立啟動設定 *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

建立健康狀態控制器 *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

建立例外處理常式 *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

建立自訂橫幅 *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

將下列程式碼加入 *src/main.rs* 檔案頂端。這會匯入 MCP 伺服器所需的程式庫和模組。

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

計算機伺服器會很簡單，只需將兩個數字相加。讓我們建立一個結構來表示計算機請求。

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

接著，建立一個結構來表示計算機伺服器。這個結構會包含工具路由器，用來註冊工具。

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

現在，我們可以實作 `Calculator` 結構，以建立伺服器的新執行個體，並實作伺服器處理常式來提供伺服器資訊。

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

最後，我們需要實作主函式來啟動伺服器。這個函式會建立 `Calculator` 結構的執行個體，並透過標準輸入/輸出提供服務。

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

伺服器現在已設定完成，可以提供基本的自身資訊。接下來，我們會新增一個工具來執行加法。

### -5- 新增工具和資源

新增工具和資源，方法是加入下列程式碼：

#### TypeScript

在 factory 中，註冊一個具有完整結構描述的工具和一個資源範本：

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

工具結果包含 `content`；資源結果包含 `contents`。SDK 會在 `resultType: "complete"` 線上傳輸邊界加入此內容。

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

在前面的程式碼中，我們已：

- 定義一個工具 `add` ，接受參數 `a` 和 `b`，且兩者皆為整數。
- 建立名為 `greeting` 的資源，其接受參數 `name`.

#### 。

將下列內容加入你的 Program.cs 檔案：

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

工具已在前一個步驟中建立。

#### Rust

在 `impl Calculator` 區塊中新增工具：

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- 完整程式碼

讓我們加入伺服器啟動所需的最後一段程式碼：

#### TypeScript

提供 factory 服務，而不是手動連接舊版連線。完成 `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

建立 Program.cs 檔案，並加入下列內容：

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

完整的主應用程式類別應如下所示：

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Rust 伺服器的完整程式碼應如下所示：

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- 測試伺服器

使用下列命令啟動伺服器：

#### TypeScript

連線用戶端之前先建置：

```sh
npm run build
```

`npm start` 會在 stdin 上等待 JSON-RPC 請求。用戶端或 Inspector 通常會自行啟動此程序。

#### Python

```sh
mcp run server.py
```

伺服器會透過 stdio 等待用戶端。啟動
Inspector（它會啟動自己的伺服器程序）之前，請先按 Ctrl+C 停止伺服器。

#### .NET

在專案目錄中執行：

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

執行下列命令來格式化並執行伺服器：

```sh
cargo fmt
cargo run
```

### -8- 使用 Inspector 執行

Inspector 是一個很棒的工具，可以啟動伺服器並讓你與伺服器互動，以測試其是否正常運作。讓我們啟動它：

> [!NOTE]
> 「command」欄位中的內容可能會有所不同，因為其中包含使用特定執行階段執行伺服器的命令/

#### TypeScript

啟用現代探索功能，執行 Inspector 2.18.0：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

選取通訊協定世代 **modern** 也要在 Inspector UI 中選取。用戶端必須固定使用 `2026-07-28`；SDK 用戶端預設使用 legacy。

#### Python

在包含 `server.py`的目錄中，啟動指定版本的 Inspector：

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

如果你使用的工具或 IDE 可讓你設定執行指令碼的命令和引數， 
請務必將 `python` 設定在 `Command` 欄位中，並將 `server.py` 設為 `Arguments`。如此可確保指令碼正確執行。

#### .NET

在專案目錄中執行：

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

確認計算機伺服器正在執行，然後啟動 Inspector：

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

在 Inspector 網頁介面中：

1. 選取「Streamable HTTP」作為傳輸類型
2. 將 URL 設為： `http://127.0.0.1:8080/mcp`
3. 按一下「Connect」

以下較舊的 Inspector 0.10.2 螢幕擷圖展示了工具結果。它
顯示的是已淘汰的 HTTP+SSE 傳輸方式，而不是上方目前的 Java 設定。

![Inspector 0.10.2 顯示透過舊版 HTTP+SSE 傳輸取得的除法結果。](../../../../translated_images/zh-TW/tool.163d33e3ee307e20.webp)

接下來，與伺服器互動。

接下來兩張螢幕擷圖顯示的是 Inspector 0.8.0 搭配不同的 stdio 伺服器。
它們僅展示連線狀態，並非 Java 設定或
目前的 Inspector 版面配置。

![Inspector 0.8.0 顯示 stdio 伺服器已中斷連線，並有 Connect 按鈕。](../../../../translated_images/zh-TW/connect.141db0b2bd05f096.webp)

1. 連線至伺服器。下方較舊的螢幕擷圖顯示綠色的
   <strong>已連線</strong> 指示標記。

   ![Inspector 0.8.0 顯示 stdio 伺服器已連線，並有綠色的「已連線」指示標記。](../../../../translated_images/zh-TW/connected.73d1e042c24075d3.webp)

1. 選取 <strong>工具</strong>, 清單中的工具，選取 `add`，並填入參數值。

   下方較舊的 stdio 螢幕擷圖展示了 `add` 結果：

   ![Inspector 0.8.0 顯示加法輸入值 7 和 9，以及結果 16。](../../../../translated_images/zh-TW/ran-tool.a5a6ee878c1369ec.webp)

恭喜，你已成功建立並執行第一個伺服器!

#### Rust

若要使用 MCP Inspector CLI 執行 Rust 伺服器，請使用下列命令：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### 官方 SDK

MCP 為多種語言提供官方 SDK：

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - 與 Microsoft 合作維護
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - 與 Spring AI 合作維護
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 官方 TypeScript 實作
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 官方 Python 實作
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - 官方 Kotlin 實作
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - 與 Loopwork AI 合作維護
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - 官方 Rust 實作

## 重點摘要

- 使用各語言專屬的 SDK，即可輕鬆設定 MCP 開發環境
- 建置 MCP 伺服器時，需建立並註冊具有明確結構描述的工具
- 測試和偵錯對於實作可靠的 MCP 至關重要

## 確認你的理解

當用戶端呼叫伺服器工具時會發生什麼事？伺服器會執行工具
處理常式，並將結果傳回用戶端。安全的處理常式必須驗證
輸入值。

## 範例

- [Java 計算機](../samples/java/calculator/README.md)
- [.NET 計算機](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 計算機](../samples/javascript/README.md)
- [TypeScript 計算機](../samples/typescript/README.md)
- [Python 計算機](../../../../03-GettingStarted/samples/python)
- [Rust 計算機](../../../../03-GettingStarted/samples/rust)

## 作業

建立一個簡單的 MCP 伺服器，並加入你選擇的工具：

1. 使用你偏好的語言實作工具 (.NET、Java、Python、TypeScript 或 Rust).
2. 定義輸入參數和傳回值。
3. 執行 Inspector 工具，確認伺服器如預期運作。
4. 使用各種輸入值測試實作。

## 解答

[解答](./solution/README.md)

## 其他資源

- [在 Azure 上使用 Model Context Protocol 建置代理程式](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## 接下來

下一步： [MCP 用戶端入門](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->