# Pythonでのタスク

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

オプトインして `io.modelcontextprotocol/tasks` 拡張機能を有効にし、タスクハンドルを保存して、
再起動し、同じハンドルをポーリングして結果を取得します。まず
[レッスンの概要](../../README.md) を読んでください。

## 前提条件とセットアップ

Python 3.13.17を使用します。このディレクトリで：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSでは/Linuxでは、次のコマンドで有効化します `source .venv/bin/activate` 代わりに。
固定するのはMCP SDK 2.3.0のみです。SQLiteはPythonに含まれています。

## ファイル

| ファイル | 内容 |
| --- | --- |
| `server.py` | レポートサーバー。 `TasksExtension` Tasksのワイヤー契約を提供し、タスクをSQLiteに保存します。 |
| `client.py` | Tasksのモデル、 `TaskClient`, `TasksClientExtension`、およびタスクの途中で再起動するstdioデモ。 |
| `wire_trace.py` | 2つのデモ呼び出し元を使ってインメモリのStreamable HTTP経由でサーバーを実行し、ワイヤーを記録します。 |
| `fixtures/wire-trace-2026-07-28.json` | コミット済みのワイヤートレース。 |
| `test_tasks.py` | 21件のテストがあり、それぞれが [レッスン](../../README.md#verify-the-behavior). |

## 実行

```powershell
python -W error client.py
```

クライアントは `server.py` stdio経由で3回起動します。各サーバープロセスは
1つのSQLiteファイルを共有するため、3番目のプロセスは2番目のプロセスが作成したタスクを再開できます。
クライアントはJSONレポートを出力します。これを
[期待される出力](../../README.md#run-the-lab).

クライアントは終了時に状態ディレクトリを削除します。保持するには (`.task-state`) と
`tasks.db` を `handle.json` 確認できるようにするには、次を実行します
`python -W error client.py --keep-state`.

## ワイヤートレースを確認する

```powershell
python -W error wire_trace.py --check
```

次で始まり `Checked 8 exchanges` で終わる行を想定してください
`every request sent 2026-07-28.` このチェックでは、すべての
`tasks/*` リクエストがタスクIDを `Mcp-Name` ヘッダーに含めていたことも確認します。

フィクスチャにはSDK独自のクライアント名とバージョンが記録されています。SDKをアップグレードしたら
次のコマンドで再生成し、 `python -W error wire_trace.py` 差分を
コミットする前に確認してください。

## 検証

```powershell
python -W error -m unittest -v test_tasks
```

21件のテストが成功することを想定してください。ほとんどのテストは偽のクロックを使ってインメモリのStreamable HTTPサーバーに対して実行されるため、
スリープもポートでの待ち受けもありません。
再起動テストでは1つ目のサーバーとクライアントを閉じてから、同じSQLiteファイルを使って新しいサーバーとクライアントを起動します。
ドキュメント記載のクライアントテストでは `client.py` サブプロセス
として実行します。

同じテストをpytestで実行することもできます：

```powershell
python -m pytest -q -p no:cacheprovider
```

次を想定してください `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->