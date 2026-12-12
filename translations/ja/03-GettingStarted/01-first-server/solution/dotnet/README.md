# 最初の .NET サーバー

このレッスンは [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) に準拠し、公式の C# SDK 2.4.1 を使用します。

加算ツールを公開するローカル .NET サーバーを実行します。

## 学習内容

サーバーを stdio 経由で起動し、そのツールを確認します。

## 前提条件

以下を使用してください： [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ランタイム 10.0.15)。Inspector 2.18.0 を使用するには、 [Node.js 26.14.0 LTS](https://nodejs.org/).
以下のコマンドは、このディレクトリから実行してください。
「 [最初のサーバーのレッスン](../../README.md).

SDK は `server/discover`、リクエストごとのバージョンおよび機能のメタデータと `resultType` フィールドを処理します。自動テストではプロトコルのバージョンを固定しているため、古いハンドシェイクに暗黙的にフォールバックすることはありません。

## -1- 依存関係をインストールする

```bash
dotnet restore
```

## -2- サンプルを実行する

```bash
dotnet run
```

停止するには `Ctrl+C` を押します。

## -3- サンプルをテストする

Inspector はサーバーの独自のインスタンスを起動するため、手順 2 で起動したサーバーを実行したままにする必要はありません。次のコマンドを実行してください：

まずビルドしてから、コンパイル済みのサーバーを起動してください。これにより、パッケージの復元やビルド出力がプロトコルに干渉するのを防げます：

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

サンプルをテストできるビジュアルインターフェースを備えた Web サーバーが起動します。

サーバーが接続されたら、ツールの一覧表示を試し、 `add`を実行してください。引数に 2 と 4 を指定すると、結果に `Sum 6` が表示されます。

### CLI モードでのテスト

次のコマンドを実行すれば、CLI モードで直接起動できます：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

一覧には `add` と、その整数引数である `a` および `b`が含まれているはずです。完全な
レスポンスには、次のようなプロトコルフィールドが含まれます： `resultType`, `ttlMs`、および
`cacheScope`。サーバーのログが stderr に出力される場合もあります。

> [!NOTE]
> C# メソッドが呼び出されます `Add`が、MCP C# SDK ではツール名が snake_casesnake_case で公開されるため、ツール名は `add`.

ツールを呼び出すには、次のように入力します：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

ツールの結果には `Sum 3`.

> [!TIP]
> について詳しくは、 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 自動プロトコルテスト

リポジトリ全体をクローンした状態で、 [.NET のテスト手順](../../../tests/dotnet/README.md)に従ってください。この手順では、このサーバーをビルドし、検出、ツールの一覧表示、 `add`およびサポートされていないプロトコルバージョンの拒否を確認します。

npm レジストリに固定バージョンの Inspector がない場合は、リンク先の
テスト手順で、ソースからビルドする方法を説明しています。次の設定を維持してください：
`--protocol-era modern` CLI の従来のデフォルト値を避けるためです。

## トラブルシューティング

Inspector がサーバーを起動できない場合は、 `dotnet build` が完了していること、および
コンパイル済み DLL が上記のパスに存在することを確認してください。

## 理解度チェック

Inspector の起動前にビルドするのはなぜですか？コンパイル済みのサーバーを起動すると、
ビルド出力が stdio プロトコルのストリームに混入するのを防げます。

## まとめ

Inspector がサーバーを起動し、stdio 経由で加算ツールを呼び出します。

## 次のステップ

続けて、 [最初のクライアントを作成しましょう](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->