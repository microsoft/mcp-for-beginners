# Rustのステートレスなコア

> このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ディスカバリー、呼び出しごとのメタデータ、明示的なハンドル、レプリカ間の
公式Rust SDKによる認可 (`rmcp`)を扱います。HTTP
[レッスンとローカル限定のIDに関する警告](../../README.md) を読んでから
モードを実行してください。この移植版は、Python、
TypeScript、Cの# 各ソリューションと同じツール、通信動作、テストを備えています。

## 前提条件とセットアップ

Rust 1.100.1 (edition 2024、 `rust-version = "1.100"`)を使用します。クレートでは
`rmcp = "=3.12.1"`; `Cargo.lock` がコミットされているため、常に `--locked`を指定してください。この
ディレクトリで実行します。

```powershell
cargo build --locked
```

クライアントを実行する前にビルドしてください。クライアントは隣にある `server` バイナリを
同じ `target` フォルダーから起動します。Python 3.13.17と `mcp==2.3.0` が必要なのは
共有プロトコルテストの [検証](#verify).

## 実行

```powershell
cargo run --locked --quiet --bin client
```

期待される出力：

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTPの場合は、このサーバーを起動したままにします。サーバーは
`{"url":"http://127.0.0.1:8017/mcp"}`を表示します。 `--port 0` を指定すると、ポートが自動的に割り当てられます。

```powershell
cargo run --locked --quiet --bin server -- --http
```

別のターミナルで実行します：

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

同じ行が表示されるはずですが、 `Created on A; continued on B` (順序は
逆になることがあります)。Ctrl+Cでサーバーを停止します。

## 検証

このフォルダーで、 `cargo build --locked`の後にこれらを実行します。macOSまたはLinuxでは、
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

次の結果になるはずです： `4 passed` (ユニット) および `2 passed` (`tests/wire.rs`) Cargoによるテスト5件、
成功したプロトコルテスト5件、成功したトランスクリプトテスト1件、 (ワイヤーステップ9件)、および
一覧に表示されたツール2件です。 `tools/call` 結果には `basket_id` と
`"replica": "stdio"`.

Pythonハーネスの接続先は、 `cargo run`ではなく、ビルド済みのバイナリにしてください。各ハーネスは
返信ごとに15秒待機し、コールド `cargo run` コンパイルも
その待ち時間に含まれます。

## ここでrmcpが行うこと、行わないこと

rmcp 3.12.1では、このサンプルに追加コードを加えなくても、次の機能が利用できます：

- `server/discover` およびリクエストごとの `_meta` 検証。未対応のバージョンは
  を返し、メタデータが不足している場合は `-32022`を返します。 `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`キャッシュヒントのフィールド、および `Mcp-Method`/`Mcp-Name`
  ヘッダー検証 (`-32020`).
- クライアントのライフサイクル、リクエストごとのメタデータ、
  `RunningService::call_tool`内のMRTRラウンド、および標準HTTPヘッダー。
- ループバック `Host` と `Origin` の検証を行います。HTTPを使用する場合に限り、 `localhost` と `127.0.0.1` オリジンが
  受け入れられます。

このサンプルで実装しているもの：

- **ツールの順序.** `ToolRouter::list_all()` ツールを名前順に並べ替えます
  (`handler/server/router/tool.rs`)。そのため、 `list_tools` の前に配置されるよう、手動で記述しています
  `create_basket` より前 `add_document`。また、 `ttlMs: 0` と
  `cacheScope: "private"`.
- **意図的な `1900-01-01` プローブ.** STDIOでは、クライアントは1つのリクエストに限り、
  `_meta` を `PeerRequestOptions::with_meta`で上書きします。HTTPでは、
  生のPOSTを送信します。SDKのトランスポートは `Mcp-Method` のみを追加します
  2026-07-28以降 (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **ID、レプリカ、ゲートウェイ.** axumミドルウェアは
  学習用トークンを強制し、ループバックのOriginのみを受け入れます。rmcpはHTTPリクエストを
  `Parts` リクエストコンテキストに格納します。これを通じてハンドラーが呼び出し元を読み取ります。
  2つのレプリカとラウンドロビンゲートウェイは、rmcpではなくaxumで実装されています。
- **ハンドル.** ストア、24バイトのランダムハンドル、5分間の有効期限、および
  バスケット数の上限100件は `Store`にあり、 `Arc`.

このサンプルはリソースを公開しないため、リソースが存在しない場合に `resources/read`
を返すかどうかは確認しません。また、MRTRの `-32602` 結果、
`input_required` 、 `subscriptions/listen`、Tasks拡張も検証していません。rmcpには
これらすべての型がありますが、このレッスンでは検証しません。

### Windows GNUツールチェーンに関する注意事項

検証には `x86_64-pc-windows-gnu`を使用しました。MSVCツールチェーンでは
Visual Studio Build Toolsが必要だからです。GNUツールチェーンを使う場合：

- この `windows-link` 依存関係には `dlltool`が必要で、これにはアセンブラーが必要です
  (`as.exe`) が、Rust GNUツールチェーンには含まれていません。ツールチェーンの
  `dlltool` は `as` からではなく、自身のフォルダーから実行されます。そのため、MinGW-w64の `PATH`binutils
  とそのDLLを `as.exe` (同じ場所にコピーし、) に配置してください。再度
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`実行したとき、
  だけを `as.exe` に置いた `PATH` ケースでは、次のエラーが発生しました： `CreateProcess`.
- MinGWは `dlltool` 260文字を超えるパスで失敗します。ビルド時に
  というエラーが表示されたら、 `Can't open def file`短い `CARGO_TARGET_DIR`を設定してください。たとえば
  `C:\t`です。すると、バイナリは `target\debug`.

これらの手順はWindows GNUツールチェーンにのみ適用されます。このサンプルではLinux、macOS、MSVCでの
ビルドは実行していません。

## 移行に伴う変更点

ここでは、2025-11-25頃のrmcp 2.xサーバーおよびクライアントから、この
2026-07-28版サンプルへの変更点を示します。rmcp 3.0.0は、2026-07-28に対応した最初のリリースです。

- **クライアントの起動.** rmcp 2.xでは、 `client_config.serve(transport)` を実行し、
  `initialize`次に `notifications/initialized`を呼び出します。このクライアントは
  `serve_with_lifecycle` を呼び出し、
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  を送信して、サーバーが `server/discover` 一覧に載せている優先バージョンのうち、最初のものを選択します。
  サーバーが一覧に載せています。
- **ハンドシェイク.** 2025-11-25のセッションでは、バージョンを1回ネゴシエートします。2026-07-28には
  ハンドシェイクがありません。このサーバーが一覧に載せるのは2026-07-28のみなので、rmcpは従来の
  `initialize` を `-32022`.
- **リクエストメタデータ.** 2025-11-25では、セッションにバージョンと
  ケイパビリティが含まれます。現在はすべてのリクエストに `_meta` プロトコルバージョン、
  クライアント情報、クライアントケイパビリティが含まれます。サーバーは未対応の
  バージョン (`-32022`) または不足しているフィールドを拒否します。 (`-32602`).
- **HTTP.** 2025-11-25のサーバーでは `Mcp-Session-Id`、GETストリーム、および
  `with_stateful_mode`を使用します。このサーバーはセッションヘッダーを送信しません。代わりに
  `with_legacy_session_mode(false)` (を `with_stateful_mode`) から改名したものと
  `with_stateless_protocol_metadata_required(true)`.
- **サーバーの状態.** ハンドラーの状態は、以前はセッション単位で保持されていました。HTTPではrmcpが
  リクエストごとに新しいハンドラーを作成するようになったため、バスケットストアは
  の外部に置かれます。
- **ツールの結果.** `call_tool` は以前、 `CallToolResult`を返していました。現在は
  MRTRに対応した `CallToolResponse`; `.into()` を返し、
  `CallToolResult`.
- **バージョンポリシー.** バージョンは以前、暗黙的でした。現在は
  `supported_protocol_versions()` と `get_info().with_protocol_version(...)`
  で2026-07-28を指定します。クライアントは `Discover`ではなく `Auto`を使用するため、旧式のピアは
  暗黙的なダウングレードではなく、エラーになります。

プロトコルの選択方法と `Discover` の選択方法については、 `Auto` を参照してください：
[Rust移行カード](../../../20-migrate-legacy-peer/cards/rust.md)。各モードを
自分で比較するには、次の `lifecycle` 例をピアに対して実行してください：

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

次の出力になるはずです： `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`。
モードは `initialize`, `discover`, `auto`と `auto-pinned`です。HTTP
ピアの場合は、コマンドの代わりに `http <url>` を指定してください。

出典：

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