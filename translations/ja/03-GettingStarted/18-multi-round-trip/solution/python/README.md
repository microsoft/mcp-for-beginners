# Pythonでの複数往復入力

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

返し `input_required`、状態を保護し、ユーザーの判断を得て、
状態を正確にエコーして再試行します。レッスンの
[識別情報と再実行の境界](../../README.md#protect-continuation-state).

## 前提条件とセットアップ

Python 3.13.17を使用します。このディレクトリで：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSでは/Linuxでは、 `source .venv/bin/activate` で有効化してください。
MCP SDK 2.3.0、Uvicorn 0.54.0、httpx2 2.17.0に固定しています。
SDKのサポート最低バージョンは2.0.0です。このサンプルでは、リポジトリのより新しいターゲットを使用します。

## 実行

```powershell
python -W error client.py
```

次の結果を確認します： `input_required: original request has ended`。次のように入力します： `brief` の入力を求められたら、
、次に次の結果を確認します： `complete: brief note about MCP`。次は `decline`
または `cancel`を使って繰り返します。注記が表示されないことを確認してください。クライアントが同意を自動的に送信することはありません。

HTTPの場合は、このサーバーを起動したままにします：

```powershell
python -W error server.py --http
```

同じ環境の別のターミナルで：

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

やり取りは同じです。Ctrl+Cでサーバーを停止します。

## URLモードのラボを実行

`url_server.py` を公開し `demo_forecast`は架空のAPIキーを
独自のループバックページで収集します。 `url_client.py` 正確なURLを表示し、開く前に確認を求めます。また、
ブラウザーを開きますが、URL自体を取得することはなく、元の呼び出しを再試行して
結果を確認します。まず
[レッスンの解説](../../README.md#ask-in-the-browser-without-exposing-credentials)
を読んでください。

```powershell
python -W error url_client.py
```

入力します `open`を入力し、そのページに `local-process`としてサインインして、次のようなキーを入力します：
`demo-key-12345`を入力したら、ターミナルでEnterキーを押します。次の結果を確認します：
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
次を入力します `decline` の代わりに入力すると、次のように表示されます：
`error: decline: the demo service isn't connected, so no forecast was fetched`.
を追加すると、 `--no-browser` ブラウザーを開く代わりにURLを表示します。

HTTPの場合は、 `python -W error url_server.py --http` を起動したままにしてから、次を実行します：

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

ページに `local-alice`としてサインインします。これは、このクライアントが送信する識別情報です。

両方のクライアントは、認識できない `resultType` を完了扱いするのではなく、拒否します。
詳しくは
[操作する前にresultTypeを確認](../../README.md#check-resulttype-before-you-act).

## 検証

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

プロトコルテストが5件成功し、 `Ran 27 tests` が成功し、 `OK` URLモードの
と `resultType` テスト、および `preview_note` ツールが成功することを確認します。テストは独自のサーバーを起動・停止し、
テストの開始前に各HTTPサーバーから応答があるまで待機します。
Inspectorは検出を確認し、SDKクライアントのテストは一連の往復全体を検証します。
こちらを参照してください： [APIのソースと根拠](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->