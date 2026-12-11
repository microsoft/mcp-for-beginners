# MCPを始めよう

このレッスンの対象は [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。 **所要時間の目安:** セットアップを除き45～90分。
**前提条件:** [基本概念](../../01-CoreConcepts/README.md) および基本的な
選択した言語でのプログラミング。

**学習の流れ:** [前へ：基本概念](../../01-CoreConcepts/README.md) |
[次へ：クライアントの作成](../02-client/README.md).

Model Context Protocolを学ぶ第一歩へようこそ (MCP)! MCPを初めて学ぶ方も、理解を深めたい方も、このガイドでは基本的なセットアップと開発の手順を順に説明します。MCPによってAIモデルとアプリケーションをシームレスに統合できる仕組みを理解し、MCPを利用したソリューションの構築やテストに向けて、環境をすばやく整える方法を学びましょう。

> 要約：AIアプリを開発しているなら、LLMにツールやその他のリソースを追加して (大規模言語モデル)の知識を増やせることはご存じでしょう。ただし、それらのツールやリソースをサーバーに配置すれば、アプリとサーバーの機能を、/LLMを搭載していないクライアントからも利用できます。

## 概要

このレッスンでは、基本的なMCPサーバーの構築とテストを行います。
次のレッスンでは、サーバーに接続するクライアントを紹介します。

Model Context Protocol (MCP) は、アプリケーションがLLMにコンテキストを提供する方法を標準化するオープンプロトコルです。MCPはAIアプリケーション向けのUSB-Cポートのようなものだと考えてください。AIモデルをさまざまなデータソースやツールに接続するための標準的な方法を提供します。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- CでMCPの開発環境をセットアップする#、Java、Python、TypeScript、Rust
- 言語ごとのツールとリソースを備えたローカルMCPサーバーを構築する
- サーバーをテストし、よくあるセットアップの問題を解決する

## MCP環境のセットアップ

MCPを使い始める前に、開発環境を準備し、基本的なワークフローを理解しておくことが重要です。このセクションでは、MCPをスムーズに始められるよう、初期セットアップの手順を説明します。

### 前提条件

MCP開発を始める前に、次のものを用意してください。

- <strong>開発環境</strong>: 選択した言語に対応した (C#、Java、Python、TypeScript、またはRust)
- **IDE/エディター**: Visual Studio、Visual Studio Code、IntelliJ、Eclipse、PyCharm、または最新のコードエディター
- <strong>パッケージマネージャー</strong>: NuGet、Maven/Gradle、pip、npm/yarn、またはCargo
- **APIキー**: ローカルサーバーでは不要です。AI
  サービスを呼び出す例ではキーが必要な場合があります。ソース管理にコミットしないでください。

## MCPサーバーの基本構造

MCPサーバーには通常、次のものが含まれます。

- <strong>サーバー設定</strong>: ポート、認証、その他の設定を行う
- <strong>リソース</strong>: LLMが利用できるデータとコンテキスト
- <strong>ツール</strong>: モデルが呼び出せる機能
- <strong>プロンプト</strong>: テキストの生成や構成に使うテンプレート

演習では、サーバーを作成し、ツールを登録して起動し、
リクエストを処理します。TypeScriptの例では、挨拶用リソースと
コードレビュー用プロンプトも登録します。

### 1つのリクエストとレスポンスの例

SDKがJSON-RPCのエンベロープを構築しますが、ログやInspectorのトレースを読むときに備えて、
次のような `tools/call` 構築するツールの
`add` リクエストと、その結果の形式を把握しておくと便利です。この構造は、
コース共通の [ワイヤー上のトランスクリプト](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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
| `jsonrpc`, `id` | JSON-RPC 2.0のフレーミング。レスポンスにはリクエストの `id` 値が繰り返され、クライアントはリクエストと照合できます。再試行時は新しい `id`. |
| `method`, `params.name`, `params.arguments` | 実行内容：次の引数で `add` ツールを呼び出します。 |
| `_meta` › `protocolVersion` | すべてのリクエストで必須です。バージョンに対応していない場合、サーバーは `-32022` を返します。 |
| `_meta` › `clientCapabilities` | 空の場合でもすべてのリクエストで必須です。サーバーは以前のリクエストから機能を推測してはなりません。 |
| `_meta` › `clientInfo` | 省略可能です。クライアントは送信することが推奨されます。自己申告であり検証されないため、サーバーはセキュリティ上の判断に使用しないでください。認証情報はここではなく、HTTPのようなトランスポートの `Authorization` ヘッダーで送信します。 |
| `result.resultType` | 2026-07-28の結果では必須です。 `complete` はこれが最終回答であることを示します。 |
| `result.content` | ツールの出力です。ツール呼び出しが失敗しても結果は返され、その中に `isError: true`. |
| `result._meta` › `serverInfo` | が含まれます。省略可能です。サーバーは送信することが推奨されます。これは `clientInfo`. |

と同様に自己申告です。 `initialize` このリクエストの前にハンドシェイクはなく、セッションIDもありません。各
リクエストには、それぞれのバージョンと機能が含まれます。HTTPでは、同じ値が
にも反映され、 `Mcp-Method`, `Mcp-Name`および `MCP-Protocol-Version`
ヘッダーにも含まれます。これらは [HTTPストリーミング](../06-http-streaming/README.md).
で説明します。リクエストごとのフィールドの全一覧については、
[一般フィールド： `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## テストとデバッグ

MCPサーバーのテストを始める前に、利用可能なツールとデバッグのベストプラクティスを理解しておくことが重要です。効果的なテストにより、サーバーが期待どおりに動作することを確認でき、問題をすばやく特定して解決できます。次のセクションでは、MCP実装の検証に推奨される方法を紹介します。

MCPには、サーバーのテストとデバッグに役立つツールが用意されています。

- **Inspectorツール**, このグラフィカルインターフェイスを使うと、サーバーに接続してツール、プロンプト、リソースをテストできます。
- **curl**, curlなどのコマンドラインツールや、HTTPコマンドを作成して実行できるその他のクライアントを使って、サーバーに接続することもできます。

### MCP Inspectorの使用

は [MCP Inspector](https://github.com/modelcontextprotocol/inspector) は、次のことに役立つビジュアルテストツールです。

1. <strong>サーバー機能の検出</strong>: 利用可能なリソース、ツール、プロンプトを自動的に検出する
2. <strong>ツール実行のテスト</strong>: さまざまなパラメーターを試し、レスポンスをリアルタイムで確認する
3. <strong>サーバーメタデータの表示</strong>: サーバー情報、スキーマ、構成を調べる

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ビルド済みの [TypeScriptソリューション](./solution/typescript/README.md).
から実行します。Inspectorで最新のプロトコル世代を選択し、サーバーに接続して
ツールの一覧を表示します。npmレジストリでバージョン2.18.0を入手できない場合は、
を参照してください。 [Inspectorのレッスン](../13-mcp-inspector/README.md#installation) にある
公式リリースの代替手順を確認してください。

次の古いInspector 0.8.0のスクリーンショットは、接続済みのstdioサーバーを示しています。
緑色の <strong>接続済み</strong> インジケーターが表示されています。レイアウトやタブは
Inspector 2.18.0の参考にはなりません。

![接続済みのstdioサーバーと緑色の「接続済み」インジケーターを表示したInspector 0.8.0。](../../../../translated_images/ja/connected.73d1e042c24075d3.webp)

## よくあるセットアップの問題と解決策

| 問題 | 考えられる解決策 |
|-------|-------------------|
| 接続が拒否される | サーバーが実行中で、ポートが正しいことを確認する |
| ツール実行エラー | パラメーターの検証とエラー処理を確認する |
| 認証エラー | APIキーとアクセス許可を確認する |
| スキーマ検証エラー | パラメーターが定義済みのスキーマに一致することを確認する |
| サーバーが起動しない | ポートの競合や依存関係の不足を確認する |
| CORSエラー | クロスオリジンリクエストに適切なCORSヘッダーを設定する |
| 認証の問題 | トークンの有効性とアクセス許可を確認する |

## ローカル開発

ローカル開発では、クライアントがサーバーをサブプロセスとして起動し、
標準入力と標準出力を介してメッセージをやり取りできます (stdio)。
[TypeScriptソリューション](./solution/typescript/README.md) では、ビルド方法を説明しています。
サーバーはstdinでMCPメッセージを待ち受け、HTTPポートは開きません。
ブラウザーのURLで接続しようとしないでください。

## 最初のMCPサーバーを構築する

これまでに [基本概念](../../01-CoreConcepts/README.md) を学びました。次は、その知識を活用していきましょう。

### サーバーでできること

コードを書き始める前に、サーバーで何ができるかを確認しましょう。

たとえば、MCPサーバーでは次のことができます。

- ローカルファイルやデータベースへのアクセス
- リモートAPIへの接続
- 計算の実行
- 他のツールやサービスとの統合
- 操作用ユーザーインターフェイスの提供

では、何ができるか分かったところで、コーディングを始めましょう。

## 演習：サーバーの作成

言語を1つ選び、各手順の該当するセクションに従ってサーバーを作成します。

- MCP SDKをインストールする。
- プロジェクトを作成し、プロジェクト構成を設定する。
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

次の構成全体を *pom.xml* ファイルに追加します。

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

リポジトリに含まれるサンプルは、Spring Boot 4.1.2、Spring AI 2.1.0、MCP Java SDK
2.2.0、Java 25を使用します。スナップショットやマイルストーンのリポジトリは不要です。

次の自己完結型の最新プロトコルを選択し、 `/mcp`で提供します。
*src/main/resources/application.properties*. トランスポートの既定値に頼ったり、従来のセッションベースのStreamable HTTPモードに置き換えたり
しないでください。

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

ローカルHTTPサーバーの場合は、リポジトリに含まれている
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
をプロジェクト内の同じパッケージパスにコピーします。ループバックアクセスのためにHostヘッダーとOriginヘッダーを検証します。
このサーバーはローカルでの例であり、セキュリティ対策が施されたリモート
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

Node.js 26.14.0 LTSを使用します。従来の単一パッケージではなく、分割されたSDKをインストールしてください。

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

macOSまたはLinuxでは、 `source venv/bin/activate`
を使って環境を有効化します。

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

この [ソリューションパッケージ](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) には、再現可能なロックファイルとビルドスクリプトが含まれています。その `tsconfig.json`を使用し、 `src/index.ts`を作成して、 `npm run build`.

#### ビルドします。

Python <em>という名前のファイルを</em> エディターで作成します。

#### .NET

必要なNuGetパッケージをインストールします (このレッスンでは.NET 10 SDKを使用します):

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

最新のサーバーとサービング用エントリーポイントをインポートします。登録処理はファクトリに記述します。サービング用エントリーポイントが、検出機能、リクエストごとのメタデータ、ワイヤー上の結果フィールドを追加します。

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

Javaの場合は、サーバーの主要コンポーネントを作成します。まず、メインのアプリケーションクラスを変更します。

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

計算機サービスを作成します *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Javaの診断用オプションコンポーネント</summary>

これらを追加しても、本番環境向けのサーバーがセキュリティ保護されるわけではありません
。リモートにデプロイするには、追加の対策が必要です。

起動時の構成を作成します *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

電卓サーバーは、2つの数値を加算するシンプルなものにします。電卓のリクエストを表す構造体を作成しましょう。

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

これで、 `Calculator` 構造体を実装してサーバーの新しいインスタンスを作成し、サーバー情報を提供するサーバーハンドラーを実装できます。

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

最後に、サーバーを起動するmain関数を実装する必要があります。この関数では、 `Calculator` 構造体のインスタンスを作成し、標準入力/出力経由でサービスを提供します。

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

サーバーが自身に関する基本情報を提供できるようになりました。次に、加算を実行するツールを追加します。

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

ツールの結果には `content`が含まれ、リソースの結果には `contents`が含まれます。SDKは `resultType: "complete"` を通信境界で追加します。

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

上記のコードでは、次のことを行いました。

- ツールを定義しました `add` パラメーターを受け取る `a` および `b`（どちらも整数）です。
- という名前のリソースを作成しました `greeting` パラメーターを受け取る `name`.

#### .NET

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

### -6- 最終コード

サーバーを起動するために必要な最後のコードを追加しましょう。

#### TypeScript

従来の接続を手動で配線するのではなく、ファクトリーをサーブします。完全な `src/index.ts`:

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

アプリケーションの完全なメインクラスは次のようになります。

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

Rustサーバーの最終コードは次のようになります。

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

`npm start` は標準入力でJSON-RPCを待ち受けます。通常、このプロセスはクライアントまたはInspectorによって起動されます。

#### Python

```sh
mcp run server.py
```

サーバーはstdio経由でクライアントからの接続を待ちます。
を起動する前に、Ctrl+Cで停止してください。Inspectorは独自のサーバープロセスを起動します。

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

### -8- Inspectorを使用した実行

Inspectorは、サーバーを起動して操作できる優れたツールです。サーバーが動作することをテストできます。起動してみましょう。

> [!NOTE]
> 「command」フィールドには、使用するランタイムでサーバーを実行するコマンドが含まれるため、表示が異なる場合があります。/

#### TypeScript

最新のディスカバリーを有効にしてInspector 2.18.0を実行します。

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

プロトコルの世代を選択します **modern** をInspector UIでも選択します。クライアントでは `2026-07-28`を固定する必要があります。SDKクライアントの既定値はlegacyです。

#### Python

を含むディレクトリから `server.py`固定バージョンのInspectorを起動します。

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

スクリプトの実行用コマンドや引数を設定できるツールまたはIDEを使用している場合は、 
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

InspectorのWebインターフェイスで、次の操作を行います。

1. トランスポートの種類として「Streamable HTTP」を選択します
2. URLを次のように設定します。 `http://127.0.0.1:8080/mcp`
3. 「Connect」をクリックします

次のInspector 0.10.2の古いスクリーンショットは、ツールの結果を示しています。これは
現在のJava設定ではなく、非推奨のHTTP+SSEトランスポートを表示しています。

![従来のHTTP+SSE経由で除算の結果を表示するInspector 0.10.2。](../../../../translated_images/ja/tool.163d33e3ee307e20.webp)

次に、サーバーを操作します。

次の2つのスクリーンショットは、異なるstdioサーバーを使用したInspector 0.8.0を示しています。
これらは接続状態のみを示しており、Javaの設定や
現在のInspectorのレイアウトを示すものではありません。

![切断されたstdioサーバーと「Connect」ボタンを表示するInspector 0.8.0。](../../../../translated_images/ja/connect.141db0b2bd05f096.webp)

1. サーバーに接続します。以下の古いスクリーンショットには、緑色の
   <strong>接続済み</strong> インジケーターが表示されています。

   ![接続済みのstdioサーバーと緑色の「Connected」インジケーターを表示するInspector 0.8.0。](../../../../translated_images/ja/connected.73d1e042c24075d3.webp)

1. 「 <strong>ツール</strong>, 」を選択してツールを一覧表示し、 `add`を選んでパラメーター値を入力します。

   以下の古いstdioのスクリーンショットは、 `add` の結果を示しています。

   ![入力値7と9、および結果16を表示するInspector 0.8.0。](../../../../translated_images/ja/ran-tool.a5a6ee878c1369ec.webp)

おめでとうございます。初めてのサーバーを作成して実行できました!

#### Rust

MCP Inspector CLIでRustサーバーを実行するには、次のコマンドを使用します。

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### 公式SDK

MCPでは、複数の言語向けに公式SDKを提供しています。

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoftとの協力のもとで保守されています
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AIとの協力のもとで保守されています
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 公式のTypeScript実装
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 公式のPython実装
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - 公式のKotlin実装
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AIとの協力のもとで保守されています
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - 公式のRust実装

## 重要なポイント

- MCPの開発環境は、言語ごとのSDKを使えば簡単にセットアップできます
- MCPサーバーの構築では、明確なスキーマを持つツールを作成して登録します
- 信頼性の高いMCP実装には、テストとデバッグが不可欠です

## 理解度を確認する

クライアントがサーバーのツールを呼び出すとどうなりますか？サーバーはツールの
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

1. 好きな言語でツールを実装します (.NET、Java、Python、TypeScript、またはRust).
2. 入力パラメーターと戻り値を定義します。
3. Inspectorツールを実行して、サーバーが意図したとおりに動作することを確認します。
4. さまざまな入力で実装をテストします。

## 解答

[解答](./solution/README.md)

## その他のリソース

- [AzureでModel Context Protocolを使用してエージェントを構築する](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## 次の内容

次へ： [MCPクライアントの概要](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->