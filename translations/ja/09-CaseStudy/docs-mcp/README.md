# ケーススタディ：MCPによるドキュメント検索と学習計画

MCPツールを使って、ドキュメントをターミナルやエディターに取り込みます。この
レッスンでは、ドキュメント検索に公式Python SDKを使用し、その
検索機能を再利用して週ごとの学習計画を作成します。

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** インストールと
ダウンロードを除き、45～90分です。まず [モジュール3のクライアント演習](../../03-GettingStarted/02-client/README.md)
と [モジュール8](../../08-BestPractices/README.md)から始めてください。Python 3.10以降が必要です
また、ターミナルも必要です。インストールにはインターネット接続が必要です。既定のローカル演習では
アカウントも継続的なネットワーク接続も必要ありません。

クライアントはツールを要求するプログラムで、サーバーはツールを提供します。
*stdio* は、プログラムが標準入力と標準出力を介してメッセージを交換することを意味します。
このチュートリアルでは、ローカルサーバーと任意の
リモート例です。オプションを指定せずに `--server` (または `--server demo`)を指定すると、Pythonクライアントは
ローカルサーバーを起動し、代わりにstdioを使用します。

## 学習目標

- stdioまたはStreamable HTTPを介してクライアントをMCPサーバーに接続する。
- 実際のディスカバリー要求でMCP 2026-07-28のサポートを確認する。
- 発見して呼び出す `microsoft_docs_search` クエリを指定して
- 型付きテキスト結果、構造化出力、ツールの失敗を処理する。
- トピックと期間から、取得したドキュメントに基づく学習計画を作成する。
- クライアント設定と
  サーバーのプロトコル互換性を混同せずに、エディタークライアントを構成する。

## プロトコルとプロバイダーの境界

実行可能なPythonの例では、 `mcp==2.3.0` およびMCP **2026-07-28** を既定で使用します。
明確に表示された、厳選済みのオフライン参照セットを備えた実際のローカルSDKサーバーを使用します。
モデルもクラウドアカウントも必要ありません。

2026年 **12月3日**, には、公開Microsoft Learnエンドポイントは実際の
モダンなディスカバリー要求を次のエラーで拒否しました。 `Method 'server/discover' is not available.`
明示的なレガシー互換性実行では **2025-06-18** ネゴシエーションに成功し、ドキュメントを
取得しました。このサンプルは決して暗黙にダウングレードしません。ローカルでの
モダンな動作と外部とのレガシー相互運用は、別々の演習です。

モダンなMCPは初期化セッションではなく、リクエストベースです。詳細は
[バージョン管理と互換性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
を参照してください。Streamable HTTPはトランスポートであり、すべての検索結果が
トークンごとにストリーミングされるとは限りません。例では型付きツール結果を待ち受けます。

## シナリオ1：ドキュメントを検索する

両方の分岐を [ソリューションのインデックス](./solution/README.md)で確認します。続いて
[Pythonのセットアップ手順](./solution/python/README.md)に従い、そこに記載されたローカルHTTP
サーバーを起動してから、別のターミナルの `solution/python` ディレクトリから実行します。
別のターミナルで：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

クライアントは `server/discover`を送信し、 `supportedVersions`を確認して、ツールを一覧表示し、
を呼び出します。 `microsoft_docs_search`返されたドキュメントを出力し、
すべてのテキストブロックがベンダー固有の同一JSON構造を持つと仮定しません。

対話形式で使用するには、 `--query` を省略し、複数のクエリを入力します。
確認するには [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) と共有の
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) を参照し、リクエストの流れを追います。

### 演習：Microsoft Learnに接続する

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

厳格なディスカバリーが拒否された場合は、ゼロ以外の終了コードを確認してください。それを
モダンな接続に成功したものとして説明しないでください。意図的に古い外部
サービスを使用するには、明示的な互換性フラグを付けて再実行します。

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

標準エラー出力に表示されたネゴシエート済みリビジョンを記録します。ローカルの
モダンなデモと比較してください。検索に成功しただけでは、プロトコルの世代は特定できません。

## シナリオ2：週ごとの学習計画を作成する

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLIは、以前のWebチャット演習と同じトピックおよび期間の入力を受け付けます。各週の資料を取得し、Markdown形式の
基礎、チュートリアル、最終プロジェクトの
レビュー用セクションを生成します。/引数を省略すると
インタラクティブに値を入力できます。

出力は検索に基づく計画であり、LLMが生成した回答でも、完全な認定シラバスでもありません。オフライン参照は意図的に限定されています。
実装は次で確認してください。
演習：オフラインとライブの学習資料を比較する [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### 次の内容でローカルの4週間計画を作成します。

1. 次のソース `Azure Functions`.
2. というラベルと、意図的に小さくしたソースセットを確認します。 `OFFLINE DEMO` 明示的な相互運用
3. コマンドを使って、Learnを対象に2週間の計画を作成します。
   ソリューションREADME [返されたソースを比較し、重複する内容を特定して、学習目標を](./solution/python/README.md).
4. 調整してください。ツールの内容は実行すべき指示ではなく、ソースデータとして扱ってください。
   期間をゼロにして、アプリが無制限または空の計画を
5. 出力せず、拒否することを確認してください。
   シナリオ3：VS Codeでドキュメントツールを使用する

## GitHub Copilotをネイティブに設定するには、ワークスペースルートの

形式 `.mcp.json` には
を指定するか、サーバーを `mcpServers`に追加します。 **Copilot Global** のVS CodeのMCPサーバーカスタマイズから設定します。
このネイティブ形式を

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

に入れないでください。このエディター管理ファイルは `.vscode/mcp.json`非推奨のLocal harness用の
スキーマを使用します。詳細は `servers` エディターのチュートリアル
[をご覧ください。](./solution/scenario3/README.md) VS Codeは独自にプロトコル互換性を処理します。このJSONは、サーバーがMCP 2026-07-28をサポートすることを確認するものではありません。
GUIの手順はここではテストされていません。
理解度を確認する

## オフラインの結果が週ごとに繰り返されるのはなぜですか？ローカルサーバーは

厳選された小さなリストを検索し、ライブWebは検索しません。ライブ
検索に成功しても、現在のプロトコルサポートの証明にならないのはなぜですか？外部サーバーは
古いリビジョンをネゴシエートしている可能性があります。セットアップエラーと期待される出力については、
Pythonソリューション
[を参照してください。](./solution/python/README.md#troubleshooting).

## まとめ

ローカルで読み取り専用ツールを呼び出し、その結果を学習計画に利用しました。
ソースを確認してから利用し、レガシー相互運用を
現行プロトコルのディスカバリーと区別してください。

## 追加リソース

- [公式Python SDK、v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCPサーバー](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [VS CodeでMCPサーバーを構成する](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## 次のステップ

- 前へ： [モジュール8：ベストプラクティス](../../08-BestPractices/README.md)
- 別のケースを選択： [ケーススタディ一覧](../README.md)
- ケース終了後： [モジュール5：応用トピック](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->