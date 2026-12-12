# Cを使って11月のピアを移行する# SDK

> このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

同じ固定された旧・新MCPピアを、
[Python版](../python/README.md) と同じように公式C# SDK、
`ModelContextProtocol` 2.4.1で実行し、どのリビジョンが動作したかを通信記録から証明します。まず
レッスンの [概要](../../README.md) と [C# のカード](../../cards/csharp.md)
を確認してください。

セルフテストでは、Cについて、# Pythonテストが
Pythonについて確認するのと同じ点を検証します。

- クライアントはハンドシェイクなしで2026-07-28に到達するか？ `initialize` か？
- 許可した場合に限り、2025-11-25へフォールバックするか？
- 無言のダウングレードは明確に失敗するか？
- 「未サポート」と「失敗」は区別されるか？

## 前提条件

- **.NET SDK 10.0.404.** プロジェクトの対象は `net10.0`.
- **Python 3.10以降** です（ `PATH` では `python`）。CIでは3.13.17を使用します。
  ピアはPython標準ライブラリのみを使うため、インストールするものはありません
  別のインタープリターを使うには、 `PYTHON` 環境変数を設定します。
  たとえば `$env:PYTHON = "py"`.

唯一のNuGetパッケージは `ModelContextProtocol` 2.4.1です。 `dotnet restore`,
セルフテストではネットワークは不要です。すべてのピアはローカルマシン上で実行され、HTTP
ピアは次のポートで待ち受けます `127.0.0.1`.

## このフォルダーの内容

| ファイル | 役割 |
| --- | --- |
| `MigrationLab.csproj` | コンソールアプリ。警告をエラーとして扱います。 |
| `Program.cs` | エントリーポイント。セルフテストを実行します。 `--trace-dir <folder>` シナリオごとにJSON Lines形式のトレースも書き出します。 |
| `SelfTest.cs` | 7つのチェック。各チェックについて `PASS` または `FAIL` を出力し、チェックが1つでも失敗すると終了コード1を返します。 |
| `LabPolicy.cs` | SDKに加える、このラボ独自のルール： `ProveRevision`、 `RequireModern` トレースガード、 `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`、および小さな `outputSchema` チェッカー。 |
| `Wire.cs` | レコーダーとピアの起動処理。 |

ピアはコピーされません。セルフテストは、固定されたピアを
[`../python`](../python/README.md) 内で起動し、 `python`すべての言語が
同じバイト列とやり取りするようにします：

| ピア | 用途 |
| --- | --- |
| `auth_error_peer.py` | 最新のピア：厳密な2026-07-28サーバー。これがあれば `WEATHER_TOKEN=let-me-in`, `get_forecast` 動作します。なければ、呼び出しは `-32010`. `--guard-discover` もプローブを拒否します。 |
| `legacy_peer.py` | 固定された2025-11-25サーバー。 `--discover-error` 応答方法を選択します `server/discover`. |
| `broken_peer.py` | 応答しない停止中のピア (`--mode silent`) または非JSONを書き込みます (`--mode garbage`). |
| `http_peer.py` | 400、401、または403で応答する、固定された2025-11-25のStreamable HTTPサーバー。 `server/discover` で応答します |

## 実行

リポジトリのルートから：

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

予想される出力。最初の行にはお使いのマシン上の完全なパスが表示され、
時間は変動します：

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

実行時間は約10秒で、その大半はPythonプロセスの起動にかかります。すべての待機時間
には上限があります。無応答のピアは0.5秒のプローブタイムアウトで失敗し、停止中のピアは
6秒以内に失敗します。また、各シナリオには30秒の期限があります。

通信トレースを保存するには、フォルダーを指定します：

```powershell
dotnet run --no-build -- --trace-dir traces
```

各ファイルには、メッセージごとに1つのJSONオブジェクトが含まれ、 `seq`, `dir`
(`client->server` または `server->client`)と、HTTPシナリオの場合はHTTPステータスが記録されます。
およびJSON-RPC `message`が記録されます。Cの# トレースはコミットされません。実行ごとに
同じ事実を検証するためです。終了したらフォルダーを削除してください。

## 通信記録の仕組み

SDKは通信内容を記録しないため、このラボではクライアントの下層で記録します：

- **stdio.** `RecordingClientTransport` をラップします。これにより `StdioClientTransport`を
  クライアントが送信するすべての `JsonRpcMessage` メッセージと、SDKが
  受信するすべてのメッセージを記録します。
- **HTTP.** `RecordingHandler`では、 `DelegatingHandler` にある `HttpClient` をラップし、
  `HttpClientTransport` 各リクエスト本文とレスポンス
  のステータスおよび本文を記録します。

`ProveRevision` 次に、それらのメッセージだけから時代を判定します。成功した
`initialize` 場合はレガシーを証明します。成功した `server/discover`の後に、
を含むリクエストだけが `io.modelcontextprotocol/protocolVersion` を含んでいれば `_meta`,
モダンであることを証明します。それ以外は証明できません。

短縮したモダンのトレース。 `initialize` は送信されず、各リクエストに
バージョンが含まれます：

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

に対するフォールバックのトレース `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## 各チェックで証明すること

のルール <strong>太字</strong> で示した箇所は仕様からの引用です。「 <em>実践</em> 」と記した行は、この
ラボのエンジニアリング上の選択であり、仕様上の要件ではありません。

| チェック | 証明する内容 | ルール |
| --- | --- | --- |
| 1. モダンピア、 `initialize` | がなくても `ProtocolVersion` 設定されている場合、クライアントは `null`を付けて2026-07-28をネゴシエートします。通信内容は厳密に `auth_error_peer.py`です。すべてのリクエストがバージョンを含み、 `server/discover`, `tools/list`, `tools/call`は `_meta`. `structuredContent` と一致し、 `outputSchema`に合格します。 `RequireModern` 両方の時代をサポートするクライアントは | SHOULD <strong>ほかのリクエストを送る前に</strong> を使ってプローブする `server/discover` 必要があります ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. 旧ピアへのフォールバック | `-32601`, `-32602`と `-32000` がプローブに対して返されると、それぞれ `initialize`. `NegotiatedProtocolVersion` も `2025-11-25`, `get_forecast` 引き続き動作し、 `ProveRevision` レガシーと判定され、 `RequireModern` をスローします。空の `SilentDowngradeException`検出結果は `{}` をスローし、 `JsonException` を送信しません。 `initialize`. | フォールバックは **特定のエラーコード1つに** 依存してはなりません ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. 固定クライアントはダウングレードを拒否 | が設定されている場合、クライアントは `ProtocolVersion = "2026-07-28"`をスローします。これは `McpException` (の後、) の前です。通信内容には `initialize`だけが含まれ、証明はできません。 `server/discover`モダン専用クライアントは | SHOULD **まずプローブを行い、決定論的に失敗して「ユーザーに実行可能なエラーを提示する」** 必要があります ([バージョン管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. 無応答・停止中のピアには上限を設定 | プローブを無視するピアは、0.5秒の `notifications/cancelled` 後に `DiscoverProbeTimeout`を返し、その後 `initialize`、2025-11-25で終了します。固定モードでは、同じピアは `McpException`で失敗します。停止中のピアは、無応答または不正データを書き込む場合、 `TimeoutException` 6秒以内に失敗し、そのトレースからは証明できません。 | レガシーサーバーは「実装定義のエラーを返します。 (一般的には `-32601` 、 `-32602`) または応答なしです」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。6秒の上限は <em>実践</em>. |
| 5. 認証で時代を選択しない | HTTPでは、プローブへの401および403は `HttpRequestException`をスローし、送信されるのは `server/discover` だけです。空の400は2025-11-25へのフォールバックを引き起こし、固定クライアントはこれを拒否します。stdioでは、SDKは `-32010` プローブに対して `initialize`. `LabPolicy.ConnectAsync` を送信し、それが通信経路に到達する前に `initialize` を遮断しますが、 `-32601` ピアへのフォールバックは引き続き許可します。 | 両時代対応クライアントは **MAY** 最初にモダンなリクエストを試し、 `400 Bad Request` の場合は **SHOULD** 本文を調べます ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))。401と403はバージョン管理ではなく、 [認可](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)によるものです。 `-32010` の後にフォールバックを拒否するのは <em>実践</em>: であり、仕様の文言から意図的に逸脱するものです。 |
| 6. 未サポートと失敗は別 | 旧ピアに対しては、 `resources` は未サポートです。これは `ServerCapabilities.Resources` だからであり、 `null`は送信されません。 `resources/list` 未サポートなのは `get_alerts` に含まれないためであり、 `tools/list` は送信されません。トークンなしの `tools/call` 呼び出しは `get_forecast` で失敗し、クライアントは `-32010`を送信せずに2026-07-28のままです。 `initialize`. | *実践.* 未サポートなら別の経路を選びます。失敗なら原因を調査します。 |
| 7. 出力スキーマの負のケース | が設定されている場合、両方のピアは `--bad-output`を返し、 `"temperature_c": "warm"` を返しません。 `conditions`. `CallToolAsync` 両方の時代で、その結果をエラーなしで返します。 `TryToolAsync` はその結果を `outputSchema` と照合し、 `failed`. | サーバーは **MUST** 出力スキーマに適合する構造化結果を返さなければならず、クライアントは **SHOULD** それらを検証する ([ツール](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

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
内容に基づいています。セルフテストはそれぞれを検証するため、動作を変えるSDKの変更があると
実行は失敗します。

- **プローブに対するJSON-RPCエラーはすべてフォールバックを引き起こします。ただし,** と `-32020`, `-32021`,
  は例外です `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  には `-32010`も含まれます。SDKは権限エラーを特別扱いしないため、
  このラボでは `ConnectAsync`.
- **HTTP 400と404はフォールバックします。それ以外のステータスではしません**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401または403は `HttpRequestException`として表面化するため、HTTPではSDK
  はすでに権限エラーを時代の判定に使わないよう拒否します。
- <strong>プローブのタイムアウトはフォールバックを引き起こします</strong>
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  クライアントはプローブに `notifications/cancelled` も送信します。
- **固定クライアントもプローブを行い、,** その後 `McpException` の前にスローします
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  メッセージには、プローブが
  で拒否された場合でも、サーバーは「initializeハンドシェイクを必要としているようです」と表示されます。 `-32010`を見て、
  実際の原因を確認してください。
- **空の検出結果はフォールバックの合図ではありません。.** `{}` をスローします。
  `JsonException` 必須の `DiscoverResult` メンバーが欠けているためです。
  レッスンのstdio表では、「結果が `DiscoverResult`でない」ものを
  レガシーとして扱い、Pythonのラボはフォールバックします。C# クライアントは明確に失敗します。
- **クライアントは検証しません `structuredContent`.** `CallToolAsync`
  に違反する内容を返し `outputSchema` エラーを出しません。自分で検証してください
  自分で検証してください。 `TryToolAsync` も同様です。
- **stdioリーダーは、JSONではない行を破棄します**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  不正なデータを書き込むピアは、何も送信しないピアと同じように見えます。また、レコーダーは
  パーサーより上の層にあるため、それらの行を確認できません。

`SchemaCheck` では `LabPolicy.cs` ラボのスキーマで使用されるキーワードのみを対象とします：
`type`, `enum`, `required`, `properties`, `items`、および `false` スキーマです。本番環境では
完全なJSON Schema 2020-12バリデーターを使用してください。

## 未検証

これらのケースはテストされていないため、このREADMEでは、次の内容を超えてそれらについて主張しません。
SDKのソースコードに記載されている内容：

- **`-32022` バージョンが相互に合意されている場合、または合意されたバージョンがない場合.** 固定された
  ピアは最新バージョンを1つしかサポートしていないため、SDKの
  再試行パスを実行できません
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` と `-32021` プローブ上の.** 固定されたピアはこれらを送信しません。ソースコードは
  フォールバックせずに、どちらも再スローします
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404、405、5xx、リダイレクト、およびHTTPタイムアウト.** `http_peer.py` のみ
  400、401、403を返します。
- **LinuxおよびmacOS.** セルフテストが成功したのはWindowsのみです。CIではこれを
  `ubuntu-24.04`で実行しますが、このプロジェクトではまだ確認されていません。
- **コールドスタート.** 応答するピアには10秒の
  `DiscoverProbeTimeout`が設定されます。これは [C# カードが](../../cards/csharp.md) 示すとおりです。
  負荷のかかったビルドエージェントでセルフテストを実施したことはありません。
- **OAuthと `subscriptions/listen`.** ラボではどちらも扱っていません。

に戻る [レッスンの概要](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->