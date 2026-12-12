# MCPサーバーの実装

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPythonを使用 **3.13.17**, **mcp 2.3.0**, およびオプションのInspector **2.18.0**.
この [共有ソース](../../../../11-MCPServerHandsOnLabs/solution/server.py) は公式SDKの
高レベル `MCPServer` クラスを使用します。
セットアップを除き、45～90分を見込んでください。 [ラボ04](../04-Database/README.md)
実際のクライアントを実行するには、制限付きデータベースログインを構成します。
オフラインのプロトコルテストには [ローカルセットアップ](../solution/README.md#run-without-external-services).

## 学習目標

- 最新の公式SDKを使用して、整理されたMCPサーバーを構築する。
- 接続プーリングと明示的なエラー処理を統合する。
- スキーマのイントロスペクションとクエリ実行のツールを作成する。
- RLSコンテキストを単一の操作に限定する。
- ヘルスチェックと可観測性を追加する。
- ローカルでテストし、互換性のあるVS Codeホストに接続する。

## 構成ルートを読む

この [サーバーファクトリー](../../../../11-MCPServerHandsOnLabs/solution/server.py) は、 `Repository`、
`Embedder`、信頼された `Principal`を受け取ります。5つのツールを一定の順序で登録します。
本番環境の `main` では、SDKのライフスパン内でこれらの依存関係を構築し、
テストでは外部との境界を差し替えつつ、実際のSDKルーターを使用します。

テスト済みのソースから抜粋した、重要な2つのインポートは次のとおりです。

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` はリクエスト単位のスコープです。現在のプロトコルメタデータとMRTRを提供します。
入力応答です。ユーザーの/今後の呼び出しのためにストアの選択を保持する場所
ではありません。また、プロトコルのログ通知ヘルパーは
2026-07-28に非推奨となりました。ログ記録には、Pythonの `logging` モジュールを使って標準エラーに出力してください。

`dependencies` 「 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) はasyncpgプール、Entra認証情報、HTTPクライアントを開閉します。
起動時にスーパーユーザーと
`BYPASSRLS` 実行時ロールを拒否します。 [ラボ04](../04-Database/README.md) を参照して、
このロールが、意図した権限のみを持つ非所有者でもあることを確認してください。

## ツールを呼び出す前に検出する

実行するのは [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)であり、旧式の初期化シーケンスではありません。
これは `Client(..., mode="2026-07-28")` を使用し、明示的に
`client.session.send_discover("2026-07-28")` の前に送信します。 `client.call_tool`.
応答を `types.DiscoverResult.model_validate`で検証し、その結果を採用して、
を確認します。 `client.session.protocol_version` です。 `2026-07-28`.
SDK 2.3.0では、固定モードで合成された検出結果が事前に読み込まれます。単に
`client.session.discover()` を呼び出すだけでは、
サーバーに接続せず、そのキャッシュが返される場合があります。リクエストを明示的に送信することで、サーバーが実際に対応していることを確認できます。

SDKはリクエストごとの予約済みメタデータを構築し、Pythonの
snake_case フィールドをプロトコル名にシリアライズします。成功したワイヤ応答には
`resultType: "complete"`が含まれ、MRTR応答には `resultType: "input_required"`.
が含まれます。未対応のバージョンは `-32022`で失敗します。これはワイヤテストで確認されています。

接続/セッション初期化オプションを追加しないでください。ストアと日付の引数は
各リクエストに属します。このアプリではローカル演習用にstdioを意図的に使用しています。
リモートのStreamable HTTPには、別途
[認可境界](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## アプリケーションを実行する

まず [セットアップを](../solution/README.md) 完了し、データベースをプロビジョニングしてください。
信頼できる環境値を指定して、 `solution`から実行します。

```powershell
.\.venv\Scripts\python.exe client.py
```

これによりサーバーが子プロセスとして起動し、検出を行って、
シアトルのレポートを要求します（対象は `[2026-01-01, 2027-01-01)`）。合成シードデータでは、
レポートにはレインジャケット2点、売上高 `"160.00"`が含まれます。エラーが発生すると、
クライアントは空の「成功」結果を出力せず、失敗します。

別のホストからプロセスを起動できるようにするには、 `server.py`
同じ仮想環境を使って実行するように構成してください。バナーや診断
情報を標準出力に手動で表示しないでください。標準出力はstdioトランスポートが使用します。ログは標準エラーに出力します。

## ヘルス状態とエラーを確認する

`health(store_id)` ストアを認可し、データベースをデータツールと同じ
トランザクションスコープの経路で確認します。これは、認証なしで公開される
管理エンドポイントではありません。 `schema(store_id)` テーブルの/カラムメタデータを返します。
これは制限付きロールから見える情報であり、顧客レコードの内容ではありません。

外部サービスに接続する前に、オフラインのプロトコルテストを実行してください。

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

テストでは公式SDKのルーティングを通じてすべてのツールを実行し、生の
stdioプロトコルも個別に確認します。ライブデータベースの準備状況を保証するものではありません。

## 演習

次の流れを追ってください： `sales_summary` デコレーター、スキーマ、引数の検証、プリンシパルの
確認、リポジトリ呼び出し、シリアライズされた結果。 `solution`から、
既存の不正リクエストテストを実行してください。

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

日付範囲のケースを確認し、依存関係が呼び出されないことをテストで検証しているか確認してください。
ツールエラーと、未対応のリビジョンに対するプロトコルエラーを比較してください。

理解度を確認しましょう。不正な日付範囲はツールエラーです。未対応の
プロトコルバージョンは、プロトコル境界で `-32022`.

## 学んだこと

SDKはプロトコルの仕組みを提供し、アプリケーションコードは範囲を限定した
操作と認可を担います。 [前へ：データベース設計](../04-Database/README.md) |
[次へ：ツールの開発](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->