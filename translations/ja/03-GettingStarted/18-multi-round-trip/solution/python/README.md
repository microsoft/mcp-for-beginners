# Pythonでの複数往復入力

このレッスンで扱うのは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

結果を返し `input_required`、状態を保護し、ユーザーの判断を得て、
状態を正確にエコーして再試行する方法を学びます。また、
[レッスンの識別性と再生の境界を確認してください](../../README.md#protect-continuation-state).

## 前提条件とセットアップ

Python 3.13.17を使用します。このディレクトリで：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSでは/Linuxでは `source .venv/bin/activate` の代わりにこちらを使って有効化してください。
MCP SDK 2.3.0、Uvicorn 0.54.0、httpx2 2.17.0に固定しています。
SDKのサポート下限は2.0.0です。このサンプルでは、リポジトリのより新しいターゲットを使用しています。

## 実行

```powershell
python -W error client.py
```

次のように表示されることを確認します `input_required: original request has ended`。 `brief` プロンプトが表示されたら
と入力し、続いて `complete: brief note about MCP`と表示されることを確認します。 `decline`
または `cancel`を使って繰り返し、メモが表示されないことを確認します。クライアントが同意を自動的に送信することはありません。

HTTPの場合は、このサーバーを起動したままにします：

```powershell
python -W error server.py --http
```

同じ環境を使って、別のターミナルで：

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

操作は同じです。Ctrl+Cでサーバーを停止します。

## URLモードの演習を実行する

`url_server.py` 公開します `demo_forecast`。これは、
専用のループバックページで架空のAPIキーを収集します。 `url_client.py` には正確なURLが表示され、
ブラウザーを開く前に確認を求め、URL自体を取得することはなく、結果が得られるまで元の呼び出しを再試行します。
まず
[レッスンの手順](../../README.md#ask-in-the-browser-without-exposing-credentials)
を読んでください。

```powershell
python -W error url_client.py
```

入力して `open`、ページに `local-process`としてサインインし、
`demo-key-12345`などのキーを入力してから、ターミナルでEnterキーを押します。次のように表示されることを確認します
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
代わりに `decline` と入力すると、
`error: decline: the demo service isn't connected, so no forecast was fetched`.
追加して `--no-browser` ブラウザーを開かずにURLを表示します。

HTTPの場合は、 `python -W error url_server.py --http` を起動したままにしてから、次を実行します：

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

ページに `local-alice`としてサインインします。これはクライアントが送信するIDです。

どちらのクライアントも、 `resultType` 認識できないものを
完了として扱わずに拒否します。詳しくは
[操作する前にresultTypeを確認する](../../README.md#check-resulttype-before-you-act).

## 検証する

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

プロトコルテストが5件すべて成功し、 `Ran 27 tests` が `OK` URLモードの
テストと `resultType` テスト、そして `preview_note` ツールを使用することを確認します。テストでは
それぞれ独自のサーバーを起動・停止し、テストを開始する前にHTTPサーバーの応答を待ちます。
Inspectorではディスカバリーを確認し、SDKクライアントのテストでは往復全体を検証します。
詳しくは [APIのソースとエビデンス](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->