# C# のタスク# (.NET)

このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このバリエーションでは公式の
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
パッケージを使用し、拡張機能を手書きする代わりにします。まず、
[レッスンの概要](../../README.md) を読んでください。 [Python のソリューション](../python/README.md)
がラボ全体を扱います。こちらは小規模な例です。オプトイン、タスク
ハンドル、ポーリング、キャンセル、および各タスクを作成した呼び出し元に
紐付ける方法を示します。

## 前提条件

| ツールまたはパッケージ | バージョン |
| --- | --- |
| .NET SDK | 10.0.404 (対象 `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks は拡張機能であるため、独自のパッケージとして提供されます。コアの
`ModelContextProtocol` パッケージには含まれていません。

## ファイル

| ファイル | 役割 |
| --- | --- |
| `TasksReport.csproj` | プロジェクトとそのパッケージのバージョン固定。 |
| `ReportTools.cs` | 時間のかかる `generate_report` ツール。タスクについては認識しません。 |
| `OwnedTaskStore.cs` | タスクごとに、作成した呼び出し元に紐付ける `IMcpTaskStore` ラッパー。 |
| `Program.cs` | stdio サーバー。 `AddReportServer` ツールを登録して呼び出します `WithTasks(store)`. |
| `SelfTest.cs` | 実際の SDK に対する 5 つの受け入れチェックを、次のコマンドで実行します `--self-test`. |

## セルフテストを実行する

このディレクトリで実行します:

```powershell
dotnet run -- --self-test
```

終了コードが `0` になるのは、すべてのチェックに合格した場合のみです。次の出力が期待されます。タスク ID は
実行ごとに異なります。

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

最初の 4 つのチェックでは、メモリ内ストリームを介して 2 人の呼び出し元、Alice と Bob を
接続します。それぞれの呼び出し元には独自のサーバーインスタンスが割り当てられますが、どちらも 1 つのタスクストアを共有します。
これは、1 つのデプロイ環境を利用する 2 人のサインイン済みユーザーのようなものです。最後のチェックでは、この
プログラムを子プロセス内で stdio サーバーとして起動します。

すべてのクライアントは `McpClientOptions.ProtocolVersion` に固定し `2026-07-28`ているため、古いリビジョンしか話せないサーバーでは実行に失敗します。古いバージョンへの
フォールバックはありません。
ありません。

## サーバーを実行する

なしでは `--self-test`、このプログラムは stdio MCP サーバーです。MCP ホストから接続します
接続先:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

stdout は JSON-RPC メッセージ用のため、ログは stderr に出力されます。

## 仕組み

サーバーは一度だけオプトインします:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` 拡張機能を `io.modelcontextprotocol/tasks` 公開し、
を提供し、 `tasks/get`, `tasks/update`および `tasks/cancel`を提供します。デフォルトでは、すべてのツールが
タスクとして実行できます。リクエストがオプトインした場合にのみ、呼び出しはタスクになります:

- `CallToolAsync` はオプトインしないため、結果は
  `resultType: "complete"`.
- `CallToolAsTaskAsync` をリクエストに追加します。サーバーは
  を含む `CreateTaskResult` を返します。これには `resultType: "task"`、タスク ID、ポーリング間隔が含まれ、その後ツールはバックグラウンドで実行されます。
  を返します。
- `GetTaskAsync(taskId)` タスクが `working` に達するまで、
  `completed`, `failed`または `cancelled`が返されます。呼び出しの `PollIntervalMs` 間隔を空けてください。
- `CancelTaskAsync(taskId)` はタスクを停止したいという指示にすぎません。
  最終ステータスを確認するため、ポーリングを続けてください。すでに完了したタスクは、その
  ステータスを保持します。

## タスクを呼び出し元に紐付ける

`InMemoryMcpTaskStore` はタスクを作成したユーザーを追跡しません。そのままでは、タスク ID を知った
クライアントなら誰でも、そのタスクを読み取ったりキャンセルしたりできます。 `OwnedTaskStore`
は、呼び出し元ごとに共有ストアを一度ラップします:

- `CreateTaskAsync` 呼び出し元を所有者として記録します。
- `GetTaskAsync` を返します `null` 別の呼び出し元のタスクに対しては。SDK はその後、
  を返します `-32602 Unknown task`。これは ID が見つからない場合と同じエラーなので、
  他の呼び出し元のタスク ID を探ることはできません。
- `SetCancelledAsync` および `ResolveInputRequestsAsync` 同じエラーをスローします
  別の呼び出し元のタスクに対して。

キャンセル拒否では <strong>スローする必要があります</strong>. SDK 2.4.1 では、 `tasks/cancel` ハンドラーは
の戻り値を `bool` 無視します。 `SetCancelledAsync` その後、同じサーバーインスタンス上で実行中の処理であればキャンセルし、常に
を確認応答します。
ストアが `different caller denied` 呼び出し元を無視したり、
を返したりすると、チェックは失敗します `false` スローする代わりに。

## 制限事項

- **インメモリストア.** タスクは再起動後に残りません。
  [Python のソリューション](../python/README.md) では、新しいプロセスからタスクを
  再開できる永続的な SQLite ストアを紹介しています。
- **呼び出し元 ID は固定文字列です.** stdio にはローカルユーザーが 1 人しかいないため、
  サーバーは `local:stdio`を使用します。HTTP では、認証済みプリンシパルから呼び出し元を特定してください。この HTTP バインディングは
  未検証です <strong>このサンプルでは</strong>: 実装もテストもしていません。
  このサンプルでは実装もテストもしていません。
- **両方のパッケージを一緒にアップグレードする.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 は正確に `ModelContextProtocol` 2.4.1 (`[2.4.1]`)に依存するため、
  両方を同じバージョンに固定してください。アップグレード前に
  [リリースノート](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  を確認してください。
- **先にクライアントをアップグレードする.** 2.4.1 以降では、Tasks の結果には常に
  `ttlMs`が含まれ、無期限の有効期間は `"ttlMs": null`として送信されます。Tasks クライアントは
  2.4.0 ではこの値を読み取れません `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  このサーバーは `DefaultTimeToLive` を 15 分に設定しているため、数値を送信します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->