# 小売データベースと検索ソリューション

このレッスンの対象は [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用するのは **CPython 3.13.17**, **mcp 2.3.0**, およびオプションの **Inspector 2.18.0**.
これは、以下で共通して使用する実行可能なアプリです：
[モジュール11の全13ラボ](../README.md)。まずは
[概要](../00-Introduction/README.md)を読み、その後、このガイドに従ってセットアップしてください。
各ラボの所要時間は、セットアップ、ダウンロード、プロビジョニングを除いて45～90分です。

## 構築するもの

このアプリは、読み取り専用のヘルスチェック、スキーマ、売上概要、セマンティック/ハイブリッド検索、
およびレコメンデーションのツールを公開します。サーバーは公式の `MCPServer` ルーターを使用します。
クライアントは明示的に `mode="2026-07-28"`を使って検出します。ストアの選択が指定されていない場合は
複数回の往復リクエスト (MRTR)が使用されます。サーバーが入力を要求し、クライアントは
応答を受け取って再試行します。テストでは、実際のstdio通信上で完了結果と入力要求結果を検証します。
実際のstdio通信上で。

本番環境ではPostgreSQL/pgvectorとMicrosoft FoundryのAzure OpenAIを使用します。
テストでは、コンストラクターインジェクションを通じて、これらの外部境界だけを置き換えます。
本番用のモック切り替え機能、偽のベクトルへのフォールバック、任意のSQLツール、
または認証なしのHTTPリスナーはありません。

## 外部サービスなしで実行する

リポジトリのルートで、PowerShellから次を実行します：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Pythonのバージョンが `3.13.17`であることを確認します。macOSでは/Linuxでは
`.venv/bin/python` と、それぞれのシェル構文に置き換えてください。

テスト用の要件には、実行時の要件も含まれています。実行時に直接使用するすべての
バージョンは [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)で固定されています。テスト用の要件では、
SQL構文チェック用のPostgreSQLパーサーもインストールされます。クラウドへのログイン、
データベース、Dockerデーモン、有料サービス、デスクトップホストは必要ありません。

が設定されていない場合、ライブデータベースのテストが明示的に1件スキップされます。 `TEST_DATABASE_URL` オフライン実行が
成功すれば、失敗したテストはありません。ただし、このスキップではRLSは検証されません。
オフライン用のフェイクは、 `tests/fakes.py` と
`tests/stdio_server.py`にあるテスト専用コードです。本番サーバーとして起動しないでください。

## 実際のアプリを設定する

「 [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example)」を確認してください。必要に応じてローカルにコピーできますが、
Pythonが自動的に読み込むわけではありません。値はシェル `.env` またはホスト経由で設定してください。
接続文字列やトークンを設定済みの状態でコミットしないでください。

| 設定項目 | 意味 |
| --- | --- |
| `DATABASE_URL` | 制限付きの、パスワード保護されたasyncpg用PostgreSQL DSN。プロビジョニング用の/スーパーユーザーのログイン情報ではありません |
| `ALLOWED_STORES` | 信頼できるローカルオペレーターが選択する、カンマ区切りのストアID。たとえば `seattle` |
| `AZURE_OPENAI_ENDPOINT` | 検索/取り込みまでは省略可能：プロジェクトパスを含まないHTTPSリソースエンドポイント |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | 実際に互換性のある埋め込みデプロイの名前 |
| `EMBEDDING_DIMENSIONS` | `1536`。スキーマとアダプターに一致させてください |
| `INGEST_DATABASE_URL` | オペレーター専用の取り込みDSN。MCPホストには渡しません |
| `TEST_DATABASE_URL` | 制限付きの実行時ログインを使用する、オプトイン方式のシード済み使い捨てデータベース |

これは **ローカルstdioの信頼境界**. です。 `ALLOWED_STORES` ツール呼び出し元、クライアントメタデータ、未検証のHTTPヘッダーからの値を受け入れないでください。リモートの
マルチユーザー/での
サービス提供では、リスナーを公開する前に [追加の認可設計](../02-Security/README.md)
を完了してください。

## PostgreSQLをプロビジョニングする

pgvectorが利用可能で、適切な
パスワード、/TLS、/ネットワーク設定が整った、新しい専用の使い捨てデータベースを使用してください。プロビジョニング担当者として、
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) を一度適用し、続けて [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
を適用します。 [データベースのラボ](../04-Database/README.md) でロールの/パスワード設定手順を確認してください。

スキーマはSELECT専用の `mcp_reader` ロールを作成し、すべてのテナント
テーブルでRLSを強制します。アプリには、このロールを継承する、別個の非オーナーログインを付与してください。決して
スーパーユーザー権限、 `BYPASSRLS`書き込み権限、または任意のスキーマ作成権限を付与しないでください。
起動時に明らかなバイパスロールは拒否されますが、データベースの権限付与と/所有権については
オペレーターによる確認と実環境での検証が必要です。

シードデータは合成データで、既知の合計値があります。シアトルのレインジャケットの売上は2点で
`"160.00"` 、レドモンドのガーデングローブの売上は3点で `"36.00"` す。
シードスクリプトでは埋め込みベクトルを生成しません。

## 実際の依存先を使って実行する

と `DATABASE_URL` を設定してから、次を実行します： `ALLOWED_STORES=seattle` 次を実行します：

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

マスクされたプロンプトに、実行時DSN全体を入力します。たとえば
`postgresql://zava_app:<password>@<host>:5432/zava_lab` を使用し、実際の
パスワードとホストを指定します。PostgreSQL接続URIで必要な場合は、パスワード内の予約文字をパーセントエンコードしてください。認証情報を追跡対象の
ファイルや課題に貼り付けないでください。
設定後の環境変数は、このプロセスとその子プロセスから読み取り可能です。
信頼できるターミナルを使用し、作業が終わったら
環境変数を消去してください。
`Remove-Item Env:DATABASE_URL`.

クライアントは、この環境のPythonを使って `server.py`を起動し、明示的に
検出した後、シアトルの売上レポートを要求します。サーバー自体を起動するホストコマンドは、
です。 `python server.py` この仮想環境を使用します。
MCPのstdio入力を待ち受けます。ブラウザーで開くURLではありません。

Foundryの設定が必要なのは検索と取り込みだけです。
[検索のラボ](../07-Semantic-Search/README.md) を参照して、別個のプロバイダー
IDにアクセス権を付与し、 `python ingest.py`を使って実際のベクトルを生成し、結果を比較してください。
セマンティック検索、/ハイブリッド検索、/レコメンデーションの結果を比較できます。モデルを変更する場合は、ベクトル空間を混在させず、互換性のある形で
再取り込みする必要があります。

## 実際のPostgreSQLで分離を検証する

を `TEST_DATABASE_URL` すでにシード済みのデータベースに対する、制限付きの実行時ログインに
設定します。次に、専用データベースの `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

から実行します。まず `DATABASE_URL` を上記のマスクされたプロンプトを使って設定してください。ライブテストでは
シード済みの両方のストアへのアクセス権が必要です。そのため、プロビジョニング用ログインではなく、ラボ04の制限付きデータベースログインを使用してください。
ライブ演習が終わったら、両方の環境変数を
消去してください。

このテストは、データベースのプロビジョニング、/削除、ロール作成、デプロイを行いません。
コンテキストがない場合の実際のRLS拒否、再利用された接続での両ストアへのアクセス、
並行操作、ロールバック時のクリーンアップ、書き込み拒否を検証します。DSNがなければ、
pytestはこれらのチェックをスキップします。モックでは実際のRLSの動作を確認できません。

## 学んだこと

一貫性のある1つのアプリで、プロトコルルーティング、安全なデータベースアクセス、検索、
運用上の境界を、不完全なコード例を重複させることなく学べます。
「 [レッスンマップ](../README.md) 」に戻るか、
[概要](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->