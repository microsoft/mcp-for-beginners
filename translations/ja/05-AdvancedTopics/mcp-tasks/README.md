# Tasks拡張：promiseではなくタスクを返す

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

一部のツール呼び出しは、クライアントが待つべき時間を超えて処理にかかります。Tasks
拡張を使うと、サーバーは `tools/call` の代わりにタスクハンドルを付けて
応答できます。クライアントはそのハンドルを保存して切断し、後から再度問い合わせます。
再起動後でも問い合わせできます。

タスクは、クロークの預かり札のようなものだと考えてください。コートを預け、カウンターで待つ代わりに
札を受け取ります。いったん立ち去って、札だけを持って戻り、コートの準備ができたか尋ねられます。
ただし、札があるからといってコートが自分のものだと証明されるわけではないので、係員は本人確認をします。
それでも係員は本人確認をします。

> [!IMPORTANT]
> Tasksは公式のMCP <strong>拡張機能</strong>, であり、コアプロトコルには含まれません。
> [拡張機能の概要](https://modelcontextprotocol.io/extensions/overview)
> では、次のように <strong>ベータ版</strong>, Coreへの移行中として掲載されています (2026-12-04に確認。ページには
> 段階の予定日は記載されていません)。クライアントとサーバーは、交渉で合意した場合にのみこれを使用します。
> Python SDK 2.3.0にはTasksの組み込み実装がありません。
> タスクの種類は、古い2025-11-25実験版のものだけです。このラボでは、SDKの拡張機能
> フックを使って、拡張機能のワイヤー上の契約を独自に実装します。
> サーバー側では、 `Extension` そして `MethodBinding` を使い、 `ClientExtension`
> そして `ResultClaim` をクライアント側で使います。

## 学習目標

- リクエストごとに `io.modelcontextprotocol/tasks` をオプトインし、
  サーバーがオプトインしていないクライアントにTasksを決して使わないことを確認する。
- 1つのツールから返される2種類の結果に対応する：即時の `CallToolResult` 結果
  と `CreateTaskResult` 結果。 `resultType: "task"`.
- タスクハンドルを保存し、クライアントとサーバーを再起動して、同じハンドルを使って
  で完了までポーリングする。 `tasks/get`.
- サーバーが提案する `pollIntervalMs`を守り、サーバーが提案しない場合はジッターを加えたバックオフ
  にフォールバックする。
- タスクの実行中に届く入力要求に `tasks/update`.
- で応答する。 `tasks/cancel` 最終結果とエラーを読み取り、
  を保証ではなくリクエストとして扱う。
- 別の呼び出し元にはタスクハンドルを渡さない。
- SEP-2133の一般的な拡張機能ネゴシエーション規則を、Tasksに限らずあらゆる
  拡張機能に適用する。

## 前提条件

次を完了してください： [ステートレスリクエスト](../../03-GettingStarted/17-stateless-core/README.md),
[複数回の往復があるリクエスト](../../03-GettingStarted/18-multi-round-trip/README.md),
および [高度なプロトコル機能](../mcp-protocol-features/README.md)。
複数回の往復があるリクエストのレッスンでは、 `inputRequests` と `inputResponses`について説明します。
Tasksはこれらを再利用します。

| 言語 | ランタイム | 固定するSDK | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonのソリューション](solution/python/README.md) |

クラウドリソースやモデルの認証情報は不要です。デモでは
stdioトランスポートを使用します。テストでは、Streamable HTTP経由でメモリ内のサーバーを、デモ用の2つの呼び出し元とともに実行します。
所要時間は約60～75分です。

## タスクを使う場面

MCPには「時間がかかる処理」に関する機能がいくつかあります。それぞれが答える
質問は異なります。

| 仕組み | 答える質問 | 有効期間 |
| --- | --- | --- |
| 進捗通知 | 「このリクエストはどのように進んでいますか？」 | リクエストの応答ストリームが開いている間だけ有効です。 [高度なプロトコル機能を参照してください。](../mcp-protocol-features/README.md#progress-and-cancellation). |
| サブスクリプション | 「カタログが変わったら知らせてください。」 | ストリームが `subscriptions/listen` 開いている間だけ有効です。 [サブスクリプションを参照してください。](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | 「後でもう一度問い合わせます。」 | サーバーはタスクの状態を保持するため、TTLが切れるまで切断後も状態が維持されます。 |
| 冪等性キーまたは操作キー | 「すでに実行しましたか？」 | アプリケーションが保存している限り有効です。これはMCPの機能ではなく、アプリケーション設計上の選択です。 |

冪等性キーを使うと、呼び出しを再試行しても副作用が重複して発生しません。ツールがテキストとして返すジョブ
IDは、通常の結果に含まれる単なるコンテンツです。どちらの場合も、汎用MCPクライアントは結果をポーリングできず、サーバーは
を返しません。Tasksでは、プロトコル自体が
を定義しています `resultType: "task"`。ハンドル、ポーリング方法、入力のやり取り、最終状態が定義されるため、
この拡張機能をサポートするクライアントなら、どれでもタスクを追跡できます。
拡張機能のネゴシエーション

## 拡張機能を使うものが何であっても、ネゴシエーションの規則は同じです。

バージョン管理のページ
[には、次のように書かれています。](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
：

- 拡張機能の識別子は <strong>必ず</strong> 次の `_meta` キー命名規則に従い、
  必須の接頭辞を付けなければなりません。 `tasks` のような識別子だけでは無効です。
- 一方が拡張機能をサポートし、もう一方がサポートしていない場合、サポートする側は
  次のいずれかを行わなければなりません。 <strong>必ず</strong> コアプロトコルの動作に戻るか、
  適切なエラーでリクエストを拒否します。
- 拡張機能は <strong>すべきです</strong> 想定されるフォールバック動作を文書化することを。

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) ではさらに、
ベンダー接頭辞は <strong>すべきです</strong> 逆ドメイン名にすること。たとえば
`io.modelcontextprotocol` や `com.example`などです。公式の拡張機能では
`io.modelcontextprotocol` 接頭辞を使います。

2026-07-28時点ではハンドシェイクがないため、ネゴシエーションはリクエストごとに行われます。
クライアントはリクエストの `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

で拡張機能を宣言します。サーバーは同じ識別子を `capabilities.extensions` の
内で `server/discover` 結果に通知します。その値は `{}` 「サポートあり、設定なし」を意味します。

このラボでは、フォールバックを次のように説明しています。

| クライアントがTasksを宣言せずに、次を呼び出した場合： | サーバーの動作 | 理由 |
| --- | --- | --- |
| `generate_report` | レポートを同期的に実行し、通常の完了結果を返します。 | コア動作への復帰が可能なため、サーバーは適切に縮退します。 |
| `generate_report` で `require_approval: true` | エラーを返します `-32021` で `data.requiredCapabilities.extensions`. | 実行中の承認にはタスクが必要なため、サーバーはリクエストを拒否しなければなりません。 |
| `tasks/get`, `tasks/update`、または `tasks/cancel` | エラーを返します `-32021`. | Tasks仕様では、拡張機能を宣言していないクライアントに対してこれを必須としています。 |

SDKは接頭辞の規則も適用します。 `Extension` を定義するサブクラスで、
接頭辞のない識別子を使うと `TypeError` が発生します。これはPythonが
クラスを読み込んだ時点です。

## タスクの仕組み

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

タスクは常に5つの状態のいずれかです。

| 状態 | 終端状態 | 説明 `tasks/get` に含まれる内容 |
| --- | --- | --- |
| `working` | いいえ | `pollIntervalMs` サーバーが提案した場合 |
| `input_required` | いいえ | `inputRequests`未処理のすべてのリクエストを保持する |
| `completed` | はい | `result`元のリクエストの結果。 `isError: true` |
| `failed` | はい | `error`タスクを終了させたJSON-RPCエラー |
| `cancelled` | はい | 追加情報なし |

## ラボを実行する

をセットアップして [Pythonのソリューション](solution/python/README.md)から、次のコマンドを実行します。
`solution/python`:

```powershell
python -W error client.py
```

クライアントはstdio経由で3つの別々のサーバープロセスを起動します。3つとも
同じSQLiteファイルを使います。次のような出力が表示されます。

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| 出力 | 説明 |
| --- | --- |
| `protocolVersion` | クライアントとサーバーは2026-07-28を使用しました。 |
| `withoutExtension` | オプトインせずに同じツールを呼び出すと、通常の結果が返されました。タスクは作成されませんでした。 |
| `approvalWithoutExtension` | タスクなしでは完了できない呼び出しは、次のエラーで拒否されました。 `-32021`. |
| `handle` | オプトイン後、サーバーはタスクハンドルを返しました。クライアントはそれを保存して切断しました。 |
| `input requested` | 新しいサーバープロセスと通信する新しいクライアントが、保存したハンドルをポーリングし、タスクに承認が必要なことを確認しました。 |
| `resumed` | 承認後、タスクは同じレポートテキストを返して完了しました。 |

### ワイヤートレースを読む

Streamable HTTPでの実行結果は
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
に保存されています。8つのやり取りを示しています。 `server/discover`、 `tools/call` を返す
タスク、4回の `tasks/get` ポーリング、 `tasks/update`、そして最終 `tasks/get`.
すべてのリクエストには `io.modelcontextprotocol/protocolVersion: 2026-07-28`
が含まれます `_meta`。タスクIDは `<taskId>`に置き換えられています。入力待ちになったタスクを見つけるポーリングは次のとおりです。
：

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

この抜粋では、いくつかのフィールドを省略しています。たとえば、 `createdAt`, `ttlMs`、エリシテーションの
、サーバーの `requestedSchema`などです。 `_meta`に注目してください。
`tasks/get` 結果は `resultType: "complete"`を使用しています。 `CreateTaskResult`
の `tools/call` では `"task"`.

コミット済みのトレースを確認するには、次を実行します。 `python -W error wire_trace.py --check`
から `solution/python`.

## 規則を理解する

これらの規則は、表に別途記載がない限り
[Tasks仕様](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
に基づいています。キーワードは仕様と完全に一致しています。

| 規則 | キーワード | ラボでの該当箇所 | 出典 |
| --- | --- | --- | --- |
| サーバーは `CreateTaskResult` そのリクエストで拡張機能を含めなかったクライアントに、を返す | <strong>してはならない</strong> | `intercept_tool_call` リクエストで宣言された拡張機能を最初に確認します。 | [機能ネゴシエーション][spec-negotiation] |
| サーバーは `CreateTaskResult` リクエストごとに独自の判断で返す | <strong>してもよい</strong> | `word_count` 常に即時応答します。 `generate_report` タスクを返します。 | [機能ネゴシエーション][spec-negotiation] |
| 拡張機能を宣言するクライアントは、どちらの結果にも対応できる `CallToolResult` または `CreateTaskResult` | <strong>必ず</strong> | `TasksClientExtension` を通知します `resultType: "task"`. | [機能ネゴシエーション][spec-negotiation] |
| タスクなしでは拡張機能を宣言していないクライアントに対応できないサーバーは、 `-32021` を返し、拡張機能名を示す | <strong>必ず</strong> | `require_approval` オプトインなしでは | [機能ネゴシエーション][spec-negotiation] |
| `resultType` は `"task"` に含まれ `CreateTaskResult` それ以外の結果には決して含まれない | <strong>必ず</strong>, <strong>してはならない</strong> | ハンドルでは `"task"`. `tasks/*` 結果では `"complete"`. | [多相的な結果][spec-polymorphic] |
| サーバーが `CreateTaskResult` を返すのは、タスクが永続的に作成された後に限る | <strong>してはならない</strong> | ハンドルを返す前にSQLiteへの挿入をコミットします。 | [タスクの作成][spec-creation] |
| クライアントは `pollIntervalMs`を尊重する。これはタスクの実行中に変化することがある | <strong>すべきである</strong>, <strong>してもよい</strong> | `TaskClient.wait` 最新の間隔を使用します。処理中は250 ms、入力待ち中は1000 msです。 | [タスクのポーリング][spec-polling] |
| クライアントは再起動後もポーリングを再開できるよう、タスクIDを永続化する | <strong>すべきである</strong> | `save_handle` および `load_handle` | [タスクのポーリング][spec-polling] |
| については `input_required`, `inputRequests` すべての未処理リクエストを含む | <strong>必ず</strong> | `tasks/get` を返します `approval-1` 応答されるまで。 | [タスクのポーリング][spec-polling] |
| クライアントは各 `inputRequests` エントリーを、同等の単独リクエストと同様に扱う | <strong>必ず</strong> | デフォルトの応答ポリシーである `decline_all`は、人が確認していない内容をすべて拒否します。 | [タスク更新リクエスト][spec-update] |
| 各 `inputRequests` キーはタスクの存続期間中、一意である | <strong>必ず</strong> | `approval-1` は一度だけ発行されます。クライアントは各キーに一度だけ応答します。 | [タスク更新リクエスト][spec-update] |
| サーバーは `tasks/update` 空の結果で応答し、未処理ではないキーは無視する | <strong>必須</strong>, <strong>推奨</strong> | 不明なキーや重複したキーは応答されますが、効果はありません。 | [タスク更新リクエスト][spec-update] |
| キャンセルには `tasks/cancel`ではなく `notifications/cancelled` | <strong>禁止</strong> | `TaskClient.cancel` | [タスクのキャンセル][spec-cancel] |
| のままでもよく `working` 以外の状態で終了することもある `cancelled` | <strong>許可</strong> | 実行中のタスクは次のステップで停止する。完了したタスクは `completed`. | [タスクのキャンセル][spec-cancel] |
| `failed` ツール結果に対して `isError: true`を含む。失敗したタスクには `error`が含まれ、次の内容を含めることが望ましい `statusMessage` | <strong>禁止</strong>, <strong>必須</strong>, <strong>推奨</strong> | 承認が拒否された場合は `completed` を伴う `isError`レンダラー障害は `failed` を伴う `-32603`. | [タスク実行エラー][spec-exec-errors] |
| Streamable HTTP では、クライアントは `Mcp-Name` に設定する `params.taskId` に対して `tasks/get`, `tasks/update`の場合に設定し、 `tasks/cancel` | <strong>必須</strong> | リクエストモデルが `name_param = "taskId"`を設定するため、SDKがヘッダーを補完する。 | [ルーティングヘッダー][spec-routing] |
| 無効または不明な `taskId` を返す `-32602` | <strong>必須</strong> に対して `tasks/get`, <strong>推奨</strong> 更新およびキャンセルに対して | 3つのメソッドすべてが `-32602` 「Failed to retrieve task: Task not found」を返す。 | [プロトコルエラー][spec-protocol-errors] |
| 宣言していないクライアントが `tasks/get`, `tasks/update`または `tasks/cancel` を送信すると `-32021` | <strong>必須</strong> | `_load` SDKの `require_client_extension`. | [プロトコルエラー][spec-protocol-errors] |
| タスクIDには十分なエントロピーがあり、第三者が推測できない | <strong>必須</strong> | `secrets.token_urlsafe(32)` | [セキュリティに関する考慮事項][spec-security] |
| サーバーはすべてのタスクリクエストを認証し、認可する | <strong>必須</strong> | 各タスクは所有者とともに保存され、その所有者に対してのみ読み込まれる。 | [セキュリティに関する考慮事項][spec-security] |
| TTL経過後、サーバーはタスクを `failed` に設定して削除できる | <strong>許可</strong> | ラボでは期限切れのタスクを削除し、 `-32602` 「Task has expired」を返す。 | [タスクのポーリング][spec-polling] |
| HTTPでは、サーバーは `Mcp-Name` ヘッダーが本文と一致しない場合、HTTP 400で拒否し、 `-32020` | <strong>必須</strong> (コア) | `check_routing_header` | [Streamable HTTPサーバーの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### このラボで実践する内容

これらの選択は仕様上の要件ではありません。ラボをより安全に、または取り組みやすくするための
エンジニアリング上の実践です。

- **別の呼び出し元のタスクにも同じエラーを返す.** 仕様では、各タスクリクエストで
  認可チェックを行うことが求められていますが、呼び出し元が
  異なる場合のエラーは定義されていません。ラボでは、タスクが `-32602` 見つからない場合と同じ「Task not found」エラーを返すため、
  呼び出し元は他者のタスクが存在するかどうかを
  知ることができません。
- **ジッターを伴うバックオフ.** サーバーが間隔を指定すると、クライアントは
  その時間に最大10%のランダムなジッターを加えて待機し、多数の
  クライアントが一斉に動作するのを分散させます。指定がない場合は、1秒から最大30秒まで
  バックオフします。
- **`Mcp-Name` の検証 `tasks/*`.** コアヘッダーテーブルに記載されているのは
  `Mcp-Name` のみで、 `tools/call`, `resources/read`および `prompts/get`のみです
  。SDKもこれらのメソッドのみをチェックします。Tasks仕様ではクライアントに
  の送信を求めているため、 `Mcp-Name` ルーティング用に、ラボではコアのサーバー検証ルールを
  にも適用し、 `tasks/*` ルーターとサーバーの間で、
  リクエストの対象タスクが食い違わないようにしています。
- **遅延実行ワーカー.** シミュレートされたレポートは、タスクが
  読み込まれるたびに、時計に基づいて1ステップ進みます。これによりテストが決定論的になります。
  実際のサーバーでは、バックグラウンドまたはキューで処理を実行します。
- **SQLiteストレージ.** SQLiteで、タスクが再起動後も
  保持されることを示すには十分です。複数のサーバーインスタンスを使うデプロイでは、共有ストレージが必要です。
  または、 `Mcp-Name` タスクを保持しているインスタンスにルーティングします。
- **stdio上のローカルプリンシパル.** stdioには認証がないため、すべての
  stdioタスクはローカルユーザーに属します。HTTPでは、タスクは
  認証済みの呼び出し元に属します。
- **固定のデモ用トークン.** HTTPテストでは `alice-token` と
  `bob-token`を受け入れます。実際のサーバーでは、認可サーバーが
  発行したトークンを検証します。

> [!WARNING]
> タスクIDは、呼び出し元がそのタスクを閲覧できる証明にはなりません。仕様では、サーバーが自身の保存状態にアクセスするためのベアラートークンとしてタスクIDを扱うことを認めていますが、
> それでも、すべてのタスクリクエストで認証と認可のチェックを行うことが
> 求められています。各タスクを作成した呼び出し元に
> ひも付けてください。

## サーバーを理解する

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) は1つの拡張クラスを定義します。
`intercept_tool_call` はSDKの通常のツール処理より前に実行されるため、
結果の形を選択できます。

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` を登録し `tasks/get`, `tasks/update`、 `tasks/cancel` を
`MethodBinding` オブジェクトとして扱います。SDKがこれらを提供するのはプロトコルバージョン
2026-07-28の場合のみです。すべてのタスクメソッドは、同じ順序でタスクを読み込みます。

1. が `Mcp-Name` と一致することを `params.taskId` HTTP上で確認する。
2. このリクエストで拡張機能が宣言されていることを確認する。
3. タスクを所有する呼び出し元に限って読み込む。
4. TTLを過ぎていればタスクを削除し、エラーを返す。
5. シミュレートされた処理を現在時刻まで進める。

`tasks/cancel` は意図を記録するだけです。実行中のタスクは、次の
ステップ境界で停止します。入力待ちのタスクは処理が進行中ではないため、
ただちにキャンセルされます。すでに終了したタスクは終端状態のままです。

このラボでは `tasks/result` も `tasks/list`も実装しません。これらは
旧式の実験的なTasks APIに属しており、この拡張機能にはありません。

## クライアントを理解する

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) では、タスクを使う方法が2つあります。

- **透過的な方法では.** `TasksClientExtension` 拡張機能を宣言し、
  の結果を要求すると、 `resultType: "task"`. `Client.call_tool` その後のタスクのポーリングをクライアントに任せ、最終的な
  を返します。そのため、コードはタスクを使わない `CallToolResult`呼び出しと同じように見えます。
  明示的な方法では
- **生の.** `session.call_tool(..., allow_claimed=True)` ハンドルが返されます。保存しておき、後で
  に渡します。これによりポーリングが行われ、 `TaskClient.wait`各入力リクエストに一度ずつ応答し、
  終端状態が返されます。

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` は、終端状態のタスクを、 `tools/call` が
返していたものに変換します。 `MCPError` の場合は `failed` を発生させ、 `TaskCancelledError` の場合は
`cancelled`.

> [!NOTE]
> デモでは、ユーザーがいなくても実行できるよう、入力リクエストを自動的に承認します。
> 実際のホストでは、直接の
> リクエストと同じように、入力要求を人に提示してください。 `elicitation/create` タスクは、より信頼度の高いチャネルではありません。

## 動作を検証する

から [`solution/python`](solution/python/README.md)を実行して、21件のテストを実行します。
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

多くのテストでは否定ケースも確認するため、動作が壊れた場合に適切な理由で失敗します。
。

| テスト | 検証する内容 |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | オプトインがなければ呼び出しは完全な結果を返し、タスクストアは空のままです。同じ呼び出しでオプトインすると、タスクが1つ作成されます。 |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`と `tasks/cancel` は、宣言していないクライアントからの場合、 `-32021` を返し、拡張機能の名前を示します。拒否されたキャンセルは効果を持ちません。 |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | タスクなしでは実行できない呼び出しは拒否され、タスクは作成されません。 |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` は2026-07-28の拡張機能を通知します。プレフィックスのない識別子は拒否されます。 |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | オプトインしたクライアントは、 `word_count` から即座に結果を受け取り、 `generate_report`からタスクを受け取ります。引数が無効な場合はタスクではなく、ツールエラーが返されます。 |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` はタスクの最終結果を返します。 |
| `test_task_survives_client_and_server_restart` | 同じSQLiteファイルを使う新しいサーバーと新しいクライアントで、保存されたハンドルを再開して完了できます。保存されたハンドルに所有者情報は含まれません。空のストアでは「Task not found」が返されます。 |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | ジッターを無効にして偽の時計を使うと、クライアントは指定された間隔どおりに待機します (入力待ちの間は、250ミリ秒、その後1000ミリ秒)。すべての `tasks/*` リクエストにはタスクIDが `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | に含まれます。実践テストでは、ジッターは待ち時間を増やすだけで、10%未満に保たれます。指定がなければ、遅延は最大30秒まで倍増します。 |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | が誤っている、または欠落している場合、 `Mcp-Name` はHTTP 400と `-32020`を返します。正しい値の場合はタスクが返されます。 |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` は `approval-1`に応答し、タスクは再開して完了します。不明なキーや重複したキーは無視されます。 |
| `test_declined_input_completes_with_tool_error_not_failed` | 承認の拒否は、 `completed` と `isError: true`を伴う終端状態となり、 `failed`. |
| `test_completed_task_carries_the_tool_result` | 完了したタスクにはツール結果が含まれます。実行中のタスクにはまだ結果がありません。 |
| `test_failed_task_carries_the_json_rpc_error` | 失敗したタスクには `-32603` とステータスメッセージが含まれます。 `final_result` はそれを発生させます。 |
| `test_cancel_is_intent_and_task_stops_at_next_step` | キャンセルの確認応答後も、タスクは `working`のままです。 `cancelled` 次のステップ後にのみ |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | 終了したタスクをキャンセルしても、 `completed`のままです。入力待ちのタスクはただちにキャンセルされます。 |
| `test_different_principal_is_denied_the_handle` | 正しいタスクIDを持つ別の呼び出し元には、3つすべてのタスクメソッドから「Task not found」が返されます。所有者のタスクは正常に完了します。 |
| `test_unknown_and_expired_task_ids_are_invalid_params` | 不明または期限切れのタスクIDは `-32602`を返し、期限切れのタスクは削除されます。 |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | 確定済みのトレースでは、すべてのリクエストで2026-07-28が送信されました。ダウングレードされたバージョンや `Mcp-Name` の欠落が検出されます。 |
| `test_fresh_capture_matches_the_committed_trace` | 新たに取得したキャプチャは、確定済みのトレースと一致します。 |
| `test_documented_client_resumes_in_new_processes` | `client.py` は実際のサブプロセスで実行され、前述のレポートを出力し、状態ディレクトリを削除します。 |

## トラブルシューティング

| 症状 | 原因と対処法 |
| --- | --- |
| `-32021` 「Client did not declare required extension」 | リクエストで `io.modelcontextprotocol/tasks`が宣言されていません。 `extensions=[TasksClientExtension()]` を `Client`に渡してください。宣言はリクエストごとに必要なため、すべてのタスクリクエストに含める必要があります。 |
| `-32602` 「Failed to retrieve task: Task not found」 | IDが間違っている、タスクが別の呼び出し元に属している、またはサーバーが別の `--db` ファイルで起動されています。 |
| `-32602` 「Failed to retrieve task: Task has expired」 | タスクの15分のTTLが経過しました。新しいタスクを開始してください。 |
| HTTP 400と `-32020` | `Mcp-Name` が一致しません `params.taskId`。リクエストモデルからタスクリクエストを送信してください。 `client.py`これによりヘッダーが自動設定されます。 |
| `UnexpectedClaimedResult` | を `session.call_tool` のないタスク結果に対して呼び出しました。 `allow_claimed=True`を使用するか、 `Client.call_tool`を使って `allow_claimed=True` ハンドルを自分で処理してください。 |
| `test_fresh_capture_matches_the_committed_trace` SDKのアップグレード後に失敗する | トレースにはSDKのクライアント名とバージョンが記録されます。次を使って再生成し `python -W error wire_trace.py` 差分を確認してください。 |

## この仕様が置き換えるもの

2025-11-25版の仕様には、実験的な
[tasksユーティリティ](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
がコアプロトコルに含まれていました。これはリクエスト上の `task` パラメーターと、ブロッキング
`tasks/result` メソッドを使用し、さらに `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) によって
tasksがこの拡張機能に移され、設計も変更されました。

- サーバーはリクエストごとに、taskを返すかどうかを決定します。クライアントは、
  taskを処理できることを宣言するだけです。
- `tasks/get` 最終結果はインラインで返されるため、 `tasks/result`.
- ありません。 `tasks/list`がないため、ある呼び出し元が別の呼び出し元の
  tasksを発見することはできません。
- 実行中の入力には `inputRequests` と `tasks/update`を使用します。これは複数回のラウンドトリップを行うリクエストと同じ形式です。
  。

この拡張機能は実験版とワイヤ互換性がありません。以前の
を `tasks/result` や `tasks/list` 現行実装にコピーしないでください。このラボのサーバーは、どちらのメソッドにも
で応答します。 `-32601` Method
not found.

このラボは、
[高度なプロトコル機能](../mcp-protocol-features/README.md#logging-and-extensions),
のTasksの段落を実際に試すための続編です。そこでは意図的にTasksを紹介していません。他のBeta拡張機能については、
[Beta拡張機能](../mcp-beta-extensions/README.md).

## 制限事項

以下の項目は検証していません。 <strong>未検証</strong>.

- 他の言語。このドキュメントではPythonのソリューションのみ説明します。
- 実際のOAuth、TLS、ネットワークリスナー。HTTPテストでは、メモリー内の
  ASGIトランスポートと固定のデモ用トークンを使用します。
- `notifications/tasks` 経由で `subscriptions/listen`。サーバーは **MAY** taskのステータスをプッシュ
  できますが、このラボではポーリングのみを行います。
- ポーリング頻度が
  `pollIntervalMs`.
- によって決まるクライアントへのサーバー側のレート制限。 `Mcp-Name` 複数のサーバーインスタンスにまたがるルーティング。
- の `-32601` に対するレスポンスと `tasks/result` に対するレスポンス `tasks/list` は
  テストではなく、手動リクエストで確認しました。

## 情報源

- [Tasks拡張機能の概要](https://modelcontextprotocol.io/extensions/tasks/overview)
  および [拡張機能の概要](https://modelcontextprotocol.io/extensions/overview),
  。これはBeta段階を示しています。各段階は
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- に定義されています。Tasksの仕様とスキーマは、次のコミットに固定されています。 `modelcontextprotocol/ext-tasks`
  コミット `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  。
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks拡張機能](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  および [SEP-2133: 拡張機能](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28のページ:
  [拡張機能のネゴシエーション](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [エラーコード](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  および [Streamable HTTPサーバーの検証。](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (インストール済みwheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` の処理),
  `mcp/server/request_state.py` (`authenticated_principal`)、および
  `mcp_types/_types.py` (2025-11-25版にのみ存在するtaskタイプ).

に戻る: [モジュールの学習パス](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->