# Rustでの旧世代ピア演習

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このCargoプロジェクトでは、レッスンの旧世代ピアと/新世代ピアの演習を
公式Rust SDKの `rmcp` 3.12.1で実行します。テストでは固定されたPythonピアを
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)で起動し、各rmcpライフサイクルモードで接続して、
すべてのJSON-RPCメッセージを記録します。実行されたリビジョンを証明し、暗黙の
ダウングレードでは失敗し、未対応の機能と失敗を区別して報告します。
まず [レッスン](../../README.md) と
[Rust移行カード](../../cards/rust.md) を読んでください。

## 前提条件

- Rust 1.100.1 (エディション2024、 `rust-version = "1.100"`)。クレートでは
  `rmcp = "=3.12.1"`を固定し、 `Cargo.lock` をコミットしているため、常に
  `--locked`.
- のPython 3.13を `PATH` として `python`渡してください。ピアは標準ライブラリのみを使うため、
  インストールは不要です。別のインタープリターを使うには、 `PYTHON`
  環境変数にそのパスを設定してください。

HTTPテストではrmcpのTLSなしreqwestトランスポートを使用するため、ビルドに
Cコンパイラーは不要です。Windows GNUツールチェーンでは、レッスン17の
[Windows GNUツールチェーンの注意事項](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
に従ってください。

## テストを実行する

このフォルダーから実行します。

```powershell
cargo test --locked
```

各テストバイナリにつき1行、計4行の結果が表示されます。

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` には約13秒かかります。これは、 `Auto` が10秒待機してから
応答のないピアにフォールバックするためです。すべての起動には制限時間が設けられているため、
ピアに問題がある場合はハングせず、テストが失敗します。

## プロジェクトの内容

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) にはヘルパーがあります。これらは
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` が任意のrmcpクライアントトランスポートをラップし、各メッセージを
    `Trace`に書き込みます。これはPythonのトレースと同じ `{"dir", "message"}` 形式です。
  - `connect` は `serve_with_lifecycle` 内部で呼び出されます。 `tokio::time::timeout`.
  - `refuse_downgrade` rmcpが2026-07-28を選択しない場合、失敗します。
  - `prove_revision` と `require_modern` だけから、実行された
    リビジョンを判断します。
  - `try_tool` と `try_resources` を返します。 `ok`, `unsupported`または `failed`.
  - `check_output` は `structuredContent` ツールの
    `outputSchema`に照らして検証します。対象は `type`, `properties`, `required`と `items`,
    で、このレッスンのツールには十分です。本番環境では完全なJSON Schemaバリデーターを
    使用してください。
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) がどのように `Discover` するかと `Auto`
  リビジョンを選択する方法を扱います。
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) はStreamable HTTPの応答を扱います。
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) は未対応および失敗の
  結果と出力スキーマを扱います。

ピアは次のとおりです。

| ピア | 動作 |
| --- | --- |
| `auth_error_peer.py` で `WEATHER_TOKEN=let-me-in` | 厳格な2026-07-28サーバー。これは `initialize` を含む `-32022`を拒否します。トークンがない場合、 `get_forecast` を返します。 `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 固定された2025-11-25サーバー。対応するのは `tools` 機能のみです。 `<reply>` 応答方法を決めます。 `server/discover`. |
| `broken_peer.py --mode silent` | リクエストを読み取りますが、応答しません。 |
| `http_peer.py --discover-status <status>` | 固定された2025-11-25のStreamable HTTPサーバー。応答内容は `server/discover` です。 `<status>`. |

## 各テストで証明されること

| テスト | 証明すること | 仕様の規則 |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` は2026-07-28を選択します。ワイヤー上では `server/discover`, `tools/list`, `tools/call`となり、 `initialize`. `get_forecast` は `structuredContent` に一致するものを返し、 `outputSchema`は `require_modern` トレースを受け入れます。 | 2世代対応クライアント "<strong>すべき</strong> を使ってプローブしてから `server/discover` 他のリクエストを送信する" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | に対しては `-32601`, `-32602`と `-32000`, `Discover` のみを送信した後、ピアのエラーを返します。 `server/discover`. `Auto` は `initialize` 2025-11-25で送信し、2025-11-25を選択し、さらに `refuse_downgrade` を捕捉します。 `{}` の結果では両方のモードが `ExpectedInitResult`で停止します。新世代ピアに対しては、 `Auto` も2026-07-28を選択します。 | 「フォールバックの <strong>必須ではない</strong> 特定のエラーコード1つだけを条件としてはならない」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。旧世代サーバーに対する新世代専用クライアントは失敗します。「stdioでは、クライアントは <strong>すべき</strong> を最初に送信して決定的に失敗させる。その後、クライアントはユーザーに実行可能なエラーを提示する」 `server/discover` 」 ([バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | がない場合、 `legacy_version`フォールバックでは `initialize` 2026-07-28を要求しますが、 `ClientConfig` 旧世代ピアは依然として2025-11-25で応答します。 | SDKの動作。 [カード](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | を参照してください。トレースガードは、ツール呼び出しが成功していても2025-11-25のトレースを拒否します。失敗した `Discover` では未証明のトレースが残り、ガードはこれも拒否します。 | 同じバージョニング規則です。実行可能なエラーを提示し、暗黙のうちに実行を続けないでください。 |
| `silent_peers_are_bounded` | `Auto` は10秒間応答がないとフォールバックします。 `Discover` は自力では戻らないため、呼び出し元の制限時間で (ここでは3秒) 停止します。 `Auto` がフォールバックした後、制限時間のない `initialize` を待つため、応答のないピアは呼び出し元の制限時間でのみ停止します。 (ここでは13秒). | 。「妥当なタイムアウト時間内に応答しない」ピアは旧世代です。 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | の401または403では、 `server/discover` 両方のモードが停止し、 `WWW-Authenticate` からのチャレンジが返されます。 `auth_challenge()`はどちらも送信しません。 `initialize`. | 401と403は [認証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)に由来し、バージョニングではないため、世代を示す証拠にはなりません。 (レッスンの方針では). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcpは空の400を `-32600`. `Discover` に変換します。 `Auto` は2025-11-25にフォールバックします。 | 2世代対応クライアントは "<strong>してもよい</strong> まず新世代のリクエストを試して、サーバーがどの世代を実装しているかを検出することが。 `400 Bad Request`では、クライアントは <strong>すべき</strong> フォールバックする前に応答本文を確認する」 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | 旧世代ピアには `resources` 機能も `get_alerts` ツールもありません。どちらも `unsupported`であり、ワイヤー上に `resources/list` はなく、 `tools/call`も1つだけです。 `get_forecast`. | 両者は <strong>必ず</strong> 「正常にネゴシエートされた機能のみを使用する」 ([2025-11-25のライフサイクル](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | トークンがない場合、 `get_forecast` は `-32010`を返します。結果は `failed`となり、クライアントは2026-07-28を維持し、どちらのモードでも `initialize`は何も送信しません。 | 世代を決めるのはプローブだけです。呼び出しの失敗は調査の失敗であり、 (レッスンの方針では). |
| `a_guarded_discover_fails_both_modes` | ピアが `server/discover` を拒否した場合、 `-32010`, `Discover` は `-32010`. `Auto` を旧世代として扱い、 `initialize`を送信して、 `LegacyFallbackFailed` を返します。 `-32010` と厳格なピアの `-32022`. | 「認識済みの新世代エラー以外は、旧世代サーバーを示す」 ([バージョニング](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))。レッスンの方針では権限エラー時にフォールバックしません。Rustでは、その場合に `Discover` を使用してください。 |
| `output_that_breaks_the_schema_is_a_failure` | がある場合、rmcpの `--bad-output`は `call_tool` 不正な `structuredContent` を成功として返します。 `try_tool` は `failed`を両世代で返します。 | 「サーバーは <strong>必ず</strong> このスキーマに準拠した構造化結果を提供しなければならない。クライアントは <strong>すべき</strong> 構造化結果をこのスキーマに照らして検証する」 ([ツール](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

内の2つのユニットテストでは、 `src/lib.rs` が `check_output` を確認し、
`prove_revision` が2026-07-28の `_meta` バージョンを含まないリクエストを検出することを確かめます。

## rmcpが行うこと、行わないこと

rmcp 3.12.1でこれらの動作を確認しました。ソースコードの行番号は
[Rust移行カード](../../cards/rust.md).

- `Discover` はフォールバックしません。ピアのエラーを返しますが、独自の
  タイムアウトはありません。
- `Auto` は、プローブに対するあらゆるJSON-RPCエラーでフォールバックします。ただし、新世代の
  エラー `-32022`, `-32021`と `-32020`は除きます。テストでは、 `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)と `-32010`でこれを確認しています。また、
  10秒間応答がない場合もフォールバックします。このタイムアウトは設定できません。
- フォールバック `Auto` 後は、 `initialize` リクエストにタイムアウトがありません。
  両方のモードで `tokio::time::timeout` 起動をラップしてください。
- が成功でも、それが `DiscoverResult`ではない場合、たとえば `{}`は両方のモードを
  で停止します。 `ExpectedInitResult`レッスンのstdio表では、その応答を
  旧世代とみなすため、 `Auto` レッスンでフォールバック可能とされている場合でもフォールバックしません。
- HTTPでは、401または403はトランスポートエラーのままなので、 `Auto` は
  ダウングレードしません。 `auth_challenge()` は両方に対して `WWW-Authenticate` 値を返しますが、
  は `is_authorization_required()` 401に対してのみ `true` です。
- rmcpはクライアント側で `structuredContent` を `outputSchema` に照らして
  検証しません。 `try_tool` と同様に、自分で検証してください。

## 未検証

- **その他のプラットフォーム.** テストを実行したのは、
  `x86_64-pc-windows-gnu` ツールチェーンを使用したWindowsのみです。Linux、macOS、MSVCのビルドは
  実行していません。
- **フォーマットとLint.** `rustfmt` と `clippy` は検証用ツールチェーンにインストールされていなかったため、
  および `cargo fmt --check` は `cargo clippy` 実行して
  いません。
- **対象外.** テストでは次のものを扱いません。 `-32022` 再試行、
  `-32020` または `-32021` プローブでのMRTR `input_required` ラウンド、あるいは
  Tasks拡張。レッスン内の固定ピアは、これらの応答を返しません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->