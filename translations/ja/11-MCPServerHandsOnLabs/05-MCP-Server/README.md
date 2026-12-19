# MCPサーバーの実装

このレッスンでは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPythonを使用し **3.13.17**, **mcp 2.3.0**, および任意のInspectorを **2.18.0**.
この [共有ソース](../../../../11-MCPServerHandsOnLabs/solution/server.py) 公式SDKの
高水準の `MCPServer` クラスを使用します。
セットアップを除き、45～90分かかります。次を完了してください。 [lab 04](../04-Database/README.md)
を完了し、実際のクライアントを実行するために制限付きデータベースログインを設定します。オフラインプロトコルテストに必要なのは、
オフラインプロトコルテストに必要なのは [ローカルセットアップ](../solution/README.md#run-without-external-services).

## 学習目標

- 最新の公式SDKを使って、整理されたMCPサーバーを構築する。
- 接続プールと明示的なエラー処理を統合する。
- スキーマイントロスペクションとクエリ実行のツールを作成する。
- RLSコンテキストを単一の操作に限定する。
- ヘルスチェックと可観測性を追加する。
- ローカルでテストし、互換性のあるVS Codeホストに接続する。

## 構成の起点を確認する

この [サーバーファクトリー](../../../../11-MCPServerHandsOnLabs/solution/server.py) は次を受け取ります： `Repository`、
`Embedder`、および信頼された `Principal`。5つのツールを固定順で登録します。
本番環境の `main` はSDKのライフスパン内でこれらの依存関係を構築します。
テストでは外部との境界を注入しますが、実際のSDKルーターを使用します。

テスト済みのソースから抜粋した、重要な2つのインポートを示します。

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` はリクエストスコープです。現在のプロトコルメタデータとMRTR
入力レスポンスを提供します。ユーザーの/ストア選択を後続の
呼び出しのために保持する場所ではありません。また、プロトコルのログ通知ヘルパーは
に非推奨となりました。代わりにPythonの `logging` モジュールを通じてstderrにログを記録します。

`dependencies` 次の [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) はasyncpgプール、Entra認証情報、HTTPクライアントを開閉します。
起動時にはスーパーユーザーと
`BYPASSRLS` 実行時ロールを拒否します。 [lab 04](../04-Database/README.md) に従い、
ロールが所有者ではなく、意図した権限のみを持つことを確認してください。

## ツールを呼び出す前にディスカバリーを行う

実行するのは [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)であり、古い初期化手順ではありません。
これは `Client(..., mode="2026-07-28")` を使い、明示的に
`client.session.send_discover("2026-07-28")` より前に `client.call_tool`.
を送信します。 `types.DiscoverResult.model_validate`その結果を採用し、
を検証して、 `client.session.protocol_version` であることを確認します。 `2026-07-28`.
SDK 2.3.0の固定モードでは、合成ディスカバリー情報が事前に読み込まれます。そのため、
`client.session.discover()` だけを呼び出すと、サーバーに接続せずにそのキャッシュが返される場合があります。
リクエストを明示的に送信することで、サーバーが実際にサポートしていることを確認できます。

SDKはリクエストごとの予約済みメタデータを構築し、Pythonの
snake_case フィールドをプロトコル名にシリアライズします。成功時のワイヤーレスポンスには
`resultType: "complete"`が含まれ、MRTRレスポンスには `resultType: "input_required"`.
が含まれます。未対応のバージョンは `-32022`となります。これはワイヤーテストで確認されています。

接続の/セッション初期化オプションを追加しないでください。ストアと日付の引数は
各リクエストに属します。このアプリではローカル演習用に意図的にstdioを使用しています。
リモートのStreamable HTTPでは、別途
[認可の境界が必要です](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## アプリケーションを実行する

まず [セットアップ](../solution/README.md) を完了し、データベースをプロビジョニングしてください。
次のコマンドで `solution`信頼できる環境値を設定して実行します。

```powershell
.\.venv\Scripts\python.exe client.py
```

これによりサーバーが子プロセスとして起動し、ディスカバリーを実行して、次の
Seattleレポートを要求します。対象は `[2026-01-01, 2027-01-01)`です。合成シードデータを使うと、
レポートにはRain jacket、2個、売上 `"160.00"`が含まれます。エラーが発生すると、
クライアントは空の「成功」結果を出力せず、失敗します。

別のホストからこのプロセスを起動できるようにするには、同じ仮想環境で `server.py`
を実行するよう設定してください。バナーや診断
データをstdoutに手動で出力しないでください。stdoutはstdioトランスポートが使用します。ログはstderrに記録されます。

## ヘルス状態とエラーを確認する

`health(store_id)` ストアを認可し、データツールと同じトランザクションスコープの経路を使ってデータベースを確認します。
これは、認証なしで一般公開される
管理エンドポイントではありません。 `schema(store_id)` テーブルの/カラムメタデータを返します。
顧客レコードの内容ではなく、制限付きロールから見える情報です。

外部サービスに接続する前に、オフラインプロトコルテストを実行してください。

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

テストでは公式SDKのルーティングを介して各ツールを実行し、生の
stdioプロトコルを個別に検証します。稼働中データベースの準備状況を保証するものではありません。

## 実践する

次の処理を追跡します。 `sales_summary` デコレーター、スキーマ、引数の検証、プリンシパルの
確認、リポジトリ呼び出し、シリアライズされた結果です。次から `solution`次の
既存の無効リクエストテストを実行します。

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

日付範囲のケースを確認し、依存関係の呼び出しがないことをテストで検証しているか確認してください。
ツールエラーと、未対応のリビジョンに対するプロトコルエラーを比較してください。

理解度を確認しましょう。無効な日付範囲はツールエラーです。未対応の
プロトコルバージョンは、次の内容とともにプロトコル境界で拒否されます。 `-32022`.

## 学んだこと

SDKはプロトコルの仕組みを提供し、アプリケーションコードは範囲を限定した
操作と認可を提供します。 [前へ：データベース設計](../04-Database/README.md) |
[次へ：ツール開発](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->