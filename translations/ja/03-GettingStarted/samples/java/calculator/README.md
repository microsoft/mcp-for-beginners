# 基本的な電卓MCPサービス

> [!NOTE]
> このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTSを使用します (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2、
> Spring AI 2.1.0、MCP Java SDK 2.2.0、LangChain4j 1.24.1を使用します。
> この `MODERN` トランスポートは、次の場所で独立したPOSTリクエストを処理します `/mcp`.

このサービスは、Model Context Protocolを通じて基本的な電卓操作を提供します (MCP) WebFlux Streamable HTTPトランスポートを使用したSpring Bootで実装されています。MCPの実装について学ぶ初心者向けのシンプルな例として設計されています。

詳細については、 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) のリファレンスドキュメントを参照してください。

## 学習内容

ローカルの電卓サーバーを構築し、そのツールを検出して、
オフラインのプロトコルテストとモデルを利用するクライアントを区別します。

## 前提条件

「 [最初のサーバーのレッスン](../../../01-first-server/README.md) 」を確認し、
Java 25をインストールしてください。必要に応じて、付属のMavenラッパーがMavenをダウンロードします。
InspectorにはNode.js 26.14.0が必要です。オプションのモデルクライアントには、さらに
Microsoft Foundryのデプロイと認証情報が必要です。

## 概要

このサービスでは、次の機能を紹介します。
- Streamable HTTPトランスポートのサポート (`/mcp` エンドポイント)
- Spring AIの `@Tool` アノテーションを使ったツールの自動登録
- 基本的な電卓機能：
  - 加算、減算、乗算、除算
  - べき乗の計算と平方根
  - 剰余 (余り) および絶対値
  - 演算の説明を取得するヘルプ機能

## サービスを使用する

このサービスは、MCPプロトコルを通じて次のAPIエンドポイントを公開します。

- `add(a, b)`：2つの数値を加算
- `subtract(a, b)`：2つ目の数値を1つ目の数値から減算
- `multiply(a, b)`：2つの数値を乗算
- `divide(a, b)`：1つ目の数値を2つ目の数値で除算 (ゼロチェック付き)
- `power(base, exponent)`：数値のべき乗を計算
- `squareRoot(number)`：平方根を計算 (負の数値のチェック付き)
- `modulus(a, b)`：除算したときの余りを計算
- `absolute(number)`：絶対値を計算
- `help()`：利用可能な演算に関する情報を取得

## テストクライアント

シンプルなテストクライアントが `com.microsoft.mcp.sample.client` パッケージに含まれています。 `SDKClient` クラスでは、電卓サービスで利用できる演算を紹介します。

## LangChain4jクライアントを使用する

このプロジェクトには、LangChain4jのサンプルクライアントが含まれており、
`com.microsoft.mcp.sample.client.LangChain4jClient` これを使って、
電卓サービスをMicrosoft Foundryモデルと統合する方法を紹介します。

### 前提条件

1. Microsoft Foundryリソースを作成し、次のような有効なモデルをデプロイします。
   `gpt-5.1`.
2. モデルのエンドポイント、APIキー、デプロイ名を設定します。

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShellでは、次のように入力します。

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. デプロイを選択する前に、
   [Microsoft Foundryのモデル廃止スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   を確認してください。
4. 電卓サーバーが次のポートで実行されていることを確認します。 `localhost:8080`.

### LangChain4jクライアントを実行する

この例では、次の内容を紹介します。
- Streamable HTTPトランスポート経由で電卓MCPサーバーに接続する (`http://localhost:8080/mcp`)
- LangChain4jを使用して、電卓操作を活用するチャットボットを作成する
- デプロイ済みのMicrosoft Foundryモデルと統合する

クライアントは、機能を示すために次のサンプルクエリを送信します。
1. 2つの数値の合計を計算する
2. 数値の平方根を求める
3. 利用可能な電卓操作に関するヘルプ情報を取得する

サーバーを実行したまま、このプロジェクトディレクトリで2つ目のターミナルを開き、
クライアントを実行します。クライアントはテストソース内にあるため、テスト用の
クラスパスが必要です。

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShellでは、次のように入力します。

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

コンソール出力を確認し、モデルが電卓ツールをどのように使うかを確認します。
応答はデプロイしたモデルによって異なります。クライアントはリクエストと
応答をログに記録するため、機密情報を含むログを共有しないでください。

### Microsoft Foundryモデルの構成

LangChain4jクライアントは、Microsoft Foundryが公開するAzure OpenAI v1互換エンドポイントを使用します。
：

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` は、モデルに割り当てた名前と一致している必要があります。これは、基盤となるモデル名とは
異なる場合があります。

## 依存関係

このプロジェクトでは、次の主要な依存関係が必要です。

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

サーバーは `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## プロジェクトをビルドする

Mavenを使ってプロジェクトをビルドします。
```bash
./mvnw clean verify
```

Windowsでは、次を実行します `.\mvnw.cmd clean verify`。テストではランダムなループバック
ポートを起動し、MCP Java SDK 2.2.0とLangChain4j 1.24.1を使って、
すべての電卓ツールを検出して呼び出します。
クラウドの認証情報は必要ありません。Microsoft Foundryへのライブ呼び出しは、
認証情報が必要な別の手順です。

サーバーは `127.0.0.1` にバインドし、HostヘッダーとOriginヘッダーを
ループバックの許可リストと照合して検証します。各リクエストは、それぞれのバージョンと機能を持ちます。

## サーバーを実行する

### Javaを使用する

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspectorを使用する

MCP Inspectorは、MCPサービスを操作するのに便利なツールです。この電卓サービスで使用するには、次の手順に従います。

1. **MCP Inspectorをインストールして実行する** 新しいターミナルウィンドウで次を実行します。
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Web UIにアクセスする** アプリに表示されたURLをクリックします (通常は http://localhost:6274)

3. <strong>接続を設定する</strong>:
   - トランスポートの種類を「Streamable HTTP」に設定します
   - URLに、実行中のサーバーのMCPエンドポイントを設定します。 `http://127.0.0.1:8080/mcp`
   - 「Connect」をクリックします

4. <strong>ツールを使用する</strong>:
   - 「List Tools」をクリックして、利用可能な電卓操作を表示します
   - ツールを選択し、「Run Tool」をクリックして操作を実行します

次のInspector v0.10.2の過去のスクリーンショットは、 `divide`
結果のみを示しています。SSEトランスポートと `/sse` URLは、上記の現在の設定とは異なります。

![旧バージョンのInspectorで1を2で割り、0.50という成功結果が表示されています。](../../../../../../translated_images/ja/tool.c75a0b2380efcf1a.webp)

現在のプロトコルを使って決定論的なCLIチェックを行うには、プロトコルの世代を明示して指定します。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

ツールは `5.00 + 3.00 = 8.00`を返します。それ以外の場合、Inspectorのアドホックな接続先は
デフォルトで古いプロトコル世代になります。

### Dockerを使用する

このプロジェクトには、コンテナでデプロイするためのDockerfileが含まれています。

1. **Dockerイメージをビルドする**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Dockerコンテナを実行する**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

これにより、次の処理が行われます。
- Maven 3.9.16とEclipse Temurin 25を使って、マルチステージのDockerイメージをビルドする
- 最適化されたコンテナイメージを作成する
- ポート8080でサービスを公開する
- コンテナ内でMCP電卓サービスを起動する

コンテナの実行後、サービスには `http://localhost:8080` からアクセスできます。
`SERVER_ADDRESS` を使用するとコンテナのポートを転送できます。公開されるホストポートは
引き続きループバックのみで利用できます。ローカル以外にデプロイする前に、許可リストと認証を確認してください。
コンテナでの実行は、Mavenのテストとは別のものです。

## トラブルシューティング

### モデル接続でよくある問題

1. <strong>認証エラー</strong>: が `AZURE_OPENAI_API_KEY` であることを確認してください。
   また、リソースが `AZURE_OPENAI_ENDPOINT`.
2. <strong>デプロイが見つからない</strong>: が `AZURE_OPENAI_DEPLOYMENT` と完全に一致することを確認してください。
   これはMicrosoft Foundryでのデプロイ名です。
3. <strong>レート制限</strong>: デプロイのクォータを確認し、サービスから返された
   間隔が経過した後に再試行してください。
4. <strong>電卓への接続が拒否された</strong>: サーバーがポート
   8080. LangChain4jクライアントは `localhost`を使用しますが、サーバーは
   IPv4のループバック (`127.0.0.1`)をリッスンします。 `localhost` が使用しているマシンでIPv6に解決される場合は、Mavenクライアントの起動前に、JavaでIPv4を優先するように設定してください。
   ：

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIXシェルでは、次のように指定します
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` を代わりに使用してください。

詳細については、
[LangChain4jのドキュメント](https://github.com/langchain4j/langchain4j) および
[Microsoft Foundryのドキュメント](https://learn.microsoft.com/azure/ai-foundry/).

## 理解度を確認する

ローカルテストに合格するには、ライブモデルのデプロイが必要ですか？いいえ。Mavenのテストでは
ローカルのフィクスチャを使用します。ライブモデルの呼び出しには、別途、認証情報とデプロイが必要です。

## まとめ

この電卓は、ローカルのStreamable HTTP経由で算術ツールを公開します。オフラインの
テストでは、オプションのモデルクライアントとは別にMCPサービスをテストします。

## 次のステップ

次に、 [最初のクライアントを作成します](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->