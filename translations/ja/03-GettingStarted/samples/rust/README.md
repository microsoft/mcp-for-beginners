# Rust電卓サンプル

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この任意のサンプルは [最初のサーバー](../../01-first-server/README.md)
に付属し、公式Rust SDKを使用します `rmcp` 3.12.1.

Rust 1.100.1を使用してください (エディション2024).

## 学べること

ローカルの電卓を実行し、無効な除算がどのように報告されるかを確認します。

## 前提条件

上記の最初のサーバーのレッスンを復習し、Rust 1.100.1を使用してください。Inspectorにはさらに
Node.jsが必要です。

以下は、電卓の部分です [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## インストール

から、 `03-GettingStarted/samples/rust`次を実行します:

```bash
cargo build --locked
```

## 実行

```bash
cargo run --locked
```

サーバーは標準入力でクライアントからの接続を待ち、標準出力をプロトコルメッセージ用に確保します。
Stdioは、クライアントが使用する標準入力と標準出力による接続です。
クライアントは各リクエストにプロトコルバージョンとクライアント機能を含めるため、
初期化のハンドシェイクは不要です。クライアントは次を呼び出して `server/discover`
まずサーバーがサポートする機能を確認することも、次のような通常のリクエストを送信することもできます
`tools/list` まず呼び出すこともできます。どちらも有効です。

## テスト

```bash
cargo test --locked
```

テストでは、算術演算、ゼロ除算、およびサーバーを検出し、ツールを決定的な順序で一覧表示して、すべてのツールを呼び出す公式SDKクライアントを
対象としています。
ゼロ除算はツールエラーであり (`isError: true`)、正常なテキスト結果ではありません。

ソースからビルドしたInspector 2.18.0 CLIを、次の
[最初のサーバーの手順](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
ツール呼び出しを調べるには、最新のプロトコルモードで次を実行します:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShellでは、 `$env:INSPECTOR_CLI` の代わりに `"$INSPECTOR_CLI"` を使用し、
末尾の `\` をバッククォートに置き換えてください。
加算の結果には `5`.

## 学んだこと

stdio経由で複数の型付きツールを公開し、計算エラーを明示的に報告します。

## 理解度を確認する

除数がゼロの場合、どうなりますか？ツールはエラー結果を返します。

## トラブルシューティング

サーバーをビルドできない場合は、RustとCargoがインストールされていること、また
このディレクトリでビルドコマンドを実行したことを確認してください。

## まとめ

ローカルサーバーは算術演算ツールを公開し、ゼロ除算を拒否します。

## 次のステップ

次に進み、 [最初のクライアントを作成しましょう。](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->