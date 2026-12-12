# TypeScript実践サーバー

このレッスンでは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Node.jsを使用し `26.14.0`, `@modelcontextprotocol/server` `2.4.0`、Zodも使用します
`4.6.7`。これは、所要時間が
[実践的な実装レッスン](../../README.md)で、目安は60～120
分（セットアップとダウンロードを除く）です。基本的なTypeScriptとMCPツールの知識が必要です。
サーバーを構築して実行し、型付きツールとリソースを動作させ、
どの応答がシミュレートされたものかを確認します。
SDKはサーバーの構築に使うライブラリです。リソーステンプレートは、
変数部分を含むアドレスを定義し、バリデーションはツール引数の型を検証します。
モニタリングイベントとは、何が起きたかを記録するためにプログラムが出力するメッセージです。

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) 型付きツールの登録、バリデーション、
モニタリングイベント、および `test://{query}` リソーステンプレートを示します。その `demo-model`
補完と検索結果はシミュレートされたもので、プロバイダーの認証情報は
不要です。補完オプションは、実際のストリーミングやモデル
生成の実装を意味するものではありません。

## インストール、ビルド、実行

このディレクトリで次を実行します。

```powershell
npm ci
npm run build
npm start
```

サーバーは、標準入力/出力 (stdio)経由でクライアントを待ち受けます。これは
`serveStdio` を使って現在のプロトコルを開始し、古い接続開始要求を拒否します。
ログは標準エラー出力 (stderr)に出力され、標準出力 (stdout),
にはプロトコルメッセージが出力されます。
Ctrl+Cを押して停止します。Inspectorを使わずに動作を確認するには、サーバーを停止して、
以下の共通テストを実行してください。テストはそれぞれ独自のサーバーを起動します。

## 両方のNode実装をテストする

共通テストスイートは
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
にあります。クライアントの依存関係もインストールしてください。

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

ディスカバリーを使うと、クライアントはサーバーが対応している機能を把握できます。4つのテストでは、
両方のサーバーを起動し、ディスカバリー、ツールとリソースの操作、無効なモデル、
および未対応バージョンを確認します。また、
結果とキャッシュのメタデータも検査します。キャッシュメタデータは、結果を
保存して再利用できるかどうかを示します。
テストが4件成功し、失敗がないことを確認してください。依存関係が不足している場合は、
両方のディレクトリで `npm ci` が正常に完了したことを確認してください。ビルドがない場合は、
`npm run build` このディレクトリで再実行してください。

## コンパイル済みサーバーを確認する

まず、 [Inspector CLIのセットアップ](../../README.md#inspector-cli-setup) に従ってください。

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

このサンプルにはHTTPリスナーもOAuth実装もありません。OAuthは、サービスへのアクセスを許可するための
フレームワークです。このサブプロセスのトランスポートを、認証なしのリモートサービスとして
公開しないでください。

## 確認して次へ進む

型付きの `completion` 登録を [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
モデルに接続せずに、何を返しますか？

サーバーは型付きツール登録を使用し、入力を検証します。補完結果と
リソースの結果はシミュレートされたもので、プロバイダーには接続しません。
[レッスンの演習に戻る](../../README.md#exercise) または
[ページネーションを試す](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->