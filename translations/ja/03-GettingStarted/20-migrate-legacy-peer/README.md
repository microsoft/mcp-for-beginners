# 11月版のピアを移行し、実行されたプロトコルを証明する

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDKをアップグレードしても、接続でどのプロトコルが使われているかは分かりません。
2026-07-28向けに構築したクライアントでも、古い
サーバーとは2025-11-25で通信することがあり、エラーも発生しません。このラボでは、古いピアと新しいピアを調べ、許可した場合にのみ
11月版にフォールバックし、どのリビジョンが実行されたかを証明する
ワイヤートレースを記録します。

電話をかけて、まず「新しい方言を話せますか？」と尋ねるようなものだと考えてください。相手がその方言で答えたら、会話を続けます。相手が「話せますが、このバージョンだけです」と答えたら、その中から1つを選び、新しい方言を使い続けます。相手が
戸惑ったり、返答しなかったりした場合は、許可されているときに限り、古い方言に切り替えます。相手が「この番号には電話をかけられません」と言ったら、
方言は切り替えません。許可を得に行きます。
許可されているときに限り、古い方言に切り替えます。相手が
「この番号には電話をかけられません」と言ったら、
方言は切り替えません。許可を得に行きます。

## 学習目標

- ワイヤー上で2025-11-25接続と2026-07-28接続を比較する。
- を使って調査し、 `server/discover` 仕様で定義されているすべての結果に対処する。
- 2026-07-28を必須とするクライアントを、ダウングレードせず明示的に失敗させる。
- 権限エラーをフォールバック処理に含めない。
- 未対応の機能と失敗した機能を区別して報告する。
- Python、TypeScript、C#、Java、Rustの移行差分を確認し、
  共通のワイヤートランスクリプトを使ってそれぞれを検証する。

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

このラボはオフラインで実行します。すべてのピアはローカルプロセスで、クラウドリソースも
認証情報も必要ありません。メインのトラックはPythonで、固定されたPythonピアが
の [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) すべての言語に対応します。TypeScript、
C#、Rust、Javaの解答では、各言語のSDKを使って同じピアを操作し、それぞれ独自のトレースを
記録します。Java SDK 2.2.0には自動フォールバックがないため、Javaの
解答ではダウングレードを明示的な選択として扱います。各言語には
[移行カード](#language-deltas)も用意されています。Goは参考情報のみです。

## リビジョン間の変更点

2026-07-28の [変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
では、 `initialize` ハンドシェイクとセッション (（SEP-2575、SEP-2567）が削除されています。これらは)ワイヤー上で確認できる変更です。
次の行に示します。

| | 2025-11-25 (変更前) | 2026-07-28 (変更後) |
| --- | --- | --- |
| 開始処理 | `initialize`、続いて `notifications/initialized` | 任意の `server/discover` プローブ |
| バージョンの格納場所 | ハンドシェイク内。接続ごとに1回 | すべてのリクエストに含まれる `_meta` 内 |
| サーバーの識別情報 | `serverInfo` 内の `initialize` 結果 | `io.modelcontextprotocol/serverInfo` 結果内 `_meta` |
| 状態 | 接続ごとのセッション (`Mcp-Session-Id` HTTP上の) | なし。各リクエストは独立 ([ライフサイクル](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| 結果 | 通常の結果オブジェクト | 次のような `resultType`を含む。 `"complete"` (（SEP-2322）)リスト結果にも `ttlMs` と `cacheScope` (（SEP-2549）が含まれる) |
| バージョン不一致 | サーバーは応答でバージョンを選択 | `-32022` `UnsupportedProtocolVersionError` を含む `data.supported` ([バージョン管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Pythonでは、サーバー側の変更はわずかです。 `MCPServer` を置き換えます `FastMCP`が、
同じプロセスが古いクライアントのハンドシェイクも引き続き受け付けます。そのため、1つのサーバーから
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)が生成され、変更前と
変更後の両方のトレースを以下に示します。

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ダウングレードが潜むのはクライアント側の変更です。手作業で構築したレイヤーは、引き続き
SDK 2.3.0上で2025-11-25を使用します。 `Client` はデフォルトでプローブを実行します。

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

では、 [Pythonのカード](cards/python.md) に変更前と変更後の全内容、モード表、取得したトレースが
記載されています。

## ワイヤーを読む：変更前、変更後、フォールバック

これはラボの注釈付きトランスクリプトです。コミット済みの3つのトレースから作成されており、
にあります。各 [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)または `→` 行は、フィールドを簡略化した1つのJSON-RPCメッセージです。 `←`
フィールドを省略した箇所は `…` で示しています。
`→` はクライアントからサーバーへのメッセージ、 `←` はサーバーからクライアントへのメッセージです。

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

トレースファイルには、 `event` などの記録も含まれます。 `probe` および `negotiated`.
これらはクライアントの注記であり、ワイヤーメッセージではありません。 `prove_revision()` は
これらを無視し、メッセージだけから時代を判定します。

> [!TIP]
> このトランスクリプトは閲覧用です。機械で検証するトランスクリプトは、
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) にある
> ステートレスの基礎レッスンで確認できます。 [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> は、
> [に示すように、任意の言語のサーバーに対して再生します。](#check-every-language-against-one-transcript).

## フォールバックするタイミングを判断する

stdioの [後方互換性ルール](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
では、両方の時代をサポートするクライアントは **すべきである（SHOULD）** を使って、他のリクエストを送る前に `server/discover`
プローブを行うよう定めています。結果によって使用する時代が決まります。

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

フォールバックは **してはならない（MUST NOT）** 特定の1つのエラーコードに基づいて行ってはいけません。レガシー
サーバーは、未知のプローブ`initialize` リクエストに対して「実装定義の
エラー（一般に (、 `-32601` 、または `-32602`) 応答なし）」を返すためです。
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### の結果

| プローブの結果 | 仕様上の判断 | このラボの `negotiate()` | SDK 2.3.0の `mode="auto"` | テスト |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | モダン。バージョンを選択する `supportedVersions`. | モダン | モダン | `test_discover_success_runs_modern` |
| (b) `-32022` 共通のバージョンを使う | モダン。提示されたバージョンを使用し、フォールバックしない。 | そのバージョンで1回再試行 | 1回再試行 | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`、共通バージョンなし | モダン。フォールバックしない。 | `NoMutualVersionError` | が `supported` モダンバージョンのみを列挙している場合は例外を送出し、それ以外はフォールバック | `test_no_mutual_version_never_falls_back` |
| `-32020` または `-32021` | 認識済みのモダンエラーは、モダンサーバーであることを示す | `ModernPeerError` | フォールバック | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`、別のエラー、または `DiscoverResult` | レガシー。フォールバックする。 | 許可されている場合のみフォールバック | フォールバック | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) タイムアウトまで応答なし | レガシー。フォールバックする。 | 許可されている場合のみフォールバック。タイムアウトは注入可能 | 10秒後にフォールバック | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| 権限エラー (`-32010`。このラボでは実装定義のコードを使用) | 文面どおりなら「その他のエラー」なのでレガシー | `PermissionDeniedError`。フォールバックしない | フォールバック | `test_permission_error_on_the_probe_never_falls_back` |

SDK列の情報は `negotiate_auto` の
`mcp/client/_probe.py` (L52-114)に基づきます。SDKは共通の `-32022` (L72-77)
の場合に再試行し、それ以外のJSON-RPCエラーでは `initialize` を送信します (（L80-81）。プローブの)タイムアウトは
です（ `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68）。).

権限エラーの行は、このラボが仕様の文面から意図的に逸脱している唯一の箇所です。
仕様の
[バージョン管理ページ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
では、認識済みのモダンエラー以外はすべて「レガシー
サーバーであることを示す」とされています。このラボでは、権限エラーをどちらとも判定できない証拠として扱い、
処理を停止します。クライアントは常にこの動作を選択できます。モダン専用クライアントは、いずれにしてもここで失敗し、
権限なしで送信した `initialize` としても、権限の問題は解決しません。
権限の問題は解決しません。

### Streamable HTTPの結果

HTTPでは、両方の時代に対応するクライアントは **してもよい（MAY）** モダンなリクエストから先に試すことができます。
`400 Bad Request`の場合、 **すべきである（SHOULD）** 本文を調べます。認識済みのモダンエラーならリクエストを再試行または修正し、
本文が空か認識できない場合は、
フォールバックします。
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| 応答 | このラボの | テスト |
| --- | --- | --- |
| 本文が空の400 | レガシーの候補。許可されている場合のみフォールバック。 | `test_http_empty_400_falls_back_only_when_allowed` |
| 401または403 | `PermissionDeniedError`。レガシーが許可されていても同様 | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx、405、3xx、またはタイムアウト | `PeerUnavailableError`。サービス停止は時代を示す証拠ではありません。 | ポリシーコードで扱うが、固定ピアはなし |

HTTPのルールが対象にするのは `400` 本文です。 `401` または `403` は
[認証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
に関するもので、バージョン管理ではありません。そのため、このラボでは時代を示す証拠として扱いません。TypeScript SDKの
プローブポリシーも同じ判断をします。SDK 2.3.0の `mode="auto"` はそうではありません。HTTPでは、
単独の401がJSON-RPCエラーになり、クライアントがダウングレードします。
`test_sdk_auto_mode_downgrades_on_a_bare_401` はその動作を記録するため、
ラボでラップする理由が分かります。

> [!IMPORTANT]
> トークン不足によるダウングレードは、本当の問題を隠してしまいます。クライアントは
> 2025-11-25で接続し、その後に失敗するか、機能が減った状態で動作します。それでも、
> 認証情報を確認する人はいません。時代を検討する前に、
> 権限エラーを送出してください。

## 気づかれないダウングレードを失敗させる

仕様の互換性マトリックスでは、モダン専用クライアントをレガシー
サーバーに接続すると失敗するとされています。また、クライアントは **すべきである（SHOULD）** 最初にプローブし、失敗を
確実に再現可能にして、「ユーザーに対して実行可能なエラーを提示」します。
([バージョン管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
このラボでは、次の2つの方法でこれを徹底します。

1. **接続時.** `negotiate(allow_legacy=False)` は、プローブでレガシーと判定された場合に
   `DowngradeRefusedError` を送出します。
2. **トレースから.** `require_modern(records)` は、ワイヤー上で成功した `SilentDowngradeError`
   が確認できない限り送出し、後続のすべての `server/discover` リクエストに
   が含まれていることも確認します。 `2026-07-28` を `_meta`で確認してください。CIのガードとして使えます。

`test_client_requiring_modern_fails_loudly_on_old_peer` は両方を網羅します。
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` は
2つ目のガードが重要な理由を示します。 `Client(mode="2026-07-28")` はプローブを送信しないため、
古いピアがリクエストを実行してから、SDKが応答を拒否します。トレースでは、 `tools/call` 呼び出しが実行されたことが分かり、
がそれを検出します。 `require_modern` がそれを検出します。

## 未対応は失敗ではない

ピアが機能を通知しない場合や、ツールを列挙しない場合、ラボでは
報告する `unsupported` 何も返さない。 `failed` 結果はリクエストが
送信され、何か問題が起きたことを意味します。JSON-RPCエラー、 `isError`、または
ツールの `outputSchema`を壊す結果です。この2つには異なる対処が必要です。未対応の場合は
別の方法を選びます。失敗の場合は原因を調査します。

仕様では [ツール仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
サーバーは <strong>必ず</strong> 出力
クライアントは <strong>すべき</strong> 検証するよう定めています。SDK 2.3.0は
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) で検証し、「ツールから無効な構造化コンテンツが返されました」というエラーを発生させます（ (L1154)）。この
ラボでは、どちらの時代でもこれを `failed`として報告します。

| ケース | 結果 | テスト |
| --- | --- | --- |
| `structuredContent` 一致する `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` 一致しない `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources機能に対応していない旧式のピア | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## 言語ごとの差分

各SDKではどこかで2025-11-25がデフォルトのままです。そのため、アップグレードしただけでは
古いリビジョンのままになることがあります。この表では変更箇所を示します。各カードに
詳細とソース行があります。

| 言語 | 変更前 (（2025-11-25形式）) | 変更後（2026-07-28） (2026-07-28) | ダウングレード時の注意点 | ソース | カード |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` を使って `mode="auto"` または `mode="2026-07-28"` | HTTP経由では、 `mode="auto"` 単なる401でダウングレードします。バージョンを固定するとプローブを送信しません | [v2への移行](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x。 `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client、server、coreは2.4.0に加え、 `@modelcontextprotocol/node` 2.1.2; `serveStdio()` または `createMcpHandler()` を使用 `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | デフォルトでは `connect()` 依然として2025年のハンドシェイクを使います | [2026-07-28のサポート](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | ステートフルHTTP。 `ProtocolVersion` 以前のリビジョンのまま | `ProtocolVersion = "2026-07-28"` サーバーとクライアントのオプションで使用。 `WithHttpTransport(o => o.Stateless = true)` | バージョン未固定のクライアントは5秒後にフォールバックします `DiscoverProbeTimeout`。コールドスタートでは間に合わない場合があります | [v2.0.0リリース](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` および `.client`旧式のステートレスサーバーを含む | `io.modelcontextprotocol.modern.server.McpServer` および `.modern.client.McpClient`。Spring AIは `protocol=MODERN` | 旧式のステートレス方式は2026-07-28ではありません。設定しないとSpring AIは旧方式のままです | [v2.2.0リリース](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` を使って `ClientLifecycleMode::Discover` または `Auto`; `with_legacy_session_mode(false)` | `serve()` 引き続き実行されます `initialize` | [rmcp-v3.0.0リリース](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

GoとRubyはこのコースでは扱いません。
[GoとRubyのリファレンスノート](cards/reference-go-ruby.md) では、Go 1.9.0の
`StreamableHTTPOptions.Stateless` とRuby 1.13.0のサブスクリプションバスを扱います。

> [!NOTE]
> 差分の行は、各SDKのタグ付きリリースノートとソースに基づいています。以下の
> 共通トランスクリプトは、2026-12-04にすべての言語で実行しました。各カードには、執筆者が実行した他のスニペットも
> 記載しています。

### 各言語を共通のトランスクリプトで検証する

各言語のステートレスなコアサーバーは、同じ9ステップの
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) を再生します
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)。それぞれを
`03-GettingStarted/17-stateless-core/solution/<language>`:

| 言語 | フォルダー | ビルド | トランスクリプトテスト | 実行方法 |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | はい： `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` 次に `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | はい。stdioの回避策を使用 (下記を参照) |
| C# | `dotnet` | `dotnet restore` 次に `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | はい： `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | はい： `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | はい： `Ran 1 test`, `OK` |

コマンドではWindowsのパスを使用します。macOSまたはLinuxでは、スラッシュを使用してください。
サンプルCIでは、5言語すべてで同じトランスクリプトを実行します。

トランスクリプトでは、SDKに1つの逸脱が見つかりました。TypeScript SDK 2.4.0の `serveStdio`
は、最初のモダンなリクエスト以降、プロトコルバージョンのチェックを停止するため、
未対応のバージョンがサーバーに到達し、代わりに `-32022`を返しませんでした。
TypeScriptでの解決策では、リクエストごとにラベル付きチェックを追加します。
[TypeScriptのカード](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
で説明しています。

この [機能マトリックス](capability-matrix.md) では、機能ごと、
言語ごとに、機能を証明するテスト、未対応と予想されるケース、セルがUNVERIFIEDである理由を
示しています。

任意の [日付付きリモート観測](remote-observations/README.md) では
この違いが重要な理由を示します。12月5日、Microsoft Learnはモダンなディスカバリーを拒否しましたが、別途選択した旧式の接続では2025-06-18でネゴシエーションが行われました。
キャプチャによって、このコースの7月の目標が変わることはありません。通常のラボは引き続きオフラインです。
通常のラボは引き続きオフラインです。

## ティアとツールでは答える問いが異なる

- **SDKのティア.** この [SDK一覧](https://modelcontextprotocol.io/docs/sdk),
  ではRustとRubyがTier 1、JavaがTier 2です。ティアは拡張機能のサポートを保証しません。
  SDKの [ティアのページ](https://modelcontextprotocol.io/community/sdk-tiers)
  には、Tasksなどの拡張機能は「どのティアでも必須ではない」とあります。
- **3つの確認、それぞれ別の問い.** パッケージの復元で確認できるのは、「固定した
  バージョンを解決できるか」です。 [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  で成功すれば、「このサーバーはこのクライアントに応答したか」が分かります。合格した
  [上流の適合性](https://github.com/modelcontextprotocol/conformance)
  シナリオで分かるのは、「サーバーはそのシナリオの期待どおりに動作するか」です。
  Conformance v0.1.16は2026-07-28のリビジョンより前の2026-03-27に公開されたため、対象のリビジョンをシナリオがカバーしているか確認してください。
  この3つのいずれからも、特定の接続でどのリビジョンが使われたかは分かりません。
  それが分かるのはトレースです。
  トレースで確認できます。

## ラボを実行する

から [`solution/python`](solution/python/README.md)固定されたSDKをインストールし、
モダンなピア、続いて旧式のピアを試します。

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

期待される出力：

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

2つ目のコマンドは、意図的に終了コード1で終了します。
[Pythonの解決策](solution/python/README.md) には、応答しないピア、無効なデータを返すピア、権限エラーで拒否するピアなど、他のピアも
記載しています。

## 検証

から `solution/python`を実行します。

```powershell
python -W error -m unittest -v test_migration
```

を期待してください `Ran 25 tests` および `OK`。このテストスイートはネットワークを必要とせず、応答しないピアを待つテストはスリープせず、0.5秒のタイムアウトで合格します。また、次の点も
確認します。
次の点も確認します。

- コミット済みの変更前、変更後、フォールバックの各トレースにより、2025-11-25、2026-07-28、および意図的なフォールバックが証明され、新たに取得したキャプチャもそれらと一致する
  新たに取得したキャプチャがそれらと一致する
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0は、 `x-mcp-header` アノテーションを `float` パラメーターに付けた場合、
  ツール登録時に拒否する (`test_x_mcp_header_is_validated_at_registration`).
  この [ツール仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  では、アノテーションを付けられるのは整数、文字列、ブール値のパラメーターに限られます。

この [Pythonの解決策のREADME](solution/python/README.md#verify) では、25の
テストすべてについて、何を証明するかを示しています。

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
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`、ならびに
  `src/mcp/server/mcpserver/tools/base.py`。
  [v2.3.0のリリースノート](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  には、登録時の `x-mcp-header` 検証について記載されています (#3620).
- TypeScript、C#、Java、Rust、Go、Rubyの各ソースは、それぞれの
  [カード](#language-deltas).
- に記載されています。固定されたピアは `solution/python` の通信データに標準ライブラリのみを使用するため、
  SDKをアップグレードしても送信内容は変わりません。

に戻る： [モジュールの学習パス](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->