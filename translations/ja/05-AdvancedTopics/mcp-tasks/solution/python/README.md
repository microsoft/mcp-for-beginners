# Pythonでのタスク

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

オプトインして `io.modelcontextprotocol/tasks` 拡張機能を使い、タスクハンドルを保存し、
再起動して、同じハンドルを結果が得られるまでポーリングします。まず
[レッスンの概要](../../README.md) を読んでください。

## 前提条件とセットアップ

Python 3.13.17を使用します。このディレクトリで次を実行します。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSでは/Linuxでは、次のコマンドで有効化します `source .venv/bin/activate` 代わりに。
固定するのはMCP SDK 2.3.0だけです。SQLiteはPythonに含まれています。

## ファイル

| ファイル | 内容 |
| --- | --- |
| `server.py` | レポートサーバー。 `TasksExtension` Tasksのワイヤーコントラクトを提供し、タスクをSQLiteに保存します。 |
| `client.py` | Tasksのモデル、 `TaskClient`, `TasksClientExtension`、およびタスクの途中で再起動するstdioデモ。 |
| `wire_trace.py` | 2つのデモ呼び出し元とともにインメモリのStreamable HTTP上でサーバーを実行し、ワイヤー通信を記録します。 |
| `fixtures/wire-trace-2026-07-28.json` | コミット済みのワイヤートレース。 |
| `test_tasks.py` | この [レッスン](../../README.md#verify-the-behavior). |

## 実行

```powershell
python -W error client.py
```

クライアントは `server.py` stdio経由で3回起動します。各サーバープロセスは
同じSQLiteファイルを共有するため、3番目のプロセスは2番目のプロセスが作成したタスクを再開できます。
クライアントはJSONレポートを出力します。これと
[期待される出力](../../README.md#run-the-lab).

クライアントは終了時に状態ディレクトリを削除します。保持するには (`.task-state`) 終了時に。保持するには
`tasks.db` および `handle.json` 内容を確認できるようにするには、次を実行します
`python -W error client.py --keep-state`.

## ワイヤートレースを確認する

```powershell
python -W error wire_trace.py --check
```

次の文字列で始まる行が表示されます `Checked 8 exchanges` 次の文字列で終わります
`every request sent 2026-07-28.` この確認では、すべての
`tasks/*` リクエストがタスクIDを次のヘッダーに含めていたことも確認します `Mcp-Name` ヘッダー。

フィクスチャにはSDK独自のクライアント名とバージョンが記録されています。SDKをアップグレードした後は
次のコマンドで再生成し `python -W error wire_trace.py` その後、
コミットする前に差分を確認してください。

## 検証

```powershell
python -W error -m unittest -v test_tasks
```

21件のテストが成功することを確認します。大半は偽のクロックを備えたインメモリのStreamable HTTPサーバーに対して実行されるため、スリープもポートのリッスンも発生しません。
偽のクロックを使うため、スリープもポートのリッスンも発生しません。
再起動テストでは、1つ目のサーバーとクライアントを閉じてから、同じSQLiteファイルを使って新しいサーバーとクライアントを起動します。
ドキュメント化されたクライアントのテストは `client.py` サブプロセスとして
実行されます。

同じテストはpytestでも実行できます。

```powershell
python -m pytest -q -p no:cacheprovider
```

次を確認します `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->