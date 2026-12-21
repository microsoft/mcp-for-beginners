# 📘 課題の解答：平方根ツールを追加してCalculator MCPサーバーを拡張する

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

まず [Foundry Toolkitの演習](../README.md) を完了してください。以下のPython
コード断片は電卓サーバーを拡張するものですが、アプリケーションとして完成させるには
起動ブロックを追加する必要があります。

## 学習内容

平方根ツールを登録し、負の入力を処理する方法。

## 前提条件

Python 3.13.17と、以下で説明されている環境を使用してください：
[Python電卓のセットアップ](../../samples/python/README.md).

## 概要
この課題では、数値の平方根を計算する新しいツールを追加して、電卓MCPサーバーを拡張しました。この追加により、AIエージェントは「16の平方根は？」や「√49を計算して」といった自然言語のプロンプトを使って、より高度な数学の質問に対応できるようになります。

## 🛠️ 平方根ツールの実装
この機能を追加するために、server.pyファイルに新しいツール関数を定義しました。実装例は次のとおりです：

```python
"""
Sample MCP Calculator Server implementation in Python.

This module demonstrates how to create a simple MCP server with calculator tools
that can perform basic arithmetic operations (add, subtract, multiply, divide).
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
import math

server = MCPServer("calculator")

@server.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a + b

@server.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a and return the result."""
    return a - b

@server.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together and return the result."""
    return a * b

@server.tool()
def divide(a: float, b: float) -> float:
    """
    Divide a by b and return the result.

    Raises:
        ToolError: If b is zero
    """
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b

@server.tool()
def sqrt(a: float) -> float:
    """
    Return the square root of a.

    Raises:
        ToolError: If a is negative.
    """
    if a < 0:
        raise ToolError("Cannot compute the square root of a negative number.")
    return math.sqrt(a)
```

この例をstdioサーバーとして実行するには、コードを次の名前で保存し、 `server.py` 次を追加します：

```python
if __name__ == "__main__":
    server.run()
```

を使用して [Python電卓のセットアップ](../../samples/python/README.md) し、
仮想環境を作成して、バージョンを固定したSDKをインストールします。 `python server.py` から起動してください。
ファイルが含まれるディレクトリで実行してください。標準
入力でMCPクライアントからの接続を待ち受けます。ウェブページは開きません。

## 🔍 仕組み

- **をインポート `math` モジュール**: 基本的な算術演算を超える数学演算を行うために、Pythonには組み込みの `math` モジュールが用意されています。このモジュールには、さまざまな数学関数や定数が含まれています。これを使ってインポートすると `import math`、次のような関数を利用できます： `math.sqrt()`数値の平方根を計算する関数です。
- <strong>関数の定義</strong>: この `@server.tool()` デコレーターは、 `sqrt` 関数をAIエージェントが利用できるツールとして登録します。
- <strong>入力パラメーター</strong>: この関数は、引数を1つ受け取ります： `a` 型は `float`.
- <strong>エラー処理</strong>: が `a` 負の場合、この関数は、サポートされていない値を指定して `ToolError`
  を呼び出すのではなく、 `math.sqrt()` を発生させます。
  クライアントでツールの結果を確認し、エラーがどのように表示されるかを確認してください。
- <strong>戻り値</strong>: 入力が0以上の場合、この関数は `a` の平方根をPython組み込みの `math.sqrt()` メソッドを使って返します。

## 🔄 サーバーの再起動
新しい `sqrt` ツールを追加した後は、エージェントが新たに追加された機能を認識して利用できるように、MCPサーバーを再起動することが重要です。

## 💬 新しいツールを試すプロンプト例
平方根機能を試すには、次のような自然言語のプロンプトを使用できます：

- 「25の平方根は？」
- 「81の平方根を計算して。」
- 「0の平方根を求めて。」
- 「2.25の平方根は？」

エージェントは `sqrt`を呼び出すことがあります。呼び出しの詳細を確認してください。
たとえば、 `sqrt(25)` は `5.0`を返し、負の入力では `ToolError`.

## トラブルシューティング

クライアントに `sqrt`が表示されない場合は、変更を保存した後でサーバーを再起動し、
クライアントが更新済みのものを起動していることを確認してください： `server.py`.

## 理解度チェック

が負の数を受け取るとどうなりますか？ `sqrt` を発生させ、数値の結果は返しません。 `ToolError`
。

## ✅ まとめ
この課題を完了すると、次のことができるようになります：

- 電卓MCPサーバーを新しい `sqrt` ツールで拡張した。
- 自然言語のプロンプトを通じて、AIエージェントが平方根の計算に対応できるようにした。
- 新しいツールを追加し、サーバーを再起動して機能を統合する方法を実践した。

べき乗や対数関数など、さらに数学ツールを追加して、エージェントの機能を引き続き強化してみましょう!

## 次のステップ

次のページに戻ってください： [Foundry Toolkitのレッスン](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->