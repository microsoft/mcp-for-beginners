# Rustでの旧バージョンピア演習

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このCargoプロジェクトでは、レッスンの旧バージョンピアと/新バージョンピアの演習を
公式Rust SDKの `rmcp` 3.12.1で実行します。テストでは固定されたPythonピアを
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)で起動し、各rmcpライフサイクルモードで接続して、
すべてのJSON-RPCメッセージを記録します。どのリビジョンが実行されたかを証明し、暗黙の
ダウングレードを失敗として扱い、未対応機能と失敗を区別して報告します。
まず [レッスン](../../README.md) と
[Rust移行カード](../../cards/rust.md) を読んでください。

## 前提条件

- Rust 1.100.1 (エディション2024、 `rust-version = "1.100"`)。クレートは
  `rmcp = "=3.12.1"`を固定しており、 `Cargo.lock` はコミット済みなので、必ず渡してください
  `--locked`.
- Python 3.13を `PATH` として指定します `python`。ピアは標準ライブラリのみを使用するため、
  インストールするものはありません。別のインタープリターを使うには、 `PYTHON`
  環境変数にそのパスを設定してください。

HTTPテストではrmcpのreqwestトランスポートをTLSなしで使用するため、ビルドに
Cコンパイラーは必要ありません。Windows GNUツールチェーンでは、
[Windows GNUツールチェーンの注意事項](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
（レッスン17）に従ってください。

## テストを実行する

このフォルダーから実行します。

```powershell
cargo test --locked
```

テストバイナリーごとに1行、合計4行の結果が表示されます。

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` には約13秒かかります。これは、 `Auto` が10秒待機してから
応答のないピアをフォールバックさせるためです。起動処理はすべて時間制限付きで実行されるため、
ピアに問題があれば、ハングせずにテストが失敗します。

## プロジェクトの内容

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) にはヘルパーがあります。これらは
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` は任意のrmcpクライアントトランスポートをラップし、各メッセージを
    `Trace`に書き込みます。これは `{"dir", "message"}` Pythonトレースと同じ形式です。
  - `connect` は `serve_with_lifecycle` 内で呼び出し、 `tokio::time::timeout`.
  - `refuse_downgrade` rmcpが2026-07-28を選択しない場合に失敗します。
  - `prove_revision` と `require_modern` は、トレースだけからどの
    リビジョンが実行されたかを判定します。
  - `try_tool` と `try_resources` を返し、 `ok`, `unsupported`または `failed`.
  - `check_output` は `structuredContent` ツールの
    `outputSchema`に照らして検証します。対象範囲は `type`, `properties`, `required`と `items`,
    で、このレッスンのツールには十分です。本番環境では完全なJSON Schemaバリデーターを使用してください。
    本番環境では完全なJSON Schemaバリデーターを使用してください。
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) は、どのように `Discover` が `Auto`
  リビジョンを選択するかを扱います。
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) はStreamable HTTPの応答を扱います。
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) は未対応と失敗の
  結果、および出力スキーマを扱います。

ピアは次のとおりです。

| ピア | 動作 |
| --- | --- |
| `auth_error_peer.py` を備えた `WEATHER_TOKEN=let-me-in` | 厳格な2026-07-28サーバー。これは `initialize` を含まない要求を拒否します `-32022`がない場合、 `get_forecast` は `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 能力のみを備えた固定版2025-11-25サーバー。 `tools` 能力。 `<reply>` 応答方法を決定します `server/discover`. |
| `broken_peer.py --mode silent` | 要求を読み取りますが、決して応答しません。 |
| `http_peer.py --discover-status <status>` | 要求に応答する固定版2025-11-25 Streamable HTTPサーバー。 `server/discover` を使用した `<status>`. |

## 各テストで証明されること

| テスト | 証明されること | 仕様上のルール |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` は2026-07-28を選択します。ワイヤー上の要求は `server/discover`, `tools/list`, `tools/call`で、 `initialize`. `get_forecast` は `structuredContent` に一致する応答を返し、 `outputSchema`は `require_modern` そのトレースを受け入れます。 | 新旧両対応クライアントは "<strong>するべきです</strong> を使ってプローブし、 `server/discover` 他の要求を送る前に」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | に対して `-32601`, `-32602`および `-32000`, `Discover` だけを送信した後、ピアのエラーを返します。 `server/discover`. `Auto` は `initialize` を2025-11-25として送信し、2025-11-25を選択します。また `refuse_downgrade` はそれを捕捉します。 `{}` の結果では、両モードとも `ExpectedInitResult`で停止します。新バージョンピアに対しては、 `Auto` も2026-07-28を選択します。 | 「フォールバックは <strong>してはなりません</strong> 特定の1つのエラーコードを条件として」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。旧サーバーに対する新バージョン専用クライアントは失敗します。「stdioでは、クライアントは <strong>するべきです</strong> を送信して `server/discover` 確実に失敗させるべきです。その後、クライアントはユーザーに実行可能なエラーを提示します」 ([バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | がない場合、 `legacy_version`フォールバックでは `initialize` を要求します。これは `ClientConfig` バージョンです。旧バージョンピアはそれでも2025-11-25で応答します。 | SDKの動作。 [カードを参照してください](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | トレースガードは、ツール呼び出しが成功していても、2025-11-25のトレースを拒否します。失敗した `Discover` 場合は証明されていないトレースが残り、ガードもそれを拒否します。 | 同じバージョニングのルールです。実行可能なエラーを提示し、黙って続行してはいけません。 |
| `silent_peers_are_bounded` | `Auto` は10秒間応答がないとフォールバックします。 `Discover` は自力では戻らないため、呼び出し側の制限である (ここでは3秒) が停止させます。フォールバック後、 `Auto` は `initialize` を待ちますが、それ自体に制限時間はないため、応答しないピアは呼び出し側の制限時間でのみ停止されます (ここでは13秒). | 「妥当なタイムアウト時間内に応答しない」ピアは旧バージョンです ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | での401または403は `server/discover` 両モードを停止させ、 `WWW-Authenticate` からのチャレンジとともに返されます `auth_challenge()`は送信されません `initialize`. | 401と403は [認証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)に由来し、バージョニングではないため、世代を示す証拠にはなりません (レッスンの方針). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcpは空の400を `-32600`. `Discover` として返し、 `Auto` は2025-11-25にフォールバックします。 | 新旧両対応クライアントは "<strong>してもかまいません</strong> まず新バージョンの要求を試して、サーバーがどちらの世代を実装しているか検出できます。 `400 Bad Request`では、クライアントは <strong>するべきです</strong> フォールバックする前に応答本文を調べる」 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | 旧バージョンピアには `resources` 能力も `get_alerts` ツールもありません。どちらも `unsupported`であり、ワイヤー上には `resources/list` が1つだけ存在します `tools/call`。これは `get_forecast`. | 両者は <strong>しなければなりません</strong> 「正常にネゴシエートされた能力のみを使用する」 ([2025-11-25のライフサイクル](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | トークンがない場合、 `get_forecast` は `-32010`を返します。結果は `failed`となり、クライアントは2026-07-28を維持し、 `initialize`はどちらのモードでも送信されません。 | 世代を決めるのはプローブだけです。呼び出しの失敗は、調査が不十分であることを示します (レッスンの方針). |
| `a_guarded_discover_fails_both_modes` | ピアが `server/discover` を拒否すると、 `-32010`, `Discover` は `-32010`. `Auto` それを旧バージョンとみなし、 `initialize`を送信して `LegacyFallbackFailed` を返し、 `-32010` 厳格なピアからの `-32022`. | 既知の新バージョンエラー以外はすべて「旧サーバーであることを示す」 ([バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))。このレッスンの方針では権限エラー時にフォールバックしません。Rustでは `Discover` を使用してください。 |
| `output_that_breaks_the_schema_is_a_failure` | があると、rmcpの `--bad-output`は不正な `call_tool` を `structuredContent` 成功として返します。 `try_tool` は `failed`をどちらの世代でも報告します。 | 「サーバーは <strong>しなければなりません</strong> このスキーマに準拠した構造化結果を提供しなければなりません。クライアントは <strong>するべきです</strong> 構造化結果がこのスキーマに準拠しているか検証する」 ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

内の2つのユニットテストは `src/lib.rs` を確認し、 `check_output` および
`prove_revision` が2026-07-28の `_meta` バージョンを含まない要求を検出することを確認します。

## rmcpが行うこと、行わないこと

これらの動作はrmcp 3.12.1で確認しました。ソースコードの行番号は
[Rust移行カード](../../cards/rust.md).

- `Discover` はフォールバックしません。ピアのエラーを返しますが、それ自体の
  タイムアウトはありません。
- `Auto` は、プローブへのJSON-RPCエラーであれば、新バージョンの
  エラー `-32022`, `-32021`と `-32020`を除き、すべてフォールバックします。テストでは `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)と `-32010`について確認しています。また、
  10秒間応答がない場合にもフォールバックします。このタイムアウトは設定できません。
- の後に `Auto` がフォールバックすると、 `initialize` 要求にはタイムアウトがありません。
  を使って `tokio::time::timeout` 両モードで起動処理をラップしてください。
- でない成功応答は、たとえば `DiscoverResult`のようなものも、両モードを `{}`で停止させます
  。 `ExpectedInitResult`このレッスンのstdio表では、その応答を
  旧バージョンと判定するため、 `Auto` は、レッスンでフォールバックしてもよいとされる状況でもフォールバックしません。
- HTTPでは401または403はトランスポートエラーのままなので、 `Auto` は
  ダウングレードしません。 `auth_challenge()` は `WWW-Authenticate` 値を両方に返しますが、
  は `is_authorization_required()` 401の場合 `true` に限られます。
- rmcpは `structuredContent` を `outputSchema` クライアント側で検証しません。
  自身で検証してください。これは `try_tool` も同様です。

## 未検証

- **その他のプラットフォーム.** テストを実行したのは、
  `x86_64-pc-windows-gnu` ツールチェーンを使ったWindowsのみです。Linux、macOS、MSVCでのビルドは
  実行していません。
- **フォーマットとリンター.** `rustfmt` および `clippy` は
  検証用ツールチェーンにインストールされていなかったため、 `cargo fmt --check` と `cargo clippy` は
  実行していません。
- **対象外.** テストでは `-32022` 再試行、
  `-32020` または `-32021` プローブ時のMRTR `input_required` ラウンド、あるいは
  Tasks拡張を検証していません。このレッスンの固定ピアは、それらの応答を生成しません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->