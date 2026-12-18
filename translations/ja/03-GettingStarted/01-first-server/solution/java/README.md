# 基本的な電卓MCPサービス

> [!NOTE]
> このレッスンでは、 [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Spring Boot 4.1.2、Spring AI 2.1.0、MCP Java SDK 2.2.0、Java 25 LTSを使用します。
> この `MODERN` トランスポートは、次のエンドポイントで独立したPOSTリクエストを処理します `/mcp`.

このサービスは、Model Context Protocolを通じて基本的な電卓操作を提供します (MCP) を、WebFlux Streamable HTTPトランスポートを使用するSpring Bootで実現しています。MCPの実装を学ぶ初心者向けのシンプルな例として設計されています。

## 学習内容

ローカルHTTPサーバーを構築し、電卓ツールを検出して呼び出します。

詳細については、 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) のリファレンスドキュメントを参照してください。


## サービスを使う

このサービスは、MCPプロトコルを通じて次のツールを公開します。

- `add(a, b)`：2つの数値を加算
- `subtract(a, b)`：2つ目の数値を1つ目の数値から減算
- `multiply(a, b)`：2つの数値を乗算
- `divide(a, b)`：1つ目の数値を2つ目の数値で除算 (（ゼロをチェック）)
- `power(base, exponent)`：数値のべき乗を計算
- `squareRoot(number)`：平方根を計算 (（負の数値をチェック）)
- `modulus(a, b)`：除算の余りを計算
- `absolute(number)`：絶対値を計算
- `help()`：利用可能な電卓操作を一覧表示

## 前提条件

- Java 25 LTS (JDK)、たとえば [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)。付属のMavenラッパーがMaven 3.9.16をダウンロードします。
- [Node.js 26.14.0 LTS](https://nodejs.org/) を使って `npx`MCP Inspectorでサーバーをテストします
  。

以下のコマンドは、このディレクトリから実行してください。

## 依存関係

このプロジェクトでは、次の主要な依存関係が必要です。

```xml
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

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

トランスポートは `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

で選択します。サーバーは `127.0.0.1`にバインドされます。SDKのヘッダーバリデーターは、ループバックの
HostおよびOriginの値のみを許可します。セッションや初期化の
ハンドシェイクは不要です。各リクエストにバージョンと機能が含まれます。
このローカルの例では呼び出し元を認証しません。公開環境にさらさないでください。

## プロジェクトをビルドする

Mavenラッパーを使ってプロジェクトをビルドします。

```bash
./mvnw clean verify
```

Windowsでは `.\mvnw.cmd clean verify`を使ってください。テストではランダムなローカルポートを起動し、
公式SDKクライアントを使って9つすべてのツールを検出・呼び出し、
ワイヤーレベルの結果型、キャッシュポリシー、バージョン不一致、Originの拒否を確認します。

## サーバーを起動する

### Javaを使う

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

サーバーは `127.0.0.1:8080`でリッスンします。テスト中は起動したままにしてください。
InspectorはHTTP経由で接続するためです。次で確認できます。
`curl http://127.0.0.1:8080/health`。応答には `"status":"UP"`.

### MCP Inspectorを使う

MCP Inspectorは、MCPサービスを操作するのに便利なツールです。この電卓サービスで使用するには、次の手順に従います。

1. **MCP Inspectorをインストールして起動する** には、新しいターミナルウィンドウで次を実行します。
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Web UIにアクセスする** アプリに表示されたURLをクリックします。 (通常は http://localhost:6274)

3. <strong>接続を設定する</strong>:
   - トランスポートの種類を「Streamable HTTP」に設定します
   - 実行中のサーバーのMCPエンドポイントにURLを設定します。
     `http://127.0.0.1:8080/mcp`
   - 「Connect」をクリックします

4. <strong>ツールを使う</strong>:
   - 「List Tools」をクリックして、利用可能な電卓操作を表示します
   - ツールを選択し、「Run Tool」をクリックして操作を実行します

この過去のInspector 0.10.2の画像は、ツール呼び出しの例です。表示されているのは、
非推奨のHTTP+SSEトランスポートであり、上記の現在の接続設定ではありません。

![以前のInspectorで、除算の入力と成功時の結果0.50を表示した画面。](../../../../../../translated_images/ja/tool.40e180a7b0d0fe20.webp)

### MCP InspectorをCLIモードで使う

サーバーの実行中は、コマンドラインからもテストできます。

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

この `add` 結果テキストは `5.00 + 3.00 = 8.00`です。
Inspectorの出力に含まれるその他のフィールドは異なる場合があります。

明示的に `--protocol-era modern` を指定します。Inspectorのアドホックなターゲットは、指定しないと
古いプロトコル時代の設定が既定で使用されます。InspectorはCLI出力を正規化します。
生のサーバー応答には、さらに `resultType: "complete"`も含まれます。これは
自動ワイヤーテストで確認しています。

## トラブルシューティング

クライアントが接続できない場合は、サーバーがポート8080で実行中であることを確認してください。
固定バージョンのInspectorパッケージがnpmレジストリにない場合は、
[ソースからビルドする手順](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
を使うと、CLIのみで代替できます。

## 理解度を確認する

Inspectorを使うとき、なぜJavaサーバーを起動したままにしておく必要があるのでしょうか？Inspectorは
サーバーを起動するのではなく、既存のHTTPエンドポイントに接続するためです。

## まとめ

ローカルサーバーは、Streamable HTTP経由で電卓ツールを公開します。

## 次のステップ

次は [最初のクライアントを作成しましょう](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->