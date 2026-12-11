# 📘 課題の解答：平方根ツールで Calculator MCP サーバーを拡張する

このレッスンは [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

まず [Foundry Toolkit の演習](../README.md) を完了してください。以下の Python
コードは計算機サーバーを拡張するものですが、アプリケーションとして完成させるには
起動ブロックを追加する必要があります。

## 学習内容

平方根ツールを登録し、負の入力を処理します。

## 前提条件

Python 3.13.17 と、
[Python の計算機のセットアップ](../../samples/python/README.md).

## 概要
この課題では、数値の平方根を計算する新しいツールを追加して、計算機 MCP サーバーを拡張しました。この追加により、AI エージェントは自然言語のプロンプトを使って、「16の平方根は？」や「√49を計算して」のような、より高度な数学的な問い合わせに対応できるようになります。

## 🛠️ 平方根ツールの実装
この機能を追加するには、server.py ファイルで新しいツール関数を定義します。実装例は次のとおりです。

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

この例を stdio サーバーとして実行するには、コードを次の名前で保存し、 `server.py` を追加します。

```python
if __name__ == "__main__":
    server.run()
```

を使って [Python の計算機のセットアップ](../../samples/python/README.md) し、
仮想環境を作成して、バージョンを固定した SDK をインストールします。 `python server.py` から起動してください。
ファイルがあるディレクトリから起動してください。このプログラムは標準
入力で MCP クライアントからの接続を待ち受けます。Web ページは開きません。

## 🔍 仕組み

- **モジュールを `math` インポートする**: 基本的な算術演算を超える数学演算を行うために、Python には組み込みの `math` モジュールがあります。このモジュールには、さまざまな数学関数や定数が含まれています。これを `import math`でインポートすると、次のような関数を利用できます。 `math.sqrt()`数値の平方根を計算する
- <strong>関数の定義</strong>: デコレーターは、 `@server.tool()` 関数を `sqrt` AI エージェントが利用できるツールとして登録します。
- <strong>入力パラメーター</strong>: この関数は、単一の引数 `a` を型 `float`.
- <strong>エラー処理</strong>: が `a` 負の値の場合、関数は `ToolError`
  を呼び出さずに `math.sqrt()` を発生させます。サポートされていない値を渡した場合にどうなるか、クライアントで
  ツールの結果を確認してください。
- <strong>戻り値</strong>: 入力が0以上の場合、関数は `a` の平方根を Python 組み込みの `math.sqrt()` メソッドを使って返します。

## 🔄 サーバーの再起動
新しい `sqrt` ツールを追加した後は、エージェントが新機能を認識して利用できるように、MCP サーバーを再起動することが重要です。

## 💬 新しいツールをテストするためのプロンプト例
平方根機能をテストするには、次のような自然言語のプロンプトを使えます。

- 「25の平方根は？」
- 「81の平方根を計算して。」
- 「0の平方根を求めて。」
- 「2.25の平方根は？」

エージェントが `sqrt`を呼び出す場合があります。ツール呼び出しの詳細を確認してください。
たとえば、 `sqrt(25)` は `5.0`を返します。負の値を入力すると `ToolError`.

## トラブルシューティング

クライアントに `sqrt`が表示されない場合は、変更を保存した後にサーバーを再起動してください。
また、クライアントが更新後の `server.py`.

## 理解度チェック

が負の数を `sqrt` 受け取るとどうなりますか？数値を返す代わりに、 `ToolError`
を発生させます。

## ✅ まとめ
この課題を完了すると、次のことができるようになります。

- 新しい `sqrt` ツールで計算機 MCP サーバーを拡張しました。
- 自然言語のプロンプトを使って、AI エージェントが平方根の計算に対応できるようにしました。
- 新しいツールの追加とサーバーの再起動を行い、機能を追加する方法を練習しました。

べき乗や対数関数など、さらに数学ツールを追加してエージェントの機能を高めてみましょう!

## 次のステップ

戻って、 [Foundry Toolkit のレッスンを確認してください。](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->