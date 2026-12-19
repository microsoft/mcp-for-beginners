# Pythonでのツール設計

> このレッスンは、次を対象としています [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

モデルが選択できるツールを備えた注文デスクを構築し、クライアントが
それらを信頼する前に確認できるようにします。まず [レッスンの概要](../../README.md) を読んでください。

## 前提条件とセットアップ

Python 3.13.17を使用します。このディレクトリで:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS//Linuxでは、次のコマンドで有効化し `source .venv/bin/activate` ます。
`requirements.txt` MCP SDK 2.3.0に加え、Pydanticと、それが解決する `jsonschema`
バージョンを固定することで、生成されるスキーマと
`tool_pins.json` に含まれるハッシュが安定します。

## 実行

```powershell
python -W error demo.py
python pin_tools.py --check
```

デモは、 `server.py` と `untrusted_server.py` にプロセス内で接続し、
JSONレポートを出力します。これを [期待される出力](../../README.md#run-the-lab).
と比較してください。バージョン固定チェックは `All 4 tool definitions match their pins.` を出力し、
終了コード0で終了します。ツール定義またはツールの順序が変更されている場合は、終了コード1で終了します。

たとえばMCP Inspectorを使って注文デスクをstdio経由で実行するには、次のようにします:

```powershell
python server.py
```

ツールの名前、タイトル、説明、スキーマ、注釈を意図的に
変更した場合は、新しい定義を確認してから、 `python pin_tools.py` を書き換えるために実行します
`tool_pins.json`.

## 検証

```powershell
python -W error -m unittest -v test_tool_design
```

テストが37件成功することを確認してください。ほとんどはプロセス内サーバーに直接接続します。そのうち1件は
起動し、 `server.py` stdioサブプロセスとして2回実行して、ツール一覧が
再起動後も同じであることを確認します。ネットワークテストでは、リモートの
値を確認する間、DNSルックアップ、ループバック以外へのソケット接続、URLの取得をブロックします。 `$ref` 値。

を `pytest` インストールしている場合は、同じテストスイートを実行します:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->