# 11月のピアを移行し、実行されたプロトコルを証明する

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDKをアップグレードしても、接続でどのプロトコルが使われているかは分かりません。
2026-07-28向けに構築されたクライアントでも、古いサーバーとは2025-11-25で通信することがあり、
何も失敗しません。このラボでは、古いピアと新しいピアを調べ、許可した場合に限って
11月版にフォールバックし、実行された版を証明するワイヤートレースを
記録します。

電話で「新しい方言を話せますか？」と尋ねて通話を始めるようなものだと考えてください。
新しい方言で返答があれば、そのまま続けます。「はい、でもこのバージョンだけです」と言われたら、
そのうちの一つを選び、新しい方言を使い続けます。相手が困惑していたり返答しなかったりしたら、
古い方言に切り替えますが、それは許可されている場合に限ります。そして「この番号に電話する
ことは許可されていません」と言われたら、方言は切り替えず、
許可を得に行きます。

## 学習目標

- ワイヤー上で2025-11-25接続と2026-07-28接続を比較する。
- でプローブし、 `server/discover` 仕様で定義されているすべての結果を処理する。
- 2026-07-28を必須とするクライアントを作成し、ダウングレードせずに明確に失敗させる。
- 許可エラーをフォールバックのロジックに含めない。
- 未サポートの機能と失敗した機能を別々に報告する。
- Python、TypeScript、C#、Java、Rustの移行差分を確認し、
  共通のワイヤートランスクリプトと照合する。

## 前提条件

まず [ステートレスリクエストと明示的なハンドル](../17-stateless-core/README.md)
を完了してください。ここでは `server/discover`、リクエストごとの `_meta`、およびこのラボで再利用する共通の
ワイヤートランスクリプトを紹介します。

| 言語 | ランタイム | 固定SDK | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonの解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScriptの解答](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# の解答](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rustの解答](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Javaの解答](solution/java/README.md) |

このラボはオフラインです。すべてのピアはローカルプロセスであり、クラウドリソースや
認証情報は不要です。メインのトラックはPythonで、固定されたPythonピアは
内の [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) がすべての言語に対応します。TypeScript、
C#、Rust、Javaの解答は、それぞれ独自のSDKで同じピアを操作し、独自のトレースを
記録します。Java SDK 2.2.0には自動フォールバックがないため、Javaの
解答ではダウングレードを明示的に選択します。各言語には
[移行カード](#language-deltas)も用意されています。Goは参考メモのみです。

## 版間の変更点

の [2026-07-28変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
では、 `initialize` ハンドシェイクとセッション (SEP-2575、SEP-2567)が削除されています。以下の
行は、ワイヤー上で確認できる変更点です。

| | 2025-11-25 (変更前) | 2026-07-28 (変更後) |
| --- | --- | --- |
| 開始 | `initialize`、続いて `notifications/initialized` | 任意の `server/discover` プローブ |
| バージョンの格納場所 | ハンドシェイク内、接続ごとに1回 | 各リクエストの `_meta` 内 |
| サーバーID | `serverInfo` 結果内の `initialize` 内 | `io.modelcontextprotocol/serverInfo` 結果内 `_meta` |
| 状態 | 接続ごとに1つのセッション (`Mcp-Session-Id` HTTP上の) | なし。各リクエストは独立 ([ライフサイクル](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| 結果 | 単純な結果オブジェクト | 次のような `resultType`を含む `"complete"` (SEP-2322)。リスト結果にはさらに `ttlMs` と `cacheScope` (SEP-2549) |
| バージョン不一致 | サーバーが応答でバージョンを選択 | `-32022` `UnsupportedProtocolVersionError` による `data.supported` ([バージョン管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Pythonでは、サーバー側の変更は小規模です。 `MCPServer` を置き換えます `FastMCP`。同じ
プロセスは、古いクライアントのハンドシェイクも引き続き受け付けます。そのため、同じサーバーで
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)、変更前と
変更後のトレースの両方が生成されます。以下に示します。

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ダウングレードが潜むのはクライアントの変更です。自作のレイヤーは依然として
SDK 2.3.0で2025-11-25を使用します。 `Client` はデフォルトでプローブします。

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

には [Pythonカード](cards/python.md) に変更前と変更後の全内容に加え、
モード表とキャプチャしたトレースがあります。

## ワイヤーを読む：変更前、変更後、フォールバック

これはラボの注釈付きトランスクリプトです。コミット済みの3つのトレースから
作成されており、 [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)にあります。それぞれの `→` または `←`
行は1つのJSON-RPCメッセージを簡潔にしたもので、 `…` フィールドは省略されています。
`→` はクライアントからサーバーへの通信、 `←` はサーバーからクライアントへの通信です。

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

トレースファイルには、 `event` などの `probe` レコードや `negotiated`.
も含まれます。これらはクライアントのメモであり、ワイヤーメッセージではありません。 `prove_revision()` はこれらを
無視し、メッセージだけから時代を判断します。

> [!TIP]
> このトランスクリプトは読むためのものです。機械で検証されるものは
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 内の
> ステートレスコアのレッスンにあります。 [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> では、あらゆる言語のサーバーに対してこれを再生できます。
> [各言語を共通のトランスクリプトと照合する](#check-every-language-against-one-transcript).

## フォールバックするタイミングを判断する

の [stdio後方互換性ルール](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
では、両方の時代をサポートするクライアントは <strong>すべき</strong> とされ、他のリクエストを送る前に `server/discover`
でプローブします。結果によって時代が決まります。

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

フォールバックは <strong>してはならない</strong> ため、特定のエラーコード1つを条件にしてはいけません。旧式の
サーバーは未知の事前`initialize` リクエストに対して、「実装定義の
エラー (（一般的には `-32601` 、または `-32602`) 応答なし）」を返すからです。
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### の結果

| プローブの結果 | 仕様上の判断 | このラボの `negotiate()` | SDK 2.3.0 `mode="auto"` | テスト |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | 新式。次からバージョンを選択 `supportedVersions`. | 新式 | 新式 | `test_discover_success_runs_modern` |
| (b) `-32022` 相互に対応するバージョンで | 新式。リストされたバージョンを使い、フォールバックしない。 | そのバージョンで1回再試行 | 1回再試行 | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`、相互対応バージョンなし | 新式。フォールバックしない。 | `NoMutualVersionError` | が `supported` 新式バージョンのみをリストしていれば例外を発生。それ以外はフォールバック | `test_no_mutual_version_never_falls_back` |
| `-32020` または `-32021` | 既知の新式エラーは新式サーバーを示す | `ModernPeerError` | フォールバック | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`、その他のエラー、または `DiscoverResult` | 新式ではない結果 | 新式。フォールバックする。 | 許可されている場合のみフォールバック | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) タイムアウトまでに応答なし | フォールバック | 許可されている場合のみフォールバック。タイムアウトは注入可能 | 10秒後にフォールバック | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| 権限エラー (`-32010`（このラボで使用する実装定義コード）) | 文面どおりなら「その他すべてのエラー」なので、旧式 | `PermissionDeniedError`。フォールバックしない | フォールバック | `test_permission_error_on_the_probe_never_falls_back` |

SDKの列は `negotiate_auto` 内の
`mcp/client/_probe.py` (L52-114)に基づいています。SDKは相互対応する `-32022` (L72-77)
の場合に再試行し、 `initialize` それ以外のすべてのJSON-RPCエラーでは (を送信します)L80-81
。プローブの `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` タイムアウトは).

L68
権限の行は、このラボが仕様の文面から意図的に逸脱する唯一の箇所です。
[の](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
バージョン管理ページには、既知の新式エラー以外はすべて「旧式サーバーを
特定する」とあります。このラボでは、権限エラーをどちらの時代を示す証拠とも見なさず、
停止します。これは常にクライアントが選択できます。新式のみのクライアントはここで
いずれにせよ失敗し、権限なしで送信した `initialize` によって
権限の問題が解決することもありません。

### Streamable HTTPの結果

HTTPでは、両方の時代に対応するクライアントは <strong>してもよい</strong> ため、まず新式のリクエストを試せます。
`400 Bad Request`では、 <strong>すべき</strong> とされており、本文を調べます。既知の新式エラーであればリクエストを再試行または修正し、
本文が空か認識できない場合は、
フォールバックします。
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| 応答 | このラボ | テスト |
| --- | --- | --- |
| 本文が空の400 | 旧式の候補。許可されている場合のみフォールバック。 | `test_http_empty_400_falls_back_only_when_allowed` |
| 401または403 | `PermissionDeniedError`。旧式が許可されている場合も同様 | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx、405、3xx、またはタイムアウト | `PeerUnavailableError`. 障害は時代を示す証拠ではありません。 | ポリシーコードでカバー。固定ピアなし |

HTTPルールで判定するのは `400` 本文です。 `401` または `403` は
[認証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
に由来するもので、バージョン管理ではありません。そのため、ラボではこれを時代の判定に使いません。TypeScript SDKの
プローブポリシーも同じ判断をします。SDK 2.3.0の `mode="auto"` はそうではありません。HTTPでは、
単独の401がJSON-RPCエラーになり、クライアントはダウングレードします。
`test_sdk_auto_mode_downgrades_on_a_bare_401` にはその動作が記録されており、
ラボでラップしている理由を確認できます。

> [!IMPORTANT]
> トークンがないためにダウングレードすると、本当の問題が隠れてしまいます。クライアントは
> 2025-11-25で接続し、その後で失敗するか、機能が少ない状態で動作しますが、
> 認証情報を確認する人はいません。時代を考慮する前に、権限エラーを発生させてください。
> 。

## 暗黙のダウングレードを失敗させる

仕様の互換性マトリックスによると、新式のみのクライアントが旧式
サーバーに接続すると失敗し、クライアントは <strong>すべき</strong> です。まずプローブして、
確実に失敗させ、「ユーザーに対して実行可能なエラーを提示」するためです。
([バージョン管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
ラボでは、これを2か所で強制します。

1. **接続時.** `negotiate(allow_legacy=False)` は、プローブで旧式と判定された場合に
   `DowngradeRefusedError` を発生させます。
2. **トレースによる検査.** `require_modern(records)` は、ワイヤー上で成功した `SilentDowngradeError`
   が確認できない限り `server/discover` を発生させます。また、後続のすべての
   リクエストに `2026-07-28` が含まれていることも確認します。 `_meta`。CIガードとして使ってください。

`test_client_requiring_modern_fails_loudly_on_old_peer` では両方をカバーしています。
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` は
2つ目のガードが重要な理由を示しています。 `Client(mode="2026-07-28")` はプローブを送らないため、
古いピアが呼び出しを実行した後で、SDKが応答を拒否します。トレースには、 `tools/call` 呼び出しが実行されたことが示され、
はそれを検出します。 `require_modern` 。

## 未サポートは失敗ではない

ピアが機能を通知しない場合や、ツールをリストに含めない場合、ラボでは
を報告し `unsupported` 何も送信しない。ある `failed` という結果は、リクエストが
送信され、何かが失敗したことを意味する。JSON-RPC エラー、 `isError`、または
ツールの `outputSchema`を壊す結果だ。この2つには異なる対処が必要だ。未対応の場合は
別の方法を選ぶ。失敗の場合は調査する。

仕様では [tools仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
サーバーは <strong>必ず</strong> 出力
に適合する構造化結果を返し、クライアントは <strong>推奨される</strong> ように検証すると定めている。SDK 2.3.0 は
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) で検証し、「ツールから無効な構造化コンテンツが返されました」を送出する (L1154)。
ラボでは、どちらの世代でもこれを `failed`として報告している。

| ケース | 結果 | テスト |
| --- | --- | --- |
| `structuredContent` に一致 `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` に不一致 `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources 機能を持たないレガシーピア | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## 言語ごとの差分

各SDKはどこかで2025-11-25をデフォルトとして維持しているため、アップグレードしただけでは
古いリビジョンのままになることがある。この表に変更点を示す。各カードに
詳細とソース行がある。

| 言語 | 変更前 (2025-11-25形式) | 変更後 (2026-07-28) | ダウングレード時の注意点 | ソース | カード |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` と `mode="auto"` または `mode="2026-07-28"` | HTTP経由では、 `mode="auto"` 401だけの場合はダウングレードする。バージョンを固定するとプローブを送信しない | [v2への移行](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x、 `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client、server、core 2.4.0に加えて `@modelcontextprotocol/node` 2.1.2; `serveStdio()` または `createMcpHandler()` を使用すると `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | デフォルトの `connect()` は依然として2025年のハンドシェイク | [2026-07-28のサポート](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | ステートフルHTTP。 `ProtocolVersion` 以前のリビジョンに留まる | `ProtocolVersion = "2026-07-28"` サーバーとクライアントのオプションで、 `WithHttpTransport(o => o.Stateless = true)` | バージョン未固定のクライアントは5秒後にフォールバックする `DiscoverProbeTimeout`ため、コールドスタートでは間に合わないことがある | [v2.0.0リリース](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` および `.client`（レガシーのステートレスサーバーを含む） | `io.modelcontextprotocol.modern.server.McpServer` および `.modern.client.McpClient`。Spring AIは `protocol=MODERN` | レガシーステートレスは2026-07-28ではない。Spring AIは設定しないとレガシーのまま | [v2.2.0リリース](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` を使用すると `ClientLifecycleMode::Discover` または `Auto`; `with_legacy_session_mode(false)` | `serve()` 引き続き実行される `initialize` | [rmcp-v3.0.0リリース](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

GoとRubyはこのコースの対象ではない。
[GoとRubyのリファレンスノート](cards/reference-go-ruby.md) では、Go 1.9.0の
`StreamableHTTPOptions.Stateless` とRuby 1.13.0のサブスクリプションバスを扱う。

> [!NOTE]
> 差分の行は各SDKのタグ付きリリースノートとソースに基づく。
> 以下の共通トランスクリプトは、2026-12-04にすべての言語で実行した。各カードには、
> 執筆者が実行したその他のスニペットが記載されている。

### すべての言語を1つのトランスクリプトで確認する

各言語のステートレスコアサーバーで、同じ9ステップを再生する
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) を使って
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)。各言語の実行方法：
`03-GettingStarted/17-stateless-core/solution/<language>`:

| 言語 | フォルダー | ビルド | トランスクリプトテスト | 実行方法 |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | はい： `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` の後に `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | はい。stdioの回避策あり (下記を参照) |
| C# | `dotnet` | `dotnet restore` の後に `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | はい： `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | はい： `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | はい： `Ran 1 test`, `OK` |

コマンドではWindowsのパスを使用している。macOSまたはLinuxではスラッシュを使用する。
サンプルCIでは、5つすべての言語で同じトランスクリプトを実行する。

トランスクリプトでは、SDKの逸脱が1つ見つかった。TypeScript SDK 2.4.0の `serveStdio`
は、最初の最新リクエストの後にプロトコルバージョンの確認をやめるため、
未対応のバージョンがサーバーに到達し、 `-32022`を返さなかった。
TypeScriptの解決策では、リクエストごとにラベル付きのチェックを追加する。
[TypeScriptのカード](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
で説明している。

この [機能マトリックス](capability-matrix.md) には、各機能と言語について、
それを証明するテスト、未対応と想定されるケース、および
セルがUNVERIFIEDである理由が記載されている。

任意の [日付付きリモート観測](remote-observations/README.md) は、
この違いが重要な理由を示している。12月5日、Microsoft Learnは最新の
ディスカバリーを拒否した一方、別途選択したレガシー接続は2025-06-18でネゴシエートした。
このキャプチャによってコースの7月の目標が変わるわけではない。通常のラボはオフラインのままだ。

## ティアとツールが答えるのは別々の問い

- **SDKのティア.** の [SDK一覧](https://modelcontextprotocol.io/docs/sdk),
  では、RustとRubyがTier 1、JavaがTier 2だ。ティアは拡張機能のサポートを保証しない。
  その理由は、 [SDKティアのページ](https://modelcontextprotocol.io/community/sdk-tiers)
  に、Tasksなどの拡張機能は「どのティアにも必須ではない」と記載されているためだ。
- **3つのチェック、3つの問い.** パッケージの復元で分かるのは、「固定した
  バージョンが解決できるか？」だ。 [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  で成功した場合に分かるのは、「このサーバーはこの1つのクライアントに応答したか？」だ。合格した
  [上流の適合性](https://github.com/modelcontextprotocol/conformance)
  シナリオで分かるのは、「サーバーはそのシナリオが想定する動作をするか？」だ。
  Conformance v0.1.16は2026-07-28のリビジョンより前の2026-03-27に公開されたため、
  シナリオが対象のリビジョンをカバーしているか確認すること。3つのどれも、
  特定の接続でどのリビジョンが使われたかは分からない。トレースなら
  分かる。

## ラボを実行する

から [`solution/python`](solution/python/README.md)、固定されたSDKをインストールし、
最新のピア、次にレガシーピアを試す：

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

予想される出力：

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

2つ目のコマンドは意図的にコード1で終了する。
[Pythonの解決策](solution/python/README.md) では、ほかのピア（応答しないもの、無効なデータを返すもの、権限エラーで拒否するもの）を示す。
を参照。

## 検証

から `solution/python`次を実行する：

```powershell
python -W error -m unittest -v test_migration
```

を予期し、 `Ran 25 tests` と `OK`を確認する。このテストスイートはネットワークを必要とせず、応答しないピアを待つテストは、スリープする代わりに0.5秒でタイムアウトする。さらに、次も確認する：
。
また、次の点も確認する：

- コミット済みの変更前、変更後、フォールバックのトレースにより、2025-11-25、
  2026-07-28、意図的なフォールバックが証明され、新たに取得したキャプチャがそれらと一致する
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0は、 `x-mcp-header` の注釈を、 `float` パラメーターに対して
  ツールを登録するときに拒否する (`test_x_mcp_header_is_validated_at_registration`).
  。 [tools仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  では、この注釈は整数、文字列、ブール値のパラメーターにのみ許可されている。

この [Python解決策のREADME](solution/python/README.md#verify) では、25個すべての
テストが何を証明するかを説明している。

## ソースの出典

- 仕様2026-07-28：
  [stdioの後方互換性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTPの後方互換性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ライフサイクル](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [ツール](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  および [変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`、および
  `src/mcp/server/mcpserver/tools/base.py`。
  [v2.3.0のリリースノート](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  には、登録時の `x-mcp-header` 検証について記載されている (#3620).
- TypeScript、C#、Java、Rust、Go、Rubyのソースは、それぞれの
  [カード](#language-deltas).
- に記載されている。 `solution/python` にある固定ピアは、ワイヤ上のバイト列に標準ライブラリしか使わないため、
  SDKをアップグレードしても送信内容は変わらない。

に戻る： [モジュール学習パス](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->