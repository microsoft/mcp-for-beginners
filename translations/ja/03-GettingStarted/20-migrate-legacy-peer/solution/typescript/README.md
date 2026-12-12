# TypeScriptでの旧ピア演習

> このレッスンの対象は [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これは、レッスンの旧ピア版の/新ピア演習のTypeScript版です。
公式のTypeScriptクライアントを、
[Python版の解答](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) が使用するものと同じ固定ピアに接続し、ワイヤ上の情報からどのプロトコル
リビジョンが実行されたかを確認します。テストでは、SDK 2.4.0がどこで2025-11-25にフォールバックし、どこで拒否するか、またサイレントなダウングレードを失敗させる方法を示します。
それによって、黙って行われるダウングレードを失敗させる方法を示します。

まず [レッスン](../../README.md) と
[TypeScript移行カード](../../cards/typescript.md) を読んでください。これらでは、このテストスイートが検証する
ルールを説明しています。

## 必要なもの

- Node.js 26.14.0。
- Python 3.10以降が `PATH` として `python`に必要です。ピアは
  Python標準ライブラリだけを使うため、ピア用に何かをインストールする必要はありません。
  インタープリターの名前が `python3`なら、実行前に `PYTHON=python3` を設定してください。
  テストの実行前に設定してください。

クライアントは `@modelcontextprotocol/client` 2.4.0に固定されています。TypeScriptは
6.0.3、 `@types/node` は26.0.0に固定されています。 `cross-spawn` オーバーライドでは
上流の7.1.1リリースコミットを固定し、 `f408280b07671b1c24d22c7282259016da80403a`,
同じリポジトリ規約を採用しています。この規約は [ステートレスコアの解答](../../../17-stateless-core/solution/typescript/README.md)
でも使われています。npmはロックファイルのアーカイブ整合性を検証します。

## テストの実行

このフォルダーで実行します。

```powershell
npm ci
npm run build
npm test
```

次の結果を期待してください。 `tests 30`, `pass 30` と `fail 0` が15秒以内に実行されます。各テストは
個別のピアプロセスを起動し、テスト終了時に停止します。

## テストスイートの仕組み

テストにはMCPサーバーは含まれていません。次の場所にあるPythonピアを起動します。
`../python` 次を使って `python <peer>.py`:

| ピア | 内容 |
| --- | --- |
| `auth_error_peer.py` | 厳密な2026-07-28対応のstdioサーバー。 `get_forecast` が必要で、そうでなければ `WEATHER_TOKEN=let-me-in`を返します。応答は `-32010`で行います。 `initialize` を使って `-32022`. |
| `legacy_peer.py` | 固定された2025-11-25対応のstdioサーバー。 `--discover-error` どのように応答するかを選びます。 `server/discover`. |
| `broken_peer.py` | 応答がないか、無効なデータを書き込む停止中のピア。 |
| `http_peer.py` | 400、401、403で応答する固定版2025-11-25対応のStreamable HTTPサーバー。 `server/discover` で応答します。 |

内のヘルパーが `src` このラボの処理を行います。

- `trace.ts` stdio上のすべてのJSON-RPCメッセージを記録する (`recordTransport`) または
  HTTP (`recordingFetch`). `proveRevision()` トレースだけから
  どのリビジョンが実行されたかを判定する。 `requireModern()` 例外を送出する `SilentDowngradeError` 次の場合を除き
  成功した `server/discover` と、その後のすべてのリクエストに
  が含まれていることを `2026-07-28` 内で `_meta`確認します。CIのガードとして使ってください。
- `peers.ts` ピアを起動します。 `InPlaceStdioClientTransport` 空の
  サブクラスです。 `StdioClientTransport`SDK 2.4.0は、基底クラスの場合に限り、stdioプローブを
  短時間だけ動作する別プロセスで実行するため、このサブクラスでは
  セッションのプロセス上でプローブが実行され、トレースから確認できます。
- `outcomes.ts` 報告します `unsupported` ピアが
  機能を通知していないか、ツールを一覧に含めていない場合、リクエストを送信せずに報告します。また、
  `failed` リクエストが送信されて失敗した場合も報告します。
- `policy.ts` このラボの権限ルールを定義しています。説明は
  [SDKの観測された動作](#observed-sdk-behavior).

## 各テストで確認できること

テスト名は `suite > test`.

| テスト | 確認できること | ルール |
| --- | --- | --- |
| 自動モードの2026-07-28対応ピア > 2026-07-28を検出し、initializeは一度も送信せず、スキーマに適合した構造化コンテンツを取得する | `mode: 'auto'` が返すのは `getProtocolEra() === 'modern'` と `2026-07-28`です。トレースは `server/discover`, `tools/list`, `tools/call`であり、すべてのリクエストに `2026-07-28` 内の `_meta`が含まれ、 `requireModern()` が成功する。 | stdio：二つの時代に対応するクライアント "<strong>すべき</strong> を使ってプローブしてから `server/discover` ほかのリクエストを送信する」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 自動モードの2026-07-28対応ピア > 基底のStdioClientTransportで別プロセス上のプローブを実行するため、セッショントレースではプロトコルの世代を証明できない | 基底の `StdioClientTransport`を使うと、セッショントレースは `tools/list`から始まるため、 `proveRevision()` が示す `unproven` と `requireModern()` 例外を送出しますが、 `getProtocolEra()` は `modern`. | 実践：記録したワイヤ通信から世代を証明する |
| 自動モードの2025-11-25対応ピア > サーバーの/検出でmethod-not-found、invalid-params、実装定義のエラー、または空の結果が返された場合、initializeにフォールバックする (4つのテスト) | `-32601`, `-32602`, `-32000` と空の結果はいずれも `initialize` での `2025-11-25`へのフォールバックを引き起こします。呼び出し自体は成功しますが、 `requireModern()` 例外を送出します。 | stdio：「フォールバック <strong>してはならない</strong> 特定のエラーコードだけを条件にしてはならない」 |
| 自動モードの2025-11-25対応ピア > 基底のStdioClientTransportが別プロセス上でプローブすると、プローブではなくinitializeが表示される | 別プロセス上のプローブを使うと、セッショントレースには `initialize` と `notifications/initialized` が表示され、 `server/discover`. | 上記と同じ実践 |
| サイレントなダウングレードは失敗する > 固定モードでは、initializeの前に2025-11-25対応ピアを拒否する | `{ pin: '2026-07-28' }` を伴って拒否する `SdkError` コード `EraNegotiationFailed`だけが `server/discover` 送信された。 | [バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：旧サーバーに対する新クライアント：「stdioでは、クライアントは <strong>すべき</strong> を最初に送信し、 `server/discover` 確定的に失敗させる」 |
| サイレントなダウングレードは失敗する > 別プロセス上のプローブを使う固定モードでは、セッション自身のプロセスを起動しない | 別プロセス上のプローブを使うと、セッションプロセスが何も送信する前に固定モードが失敗します。 | 上記と同じバージョニング |
| サイレントなダウングレードは失敗する > デフォルトモードはプローブせずに2025-11-25で通信し、トレースガードがこれを検出する | デフォルトモードは (`'legacy'`) を送信してから `initialize` で接続し、 `2025-11-25`呼び出しは成功します。検出するのは `requireModern()` だけです。 | 実践：このラボのトレースガード |
| サイレントなダウングレードは失敗する > 2026-07-28のみを受け付けるピアでは、デフォルトモードは明確に失敗する | 厳密なピアは `initialize` を伴う `UnsupportedProtocolVersionError` (`-32022`) と `supported: ['2026-07-28']`を拒否するため、 `connect()` は拒否します。 | [バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：新サーバーに対する旧クライアントは失敗し、エラーコードは実装定義です。新しいバージョンだけに対応するサーバーは、返すエラーにサポート対象のプロトコルバージョンを "<strong>明記すべき</strong> です。サーバーが `initialize` リクエストに返すエラーには、対応するバージョンを明記してください」 |
| プローブに一度も応答しないピア > 自動モードでは、stdioの500ミリ秒のプローブタイムアウト後に旧世代として扱われる | 以内に応答がなければ `probe.timeoutMs` にフォールバックする `initialize`. | stdio：「妥当なタイムアウト時間内に応答しない場合、サーバーは旧世代である」 |
| プローブに一度も応答しないピア > 固定モードではフォールバックせずに失敗する | 同じ無応答でも、固定モードでは `EraNegotiationFailed` で拒否されます。 | 上記と同じバージョニング：確定的に失敗させる |
| プローブに一度も応答しないピア > ピアが停止している場合、制限時間内に失敗する (無応答、または無効なデータ) | 停止中のピアは `SdkError` コード `RequestTimeout` で拒否され、プローブとリクエストのタイムアウト内に失敗します。トレースは `unproven`. | 実践：すべての待機に上限を設ける |
| 認証情報によってStreamable HTTP上の世代が選択されることはない > プローブへの401で接続を拒否し、() initializeを送信しない | 401は `SdkHttpError` コード `ClientHttpAuthentication`、ステータス401で拒否されます。HTTP通信はプローブのみです。 | 実践：401と403は [認証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)に由来し、バージョニングには由来しない |
| 認証情報によってStreamable HTTP上の世代が選択されることはない > プローブへの403と insufficient_scope はInsufficientScopeErrorとして送出され、initializeは送信されない | 403と `WWW-Authenticate: Bearer error="insufficient_scope"` は `InsufficientScopeError`としてではなく、 `SdkError`で拒否されます。 `initialize`. | 上記と同じ |
| 認証情報によってStreamable HTTP上の世代が選択されることはない > プローブへのヘッダーなしの403でClientHttpForbiddenを伴って拒否する | このヘッダーがない403は `SdkHttpError` コード `ClientHttpForbidden`で拒否されます。テストではローカルの `fetch` スタブがプローブに応答します。 | 上記と同じ |
| Streamable HTTPでは、障害は世代の根拠にならない > プローブへの500でEraNegotiationFailedを伴って拒否する | 500は `SdkHttpError` コード `EraNegotiationFailed`、ステータス500で拒否されます。スタブを使用します。 | 実践：障害を世代の根拠にしない |
| Streamable HTTPでは、障害は世代の根拠にならない > プローブのタイムアウト時間内に応答がない場合、RequestTimeoutを伴って拒否する | ハングしたプローブは `SdkError` コード `RequestTimeout` でHTTP上のリクエストを拒否します。フォールバックはしません。スタブを使用します。 | 上記と同じ |
| プローブへの空の400 > 自動モードでは2025-11-25にフォールバックする | 空の400は `initialize`にフォールバックし、その後 `tools/list` と `tools/call` は成功する。 | Streamable HTTP：400の場合、クライアントは "<strong>すべき</strong> 応答本文を確認する。空の本文の場合は「 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| プローブへの空の400 > 固定モードではフォールバックせずに失敗する | 同じ400でも、固定モードでは `EraNegotiationFailed` で拒否します。 | 上記と同じ |
| 未対応は失敗ではない > 不足している機能とツールを、送信せずに未対応として報告する | `resources` と `get_alerts` は `unsupported`です。どちらも `resources/list` も `tools/call` 送信されません。 | 実践：未対応と失敗では対処方法が異なる |
| 権限エラーは失敗であり、ダウングレードの理由にはならない > 拒否されたtools/呼び出しは失敗となり、セッションは2026-07-28のまま維持される | `-32010` の `tools/call` は `failed`であり、世代は `modern`のまま維持され、 `initialize` は送信されません。トークンがあれば、呼び出しは `ok`. | 実践：ダウングレードではなく認証情報を修正する |
| 権限エラーは失敗であり、ダウングレードの理由にはならない > SDK 2.4.0の自動モードは、拒否されたstdioプローブを旧世代と解釈してinitializeを送信する | を使うと `--guard-discover`プローブは `-32010`を受け取り、 `'auto'` それでも送信する。SDKの動作を記録する。 `initialize` SDKの動作を記録する。 | stdioの文言どおり：「その他のエラー…サーバーは旧世代である」 |
| 権限エラーは失敗であり、ダウングレードの理由にはならない > このラボのガードは、拒否されたstdioプローブの後、initializeの前に処理を止める | `refusePermissionFallback()` を拒否し `connect()` を伴って `PermissionDeniedError` が `initialize` 送信される前に停止する。 | 実践：このラボが文言どおりの動作を意図的に変更する理由 |
| 権限エラーは失敗であり、ダウングレードの理由にはならない > 固定モードでも、拒否されたstdioプローブの後、initializeの前に処理を止める | 固定モードでは `EraNegotiationFailed`を伴って拒否し、 `server/discover` だけが送信された。 | 上記と同じバージョニング：確定的に失敗させる |
| 出力スキーマに適合しない構造化コンテンツ > クライアントに拒否され、失敗として報告される (現行、レガシー) | 〜の場合 `--bad-output`, `callTool()` スローする `ProtocolError` `-32602` 「Structured content does not match the tool's output schema」が両方の時代で発生する。不正なコンテンツは通信上に存在するため、ツール自体は実行されている。 | [ツール](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)：サーバーは **MUST** このスキーマに適合する構造化結果を提供し」また「クライアントは **SHOULD** このスキーマに照らして構造化結果を検証する」 |
| 出力スキーマに適合しない構造化コンテンツ > callToolが() listToolsより前に実行される場合、SDK 2.4.0ではチェックされない() | 先行する `listTools()`, `callTool()` がない場合、不正なコンテンツがエラーなしで返される。SDKの挙動を記録する。 | 上と同じ |

## 観測されたSDKの挙動

これらは、SDK 2.4.0、Node.js 26.14.0
およびPython 3.13.14を使用して、2026-12-05にWindowsで実施したテストの結果である。

- **stdioプローブは別プロセスで実行される.** 基本の
  `StdioClientTransport` は短命な別プロセスでプローブを実行するため、
  セッションのトレースには表示されない `server/discover`。次のようなサブクラスを使う
  `InPlaceStdioClientTransport`と、同じトレース内でプローブを実行できる。
- **HTTPの認証では、どちらの時代も選択されない.** 401では
  `SdkHttpError(ClientHttpAuthentication)` 単独の403では
  `SdkHttpError(ClientHttpForbidden)`が返る。403に
  `error="insufficient_scope"` が含まれると `InsufficientScopeError` ではなくこちらが返る。
  トランスポートのスコープ昇格処理では、
  OAuthプロバイダーを設定していない場合にこれがスローされ、エラーは変更されずに `connect()` に届く。
  403を処理する場合は両方を捕捉すること。Python SDK 2.3.0は単独の401でフォールバックするが、TypeScript SDK
  2.4.0はフォールバックしない。
- **stdioプローブでの権限エラーでは、時代が選択される.** `'auto'`
  は `-32010` を他の未認識エラーと同様に扱い、 `initialize`.
  を送信する。
  これはstdioルールの文言には沿っているが、本当の問題が隠れてしまう。ピンモードを使うか、次のようなガードを使う `refusePermissionFallback()`.
- **出力検証にはキャッシュの事前準備が必要.** `callTool()` は
  `structuredContent` を、先行する `outputSchema` によってキャッシュされた値と照合する
  `listTools()`。どちらの時代でも同様である。その呼び出しがなければ検証されない。
  そのため `tryTool()` は最初にツールを一覧表示する。
- **stdioの相手プロセスが停止していると `initialize`.** stdioプローブで何も応答がない場合
  はレガシーを意味するため、 `'auto'` は `initialize` を送信し、その後
  `RequestTimeout`でタイムアウトする。 `{ timeout }` を `connect()` に渡して、待機時間に上限を設ける。

## 対象外

**未検証:**

- **LinuxおよびmacOS.** テストスイートを実行したのはWindowsのみである。サンプルCIでは
  Linux上で実行されるが、CIでの実行はまだ一度もない。
- **この `-32022` 修正再試行.** を確認するPythonテストスイートでは、クライアントが
  後に共通バージョンで一度再試行することを検証している `-32022`。この移植版では検証しない。なぜなら
  まず未知のバージョンを提示するクライアントが必要だからである。SDKの
  `supportedProtocolVersions` オプションで可能かもしれないが、試していない。
- **`-32020` および `-32021` プローブでの.** これらを送信する固定された相手プロセスがないため、
  SDKがこれらをどう扱うかは実行していない。
- **公開 `npm ci`.** ロックファイルには、
  が使用している内部npmプロキシが記録されている。 `npm ci` 公開レジストリからの
  実行は行われていない。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->