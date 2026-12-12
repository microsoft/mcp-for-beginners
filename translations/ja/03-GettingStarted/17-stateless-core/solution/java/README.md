# Javaによるステートレスなコア

> このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ディスカバリー、リクエストごとのメタデータ、明示的なハンドル、およびレプリカ間の
認可について、公式MCP Java SDKを使って学びます。HTTP
[レッスンとローカル専用のIDに関する警告](../../README.md) モードを実行する前に
お読みください。

この移植版ではSDKの最新APIのみを使用し、 `io.modelcontextprotocol.modern`。この実装では
レガシーの `io.modelcontextprotocol.server` および
`io.modelcontextprotocol.client` パッケージやSpringを使用していません。この実装はPython、
TypeScript、C# の実装と同様に動作し、同じ言語非依存テストに合格します。

## 前提条件とセットアップ

Eclipse Temurin JDK 25.0.5.1+2、Apache Maven 3.9.x、および標準ライブラリのテストランナー用にPython 3.13.17を使用してください。
このディレクトリで:

```powershell
mvn -B -ntp clean verify
```

これは `--release 25`でコンパイルされ、JUnitテストを3つ実行し、
実行可能なjarを2つ作成します: `target\server.jar` および `target\client.jar`。コンパイルでは
警告をエラーとして扱います。

固定バージョンは次のとおりです:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` およびJackson 3のJSON
  マッパー).
- `tomcat-embed-core` SDKを実行するサーブレットコンテナの11.0.29、
  `HttpServletMcpTransport`.
- `slf4j-simple` STDIOをクリーンに保つためstderrにログを出力する2.0.20。
- JUnit 6.1.3。

SDK自体は `reactor-core` 3.9.0-RC1を取り込みます。これは
`mcp-core` 2.2.0で指定されているバージョンです。このサンプルでは上書きしません。

ソースファイルは次の場所にあります: `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` には2つのツールと共有バスケットストアがあります:
  呼び出し元にバインドされたサーバー発行ハンドル、有効期限300秒、および
  バスケット数の上限100。
- `StatelessServer.java` はSDKの1つを `McpServer` STDIOで実行し、または `--http`
  はゲートウェイの背後でTomcatレプリカを2つ実行します。
- `LocalBoundary.java` はOrigin、Host、および
  教育用トークンをチェックするサーブレットフィルターです。トランスポート
  コンテキストを通じて呼び出し元をSDKに渡します。
- `Gateway.java` はラウンドロビン方式のHTTPゲートウェイで、各レスポンスに `X-Replica` ヘッダーを追加します
  。
- `StatelessClient.java` はSDKクライアントです。ディスカバリー、非対応バージョンの
  プローブ、キャッシュヒント、および別のレプリカでも引き続き使えるハンドルを扱います。

## 実行

```powershell
java -jar target\client.jar
```

クライアントは `target\server.jar` をSTDIO経由で起動し、次を出力します:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

クライアントはリビジョンを固定して実際のディスカバリーを行い、レガシーへの
フォールバックはありません。

HTTPの場合は、このサーバーを起動したままにします:

```powershell
java -jar target\server.jar --http
```

次が出力されます `{"url":"http://127.0.0.1:8017/mcp"}`。 `--port 0` を選択して
空いているポートを指定します。別のターミナルで:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

次を確認します `Created on A; continued on B` (または `B` 次に `A`) および
`Documents: guide`。Ctrl+Cでサーバーを停止します。

## 検証

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

次を確認します:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **プロトコルテスト:** 5つのテストが成功します。
- **トランスクリプトテスト:** 共有
  ワイヤートランスクリプトの全9ステップを再生するテストが1つ成功します。
- **インスペクター:** ツールが次の順序で2つ表示されます: `create_basket` 続いて
  `add_document`.

テストでは各自のサーバーを起動して停止します。APIの出典と証拠に関する
制限については [レッスン](../../README.md#inspector-and-source-provenance).

## この場合のJava SDKの機能と非対応機能

SDKがプロトコルのコアを処理します。このサンプルでは次の処理をSDKに任せています:

- `server/discover` およびリクエストごとの `_meta` エンベロープ。これを含まないリクエストは
  `_meta` Invalid Paramsになります (`-32602`)。非対応バージョンの場合は
  `-32022`となり、対応バージョンは `data.supported`.
- キャッシュヒント。 `ToolsFeature.ofSync` の既定値は `tools/list` です `ttlMs=0` および
  `cacheScope=private`。リポジトリはツールを固定順で返します。
- が `Mcp-Method` および `Mcp-Name` ヘッダーと本文で一致するかを確認し、
  `-32020` 不一致の場合は
- 各ツールの入力スキーマと
  出力スキーマに照らして、ツール引数と構造化された結果を検証すること。
- によるHostヘッダーのチェック `DefaultServerTransportSecurityValidator`.
- HTTPではセッションヘッダーはありません。各リクエストは個別に処理されるため、
  ゲートウェイはどちらのレプリカにもリクエストを送れます。

サンプル独自の処理もあります。また、実装されていない部分もあります:

- **Originの検証。.** このレッスンでは次の `http` Originのみを受け入れます:
  `localhost` または `127.0.0.1`。空のOriginおよびループバック以外のOriginには403を返します。
- **呼び出し元のID。.** Bearerトークンから呼び出し元へのマッピングはサンプルコードであり、
  文書化されている2つのローカル用教育トークンのみを受け入れます。SDKは、
  `contextExtractor` 呼び出し元をツールに渡すフックを提供します。STDIOでは
  ヘッダーがないため、呼び出し元は `local-process`.
- **非対応バージョンのプローブ。.** SDKクライアントは常に独自のプロトコル
  リクエストエンベロープを手動で構築し、 `1900-01-01` それを
  メソッド経由でSDKトランスポートに送信します。 `exchange` 。
- **レプリカとゲートウェイ。.** ストアと、複数回のラウンドトリップにわたるリクエスト状態を保護するキーは、両方のレプリカで共有されます。
  別々のプロセスで構成されたフリートには、データベースと設定済みの共有キーが必要です。
  ゲートウェイはサンプルコードであり、SDKの一部ではありません。
  。
- **未検証の機能。.** 複数回のラウンドトリップを伴うリクエスト (`input_required`),
  `subscriptions/listen`やリソースはSDKでサポートされていますが、このレッスンでは使用していない
  ため、テストでは検証しません。
- **非対応。.** Java SDK 2.2.0はTasks拡張をサポートしていません
  ([サーバー](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [クライアント](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  このサンプルは拡張機能のサポートを主張するものではありません。
- **APIの安定性.** 最新APIは3.0まではマイナーリリースで変更される可能性があります。
- **一時ディレクトリ.** Tomcatは
  `%TEMP%\mcp-for-beginners-17-java`の下に空の一時ディレクトリを作成します。実行後に削除できます。

## 移行による差分

ここでは、2025-11-25リビジョン向けに作成されたJavaサーバーからの変更点を示します。
出典:
[Java SDK 2.2.0リリースノート](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[変更履歴](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCPサーバー (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCPクライアント (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
および [仕様の変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x系統内のAPI変更については、
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **APIの選択.** 2025-11-25当時のサーバーでは、レガシーの
  `io.modelcontextprotocol.server.McpServer`を使用します。このサーバーでは
  `io.modelcontextprotocol.modern.server.McpServer`を使用します。プロトコルは
  パッケージを選んで指定します。自動で切り替わることはありません。
- **ハンドシェイク.** と `initialize` の `notifications/initialized` 交換は廃止されました。最新サーバーは
  を拒否し、 `initialize` 非対応バージョンの
  エラーを返します。クライアントは `server/discover`を呼び出すか、リクエストを直接送信します。
- **機能とバージョン.** これらは以前、接続ごとに一度ネゴシエーションされていました。現在は
  すべてのリクエストに含まれ、 `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`および
  `clientInfo`).
- **セッション.** はありません `Mcp-Session-Id` ヘッダーも、セッションごとの状態もありません。
  サーバーはセッションヘッダーを送信しません。状態は、
  呼び出し元にバインドされたサーバー発行ハンドルに保持されます。
- **HTTPヘッダー.** クライアントは `Mcp-Method` および `Mcp-Name`を送信し、サーバーは
  これらを本文と照合します。
- **カタログ.** サーバーに登録された仕様は、
  次のような実装するリポジトリに置き換えられます: `McpSyncToolRepository`。キャッシュ
  ヒントも利用できます。
- **サーバーからクライアントへのリクエスト.** サンプリング、エリシテーション、ルート、およびpingは
  結果に置き換えられます。ルート、サンプリング、およびロギングは `input_required` 非推奨です。
  。

レガシーのステートレスオプション (`McpStatelessSyncServer` を指定した
`HttpServletStatelessServerTransport`) ものは2026-07-28プロトコルではありません。引き続き
2025-11-25以前のリビジョンを使用します。2.2.0のリリースノートによると、最新の
パッケージは、この「最新のステートレス」プロトコルを
「レガシーのステートレス」実装と区別するために存在します。Spring AI 2.1.0を使用する場合は、
`MODERN` モードを明示的に選択してください。レガシーが既定であっても、サーバーが準拠することにはなりません
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->