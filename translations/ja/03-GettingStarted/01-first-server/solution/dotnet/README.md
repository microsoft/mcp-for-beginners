# .NET 初のサーバー

このレッスンは [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) および公式の C# SDK 2.4.1 を対象としています。

加算ツールを公開するローカルの .NET サーバーを実行します。

## 学習内容

stdio 経由でサーバーを起動し、そのツールを確認します。

## 前提条件

次を使用してください。 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ランタイム 10.0.15)。Inspector 2.18.0 には、次をインストールしてください。 [Node.js 26.14.0 LTS](https://nodejs.org/).
以下のコマンドはこのディレクトリで実行してください。
次の内容を確認してください。 [最初のサーバーのレッスン](../../README.md).

SDK は `server/discover`リクエストごとのバージョンと機能のメタデータ、および `resultType` フィールドを処理します。自動テストではプロトコルのバージョンを固定しているため、古いハンドシェイクにひそかにフォールバックすることはありません。

## -1- 依存関係をインストールする

```bash
dotnet restore
```

## -2- サンプルを実行する

```bash
dotnet run
```

このサーバーは stdio トランスポートを使用します。stdin でクライアントを待ち受け、ログメッセージを stderr に書き込みます。停止するには `Ctrl+C` を押してください。

## -3- サンプルをテストする

Inspector は独自のサーバーインスタンスを起動するため、手順 2 で起動したサーバーを実行し続ける必要はありません。次のコマンドを実行してください。

まずビルドしてから、コンパイル済みのサーバーを起動してください。これにより、パッケージの復元やビルド出力がプロトコルに干渉するのを防げます。

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

これにより、サンプルをテストできるビジュアルインターフェースを備えた Web サーバーが起動します。

サーバーが接続されたら、ツールの一覧を取得し、次を実行してみてください。 `add`。引数に 2 と 4 を指定すると、結果に `Sum 6` が表示されます。

### CLI モードでのテスト

次のコマンドを実行すると、CLI モードで直接起動できます。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

一覧には `add` と、その整数引数 `a` および `b`が含まれます。完全な
応答には、次のようなプロトコルフィールドが含まれます。 `resultType`, `ttlMs`、および
`cacheScope`。サーバーログが stderr に表示されることもあります。

> [!NOTE]
> C# メソッドが呼び出されます `Add`が、MCP C# SDK ではツール名が snake_caseで公開されるため、ツール名は `add`.

ツールを呼び出すには、次を入力してください。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

ツールの結果には次が含まれます。 `Sum 3`.

> [!TIP]
> 詳細は [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### プロトコルの自動テスト

リポジトリ全体をクローンした場合は、次の手順に従ってください。 [.NET のテスト手順](../../../tests/dotnet/README.md)。これらの手順ではこのサーバーをビルドし、検出、ツールの一覧表示、 `add`、および未対応のプロトコルバージョンの拒否を確認します。

npm レジストリに指定バージョンの Inspector がない場合は、リンク先の
テスト手順に、ソースからビルドする方法が記載されています。
`--protocol-era modern` を指定して、CLI の従来のデフォルト値が使われないようにしてください。

## トラブルシューティング

Inspector がサーバーを起動できない場合は、次を確認してください。 `dotnet build` が完了しており、
上記のパスにコンパイル済み DLL が存在すること。

## 理解度チェック

なぜ Inspector の起動前にビルドするのでしょうか？コンパイル済みのサーバーを起動すれば、
ビルド出力が stdio プロトコルのストリームに混入するのを防げます。

## まとめ

Inspector はサーバーを起動し、stdio 経由でその加算ツールを呼び出します。

## 次のステップ

次に進みましょう。 [最初のクライアント](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->