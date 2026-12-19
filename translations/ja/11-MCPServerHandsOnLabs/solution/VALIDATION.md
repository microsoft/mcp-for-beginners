# 検証エビデンス

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

検証日: **2026-12-03 UTC**. 環境: Windows x64、隔離された
**CPython 3.13.17** 仮想環境、公式の **mcp 2.3.0**.

## チェックの再現

から `11-MCPServerHandsOnLabs/solution`を使って、次を実行します:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

仮想環境は、選択したCPython 3.13.17
インタープリターを使用して作成しました。依存関係は通常のpipで正常にインストールされ、
uvのパッケージダウンロード時のTLSハンドシェイク失敗後も証明書検証を行いました。
グローバルパッケージもTLS検証を無効にするフラグも使用していません。

## 確認されたエビデンス

| チェック | 結果と範囲 |
| --- | --- |
| 依存関係の復元 | ピン留めされたrequirementsを使用した新しい隔離環境でPASS |
| デフォルトのpytestスイート | PASS: **39件成功、1件スキップ**, 警告をエラーとして扱った状態で (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`)。SDKの非推奨警告は残っていません |
| 依存関係の整合性 | PASS: `python -m pip check` 壊れた要件はないと報告 |
| Pythonのコンパイル | PASS: ランタイムのソースとテストをコンパイル |
| Markdown lint | PASS: markdownlint-cli2 0.24.2、Markdownファイル17件、問題ゼロ。長いテーブル/コード行はモジュールのスコープ付き設定により除外 |
| PowerShellの例 | PASS: すべてのPowerShellコードフェンスをネイティブのPowerShellパーサーで解析。解析できるというだけで外部コマンドを実行することはありません |
| 公式SDKのツールルーティング | 5つのツールすべて、両方の検索モード、検証、拒否されるストア、キャンセル、依存関係エラーのケースでPASS。明示的なwire discoveryでは/サーバーの応答を採用し、選択されたバージョンを検証 |
| Stdio JSON-RPC | PASS: discovery、必須の結果型、未対応バージョンエラー `-32022`、リソース欠落エラー `-32602`、MRTR、stderrへのオペレーターログ、および `logLevel` が指定されている場合もプロトコルログ通知なし |
| データベース境界 | 注入したプールを使用してPASS: トランザクション単位のテナントコンテキスト、バインドされたSQL値、ロールバック/エラーおよびキャンセル時の解放 |
| プロバイダー境界 | 実際のHTTPクライアントと注入したトランスポートを使用してPASS: デプロイ、スコープ、リクエスト本文、ベクトル検証、秘匿化されたエラー |
| ドキュメントの例 | Pythonソースの抜粋とSQL/構成構文の/形式チェックをデフォルトのpytestスイートで実行。これらは外部サービスでの実行ではありません |
| Inspector 2.17.0 | 最新の `tools/list` と `tools/call` を、テスト専用の外部依存関係を用いて実際のstdioアプリルーターに対し、5つのツールすべてでPASS/テスト専用の外部依存関係を用いた実際のstdioアプリルーターで |

Inspectorは、公式の2.17.0リリースソースからビルドしました。
`2069a1a4d8c777360621f4c90c04017012bd5fae`、Node.jsを使用して **26.14.0**.
これは **ソースからのビルドによる相互運用性のエビデンスであり、**, という主張ではありません。
公開npmアーティファクトをインストールした。CLIの呼び出しではアプリのPython
インタープリターと
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`、および
`--connect-timeout 15000`を使用しました。各ツールは続いて `--method tools/call`,
その `--tool-name`と明示的な `--tool-args-json`.

SDKではログ通知ヘルパーが非推奨とされています (SEP-2577)。
アプリケーションはこのヘルパーを呼び出さなくなりました。reportツールはサニタイズ済みの行数を
Pythonの `logging` モジュールを通じてstderrに記録します。この変更前は、スイートでヘルパー呼び出しから4つの
メッセージが出力されていましたが、 `MCPDeprecationWarning` 警告をエラーとして扱うようにした結果、現在は問題なく通過します。stdio wireテストでは、リクエストで
が指定されていても
が送信されないこと、stderr行が出力されること、および `notifications/message` が送信されること
`io.modelcontextprotocol/logLevel`、stderr行が出力されること、および
永続的なログレベル変更が存在しないことを検証します。

### 2026-12-04 ログ変更の再検証

スイートは2026-12-04 UTCに、CPython 3.13.17とピン留めされた
`mcp 2.3.0`. `httpx2` は **2.16.2** ではなく
**2.17.0**: 2.17.0: 到達可能なパッケージインデックスは2.16.2までで、PyPIのファイル
ホストはそのマシンからのTLSハンドシェイクに失敗しました。 `mcp 2.3.0` 必要なのは
`httpx2>=2.10.0`ですが、正確な **2.17.0のピン留めはここでは未検証** です。
TLS検証を無効にするフラグもグローバルインストールも使用していません。Inspectorは <strong>このログ変更について</strong> 再実行していません。
上記のInspectorエビデンスは、この変更より前のものです。

## 固定モードのdiscoveryに関する回帰

SDK 2.3.0は、合成discoveryを事前読み込みして `Client(mode="2026-07-28")`;
`session.discover()` リクエストを送らずにそれを返すことがあります。サンプルと
プロトコルテストは現在、 `send_discover("2026-07-28")`を呼び出し、生の応答を検証して
として `DiscoverResult`採用し、確認するようになりました。 `session.protocol_version`.

新しいサンプルエントリーポイントの回帰テストは、元のクライアントでは失敗しました。
discoveryリクエストが送信されなかったことを検出しました。修正済みクライアントでは、
実際のSDKルーティングを通じて成功します。対象を絞ったプロトコル、stdio、ドキュメントのチェックは
**24件成功** (当時はSDKログヘルパーの警告が4件ありましたが、現在は削除済みです):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

上記の結果でフルスイートを再実行しました。それ以前のInspectorのエビデンスは
独立したままであり、このPythonクライアントの修正ではInspectorを再実行していません。

## 未検証であることを明示

- **実環境のPostgreSQL/pgvector/RLS:** 構成済みのシード済みテストデータベースがありません。
  `test_live_database.py` 明示的にスキップします。 `TEST_DATABASE_URL`.
  モックとSQLパーサーは、RLSの証明として扱っていません。
- **Foundry:** 実稼働エンドポイント、デプロイ、Azure資格情報がありません。実際の取り込み、
  プロバイダー認可、類似度の品質、レイテンシ、クォータの挙動は未検証です。
- **VS Code:** デスクトップ操作や、特定のホストビルドとの相互運用テストはありません。
- **コンテナー:** Dockerビルドの/実行も、ベースイメージの/プラットフォーム検証もありません。
- **クラウド:** Azureへのデプロイ、HTTP認可サーバーの/ゲートウェイテスト、
  PostgreSQLのHA/フェイルオーバー、Application Insightsでの受信、クラウドコストの測定もありません。
- **負荷/バックアップ:** 本番規模のベンチマークも、実際のバックアップ/復元テストもありません。

これらは前提条件が明確な外部受け入れテストであり、
実行可能なMCPアプリを古いプロトコルのままにしておく理由ではありません。
[レッスンの/ソースマップは、実装とガイド付きの](../README.md) を区別し、
オペレーターの作業を示します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->