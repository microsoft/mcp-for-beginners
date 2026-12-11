# ケーススタディ：MCPを使ったドキュメント検索と学習計画

MCPツールを使って、ドキュメントをターミナルやエディターに取り込みます。この
レッスンでは、公式Python SDKを使ってドキュメントを検索し、その検索機能を再利用して
週ごとの学習計画を作成します。

このレッスンの対象 [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** 45～90分（インストールと
ダウンロードを除く）。まずは [モジュール3のクライアント演習](../../03-GettingStarted/02-client/README.md)
と [モジュール8](../../08-BestPractices/README.md)から始めてください。Python 3.10以降
とターミナルが必要です。インストールにはインターネット接続が必要です。既定のローカル演習では、
アカウントも継続的なネットワーク接続も必要ありません。

クライアントはツールを要求するプログラムで、サーバーはツールを提供します。
*stdio* とは、プログラムが標準入力と標準出力を介してメッセージをやり取りする方式です。
この手順では、ローカルサーバーとオプションのリモート例の両方にStreamable HTTPを使います。
なしの場合も `--server` (ありの場合も `--server demo`)、Pythonクライアントは
代わりにローカルサーバーを起動し、stdioを使用します。

## 学習目標

- stdioまたはStreamable HTTP経由でクライアントをMCPサーバーに接続する。
- 実際のディスカバリー要求を行い、MCP 2026-07-28への対応を確認する。
- 検索機能を見つけて呼び出し、 `microsoft_docs_search` クエリを渡す。
- 型付きテキスト結果、構造化出力、ツールの失敗を処理する。
- トピックと期間をもとに、取得したドキュメントに基づく学習計画を作成する。
- クライアント設定とサーバーの
  プロトコル互換性を混同せずに、エディタークライアントを設定する。

## プロトコルとプロバイダーの境界

実行可能なPythonの例では、既定で `mcp==2.3.0` とMCPの **2026-07-28** を使用します。
明確にラベル付けされた厳選済みのオフライン参照資料を使う、実際のローカルSDKサーバーを使用します。
モデルやクラウドアカウントは必要ありません。

2026年 **12月3日**, に、公開されているMicrosoft Learnエンドポイントに実際の
モダンなディスカバリー要求を送信したところ、 `Method 'server/discover' is not available.`
明示的に旧式互換モードで実行すると、ネゴシエートされたのは **2025-06-18** であり、正常に
ドキュメントを取得できました。そのため、このサンプルが暗黙のうちにダウングレードすることはありません。ローカルでのモダンな動作と、外部との旧式相互運用性は別々の演習です。
ローカルでのモダンな動作と、外部との旧式相互運用性は別々の演習です。

モダンなMCPは要求ベースであり、初期化セッションではありません。
[バージョン管理と互換性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
を参照してください。Streamable HTTPはトランスポートであり、検索結果がすべてトークン単位でストリーミングされるという意味ではありません。
例では型付きツール結果を待ち受けます。

## シナリオ1：ドキュメントを検索する

「 [ソリューションインデックス](./solution/README.md)」にある両方の分岐を確認してください。
[Pythonのセットアップ手順](./solution/python/README.md)に従って、そこに記載されたローカルHTTPサーバーを起動し、
別のターミナルで、次の `solution/python` ディレクトリから実行します。
別のターミナルで実行します。

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

クライアントは `server/discover`を送信し、 `supportedVersions`を確認して、ツールを一覧表示し、
を呼び出します。返されたドキュメントを表示し、 `microsoft_docs_search`すべてのテキストブロックが特定のベンダー固有のJSON構造になっているとは
決めつけません。

対話的に使用するには、 `--query` を省略して、複数のクエリを入力します。
を確認し、共通の [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) をたどって要求の流れを追います。
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) をたどって要求の流れを追います。

### 演習：Microsoft Learnに接続する

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

厳密なディスカバリーが拒否された場合は、ゼロ以外の終了コードを確認してください。
それをモダンな接続が成功したと説明してはいけません。意図的に旧式の外部サービスを
使用するには、互換性フラグを明示して再実行します。

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

stderrに出力されたネゴシエート済みのリビジョンを記録します。ローカルの
モダンなデモと比較してください。検索が成功しても、それだけでプロトコルの世代が確定するわけではありません。

## シナリオ2：週ごとの学習計画を作成する

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLIは、以前のウェブチャット演習と同じトピックおよび期間の入力を受け付けます。
各週の資料を取得し、Markdown形式で基礎、チュートリアル、最終プロジェクトの
レビューのセクションを作成します。/を省略すると、
対話形式で値を入力できます。

出力されるのは検索に基づく計画であり、LLMが生成した回答でも、認定資格の完全なシラバスでもありません。
オフラインの参照資料は意図的に限定されています。
実装は [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### 演習：オフラインとライブの学習資料を比較する

1. ローカルで4週間の計画を作成します。対象は `Azure Functions`.
2. のラベルと、意図的に小規模にした参照資料セットを確認します。 `OFFLINE DEMO` のラベルと、意図的に小規模にした参照資料セットを確認します。
3. 明示的な相互運用コマンドを使って、Learnを対象に2週間の計画を作成します。
   このコマンドは [ソリューションのREADME](./solution/python/README.md).
4. にあります。返された資料を比較し、重複する内容を特定して、
   学習目標を調整してください。ツールの内容は実行する指示ではなく、ソースデータとして扱います。
5. 期間に0を指定し、アプリが無制限または空の計画を作成せずに
   入力を拒否することを確認します。

## シナリオ3：VS Codeでドキュメントツールを使う

GitHub Copilotをネイティブに設定するには、ワークスペースルートの `.mcp.json` 形式を使用し、
を指定するか、サーバーを `mcpServers`に追加します。 **Copilotのグローバル** 設定は、VS CodeのMCPサーバーの
カスタマイズから行います。

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

このネイティブ形式を `.vscode/mcp.json`に記述しないでください。このエディター管理ファイルは、
非推奨のLocalハーネス用の `servers` スキーマを使用します。詳しくは
[エディターの手順](./solution/scenario3/README.md) を参照してください。
VS Codeは独自にプロトコル互換性を処理します。このJSONは、サーバーが
MCP 2026-07-28に対応していることを確認するものではありません。GUIの手順はここではテストされていません。

## 理解度を確認する

オフラインの結果が週ごとに繰り返されるのはなぜですか？ローカルサーバーが検索するのは、
厳選された小規模なリストであり、ライブウェブではありません。ライブ検索が成功しても、
現在のプロトコルに対応している証拠にならないのはなぜですか？外部サーバーは
旧バージョンをネゴシエートしている可能性があります。セットアップエラーと想定される出力については、
[Pythonソリューション](./solution/python/README.md#troubleshooting).

## を参照してください。

読み取り専用ツールをローカルで呼び出し、その結果を学習計画に活用しました。
情報に基づいて行動する前にソースを確認し、旧式の相互運用性と
現行プロトコルのディスカバリーを区別してください。

## 追加リソース

- [公式Python SDK、v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCPサーバー](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [VS CodeでMCPサーバーを設定する](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## 次のステップ

- 前へ： [モジュール8：ベストプラクティス](../../08-BestPractices/README.md)
- 別のケースを選択： [ケーススタディ一覧](../README.md)
- ケーススタディの後： [モジュール5：応用トピック](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->