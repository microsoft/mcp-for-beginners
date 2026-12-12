# このサンプルを実行する

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このクライアントは大規模言語モデル (LLM) をプロバイダーから利用します。次の項目を列挙し、
MCPサーバーのツールをモデルに渡し、モデルが選択したツールを呼び出します。

## 学習内容

MCPツールの定義をモデルに渡し、モデルが選択したツールを実行します。

## 前提条件

以下が必要です。 [Node.js](https://nodejs.org/) 26.14.0 LTSと、
Microsoft Foundry (Azure OpenAI)でのモデルデプロイメントが必要です。サポート対象のNode.js LTSリリースを使用してください。
以下のコマンドはこのディレクトリで実行してください。プロバイダーへのリクエストには料金が発生する場合があります。

## -1- 依存関係をインストールする

```bash
npm ci
```

## -2- Microsoft Foundryを構成する

オフラインで確認するには、 `npm test`を実行します。サンプルをビルドし、localhost上のモデル
エンドポイントをモックし、承認と非対話型の拒否をテストします。これは
実際のMicrosoft Foundryデプロイメントを検証するものではありません。

次のようなアクティブなモデルを `gpt-5.1` Microsoft Foundryにデプロイし、次を設定します。

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

PowerShellでは、同じ値を次のように設定します。

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

プレースホルダーを自分の値に置き換えてください。 `AZURE_OPENAI_DEPLOYMENT` は
デプロイメント名です。モデル名とは異なる場合があります。キーをコミットしないでください。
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

クライアントはサーバーを起動し、 (`build/index.js`) 標準入力経由で通信し、
標準出力 (stdio) で完了すると終了します。次のような結果が表示されます。
モデルがツールを選択した場合は、その名前と引数を確認し、 `y` を入力して承認します。
拒否された場合、または非対話型の入力の場合は、安全側に倒して処理を中止します。モデルは
ツールを選択せずに応答する場合もあります。

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

このサンプルはツールの結果を表示しますが、その結果を最終回答のために
モデルに送り返すことはありません。ログにはツールの引数と結果が含まれるため、
機密性のない入力を使い、共有する前にログを確認してください。

## トラブルシューティング

クライアントが `AZURE_OPENAI_ENDPOINT` と
`AZURE_OPENAI_API_KEY` が必要だと報告した場合は、クライアントを実行するターミナルで両方を設定してください。デプロイメントが見つからない場合は、エンドポイントと
がFoundryのデプロイメントと一致しているか確認してください。
`AZURE_OPENAI_DEPLOYMENT` と

## 理解度チェック

オフラインテストでFoundryのデプロイメントが動作することを証明できますか？いいえ。テストでは
モデルのエンドポイントをモックしており、クラウドの認証は確認しません。

## まとめ

モデルがツールを選択し、MCPクライアントがそれを実行します。

## 次のステップ

次は、 [VS Codeでサーバーを使用する](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->