# 基本的な計算機 MCP サービス

> [!NOTE]
> このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Spring Boot 4.1.2、Spring AI 2.1.0、MCP Java SDK 2.2.0、Java 25 LTS を使用します。
> この `MODERN` トランスポートは、個別の POST リクエストを `/mcp`.

このサービスは、Model Context Protocol を通じて基本的な計算機能を提供します (MCP) を使用し、Spring Boot と WebFlux Streamable HTTP トランスポートで動作します。MCP 実装を学ぶ初心者向けのシンプルな例として設計されています。

## 学習内容

ローカル HTTP サーバーを構築し、計算機ツールを検出または呼び出す方法。

詳しくは、 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) のリファレンスドキュメントを参照してください。


## サービスを使う

このサービスは、MCP プロトコルを通じて次のツールを公開します。

- `add(a, b)`：2つの数値を加算
- `subtract(a, b)`：最初の数値から2番目の数値を減算
- `multiply(a, b)`：2つの数値を乗算
- `divide(a, b)`：最初の数値を2番目の数値で除算 (ゼロチェック付き)
- `power(base, exponent)`：数値のべき乗を計算
- `squareRoot(number)`：平方根を計算 (負の数チェック付き)
- `modulus(a, b)`：除算の余りを計算
- `absolute(number)`：絶対値を計算
- `help()`：利用可能な計算機操作を一覧表示

## 前提条件

- Java 25 LTS (JDK)（例： [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)）。付属の Maven ラッパーが Maven 3.9.16 をダウンロードします。
- [Node.js 26.14.0 LTS](https://nodejs.org/) を使って `npx`サーバーをテストします
  MCP Inspector で。

以下のコマンドは、このディレクトリから実行してください。

## 依存関係

このプロジェクトには、次の主要な依存関係が必要です。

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

サーバーは次のアドレスでバインドします `127.0.0.1`。SDK のヘッダー検証機能は、ループバックの
Host と Origin の値のみを許可します。セッションや初期化の
ハンドシェイクは不要です。各リクエストにバージョンと機能が含まれます。
このローカルの例では呼び出し元を認証しません。公開環境に公開しないでください。

## プロジェクトをビルドする

Maven ラッパーを使ってプロジェクトをビルドします。

```bash
./mvnw clean verify
```

Windows では `.\mvnw.cmd clean verify`を使用してください。テストではランダムなローカルポートを起動し、
公式 SDK クライアントで9つすべてのツールを検出して呼び出し、
ワイヤーレベルの結果型、キャッシュポリシー、バージョン不一致、Origin の拒否を検証します。

## サーバーを実行する

### Java を使う

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

サーバーは次のポートでリッスンします `127.0.0.1:8080`。テスト中は起動したままにしてください。
Inspector は HTTP 経由で接続するためです。次のコマンドで確認できます
`curl http://127.0.0.1:8080/health`。応答には `"status":"UP"`.

### MCP Inspector を使う

MCP Inspector は、MCP サービスとやり取りするのに便利なツールです。この計算機サービスで使用するには、次の手順に従います。

1. **MCP Inspector をインストールして実行する** 新しいターミナルウィンドウで次のコマンドを実行します。
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Web UI にアクセスする** アプリに表示された URL をクリックします (通常は http://localhost:6274)

3. <strong>接続を設定する</strong>:
   - トランスポートの種類を「Streamable HTTP」に設定します
   - URL に実行中のサーバーの MCP エンドポイントを設定します。
     `http://127.0.0.1:8080/mcp`
   - 「Connect」をクリックします

4. <strong>ツールを使う</strong>:
   - 「List Tools」をクリックして、利用可能な計算機操作を表示します
   - ツールを選択し、「Run Tool」をクリックして操作を実行します

この Inspector 0.10.2 の過去の画像は、ツール呼び出しの例です。画像には
非推奨の HTTP+SSE トランスポートが示されています。現在の接続設定は上記のとおりです。

![以前の Inspector 画面。除算の入力と、成功した結果 0.50 が表示されています。](../../../../../../translated_images/ja/tool.40e180a7b0d0fe20.webp)

### MCP Inspector を CLI モードで使う

サーバーを起動した状態で、コマンドラインからテストすることもできます。

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

の `add` 結果テキストは `5.00 + 3.00 = 8.00`です。その他のフィールドは
Inspector の出力によって異なる場合があります。

明示的に `--protocol-era modern` を指定してください。Inspector のアドホックなターゲットは、指定しない場合、旧世代のプロトコルがデフォルトになります。
Inspector は CLI 出力を正規化します。
サーバーの生の応答には `resultType: "complete"`も含まれます。これは
自動ワイヤーテストで検証されます。

## トラブルシューティング

クライアントが接続できない場合は、サーバーがポート 8080 で実行中であることを確認してください。
指定された Inspector パッケージが npm レジストリにない場合は、
[ソースからビルドする手順](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
を使って、CLI のみで代替してください。

## 理解度チェック

Inspector を使うとき、なぜ Java サーバーを起動したままにしておく必要があるのでしょうか。Inspector は
サーバーを起動するのではなく、既存の HTTP エンドポイントに接続します。

## まとめ

ローカルサーバーは、Streamable HTTP 経由で計算機ツールを公開します。

## 次のステップ

続けて [最初のクライアントを作成しましょう](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->