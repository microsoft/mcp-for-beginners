# このサンプルを実行する

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このサンプルでは公式Rust SDKを使用します `rmcp` 3.12.1.

モデルをローカルの計算機サーバーに接続するクライアントを実行します。

## 学べること

モデルにツールを選択させ、最終回答のためにツールの結果を返します。

## 前提条件

Rust 1.100.1 (エディション2024)を使用してください。詳細は [公式インストールガイド](https://www.rust-lang.org/tools/install).
同階層にあるRustサーバーとMicrosoft
Foundryモデルのデプロイを含む、リポジトリ全体のクローンを使用してください。コマンドはこのディレクトリから実行します。プロバイダーへのリクエストには料金が
発生する場合があります。
固定の算術プロンプトとツール定義がプロバイダーに送信されます。また、モデルがツールを選択した場合は、
ツールの結果も送信されます。プロンプトを変更する場合は、機密情報を含まない例を
使用してください。

クライアントはAzure OpenAI
v1エンドポイントを通じて、デプロイ済みのMicrosoft Foundryモデルを呼び出します。

> [!NOTE]
> に渡す値は `model` Foundryのデプロイ名であり、必ずしも
> 基盤となるモデル名とは限りません。

## -0- Microsoft Foundryを構成する

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- サンプルをビルドする

```bash
cargo build --locked
```

## -2- サンプルを実行する

```bash
cargo run --locked
```

クライアントは、次の場所から計算機MCPサーバーを起動します: `01-first-server/solution/rust`
自体 (を使って `cargo run`)、ツール一覧を取得し、デプロイ済みモデルに
2つの数値を加算させます。モデルが `add`を選択すると、クライアントは実行前に、提案された
名前と引数を表示して承認を求めます。実行するには `y` と入力します
。それ以外の回答を入力した場合、または対話型ターミナルなしで実行した場合は、呼び出しが拒否されます。
承認したからといって、ツールが安全であるとは限りません。承認された場合、クライアントは
結果をモデルに送り返し、最終回答を表示します。文面やモデルの動作は
異なる場合があります。出力は次のようになります。

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

MCP接続では `server/discover` を使用し、初期化ハンドシェイクは行いません。
SDKは、すべてのリクエストにバージョン情報とクライアント機能を付加します。

## -3- クラウド認証情報なしでテストする

```bash
cargo test --locked
```

このテストでは、モデルエンドポイントのローカルモックと実際のRust MCPサーバーを使用します。
入力が対話型でない場合に、モデルが選択したツールが拒否されることを確認します。
承認、拒否、空の回答を使って承認ヘルパーもテストします。
Azureを呼び出すことも、キーを必要とすることもありません。Foundryを実際に
実行するには、自分のデプロイと認証情報が必要です。

## 学んだこと

MCPツールスキーマをモデルの関数定義に変換し、ツールの結果をモデルに返します。

## トラブルシューティング

サーバーが起動しない場合は、クローン全体に同階層のRust
サーバーが含まれていることを確認してください。プロバイダーのエラーが発生する場合は、同じターミナルでエンドポイント、デプロイ、キーを確認してください。
キーは共有しないでください。

## 理解度を確認する

は `cargo test` クラウドモデルに接続しますか？いいえ。ローカルのモデルモックを使用します。

## まとめ

クライアントはモデルが選択したツールを実行し、その結果をモデルに返します。

## 次のステップ

次は [VS Codeでサーバーを使用する手順に進みましょう](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->