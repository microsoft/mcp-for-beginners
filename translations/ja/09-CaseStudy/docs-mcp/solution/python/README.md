# MCPを使ったドキュメント検索と学習計画

公式MCP Python SDKを使用してドキュメントを検索し、
週ごとの学習計画を作成します。どちらのコマンドラインシナリオも、既定では実際のローカル
MCPサーバーに接続して実行され、インストール後は認証情報もネットワーク接続も不要です。
同じクライアントは、リモートのStreamable HTTPエンドポイントにも対応しています。

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このソリューションは、 [ドキュメントのケース](../../README.md)に対応するもので、
セットアップを除いて45～90分を想定した中級者向けの演習です。まず
「 [クライアントの概要](../../../../03-GettingStarted/02-client/README.md)
」を完了してください。クライアントは検索を要求し、ローカルサーバーは厳選された少数の参照情報を返します。以下の手順では、
ローカルサーバーへの接続方法を説明します。
Streamable HTTP経由で `--server`を使用しない場合、 `--server` (または
`--server demo`)を使用する場合は、クライアントがローカルサーバーを起動し、
標準入力と標準出力 (stdio) 経由で通信します。

## 前提条件とインストール

Python 3.10以降を使用してください。このサンプルはPython 3.13.17で動作確認済みです。
`mcp==2.3.0`。このディレクトリで次を実行します。

```shell
python -m venv .venv
```

環境を有効化します。

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Azure OpenAIモデル、Azureの認証情報、有料デプロイは必要ありません。

## オフラインサーバーを起動する

このディレクトリで、有効化したターミナルからデモをループバックで起動します。

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

演習中はサーバーを起動したままにし、同じディレクトリにある2つ目の有効化済みターミナルで、以下のクライアントコマンドを実行します。
終了したらCtrl+Cでサーバーを停止します。ループバック接続を受け付けるのは自分のマシンからのみです。このデモには
認証機能がなく、本番環境向けのデプロイではありません。
」

## シナリオ1：ドキュメントを検索する

対話形式で検索を実行します。

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

「 `Azure Functions`, `Key Vault`」または「 `MCP`」を入力し、終了するには `exit` 「 `quit` 」を入力します。
再現可能な単一クエリを実行するには、次のようにします。

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

この `demo_server.py` サーバーは `microsoft_docs_search` ツールを
`MCPServer`使って公開しています。このツールは、厳選された少数の参照情報を検索し、
すべての応答にラベルを付けます `OFFLINE DEMO`。Learnの最新コンテンツを取得するかのように装うことはありません。
一致するトピックがない場合は、「一致するローカル参照情報はありません」というメッセージが明示的に表示されます。
単一クエリのコマンドでは、 `MCP 2026-07-28: server discovery verified.`
と、Azure Functionsの概要URLを含む `OFFLINE DEMO` 結果が表示されます。

## シナリオ2：学習計画を作成する

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

引数を省略すると、トピックと期間を対話形式で入力できます。リモートリクエスト数を制限するため、期間は
1～12週間に制限されています。クライアントは
第1週に基礎情報、中間の週にチュートリアル、/最終週にプロジェクト
のレビューを検索します。1週間の計画では、基礎情報から始めます。

出力には週ごとのセクションとツールが返すドキュメントの内容が含まれ、
ソースURLも含まれます。これは検索に基づく決定的な計画であり、 <strong>ではなく</strong>
、LLMが生成した回答でも、認定資格のシラバスとして検証されたものでもありません。週ごとに結果が重複する場合があります。
オフラインデモには意図的に少数の参照情報しかありません。
ソースを確認し、学習目標に合わせて演習を調整してください。
上記のコマンドでは、 `# Study plan: Azure Functions` と、次から
`## Week 1` までのセクションがあることを確認してください。 `## Week 4`。週数に0を指定すると、接続前にエラーになります。

## トラブルシューティング

- **`No module named mcp`:** 仮想環境を有効化し、上記の
  インストールコマンドを、同じ `python` 実行ファイルを使って再実行してください。
- **PowerShellで有効化がブロックされる:** 仮想環境の
  インタープリターを直接実行して、インストールには `-m pip` を、上記のサーバーとクライアントのコマンドには
  を使用します。その際、 `python` を `.\.venv\Scripts\python.exe`.
- **に置き換えてください。一致するローカル参照情報がない:** 場合は、 `Azure Functions`, `Key Vault`または「 `MCP`.
  」を試してください。オフラインデモは任意のトピックを検索するものではありません。
- **リモートの検出に失敗する:** URLとプロバイダーがサポートするリビジョンを確認してください。
  古いエンドポイントには `--legacy-server` を意図的に使用してください。これは、現在のプロトコルがサポートされている
  ことを証明するものではありません。
- **検索ツールが見つからない:** 選択したサーバーが
  `microsoft_docs_search`を公開しているか確認してください。すべてのMCPサーバーがこのツールを提供しているわけではありません。
- **ローカルstdioの検出がタイムアウトする:** Python 3.13.14を使用するWindows環境で
  `mcp==2.3.0`の場合、既定のデモでは `server/discover` 中に
  がタイムアウトすることがありました。PowerShellで `$env:PYTHONUNBUFFERED = "1"` を設定すると、その環境では一部のstdio呼び出しが成功しました
  が、すべてのタイムアウトが解消されたわけではありません。
  それでも失敗する場合は、代わりに [ループバックHTTPサーバー](#start-the-offline-server) を使用してください。
  結果は他の構成では異なる場合があります。

## 最新のリモートサーバー

独自の最新エンドポイントを、 `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

以下の [オフラインサーバー](#start-the-offline-server) のように選択してください。
ループバックにバインドしたままにしてください。認証機能はありません。

クライアントは **MCP 2026-07-28** を明示的に使用します。 `server/discover`,
サーバーの `supportedVersions`を検証し、その結果を採用してツールを一覧表示した後、
を呼び出します。 `microsoft_docs_search`SDKの日付モードだけでもローカルで検出の初期値を設定できるため、
サーバーを確認する際には明示的な `send_discover` 指定が重要です。
最新の `initialize` ハンドシェイクはありません。SDKはリクエストごとのメタデータ
とHTTPルーティングヘッダーを提供します。これには、 `Mcp-Method` および `Mcp-Name` がツール呼び出し用に含まれます。

検出が拒否されると、プロセスはゼロ以外の終了コードで終了します。クライアントが
自動的にダウングレードすることはありません。テキストコンテンツがJSONだとは仮定しません。構造化データのみの
結果はシリアル化され、ツールエラー、空の結果、サポート対象外の非テキスト
コンテンツは、学習計画の成功として扱われず、明示的にエラーになります。

## Microsoft Learn：レガシーとの明示的な相互運用

2026年 **12月3日**, に、
`https://learn.microsoft.com/api/mcp` への実際のSDKリクエストは、
`Method 'server/discover' is not available.` ライブ検索と2週間の計画が成功したのは、レガシーとの相互運用を明示的に有効にして
をネゴシエートした場合のみでした。 **2025-06-18**.
これは、外部サービスがMCP 2026-07-28をサポートしている証拠ではありません。

「 [12月5日のワイヤー観測](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
」には、最新の検出エラーと、別個のレガシーハンドシェイクの/カタログ
一覧が記録されています。今回も、ツールは呼び出さずに2025-06-18が観測されました。これらの日付付き
記録は、12月3日の観測を補足するものであり、置き換えるものではありません。

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

これらは読み取り専用のネットワーク呼び出しです。 `--legacy-server` は実際にネゴシエートされた
リビジョンをstderrに出力し、明示的に選択したエンドポイントを必要とします。古い外部サーバーを
試す場合にのみ使用し、最新仕様のサポートを証明する目的では使用しないでください。
プロバイダーがアップグレードしたら、このフラグを削除し、厳密な検出チェックを再実行してください。
これらのLearnクエリにはAPIキーもAzureアカウントも必要ありません。

## オフラインで再現可能な検証

このサンプルの要件をインストールした後、リポジトリのルートで次を実行します。

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

テストでは実際の `MCPServer` インスタンスを起動し、インストール済みの `Client`を使用して、ドキュメントプロバイダーの出力のみを注入します。
HTTPテストでは、実際に送信されたリクエストをループバック経由で検査します。検出、ツール一覧表示、
呼び出し、バージョンメタデータ、/および
`Mcp-Method`, `Mcp-Name`初期化ハンドシェイクやセッションヘッダーがないことを確認します。また、CLIのサブプロセス、既定のstdio、週ごとの
コンテンツ、入力制限、エラー伝播もテストします。クラウドサービスには接続しません。
。

オフラインテストでは、VS Code、認証が必要なプロバイダー、
サードパーティのクラウドデプロイが対象のリビジョンをサポートしているかどうかは確認できません。

## シナリオ3：エディター内のドキュメント

Copilotをネイティブにセットアップするには、 `mcpServers` の例を
[エディター内での手順](../scenario3/README.md)で確認してください。付属の
[構成ファイル](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) は、既存のローカルハーネスとの互換性のためだけに、エディター管理の `servers`
形式を使用しています。ネイティブな
ワークスペースルート `.mcp.json`としては使用しないでください。VS Codeは独自にプロトコル互換性を処理するため、
この構成だけでは対象のリビジョンへの対応を確認できません。

## 参考資料

- [公式Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [クライアントの実装](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [セッション検出の実装](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28のバージョン管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCPサーバー](https://github.com/MicrosoftDocs/mcp)

## 次のステップ

「 [ケーススタディ](../../README.md#check-your-understanding) 」に戻って
ローカル検索とリモート検索を比較するか、オプションの [VS Codeブランチを試してください。](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->