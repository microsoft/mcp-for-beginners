# MCPを使ったドキュメント検索と学習計画

公式MCP Python SDKを使用してドキュメントを検索し、
週ごとの学習計画を作成します。どちらのコマンドラインシナリオも、デフォルトでは実際のローカル
MCPサーバーに接続して実行され、インストール後は認証情報もネットワークアクセスも必要ありません。
同じクライアントはリモートのStreamable HTTPエンドポイントにも対応しています。

このレッスンでは、 [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このソリューションは、 [ドキュメント検索シナリオ](../../README.md)に対応しており、
セットアップを除いて45～90分を見込む中級者向けの演習です。まず
「 [クライアントの概要](../../../../03-GettingStarted/02-client/README.md)
」を完了してください。クライアントは検索をリクエストし、ローカルサーバーは厳選された少数の参照情報を返します。以下の手順では、ローカルサーバーに
Streamable HTTP経由で接続します。
Streamable HTTP経由で `--server`を使用します。 `--server` (または
`--server demo`)を使用すると、クライアントがローカルサーバーを起動し、代わりに
標準入力と標準出力 (stdio) で通信します。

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

Azure OpenAIモデル、Azure認証情報、有料デプロイは必要ありません。

## オフラインサーバーを起動する

このディレクトリで、有効化したターミナルからループバックインターフェイス上でデモを起動します。

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

演習中はサーバーを起動したままにし、同じディレクトリにある別の有効化済みターミナルで、以下のクライアントコマンドを実行します。
終了したらCtrl+Cでサーバーを停止してください。ループバック接続を受け付けるのは自分のマシンからのみです。このデモには
認証機能がなく、本番環境向けのデプロイではありません。
本番環境向けのデプロイではありません。

## シナリオ1：ドキュメントを検索する

対話形式で検索を実行します。

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

「 `Azure Functions`, `Key Vault`」または「 `MCP`」を入力します。終了するには `exit` または `quit` を入力します。
再現可能な単一クエリの場合は、次を実行します。

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

この `demo_server.py` サーバーは、 `microsoft_docs_search` ツールを
`MCPServer`で公開しています。このツールは厳選された少数の参照情報を検索し、すべての応答に
ラベルを付けます `OFFLINE DEMO`。実際のLearnコンテンツをライブ取得するかのように装うことはありません。
一致するトピックがない場合は、「一致するローカル参照情報がありません」というメッセージが明示的に表示されます。
単一クエリのコマンドでは、 `MCP 2026-07-28: server discovery verified.`
と、Azure Functionsの概要URLを含む `OFFLINE DEMO` 結果が表示されます。

## シナリオ2：学習計画を作成する

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

引数を省略すると、トピックと期間を対話形式で入力できます。リモートへのリクエスト数を抑えるため、期間は
1～12週間に制限されています。クライアントは
第1週に基礎、中間の週にチュートリアル、最終週にプロジェクト/の振り返りを検索します。
1週間の計画では、基礎から始めます。

出力には週ごとのセクションとツールのドキュメント内容が含まれ、
出典URLも記載されます。これは検索に基づく決定論的な計画であり、 **LLM**
が生成した回答でも、検証済みの認定試験シラバスでもありません。週ごとに結果が重複することがあります。オフラインデモの参照情報は意図的に少数に限定されています。
出典を確認し、演習を自分の学習目標に合わせて調整してください。
出典を確認し、演習を自分の学習目標に合わせて調整してください。
上記のコマンドでは、 `# Study plan: Azure Functions` および
`## Week 1` から `## Week 4`までのセクションがあることを確認してください。ゼロ週の値は接続前に拒否されます。

## トラブルシューティング

- **`No module named mcp`:** 仮想環境を有効化し、上記のインストールコマンドを再実行してください。
  同じ `python` 実行ファイルを使用してください。
- **PowerShellで有効化がブロックされる:** 仮想環境の
  インタープリターを直接実行し、インストールには `-m pip` を使用してください。また、上記のサーバーとクライアントのコマンドでも、
  を `python` に置き換えてください。 `.\.venv\Scripts\python.exe`.
- **一致するローカル参照情報がありません:** 「 `Azure Functions`, `Key Vault`」または「 `MCP`.
  」を試してください。オフラインデモでは、任意のトピックを検索できません。
- **リモートの検出に失敗する:** URLと、プロバイダーがサポートするリビジョンを確認してください。
  古いエンドポイントには、意図的に `--legacy-server` のみを使用してください。これは現在のプロトコルへの対応を
  証明するものではありません。
- **検索ツールが見つからない:** 選択したサーバーが
  `microsoft_docs_search`を公開していることを確認してください。すべてのMCPサーバーがこのツールを提供するわけではありません。
- **ローカルstdioの検出がタイムアウトする:** Python 3.13.14を使用したWindows環境で
  `mcp==2.3.0`の場合、デフォルトのデモは `server/discover` の実行中に、ある
  環境でタイムアウトしました。PowerShellで `$env:PYTHONUNBUFFERED = "1"` を設定すると、その環境では一部のstdio呼び出しが成功するようになりましたが、
  すべてのタイムアウトが解消されたわけではありません。
  それでも呼び出しが失敗する場合は、代わりに [ループバックHTTPサーバー](#start-the-offline-server) を使用してください
  。結果は他の構成では異なる場合があります。

## 最新のリモートサーバー

次を使用して、独自の最新エンドポイントを選択してください。 `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

上記の [オフラインサーバー](#start-the-offline-server) は一例です。サーバーは
ループバックインターフェイスにバインドしたままにしてください。認証機能はありません。

クライアントは **MCP 2026-07-28** を明示的に使用します。クライアントは `server/discover`,
有効なサーバーのリビジョンを検証し、 `supportedVersions`その結果を採用してツールを一覧表示した後、
ツールを呼び出します。 `microsoft_docs_search`SDKの日付モードだけでもローカルで検出のシードを設定できるため、明示的な
指定は `send_discover` サーバーを確認する際に重要です。
最新の `initialize` ハンドシェイクはありません。SDKはリクエストごとのメタデータと
HTTPルーティングヘッダーを提供し、これには `Mcp-Method` と `Mcp-Name` がツール呼び出し用に含まれます。

検出が拒否されると、プロセスはゼロ以外の終了コードで失敗します。クライアントが
自動的にダウングレードすることはありません。テキストコンテンツがJSONだとは仮定しません。構造化データのみの結果はシリアライズされ、ツールエラー、空の結果、サポート対象外の非テキスト
コンテンツは、学習計画が正常に作成されたかのように扱われず、明示的にエラーになります。
学習計画が正常に作成されたかのように扱われず、明示的にエラーになります。

## Microsoft Learn：明示的なレガシー相互運用

2026年 **12月3日**, への実際のSDKリクエストでは、
`https://learn.microsoft.com/api/mcp` 次の結果が返されました。
`Method 'server/discover' is not available.` ライブ検索と2週間の計画は
明示的なレガシー相互運用を指定した場合にのみ成功し、次のリビジョンでネゴシエーションされました。 **2025-06-18**.
これは、外部サービスがMCP 2026-07-28をサポートしている証拠ではありません。

「 [12月5日の通信観測記録](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
」には、最新の検出エラーと、それとは別のレガシーハンドシェイクの/カタログ
一覧が記録されています。ここでも、ツールを呼び出すことなく2025-06-18が観測されました。これらの日付付きキャプチャは、12月3日の観測を置き換えるものではなく、補足するものです。
これらの日付付きキャプチャは、12月3日の観測を置き換えるものではなく、補足するものです。

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

これらは読み取り専用のネットワーク呼び出しです。 `--legacy-server` 実際にネゴシエーションされた
リビジョンをstderrに出力し、明示的に選択されたエンドポイントを必要とします。古い外部サーバーを試す場合に限って使用し、
最新バージョンへの対応を認定する目的では使用しないでください。
プロバイダーがアップグレードしたら、このフラグを削除して厳密な検出チェックを再実行してください。
これらのLearnクエリにAPIキーやAzureアカウントは必要ありません。

## 再現可能なオフライン検証

このサンプルの要件をインストールした後、リポジトリのルートから次を実行してください。

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

テストでは実際の `MCPServer` インスタンスを起動し、インストール済みの `Client`を使用して、ドキュメントプロバイダーの出力のみを注入します。
HTTPテストでは、実際に送信されたリクエストをループバック経由で検査します。具体的には、検出、ツール一覧の取得、
呼び出し、バージョンメタデータ、/、初期化ハンドシェイクやセッションヘッダーがないことを確認します。
`Mcp-Method`, `Mcp-Name`さらに、CLIサブプロセス、stdioのデフォルト設定、週ごとのコンテンツ、入力制限、エラーの伝播もテストします。クラウドサービスへの接続は行いません。
さらに、CLIサブプロセス、stdioのデフォルト設定、週ごとのコンテンツ、入力制限、エラーの伝播もテストします。クラウドサービスへの接続は行いません。
クラウドサービスへの接続は行いません。

オフラインテストでは、VS Code、認証が必要なプロバイダー、またはサードパーティのクラウドデプロイが対象リビジョンをサポートすることは確認できません。
オフラインテストでは、VS Code、認証が必要なプロバイダー、またはサードパーティのクラウドデプロイが対象リビジョンをサポートすることは確認できません。

## シナリオ3：エディター内でドキュメントを参照する

Copilotをネイティブにセットアップする方法については、 `mcpServers` にある
[エディター内ウォークスルー](../scenario3/README.md)を参照してください。付属の
[構成ファイル](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) は、既存のLocalハーネスとの互換性を保つためだけに、エディターが管理する `servers`
形式を使用しています。ネイティブの
ワークスペースルート `.mcp.json`として使用しないでください。VS Codeは独自にプロトコルの互換性を処理するため、
構成だけでは対象リビジョンへの対応を確認できません。

## 参照元

- [v2.3.0の公式Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [クライアントの実装](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [セッション検出の実装](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28のバージョン管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCPサーバー](https://github.com/MicrosoftDocs/mcp)

## 次のステップ

「 [ケーススタディ](../../README.md#check-your-understanding) 」に戻って、
ローカル検索とリモート検索を比較するか、オプションの [VS Codeブランチ](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->