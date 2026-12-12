# Tasks拡張：promiseではなくタスクを返す

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

クライアントが待つべき時間を超えるツール呼び出しもあります。Tasks
拡張を使うと、サーバーは `tools/call` の代わりにタスクハンドルを返せます。
クライアントはそのハンドルを保存して切断し、後で再び問い合わせます。
再起動した後でも問い合わせることができます。

タスクは、クロークの引換券のようなものだと考えてください。コートを預け、カウンターで待つ代わりに
引換券を受け取ります。立ち去り、引換券だけを持って戻ってきて、コートの準備ができたかどうかを尋ねられます。
ただし、引換券はコートが自分のものだと証明するものではないため、係員は引き続き本人確認をします。
。

> [!IMPORTANT]
> Tasksは公式のMCP <strong>拡張機能</strong>, であり、コアプロトコルの一部ではありません。
> [拡張機能の概要](https://modelcontextprotocol.io/extensions/overview)
> では、 <strong>ベータ版</strong>, として、コアへの移行中とされています (（2026-12-04に確認。ページには段階の
> 日付は記載されていません)）。クライアントとサーバーは、
> ネゴシエーションした後にのみこれを使用します。Python SDK 2.3.0にはTasksの組み込み実装がありません。
> 実装されているタスク型は、古い2025-11-25年版の実験的なものだけです。このラボでは、SDKの拡張機能
> フックを使って、拡張機能のワイヤー上の契約を独自に
> 実装します。 `Extension` および `MethodBinding` サーバー側の `ClientExtension`
> および `ResultClaim` クライアント側の。

## 学習目標

- リクエストごとに `io.modelcontextprotocol/tasks` オプトインし、
  オプトインしていないクライアントに対してサーバーがTasksを決して使用しないことを確認する。
- 1つのツールから返される2種類の結果、即時の `CallToolResult` 結果
  と `CreateTaskResult` を処理する。 `resultType: "task"`.
- タスクハンドルを保存し、クライアントとサーバーを再起動して、同じハンドルをポーリングし完了まで追跡する。
  を使って `tasks/get`.
- サーバーが推奨する `pollIntervalMs`間隔を尊重し、推奨がない場合はバックオフ
  とジッターを使う。
- タスク実行中の入力要求に `tasks/update`.
- 応答する。終了結果とエラーを読み取り、 `tasks/cancel` を保証ではなくリクエスト
  として扱う。
- 別の呼び出し元にはタスクハンドルを渡さない。
- SEP-2133の一般的な拡張機能ネゴシエーション規則を、Tasksだけでなくあらゆる
  拡張機能に適用する。

## 前提条件

以下を完了してください： [ステートレスリクエスト](../../03-GettingStarted/17-stateless-core/README.md),
[複数回の往復を伴うリクエスト](../../03-GettingStarted/18-multi-round-trip/README.md),
および [高度なプロトコル機能](../mcp-protocol-features/README.md)。
複数回の往復を伴うレッスンでは、 `inputRequests` および `inputResponses`について説明します。これらを
Tasksは再利用します。

| 言語 | ランタイム | 固定バージョンのSDK | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonのソリューション](solution/python/README.md) |

クラウドリソースやモデルの認証情報は不要です。このデモでは
stdioトランスポートを使います。テストでは、デモ用の2つの呼び出し元を使い、Streamable HTTP経由でサーバーをメモリ内で実行します。
所要時間は約60～75分です。

## タスクを使う場面を知る

「時間がかかる」という問題に対処するMCP機能はいくつかあります。それぞれが異なる
問いに答えます。

| 仕組み | 答える問い | 持続時間 |
| --- | --- | --- |
| 進行状況通知 | 「このリクエストはどのような状況ですか？」 | リクエストの応答ストリームが開いている間だけです。 [高度なプロトコル機能を参照してください](../mcp-protocol-features/README.md#progress-and-cancellation). |
| サブスクリプション | 「カタログが変更されたら知らせてください。」 | 開いている `subscriptions/listen` ストリームの間だけです。 [サブスクリプションを参照してください](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | 「後でまた問い合わせます。」 | サーバーはタスクの状態を保持するため、切断後もTTLが切れるまでは状態が残ります。 |
| 冪等性キーまたは操作キー | 「すでに実行しましたか？」 | アプリケーションが保存している限りです。これはMCPの機能ではなく、アプリケーション設計上の選択です。 |

冪等性キーを使うと、再試行された呼び出しによる副作用の重複を防げます。ツールがテキストとして返すジョブ
IDは、通常の結果に含まれるコンテンツにすぎません。どちらの場合も、汎用MCPクライアントは結果をポーリングできず、サーバーが
返すのは
だけです `resultType: "task"`。Tasksでは、プロトコル自体が
ハンドル、ポーリング方法、入力のやり取り、終了状態を定義するため、この拡張機能に対応するあらゆるクライアントがタスクを追跡できます。
。

## 拡張機能をネゴシエーションする

どの拡張機能を使う場合も、同じ規則に従います。
[バージョニングのページ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
には次のように記載されています。

- 拡張機能の識別子は <strong>必ず</strong> 次の `_meta` キー命名規則に従い、
  必須のプレフィックスを付けなければなりません。たとえば、単独の `tasks` のような識別子は無効です。
- 一方が拡張機能をサポートし、もう一方がサポートしていない場合、サポートする側は
  次のいずれかを <strong>必ず</strong> 行わなければなりません。コアプロトコルの動作に戻るか、適切なエラーを伴って
  リクエストを拒否する。
- 拡張機能のドキュメントでは、 <strong>推奨される</strong> 想定フォールバック動作を説明します。

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) では、
ベンダープレフィックスは <strong>推奨される</strong> 逆ドメイン名（例：
`io.modelcontextprotocol` や `com.example`）にするよう追加で定めています。公式拡張機能は
`io.modelcontextprotocol` プレフィックスを使用します。

2026-07-28版にはハンドシェイクがないため、ネゴシエーションはリクエストごとに行われます。
クライアントはリクエストの `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

で拡張機能を宣言します。サーバーは同じ識別子を `capabilities.extensions` の下で
結果の `server/discover` に通知します。その値の `{}` は「サポート済み、設定なし」を意味します。

このラボでは、次のようにフォールバックを定めています。

| クライアントがTasksを宣言せずに次を呼び出す場合... | サーバーは... | 理由 |
| --- | --- | --- |
| `generate_report` | レポートを同期的に実行し、通常の完了済み結果を返す。 | コアの動作に戻ればよいため、サーバーは適切に機能を縮退できます。 |
| `generate_report` を伴う `require_approval: true` | エラーを返す `-32021` を伴う `data.requiredCapabilities.extensions`. | 実行中の承認にはタスクが必要なため、サーバーはリクエストを拒否しなければなりません。 |
| `tasks/get`, `tasks/update`または `tasks/cancel` | エラーを返す `-32021`. | Tasks仕様では、拡張機能を宣言していないクライアントに対してこれが必須です。 |

SDKもプレフィックス規則を適用します。 `Extension` を定義する
プレフィックスのない識別子を持つサブクラスは、 `TypeError` を引き起こします。これはPythonが
クラスを読み込んだ時点で発生します。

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

タスクは常に5つの状態のいずれかになります。

| 状態 | 終了状態 | 内容 `tasks/get` に含まれるもの |
| --- | --- | --- |
| `working` | いいえ | `pollIntervalMs` サーバーが推奨した場合 |
| `input_required` | いいえ | `inputRequests`未処理のリクエストをすべて保持する |
| `completed` | はい | `result`元のリクエストの結果。結果に `isError: true` |
| `failed` | が含まれる場合もあります | `error`はい |
| `cancelled` | タスクを終了させたJSON-RPCエラー | 追加情報なし |

## ラボを実行する

をセットアップし [Pythonのソリューション](solution/python/README.md)、次のコマンドを
`solution/python`:

```powershell
python -W error client.py
```

クライアントはstdio経由で3つのサーバープロセスを別々に起動します。3つとも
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

| 出力 | 内容 |
| --- | --- |
| `protocolVersion` | クライアントとサーバーは2026-07-28を使用しました。 |
| `withoutExtension` | オプトインなしでは、同じツールが通常の結果を返しました。タスクは作成されませんでした。 |
| `approvalWithoutExtension` | タスクなしでは完了できない呼び出しは、次を伴って拒否されました。 `-32021`. |
| `handle` | オプトイン後、サーバーはタスクハンドルを返しました。クライアントはそれを保存して切断しました。 |
| `input requested` | 新しいサーバープロセスと通信する新しいクライアントが、保存済みのハンドルをポーリングし、タスクに承認が必要だと確認しました。 |
| `resumed` | 承認後、タスクは同じレポートテキストを返して完了しました。 |

### ワイヤートレースを読む

Streamable HTTPでの実行結果は、次の場所に保存されています。
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
トレースには8回のやり取りが示されています。 `server/discover`、 `tools/call` を返す
タスク、4回の `tasks/get` ポーリング、1回の `tasks/update`、そして最後の `tasks/get`.
すべてのリクエストには `io.modelcontextprotocol/protocolVersion: 2026-07-28`
が含まれています `_meta`。タスクIDは `<taskId>`に置き換えられています。次は、
入力待ちのタスクを見つけたポーリングです。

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

この抜粋では、次のようなフィールドをいくつか省略しています。 `createdAt`, `ttlMs`、
エリシテーションの `requestedSchema`、およびサーバーの `_meta`。
`tasks/get` 結果が `resultType: "complete"`を使っていることに注目してください。 `CreateTaskResult`
からの `tools/call` では `"task"`.

コミット済みのトレースを確認するには、次を実行します。 `python -W error wire_trace.py --check`
から `solution/python`.

## 規則を知る

これらの規則は、表に別段の記載がない限り、
[Tasks仕様](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
に基づいています。キーワードは仕様と完全に一致します。

| 規則 | キーワード | ラボでの確認箇所 | 出典 |
| --- | --- | --- | --- |
| サーバーは、 `CreateTaskResult` そのリクエストで拡張機能を含めなかったクライアントに対して、 | <strong>返してはならない</strong> | `intercept_tool_call` リクエストで宣言された拡張機能を最初に確認する。 | [機能ネゴシエーション][spec-negotiation] |
| サーバーは、 `CreateTaskResult` リクエストごとに独自の判断で返す | <strong>返してもよい</strong> | `word_count` 常に即時応答する。 `generate_report` タスクを返す。 | [機能ネゴシエーション][spec-negotiation] |
| 拡張機能を宣言するクライアントは、 `CallToolResult` または `CreateTaskResult` | <strong>のどちらも処理できなければならない</strong> | `TasksClientExtension` を通知する `resultType: "task"`. | [機能ネゴシエーション][spec-negotiation] |
| タスクなしでは、拡張機能を宣言していないクライアントに対応できないサーバーは、 `-32021` を返し、拡張機能を明示する | <strong>返さなければならない</strong> | `require_approval` オプトインなしでは | [機能ネゴシエーション][spec-negotiation] |
| `resultType` は `"task"` に含まれ、 `CreateTaskResult` その他の結果には含まれない | <strong>必ず含めなければならない</strong>, <strong>含めてはならない</strong> | ハンドルには `"task"`. `tasks/*` 結果には `"complete"`. | [ポリモーフィックな結果][spec-polymorphic] |
| サーバーは、 `CreateTaskResult` タスクが永続的に作成された後にのみ返す | <strong>返してはならない</strong> | ハンドルを返す前にSQLiteへの挿入をコミットする。 | [タスク作成][spec-creation] |
| クライアントは、 `pollIntervalMs`タスク実行中に変わることがある値を尊重する | <strong>ことが望ましい</strong>, <strong>してもよい</strong> | `TaskClient.wait` では最新の間隔を使う。処理中は250ミリ秒、入力待ち中は1000ミリ秒。 | [タスクのポーリング][spec-polling] |
| クライアントは、再起動後もポーリングを再開できるようタスクIDを永続化する | <strong>ことが望ましい</strong> | `save_handle` および `load_handle` | [タスクのポーリング][spec-polling] |
| に対して `input_required`, `inputRequests` 未処理のリクエストをすべて含む | <strong>必ず</strong> | `tasks/get` を返す `approval-1` 回答されるまで。 | [タスクのポーリング][spec-polling] |
| クライアントは各 `inputRequests` エントリを、同等の単独リクエストと同じように扱う | <strong>必ず</strong> | 既定の回答ポリシーである `decline_all`は、人が確認していないものをすべて拒否する。 | [タスク更新リクエスト][spec-update] |
| 各 `inputRequests` キーはタスクの有効期間を通じて一意である | <strong>必ず</strong> | `approval-1` は一度だけ発行される。クライアントは各キーに一度だけ回答する。 | [タスク更新リクエスト][spec-update] |
| サーバーは `tasks/update` 空の結果で応答し、未処理のキーは無視する | <strong>必須</strong>, <strong>推奨</strong> | 不明なキーや重複したキーは応答されるが、効果はない。 | [タスク更新リクエスト][spec-update] |
| キャンセルには `tasks/cancel`を使用し、 `notifications/cancelled` | <strong>禁止</strong> | `TaskClient.cancel` | [タスクのキャンセル][spec-cancel] |
| キャンセル確認後もステータスは `working` のままの場合があり、 `cancelled` | <strong>許可</strong> | 実行中のタスクは次のステップで停止する。完了済みのタスクは `completed`. | [タスクのキャンセル][spec-cancel] |
| `failed` ツール結果に対して `isError: true`を使用しない。失敗したタスクには `error`が含まれ、 `statusMessage` | <strong>禁止</strong>, <strong>必須</strong>, <strong>推奨</strong> | 拒否された承認は `completed` であり、 `isError`である。レンダラーの障害は `failed` である。 `-32603`. | [タスク実行エラー][spec-exec-errors] |
| Streamable HTTP では、クライアントは `Mcp-Name` を `params.taskId` に設定し、 `tasks/get`, `tasks/update`に対して `tasks/cancel` | <strong>必須</strong> | リクエストモデルが `name_param = "taskId"`を設定するため、SDK がヘッダーを補完する。 | [ルーティングヘッダー][spec-routing] |
| 無効または不明な `taskId` を返す `-32602` | <strong>必須</strong> に対して `tasks/get`, <strong>推奨</strong> 更新とキャンセルに対して | 3 つのメソッドすべてが `-32602` "Failed to retrieve task: Task not found"。 | [プロトコルエラー][spec-protocol-errors] |
| 宣言していないクライアントが `tasks/get`, `tasks/update`または `tasks/cancel` を送信すると `-32021` | <strong>必須</strong> | `_load` SDK の `require_client_extension`. | [プロトコルエラー][spec-protocol-errors] |
| タスク ID は十分なエントロピーを持ち、第三者が推測できない | <strong>必須</strong> | `secrets.token_urlsafe(32)` | [セキュリティ上の考慮事項][spec-security] |
| サーバーはすべてのタスクリクエストを認証し、認可する | <strong>必須</strong> | 各タスクは所有者とともに保存され、その所有者に対してのみ読み込まれる。 | [セキュリティ上の考慮事項][spec-security] |
| TTL 経過後、サーバーはタスクを `failed` としてマークし、削除できる | <strong>許可</strong> | このラボでは期限切れのタスクを削除し、 `-32602` "Task has expired"。 | [タスクのポーリング][spec-polling] |
| HTTP では、サーバーは本文と一致しない `Mcp-Name` ヘッダーを HTTP 400 で拒否する。 `-32020` | <strong>必須</strong> (コア) | `check_routing_header` | [Streamable HTTP サーバーの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### このラボでの実践

これらの選択は仕様上の要件ではない。ラボをより安全に、または分かりやすくするための
エンジニアリング上の実践である。

- **別の呼び出し元にも同じエラーを返す.** 仕様では、すべてのタスクリクエストで
  認可チェックを行うことを求めているが、呼び出し元が異なる場合のエラーは定義していない。ラボでは
  呼び出し元が異なる場合も、タスクが存在しない場合と同じ `-32602` "Task not found" エラーを返す。これにより、呼び出し元は他者のタスクが
  存在するかどうかを知ることができない。
  存在するかどうかを知ることができない。
- **ジッターを加えたバックオフ.** サーバーが間隔を提案した場合、クライアントは
  その時間に最大 10% のランダムなジッターを加えて待機する。これにより、多数の
  クライアントからのリクエストが分散される。提案がない場合は、1 秒から始めて最大 30 秒まで
  バックオフする。
- **`Mcp-Name` の検証 `tasks/*`.** コアのヘッダーテーブルでは
  `Mcp-Name` のみを `tools/call`, `resources/read`に対して、 `prompts/get`に対して指定しており、
  SDK はこれらのメソッドのみをチェックする。Tasks 仕様ではクライアントに
  を送信することを求めているため、 `Mcp-Name` ルーティング用に使用する。ラボでは、コアのサーバー検証
  ルールを `tasks/*` にも適用し、ルーターとサーバーが、リクエストがどのタスクを対象にしているかについて
  食い違わないようにする。
- **遅延実行ワーカー.** シミュレートしたレポートは、タスクが読み込まれるたびに、時計に基づいて
  1 ステップずつ進む。これにより、テストの決定性を保てる。
  実際のサーバーでは、バックグラウンドまたはキューで処理を実行する。
- **SQLite によるストレージ.** タスクが再起動後も保持されることを証明するには、SQLite で十分である。
  複数のサーバーインスタンスを使うデプロイでは、共有ストレージ、
  または `Mcp-Name` を使ってタスクを保持するインスタンスにルーティングする必要がある。
- **stdio 上のローカルプリンシパル.** stdio には認証がないため、すべての
  stdio タスクはローカルユーザーに属する。HTTP ではタスクは
  認証済みの呼び出し元に属する。
- **固定デモトークン.** HTTP テストでは `alice-token` と
  `bob-token`を受け付ける。実際のサーバーでは、認可サーバーが
  発行したトークンを検証する。

> [!WARNING]
> タスク ID は、呼び出し元にそのタスクを閲覧する権限があることの証明にはならない。仕様では、サーバーが自らの保存状態に対するベアラートークンとしてタスク ID を扱うことを認めているが、
> それでも、すべてのタスクリクエストで認証と認可のチェックが必要である。
> 各タスクを作成した呼び出し元に紐付けること。
> 各タスクを作成した呼び出し元に紐付けること。

## サーバーを理解する

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) は、1 つの拡張クラスを定義する。
`intercept_tool_call` は SDK の通常のツール処理より前に実行されるため、
結果の形式を選択できる。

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

`methods()` を登録する `tasks/get`, `tasks/update`と `tasks/cancel` を
`MethodBinding` オブジェクトとして登録し、SDK はプロトコルバージョン
2026-07-28 でのみ提供する。すべてのタスクメソッドは、同じ順序でタスクを読み込む。

1. が `Mcp-Name` と一致することを確認する `params.taskId` HTTP 上で。
2. このリクエストが拡張を宣言していることを確認する。
3. 所有者である呼び出し元に対してのみタスクを読み込む。
4. TTL が過ぎていたらタスクを削除し、エラーを返す。
5. シミュレートした処理を現在時刻まで進める。

`tasks/cancel` は意図を記録するだけである。実行中のタスクは次の
ステップ境界で停止する。入力待ちのタスクには進行中の処理がないため、
ただちにキャンセルされる。すでに終了したタスクは終端状態を維持する。

このラボでは `tasks/result` も `tasks/list`も実装しない。これらは
旧式の実験的な Tasks API に属し、この拡張には存在しない。

## クライアントを理解する

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) では、タスクを使う方法が 2 つある。

- **透過的な方法.** `TasksClientExtension` 拡張を宣言し、
  結果を `resultType: "task"`. `Client.call_tool` で取得した後、タスクを自動的にポーリングし、最終的な
  結果を返す。これにより、コードはタスクを使わない呼び出しと同じように見える。 `CallToolResult`結果を返す。これにより、コードはタスクを使わない呼び出しと同じように見える。
  結果を返す。これにより、コードはタスクを使わない呼び出しと同じように見える。
- **明示的な方法.** `session.call_tool(..., allow_claimed=True)` 生の
  ハンドルを返す。これを保存し、後で `TaskClient.wait`に渡すと、ポーリングを行い、
  各入力リクエストに一度ずつ応答して、終端状態を返す。

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` は、終端状態のタスクを `tools/call` が返すはずだったものに変換する。
は `MCPError` に対して `failed` 、 `TaskCancelledError` に対して
`cancelled`.

> [!NOTE]
> デモでは、ユーザーがいなくても実行できるよう、入力リクエストを自動的に承認する。
> 実際のホストでは、直接の
> リクエストと同じように、入力要求を人に提示すること。タスクは、より高い信頼性を持つチャネルではない。 `elicitation/create` リクエストと同じように、入力要求を人に提示すること。タスクは、より高い信頼性を持つチャネルではない。

## 動作を検証する

から [`solution/python`](solution/python/README.md)21 件のテストを実行する。
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

ほとんどのテストでは否定ケースも検証するため、動作が壊れたときに適切な理由で失敗する。
ほとんどのテストでは否定ケースも検証するため、動作が壊れたときに適切な理由で失敗する。

| テスト | 検証内容 |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | オプトインなしの場合、呼び出しは完全な結果を返し、タスクストアは空のまま。オプトインありで同じ呼び出しをすると、タスクが 1 つ作成される。 |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`と `tasks/cancel` を宣言していないクライアントからのリクエストは `-32021` を返し、拡張名を示す。拒否されたキャンセルは効果がない。 |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | タスクなしでは実行できない呼び出しは拒否され、タスクは作成されない。 |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` は 2026-07-28 に拡張を通知する。プレフィックスのない識別子は拒否される。 |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | オプトインしたクライアントは `word_count` から即時の結果を受け取り、 `generate_report`からタスクを受け取る。不正な引数はタスクではなく、ツールエラーを返す。 |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` はタスクの最終結果を返す。 |
| `test_task_survives_client_and_server_restart` | 同じ SQLite ファイルを使う新しいサーバーと新しいクライアントで、保存済みハンドルを再開して完了できる。保存済みハンドルには所有者情報がない。空のストアは "Task not found" を返す。 |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | ジッターを無効にし、偽の時計を使うと、クライアントは提案された間隔ちょうどだけ待機する (入力待ちの間は 250 ms、その後 1000 ms)。すべての `tasks/*` リクエストはタスク ID を `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | で送信する。実践上、ジッターで増える時間は 10% 未満である。提案がない場合、遅延時間は最大 30 秒まで倍増する。 |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | 不正な、または欠落した `Mcp-Name` は HTTP 400 と `-32020`を返す。正しいものを指定するとタスクが返る。 |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` が `approval-1`に応答すると、タスクは再開して完了する。不明なキーや重複したキーは無視される。 |
| `test_declined_input_completes_with_tool_error_not_failed` | 拒否された承認は `completed` として終了し、 `isError: true`ではない。 `failed`. |
| `test_completed_task_carries_the_tool_result` | 完了したタスクにはツール結果が含まれる。実行中のタスクにはまだ結果がない。 |
| `test_failed_task_carries_the_json_rpc_error` | 失敗したタスクには `-32603` とステータスメッセージが含まれる。 `final_result` はそれを送出する。 |
| `test_cancel_is_intent_and_task_stops_at_next_step` | キャンセル確認の後も、タスクはまだ `working`である。次のステップを実行した後にのみ `cancelled` になる。 |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | 終了済みのタスクをキャンセルしても、状態は `completed`のままである。入力待ちのタスクはただちにキャンセルされる。 |
| `test_different_principal_is_denied_the_handle` | 正しいタスク ID を持つ別の呼び出し元は、3 つすべてのタスクメソッドから "Task not found" を受け取る。所有者のタスクは引き続き完了する。 |
| `test_unknown_and_expired_task_ids_are_invalid_params` | 不明または期限切れのタスク ID は `-32602`を返し、期限切れのタスクは削除される。 |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | コミット済みのトレースでは、すべてのリクエストで 2026-07-28 が送信された。ダウングレードされたバージョンや、 `Mcp-Name` の欠落を検出する。 |
| `test_fresh_capture_matches_the_committed_trace` | 新たに取得したキャプチャは、コミット済みのトレースと一致する。 |
| `test_documented_client_resumes_in_new_processes` | `client.py` は実際のサブプロセスで実行され、前述のレポートを出力し、状態ディレクトリを削除する。 |

## トラブルシューティング

| 症状 | 原因と対処法 |
| --- | --- |
| `-32021` "Client did not declare required extension" | リクエストで `io.modelcontextprotocol/tasks`が宣言されていない。 `extensions=[TasksClientExtension()]` を `Client`に渡すこと。宣言はリクエストごとに必要なため、すべてのタスクリクエストに含める必要がある。 |
| `-32602` "Failed to retrieve task: Task not found" | ID が間違っている、タスクが別の呼び出し元に属している、またはサーバーが別の `--db` ファイルで起動された。 |
| `-32602` "Failed to retrieve task: Task has expired" | タスクの 15 分の TTL が過ぎている。新しいタスクを開始すること。 |
| HTTP 400 と `-32020` | `Mcp-Name` が一致しない `params.taskId`。 `client.py`ヘッダーを自動設定する |
| `UnexpectedClaimedResult` | を使ってタスクリクエストモデルを送信すること。 `session.call_tool` を `allow_claimed=True`なしでタスク結果に対して呼び出した。 `Client.call_tool`を使うか、 `allow_claimed=True` を渡して自分でハンドルを処理すること。 |
| `test_fresh_capture_matches_the_committed_trace` SDKのアップグレード後に失敗する | トレースにはSDKのクライアント名とバージョンが記録されます。次を使って再生成し `python -W error wire_trace.py` 差分を確認してください。 |

## この仕様で置き換わるもの

2025-11-25の仕様では、実験的な
[tasksユーティリティ](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
がコアプロトコルに含まれていました。リクエストでは `task` パラメーターを使い、ブロッキング
`tasks/result` メソッドを使っていました。また、 `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) によって
tasksはこの拡張機能に移され、設計も変更されました。

- サーバーはリクエストごとにタスクを返すかどうかを決定します。クライアントは
  タスクを処理できることを宣言するだけです。
- `tasks/get` 最終結果をインラインで返すため、 `tasks/result`.
- はありません `tasks/list`ので、ある呼び出し元が別の呼び出し元の
  タスクを見つけることはできません。
- 処理中の入力には `inputRequests` と `tasks/update`を使用します。これらは
  複数回のラウンドトリップを行うリクエストと同じ形式です。

この拡張機能は実験版とワイヤ互換性がありません。以前の
ものをそのまま `tasks/result` や `tasks/list` 例を現在の実装にコピーしないでください。このラボのサーバーは、どちらのメソッドにも
で応答します。 `-32601` Method
not found。

このラボは、
[高度なプロトコル機能](../mcp-protocol-features/README.md#logging-and-extensions),
のTasksに関する段落を実践的に学ぶためのものです。この段落では意図的にTasksを紹介していません。他のベータ版拡張機能については、
[ベータ版拡張機能](../mcp-beta-extensions/README.md).

## 制限事項

これらの部分は検証されていません。 <strong>未検証</strong>.

- 他の言語。ここではPythonの解決策のみを説明しています。
- 実際のOAuth、TLS、ネットワークリスナー。HTTPテストでは、メモリ内の
  ASGIトランスポートと固定のデモ用トークンを使用します。
- `notifications/tasks` を介した `subscriptions/listen`。サーバーは <strong>してもかまいません</strong> プッシュ
  でタスクのステータスを通知できますが、このラボではポーリングのみを行います。
- ポーリング間隔が
  `pollIntervalMs`.
- によるルーティング `Mcp-Name` 複数のサーバーインスタンスにまたがる場合。
- の `-32601` に対するレスポンス `tasks/result` および `tasks/list` は確認済みですが、
  テストではなく手動のリクエストによる確認です。

## 出典と来歴

- [Tasks拡張機能の概要](https://modelcontextprotocol.io/extensions/tasks/overview)
  および [拡張機能の概要](https://modelcontextprotocol.io/extensions/overview),
  ではベータ段階が示されています。各段階は
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasksの仕様とスキーマ。固定した `modelcontextprotocol/ext-tasks`
  コミット `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  および
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663：Tasks拡張機能](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  および [SEP-2133：拡張機能](https://modelcontextprotocol.io/seps/2133-extensions).
- Coreの2026-07-28版ページ：
  [拡張機能のネゴシエーション](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [エラーコード](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  および [Streamable HTTPサーバーの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (インストール済みwheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` の処理),
  `mcp/server/request_state.py` (`authenticated_principal`)、および
  `mcp_types/_types.py` (2025-11-25版にのみ存在するタスクタイプ).

に戻る： [モジュールの学習パス](../README.md#lessons-and-sample-projects).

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