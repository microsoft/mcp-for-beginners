# HTTP経由で計算の進捗をストリーミングするMCP

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

HTTP経由で計算の進捗をストリーミングするJavaサーバーとクライアントを実行します。

## 前提条件

Java 25 LTSを使用します (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2、
Spring AI 2.1.0およびMCP Java SDK 2.2.0。
まず、 [Streamable HTTPのレッスン](../../README.md) を確認してください。

## 学習内容

- Streamable HTTP経由で、算術演算を実際のMCPツールとして公開します。
- 計算が完了する前に進捗通知を送信します。
- 公式SDKを使って、ストリーミングされた進捗と最終結果を受け取ります。
- 無効な操作に対して明示的なツールエラーを返します。

**旧方式に関する注記:** 以前の臨時の `GET /calculate` SSEデモは
に置き換えられました `POST /mcp`。SSEは引き続きストリーミングPOSTレスポンスをフレーム化しますが、
独立した旧式トランスポートでも、再開可能なGET接続でもありません。

## セットアップ

次の `calculator-server` ディレクトリで実行します:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

サーバーは `127.0.0.1:8080` にバインドし、ループバックのHostヘッダーとOriginヘッダーのみを許可します。
セッションや初期化ハンドシェイクは必要ありません。
このローカルの例には認証がありません。公開環境にさらさないでください。

別のターミナルで、 `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

macOSとLinuxでは、JARのパスに `/` を使用してください。

## ストリーミングの仕組み

`CalculatorController.calculate` は `@McpTool` メソッドです。その
`McpSyncNotifier` パラメーターによって、Spring AIにレスポンスをストリーミングするよう指示します。
`notifier.progress` は、ツールが
最終的なMCP結果を返す前に進捗通知を送信します。SDKがHTTPのフレーミングとリクエストメタデータを処理します。

クライアントはサーバーを検出し、次を呼び出します:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

次のように表示されます: `Calculating: 7.0 mul 5.0`, `Calculation complete`、そして最終的な
を含むツール結果が表示されます。すべての結果には `35.0`が含まれます。 `resultType`.

## 操作とエラー

この `calculate` ツールには、数値の `a`、数値の `b`、および `op` 文字列が必要です:
`add`, `sub`, `mul`、または `div`。ゼロ除算と不明な操作は、
成功した結果ではなくツールエラーを生成します。 `NaN`.

## テスト

`mvn clean verify` サーバーのテストでは、ランダムなローカルポートを割り当て、
公式SDKクライアントを実行します。サーバーの検出、ツール一覧、4つのすべての操作、
順序どおりの進捗イベント、エラーケース、空のリソース/／プロンプト一覧を確認します。
認証情報や外部サービスは必要ありません。

サーバーを実行した状態で、コマンドラインからツールを確認します:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

プロトコルのバージョンを明示することで、Inspectorが臨時の
ターゲットに対して使う古いデフォルト設定を回避できます。最終的なツールの内容は `35.0`.

クライアントは `127.0.0.1:8080` を固定エンドポイントとして使用します。ポート8080が
使用中の場合、自分が管理する別のサービスであれば停止してから、サーバーを起動してください。停止するには、
各アプリケーションを、それを起動したターミナルでCtrl+Cを押して終了します。

## トラブルシューティング

クライアントが接続できない場合は、サーバーが次のポートで実行されていることを確認してください:
`127.0.0.1:8080`。Mavenコマンドが見つからない場合は、Maven 3.9.16をインストールし、
パスに追加されていることを確認してください。

## 理解度チェック

クライアントが進捗通知を受け取るのはいつですか？リクエストの処理中、
最終的なツール結果が返される前です。

## まとめ

サーバーはツール結果を返す前に進捗通知をストリーミングします。

## 次のステップ

続けて [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->