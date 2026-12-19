# .NET Streamable HTTP サーバー

このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) に対応する公式 C# SDK 2.4.1 を対象としています。

Streamable HTTP を使ってローカルの計算機サーバーを実行します。

## 学習内容

HTTP サーバーの加算ツールを見つけて呼び出す方法を学びます。

## 前提条件

次のバージョンを使用してください。 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ランタイム 10.0.15) および [Node.js 26.14.0 LTS](https://nodejs.org/) (Inspector 2.18.0 用).
以下のコマンドは、このディレクトリから実行してください。
次の内容を確認してください。 [Streamable HTTP のレッスン](../../README.md).

SDK はステートレスなリクエストを `server/discover`で処理します。リクエストごとのバージョンおよび機能メタデータと、 `resultType` フィールドを使用します。現在の HTTP クライアントは `Mcp-Method` およびツール呼び出しの場合は `Mcp-Name`を送信します。初期化ハンドシェイクやプロトコルセッションはありません。

## -1- 依存関係をインストールする

```bash
dotnet restore
```

## -2- サンプルを実行する

```bash
dotnet run
```

サーバーはデフォルトで `127.0.0.1:3001` にバインドし、Streamable
HTTP 経由で MCP を提供します。アドレスは `/mcp`です。デフォルトの Host 許可リストで許可されるのはループバック名と
アドレスのみです。 `Origin` ヘッダーのないリクエストは受け付けられます。指定された
`Origin` は、リクエストのスキームとオーソリティに完全に一致する必要があります。このローカル
デモには認証がありません。リモートに公開する前に HTTPS と認可を追加し、デプロイ先のホスト名に合わせて
`AllowedHosts` を設定してください。

## -3- サンプルをテストする

以下のコマンドを実行する前に別のターミナルを起動し、 (サーバーが引き続き実行中であることを確認してください).

サーバーを1つ目のターミナルで実行した状態で、別のターミナルを開き、次のコマンドを実行します。

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

これにより、サンプルをテストできるビジュアルインターフェースを備えた Web サーバーが起動します。

> トランスポートの種類として **Streamable HTTP** を選択し、URL を `http://127.0.0.1:3001/mcp`.

に設定します。サーバーに接続したら、次の操作を行います。 

- ツールを一覧表示し、 `add_numbers`を引数 2 と 4 で実行してみてください。結果には 6 が表示されます。

> [!NOTE]
> C# の# メソッドは `AddNumbers`と呼ばれます。MCP C## SDK はこれを snake_case snake_case `add_numbers`.

### CLI モードでのテスト

次のコマンドを実行すると、CLI モードで直接起動できます。

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

一覧には `add_numbers` 整数の入力値 `a` と `b`が含まれているはずです。完全な
レスポンスには `resultType`, `ttlMs`と `cacheScope`.

ツールを呼び出すには、次のように入力します。

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

ツールの結果には `3`.

> [!TIP]
> について詳しくは、 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### プロトコルの自動テスト

リポジトリ全体をクローンした状態で、 [.NET のテスト手順](../../../tests/dotnet/README.md)に従ってください。このテストスイートでは、検出、一覧表示、 `add_numbers`、未サポートのバージョンに対するエラー、HTTP メタデータヘッダー、プロトコルセッションが存在しないこと、信頼されていないオリジン、許可リストにないホスト、単独の GET ストリームが拒否されることを確認します。

npm レジストリに固定バージョンの Inspector がない場合は、リンク先の
テスト手順でソースからのビルド方法を説明しています。
`--protocol-era modern` を指定して、CLI の従来のデフォルト値が使われないようにしてください。

## トラブルシューティング

Inspector が接続できない場合は、サーバーがポート 3001 で実行されていること、また
上記のエンドポイントを使用する Streamable HTTP が選択されていることを確認してください。

## 理解度チェック

このループバックデモでは呼び出し元を認証しますか？いいえ。リモートから利用できるようにする前に、適切な認可
とデプロイ時の制御を追加してください。

## まとめ

ローカルサーバーは Streamable HTTP 経由で計算機ツールの呼び出しを処理します。

## 次のステップ

次は [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->