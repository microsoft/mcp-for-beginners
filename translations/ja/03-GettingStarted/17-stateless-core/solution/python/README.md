# Pythonでのステートレスなコア

このレッスンでは、 [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ディスカバリー、呼び出しごとのメタデータ、明示的なハンドル、レプリカ間の
認可について学びます。 [レッスンとローカル専用のIDに関する警告を読んでください](../../README.md)
HTTPモードを実行する前に。

## 前提条件とセットアップ

Python 3.13.17を使用します。このディレクトリで仮想環境を作成して有効化し、
続いて、固定バージョンを指定してインストールします。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSでは/Linuxでは、次のコマンドで有効化し、 `source .venv/bin/activate` 代わりに使用します。
固定バージョンはMCP SDK 2.3.0、Uvicorn 0.54.0、httpx2 2.17.0です。
SDKのサポート下限は2.0.0で、リポジトリの対象バージョンは2.3.0です。

## 実行します

```powershell
python -W error client.py
```

次のディスカバリーが行われ、 `2026-07-28`意図的にサポート対象外にした
バージョンが拒否され、 (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`さらに
`Documents: guide`となることを確認します。どちらのSTDIO呼び出しでもレプリカが報告されます `stdio`.

HTTPの場合は、このサーバーを起動したままにします。

```powershell
python -W error server.py --http
```

同じ環境の別のターミナルで、次を実行します。

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

作成時と継続時で異なるレプリカが使われることに加え、 `Documents: guide`.
Ctrl+Cでサーバーを停止します。

ゲートウェイはサブスクリプションの
確認応答を含むレスポンスチャンクを、ただちに転送します。読み取りタイムアウトがないのは `subscriptions/listen` だけです。通常の
呼び出しでは、上流のタイムアウトは5秒のままです。下流のストリームが終了すると、上流レスポンスを
閉じます。詳しくは [レッスン3.19](../../../19-subscriptions/README.md)
を参照してください。変更イベントと再リスニングについて説明しています。この教材のカタログは変更されません。
明示的なサーバーバージョンによって、推奨されるレスポンスID
メタデータが提供されます。このIDが、教材用の認証情報に取って代わることはありません。

## 検証

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

テストが5件成功し、ツールが2つ一覧表示されることを確認します。テストはそれぞれ独自のサーバーを起動・停止します。
APIの出典と証拠の限界については、 [レッスンを参照してください](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->