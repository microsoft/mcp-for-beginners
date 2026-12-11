# C# のタスク# (.NET)

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このバリアントでは公式の
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
パッケージを使い、拡張機能を手書きしません。まず
[レッスンの概要](../../README.md) を [Python ソリューション](../python/README.md)
はラボ全体です。こちらはより小さな例です。オプトイン、タスク
ハンドル、ポーリング、キャンセル、各タスクを作成した呼び出し元に
紐付ける方法を示します。

## 前提条件

| ツールまたはパッケージ | バージョン |
| --- | --- |
| .NET SDK | 10.0.404 (ターゲット `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks は拡張機能なので、独立したパッケージとして提供されます。コア
`ModelContextProtocol` パッケージには含まれていません。

## ファイル

| ファイル | 内容 |
| --- | --- |
| `TasksReport.csproj` | プロジェクトとパッケージの固定バージョン。 |
| `ReportTools.cs` | 時間のかかる `generate_report` タスクを知らないツール。 |
| `OwnedTaskStore.cs` | 各タスクを作成した呼び出し元に紐付ける `IMcpTaskStore` ラッパー。 |
| `Program.cs` | stdio サーバー。 `AddReportServer` ツールを登録して呼び出します `WithTasks(store)`. |
| `SelfTest.cs` | 実際の SDK に対する 5 つの受け入れチェックを、次のコマンドで実行します `--self-test`. |

## セルフテストを実行

このディレクトリで:

```powershell
dotnet run -- --self-test
```

終了コードは `0` すべてのチェックに合格した場合に限り 0 になります。次の出力が期待されます。タスク ID は
実行ごとに異なります。

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

最初の 4 つのチェックでは、Alice と Bob という 2 人の呼び出し元をメモリ内ストリームで接続します。
各呼び出し元には独自のサーバーインスタンスが割り当てられますが、両者は 1 つのタスクストアを共有します。これは、1 つのデプロイメントを利用する、別々にサインインした 2 人のユーザーのようなものです。最後のチェックでは、この
プログラムを子プロセス内で stdio サーバーとして起動します。
このプログラムを子プロセス内で stdio サーバーとして起動します。

すべてのクライアントは `McpClientOptions.ProtocolVersion` に固定します `2026-07-28`ため、古いリビジョンしか話せないサーバーでは実行に失敗します。古いバージョンにはフォールバック
しません。
古いバージョンにはフォールバックしません。

## サーバーを実行

を指定しない場合、 `--self-test`このプログラムは stdio MCP サーバーとして動作します。MCP ホストを
接続先に指定します:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

ログは stderr に出力されます。stdout は JSON-RPC メッセージに使われるためです。

## 仕組み

サーバーは一度だけオプトインします:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` 拡張機能を `io.modelcontextprotocol/tasks` アドバタイズし、
を提供し、 `tasks/get`, `tasks/update`および `tasks/cancel`デフォルトでは、すべてのツールが
タスクとして実行できます。リクエストがオプトインした場合にのみ、呼び出しはタスクになります:

- `CallToolAsync` オプトインしないため、結果はインラインで返され、
  `resultType: "complete"`.
- `CallToolAsTaskAsync` リクエストに拡張機能を追加します。サーバーは
  を `CreateTaskResult` を含む `resultType: "task"`、タスク ID、およびポーリング
  間隔を返し、その後ツールをバックグラウンドで実行します。
- `GetTaskAsync(taskId)` を返し `working` タスクが
  `completed`, `failed`に達するまで、または `cancelled`になるまで。 `PollIntervalMs` 各呼び出しの間に待機します。
- `CancelTaskAsync(taskId)` タスクを停止したいことだけを示します。
  ポーリングを続けて最終ステータスを確認します。すでに完了したタスクは、その
  ステータスを保持します。

## 呼び出し元にタスクを紐付ける

`InMemoryMcpTaskStore` はタスクを作成したユーザーを追跡しません。単独では、任意の
タスク ID を知ったクライアントが、そのタスクを読み取ったりキャンセルしたりできます。 `OwnedTaskStore`
共有ストアを呼び出し元ごとに一度ラップします:

- `CreateTaskAsync` 呼び出し元を所有者として記録します。
- `GetTaskAsync` 返すのは `null` で、別の呼び出し元のタスクの場合、SDK は
  で応答し `-32602 Unknown task`ます。これは ID が見つからない場合と同じエラーなので、
  他の呼び出し元のタスク ID を探ることはできません。
- `SetCancelledAsync` および `ResolveInputRequestsAsync` 同じエラーをスローします
  別の呼び出し元のタスクに対して。

キャンセル拒否時には <strong>スローする必要があります</strong>. SDK 2.4.1 では、 `tasks/cancel` ハンドラーは
の `bool` が返す `SetCancelledAsync` を無視します。その後
同じサーバーインスタンス上で実行中の作業であればキャンセルし、常に
を確認応答します。 `different caller denied` チェックは、ストアが
呼び出し元を無視するか、スローせずに `false` を返すと失敗します。

## 制限事項

- **インメモリストア.** 再起動するとタスクは失われます。
  [Python ソリューション](../python/README.md) は永続的な SQLite ストアを示しており、
  新しいプロセスからタスクを再開します。
- **呼び出し元の ID は固定文字列です.** stdio ではローカルユーザーが 1 人だけなので、
  サーバーは `local:stdio`を使用します。HTTP では、呼び出し元を
  認証済みプリンシパルから導出します。この HTTP バインディングは <strong>未検証</strong>: このサンプルでは
  実装もテストもしていません。
- **両方のパッケージをまとめてアップグレード.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 は正確に `ModelContextProtocol` 2.4.1 (`[2.4.1]`)に依存するため、
  両方を同じバージョンに固定します。アップグレード前に
  [リリースノート](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  を確認してください。
- **クライアントを先にアップグレード.** 2.4.1 以降では、Tasks の結果には常に
  `ttlMs`が含まれ、無期限の有効期間は `"ttlMs": null`として送信されます。Tasks クライアントは
  その値を読み取れません `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  このサーバーは `DefaultTimeToLive` を 15 分に設定するため、数値を送信します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->