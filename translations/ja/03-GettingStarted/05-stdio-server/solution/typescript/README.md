# TypeScript stdioサーバー

このレッスンが対象とするのは [2026-07-28版MCP仕様です](https://modelcontextprotocol.io/specification/2026-07-28).

標準入力と標準出力を介して通信するローカルMCPサーバーを実行します。
ホストはサーバーをサブプロセスとして起動し、構造化されたJSON-RPC
リクエストとレスポンスをこれらのストリーム経由でやり取りします。

## 学べること

stdioトランスポートを使ってツールを検出し、呼び出します。

## 前提条件

Node.js 26.14.0 LTSとモジュール型SDK 2.4.0を使用します。
このサンプルは [stdioレッスンに付属しています](../../README.md).

## セットアップと実行

このディレクトリで実行します:

```sh
npm ci
npm run build
npm run inspector
```

Inspectorで新しいプロトコル世代を選択します。CLIのみで確認する場合:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

ツール一覧には `add`, `multiply`, `get_greeting`および `get_server_info`.
たとえば、 `add` に `a` を `2` に設定し、 `b` を `3` に設定すると、次を返します
`2 + 3 = 5`.

パッケージレジストリでInspector 2.18.0が見つからない場合は、
[ソースからビルドする手順](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
を使うと、CLIのみで代替できます。

次を呼び出します: `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`および `get_server_info()`.
`serveStdio(createServer)` はディスカバリーと最新のリクエストエンベロープを処理します
(各リクエストに付随する情報)。SDKはワイヤー `resultType`
とキャッシュのフィールドを追加して、応答の完全性と再利用を示します。呼び出し側は
MCPセッションを初期化しません。起動時の診断情報はstderrに出力され、stdoutには出力されません。

`npm start` はJSON-RPC入力を待ち受け、HTTPポートを開きません。ホストは
通常、このプロセスを自ら起動します。ディスカバリーに対応するホストを使用し、 `2026-07-28`
のバージョンを固定して、SDKの既定値を前提にしないでください。

## トラブルシューティング

Inspectorでサーバーを起動できない場合は、 `npm ci` と `npm run build`
がこのディレクトリで完了していることを確認してから、再試行してください。

## 理解度チェック

次の質問です: `npm start` はHTTPポートを開きますか？いいえ。サーバーはstdioメッセージを待ち受けます。

## まとめ

MCPホストはサーバーをサブプロセスとして起動し、stdio経由でメッセージをやり取りします。

## 次のステップ

次は [Streamable HTTPに進みます](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->