# 小売データベースおよび検索ソリューション

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用するのは **CPython 3.13.17**, **mcp 2.3.0**, およびオプションの **Inspector 2.18.0**.
これは、次の
[モジュール11の全13ラボ](../README.md)で共通して使用する実行可能なアプリです。まず
[概要](../00-Introduction/README.md)を確認し、その後このガイドを使ってセットアップしてください。
各ラボの所要時間は、セットアップ、ダウンロード、プロビジョニングを除き45～90分です。

## 作成するもの

このアプリは、読み取り専用のヘルスチェック、スキーマ、売上サマリー、セマンティック/ハイブリッド検索、
およびレコメンデーションのツールを公開します。サーバーは公式の `MCPServer` ルーターを使用します。
クライアントは明示的に検出を行い、 `mode="2026-07-28"`を使用します。ストアの選択がない場合は
複数回のラウンドトリップ要求 (MRTR)が使用されます。サーバーが入力を求め、クライアントは応答を受けて
再試行します。テストでは、実際のstdioワイヤー上で、完了した結果と入力が必要な結果を
検証します。

本番環境では PostgreSQL/のpgvectorとMicrosoft FoundryのAzure OpenAIを使用します。
テストでは、コンストラクターインジェクションによって、これらの外部境界のみを置き換えます。
本番用のモック切り替え、偽のベクトルフォールバック、任意のSQLツール、
または認証なしのHTTPリスナーはありません。

## 外部サービスなしで実行する

PowerShellでリポジトリのルートから実行します。

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Pythonのバージョンが `3.13.17`と表示されることを確認してください。macOSと/Linuxでは、
`.venv/bin/python` と対応するシェル構文に置き換えてください。

テスト要件にはランタイム要件も含まれています。直接使用するランタイムの
バージョンはすべて固定されており、 [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)に記載されています。テスト要件では
SQL構文チェック用のPostgreSQLパーサーもインストールされます。クラウドへのログイン、
データベース、Dockerデーモン、有料サービス、デスクトップホストは必要ありません。

がない場合、実データベースに関するテストが明示的に1件スキップされます。 `TEST_DATABASE_URL` オフライン実行が
成功すれば、失敗したテストはありません。ただし、スキップされるテストではRLSは検証されません。
オフライン用のフェイクは、 `tests/fakes.py` および
`tests/stdio_server.py`にあるテスト専用コードです。これらを本番サーバーとして起動しないでください。

## 実際のアプリを設定する

を確認してください。 [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example)必要であればローカルにコピーできますが、
Pythonはこれを自動的に読み込まないことに注意してください。値はシェル `.env` またはホスト経由で渡してください。
値を設定した接続文字列やトークンをコミットしないでください。

| 設定項目 | 意味 |
| --- | --- |
| `DATABASE_URL` | アクセス制限され、パスワードで保護されたasyncpg用PostgreSQL DSN。プロビジョニング用の/スーパーユーザーログインではありません |
| `ALLOWED_STORES` | 信頼されたローカルオペレーターが選択する、カンマ区切りのストアID。例: `seattle` |
| `AZURE_OPENAI_ENDPOINT` | 検索の/取り込みまでは任意: プロジェクトパスを含まないHTTPSリソースエンドポイント |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | 実際に使用する、互換性のある埋め込みモデルのデプロイ名 |
| `EMBEDDING_DIMENSIONS` | `1536`。スキーマおよびアダプターと一致させてください |
| `INGEST_DATABASE_URL` | オペレーター専用の取り込み用DSN。MCPホストには決して渡しません |
| `TEST_DATABASE_URL` | 制限付きランタイムログインを使用する、オプトイン方式のシード済み使い捨てデータベース |

これは **ローカルstdioの信頼境界**. です。 `ALLOWED_STORES` を受け入れないでください
。ツール呼び出し元、クライアントメタデータ、または検証されていないHTTPヘッダーからの値を受け入れないでください。リモートの/マルチユーザー
向けにサービスを提供する場合は、リスナーを公開する前に [追加の認可設計](../02-Security/README.md)
を完了してください。

## PostgreSQLをプロビジョニングする

pgvectorを利用でき、適切な
パスワード、/TLS、/ネットワーク設定が適用された、新しい専用の使い捨てデータベースを使用します。プロビジョニング担当者として、
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) を一度適用し、その後 [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
を適用してください。 [ロールの設定は](../04-Database/README.md) データベースのラボ/に従ってください。

スキーマではSELECT専用の `mcp_reader` ロールを作成し、すべてのテナントテーブルでRLSを強制します。アプリには、このロールを継承する別個の非所有者ログインを付与します。決して
スーパーユーザー権限、
書き込み権限、または任意のスキーマ作成権限を付与しないでください。 `BYPASSRLS`を付与しないでください。
起動時に明らかなバイパス用ロールは拒否されますが、データベースの権限付与と/所有権については、
オペレーターによるレビューと実環境での検証が必要です。

シードデータは合成データで、合計額が既知です。シアトルのレインジャケットの売上は
`"160.00"` 2点分、レドモンドのガーデングローブの売上は `"36.00"` 3点分です。
シードスクリプトでは埋め込みベクトルを捏造しません。

## 実際の依存関係に接続して実行する

と `DATABASE_URL` を指定して、次を実行します。 `ALLOWED_STORES=seattle` 実行します。

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

マスクされたプロンプトで、ランタイムDSN全体を入力します。例:
`postgresql://zava_app:<password>@<host>:5432/zava_lab` 実際に使用する
パスワードとホストを指定してください。PostgreSQL接続URIで必要な場合は、パスワード内の予約文字をパーセントエンコードしてください。認証情報を追跡対象の
ファイルや課題に貼り付けないでください。
ください。
生成された環境変数は、このプロセスとその子プロセスから読み取り可能です。
信頼できるターミナルを使用し、終了したら
`Remove-Item Env:DATABASE_URL`.

クライアントは、この環境のPythonを使って `server.py`を起動し、明示的に
検出を行い、シアトルの売上レポートを要求します。サーバー自体を起動するホストコマンドは
です。 `python server.py` この仮想環境を使用します。
MCP stdioからの入力を待機します。ブラウザーURLではありません。

Foundryの設定が必要なのは検索と取り込みだけです。
[検索ラボ](../07-Semantic-Search/README.md) を使って、別個のプロバイダー
IDにアクセス権を付与し、 `python ingest.py`で実際のベクトルを生成して、
セマンティック/ハイブリッド/検索およびレコメンデーションの結果を比較します。モデルを変更する場合、ベクトル空間を混在させず、互換性のある方法で
再取り込みする必要があります。

## 実際のPostgreSQL分離を検証する

を `TEST_DATABASE_URL` すでにシード済みの専用データベースに対する、制限付きランタイムログインに設定します。次に
から実行します。 `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

まず `DATABASE_URL` を、上記のマスクされたプロンプトを使って設定します。ライブテストには
シード済みの両方のストアへのアクセス権が必要なので、プロビジョニング用ログインではなく、ラボ04の制限付きデータベースログインを使用してください。
ライブ演習が
終わったら、両方の環境変数をクリアしてください。

このテストでは、/データベースの削除、ロールの作成、デプロイはいずれも行いません。
コンテキストがない場合の実際のRLS拒否、再利用された接続での両方のストア、
同時操作、ロールバック時のクリーンアップ、および書き込み拒否を検証します。DSNがない場合、
pytestはこれらのチェックをスキップします。モックでは実際のRLS動作を確認できません。

## 学んだこと

一貫性のある1つのアプリで、不完全なスニペットを重複させることなく、プロトコルルーティング、安全なデータベースアクセス、検索、および運用上の境界を学べます。
学べます。
に戻るか、 [レッスンマップ](../README.md) に戻るか、
[概要を始めてください。](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->