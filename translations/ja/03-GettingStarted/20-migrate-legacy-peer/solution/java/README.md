# Javaでの旧ピア演習

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これは、このレッスンの旧ピア/現行ピア演習のJava版です。
公式の
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
を、 [Python版の解答](../python/README.md) と同じ固定されたピアに接続し、
実際の通信から、どのプロトコルリビジョンが実行されたかを証明します。対象はコア機能
のみです。Java向けの拡張演習はありません。

Java SDK 2.2.0には自動フォールバックがありません。現行クライアントは
(`io.modelcontextprotocol.modern.client`) 2026-07-28のみを話し、決して
送信しません `initialize`。レガシークライアントは (`io.modelcontextprotocol.client`)
2025年のリビジョンを話し、常に `initialize`で開始します
。どちらももう一方へ切り替わりません。そのため、この解答ではダウングレードを明示的な
オプトインの選択肢とし、2026-07-28を必須とするクライアントは
2025-11-25を黙って実行するのではなく、旧ピアに対して明確に失敗することをテストで示します。

まず [レッスン](../../README.md) と
[Java移行カード](../../cards/java.md) を読んでください。これらで、この
スイートが検証するルールを説明しています。

## 前提条件

- Temurin JDK 25 (25.0.5.1+2で確認済み) およびMaven 3.9.x (確認済み
  3.9.11).
- Python 3.10以降を `PATH` 環境に用意してください `python`。ピアは
  Python標準ライブラリのみを使用するため、ピア用に何かをインストールする必要はありません。お使いの
  インタープリターの名前が異なる場合は、 `PYTHON` 環境変数を設定してください。たとえば
  次のようにします `$env:PYTHON = "python3"`.

このプロジェクトでは `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
ログ用に2.0.20、JUnit 6.1.3を固定しています。

## テストを実行する

このフォルダーから実行します。

```powershell
mvn -B -ntp verify
```

次の結果が表示されます `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` および
`BUILD SUCCESS` が約20秒で実行されます。各テストは個別のピアプロセスを起動し、テスト終了時に停止します。
1つのクラスだけを実行するには、次を追加します
`-Dtest=SilentDowngradeTest`.

実行時には、意図的にSDKのログ行もいくつか出力されます。これらは想定どおりです。

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`：レガシーピアがプローブに対し、 `{}`.
- `Ignoring a malformed message from the server` および
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  で応答します。これは、最初に現行トランスポート、次にレガシートランスポートから見た、ゴミデータを返すピアです。
- `Tool call result validation failed`：レガシークライアントが
  `--bad-output`.
- `MCP server process failed with code 1`を拒否します
  ：レガシークライアントがピアを停止すると、Windowsではこの終了コードが報告されます

## スイートの仕組み

このスイートにはMCPサーバーは含まれていません。テストではPythonのピアを
から `../python` 起動します `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| ピア | 説明 |
| --- | --- |
| `auth_error_peer.py` | 厳格な2026-07-28対応のstdioサーバー。 `get_forecast` には `WEATHER_TOKEN=let-me-in`が必要で、そうでなければ `-32010`を返します。 `initialize` には `-32022`を返します。このトークンを指定すると、現行ピアになります。 |
| `legacy_peer.py` | 固定された2025-11-25対応のstdioサーバー。 `--discover-error` 応答方法は `server/discover`: `-32601`, `-32602`, `-32000`, `{}`によって決まり、何も返さない場合もあります。 |
| `broken_peer.py` | 応答しないか、ゴミデータを書き込む停止状態のピア。 |
| `http_peer.py` | 固定された2025-11-25対応のStreamable HTTPサーバー。 `server/discover` 400、401、または403を返します。 |
<!-- markdownlint-enable MD013 -->

のクラスが `src/main/java/com/microsoft/mcp/sample/migration` 演習
の処理を担います。

- `Negotiator` は接続ポリシーです。現行クライアントを使って `server/discover`
  でプローブし、応答から時代を判定します。
  が `Options.allowLegacy()` trueの場合に限り、レガシークライアントにフォールバックします。
  `Options.strict()` フォールバックは一切行いません。
- `RecordingTransport` と `RecordingLegacyTransport` はSDK独自の
  トランスポートをラップし、すべてのJSON-RPCメッセージを1つの `WireTrace`.
- `RevisionProof.prove()` に記録します。
  `requireModern()` はトレースだけから、どのリビジョンが実行されたかを判定します。 `SilentDowngrade` トレースに
  成功した `server/discover` と、その後のすべてのリクエストに `2026-07-28`
  が含まれていることが示されない限り、 `_meta`は例外をスローします。CIのガードとして使用してください。
- `Exercise.tryTool()` と `tryResources()` は、ピアが機能を通知しない場合やツールを一覧表示しない場合に `Outcome`:
  `unsupported` を返します
  (何も送信されていない場合), `failed` リクエストが送信されて失敗した場合は、 `ok`.
- `NegotiationException` にはポリシーの各結果に対応するサブクラスがあります。
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`、および `SilentDowngrade`。テストでは、単に
  何らかの失敗があったかではなく、型を検証します。

### 通信の記録方法

どちらのSDKクライアントも、構築して渡すトランスポートを受け取ります。現行クライアントの
`McpClientTransport` にはメソッドが1つあり、 `exchange()`そのため `RecordingTransport`
実際のトランスポートにリクエストを渡す前に各リクエストを記録し、
返ってくる各メッセージも記録します。 `RecordingLegacyTransport` は
レガシーの `sendMessage()` および `connect()` メソッドでも同じ処理を行います。

クライアントが送信するすべてのメッセージはラッパーを通過するため、送信された
メソッドの一覧は完全です。テストで、クライアントが正確に
`server/discover`, `tools/list`と `tools/call`を送信し、
`initialize` は送信されなかったと検証すれば、これが証明されます。ピアの協力は必要ありません。

## 各テストで証明すること

テスト名は `Class.method`として表示されます。各クラスはPythonのクラスに対応し、
の [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 末尾が
`Tests` ではなく `Test`となっています。たとえば、 `StdioCompatibilityTest` は次に対応します
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| テスト | 証明する内容 | ルール |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | 現行ピアに対して、厳格なクライアントは `2026-07-28`をネゴシエートします。クライアントが送信するのは正確に `server/discover`, `tools/list`, `tools/call`のみで、 `initialize`. `structuredContent` は `outputSchema`に一致し、 `requireModern()` 成功します。 | 複数時代対応クライアントは "<strong>すべき</strong> です。ほかのリクエストを送信する前に、 `server/discover` を使ってプローブする ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | 一覧に `-32022` を含む `2026-07-28` の場合、SDKは1回再試行します。レガシーが許可されていてもフォールバックせず、結果は現行となります。スタブトランスポートを使用します。 `server/discover` 。 | クライアントは <strong>すべき</strong> です。 `supported` 一覧から相互にサポートされているバージョンを選択し、リクエストを再試行する ([バージョン管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | 一覧に `-32022` のみを含む `2099-01-01` の場合、 `NoMutualVersion`をスローします。レガシーが許可されていても同様です。スタブを使用します。 | バージョン管理：「互換性のあるバージョンが存在しない場合は、エラーをユーザーに提示する」；stdio：「 <strong>しては</strong> にフォールバック `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` し、 `-32021` をスロー `ModernPeer`します。スタブを使用します。 | 「認識された現行のJSON-RPCエラーは……現行サーバーであることを示す」 ([バージョン管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`の場合、 `{}` はすべて、レガシーが許可されていると `initialize` に `2025-11-25` フォールバックします。トレースは `server/discover`, `initialize`, `notifications/initialized`, `tools/list`となり、 `requireModern()` はこれを `legacy`. | として拒否します <strong>フォールバックは</strong> 特定の1つのエラーコードを条件としては (ならない) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1秒のプローブタイムアウト内に応答がない場合、許可されていればフォールバックします。厳格なクライアントは `DowngradeRefused` (サーバーの/検出に1秒以内に応答がない") を代わりにスローします。 | 「妥当なタイムアウト時間内に応答しない場合：サーバーはレガシーである」 (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 応答しない、またはゴミデータを返すピアに対しては、 `PeerUnavailable` は7秒以内に例外をスローします。フォールバック後も同様です。トレースは `unproven`. | 実践：すべての待機に上限を設ける |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | 厳格なクライアントが `legacy_peer` (`-32601` および `-32000`) に対して実行されると、 `DowngradeRefused` というメッセージとともに例外をスローします。「サーバーの/検出が-32601で失敗 (メソッドが見つかりません)」。ピアは2025-11-25対応サーバーかもしれませんが、このクライアントは2026-07-28を必須とし、initializeへのフォールバックは行いません。送信されたのは `server/discover` のみです。 | レガシーサーバーに対する現行クライアント：「stdioでは、クライアントは <strong>すべき</strong> です。 `server/discover` を最初に送信して確実に失敗させます。その後、クライアントはユーザーに対して対応可能なエラーを提示します」 ([バージョン管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | プローブを行わない素の現行クライアントは、 `tools/call` を `legacy_peer`に送信します。ピアはこれを2025年のルールに従って実行し、SDKはエラーなしで予測を返します。 `requireModern()` のみが、「トレースでは未検証と判定されます。リクエストには応答がありましたが、ハンドシェイクもディスカバリーも成功していません」と通知します。 | 「プローブを行うことは依然として **推奨されます。**: 一部のレガシーサーバーは、時代を特定できないメソッドを処理する可能性があります。 (たとえば `tools/call`) をレガシーの意味で処理します」 (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDKのレガシークライアントは `initialize` および `notifications/initialized` を送信し、 `2025-11-25`を受け取ります。2025年版を使うには、そのパッケージを選択する必要があります。 `requireModern()` も依然としてトレースを `legacy`. | として拒否します。実践：ダウングレードを明示的な選択にする |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | および `server/discover` の両方が `initialize` 成功したことを示すトレースは、 `conflict`を証明し、 `requireModern()` はこれを拒否します。 | 実践：演習のトレースガード |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` プローブでの (`--guard-discover`) は `PermissionDenied`をスローします。レガシーが許可されている場合も同様です。 | 仕様の文言から意図的に逸脱している演習の部分については、 [フォールバックするタイミングを決める](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | トークンがなければ時代は現行のままで、 `get_forecast` は `failed` 「JSON-RPCエラー-32010：権限が拒否されました。設定してください WEATHER_TOKEN". `requireModern()` が引き続き成功します。 | 実践：認証情報を修正し、ダウングレードはしない |
| `PermissionTest.http401And403NeverTriggerDowngrade` | プローブでのHTTP 401および403は `PermissionDenied`をスローし、 `server/discover` のみが送信されました。SDKの `McpHttpStatusException` は `WWW-Authenticate` チャレンジ (`resource_metadata=` または `insufficient_scope`). | 実践：401および403は [認証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)に起因するものであり、バージョン管理ではありません |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 空の400応答では厳格なクライアントが例外をスローする `DowngradeRefused`。レガシーが許可されている場合、レガシーHTTPクライアントは同じURLでフォールバックし、 `get_forecast` 認証情報がまったくなくても動作します。だからこそ、フォールバックはオプトインになっています。 | 「 `400 Bad Request`では、クライアントは <strong>すべき</strong> フォールバックする前に応答本文を確認する」。「本文が空、または認識可能なモダンJSON-RPCエラーでない場合は、 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | 有効な `structuredContent` は `ok` どちらの時代でも有効です。 | 「サーバーは <strong>しなければならない</strong> このスキーマに準拠する構造化結果を提供する」 ([ツール](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | では、 `--bad-output`モダンクライアントは不正なコンテンツを検証せずに返すため、 `Exercise` が検証し、次のエラーを報告します： `failed` (「構造化コンテンツが無効です: ...」)。レガシークライアントは自身で不正なコンテンツを拒否し、 (「ツール呼び出し結果の検証に失敗しました」)とします。不正なコンテンツはワイヤー上にあるため、ツール自体は実行されています。 | 「クライアントは <strong>すべき</strong> このスキーマに照らして構造化結果を検証する」 (ツール) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | どちらの時代でも、 `resources` と `get_alerts` ツールは `unsupported`。接続後に送信されるリクエストは `tools/list`だけで、 `resources/list` も `tools/call` も送信されません。 | 実践：未サポートと失敗では対処法が異なります。次を参照してください： [未サポートは失敗ではない](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Javaのトレースガードは、次のトランスクリプトにおいてPythonのものと一致します： `../python/traces`: `before` は `legacy` にあり、 `2025-11-25`, `after` は `requireModern()` なしで成功し、 `initialize`そして `fallback` は `legacy` プローブ応答の後にあります。 `-32601` 応答。 | 実践：すべての言語で同じトランスクリプトを確認する |
<!-- markdownlint-enable MD013 -->

## SDKの観察された動作

これらは、2026-12-05にJava SDK 2.2.0、JDK
25.0.5.1+2、Maven 3.9.11、Python 3.13.14をWindows上で使用してテスト実行した結果です。

- **自動フォールバックなし.** モダンクライアントは決して送信せず、 `initialize`また
  バージョンリストは変更できません。 `protocolVersions()` ビルダーメソッド
  はパッケージプライベートで、 (`McpClient.java` L165)、リストのデフォルトは
  `[2026-07-28]` (L91)です。レガシークライアントは常に送信します。 `initialize`。
  両方の時代に対応するには、コード側でクライアントを選びます。 `Negotiator` も同様です。
- **自動プローブなし.** モダンクライアントは `server/discover` を呼び出すのは
  を呼び出したときだけです `discover()`。これを呼び出さないと、古いピアへの呼び出しが
  何も通知されずに成功することがあり、 `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` がそれを示しています。
- **が存在しないこと `resultType` として扱われる `complete`.** 2025年の応答には
  `resultType`がなく、モダンクライアントはそれを受け入れます。
  [レッスン18のJava README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  にも同じ欠落が説明されています。
- **応答は `{}` としてデコードされる `DiscoverResult`.** SDKはデフォルト値を補い、
  警告をログに記録します。 `Negotiator` は生の応答を確認して
  `supportedVersions`いるため、 `{}` はレガシーとして扱われます。
- **モダンクライアントは検証しない `outputSchema`.** `Exercise` はSDK独自の
  `structuredContent` を使って検証する `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **レガシークライアントは `outputSchema`** を有効にすると
  `enableCallToolSchemaCaching(true)`を確認します。その後、次をスローします：
  `IllegalArgumentException` (「ツール呼び出し結果の検証に失敗しました」)。
  キャッシュが有効な場合は、さらに `tools/list` の内部で `initialize()`も送信します。そのため、
  フォールバックのトレースは次で終わります： `tools/list`.
- **`-32022` は一度再試行される** クライアントのバージョンのうち最初に
  エラーの `supported` リストに含まれるものが使われます。そうでなければ、クライアントは例外をスローします。
  `McpException`. `-32021` は `McpMissingClientCapabilityException`,
  のサブクラスとして到着する `McpException`.
- **HTTPエラーでは詳細が保持される.** `McpHttpStatusException` には
  `statusCode()`, `headers()`と `body()`が含まれるため、
  `WWW-Authenticate` チャレンジを読み取って認証フローを開始できます。
- **モダンstdioトランスポートはJSON-RPC以外の行を破棄する**, そのため、
  不正なデータを返すピアは応答のないピアのように見えます。プローブは次の状態で終わります：
  `McpTimeoutException`.
- **stdioのフォールバックではピアを再起動する.** 2つのクライアントはトランスポートを共有しないため、
  レガシークライアントは新しいプロセスを起動します。HTTPでは
  同じURLを再利用します。

## 未サポートとして想定される機能

これらはJava SDK 2.2.0が提供していない機能です。テストでは
失敗ではなく、想定どおりとして扱います：

- **両方の時代に対応する自動モード.** Pythonの `mode="auto"` およびTypeScriptの
  `versionNegotiation: { mode: 'auto' }` に相当するJavaの機能はありません。
  根拠は [SDKの観察された動作](#observed-sdk-behavior)にあります。そのため、
  Pythonの `test_sdk_auto_mode_downgrades_on_a_bare_401` に対応するJavaの
  機能はありません。自動的にダウングレードするモードはありません。
- **モダンクライアントでのプロトコルバージョンの選択.**
- **モダンクライアントでの出力スキーマ検証.** `Exercise` が行います。
- **が存在しない場合の拒否 `resultType`.** デコードされた結果からは
  そのフィールドが存在しなかったかどうかが分からないため、トレースガードだけが確認手段です。
- **Tasksを含む拡張機能.** 次を参照してください：
  [カード](../../cards/java.md#tier-and-extensions).

## LangChain4jではなく公式SDK

このテストスイートでは `io.modelcontextprotocol.sdk:mcp`を使用しています。これは
上の公式Java SDKです。 [SDK一覧](https://modelcontextprotocol.io/docs/sdk)。LangChain4jは
公式MCP SDKではなく、LangChain4jのサンプルは2026-07-28時点の適合性を示すものではありません。
Spring AI 2.1.0は公式SDKを基盤にしていますが、
を設定しない限り、レガシープロトコルを使用します。 `protocol: MODERN`については、次の
[カード](../../cards/java.md#choose-the-library).

## 未検証

- **サンプルCI.** このフォルダーは `.github/samples.json`に登録されており、
  `python .github/scripts/samples_ci.py --run` ローカルでは (19件のテストが合格しました。).
  ただし、GitHub Actionsではまだ実行されていません。Mavenジョブでピアを起動するには、
  ランナーにPythonが必要です。
- **macOSとLinux.** 実行したのはWindowsのみです。ピアとタイムアウトはOSに
  依存しませんが、ログの行は異なる場合があります。
- **Spring AI `protocol: MODERN`.** このテストスイートではSDKを直接使用しています。
- **`-32022`, `-32020`と `-32021` 実際のピアから.** それらを送信する固定ピアはない
  ため、これらのテストではスタブトランスポートを使用します。
- **HTTP 5xx、405、3xx、およびHTTPタイムアウト.** `Negotiator` を障害として
  扱います (`PeerUnavailable`)が、それらを送信する固定ピアがないため、
  テストではカバーしていません。
- **トレース内の不正な行.** モダンstdioトランスポートはそれを
  より前に `RecordingTransport` 破棄するため、トレースには現れません。
- **`modern_peer.py`.** Python SDKが必要です。このテストスイートでは、
  標準ライブラリの `auth_error_peer.py` をトークン付きのモダンピアとして使用するため、
  Python用に何かをインストールする必要はありません。
- **Pythonのその他のチェック.** `RegistrationTests` はPythonサーバーの登録を確認し、
  `x-mcp-header` さらに
  `test_fresh_captures_match_the_committed_traces` Python SDKを使ってトランスクリプトを再記録します。
  このテストスイートはクライアントのみを対象としており、どちらも備えていません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->