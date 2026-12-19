# このサンプルを実行する

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このクライアントはプロバイダーの大規模言語モデル (LLM) を使用し、次の処理を行います。
MCPサーバーのツールを一覧表示してモデルに渡し、モデルが選択したツールを呼び出します。

## 学べること

MCPツールの定義をモデルに渡し、選択されたツールを実行する。

## 前提条件

次のものが必要です: [Node.js](https://nodejs.org/) 26.14.0 LTSと、
Microsoft Foundry (Azure OpenAI)をモデルのデプロイ先として使用してください。サポートされているNode.js LTSリリースを使用してください。
以下のコマンドはこのディレクトリから実行してください。プロバイダーへのリクエストには料金が発生する場合があります。

## -1- 依存関係をインストールする

```bash
npm ci
```

## -2- Microsoft Foundryを構成する

オフラインで確認するには、次を実行します `npm test`。サンプルをビルドし、モデルの
エンドポイントをlocalhost上でモックして、承認と非対話型の拒否をテストします。これは
Microsoft Foundryへの実際のデプロイを検証するものではありません。

たとえば、次のようなアクティブなモデルを `gpt-5.1` Microsoft Foundryにデプロイしてから、次を設定します:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

PowerShellでは、同じ値を次のように設定します:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

プレースホルダーを自分の値に置き換えてください。 `AZURE_OPENAI_DEPLOYMENT` は
デプロイ名であり、モデル名とは異なる場合があります。キーをコミットしないでください。
プロバイダーにはプロンプトとツールの説明が送信されます。機密性のない
例を使用し、プロバイダーのデータ取り扱いポリシーを確認してください。

## -3- サンプルをビルドする

```bash
npm run build
```

## -4- クライアントを実行する

```sh
npm run client
```

クライアントはサーバーを起動し、 (`build/index.js`) 標準入力および
標準出力 (stdio) を介して通信し、処理が完了すると終了します。次のような結果が表示されます:
モデルがツールを選択した場合は、その名前と引数を確認し、 `y` を入力して
承認してください。拒否された場合や非対話型の入力の場合は、安全側に失敗します。モデルは
ツールを選択せずに応答することもあります。

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

このサンプルはツールの結果を出力しますが、その結果をモデルに送り返して
最終回答を生成することはありません。ログにはツールの引数と結果が含まれるため、
機密性のない入力を使用し、共有する前にログを確認してください。

## トラブルシューティング

クライアントが `AZURE_OPENAI_ENDPOINT` および
`AZURE_OPENAI_API_KEY` が必要だと報告する場合は、クライアントを実行するターミナルで両方を設定してください。デプロイが見つからない場合は、エンドポイントと
デプロイが見つからない場合は、エンドポイントと
`AZURE_OPENAI_DEPLOYMENT` がFoundryのデプロイと一致していることを確認してください。

## 理解度チェック

オフラインテストでFoundryへのデプロイが動作することを証明できますか? いいえ。モデルの
エンドポイントをモックしており、クラウド認証は確認しません。

## まとめ

モデルがツールを選択し、MCPクライアントがそれを実行します。

## 次のステップ

次は、 [VS Codeでサーバーを使用する](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->