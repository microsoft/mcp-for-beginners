# TypeScriptでの旧世代ピア演習

> このレッスンの対象は [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これは、このレッスンの旧世代ピア演習の/新世代ピア版です。
公式TypeScriptクライアントを、次のものと同じ固定されたピアに接続します。
[Pythonソリューション](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) で使用するピアです。そして、どのプロトコル
リビジョンが実行されたかを通信記録から証明します。テストでは、SDK 2.4.0がどこで2025-11-25にフォールバックするか、どこで拒否するか、またサイレントなダウングレードを失敗させる方法を示します。
サイレントなダウングレードを失敗させる方法を示します。

まず [レッスン](../../README.md) と
[TypeScript移行カード](../../cards/typescript.md) を読んでください。そこでは
このテストスイートが検証するルールを説明しています。

## 必要なもの

- Node.js 26.14.0。
- 次の環境でPython 3.10以降を使用します。 `PATH` as `python`。ピアは
  Python標準ライブラリしか使わないため、ピア用に何かをインストールする必要はありません。使用する
  インタープリターの名前が `python3`の場合は、 `PYTHON=python3` を設定してから
  テストを実行してください。

クライアントは `@modelcontextprotocol/client` 2.4.0に固定されています。TypeScriptは
6.0.3に、 `@types/node` は26.0.0に固定されています。 `cross-spawn` オーバーライドでは
上流の7.1.1リリースのコミットを固定し、 `f408280b07671b1c24d22c7282259016da80403a`,
同じリポジトリ規約を採用しています。この規約は [ステートレスコアソリューション](../../../17-stateless-core/solution/typescript/README.md)
も使用しています。npmはロックファイルのアーカイブ整合性を検証します。

## テストの実行

このフォルダーで次を実行します。

```powershell
npm ci
npm run build
npm test
```

次の結果を想定してください。 `tests 30`, `pass 30` と `fail 0` が15秒以内に完了します。各テストは
専用のピアプロセスを起動し、テスト終了時に停止します。

## テストスイートの仕組み

テストにMCPサーバーは含まれていません。次の場所からPythonピアを起動します。
`../python` にある `python <peer>.py`:

| ピア | 内容 |
| --- | --- |
| `auth_error_peer.py` | 厳密な2026-07-28のstdioサーバー。 `get_forecast` が必要です。 `WEATHER_TOKEN=let-me-in`がない場合は `-32010`を返します。応答は `initialize` で `-32022`. |
| `legacy_peer.py` | 固定された2025-11-25のstdioサーバー。 `--discover-error` 応答方法を選択します。 `server/discover`. |
| `broken_peer.py` | 無応答、または無効なデータを書き込む停止中のピア。 |
| `http_peer.py` | 固定された2025-11-25のStreamable HTTPサーバー。応答は `server/discover` 400、401、または403です。 |

にあるヘルパー `src` がラボの作業を担います。

- `trace.ts` stdio上のすべてのJSON-RPCメッセージを記録します。 (`recordTransport`) または
  HTTP (`recordingFetch`). `proveRevision()` 通信記録だけから
  どのリビジョンが実行されたかを判定します。 `requireModern()` スローします `SilentDowngradeError` 次の場合を除き
  成功した `server/discover` と、それ以降のすべてのリクエストが
  を含むことを、通信記録が示さない `2026-07-28` 場合 `_meta`で。CIのガードとして使用してください。
- `peers.ts` ピアを起動します。 `InPlaceStdioClientTransport` は空の
  のサブクラスです。 `StdioClientTransport`SDK 2.4.0は、ベースクラスの場合に限り、stdioプローブを
  短命の別プロセスで実行します。そのため、このサブクラスでは
  プローブがセッションのプロセス上で実行され、通信記録で確認できます。
- `outcomes.ts` 報告します `unsupported` ピアが
  機能を通知しない、またはツールを一覧表示しない場合に、リクエストを送信せずに報告します。また、
  `failed` リクエストが送信され、失敗した場合にも報告します。
- `policy.ts` には、ラボの権限ルールが含まれています。このルールは
  [SDKで観測された動作](#observed-sdk-behavior).

## 各テストが証明すること

テスト名は `suite > test`.

| テスト | 証明する内容 | ルール |
| --- | --- | --- |
| 自動モードで2026-07-28のピアに接続 > 2026-07-28を検出し、initializeを一度も送信せず、スキーマに適合した構造化コンテンツを取得します。 | `mode: 'auto'` を返し、 `getProtocolEra() === 'modern'` と `2026-07-28`を返します。通信記録は `server/discover`, `tools/list`, `tools/call`であり、すべてのリクエストに `2026-07-28` が含まれ、 `_meta`が `requireModern()` を通過します。 | stdio：複数世代対応クライアント "**SHOULD** を使ってプローブを行う `server/discover` 他のリクエストを送信する前に" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 自動モードで2026-07-28のピアに接続 > ベースのStdioClientTransportでは、別プロセスでプローブが実行されるため、セッションの通信記録から世代を証明できません。 | ベースの `StdioClientTransport`では、セッションの通信記録は `tools/list`から始まるため、 `proveRevision()` は `unproven` と `requireModern()` をスローしますが、 `getProtocolEra()` は `modern`. | 実践：記録した通信から世代を証明する |
| 自動モードで2025-11-25のピアに接続 > serverが/discoverに対してmethod-not-found、invalid-params、実装定義のエラー、または空の結果を返すと、initializeにフォールバックします。 (4つのテスト) | `-32601`, `-32602`, `-32000` と空の結果はいずれも `initialize` にフォールバックします。 `2025-11-25`呼び出し自体は成功しますが、 `requireModern()` はスローします。 | stdio：「フォールバック **MUST NOT** 特定のエラーコードひとつだけを条件にしてはならない」 |
| 自動モードで2025-11-25のピアに接続 > ベースのStdioClientTransportが別プロセスでプローブする場合、セッションの通信記録にはinitializeは現れますが、プローブは現れません。 | 別プロセスでのプローブでは、セッションの通信記録に `initialize` と `notifications/initialized` が示され、 `server/discover`. | 前述のとおり |
| サイレントなダウングレードを失敗させる > 固定モードでは、initializeの前に2025-11-25のピアを拒否します。 | `{ pin: '2026-07-28' }` は次のエラーで拒否します。 `SdkError` コード `EraNegotiationFailed`。送信されたのは `server/discover` だけです。 | [バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：旧サーバーに対する新世代クライアント：「stdioでは、クライアントは **SHOULD** を送信して `server/discover` 確実に失敗させる」 |
| サイレントなダウングレードを失敗させる > 別プロセスでプローブする固定モードでは、セッション自身のプロセスは起動しません。 | 別プロセスでのプローブでは、セッションプロセスが何も送信する前に固定モードが失敗します。 | 前述のとおり、バージョニング |
| サイレントなダウングレードを失敗させる > デフォルトモードはプローブなしで2025-11-25を使用し、通信記録のガードがそれを検出します。 | デフォルトモードは (`'legacy'`) を送信し、 `initialize` で接続して、 `2025-11-25`呼び出しに成功します。検出するのは `requireModern()` だけです。 | 実践：ラボの通信記録ガード |
| サイレントなダウングレードを失敗させる > デフォルトモードは、2026-07-28のみをサポートするピアに対して明示的に失敗します。 | 厳密なピアは `initialize` を `UnsupportedProtocolVersionError` (`-32022`) とともに拒否するため、 `supported: ['2026-07-28']`は `connect()` 拒否します。 | [バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：新サーバーに対する旧クライアントは失敗し、エラーコードは実装定義です。新世代のみをサポートするサーバーは、 "**SHOULD** 返すエラーに、サポートするプロトコルバージョンを明記する `initialize` リクエスト" |
| プローブに応答しないピア > 自動モードで500 msのプローブタイムアウト後、stdioでは旧世代として扱われます。 | 以内に応答がない場合、 `probe.timeoutMs` にフォールバックします。 `initialize`. | stdio：「妥当なタイムアウト内に応答しない場合、サーバーは旧世代」 |
| プローブに応答しないピア > 固定モードではフォールバックせずに失敗します。 | 同じ無応答でも、固定モードでは `EraNegotiationFailed` で拒否されます。 | 前述のとおり、バージョニング：確実に失敗させる |
| プローブに応答しないピア > ピア停止時に、制限時間内に失敗します。 (無応答または無効なデータ) | 停止中のピアは次のエラーで拒否されます。 `SdkError` コード `RequestTimeout` プローブとリクエストのタイムアウト内に拒否されます。通信記録は `unproven`. | 実践：すべての待機時間に上限を設ける |
| 認証では、Streamable HTTP上の世代を選択しません。 > プローブに対する401は接続を拒否し、() initializeを送信しません。 | 401は次のエラーで拒否されます。 `SdkHttpError` コード `ClientHttpAuthentication`、ステータス401。HTTPで行われる通信はプローブのみです。 | 実践：401と403は [認証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)によるものであり、バージョニングによるものではありません。 |
| 認証では、Streamable HTTP上の世代を選択しません。 > プローブに対する403で insufficient_scope が返され、initializeは送信されません。 | が含まれる403は `WWW-Authenticate: Bearer error="insufficient_scope"` で拒否されます。これは `InsufficientScopeError`ではありません。 `SdkError`は送信されません。 `initialize`. | 前述と同じ |
| 認証では、Streamable HTTP上の世代を選択しません。 > プローブへの単独の403はClientHttpForbiddenで拒否されます。 | そのヘッダーのない403は次のエラーで拒否されます。 `SdkHttpError` コード `ClientHttpForbidden`。テストではローカルの `fetch` スタブが応答します。 | 前述と同じ |
| Streamable HTTPでは、障害は世代を示す根拠になりません。 > プローブへの500はEraNegotiationFailedで拒否されます。 | 500は次のエラーで拒否されます。 `SdkHttpError` コード `EraNegotiationFailed`、ステータス500。スタブを使用します。 | 実践：障害を世代の根拠にしない |
| Streamable HTTPでは、障害は世代を示す根拠になりません。 > プローブのタイムアウトまで応答がない場合、RequestTimeoutで拒否されます。 | 停止したプローブは次のエラーで拒否されます。 `SdkError` コード `RequestTimeout` がHTTP経由で返ります。フォールバックはしません。スタブを使用します。 | 前述と同じ |
| プローブに対する空の400 > 自動モードでは2025-11-25にフォールバックします。 | 空の400は次にフォールバックします。 `initialize`その後、 `tools/list` と `tools/call` が動作します。 | Streamable HTTP：400の場合、クライアントは "**SHOULD** レスポンス本文を確認する"。本文が空なら「次にフォールバック `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| プローブに対する空の400 > 固定モードではフォールバックせずに失敗します。 | 同じ400でも、固定モードでは `EraNegotiationFailed` で拒否されます。 | 前述と同じ |
| 未対応は失敗ではない > 未対応の機能とツールを、それらを送信することなく報告します。 | `resources` と `get_alerts` は `unsupported`です。どちらも `resources/list` も `tools/call` 送信されません。 | 実践：未対応と失敗にはそれぞれ異なる対処が必要 |
| 権限エラーは失敗であり、ダウングレードしてはならない > 拒否されたtools/呼び出しは失敗となり、セッションは2026-07-28のままです。 | `-32010` が `tools/call` の場合、 `failed`世代は `modern`のままで、 `initialize` は送信されません。トークンがあれば、呼び出しは `ok`. | 実践：ダウングレードせず、認証情報を修正する |
| 権限エラーは失敗であり、ダウングレードしてはならない > SDK 2.4.0の自動モードは、拒否されたstdioプローブを旧世代とみなし、initializeを送信します。 | を使うと、 `--guard-discover`プローブは `-32010`を受け取りますが、 `'auto'` それでも送信します。 `initialize` SDKの動作を記録します。 | stdioでは文面どおり：「その他のエラーはすべて……サーバーは旧世代」 |
| 権限エラーは失敗であり、ダウングレードしてはならない > ラボのガードは、拒否されたstdioプローブの後、initializeの前に処理を停止します。 | `refusePermissionFallback()` は拒否し、 `connect()` を返します。 `PermissionDeniedError` の前に `initialize` が送信されます。 | 実践：文面から意図的に逸脱するラボのルール |
| 権限エラーは失敗であり、ダウングレードしてはならない > 固定モードでも、拒否されたstdioプローブの後、initializeの前に処理を停止します。 | 固定モードは次のエラーで拒否します。 `EraNegotiationFailed`。送信されたのは `server/discover` だけです。 | 前述のとおり、バージョニング：確実に失敗させる |
| 出力スキーマに適合しない構造化コンテンツ > はクライアントに拒否され、失敗として報告される (新旧) | どちらの時代でも `--bad-output`, `callTool()` をスローし `ProtocolError` `-32602` 「構造化コンテンツがツールの出力スキーマに適合しません」となる。無効なコンテンツはワイヤー上にあるため、ツール自体は実行されている。 | [ツール](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)：「サーバーは **MUST** このスキーマに準拠する構造化結果を提供する」と「クライアントは **SHOULD** このスキーマに照らして構造化結果を検証する」 |
| 出力スキーマに適合しない構造化コンテンツ > callToolが() listToolsより先に実行される場合、SDK 2.4.0ではチェックされない() | 先行する呼び出しがなければ `listTools()`, `callTool()` 無効なコンテンツをエラーなしで返す。SDKの動作を記録する。 | 上記と同じ |

## 観測されたSDKの動作

これらは、2026-12-05にSDK 2.4.0、Node.js 26.14.0
およびPython 3.13.14をWindowsで使って実行したテストから得られた。

- **stdioプローブは別プロセスで実行される.** 標準のプローブは
  `StdioClientTransport` 短時間だけ存在する別プロセスで実行されるため、あなたの
  セッションのトレースには表示されない `server/discover`。プローブを同じトレースに含めたい場合は、次のようにサブクラスを使う。
  `InPlaceStdioClientTransport`。
- **HTTP上の認証では、どちらの時代も選択されない.** 401では
  `SdkHttpError(ClientHttpAuthentication)` 何も付かない403では
  `SdkHttpError(ClientHttpForbidden)`を返す。403に
  `error="insufficient_scope"` が付いている場合は `InsufficientScopeError` 代わりにこれを返す。
  トランスポートのスコープ昇格経路は、
  OAuthプロバイダーを設定していない場合にこれをスローし、エラーは `connect()` 変更されずに届く。403を
  処理する場合は、どちらも捕捉する。Python SDK
  2.4.0では単独の401でフォールバックするが、TypeScript SDK 2.4.0ではしない。
- **stdioプローブでの権限エラーは、時代を選択する.** `'auto'`
  は `-32010` 他の未認識エラーと同様に扱い、 `initialize`.
  を送信する。
  これはstdioルールの文言どおりだが、実際の問題が隠れてしまう。 `refusePermissionFallback()`.
- **固定モードを使うか、次のようなガードを使う。.** `callTool()` 出力検証はウォームキャッシュが必要
  `structuredContent` は `outputSchema` 以前の
  `listTools()`によってキャッシュされたものを、どちらの時代でもチェックする。その呼び出しがなければ検証しない。だから
  が `tryTool()` 最初にツール一覧を取得する。
- **停止したstdioピアは `initialize`.** stdioプローブで応答がない
  場合は旧方式とみなされるため、 `'auto'` を送信し、 `initialize` でタイムアウトする。
  `RequestTimeout`を `{ timeout }` に渡すと、 `connect()` 待機時間を制限できる。

## 対象外

**未検証:**

- **LinuxおよびmacOS.** テストスイートはWindowsでのみ実行された。サンプルCIでは
  Linux上で実行するが、まだCIでは一度も実行されていない。
- **の `-32022` 修正リトライ.** Pythonのテストスイートでは、クライアントが
  後に相互にサポートされるバージョンで一度だけ再試行することを確認する。 `-32022`。この移植版ではそうしない。なぜなら、
  最初に未知のバージョンを提示するクライアントが必要になるためだ。SDKの
  `supportedProtocolVersions` オプションで可能かもしれないが、試してはいない。
- **`-32020` および `-32021` プローブでの.** 凍結されたピアはそれらを送信しないため、
  SDKがそれらをどう処理するかは実行していない。
- **公開レジストリ `npm ci`.** ロックファイルには、
  他のコミット済みロックファイルが使用している内部npmプロキシが記録されている。 `npm ci` 公開レジストリからのものは
  実行していない。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->