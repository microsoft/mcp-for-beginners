# スキーマを使ってPythonツールを登録する

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ツールの引数を記述して検証する、低レベルのPythonサーバーを実行します。
スキーマは、想定される引数名と型を記述します。

## 学べること

スキーマを使ってツールを登録し、MCPクライアントから呼び出します。

## 前提条件

CPythonを使用し **3.13.17** 、 **mcp==2.3.0**.

## セットアップと実行

このディレクトリから実行します：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

macOSまたはLinuxでは、次のコマンドで有効化します `source .venv/bin/activate`.
クライアントは低レベルのstdioサーバーを起動し、次を呼び出します `add(5, 3)`.
出力には `add` ツールが列挙され、結果の内容には `8.0`.

## 学んだこと

`tools/schema.py` は、Pythonのデータ
検証ライブラリであるPydanticを使って入力モデルを定義し、
`tools/add.py` スキーマをハンドラーと組み合わせます。サーバーは
完全な `model_json_schema()` を公開するため、情報が失われるスキーマを手作業で再構築する必要はありません。
SDKの `on_*` ハンドラーを登録し、無効な入力に対してツールエラーを返します。

実行する [共通のPythonテスト](../../../tests/python/README.md) を
リポジトリのルートから実行します。テストでは、検出、正しい呼び出しと無効な呼び出し、リストの
安定性、およびこのディレクトリ外でのクライアント実行を検証します。

ソースのパターン： [公式の低レベルサーバーガイド](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## トラブルシューティング

Pythonで `mcp` または `pydantic`仮想環境を有効化して、
を再実行し `python -m pip install -r requirements.txt` このディレクトリから実行してください。

## 理解度を確認する

入力スキーマ全体を用意するのはなぜですか？クライアントにツールが受け付ける引数を伝え、
検証を可能にするためです。

## まとめ

サーバーはスキーマに照らしてツールの引数を検証し、各呼び出しを処理します。

## 次のステップ

次のレッスンに戻る： [サーバーの応用レッスン](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->