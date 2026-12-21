# Javaによるステートレスなコア

> このレッスンでは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ディスカバリー、リクエストごとのメタデータ、明示的なハンドル、およびレプリカ間の
認可について、公式MCP Java SDKを使って学びます。
[レッスンとローカル限定のIDに関する警告](../../README.md) HTTP
モードを実行する前にお読みください。

この移植版では、SDKのモダンAPIのみを使用します。 `io.modelcontextprotocol.modern`。これは
レガシーの `io.modelcontextprotocol.server` や
`io.modelcontextprotocol.client` パッケージ、Springを使用しません。Python、
TypeScript、C# のソリューションと同じ動作をし、言語に依存しない同一のテストに合格します。

## 前提条件とセットアップ

Eclipse Temurin JDK 25.0.5.1+2、Apache Maven 3.9.x、標準ライブラリのテストランナー用にPython 3.13.17を使用してください。
このディレクトリで実行します。

```powershell
mvn -B -ntp clean verify
```

これを使ってコンパイルし、 `--release 25`を実行するとJUnitテストが3件実行され、実行可能なJARが2つビルドされます。
実行可能なJARは次のとおりです。 `target\server.jar` および `target\client.jar`。コンパイル時には
警告をエラーとして扱います。

バージョン固定は次のとおりです。

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` およびJackson 3 JSON
  マッパー).
- `tomcat-embed-core` SDKを実行するサーブレットコンテナの11.0.29、
  `HttpServletMcpTransport`.
- `slf4j-simple` STDIOをクリーンに保つためstderrにログを出力する2.0.20。
- JUnit 6.1.3。

SDK自体は `reactor-core` 3.9.0-RC1を依存関係として取り込みます。これは
`mcp-core` が指定するバージョン2.2.0です。このサンプルでは上書きしません。

ソースファイルは `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` にあり、2つのツールと共有バスケットストアが含まれています。
  呼び出し元に紐づくサーバー発行ハンドル、有効期限300秒、
  バスケット数の上限100。
- `StatelessServer.java` は1つのSDK `McpServer` をSTDIO上で実行し、または `--http`
  はゲートウェイの背後で2つのTomcatレプリカを実行します。
- `LocalBoundary.java` はOrigin、Host、および
  ティーチングトークンのチェックを行うサーブレットフィルターです。呼び出し元をトランスポート
  コンテキスト経由でSDKに渡します。
- `Gateway.java` はラウンドロビン方式のHTTPゲートウェイで、各レスポンスに `X-Replica` ヘッダーを追加します。
  に
- `StatelessClient.java` はSDKクライアントです。ディスカバリー、未対応バージョンの
  プローブ、キャッシュヒント、および別のレプリカでも使い続けられるハンドルを扱います。

## 実行

```powershell
java -jar target\client.jar
```

クライアントは `target\server.jar` をSTDIO経由で起動し、次を出力します。

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

クライアントはリビジョンを固定して実際のディスカバリーを行い、レガシーの
フォールバックはありません。

HTTPの場合は、このサーバーを起動したままにします。

```powershell
java -jar target\server.jar --http
```

次の内容が出力されます。 `{"url":"http://127.0.0.1:8017/mcp"}`。 `--port 0` を使って
空きポートを選択してください。別のターミナルで次を実行します。

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

次の内容が表示されます。 `Created on A; continued on B` (または `B` の後に `A`) および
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

次の結果になることを確認します。

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **プロトコルテスト:** テストが5件すべて成功。
- **トランスクリプトテスト:** テストが1件成功し、
  共有ワイヤートランスクリプトの9つのステップすべてを再生。
- **インスペクター:** ツールが次の順序で2つ表示されます。 `create_basket` その後
  `add_document`.

テストでは、それぞれ独自にサーバーを起動および停止します。APIの出典と証拠の
制限については、 [レッスンを参照してください。](../../README.md#inspector-and-source-provenance).

## このJava SDKがここで行うことと行わないこと

プロトコルのコア部分はSDKが処理します。このサンプルでは、次の機能をSDKに任せています。

- `server/discover` およびリクエストごとの `_meta` エンベロープ。
  `_meta` がないリクエストはInvalid Paramsを返します (`-32602`)。未対応のバージョンの場合は、
  `-32022`が返され、サポート対象のバージョンが一覧表示されます。 `data.supported`.
- キャッシュヒント。 `ToolsFeature.ofSync` のデフォルトは `tools/list` で、 `ttlMs=0` および
  `cacheScope=private`です。リポジトリはツールを固定順序で返します。
- と `Mcp-Method` ヘッダーが本文と一致するかを確認し、 `Mcp-Name` 不一致の場合は
  `-32020` を返します。
- 各ツールの入力
  スキーマと出力スキーマに対する、ツール引数および構造化された結果の検証。
- によるHostヘッダーのチェック。 `DefaultServerTransportSecurityValidator`.
- HTTPではセッションヘッダーを使用しません。各リクエストは個別に処理されるため、
  ゲートウェイはどちらのレプリカにもリクエストを送信できます。

サンプル独自の実装もあれば、未実装の部分もあります。

- **Originの検証。.** このレッスンでは、 `http` のOriginのみを許可します。
  `localhost` または `127.0.0.1`。空のOriginおよびループバック以外のOriginには403を返します。
- **呼び出し元のID。.** ベアラートークンから呼び出し元へのマッピングはサンプルコードで、
  文書化された2つのローカル用ティーチングトークンのみを受け入れます。呼び出し元をツールに渡す
  `contextExtractor` フックはSDKが提供します。STDIOでは
  ヘッダーがないため、呼び出し元は `local-process`.
- **未対応バージョンのプローブ。.** SDKクライアントは常に独自のプロトコル
  バージョンを送信します。クライアントは `1900-01-01` リクエストエンベロープを手動で構築し、
  SDKトランスポートの `exchange` メソッド経由で送信します。
- **レプリカとゲートウェイ。.** 2つのレプリカは同一のJVMで実行され、バスケット
  ストアと、複数回の往復にわたるリクエスト状態を保護するキーを共有します。
  別々のプロセスからなるフリートでは、データベースと設定済みの共有キーが必要です。
  ゲートウェイはサンプルコードであり、SDKの一部ではありません。
- **未検証。.** 複数回の往復を伴うリクエスト (`input_required`),
  `subscriptions/listen`やリソースはSDKでサポートされていますが、このレッスンでは使用していない
  ため、テストでは検証しません。
- **未サポート。.** Tasks拡張機能はJava SDK 2.2.0でサポートされていません。
  ([サーバー](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [クライアント](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  このサンプルは、拡張機能のサポートを主張するものではありません。
- **APIの安定性。.** モダンAPIは、3.0まではマイナーリリースで変更される可能性があります。
- **一時ディレクトリ。.** Tomcatは空の一時ディレクトリを
  `%TEMP%\mcp-for-beginners-17-java`の下に作成します。実行後に削除できます。

## 移行による差分

以下は、2025-11-25リビジョン向けに作成されたJavaサーバーからの変更点です。
出典:
[Java SDK 2.2.0のリリースノート](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
および [仕様の変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x系列内のAPI変更については、
[MIGRATION-2.0.mdを参照してください。](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **APIの選択.** 2025-11-25当時のサーバーでは、レガシーの
  `io.modelcontextprotocol.server.McpServer`を使用します。このサーバーでは
  `io.modelcontextprotocol.modern.server.McpServer`を使用します。プロトコルは
  パッケージを選んで指定します。自動で切り替わることはありません。
- **ハンドシェイク.** と `initialize` の `notifications/initialized` 交換はなくなりました。モダンサーバーは
  を未対応バージョンとして拒否します。クライアントは `initialize` エラーを受け取ります。クライアントは
  を呼び出すか、リクエストを直接送信します。 `server/discover`。
- **ケイパビリティとバージョン.** これらは接続ごとに一度ネゴシエーションされていました。現在は
  各リクエストに含まれ、 `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`と
  `clientInfo`).
- **セッション.** ヘッダーはなく、セッションごとの状態もありません。 `Mcp-Session-Id` 。
  サーバーはセッションヘッダーを送信しません。状態は呼び出し元に紐づく、サーバー発行ハンドルに保持されます。
  。
- **HTTPヘッダー.** クライアントは `Mcp-Method` と `Mcp-Name`を送信し、サーバーは
  本文と照合します。
- **カタログ.** サーバーに登録された仕様は、
  などの実装するリポジトリに置き換えられ、 `McpSyncToolRepository`にはキャッシュ
  ヒントが含まれます。
- **サーバーからクライアントへのリクエスト.** サンプリング、エリシテーション、ルート、およびpingは
  結果に置き換えられます。 `input_required` ルート、サンプリング、ロギングは
  非推奨です。

レガシーのステートレスオプション (`McpStatelessSyncServer` を
`HttpServletStatelessServerTransport`) と併用しても、2026-07-28のプロトコルにはなりません。引き続き
2025-11-25およびそれ以前のリビジョンを使用します。2.2.0のリリースノートによると、モダン
パッケージは「この『モダンでステートレス』なプロトコルを、
『レガシーでステートレス』な実装と区別するため」に存在します。Spring AI 2.1.0を使用する場合は、
`MODERN` モードを明示的に選択してください。レガシーがデフォルトでも、サーバーが準拠するとは限りません。
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->