# TypeScript実践サーバー

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Node.jsを使用 `26.14.0`, `@modelcontextprotocol/server` `2.4.0`し、Zod
`4.6.7`。これは次の
[実践的な実装レッスン](../../README.md)（所要時間は60～120
分です。セットアップとダウンロードの時間は含みません。TypeScriptとMCPツールの基本知識が必要です。
サーバーを構築して実行し、型付きツールとリソースを操作して、
どの応答がシミュレーションなのかを確認します。
SDKはサーバーの構築に使うライブラリです。リソーステンプレートは、
変数部分を含むアドレスを定義し、バリデーションはツール引数の型を確認します。
監視イベントとは、何が起きたかを記録するためにプログラムが出力するメッセージです。

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) 型付きツールの登録、バリデーション、
監視イベント、および `test://{query}` リソーステンプレートを示します。その `demo-model`
補完機能と検索結果はシミュレーションであり、プロバイダーの認証情報は
不要です。補完オプションは、実際のストリーミングやモデル
生成の実装を意味するものではありません。

## インストール、ビルド、実行

このディレクトリで次を実行します：

```powershell
npm ci
npm run build
npm start
```

サーバーは標準入力/出力 (stdio)でクライアントを待ち受けます。サーバーは
`serveStdio` を使用して現在のプロトコルを開始し、古い接続の確立を拒否します。
ログは標準エラー出力 (stderr)に出力され、標準出力 (stdout),
にはプロトコルメッセージが出力されます。
Ctrl+Cを押して停止します。Inspectorを使わずに動作を確認するには、サーバーを停止して、
下記の共有テストを実行してください。テストが独自にサーバーを起動します。

## 両方のNode実装をテストする

共有テストスイートは
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
にあります。クライアントの依存関係もインストールしてください：

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

ディスカバリーにより、クライアントはサーバーがサポートする機能を確認できます。4つのテストでは、
両方のサーバーを起動し、ディスカバリー、ツールとリソースの操作、無効なモデル、
および未対応のバージョンを確認します。また、
結果とキャッシュのメタデータも確認します。キャッシュのメタデータは、結果を
保存して再利用できるかどうかを示します。
テストが4件成功し、失敗がないことを確認してください。依存関係が見つからない場合は、
両方のディレクトリで `npm ci` の実行が成功したことを確認してください。ビルドが見つからない場合は、
`npm run build` このディレクトリで再実行してください。

## コンパイル済みサーバーを調べる

まず [Inspector CLIのセットアップ](../../README.md#inspector-cli-setup) に従ってください：

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

このサンプルにはHTTPリスナーもOAuthの実装もありません。OAuthは、サービスへのアクセスを許可するための
フレームワークです。このサブプロセスの通信方式を、認証されていないリモートサービスとして
公開しないでください。

## 確認して次に進む

型付きの `completion` 登録箇所を [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
モデルに問い合わせずに実行すると、何が返されますか？

サーバーは型付きツール登録を使用し、入力を検証します。補完機能と
リソースの結果はシミュレーションであり、プロバイダーへの問い合わせは行われません。次に戻るには、
[レッスンの演習](../../README.md#exercise) を選ぶか、
[ページネーション](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->