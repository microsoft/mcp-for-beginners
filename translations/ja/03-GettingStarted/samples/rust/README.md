# Rustの電卓サンプル

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このオプションのサンプルは [最初のサーバー](../../01-first-server/README.md)
に付属し、公式Rust SDK `rmcp` 3.12.1.

Rust 1.100.1を使用してください (edition 2024).

## 学べること

ローカルの電卓を実行し、無効な除算がどのように報告されるかを確認します。

## 前提条件

上記の「最初のサーバー」のレッスンを確認し、Rust 1.100.1を使用してください。Inspectorにはさらに
Node.jsが必要です。

以下は [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

から `03-GettingStarted/samples/rust`次のコマンドを実行します。

```bash
cargo build --locked
```

## 実行

```bash
cargo run --locked
```

サーバーは標準入力でクライアントを待ち受け、標準出力をプロトコルメッセージ用に確保します。
Stdioは、クライアントが使用する標準入力と標準出力による接続です。
クライアントは各リクエストにプロトコルのバージョンとクライアントの機能を含めるため、
そのため初期化ハンドシェイクは不要です。クライアントは `server/discover`
サーバーがサポートする機能を確認するために最初に呼び出すか、次のような通常のリクエストを送信できます。
`tools/list` を最初に送信しても、どちらも有効です。

## テスト

```bash
cargo test --locked
```

テストでは算術演算、ゼロ除算、およびサーバーを
検出し、ツールを決定的な順序で一覧表示して、すべてのツールを呼び出す公式SDKクライアントを検証します。
ゼロ除算はツールエラーであり (`isError: true`)、成功したテキスト結果ではありません。

ソースからビルドしたInspector 2.18.0 CLIを準備するには、
[最初のサーバーの手順](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
ツール呼び出しを確認するには、最新のプロトコルモードで次を実行します。

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShellでは `$env:INSPECTOR_CLI` の代わりに `"$INSPECTOR_CLI"` を使い、末尾の
を `\` バッククォートに置き換えてください。
加算結果には次の内容が含まれているはずです。 `5`.

## 学んだこと

stdio経由で複数の型付きツールを公開し、計算エラーを明示的に報告する。

## 理解度チェック

除数がゼロの場合、どうなりますか？ツールはエラー結果を返します。

## トラブルシューティング

サーバーをビルドできない場合は、RustとCargoがインストールされていること、および
このディレクトリでビルドコマンドを実行したことを確認してください。

## まとめ

ローカルサーバーは算術演算ツールを公開し、ゼロ除算を拒否します。

## 次のステップ

続けて [最初のクライアント](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->