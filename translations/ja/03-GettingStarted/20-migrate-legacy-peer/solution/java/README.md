# Javaでの旧ピア演習

> このレッスンでは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これは、このレッスンの旧ピア／/新ピア演習のJava版です。
公式の
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
を、 [Pythonソリューション](../python/README.md) と同じ固定されたピアに接続し、
どのプロトコルリビジョンが実行されたかを通信記録から証明します。扱うのはコア機能のみです。
Java向けの拡張演習はありません。

Java SDK 2.2.0には自動フォールバックがありません。モダンクライアントは
(`io.modelcontextprotocol.modern.client`) 2026-07-28のみを使用し、決して
を送信しません `initialize`。レガシークライアントは (`io.modelcontextprotocol.client`)
2025年のリビジョンを使用し、常に `initialize`から開始します
。どちらも他方へ切り替わりません。そのため、このソリューションではダウングレードを明示的な
オプトイン方式にし、2026-07-28を必須とするクライアントが、2025-11-25をひそかに実行するのではなく、旧ピアに対して明確に失敗することをテストで示します。
。

まず [レッスン](../../README.md) と
[Java移行カード](../../cards/java.md) を読んでください。これらでは、この
スイートで検証するルールを説明しています。

## 前提条件

- Temurin JDK 25 (25.0.5.1+2で確認済み) およびMaven 3.9.x (確認済みバージョンは
  3.9.11).
- Python 3.10以降を `PATH` として `python`指定してください。ピアは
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

約20秒で `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` と
`BUILD SUCCESS` が表示されます。各テストは専用のピアプロセスを起動し、テスト終了時に停止します。単一のクラスを実行するには、次を追加します。
。
`-Dtest=SilentDowngradeTest`.

実行時にはSDKのログ行も意図的にいくつか出力されます。これらは想定どおりです。

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`：レガシーピアがプローブに対して `{}`.
- `Ignoring a malformed message from the server` と
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  で応答しました。これは、まずモダントランスポート、次にレガシートランスポートから見た、ゴミデータを返すピアです。
- `Tool call result validation failed`：レガシークライアントが
  `--bad-output`.
- `MCP server process failed with code 1`を拒否しました。
  ：レガシークライアントがピアを停止すると、Windowsではこの終了コードが報告されます。

## スイートの仕組み

このスイートにはMCPサーバーは含まれていません。テストではPythonのピアを起動します。
を `../python` から使用します。 `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| ピア | 内容 |
| --- | --- |
| `auth_error_peer.py` | 厳格な2026-07-28 stdioサーバー。 `get_forecast` には `WEATHER_TOKEN=let-me-in`が必要です。そうでなければ `-32010`を返します。 `initialize` で応答し、 `-32022`を含む場合はモダンピアです。 |
| `legacy_peer.py` | 固定された2025-11-25 stdioサーバー。 `--discover-error` 応答方法を選択し、 `server/discover`: `-32601`, `-32602`, `-32000`, `{}`または無応答を返します。 |
| `broken_peer.py` | 無応答またはゴミデータを返す停止中のピア。 |
| `http_peer.py` | 固定された2025-11-25 Streamable HTTPサーバー。 `server/discover` 400、401、または403で応答します。 |
<!-- markdownlint-enable MD013 -->

内のクラスが `src/main/java/com/microsoft/mcp/sample/migration` このラボの作業を
担います。

- `Negotiator` は接続ポリシーです。 `server/discover`
  モダンクライアントでプローブし、応答から時代を判定します。
  が `Options.allowLegacy()` trueの場合に限り
  `Options.strict()` レガシークライアントへフォールバックします。
- `RecordingTransport` は `RecordingLegacyTransport` SDK独自のトランスポートをラップし、すべてのJSON-RPCメッセージを単一の
  に記録します。 `WireTrace`.
- `RevisionProof.prove()` トレースだけから、どのリビジョンが実行されたかを判定します。
  `requireModern()` は、トレースに `SilentDowngrade` が
  成功したことと、その後のすべてのリクエストに `server/discover` が含まれていることが示されない限り、例外をスローします。 `2026-07-28`
  は `_meta`。CIのガードとして使用してください。
- `Exercise.tryTool()` と `tryResources()` は、ピアが機能をアドバタイズしていない場合、またはツールを一覧表示しない場合に `Outcome`:
  `unsupported` を返します。
  (何も送信されなかった場合は), `failed` リクエストを送信して失敗した場合は `ok`.
- `NegotiationException` には、ポリシーの各結果に対応するサブクラスがあります。
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`、および `SilentDowngrade`です。テストでは、単に失敗したかどうかではなく、型を検証します。
  。

### 通信記録の方法

どちらのSDKクライアントも、構築して渡すトランスポートを受け取ります。モダンクライアントの
`McpClientTransport` には1つのメソッド、 `exchange()`があるため、 `RecordingTransport`
リクエストを実際のトランスポートに渡す前に各リクエストを記録し、
返ってきた各メッセージも記録します。 `RecordingLegacyTransport` は
レガシークライアントの `sendMessage()` と `connect()` メソッドでも同様に動作します。

クライアントが送信するすべてのメッセージはラッパーを通るため、送信された
メソッドのリストは完全です。テストでクライアントが厳密に
`server/discover`, `tools/list`と `tools/call`を送信したと検証すれば、
`initialize` が送信されなかったことを証明できます。ピアが協力する必要はありません。

## 各テストが証明すること

テスト名は `Class.method`として表示されます。各クラスは、名前が
で終わる [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 内のPythonクラス
`Tests` ではなく `Test`を反映しています。たとえば、 `StdioCompatibilityTest` を反映するのは
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| テスト | 証明する内容 | ルール |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | モダンピアに対して、厳格なクライアントは `2026-07-28`をネゴシエートします。クライアントは厳密に `server/discover`, `tools/list`, `tools/call`を送信するため、 `initialize`. `structuredContent` は `outputSchema`と一致し、 `requireModern()` 成功します。 | デュアル時代対応クライアントは "<strong>するべき</strong> 他のリクエストを送る前に `server/discover` でプローブする」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | 次のような `-32022` を一覧表示する `2026-07-28` と、SDKは `server/discover` 一度再試行します。レガシーが許可されている場合でも、結果はフォールバックなしのモダンになります。スタブトランスポートを使用します。 | クライアントは <strong>するべき</strong> サポート対象のバージョン一覧から相互にサポートされるバージョンを選択し、リクエストを再試行 `supported` する」 ([バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | 次のような `-32022` のみを一覧表示する `2099-01-01` は例外をスローし、 `NoMutualVersion`ます。レガシーが許可されている場合でも同様です。スタブを使用します。 | バージョニング：「互換性のあるバージョンがない場合は、エラーをユーザーに表示する」。stdio：「 <strong>しない</strong> でフォールバック `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` し、 `-32021` 例外をスロー `ModernPeer`します。スタブを使用します。 | 「認識済みのモダンJSON-RPCエラーは……モダンサーバーであることを示す」 ([バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`、そして `{}` はすべて、レガシーが許可されている場合に `initialize` へフォールバックします。トレースは `2025-11-25` となり、 `server/discover`, `initialize`, `notifications/initialized`, `tools/list`はこれを `requireModern()` として拒否します。 `legacy`. | フォールバックは <strong>してはならない</strong> 特定の1つのエラーコードを条件に」 (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1秒のプローブタイムアウト内に応答がない場合、許可されていればフォールバックします。厳格なクライアントは代わりに `DowngradeRefused` (「サーバーの/を1秒以内に検出できなかった」) として例外をスローします。 | 「妥当なタイムアウト内に応答がない場合、サーバーはレガシーである」 (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 無応答またはゴミデータを返すピアは、フォールバック後でも7秒以内に `PeerUnavailable` 例外をスローします。トレースは `unproven`. | プラクティス：すべての待機時間に上限を設ける |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | 厳格なクライアントが `legacy_peer` (`-32601` および `-32000`) に対して `DowngradeRefused` 「サーバー/の検出に失敗しました（-32601） (Method not found)」というメッセージで例外をスローします。ピアは2025-11-25サーバーかもしれませんが、このクライアントは2026-07-28を必須とし、initializeへのフォールバックは行いません。送信されたのは `server/discover` だけです。 | レガシーサーバーに対するモダンクライアント：「stdioでは、クライアントは <strong>するべき</strong> を送信 `server/discover` して確実に失敗させるべきです。その後クライアントは、ユーザーに実行可能なエラーを提示します」 ([バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | プローブのない単純なモダンクライアントは、 `tools/call` を `legacy_peer`へ送信します。ピアはこれを2025年のルールで実行し、SDKはエラーなしで予報を返します。 `requireModern()` だけが次のように示します。「トレースは未検証を示しています。リクエストには応答がありましたが、ハンドシェイクも検出も成功していません」。 | 「プローブは依然として <strong>推奨される</strong>: 一部のレガシーサーバーは……時代が曖昧なメソッドを処理する可能性がある (たとえば `tools/call`) をレガシーのセマンティクスで」 (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDKのレガシークライアントは `initialize` および `notifications/initialized` を送信し、 `2025-11-25`を受け取ります。2025を使用するには、そのパッケージを選ぶ必要があります。 `requireModern()` もトレースを `legacy`. | として拒否します。 |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | プラクティス：ダウングレードを明示的な選択にする `server/discover` と `initialize` の両方が成功したトレースは、 `conflict`を証明し、 `requireModern()` はそれを拒否します。 | プラクティス：ラボのトレースガード |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` プローブの (`--guard-discover`) は、 `PermissionDenied`をスローします。レガシーが許可されている場合でも同様です。 | これは仕様の文言から意図的に逸脱したラボの動作です。詳しくは [フォールバックするタイミングを判断する](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | トークンがない場合、時代はモダンのままで、 `get_forecast` は `failed` 「JSON-RPCエラー -32010：権限がありません。次を設定してください： WEATHER_TOKEN". `requireModern()` の状態でも成功します。 | プラクティス：認証情報を修正し、決してダウングレードしない |
| `PermissionTest.http401And403NeverTriggerDowngrade` | プローブでのHTTP 401および403は `PermissionDenied`例外をスローし、送信されるのは `server/discover` だけです。SDKの `McpHttpStatusException` は `WWW-Authenticate` チャレンジを保持します (`resource_metadata=` または `insufficient_scope`). | プラクティス：401および403は [認証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)に由来し、バージョニングではありません |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 空の400応答ではstrictクライアントが例外をスローする `DowngradeRefused`。legacyが許可されている場合、legacy HTTPクライアントは同じURLでフォールバックし、 `get_forecast` 認証情報がまったくなくても動作します。そのためフォールバックはオプトインです。 | 「 `400 Bad Request`では、クライアントは <strong>すべき</strong> フォールバックする前にレスポンス本文を調べる」。「本文が空、または認識可能なmodern JSON-RPCエラーでない場合は、 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | 有効な `structuredContent` は `ok` どちらの時代でも有効です。 | 「サーバーは <strong>必ず</strong> このスキーマに適合する構造化結果を提供しなければならない」 ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | では `--bad-output`modernクライアントは不正なコンテンツを検証せずに返すため、 `Exercise` が検証し、次のエラーを報告します `failed` (「無効な構造化コンテンツ: ...」)。legacyクライアントはそれ自体で拒否します (「ツール呼び出し結果の検証に失敗しました」)。不正なコンテンツはワイヤー上にあるため、ツールは実行されています。 | 「クライアントは <strong>すべき</strong> このスキーマに照らして構造化結果を検証する」 (tools) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | どちらの時代でも、 `resources` と `get_alerts` ツールは `unsupported`。接続後に送信される唯一のリクエストは `tools/list`も `resources/list` も `tools/call` も送信されません。 | 実践: unsupportedとfailedでは修正方法が異なります。こちらを参照してください: [Unsupportedはfailedではない](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | のトランスクリプトでは、JavaのトレースガードはPythonのものと一致します `../python/traces`: `before` は `legacy` では `2025-11-25`, `after` は成功し `requireModern()` なしで `initialize`、また `fallback` は `legacy` の後に `-32601` probe応答。 | 実践: すべての言語を同じトランスクリプトで確認する |
<!-- markdownlint-enable MD013 -->

## 観測されたSDKの動作

これらは、Java SDK 2.2.0、JDK
25.0.5.1+2、Maven 3.9.11、Python 3.13.14を使い、2026-12-05にWindowsでテスト実行した結果です。

- **自動フォールバックなし.** modernクライアントは決して `initialize`を送信せず、
  バージョンリストを変更することはできません。 `protocolVersions()` ビルダーメソッド
  はpackage-private (`McpClient.java` L165)で、リストの既定値は
  `[2026-07-28]` (L91)です。legacyクライアントは常に `initialize`を送信します。
  両方の時代をサポートするには、コードでクライアントを選択します。 `Negotiator` も同様です。
- **自動プローブなし.** modernクライアントは `server/discover` の場合にのみ呼び出します
  あなたが呼び出す `discover()`。そうしないと、古いpeerへの呼び出しが成功しても
  気づかれないことがあります。これは `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` が示しています。
- **欠落した `resultType` は `complete`.** に該当する
  `resultType`2025年の応答には
  [がなく、modernクライアントはそれを受け入れます。](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  lesson 18 Java READMEにも同じギャップが記載されています。
- **A `{}` 応答は `DiscoverResult`.** としてデコードされます。SDKは既定値を補完し、
  警告をログに記録します。 `Negotiator` は生の応答で
  `supportedVersions`を確認するため、 `{}` はlegacyとして扱われます。
- **modernクライアントはチェックしない `outputSchema`.** `Exercise` はSDK独自の
  `structuredContent` を使って検証します `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **legacyクライアントは `outputSchema`** を有効にした場合にチェックします
  `enableCallToolSchemaCaching(true)`。その後、次の例外をスローします
  `IllegalArgumentException` (「ツール呼び出し結果の検証に失敗しました」)。
  キャッシュを有効にすると、 `tools/list` も内部で送信します `initialize()`ため、これが
  フォールバックトレースが `tools/list`.
- **`-32022` は1回再試行される** クライアントのバージョンのうち最初のもので
  エラーの `supported` リストに含まれているためです。それ以外の場合、クライアントは
  `McpException`. `-32021` として届く `McpMissingClientCapabilityException`,
  のサブクラス `McpException`.
- **HTTPエラーは詳細情報を保持する.** `McpHttpStatusException` には
  `statusCode()`, `headers()`、および `body()`があるため、
  `WWW-Authenticate` challengeを読み取って認証フローを開始できます。
- **modern stdioトランスポートはJSON-RPCではない行を破棄する**, ため、
  不正なpeerは応答のないpeerのように見えます。probeは次の状態で終了します
  `McpTimeoutException`.
- **stdioフォールバックはpeerを再起動する.** 2つのクライアントは
  トランスポートを共有しないため、legacyクライアントは新しいプロセスを起動します。HTTPでは、
  URLを再利用します。

## 想定される未対応機能

これらはJava SDK 2.2.0が提供していない機能です。テストでは
失敗ではなく、想定内として扱います:

- **自動デュアル時代モード.** Pythonの `mode="auto"` とTypeScriptの
  `versionNegotiation: { mode: 'auto' }` にはJavaでの同等機能がありません。
  根拠は [観測されたSDKの動作](#observed-sdk-behavior)にあります。そのため
  Pythonの `test_sdk_auto_mode_downgrades_on_a_bare_401` にはJavaの
  対応機能がありません。自動的にダウングレードするモードはありません。
- **modernクライアントでのプロトコルバージョン選択.**
- **modernクライアントでの出力スキーマ検証.** `Exercise` がそれを行います。
- **欠落した `resultType`.** デコードされた結果からは
  フィールドが欠落していたかどうか分からないため、トレースガードだけが確認手段です。
- **Tasksを含む拡張機能.** を参照してください
  [カード](../../cards/java.md#tier-and-extensions).

## LangChain4jではなく公式SDK

このテストスイートでは `io.modelcontextprotocol.sdk:mcp`を使用します。これは
の [SDK一覧](https://modelcontextprotocol.io/docs/sdk)です。LangChain4jは
公式MCP SDKではなく、LangChain4jのサンプルは2026-07-28の適合性を示すものではありません。
Spring AI 2.1.0は公式SDKを基盤としていますが、
を設定しない限りlegacyプロトコルを使います `protocol: MODERN`。こちらを参照してください
[カード](../../cards/java.md#choose-the-library).

## 未検証

- **サンプルCI.** このフォルダーは `.github/samples.json`に登録されており、
  `python .github/scripts/samples_ci.py --run` ローカルで合格しました (19件のテスト).
  GitHub Actionsではまだ実行されていません。Mavenジョブではpeerを起動するため、runner上にPythonが必要です。
  実行したのはWindowsのみです。peerとタイムアウトはOSに
- **macOSとLinux.** 依存しませんが、ログ行は異なる場合があります。
  OSに依存しませんが、ログ行は異なる場合があります。
- **Spring AI `protocol: MODERN`.** このスイートはSDKを直接使用しています。
- **`-32022`, `-32020`、および `-32021` 実際のpeerから.** それらを送信する固定peerはないため、これらのテストではstubトランスポートを使用します。
  それらを送信する固定peerはないため、これらのテストではstubトランスポートを使用します。
- **HTTP 5xx、405、3xx、およびHTTPタイムアウト.** `Negotiator` はこれらを
  障害 (`PeerUnavailable`)として扱いますが、それらを送信する固定peerはないため、テストでは
  それらを対象としていません。
- **トレース内の不正な行.** modern stdioトランスポートはそれを破棄する
  前に `RecordingTransport` がそれを見るため、トレースには現れません。
- **`modern_peer.py`.** Python SDKが必要です。このスイートでは
  標準ライブラリ `auth_error_peer.py` をトークンとともにmodern peerとして使うため、
  Python用に何もインストールする必要はありません。
- **Pythonのその他のチェック.** `RegistrationTests` Pythonサーバーの
  `x-mcp-header` 登録をチェックし、
  `test_fresh_captures_match_the_committed_traces` トランスクリプトを再記録します
  Python SDKを使って。このスイートはクライアント専用で、そのどちらもありません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->