# 基本的な電卓 MCP サービス

> [!NOTE]
> このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2、
> Spring AI 2.1.0、MCP Java SDK 2.2.0、LangChain4j 1.24.1を使用します。
> この `MODERN` トランスポートは独立した POST リクエストを処理します。 `/mcp`.

このサービスは、Model Context Protocol を通じて基本的な電卓操作を提供します (MCP) 。Spring Boot と WebFlux Streamable HTTP トランスポートを使用しています。MCP の実装を学ぶ初心者向けのシンプルな例として設計されています。

詳細については、 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) リファレンスドキュメントを参照してください。

## 学習内容

ローカルの電卓サーバーを構築してそのツールを検出し、
オフラインのプロトコルテストとモデルを利用するクライアントを区別します。

## 前提条件

次を確認し、 [最初のサーバーのレッスン](../../../01-first-server/README.md) 、
Java 25をインストールします。必要に応じて、付属の Maven ラッパーが Maven をダウンロードします。
Inspector には Node.js 26.14.0が必要です。オプションのモデルクライアントには、
Microsoft Foundry のデプロイと認証情報も必要です。

## 概要

このサービスでは、次の内容を紹介します。
- Streamable HTTP トランスポートのサポート (`/mcp` エンドポイント)
- Spring AI の `@Tool` アノテーションを使用したツールの自動登録
- 基本的な電卓機能:
  - 加算、減算、乗算、除算
  - 累乗計算と平方根
  - 剰余 (余り) および絶対値
  - 演算の説明を返すヘルプ機能

## サービスを使用する

このサービスは、MCP プロトコルを通じて次の API エンドポイントを公開します。

- `add(a, b)`: 2つの数値を加算
- `subtract(a, b)`: 2つ目の数値を1つ目の数値から減算
- `multiply(a, b)`: 2つの数値を乗算
- `divide(a, b)`: 1つ目の数値を2つ目の数値で除算 (ゼロ除算チェック付き)
- `power(base, exponent)`: 数値の累乗を計算
- `squareRoot(number)`: 数値の平方根を計算 (負の数のチェック付き)
- `modulus(a, b)`: 除算したときの余りを計算
- `absolute(number)`: 絶対値を計算
- `help()`: 利用可能な演算に関する情報を取得

## テストクライアント

シンプルなテストクライアントが、 `com.microsoft.mcp.sample.client` パッケージに含まれています。 `SDKClient` クラスでは、電卓サービスで利用可能な操作を実演します。

## LangChain4j クライアントを使用する

このプロジェクトには、LangChain4j のサンプルクライアントが含まれており、
`com.microsoft.mcp.sample.client.LangChain4jClient` では、
電卓サービスを Microsoft Foundry モデルと統合する方法を紹介します。

### 前提条件

1. Microsoft Foundry リソースを作成し、次のような利用可能なモデルをデプロイします。
   `gpt-5.1`.
2. モデルのエンドポイント、API キー、デプロイ名を設定します。

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell では、次を使用します。

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. デプロイを選ぶ前に、
   [Microsoft Foundry モデルの廃止スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   を確認してください。
4. 電卓サーバーが次のポートで実行されていることを確認します。 `localhost:8080`.

### LangChain4j クライアントを実行する

この例では、次の内容を紹介します。
- Streamable HTTP トランスポート経由で電卓 MCP サーバーに接続する (`http://localhost:8080/mcp`)
- LangChain4j を使って、電卓操作を活用するチャットボットを作成する
- デプロイ済みの Microsoft Foundry モデルと統合する

クライアントは、機能を実演するために次のサンプルクエリを送信します。
1. 2つの数値の合計を計算する
2. 数値の平方根を求める
3. 利用可能な電卓操作に関するヘルプ情報を取得する

サーバーを起動したまま、このプロジェクトディレクトリで2つ目のターミナルを開き、
クライアントを実行します。クライアントはテストソース内にあるため、テスト用
クラスパスが必要です。

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell では、次を使用します。

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

コンソール出力で、モデルが電卓ツールをどのように使用するかを確認してください。
応答はデプロイしたモデルによって異なります。クライアントはリクエストと
応答をログに記録するため、機密情報を含むログを共有しないでください。

### Microsoft Foundry モデルの構成

LangChain4j クライアントは、Microsoft Foundry が公開する Azure OpenAI v1 互換のエンドポイントを使用します。
Microsoft Foundry:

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

`AZURE_OPENAI_DEPLOYMENT` には、モデルのデプロイ時に割り当てられた名前を指定する必要があります。これは、基盤となるモデル名とは異なる場合があります。
デプロイされている

## 依存関係

このプロジェクトには、次の主要な依存関係が必要です。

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

サーバーは、次の設定で Streamable HTTP トランスポートに切り替わります。 `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## プロジェクトをビルドする

Maven を使用してプロジェクトをビルドします。
```bash
./mvnw clean verify
```

Windows では、次を実行します `.\mvnw.cmd clean verify`。テストでは、ランダムなループバック
ポートを起動し、MCP Java SDK 2.2.0 と LangChain4j 1.24.1を使って、
すべての電卓ツールを検出して呼び出します。
クラウドの認証情報は不要です。Microsoft Foundry への実際の呼び出しは、
別途、認証情報が必要な手順です。

サーバーは `127.0.0.1` にバインドし、Host と Origin ヘッダーを
ループバックの許可リストと照合します。各リクエストには、それぞれ独自のバージョンと機能が含まれます。

## サーバーを実行する

### Java を使用する

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector を使用する

MCP Inspector は、MCP サービスを操作するのに便利なツールです。この電卓サービスで使用するには、次の手順に従います。

1. **MCP Inspector をインストールして実行する** 新しいターミナルウィンドウで、次を実行します。
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Web UI にアクセスする** アプリに表示された URL をクリックします (通常は http://localhost:6274)

3. <strong>接続を構成する</strong>:
   - トランスポートの種類を「Streamable HTTP」に設定します
   - URL に、実行中のサーバーの MCP エンドポイントを設定します。 `http://127.0.0.1:8080/mcp`
   - 「Connect」をクリックします

4. <strong>ツールを使用する</strong>:
   - 「List Tools」をクリックして、利用可能な電卓操作を表示します
   - ツールを選択し、「Run Tool」をクリックして操作を実行します

以下の Inspector v0.10.2 の古いスクリーンショットは、 `divide`
結果のみを示しています。SSE トランスポートと `/sse` URL は、上記の現在の設定とは異なります。

![除算 1 ÷ 2 の結果が 0.50 と表示された旧バージョンの Inspector。](../../../../../../translated_images/ja/tool.c75a0b2380efcf1a.webp)

現在のプロトコルを使った再現可能な CLI チェックでは、プロトコルの世代を明示します。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

ツールは `5.00 + 3.00 = 8.00`を返します。Inspector のアドホックな接続先は、それ以外の場合、
古いプロトコル世代がデフォルトになります。

### Docker を使用する

このプロジェクトには、コンテナでデプロイするための Dockerfile が含まれています。

1. **Docker イメージをビルドする**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker コンテナを実行する**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

これにより、次の処理が行われます。
- Maven 3.9.16 と Eclipse Temurin 25 を使用したマルチステージ Docker イメージをビルドする
- 最適化されたコンテナイメージを作成する
- ポート 8080 でサービスを公開する
- コンテナ内で MCP 電卓サービスを起動する

コンテナの起動後、サービスにアクセスできます: `http://localhost:8080` コンテナの実行後。
`SERVER_ADDRESS` を使うと、コンテナのポート転送が可能になります。公開されるホスト側ポート
は引き続きループバックのみで使用できます。非ローカル環境にデプロイする前に、許可リストと認証を確認してください。
コンテナでの実行は、Maven のテストとは別です。

## トラブルシューティング

### モデル接続でよくある問題

1. <strong>認証エラー</strong>: 次を確認してください: `AZURE_OPENAI_API_KEY` が、
   で識別されるリソースに属していること `AZURE_OPENAI_ENDPOINT`.
2. <strong>デプロイが見つからない</strong>: 次を確認してください: `AZURE_OPENAI_DEPLOYMENT` と完全に一致していること
   Microsoft Foundry のデプロイ名。
3. <strong>レート制限</strong>: デプロイのクォータを確認し、サービスから返された
   間隔の後に再試行してください。
4. <strong>電卓への接続が拒否される</strong>: サーバーがポート
   8080. LangChain4j クライアントは `localhost`を使用する一方、サーバーは
   IPv4 ループバック (`127.0.0.1`)で待ち受けます。 `localhost` が使用している
   マシンで IPv6 に解決される場合は、Maven クライアントの起動前に Java が IPv4 を優先するよう設定してください。

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX シェルでは、次を使用します
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` を代わりに使用します。

詳しくは、
[LangChain4j ドキュメント](https://github.com/langchain4j/langchain4j) と
[Microsoft Foundry ドキュメント](https://learn.microsoft.com/azure/ai-foundry/).

## 理解度を確認する

ローカルテストに合格するには、稼働中のモデルデプロイが必要ですか？いいえ。Maven テストでは
ローカルのフィクスチャを使用します。実際のモデル呼び出しには、別途、認証情報とデプロイが必要です。

## まとめ

電卓は、ローカルの Streamable HTTP 経由で算術ツールを公開します。オフライン
テストでは、オプションのモデルクライアントとは別に MCP サービスをテストします。

## 次のステップ

次に進み、 [最初のクライアントを作成しましょう](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->