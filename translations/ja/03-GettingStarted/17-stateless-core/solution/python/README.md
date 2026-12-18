# Pythonでステートレスなコア

このレッスンでは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

サービス検出、呼び出しごとのメタデータ、明示的なハンドル、レプリカ間の
認可について学びます。 [レッスンとローカル専用のIDに関する警告を読んでください](../../README.md)
HTTPモードを実行する前に。

## 前提条件とセットアップ

Python 3.13.17を使用してください。このディレクトリで仮想環境を作成して有効化し、
その後、次の正確なバージョンをインストールします。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSでは/Linuxでは、次のコマンドで有効化します `source .venv/bin/activate` を代わりに使用します。
固定バージョンはMCP SDK 2.3.0、Uvicorn 0.54.0、httpx2 2.17.0です。
SDKのサポート下限は2.0.0で、リポジトリの対象バージョンは2.3.0です。

## 実行すると

```powershell
python -W error client.py
```

次の検出が行われ、 `2026-07-28`意図的にサポート対象外とした
バージョン (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`が拒否されることを確認してください。また、
`Documents: guide`。STDIOでの両方の呼び出しではレプリカが報告されます `stdio`.

HTTPの場合は、このサーバーを起動したままにしてください。

```powershell
python -W error server.py --http
```

同じ環境を使い、別のターミナルで実行します。

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

作成時と継続時で異なるレプリカが使われること、および `Documents: guide`.
Ctrl+Cでサーバーを停止します。

ゲートウェイは、サブスクリプションの応答確認も含め、応答チャンクをすぐに転送します。
読み取りタイムアウトがないのは `subscriptions/listen` だけで、通常の
呼び出しでは上流側のタイムアウトが5秒に設定されています。下流のストリームが終了すると、上流の応答を
閉じます。変更イベントと再リスニングについては、 [レッスン3.19](../../../19-subscriptions/README.md)
を参照してください。この教材のカタログは変更されません。
明示的に指定したサーバーバージョンにより、推奨される応答IDメタデータが提供されます。
そのIDが、学習用の認証情報に取って代わることはありません。

## 確認

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

5つのテストがすべて成功し、2つのツールが一覧表示されることを確認してください。テストではそれぞれ独自のサーバーを起動して停止します。
APIの出典と証拠の限界については、 [レッスン](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->