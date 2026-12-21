# Rust移行カード

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このカードを使って、Rust MCPピアを2025-11-25リビジョンから
公式SDKを使って2026-07-28へ移行します。 `rmcp` 3.12.1。クライアントが
リビジョンを選択する方法、MRTR対応レスポンスタイプ、サーバー状態の
保存場所を扱います。拡張機能の演習はありません。

ソースリンクは
[`rmcp-v3.12.1` タグ](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
パスは `crates/rmcp/src`.

## エントリーポイントを選ぶ

- **クライアント.** `ServiceExt::serve` 従来の `initialize`
  ハンドシェイクを (`service/client.rs`、746行目)引き続き実行します。2026-07-28を使用するには、
  `ClientServiceExt::serve_with_lifecycle` (768行目) を指定して
  `ClientLifecycleMode` (749～762行目)を呼び出します。
  [rmcp-v3.0.0のリリースノート](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  クライアントは「次の方法でこのライフサイクルを有効にする」と説明しています： `serve_with_lifecycle` と
  `ClientLifecycleMode::Discover` または `Auto`".
- **サーバー.** サポートするバージョンを
  `ServerHandler::supported_protocol_versions`から返します。リストにバージョンがない場合、
  ハンドシェイク時にrmcpは `initialize` を使って拒否します `-32022`
  (`service/server.rs`, `negotiate_protocol_version`478～505行目)。
  HTTPでは、 `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (から名前が変更された `with_stateful_mode` を使います
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## DiscoverとAutoがリビジョンを選択する仕組み

どちらのモードも、最初に `server/discover` を介して `discover_startup`
(`service/client.rs`1070～1190行目):

- リクエストの `_meta` は、 `preferred_versions` の各項目を順番に指定します。
  のバージョンは、 `ClientConfig::with_protocol_version` ここでは使用されません。
- に対しては、 `DiscoverResult`rmcpは、
  サーバーがリストに含める優先バージョンのうち最初のものを選びます (`select_protocol_version`326行目)。一致するものがなければ、
  を返します `NoCompatibleProtocolVersion` (1126行目)。空の
  `preferred_versions` は `NoPreferredProtocolVersion` (1083行目).
- に対しては、 `-32022`rmcpは、エラーの
  `data.supported` に含まれる次の優先バージョンで再試行するか、 `NoCompatibleProtocolVersion`
  (1169行目).
- 成功応答が `DiscoverResult`でない場合（たとえば `{}`）、
  `ExpectedInitResult` (1143行目)を返します。どちらのモードもフォールバックしません。
- それ以外の相関付けされたJSON-RPCエラーは、ピアが従来型であることを示します (1187行目),
  を除き、 `-32021` および `-32020`は最新仕様による拒否です
  (`is_modern_rejection_code`973行目)。トランスポートエラーは返され、従来型として
  扱われることはありません。
- Streamable HTTPでは、 `server/discover` への4xx応答は相関付けされた
  JSON-RPCエラーになります。rmcpはサーバー独自のエラーを維持するか、空またはプレーンテキストの本文の場合は `-32600`
  を生成します。401と403はトランスポートエラーのままです
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  412～454行目).

モードの違いは、その後の動作だけです (`service/client.rs`,
886～964行目):

- **`Initialize`** は `server/discover`を送信しません。 `initialize`
  ハンドシェイクは `ClientConfig` バージョンを使って実行します。
- **`Discover { preferred_versions }`** は従来型ピアのエラーを返します：
  「Discoverモードはフォールバックしない」 (902行目)。組み込みのタイムアウトがないため、
  応答のないピアを待ち続けます。
- **`Auto { preferred_versions, legacy_version }`** は、従来型の応答の後に `initialize` を実行します。
  それが失敗した場合、 `LegacyFallbackFailed` 両方の
  エラーを含めて返します (924～937行目)。また、ピアが
  10秒 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`以内に応答しない場合もフォールバックします)764行目
  、その後に届いたDiscover応答は無視します (939～951行目)。フォールバックでは `initialize` を使います。
  `legacy_version` それが `Some`なら、そうでなければ `ClientConfig` バージョンを使います
  (926～928行目および941～943行目).

の `ClientConfig` バージョンの既定値は `ProtocolVersion::LATEST`で、これは
2026-07-28 (`model.rs`156～159行目および176行目)です。このリビジョンには
ハンドシェイクがないため、バージョンを固定していない `Auto` フォールバックでは `initialize` を
`"protocolVersion": "2026-07-28"`とともに送信します。
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`201行目)を指定して固定します。10秒のタイムアウトは
`serve_with_lifecycle` (862行目).

### では設定できません。

選択結果の実測 `lifecycle`
このレッスンの固定ピアすべてに対して各モードを実行し、
[Rustステートレスコアの解答例](../../17-stateless-core/solution/rust/README.md).
を使いました。最初の5行は `legacy_peer.py --discover-error <reply>`を使用します。HTTPの
行では `http_peer.py --discover-status <status>`を使用します。日付は、
が報告したリビジョンです。それ以外は起動時の `peer_info().protocol_version` エラーです。
固定バージョンの有無によって結果は変わりませんでした。 `Auto` ピアの応答
`legacy_version`.

| 20秒後も応答なし | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 10秒後に2025-11-25 | HTTP 400、空の本文 |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Rust 17サーバー | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| 表ではなく、通信上ではバージョン固定が重要です。フォールバック時、固定されていない場合は | `-32022` | 2026-07-28 | 2026-07-28 |

を `Auto`
とともに送信し、固定されている場合は `initialize` 2025-11-25を送信します。 `"protocolVersion": "2026-07-28"`クライアントにとっての意味： `Auto`
は、

や

- `Auto` を含む、従来型に見えるあらゆるエラーでダウングレードし、 `-32602` 応答の遅いピアでもダウングレードします。起動後は
  `-32000`を確認し、ダウングレードを記録するか拒否してください。
  `peer_info().protocol_version` はHTTP 401または403ではダウングレードしないため、認証フロントエンドによって従来型ハンドシェイクに誘導されることはありません。
- `Auto` は決してダウングレードしませんが、応答のないピアに対してタイムアウトしません。
  を
- `Discover` でラップしてください。
  レッスン06の既存のRust HTTPクライアントはDiscoverを使用します `serve_with_lifecycle` において `tokio::time::timeout`.
- は `Initialize` 2026-07-28のみをサポートするサーバーに接続できません。

## を呼び出します。

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
は `serve_with_lifecycle` を
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
経由で使用し、 `StreamableHttpClientTransport` (20～27行目)を出力します。選択された
リビジョンは `peer_info()` (32行目と40行目)から出力します。その
`with_protocol_version(V_2026_07_28)` 呼び出し（ (14～18行目) ）はDiscoverによる選択に影響しません。
フォールバックがないため、すべての従来型ピアに対して失敗します。

に対しては、空の400応答で
`http_peer.py`を返して終了し、 `-32600` 401では `AuthRequired` を返し、403では
を返します。スモークテストでは、 `InsufficientScope` リクエストが
であることを確認してから、 `server/discover`, `tools/list`に続いて `tools/call`を実行し、
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`リクエストごとに `_meta`を行い、
`Mcp-Session-Id`.

## を行わないことを確認します。

- **MRTR対応レスポンスタイプ.** `ServerHandler::call_tool` サーバーは `CallToolResponse`ではなく
  `CallToolResult` (`handler/server.rs`を返します). `get_prompt` 639行目
  `read_resource` および `GetPromptResponse` を返します `ReadResourceResponse`
  (511行目と553行目). `CallToolResponse` は `Complete`, `InputRequired`105～113行目
  `Task` (`model/mrtr.rs`または)です。そして `CallToolResult` を使って変換します
  `.into()` (115行目)。rmcpが `input_required` を送信するのは2026-07-28のピアに対してのみです
  (`handler/server.rs`86～113行目).
- **クライアントは.** `RunningService::call_tool` に応答し、 `input_required` ラウンドを
  経由して処理します。 `ClientHandler`最大 `DEFAULT_MRTR_MAX_ROUNDS` (10)10回
  で最終的な `CallToolResult` (`service/client.rs`を返します
  `model/mrtr.rs`2417行目。). `Peer::call_tool` 53行目
  は1ラウンドだけ送信し、MRTRまたはタスクの応答を予期しないものとして扱います (1832行目)。生の応答を確認するには、
  `call_tool_once` (1583行目).

を使います。レッスン17のサーバーは `Complete` 結果のみを返します。
`InputRequired` や `Task`.

## は動作確認しません。

リクエストハンドラーごとに新しいハンドラーを生成するため、永続状態はハンドラーの外部に保持する必要がある」と、rmcp-v3.0.0のリリースノートには記載されています。
レッスン17のサーバーは、バスケットを
`StreamableHttpServerConfig` に保持します。ドキュメントには、2026-07-28のリクエストはレガシーセッション設定にかかわらず「常に
ステートレスに処理される」とも記されています
(`transport/streamable_http_server/tower.rs`227～230行目).

。 `Store` (の中に
`Arc<Mutex<HashMap>>`) を置き、サービスファクトリー内で各ハンドラーに複製します
(`replica_app` 。
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

各ハンドルは、それを作成した呼び出し元に紐づいているため、レプリカ間を移動するクライアントもバスケットを維持でき、他の呼び出し元がそれを使うことはできません。
ティアと拡張機能

## Rustは

SDK一覧 [でTier 1です。](https://modelcontextprotocol.io/docs/sdk).
SDKティアのページ [には、Tier 1 SDKは「実験的機能以外のすべての機能を実装する」とあり、](https://modelcontextprotocol.io/community/sdk-tiers)
「TasksやMCP Appsなどのプロトコル拡張機能は、どの
ティアでも必須ではない」と記載されています。rmcp 3.12.1には (拡張機能の型がありますが、このレッスンではテストしません。) このカードを根拠にRustの拡張機能
サポートを主張しないでください。 `io.modelcontextprotocol/tasks`
旧ピアの演習を実行する
Rust旧ピア演習

## では、このレッスンの

旧ピアと最新ピア [のテストを固定されたPythonピアに対して実行します。](../solution/rust/README.md) から
を実行して、4つのバイナリで13件のテストが成功することを確認してください。/テストでは実測した選択結果の表を検証し、さらに次の点も確認します：
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`は
`cargo test --locked` のみを送信した後、従来型ピアのエラーを返すため、黙ってダウングレードすることはありません。

。

- **`Discover`** は従来型ピアのエラーを返します
  `server/discover`。
- **`Auto`** を送信し `initialize` そして2025-11-25を次の対象に選択する `-32601`,
  `-32602`, `-32000`、空のHTTP 400、そして10秒間の無応答となる。また、
  フォールバック先として `-32010` をプローブから取得する。厳格な最新のピアに対しては、これは
  終了し `LegacyFallbackFailed` 両方のエラーを伴う。
- 後で `Auto` フォールバックすると、 `initialize` タイムアウトがないため、起動処理を次の中でラップする
  `tokio::time::timeout` どちらのモードでも。
- rmcpは検証しない `structuredContent` に対して `outputSchema` 上で
  クライアント側では、この演習の `try_tool` は検証する。

## パリティチェックを実行する

Rust 1.100.1とPython 3.13.17を使用し、 `mcp==2.3.0`。次のディレクトリ
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

期待される結果：

- **Cargo:** `4 passed` (単体テスト) および `2 passed` (`tests/wire.rs`).
- **プロトコルテスト:** `Ran 5 tests` および `OK`.
- **トランスクリプトテスト:** `Ran 1 test` および `OK`。このテストでは、共有ワイヤートランスクリプトの9つのステップすべてを再生する
  。

選択テーブルの行を再現するには、次の `lifecycle` 例を次の
モード (`initialize`, `discover`, `auto`で実行するか、 `auto-pinned`) とピアを指定する：

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

期待される結果： `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`。
`discover`の場合は、 `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` および終了コード1が期待される。所要時間は変動する。

HTTPピアの場合は、 `http_peer.py` を一方の端末で起動する。次の内容が出力される
`Serving http://127.0.0.1:<port>/mcp`。もう一方の端末では、そのURLを渡す：

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

レッスン06のクライアントのスモークテストを実行するには、
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

期待される結果は `1 passed` からの `tests/smoke.rs`.

これらのチェックでは、ディスカバリー、リクエストごとのエンベロープとバージョンエラー、
固定されたツール順序でのキャッシュヒント、2つのレプリカ間で呼び出し元にバインドされたハンドル、
および凍結されたピアに対するライフサイクルの選択を検証する。これらのチェックには含まれないのは
MRTR `input_required` ラウンド、 `subscriptions/listen`、リソース、または
拡張機能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->