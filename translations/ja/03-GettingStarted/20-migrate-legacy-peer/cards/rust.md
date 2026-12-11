# Rust移行ガイド

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このガイドを使って、公式SDKを用い、Rust MCPピアを2025-11-25改訂版から
2026-07-28へ移行します。 `rmcp` 3.12.1です。クライアントが
改訂版を選択する方法、MRTR対応レスポンス型、およびサーバー状態の
保存場所について説明します。拡張機能の演習はありません。

ソースリンクは
[`rmcp-v3.12.1` タグ](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
を指しています。パスは `crates/rmcp/src`.

## エントリーポイントを選ぶ

- **クライアント.** `ServiceExt::serve` 引き続き従来の `initialize`
  ハンドシェイク (`service/client.rs`（746行目）を実行します)。2026-07-28で通信するには、
  `ClientServiceExt::serve_with_lifecycle` (768行目) で
  `ClientLifecycleMode` (749～762行目)を呼び出します。
  [rmcp-v3.0.0のリリースノート](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  クライアントは「次を使ってこのライフサイクルを選択する」と説明しています。 `serve_with_lifecycle` および
  `ClientLifecycleMode::Discover` または `Auto`".
- **サーバー.** サポートするバージョンを次から返します。
  `ServerHandler::supported_protocol_versions`バージョンのリストに含まれていない場合
  ハンドシェイクで、rmcpは `initialize` で拒否します。 `-32022`
  (`service/server.rs`, `negotiate_protocol_version`478～505行目)。
  HTTPでは、 `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (から名前が変更された `with_stateful_mode` を使います。
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## DiscoverとAutoが改訂版を選択する仕組み

どちらのモードも、まず `server/discover` を介して `discover_startup`
(`service/client.rs`1070～1190行目):

- リクエストの `_meta` は、 `preferred_versions` の各エントリーを順に指定します。
  のバージョンは `ClientConfig::with_protocol_version` ここでは使われません。
- の場合、 `DiscoverResult`rmcpは、
  サーバーが提示する (`select_protocol_version`326行目)のうち、最も優先度の高いバージョンを選びます。一致するものがなければ、
  を返します。 `NoCompatibleProtocolVersion` (1126行目)が空の場合は
  `preferred_versions` を返します。 `NoPreferredProtocolVersion` (1083行目).
- の場合、 `-32022`rmcpは、エラーの
  `data.supported` に記載された次に優先度の高いバージョンで再試行するか、 `NoCompatibleProtocolVersion`
  (1169行目).
- 成功応答が `DiscoverResult`ではない場合（たとえば `{}`）、
  `ExpectedInitResult` (1143行目)を返します。どちらのモードもフォールバックしません。
- その他の相関付けられたJSON-RPCエラーは、ピアがレガシーであることを示します (1187行目),
  ただし `-32021` と `-32020`は、モダンな拒否応答です
  (`is_modern_rejection_code`973行目)。トランスポートエラーはレガシー扱いに
  せず、そのまま返します。
- Streamable HTTPでは、 `server/discover` に対する4xx応答は相関付けられた
  JSON-RPCエラーになります。rmcpはサーバー独自のエラーを保持するか、空またはプレーンテキストの本文に対してエラーを生成します。 `-32600`
  空またはプレーンテキストの本文の場合に生成されるエラーは
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  412～454行目).

モードの違いは、その後の処理だけです (`service/client.rs`,
886～964行目):

- **`Initialize`** は `server/discover`を一切送信しません。 `initialize`
  ハンドシェイクを実行し、 `ClientConfig` バージョンを使います。
- **`Discover { preferred_versions }`** はレガシーピアのエラーを返します。
  「Discoverモードはフォールバックしません」 (902行目)。組み込みのタイムアウトはないため、
  応答のないピアを待ち続けます。
- **`Auto { preferred_versions, legacy_version }`** は、 `initialize` レガシー応答の後に
  を実行します。失敗した場合は、 `LegacyFallbackFailed` 両方の
  エラーを伴って (924～937行目)を返します。また、ピアが
  10秒 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`以内に応答しない場合もフォールバックします)764行目
  。その後、遅れて届いた (Discover応答は無視します)939～951行目 `initialize` 。フォールバックでは、
  `legacy_version` を使います。指定があればそれを使い `Some`、なければ `ClientConfig` バージョンを使います
  (926～928行目および941～943行目).

の `ClientConfig` バージョンのデフォルトは `ProtocolVersion::LATEST`2026-07-28
2026-07-28 (`model.rs`156～159行目および176行目)です。この改訂版には
ハンドシェイクがないため、バージョンを固定していない `Auto` フォールバックでは `initialize` を
`"protocolVersion": "2026-07-28"`で送信します。
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`201行目)。10秒のタイムアウトは
`serve_with_lifecycle` (862行目).

### 選択結果の測定

レッスンで固定した各ピアに対してすべてのモードを実行しました。使用したのは `lifecycle`
の例で、
[Rustのステートレスコアの解答](../../17-stateless-core/solution/rust/README.md).
最初の5行は `legacy_peer.py --discover-error <reply>`を使用します。HTTPの
行では `http_peer.py --discover-status <status>`を使用します。日付は、
が `peer_info().protocol_version` 報告した改訂版を示し、それ以外は起動時の
エラーを示します。 `Auto` 固定した
`legacy_version`.

| ピアの応答 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20秒経過しても応答なし | 10秒後に2025-11-25 |
| HTTP 400、本文なし | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rustサーバー17 | `-32022` | 2026-07-28 | 2026-07-28 |

バージョンの固定が通信に影響することは、この表からは分かりません。フォールバック時、バージョンを固定していない場合は `Auto`
を送信し、 `initialize` には `"protocolVersion": "2026-07-28"`を使います。固定した場合は `Auto`
2025-11-25を送信します。

クライアントへの影響：

- `Auto` は、 `-32602` や
  `-32000`を含む、レガシーらしいエラーすべてと、応答の遅いピアに対してダウングレードします。起動後は
  `peer_info().protocol_version` を確認し、ダウングレードをログに記録するか拒否してください。
- `Auto` はHTTP 401または403ではダウングレードしないため、認証プロキシによってレガシー
  ハンドシェイクに誘導されることはありません。
- `Discover` はダウングレードしませんが、応答のないピアに対してタイムアウトしません。
  を `serve_with_lifecycle` でラップしてください。 `tokio::time::timeout`.
- バージョンを固定していない `Initialize` クライアントは、2026-07-28のみをサポートするサーバーに接続できません。

## 既存のRust HTTPクライアントはDiscoverを使う

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
レッスン06では、 `serve_with_lifecycle` を
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
で呼び出します `StreamableHttpClientTransport` (20～27行目)。選択された
改訂版は `peer_info()` (32行目と40行目)から出力します。
`with_protocol_version(V_2026_07_28)` の呼び出し (14～18行目) はDiscoverの選択に影響しません。
。

フォールバックがないため、すべてのレガシーピアに対して失敗します。
`http_peer.py`の場合、空の400応答では `-32600` で終了し、 `AuthRequired` 401では
、403では `InsufficientScope` で終了します。スモークテストでは、
リクエストが `server/discover`, `tools/list`であることを確認してから、 `tools/call`を実行し、
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`リクエストごとに `_meta`を行い、Discoverを実行しないことを確認します。
`Mcp-Session-Id`.

## MRTR対応レスポンス型

- **サーバーは.** `ServerHandler::call_tool` を返します `CallToolResponse`ではありません
  `CallToolResult` (`handler/server.rs`639行目). `get_prompt` および
  `read_resource` を返します `GetPromptResponse` および `ReadResourceResponse`
  (511行目と553行目). `CallToolResponse` は `Complete`, `InputRequired`または
  `Task` (`model/mrtr.rs`105～113行目)で、 `CallToolResult` を使って変換します
  `.into()` (115行目)。rmcpは `input_required` 2026-07-28のピアに対してのみ
  (`handler/server.rs`86～113行目).
- **クライアントは.** `RunningService::call_tool` 応答し、 `input_required` ラウンド
  を通じて `ClientHandler`最大 `DEFAULT_MRTR_MAX_ROUNDS` (10)ラウンドまで処理してから、
  最終的な `CallToolResult` (`service/client.rs`を返します（2417行目）。
  `model/mrtr.rs`53行目). `Peer::call_tool` は1ラウンドだけ送信し、
  MRTRまたはタスクの応答を予期しない応答として扱います (1832行目)。生の応答を確認するには、
  `call_tool_once` (1583行目).

レッスン17のサーバーは `Complete` 結果のみを返します。
`InputRequired` や `Task`.

## は扱いません。

rmcp-v3.0.0のリリースノートには、次のようにあります。「RMCPはリクエストごとに新しいハンドラーを作成するため、永続状態はハンドラーの外部に置く必要があります。」
。
`StreamableHttpServerConfig` ドキュメントには、2026-07-28のリクエストは「常に
ステートレスに処理される」とあり、レガシーのセッション設定には左右されません
(`transport/streamable_http_server/tower.rs`227～230行目).

レッスン17のサーバーは、バスケットを `Store` (に保持し、
`Arc<Mutex<HashMap>>`) サービスファクトリーで各ハンドラーに複製します
(`replica_app` 。
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

各ハンドルは、それを作成した呼び出し元に紐付けられるため、レプリカ間を移動するクライアントもバスケットを保持でき、他の呼び出し元がそのバスケットを使うことはできません。
。

## Tierと拡張機能

Rustは、 [SDK一覧](https://modelcontextprotocol.io/docs/sdk).
でTier 1です。 [SDK Tierのページ](https://modelcontextprotocol.io/community/sdk-tiers)
には、Tier 1のSDKは「実験的でないすべての機能を実装する」とあり、また
「プロトコル拡張機能 (（TasksやMCP Appsなど）) はどのTierでも必須ではない」と記載されています。
rmcp 3.12.1には `io.modelcontextprotocol/tasks`
拡張機能の型がありますが、このレッスンではテストしません。このガイドを根拠にRustの拡張機能
サポートを主張しないでください。

## 旧ピアの演習を実行する

この [Rustの旧ピア演習](../solution/rust/README.md) では、レッスンの
旧ピアとモダンピア/のテストを、固定したPythonピアに対して実行します。
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`から次を実行し、
`cargo test --locked` 4つのバイナリで13件のテストが成功することを確認してください。

テストでは、測定した選択結果の表を確認し、さらに次の点を検証します。

- **`Discover`** は
  `server/discover`のみを送信した後、レガシーピアのエラーを返すため、気付かれないままダウングレードすることはありません。
- **`Auto`** を送信し `initialize` には2025-11-25を選択し `-32601`,
  `-32602`, `-32000`、空のHTTP 400、そして10秒間の無応答を返します。また
  フォールバック先として `-32010` をプローブから取得します。厳格な最新のピアでは、これは
  両方のエラーを伴って `LegacyFallbackFailed` で終了します。
- その後 `Auto` がフォールバックすると、 `initialize` にはタイムアウトがないため、起動を
  `tokio::time::timeout` の両方のモードでラップしてください。
- rmcpは `structuredContent` を `outputSchema` に対して
  上で検証しないため、この演習の `try_tool` は検証します。

## パリティチェックを実行する

Rust 1.100.1とPython 3.13.17を使用し、 `mcp==2.3.0`。
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

想定される結果:

- **Cargo:** `4 passed` (ユニットテスト) と `2 passed` (`tests/wire.rs`).
- **プロトコルテスト:** `Ran 5 tests` と `OK`.
- **トランスクリプトテスト:** `Ran 1 test` と `OK`。このテストでは共有ワイヤトランスクリプトの9つのステップすべてを再生し
  ます。

選択テーブルの行を再現するには、 `lifecycle` 例を
モード (`initialize`, `discover`, `auto`、または `auto-pinned`) とピアを指定して実行します:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

想定される結果 `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`。
`discover`の場合、 `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` となり、終了コードは1です。所要時間は異なります。

HTTPピアの場合は、 `http_peer.py` を1つ目のターミナルで起動します。次の内容が表示されます
`Serving http://127.0.0.1:<port>/mcp`。2つ目のターミナルでは、そのURLを渡します:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

lesson 06クライアントのスモークテストを実行するには、
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

想定される出力は `1 passed` で、実行元は `tests/smoke.rs`.

これらのチェックでは、ディスカバリー、リクエストごとのエンベロープとバージョンエラー、
固定されたツール順序でのキャッシュヒント、2つのレプリカ間で呼び出し元にバインドされたハンドル、
および凍結されたピアに対するライフサイクル選択を確認します。対象としていないのは
MRTR `input_required` ラウンド `subscriptions/listen`、リソース、またはあらゆる
拡張機能です。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->