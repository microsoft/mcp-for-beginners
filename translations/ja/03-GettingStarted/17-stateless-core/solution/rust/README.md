# Rustのステートレスなコア

> このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

検出、呼び出しごとのメタデータ、明示的なハンドル、レプリカ間の
公式Rust SDKによる認可 (`rmcp`)。実行前に
[レッスンとローカル限定のIDに関する警告](../../README.md) を読んでください。HTTP
モードで実行します。この移植版はPython版、TypeScript版、C版と同じツール、ワイヤ動作、テストを備えています。
TypeScript版とC版の# 実装。

## 前提条件とセットアップ

Rust 1.100.1 (エディション2024、 `rust-version = "1.100"`)を使用してください。クレートでは
`rmcp = "=3.12.1"`; `Cargo.lock` がコミット済みなので、必ず `--locked`を渡してください。
このディレクトリで実行します。

```powershell
cargo build --locked
```

クライアントを実行する前にビルドしてください。クライアントは兄弟ディレクトリにある `server` バイナリを
同じ `target` フォルダーから起動します。Python 3.13.17と `mcp==2.3.0` が必要なのは、
にある共通プロトコルテストだけです。 [確認](#verify).

## 実行

```powershell
cargo run --locked --quiet --bin client
```

想定される出力:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTPの場合は、このサーバーを起動したままにしてください。次のように表示されます
`{"url":"http://127.0.0.1:8017/mcp"}`。一時ポートを `--port 0` に指定します。

```powershell
cargo run --locked --quiet --bin server -- --http
```

別のターミナルで実行します:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

同じ行が表示されますが、 `Created on A; continued on B` (順序は
逆になることがあります)。Ctrl+Cでサーバーを停止します。

## 確認

このフォルダーで、 `cargo build --locked`の後に実行します。macOSまたはLinuxでは、
を使用します `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

次の結果を確認します `4 passed` (ユニットテスト) と `2 passed` (`tests/wire.rs`) Cargoのテスト、5件のプロトコルテストの成功、1件のトランスクリプトテストの成功、
ワイヤステップの成功 (件、)および
個のツールが一覧表示されます。 `tools/call` 結果には `basket_id` と
`"replica": "stdio"`.

が含まれます。Pythonのハーネスには、 `cargo run`ではなく、ビルド済みバイナリを指定してください。各ハーネスは
応答ごとに15秒待機し、初回の `cargo run` コンパイル時間も
その待ち時間に含まれます。

## rmcpがここで行うこと、行わないこと

rmcp 3.12.1は、このサンプルに追加コードを記述しなくても、次の機能を提供します:

- `server/discover` およびリクエストごとの `_meta` 検証。サポートされていないバージョンの場合は
  が返されます `-32022`。メタデータがない場合は `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`、キャッシュヒントフィールド、および `Mcp-Method`/`Mcp-Name`
  ヘッダーの検証が返されます。 (`-32020`).
- クライアントのライフサイクル、リクエストごとのメタデータ、
  `RunningService::call_tool`でのMRTRラウンド、および標準HTTPヘッダー。
- ループバック `Host` および `Origin` の検証を行います。受け付けるのは、 `localhost` と `127.0.0.1` のオリジンを使う
  HTTPのみです。

このサンプルで実装している機能:

- **ツールの順序.** `ToolRouter::list_all()` ツールを名前順に並べ替えます
  (`handler/server/router/tool.rs`)。そのため `list_tools` は、
  `create_basket` より前に配置されるよう手作業で記述されています `add_document`。また、 `ttlMs: 0` と
  `cacheScope: "private"`.
- **意図的な `1900-01-01` プローブ。.** STDIOでは、クライアントは1つのリクエストについて
  `_meta` を `PeerRequestOptions::with_meta`で上書きします。HTTPでは
  SDKのトランスポートは追加しますが、 `Mcp-Method` だけを
  2026-07-28以降のバージョンに対して (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **ID、レプリカ、ゲートウェイ.** axumミドルウェアは
  教材用トークンを強制し、ループバックのOriginのみを受け付けます。rmcpはHTTPリクエストをリクエストコンテキストにコピーし、ハンドラーはそこから呼び出し元を読み取ります。
  `Parts` この方法でハンドラーは呼び出し元を読み取ります。
  2つのレプリカとラウンドロビンゲートウェイは、rmcpではなくaxumで実装されています。
- **ハンドル.** ストア、24バイトのランダムハンドル、5分間の有効期限、
  バスケット上限は `Store`にあり、 `Arc`.

このサンプルはリソースを公開しないため、 `resources/read`
が存在しないリソースに対して `-32602` を返すことは確認しません。また、MRTRの
`input_required` 結果、 `subscriptions/listen`、Tasks拡張もテストしません。rmcpには
これらすべての型がありますが、このレッスンでは検証しません。

### Windows GNUツールチェーンに関する注意事項

検証には `x86_64-pc-windows-gnu`を使用しました。MSVCツールチェーンでは
Visual Studio Build Toolsが必要だからです。GNUツールチェーンの場合:

- この `windows-link` 依存関係には `dlltool`が必要で、さらにアセンブラーが必要です
  (`as.exe`) RustのGNUツールチェーンには同梱されていません。ツールチェーンの
  `dlltool` は `as` からではなく、自身のフォルダーから実行されるため、 `PATH`MinGW-w64の
  binutils `as.exe` (とDLLをその隣にコピーして) ください
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`。再実行して
  を `as.exe` にだけ配置したところ、 `PATH` で失敗しました `CreateProcess`.
- MinGW `dlltool` は260文字を超えるパスで失敗します。ビルドで
  が報告された場合は `Can't open def file`、短い `CARGO_TARGET_DIR`を設定してください。例:
  `C:\t`。するとバイナリは `target\debug`.

ここではなく、そこに配置されます。これらの手順はWindows GNUツールチェーンにのみ適用されます。Linux、macOS、MSVCでの
ビルドはこのサンプルでは実行していません。

## 移行による変更点

以下は、2025-11-25頃のrmcp 2.xのサーバーとクライアントから、この
2026-07-28対応サンプルへの変更点です。rmcp 3.0.0は、2026-07-28に初めて対応したリリースです。

- **クライアントの起動.** rmcp 2.xでは、 `client_config.serve(transport)` を実行し、
  `initialize`その後 `notifications/initialized`を実行します。このクライアントは
  `serve_with_lifecycle` を呼び出し、
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  を送信して、 `server/discover` サーバーが提示する優先バージョンのうち最初のものを選択します。
  サーバーが提示するバージョンから選択します。
- **ハンドシェイク.** 2025-11-25のセッションでは、一度だけネゴシエーションを行います。2026-07-28には
  ハンドシェイクがありません。このサーバーが提示するのは2026-07-28のみなので、rmcpは旧式の
  `initialize` を `-32022`.
- **拒否します。.** リクエストメタデータ
  2025-11-25では、セッションにバージョンと `_meta` ケイパビリティが含まれます。現在はすべてのリクエストに
  プロトコルバージョン、クライアント情報、クライアントケイパビリティが含まれます。サーバーは未対応の
  バージョン (`-32022`) または必須フィールドの欠落を拒否します (`-32602`).
- **HTTP.** 2025-11-25のサーバーでは `Mcp-Session-Id`、GETストリーム、および
  `with_stateful_mode`を使用します。このサーバーはセッションヘッダーを送信しません。代わりに
  `with_legacy_session_mode(false)` (を使用します。これは `with_stateful_mode`) から名前が変更され、
  `with_stateless_protocol_metadata_required(true)`.
- **サーバーの状態.** ハンドラーの状態は、かつてはセッションごとに保持されていました。HTTPでは、rmcpは
  リクエストごとに新しいハンドラーを作成するようになったため、バスケットストアはその外部に
  置かれます。
- **ツールの結果.** `call_tool` は以前、 `CallToolResult`を返していました。現在は
  MRTRに対応した結果を返し、 `CallToolResponse`; `.into()` を変換します
  `CallToolResult`.
- **バージョンポリシー.** バージョンは以前は暗黙的でした。現在は
  `supported_protocol_versions()` と `get_info().with_protocol_version(...)`
  が2026-07-28を指定します。クライアントは `Discover`を使用し、 `Auto`ではありません。そのため、旧式のピアは
  サイレントダウングレードではなくエラーになります。

プロトコルを `Discover` 選択する方法については、 `Auto` を参照してください。
[Rust移行カード](../../../20-migrate-legacy-peer/cards/rust.md)。モードを
自分で比較するには、 `lifecycle` サンプルをピアに対して実行してください:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

次の結果を確認してください `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`。
モードは `initialize`, `discover`, `auto`、そして `auto-pinned`です。HTTP
ピアの場合は、コマンドの代わりに `http <url>` を指定してください。

出典:

- [rmcp-v3.0.0リリースノート](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  および [RMCP 3.0移行ガイド](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1リリース](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  およびその [変更履歴](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- 仕様の [変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [ライフサイクル](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  および [Streamable HTTPトランスポート](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->