# MCP入門

このレッスンは次を対象とします [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。 **所要時間の目安:** セットアップを除き45～90分。
**前提知識:** [基本概念](../../01-CoreConcepts/README.md) および基本的な
選択した言語でのプログラミング。

**学習の流れ:** [前へ：基本概念](../../01-CoreConcepts/README.md) |
[次へ：クライアントの作成](../02-client/README.md).

Model Context Protocolの第一歩へようこそ (MCP)! MCPを初めて使う方も、理解を深めたい方も、このガイドでは、基本的なセットアップと開発の手順を順を追って説明します。MCPによってAIモデルとアプリケーションをシームレスに統合する方法を確認し、MCP対応ソリューションの構築やテストに向けて、環境をすばやく準備する方法を学びます。

> 要約：AIアプリを構築する場合、LLMにツールやその他のリソースを追加して (大規模言語モデル)の知識を増やせることはご存じでしょう。しかし、そうしたツールやリソースをサーバーに配置すれば、アプリとサーバーの機能を、/LLMを搭載していないあらゆるクライアントから利用できます。

## 概要

このレッスンでは、基本的なMCPサーバーの構築とテストについて説明します。
次のレッスンでは、サーバーに接続するクライアントを紹介します。

Model Context Protocol (（MCP）) は、アプリケーションがLLMにコンテキストを提供する方法を標準化するオープンプロトコルです。MCPはAIアプリケーション向けのUSB-Cポートのようなものと考えてください。AIモデルをさまざまなデータソースやツールに接続するための標準的な方法を提供します。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- C#、Java、Python、TypeScript、RustでMCP開発環境をセットアップする
- 言語固有のツールとリソースを備えたローカルMCPサーバーを構築する
- サーバーをテストし、よくあるセットアップの問題を解決する

## MCP環境のセットアップ

MCPを使った作業を始める前に、開発環境を準備し、基本的なワークフローを理解しておくことが重要です。このセクションでは、MCPをスムーズに使い始められるよう、初期セットアップの手順を説明します。

### 前提条件

MCP開発を始める前に、次のものを用意してください。

- <strong>開発環境</strong>: 選択した言語用の (C#、Java、Python、TypeScript、またはRust)
- **IDE/／エディター**: Visual Studio、Visual Studio Code、IntelliJ、Eclipse、PyCharm、または最新のコードエディター
- <strong>パッケージマネージャー</strong>: NuGet、Maven/Gradle、pip、npm/yarn、またはCargo
- **APIキー**: ローカルサーバーには不要です。AI
  サービスを呼び出すサンプルではキーが必要な場合があります。ソース管理に登録しないでください。

## 基本的なMCPサーバーの構成

MCPサーバーには通常、次のものが含まれます。

- <strong>サーバー構成</strong>: ポート、認証、その他の設定
- <strong>リソース</strong>: LLMが利用できるデータとコンテキスト
- <strong>ツール</strong>: モデルが呼び出せる機能
- <strong>プロンプト</strong>: テキストを生成または構成するためのテンプレート

演習では、サーバーを作成してツールを登録し、起動してリクエストを
処理します。TypeScriptの例では、あいさつ用リソースと
コードレビュー用プロンプトも登録します。

### 1つのリクエストとレスポンスの例

SDKがJSON-RPCのエンベロープを組み立てますが、ログやInspectorのトレースを読むときのために、
形式を把握しておくと便利です。以下は、これから作成する `tools/call` ツールへの
`add` リクエストと、それに続く結果です。この形式は、コース共通の
ワイヤートランスクリプト [に沿っています。](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| フィールド | 意味 |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0のフレーミング。レスポンスにはリクエストの `id` 値が繰り返されるため、クライアントは両者を対応付けられます。再試行時には新しい `id`. |
| `method`, `params.name`, `params.arguments` | 操作：次の引数で `add` ツールを呼び出します。 |
| `_meta` › `protocolVersion` | すべてのリクエストで必須です。バージョンに対応していない場合、サーバーは `-32022` を返します。 |
| `_meta` › `clientCapabilities` | 空の場合も含め、すべてのリクエストで必須です。サーバーは以前のリクエストから機能を推測してはなりません。 |
| `_meta` › `clientInfo` | 省略可能です。クライアントは送信することが推奨されます。自己申告であり検証されていないため、サーバーはセキュリティ上の判断に使用すべきではありません。認証情報はここではなく、HTTPなどのトランスポートの `Authorization` ヘッダーで送信します。 |
| `result.resultType` | 2026-07-28の結果では必須です。 `complete` は、これが最終回答であることを示します。 |
| `result.content` | ツールの出力です。ツール呼び出しが失敗しても結果として返され、その場合は `isError: true`. |
| `result._meta` › `serverInfo` | が含まれます。省略可能です。サーバーから送信することが推奨されます。これは `clientInfo`. |

と同様に自己申告です。 `initialize` このリクエストの前にハンドシェイクはなく、セッションIDもありません。各
リクエストに、それぞれのバージョンと機能が含まれます。HTTPでは、同じ値が
にも反映され、 `Mcp-Method`, `Mcp-Name`や `MCP-Protocol-Version`
ヘッダーにも含まれます。これらについては、 [HTTPストリーミング](../06-http-streaming/README.md).
で説明します。リクエストごとのフィールド一覧は、
[一般フィールド： `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## テストとデバッグ

MCPサーバーのテストを始める前に、利用できるツールとデバッグのベストプラクティスを理解しておくことが重要です。効果的なテストにより、サーバーが期待どおりに動作することを確認でき、問題をすばやく特定して解決できます。以下では、MCP実装を検証するための推奨方法を説明します。

MCPには、サーバーのテストとデバッグに役立つツールがあります。

- **Inspectorツール**, このグラフィカルインターフェースを使うと、サーバーに接続して、ツール、プロンプト、リソースをテストできます。
- **curl**, curlなどのコマンドラインツールや、HTTPコマンドを作成して実行できる他のクライアントを使ってサーバーに接続することもできます。

### MCP Inspectorの使用

「 [MCP Inspector](https://github.com/modelcontextprotocol/inspector) は、次の操作に役立つビジュアルテストツールです。

1. <strong>サーバー機能の検出</strong>: 利用可能なリソース、ツール、プロンプトを自動的に検出する
2. <strong>ツール実行のテスト</strong>: さまざまなパラメーターを試し、リアルタイムで応答を確認する
3. <strong>サーバーメタデータの表示</strong>: サーバー情報、スキーマ、構成を調べる

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ビルド済みの [TypeScriptソリューション](./solution/typescript/README.md).
から実行します。Inspectorで最新のプロトコル世代を選択し、サーバーに接続して
ツールを一覧表示します。npmレジストリからバージョン2.18.0を利用できない場合は、
を参照してください。 [Inspectorのレッスン](../13-mcp-inspector/README.md#installation) で紹介されている
公式リリースを使った代替方法を確認できます。

この古いInspector 0.8.0のスクリーンショットは、接続済みのstdioサーバーを示しています。
緑色の <strong>接続済み</strong> インジケーターが表示されています。レイアウトやタブは、
Inspector 2.18.0の参考にはなりません。

![接続済みのstdioサーバーと緑色の「接続済み」インジケーターを表示したInspector 0.8.0。](../../../../translated_images/ja/connected.73d1e042c24075d3.webp)

## よくあるセットアップの問題と解決策

| 問題 | 考えられる解決策 |
|-------|-------------------|
| 接続が拒否される | サーバーが実行中か、ポートが正しいか確認する |
| ツール実行エラー | パラメーターの検証とエラー処理を確認する |
| 認証エラー | APIキーと権限を確認する |
| スキーマ検証エラー | パラメーターが定義済みスキーマと一致していることを確認する |
| サーバーが起動しない | ポートの競合や依存関係の不足を確認する |
| CORSエラー | クロスオリジンリクエストに適切なCORSヘッダーを設定する |
| 認証の問題 | トークンの有効性と権限を確認する |

## ローカル開発

ローカル開発では、クライアントがサーバーをサブプロセスとして起動し、
標準入力と標準出力を介してメッセージをやり取りできます (（stdio）)。
[TypeScriptソリューション](./solution/typescript/README.md) では、構築方法を説明しています。
サーバーはstdinでMCPメッセージを待ち受け、HTTPポートは開きません。
ブラウザーのURLで接続しようとしないでください。

## 最初のMCPサーバーを構築する

前のレッスンでは、 [基本概念](../../01-CoreConcepts/README.md) を学びました。ここからは、その知識を実際に活用していきましょう。

### サーバーでできること

コードを書き始める前に、サーバーで何ができるかを確認しましょう。

たとえば、MCPサーバーでは次のことができます。

- ローカルファイルやデータベースにアクセスする
- リモートAPIに接続する
- 計算を実行する
- 他のツールやサービスと連携する
- 操作用のユーザーインターフェースを提供する

できることが分かったところで、さっそくコーディングを始めましょう。

## 演習：サーバーの作成

言語を1つ選び、各手順でその言語のセクションに従ってください。サーバーを作成するには、次の操作を行います。

- MCP SDKをインストールする。
- プロジェクトを作成し、プロジェクト構成をセットアップする。
- サーバーコードを記述する。
- サーバーをテストする。

### -1- プロジェクトの作成

#### TypeScript

リポジトリに含まれている [TypeScriptソリューション](solution/typescript/README.md)を使用するか、新しいESモジュールプロジェクトを作成します。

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

Javaの場合は、Spring Bootプロジェクトを作成します。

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

zipファイルを展開します。

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

次の設定全体を *pom.xml* ファイルに追加します。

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

リポジトリに含まれているサンプルでは、Spring Boot 4.1.2、Spring AI 2.1.0、MCP Java SDK
2.2.0、Java 25を使用します。スナップショットやマイルストーン用のリポジトリは不要です。

自己完結型の最新プロトコルを選択し、 `/mcp`で提供します。
*src/main/resources/application.properties*. トランスポートのデフォルト値に依存したり、レガシーなセッションベースのStreamable HTTPモードに
置き換えたりしないでください。

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

ローカルHTTPサーバーには、リポジトリに含まれている
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
をコピーして、プロジェクト内の同じパッケージパスに配置します。これはループバックアクセスのHostヘッダーとOriginヘッダーを検証します。
このサーバーはローカル用のサンプルであり、セキュリティを施したリモート
デプロイ用ではありません。

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- 依存関係の追加

プロジェクトを作成したら、次に依存関係を追加しましょう。

#### TypeScript

Node.js 26.14.0 LTSを使用します。レガシーな単一パッケージではなく、分割されたSDKをインストールしてください。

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

macOSまたはLinuxでは、環境を有効にするには `source venv/bin/activate`
を使用してください。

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

### -3- プロジェクトファイルの作成

#### TypeScript

この [ソリューションパッケージ](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) には、再現可能なロックファイルとビルドスクリプトが含まれています。その `tsconfig.json`を使用するか、 `src/index.ts`を作成してビルドしてください。 `npm run build`.

#### Python

エディターで *server.py* という名前のファイルを作成します。

#### .NET

必要なNuGetパッケージをインストールします。 (このレッスンでは.NET 10 SDKを使用します):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Bootプロジェクトでは、プロジェクト構成が自動的に作成されます。

#### Rust

Rustでは、 *src/main.rs* ファイルは、 `cargo init`を実行するとデフォルトで作成されます。ファイルを開き、デフォルトのコードを削除してください。

### -4- サーバーコードの作成

#### TypeScript

最新のサーバーとサービング用エントリーポイントをインポートします。登録処理はファクトリーに記述してください。サービング用エントリーポイントによって、機能の検出、リクエストごとのメタデータ、ワイヤー上の結果フィールドが追加されます。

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

Javaでは、サーバーの主要コンポーネントを作成します。まず、メインアプリケーションクラスを変更します。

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

電卓サービスを作成します *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Java診断コンポーネント（任意）</summary>

これらを追加しても、本番環境向けにサーバーのセキュリティが確保されるわけではありません。
リモートデプロイには、追加の制御が必要です。

起動構成を作成します *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

ヘルスコントローラーを作成します *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

例外ハンドラーを作成します *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

カスタムバナーを作成します *src/main/resources/banner.txt*:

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

次のコードを *src/main.rs* ファイルの先頭に追加します。これにより、MCPサーバーに必要なライブラリとモジュールがインポートされます。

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

電卓サーバーは、2つの数値を加算するだけのシンプルなものにします。電卓へのリクエストを表す構造体を作成しましょう。

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

次に、電卓サーバーを表す構造体を作成します。この構造体には、ツールの登録に使用するツールルーターを格納します。

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

ここで、 `Calculator` 構造体を実装してサーバーの新しいインスタンスを作成し、サーバー情報を提供するサーバーハンドラーを実装できます。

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

最後に、サーバーを起動するためのmain関数を実装する必要があります。この関数は、 `Calculator` 構造体のインスタンスを作成し、標準入力/出力経由でサービスを提供します。

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

これで、サーバー自身についての基本情報を提供する準備が整いました。次に、加算を行うツールを追加します。

### -5- ツールとリソースの追加

次のコードを追加して、ツールとリソースを追加します。

#### TypeScript

ファクトリー内で、完全なスキーマを持つツールとリソーステンプレートを登録します。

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

ツールの結果には `content`が含まれ、リソースの結果には `contents`が含まれます。SDKは `resultType: "complete"` をワイヤ境界で追加します。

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

前のコードでは、次のことを行いました。

- ツールを定義しました `add` これはパラメーターとして `a` と `b`を受け取ります。どちらも整数です。
- リソースを作成しました。名前は `greeting` で、パラメーター `name`.

#### を受け取ります。

これをProgram.csファイルに追加します。

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

ツールは前の手順ですでに作成されています。

#### Rust

新しいツールを `impl Calculator` ブロック内に追加します。

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- 完成したコード

サーバーを起動するために必要な最後のコードを追加しましょう。

#### TypeScript

古い接続を手動で配線するのではなく、ファクトリーを提供します。以下を完成させます。 `src/index.ts`:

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

次の内容でProgram.csファイルを作成します。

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

アプリケーションの完全なメインクラスは、次のようになります。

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

Rustサーバーの完成版コードは、次のようになります。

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

### -7- サーバーのテスト

次のコマンドでサーバーを起動します。

#### TypeScript

クライアントに接続する前にビルドします。

```sh
npm run build
```

`npm start` はstdinでJSON-RPCを待ち受けます。通常、クライアントまたはInspectorがこのプロセスを起動します。

#### Python

```sh
mcp run server.py
```

サーバーはstdio経由でクライアントからの接続を待ちます。
Inspectorを起動する前に、Ctrl+Cでサーバーを停止してください。Inspectorは独自のサーバープロセスを起動します。

#### .NET

プロジェクトディレクトリから実行します。

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

次のコマンドを実行して、サーバーをフォーマットして起動します。

```sh
cargo fmt
cargo run
```

### -8- Inspectorを使用して実行する

Inspectorは、サーバーを起動して操作できる優れたツールです。サーバーが動作することをテストできます。起動してみましょう。

> [!NOTE]
> 「command」フィールドには、使用するランタイムでサーバーを実行するコマンドが含まれるため、表示が異なる場合があります。/

#### TypeScript

最新の検出機能を有効にして、Inspector 2.18.0を実行します。

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

プロトコル世代を選択 **modern** もInspector UIで選択します。クライアントでは `2026-07-28`を固定する必要があります。SDKクライアントのデフォルトはlegacyです。

#### Python

を含むディレクトリから `server.py`、固定バージョンのInspectorを起動します。

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

スクリプトの実行に使うコマンドや引数を設定できるツールまたはIDEを使用している場合は、 
必ず `python` フィールドに `Command` を設定し、 `server.py` には `Arguments`を設定してください。これにより、スクリプトが正しく実行されます。

#### .NET

プロジェクトディレクトリから実行します。

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

電卓サーバーが実行中であることを確認してから、Inspectorを起動します。

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

InspectorのWebインターフェースで、次の操作を行います。

1. トランスポートの種類として「Streamable HTTP」を選択します
2. URLを次のように設定します。 `http://127.0.0.1:8080/mcp`
3. 「Connect」をクリックします

次のInspector 0.10.2の古いスクリーンショットは、ツールの結果を示しています。これは
非推奨のHTTP+SSEトランスポートを示しており、上記の現在のJava設定ではありません。

![レガシーHTTP+SSE経由で除算結果を表示するInspector 0.10.2。](../../../../translated_images/ja/tool.163d33e3ee307e20.webp)

次に、サーバーを操作します。

次の2つのスクリーンショットは、別のstdioサーバーを使ったInspector 0.8.0を示しています。
接続状態を示すものであり、Javaの設定や
現在のInspectorのレイアウトを示すものではありません。

![切断されたstdioサーバーとConnectボタンを表示するInspector 0.8.0。](../../../../translated_images/ja/connect.141db0b2bd05f096.webp)

1. サーバーに接続します。下の古いスクリーンショットには、緑色の
   **Connected** インジケーターが表示されています。

   ![接続済みのstdioサーバーと緑色のConnectedインジケーターを表示するInspector 0.8.0。](../../../../translated_images/ja/connected.73d1e042c24075d3.webp)

1. 選択します **Tools**, ツールを一覧表示し、 `add`を選択して、パラメーターの値を入力します。

   下の古いstdioのスクリーンショットは、 `add` の結果を示しています。

   ![入力値7と9、および結果16を表示するInspector 0.8.0。](../../../../translated_images/ja/ran-tool.a5a6ee878c1369ec.webp)

おめでとうございます。初めてのサーバーを作成して実行できました!

#### Rust

MCP Inspector CLIを使ってRustサーバーを実行するには、次のコマンドを使用します。

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### 公式SDK

MCPでは、複数の言語向けに公式SDKを提供しています。

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoftとの協力により保守されています
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AIとの協力により保守されています
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 公式のTypeScript実装
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 公式のPython実装
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - 公式のKotlin実装
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AIとの協力により保守されています
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - 公式のRust実装

## 要点

- MCP開発環境は、言語ごとのSDKを使えば簡単にセットアップできます
- MCPサーバーを構築するには、明確なスキーマを持つツールを作成して登録します
- 信頼性の高いMCP実装には、テストとデバッグが欠かせません

## 理解度を確認する

クライアントがサーバーツールを呼び出すと、何が起こりますか？サーバーはツールの
ハンドラーを実行し、その結果をクライアントに返します。安全なハンドラーでは、
入力を検証する必要があります。

## サンプル

- [Java電卓](../samples/java/calculator/README.md)
- [.NET電卓](../../../../03-GettingStarted/samples/csharp)
- [JavaScript電卓](../samples/javascript/README.md)
- [TypeScript電卓](../samples/typescript/README.md)
- [Python電卓](../../../../03-GettingStarted/samples/python)
- [Rust電卓](../../../../03-GettingStarted/samples/rust)

## 課題

任意のツールを備えたシンプルなMCPサーバーを作成します。

1. 好みの言語でツールを実装します (.NET、Java、Python、TypeScript、またはRust).
2. 入力パラメーターと戻り値を定義します。
3. Inspectorツールを実行して、サーバーが意図どおりに動作することを確認します。
4. さまざまな入力を使って実装をテストします。

## 解答

[解答](./solution/README.md)

## その他のリソース

- [AzureでModel Context Protocolを使用してエージェントを構築する](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## 次のステップ

次へ： [MCPクライアントを始める](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->