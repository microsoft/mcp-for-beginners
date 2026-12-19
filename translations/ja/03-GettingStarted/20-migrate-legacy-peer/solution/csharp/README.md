# 11月版のピアをC# SDK

> このレッスンでは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

同じ固定された旧版および新版のMCPピアを、
[Python版のソリューション](../python/README.md) と同様に、公式C# SDK
`ModelContextProtocol` 2.4.1を使って動かし、実際に実行されたリビジョンを通信記録から証明します。まず
レッスンの [概要](../../README.md) と [C# カード](../../cards/csharp.md)
を確認してください。

この自己テストでは、Cについて# Pythonのテストと同じ質問に答えます
。

- クライアントは `initialize` ハンドシェイクなしで2026-07-28に到達できるか？
- 許可した場合に限り、2025-11-25にフォールバックするか？
- 通知なしのダウングレードは明確に失敗するか？
- 「未対応」と「失敗」を区別しているか？

## 前提条件

- **..NET SDK 10.0.404.** プロジェクトの対象は `net10.0`.
- **Python 3.10以降** の `PATH` 上 `python`です。CIでは3.13.17を使います。ピアはPython標準ライブラリだけを使うため、インストールは不要です
  。pipでのインストールも不要です。別のインタープリターを使うには、
  環境変数を設定します。 `PYTHON` 環境変数を設定します。
  たとえば `$env:PYTHON = "py"`.

唯一のNuGetパッケージは `ModelContextProtocol` 2.4.1です。 `dotnet restore`,
自己テストではネットワーク接続は不要です。すべてのピアはローカルで実行され、HTTP
ピアは `127.0.0.1`.

## このフォルダーの内容

| ファイル | 役割 |
| --- | --- |
| `MigrationLab.csproj` | コンソールアプリ。警告をエラーとして扱います。 |
| `Program.cs` | エントリーポイント。自己テストを実行します。 `--trace-dir <folder>` シナリオごとにJSON Lines形式のトレースも書き出します。 |
| `SelfTest.cs` | 7つのチェック。各チェックについて `PASS` または `FAIL` を出力し、1つでも失敗すると終了コード1で終了します。 |
| `LabPolicy.cs` | SDKに加えた、このラボ独自のルール： `ProveRevision`、 `RequireModern` トレースガード、 `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`、および簡易 `outputSchema` チェッカー。 |
| `Wire.cs` | レコーダーとピアの起動ツール。 |

ピアは複製されません。自己テストは固定されたピアを
[`../python`](../python/README.md) で `python`起動するため、すべての言語が
同じバイト列をやり取りします：

| ピア | 用途 |
| --- | --- |
| `auth_error_peer.py` | モダンなピア：厳密な2026-07-28サーバー。 `WEATHER_TOKEN=let-me-in`, `get_forecast` があれば動作します。なければ、呼び出しは `-32010`. `--guard-discover` で失敗します。プローブも拒否します。 |
| `legacy_peer.py` | 固定された2025-11-25サーバー。 `--discover-error` 応答方法を選択します `server/discover`. |
| `broken_peer.py` | 応答しない停止中のピア (`--mode silent`) または不正なJSONを書き込みます (`--mode garbage`). |
| `http_peer.py` | 400、401、または403で応答する、固定された2025-11-25 Streamable HTTPサーバー。 `server/discover` 400、401、または403で応答します。 |

## 実行

リポジトリのルートから：

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

出力例。最初の行にはお使いの環境での完全なパスが表示され、
所要時間は変動します：

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

実行には約10秒かかり、そのほとんどはPythonプロセスの起動時間です。すべての待機時間
には上限があります。無応答のピアへのプローブは0.5秒でタイムアウトし、停止中のピアは
6秒以内に失敗します。また、各シナリオの制限時間は30秒です。

通信トレースを保存するには、フォルダーを指定します：

```powershell
dotnet run --no-build -- --trace-dir traces
```

各ファイルには、メッセージごとに1つのJSONオブジェクトが含まれ、 `seq`, `dir`
(`client->server` または `server->client`)、HTTPシナリオの場合はHTTPステータス、
およびJSON-RPC `message`が記録されます。C# のトレースはコミットされません。各実行で
同じ事実を確認するためです。終了したらフォルダーを削除してください。

## 通信記録の仕組み

SDKは通信内容をログに記録しないため、このラボではクライアントの下位で記録します：

- **stdioでは、.** `RecordingClientTransport` をラップして `StdioClientTransport`います。これにより
  すべての `JsonRpcMessage` クライアント送信メッセージと、SDKが
  読み取るすべてのメッセージを記録します。
- **HTTPでは、.** `RecordingHandler`を `DelegatingHandler` 上に `HttpClient` 配置し、
  `HttpClientTransport` 各リクエスト本文とレスポンスの
  ステータスおよび本文を記録します。

`ProveRevision` その後、これらのメッセージだけをもとに時代を判定します。成功した
`initialize` 場合はレガシーであることが `server/discover`証明されます。成功した
リクエストだけが `io.modelcontextprotocol/protocolVersion` を含む場合は、 `_meta`,
モダンであることが証明されます。それ以外は証明不十分です。

短縮したモダントレース。 `initialize` は送信されず、各リクエストには
バージョンが含まれます：

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

に対するフォールバックトレース `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## 各チェックで証明すること

のルール <strong>太字</strong> で示した箇所は仕様からの <em>引用</em> です。
ラボのエンジニアリング上の選択であり、仕様上の要件ではありません。

| チェック | 証明する内容 | ルール |
| --- | --- | --- |
| 1. モダンなピア、 `initialize` | なし `ProtocolVersion` が設定されていると、クライアントは `null`を使って2026-07-28をネゴシエートします。 `auth_error_peer.py`となります。通信内容は正確に `server/discover`, `tools/list`, `tools/call`です。すべてのリクエストがバージョンを含み、 `_meta`. `structuredContent` は `outputSchema`と一致し、 `RequireModern` 成功します。 | 両方の時代をサポートするクライアント <strong>は</strong> でプローブし `server/discover` てから他のリクエストを送るべきです ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. 旧版のピアにフォールバック | `-32601`, `-32602`および `-32000` プローブに対する応答により、いずれも `initialize`. `NegotiatedProtocolVersion` は `2025-11-25`, `get_forecast` 引き続き動作し、 `ProveRevision` はレガシーと判定して、 `RequireModern` をスローします。空の `SilentDowngradeException`検出結果は `{}` をスローし、 `JsonException` を送信しません。 `initialize`. | フォールバックは <strong>特定のエラーコード</strong> だけを条件にしてはなりません ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. 固定されたクライアントはダウングレードを拒否 | が設定されていると、クライアントはプローブ後、 `ProtocolVersion = "2026-07-28"`をスローします。エラーメッセージは `McpException` (「要求されたプロトコルバージョン '2026-07-28' はサポートされていません」) の前です。通信記録には `initialize`のみが含まれ、証明は不十分です。 `server/discover`モダンのみのクライアントは | まずプローブして決定的に失敗し、「ユーザーに実行可能なエラーを提示」 <strong>すべきです</strong> バージョニング ([バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. 無応答および停止中のピアには時間制限がある | プローブを無視するピアは、0.5秒の `notifications/cancelled` 後に `DiscoverProbeTimeout`を受け取り、 `initialize`その後2025-11-25に移行します。固定時は、同じピアが `McpException`で失敗します。無応答、または不正なデータを書き込む停止中のピアは、 `TimeoutException` 6秒以内に失敗し、トレースは証明不十分のままです。 | レガシーサーバーは「実装定義のエラーで応答します。一般的には (、 `-32601` 、 `-32602`) または無応答です」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。6秒という上限は <em>実践上の選択</em>. |
| 5. 認証によって時代を選択しない | HTTPでは、プローブに対する401および403で `HttpRequestException`がスローされ、送信されるのは `server/discover` だけです。空の400では2025-11-25にフォールバックし、固定クライアントはそれを拒否します。stdioでは、SDKは `-32010` プローブに対して `initialize`. `LabPolicy.ConnectAsync` を送信してしまいます。これが通信に出る前に `initialize` を遮断し、それでも `-32601` ピアへのフォールバックを可能にします。 | 両方の時代に対応するクライアントは **、** でモダンなリクエストを先に試し、 `400 Bad Request` が発生したときは <strong>本文を調べるべきです</strong> Streamable HTTP ([。401および403は](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))から返されるものであり、バージョニングとは [無関係です。](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)後にフォールバックを拒否することは `-32010` 仕様の文言から意図的に逸脱した <em>実践上の選択</em>: であり、このラボの方針です。 |
| 6. 未対応と失敗は異なる | 旧版のピアに対しては、 `resources` は未対応です。これは `ServerCapabilities.Resources` であり、 `null`は送信されません。 `resources/list` は送信されません。 `get_alerts` は未対応です。これは `tools/list` を含まず、 `tools/call` も送信されないためです。トークンなしの `get_forecast` 呼び出しは `-32010`で失敗し、クライアントは2026-07-28のままで、 `initialize`. | *実践.* 未対応なら別の方法を選択します。失敗なら原因を調査します。 |
| 7. 出力スキーマの否定ケース | が設定されていると、どちらのピアも `--bad-output`を返し、 `"temperature_c": "warm"` は返しません。 `conditions`. `CallToolAsync` どちらの時代でも、呼び出しはエラーなしでその結果を返します。 `TryToolAsync` は結果を `outputSchema` に照らして検証し、 `failed`. | と報告します。 <strong>サーバーは</strong> 出力スキーマに準拠する構造化された結果を返さなければならず、クライアントは <strong>その結果を検証する</strong> べきです ([ツール](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

各チェックは正しい理由で失敗します。
`RefusePermissionDowngrade` の権限チェックとスキーマチェックを無効にすると、チェック5と7は
失敗し、実行は終了コード1で終了しました：

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1の動作

これらの動作は、上記の実行結果と
[`McpClientImpl.cs` v2.4.1の](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
内容に基づいています。自己テストではそれぞれを検証するため、SDKの変更によって動作が変わると、
実行は失敗します。

- **プローブでJSON-RPCエラーが発生するとフォールバックします,** ただし `-32020`, `-32021`,
  と `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  が含まれます。SDKは権限エラーを特別扱いしない `-32010`ため、このラボでは
  でラップしています。 `ConnectAsync`.
- **HTTP 400および404ではフォールバックします。それ以外のステータスではフォールバックしません**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401または403は `HttpRequestException`として表面化するため、HTTPではSDK
  はすでに権限エラーを時代判定に使わないようにしています。
- <strong>プローブがタイムアウトするとフォールバックします</strong>
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  クライアントはプローブに `notifications/cancelled` も送信します。
- **固定クライアントもプローブしてから,** をスローします `McpException` より前に
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  メッセージには、サーバーが「initializeハンドシェイクを要求しているようです」とあります。
  プローブが `-32010`で拒否された場合でも同じです。
  本当の原因を見つけるには、トレースを確認してください。
- **空の検出結果はフォールバックの合図ではありません.** `{}` をスローします。
  `JsonException` 必須の `DiscoverResult` メンバーが欠けているためです。
  レッスンのstdio表では、「結果が `DiscoverResult`ではない場合」を
  レガシーとして扱い、Pythonラボではフォールバックします。C# クライアントは代わりに明確に失敗します。
- **クライアントは検証しません `structuredContent`.** `CallToolAsync`
  を壊すコンテンツを返しても `outputSchema` エラーになりません。自分で検証してください
  ご自身で。これは `TryToolAsync` も行っています。
- **stdioリーダーは、JSONではない行を破棄します**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  でたらめを書き込むピアは、何も書き込まないピアと同じように見えます。また、レコーダーは
  パーサーより上位にあるため、そうした行を確認できません。

`SchemaCheck` では `LabPolicy.cs` ラボのスキーマで使われるキーワードのみを対象としています：
`type`, `enum`, `required`, `properties`, `items`、および `false` スキーマ。
本番環境では、完全なJSON Schema 2020-12バリデーターを使用してください。

## 未検証

これらのケースはテストされていないため、このREADMEでは、これらについて以下の内容を超える主張はしません：
SDKのソースに記載されている内容

- **`-32022` 相互に対応するバージョンがある場合、または相互に対応するバージョンがない場合.** 固定された
  ピアは最新のバージョンを1つしかサポートしていないため、SDKの
  再試行パスを実行できません
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` および `-32021` プローブ上での.** 固定されたピアはそれらを送信しません。その
  ソースはフォールバックせずに両方を再スローします
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404、405、5xx、リダイレクト、およびHTTPタイムアウト.** `http_peer.py` のみ
  400、401、403に応答します。
- **LinuxとmacOS.** セルフテストに合格したのはWindowsのみです。CIではこれを
  `ubuntu-24.04`で実行していますが、このプロジェクトではまだ確認されていません。
- **コールドスタート.** 応答するピアには10秒の
  `DiscoverProbeTimeout`が、 [C# カードが](../../cards/csharp.md) 示すとおりです。
  負荷のかかったビルドエージェントでセルフテストを測定したことはありません。
- **OAuthと `subscriptions/listen`.** ラボではどちらも検証していません。

次の [レッスン概要に戻る](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->