# Pythonでのサブスクリプション

このレッスンは [MCP仕様2026-07-28を対象としています](https://modelcontextprotocol.io/specification/2026-07-28).

ボードの変更を監視し、イベントごとに再取得し、サーバーが
ストリームを閉じた後に復旧します。まず [レッスンの概要](../../README.md) をお読みください。

## 前提条件とセットアップ

Python 3.13.17を使用します。このディレクトリで：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linuxでは、 `source .venv/bin/activate` を代わりに使用して有効化します。
固定されている依存関係はMCP SDK 2.3.0のみです。

## 実行

```powershell
python -W error client.py
```

クライアントは `server.py` stdio経由で起動し、1つのサブスクリプションのライフサイクルを順に実行して
JSONレポートを出力します。これを
[期待される出力](../../README.md#run-the-lab).

## 検証

```powershell
python -W error -m unittest -v test_subscriptions
```

テストが14件成功することを確認します。大半はインプロセスのサーバーに直接接続します。
一方、トランスポート切断のテストでは、SDKのJSON-RPCディスパッチャーをメモリ
ストリーム上で実行し、完了結果を返さずにサーバーの出力を閉じてから、
新しい接続を開きます。次の点を確認します： `SubscriptionLost`、再度リスニングすること、変更を見逃した後の新しいスナップショット
、イベントが再生されないこと、新しいイベントが配信されること。
再試行テストでは、サーバーを `recording_relay` から
`wire_recorder.py`経由させ、最初の `add_task` 応答を破棄し、ありの場合となしの場合で再試行します。
さらに `operation_key`。ドキュメント化されたクライアントのテストでは、stdioクライアントを
サブプロセスとして実行し、 `--record`を使って記録されたトレースを確認します。

## ワイヤートレースを記録する

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

任意の言語のstdioサーバーを記録するには、レコーダーをその
コマンドの前に置きます： `python wire_recorder.py --out trace.jsonl -- <server command>`.
詳しくは、 [listenストリームとcallストリームの見分け方](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->