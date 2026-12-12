# Rust初のサーバー

このレッスンの対象は [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このサンプルでは公式Rust SDKを使用します `rmcp` 3.12.1.

加算ツールを公開するローカルRustサーバーを実行します。

## 学べること

stdio経由でサーバーを起動し、そのツールを調べます。

## 前提条件

Rust 1.100.1を使用し、 (edition 2024)については [rustup](https://rustup.rs/)を参照してください。Inspector
のコマンドには [Node.js](https://nodejs.org/).
も必要です。以下のコマンドはこのディレクトリで実行してください。
次のレッスンを確認してください： [first-server lesson](../../README.md).

## -1- 依存関係をインストールしてプロジェクトをビルドする

```bash
cargo build --locked
```

## -2- サンプルを実行する

```bash
cargo run --locked
```

サーバーはstdioトランスポートを使用し、stdinでクライアントを待ちます。Cargoはビルド情報を
出力することがあります。停止するには `Ctrl+C` を押してください。

## -3- サンプルをテストする

算術演算、公式SDKクライアント、生のプロトコルの各テストを実行します：

```bash
cargo test --locked
```

クライアントは `server/discover`を使用し、各
リクエストの `_meta`。初期化ハンドシェイクは不要です。テストではさらに
`resultType`も確認し、ツール一覧のキャッシュヒントと、サポート対象外のプロトコルバージョンが拒否されることも検証します。

### MCP Inspector 2.18.0を準備する

以下のコマンドでは、
[公式Inspector 2.18.0のソースからビルドしたCLI](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
を使用します。一致するnpmパッケージがレジストリで入手できない場合は、ソースからビルドしてください。
別のツール用ディレクトリで、次を実行します：

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

PowerShellでは、 [ソースからのビルドガイド](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
に従ってから、 `$env:INSPECTOR_CLI = $inspector`を設定してください。 `$env:INSPECTOR_CLI` の代わりに
を使用し、以下の各行末の `"$INSPECTOR_CLI"` を `\` に置き換えてください。
Inspectorのコマンドを実行する前に、Rustサンプルのディレクトリに戻ってください。
Inspectorはサーバーの環境変数をフィルタリングします。Rustをセッション内だけで
インストールした場合は、 `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`と
`CARGO_TARGET_DIR` を明示的に渡します。複数の `-e KEY=VALUE` オプションを繰り返し指定してから、 `--`.

Inspectorはサーバーの独自インスタンスを起動するため、
手順2で起動したサーバーを実行し続ける必要はありません。

ツールを一覧表示するには、次を実行します：

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

次の `add` ツールと、その `a` および `b` 数値パラメーターが表示されます。

ツールを呼び出すには、次を実行します：

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

返されたツールの内容には `3` が含まれ、ツールエラーがないことが示されます。

Inspectorに表示されるのはツールの内容であり、ワイヤー上の完全なエンベロープではありません。生の
プロトコルテストでは別途、 `resultType: "complete"`を検証します。
`--protocol-era modern` オプションは、検出ベースのプロトコルを選択します。

## 学んだこと

stdio経由で型付きの計算ツールを公開し、
自己完結型のMCPリクエストで検出します。

## トラブルシューティング

Inspectorがサーバーを起動できない場合は、RustとCargoがインストールされていること、
およびこのディレクトリで `cargo build --locked` が正常に動作することを確認してください。

## 理解度チェック

Inspectorを使うために、手順2で起動したサーバーを実行し続ける必要がありますか？いいえ。ここに示す
Inspectorのコマンドが独自にサーバーを起動します。

## まとめ

Inspectorはサーバーを起動し、stdio経由でその加算ツールを呼び出します。

## 次のステップ

次に進み、 [最初のクライアントを作成する](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->