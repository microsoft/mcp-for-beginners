# .NET Streamable HTTP サーバー

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 公式のC# SDK 2.4.1を対象にします。

Streamable HTTPを使ってローカルの計算機サーバーを実行します。

## 学習内容

HTTPサーバーの加算ツールを検出して呼び出す方法を学びます。

## 前提条件

以下を使用してください。 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ランタイム 10.0.15) および [Node.js 26.14.0 LTS](https://nodejs.org/) (Inspector 2.18.0用).
以下のコマンドは、このディレクトリから実行してください。
以下を確認してください。 [Streamable HTTPのレッスン](../../README.md).

SDKはステートレスなリクエストを次の情報とともに処理します。 `server/discover`、リクエストごとのバージョンおよび機能メタデータ、ならびに `resultType` フィールドを使用します。現在のHTTPクライアントは `Mcp-Method` を送信し、ツール呼び出しでは `Mcp-Name`を送信します。初期化ハンドシェイクやプロトコルセッションはありません。

## -1- 依存関係をインストールする

```bash
dotnet restore
```

## -2- サンプルを実行する

```bash
dotnet run
```

サーバーはデフォルトで `127.0.0.1:3001` にバインドし、MCPをStreamable
HTTPで `/mcp`提供します。デフォルトのHost許可リストでは、ループバック名と
アドレスのみが許可されます。 `Origin` ヘッダーがないリクエストは受け付けられます。指定された場合は、
`Origin` がリクエストのスキームとオーソリティに完全に一致する必要があります。このローカル
デモには認証機能がありません。HTTPSと認可を追加し、リモートに公開する前に
`AllowedHosts` デプロイ先のホスト名を設定してください。

## -3- サンプルをテストする

以下を実行する前に、別のターミナルを起動して (サーバーが実行中であることを確認してください).

サーバーを1つのターミナルで実行したまま、別のターミナルを開いて次のコマンドを実行します。

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

これにより、サンプルをテストできるビジュアルインターフェイスを備えたWebサーバーが起動します。

> 選択します。 **Streamable HTTP** をトランスポートの種類として選び、URLに `http://127.0.0.1:3001/mcp`.

サーバーに接続したら、次の操作を行います。 

- ツールを一覧表示し、 `add_numbers`を引数2と4で実行すると、結果に6が表示されます。

> [!NOTE]
> C# メソッド名は `AddNumbers`と呼ばれます。MCP C# SDKはこれを snake_case 形式で公開します。 `add_numbers`.

### CLIモードでのテスト

次のコマンドを実行すると、CLIモードで直接起動できます。

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

一覧には `add_numbers` 整数の入力 `a` および `b`が含まれているはずです。完全な
レスポンスには `resultType`, `ttlMs`と `cacheScope`.

も含まれます。

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

ツールの結果には `3`.

> [!TIP]
> について詳しくは、 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 自動プロトコルテスト

リポジトリ全体をクローンした場合は、 [.NETのテスト手順](../../../tests/dotnet/README.md)に従ってください。テストスイートでは、検出、一覧表示、 `add_numbers`未対応バージョンのエラー、HTTPメタデータヘッダー、プロトコルセッションが存在しないこと、信頼されていないオリジン、許可リストにないホスト、および単独のGETストリームの拒否を確認します。

npmレジストリに固定されたInspectorリリースがない場合は、リンク先の
テスト手順にソースからのビルド方法が記載されています。
`--protocol-era modern` を指定して、CLIの古いデフォルト値が使われないようにしてください。

## トラブルシューティング

Inspectorが接続できない場合は、サーバーがポート3001で実行されていること、また
上記のエンドポイントを使ってStreamable HTTPを選択したことを確認してください。

## 理解度チェック

このループバックデモでは呼び出し元を認証しますか？いいえ。適切な認可を追加し、
リモートで利用可能にする前にデプロイ時の制御を設定してください。

## まとめ

ローカルサーバーはStreamable HTTP経由で計算機ツールの呼び出しを処理します。

## 次のステップ

次に、 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->