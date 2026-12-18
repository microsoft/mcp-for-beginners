# MCPツールの安全な再試行：信頼性サイドカーのパターン

応答がないからといって、アクションが実行されていないとは限りません。サポートチケット用ツールは
チケットを作成することがあり `T-0001` その後、クライアントが結果を受け取る前に接続が切れることがあります。
結果が返る前に接続が切れることがあります。クライアントが考えずに再試行すると、チケットを作成してしまう可能性があります `T-0002`.

このレッスンでは、このような結果が不確かな状況を見分け、意図したアクションに一貫した識別子を割り当て、再試行する前にチケットシステムを確認する方法を学びます。
付属のPython演習は、標準ライブラリとSQLiteを使ってローカルで実行できます。
付属のPython演習は、標準ライブラリとSQLiteを使ってローカルで実行できます。
付属のPython演習は、標準ライブラリとSQLiteを使ってローカルで実行できます。

> このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** 60～120分。セットアップとダウンロードの時間は含みません。
この任意の分岐では、まず [MCP開発のベストプラクティス](../README.md);
のドキュメント参照を完了します。Pythonを読めること、コマンドを実行できること、MCPツールとJSONオブジェクトを認識できることが前提です。クラウドアカウントやモデルAPIキーは必要ありません。
Pythonを読めること、コマンドを実行できること、MCPツールとJSONオブジェクトを認識できることが前提です。クラウドアカウントやモデルAPIキーは必要ありません。
クラウドアカウントやモデルAPIキーは必要ありません。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- 応答が失われても、書き込みが失敗した証拠にはならない理由を説明する。
- 操作キーと、リクエストID、タスクID、チケットIDを区別する。
- 付属のテストを使って、無条件の再試行とガード付きの再試行を比較する。
- 結果を照合するタイミングと、再試行せずに停止するタイミングを判断する。
- タスク、サブスクリプション、進捗に関するプロトコルの復旧と、
  独自のサイドカーによる復旧を区別する。

## タイムアウトが「結果不明」を意味する理由

たとえば、クライアントが `create_support_ticket` という操作キーを指定して呼び出したとします
`op-login-ticket-0001`。操作キーとは、1つの意図したアクションに対する固定の識別子で、
そのアクションを再試行する必要がある場合にも再利用します。

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

チケットの登録後、結果が届く前に接続が切れます。
クライアントに分かるのは、応答が届かなかったことだけです。チケットが存在しないかどうかは分かりません。
操作キーを再利用すれば、ツールはチケットを検索して返せます
`T-0001` 新たに作成するのではなく `T-0002`.

## 信頼性サイドカーの役割

信頼性サイドカーとは、ツールの周辺で復旧状態を保持するアプリケーションコードです。
ライブラリ、ミドルウェア、データベースを利用するサービス、あるいは単にツール実装の一部である場合もあります。
別個のプロセスである必要はなく、
MCPプロトコルの機能でもありません。

サイドカーには4つの役割があります。

1. 外部システムを呼び出す前に、意図したアクションを保存する。
2. そのアクションを獲得できるワーカーを1つに限定する。
3. クラッシュ後に復旧できるだけの状態を保持する。
4. 結果が不確かな場合に、外部システムを確認する。

MCP `2026-07-28`では、MCPに
プロトコルレベルのセッションはないため、操作キーは永続的なアプリケーション状態に支えられた通常のツール引数です。
同じパターンは、それ以前のMCPバージョンでも機能します。
同じパターンは、それ以前のMCPバージョンでも機能します。

## 異なる問題を解決する4つのID

これらの識別子には関連がありますが、互いに置き換えることはできません。

| 識別子 | 何を識別するか | 再試行後も維持されるか |
| --- | --- | --- |
| JSON-RPC ID | 1つのリクエストと応答 | いいえ。新しいリクエストIDを使う |
| MCPタスクID | 1つの長時間実行タスク | はい。ポーリング時に維持する |
| 操作キー | 1つの意図したアクション | はい。そのアクションに対して再利用する |
| チケットID | 保存された結果 | はい。確認後に返す |

進捗通知とトレースコンテキストは、リクエストの観測に役立ちます。
キャンセルは作業の停止を要求します。いずれもチケットの重複作成は防ぎません。

## ガードを構築する

最初のツール呼び出しより前に操作キーを作成し、ワークフローとともに保存します。
同じチケットを作成する試行では、すべて同じキーを使います。

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

別のチケットを意図している場合は、新しいキーを使います。本番環境では、顧客データをキーに含めず、推測困難な不透明な値を生成してください。
本番環境では、顧客データをキーに含めず、推測困難な不透明な値を生成してください。

以下は、ヘルパーをラップするアダプター向けに提案するMCPツール定義です。
以下の演習では通常のPythonメソッドを呼び出します。この定義を登録したり、これらのスキーマを検証したり、MCPワイヤーエンドポイントを公開したりはしません。
この定義を登録したり、これらのスキーマを検証したり、MCPワイヤーエンドポイントを公開したりはしません。

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

認証された呼び出し元のIDは、モデルが提供するツール入力ではなく、サーバーコンテキストから取得します。
保存する各操作のスコープを次のように設定します。

- 呼び出し元、テナント、またはサービスアカウント。
- ツール名とバージョン。
- 外部アクションを定義する正規化済み入力のハッシュ。

入力ハッシュは、「この再試行は同じチケットを要求しているか」という単純な問いに答えます。
キーがすでに別のタイトルに紐付いている場合は、呼び出しを拒否します。
入力が変わったのに以前の結果を返すと、契約違反が隠れてしまいます。

1回のアトミックなデータベース操作で要求を保存します。「アトミック」とは、2つのワーカーが両方とも空のレコードを見て、どちらも所有者になることがないという意味です。
別のサーバーインスタンスが再試行を受け取る可能性がある場合、プロセス内ロックだけでは不十分です。
別のサーバーインスタンスが再試行を受け取る可能性がある場合、プロセス内ロックだけでは不十分です。

ワークフローはアクションが `planned`の間にキーを作成します。サンプルではその後、
次の状態を永続化します。

- `claimed`：1つのワーカーが操作を予約済み。
- `completed`：チケットシステムが結果を返した。
- `verified`：チケットシステムからの読み取りで結果を確認した。

クラッシュにより、保存済みの状態が `claimed` のままでも、チケットはすでに
作成されていることがあります。外部の証拠によって確定するまでは、終端状態でない要求をすべて不確かなものとして扱います。
と決めつけないでください。 `claimed` は「何も起きなかった」という意味ではありません。

## 再試行する前に復旧する

ツール呼び出しが失敗した場合、外部への書き込みをもう一度送る前に、何が分かっているかを判断します。
外部への書き込みをもう一度送る前に、何が分かっているかを判断します。

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

チケットAPIが呼び出される前に失敗した検証は、失敗したことが確定しています。
同じ無効な入力で再試行しないでください。まず修正します。修正によって意図するチケットが変わる場合は、その新しいアクションに新しいキーを作成します。
修正によって意図するチケットが変わる場合は、その新しいアクションに新しいキーを作成します。

リクエストがチケットシステムに届いた可能性がある場合は、まず結果を照合します。
照合とは、保存した要求と、正本となるチケットレコードを比較することです。
一致するレコードがちょうど1件見つかった場合は、既存のチケットを返します。
チケットが確実に存在せず、かつ下流システムの契約上、再試行が安全な場合に限って再試行します。
チケットが確実に存在せず、かつ下流システムの契約上、再試行が安全な場合に限って再試行します。

「見つからない」ことが、常に確定的とは限りません。
結果整合性のある検索を行うプロバイダーでは、上限を設けて待機し、再確認が必要な場合があります。
システムを検索できない、結果が矛盾する、または次の試行を安全に重複排除できない場合は、
停止して報告します `outcome unknown`。ここで停止することは、
「フェイルクローズ」と呼ばれることがあります。ワークフローが推測を拒むということです。

## 証拠、タスク、キャンセル

ツール応答は、ツールが報告した内容を示します。保存されたチェックポイントは、ワークフローが記録した内容を示します。
最も強い証拠は、結果を所有するシステムから得られます。
この例では、チケットシステムを読み取り、一致するチケットがちょうど1件見つかることです。
一致するチケットがちょうど1件見つかることです。

証拠の強さはリスクに合わせます。リスクの低い通知なら、プロバイダーのメッセージIDで十分かもしれません。
決済、デプロイ、破壊的なアクションでは、プロバイダーのステータス、台帳、または人による確認の証拠が必要になる場合があります。
決済、デプロイ、破壊的なアクションでは、プロバイダーのステータス、台帳、または人による確認の証拠が必要になる場合があります。

MCP Tasks拡張機能は、長時間実行される作業において、このパターンを補完します。
タスクIDを使えば、切断後にクライアントがポーリングを再開できますが、チケット自体を識別したり、重複を排除したりするものではありません。
Tasksを使用する場合、識別子は次のようにつながります。
Tasksを使用する場合、識別子は次のようにつながります。

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

キャンセルは協調的な停止であり、ロールバックではありません。キャンセルが確認された後でもチケットが作成される可能性があります。
そのため、結果が不確かな場合は、引き続き照合が必要です。
そのため、結果が不確かな場合は、引き続き照合が必要です。

## 待機方法ごとに復旧する

サイドカーが答えるのは、「自分の書き込みは実行されたか」という問いです。MCP 2026-07-28では、クライアントが作業を待つ方法がほかに3つあり、それぞれ異なる形で失敗します。
どの方法も、その問いに答えてはくれません。
どの方法も、その問いに答えてはくれません。

| パターン | MCPの仕組み | 使用するストリーム | 開始する側 | 失敗時に起こること | クライアントが次に行うこと | ラボ |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>後でもう一度問い合わせる</strong> | Tasks拡張機能。 `io.modelcontextprotocol/tasks`：オプトインして使うBeta拡張機能で、コアプロトコルには含まれません。呼び出しは、 `tasks/get`. | 開いたまま維持されるものはありません。ポーリングのたびに個別のリクエストになります。 | クライアントが拡張機能を宣言します。サーバーはリクエストごとに、タスクを返すかどうかを決定します。 | は `tasks/cancel` タスクがまだ実行中の間に確認されます。 `working`. | タスクIDを操作キーとともに保持します。キャンセル後は、再び書き込む前に照合してください。 | [Tasksのラボ](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| <strong>カタログに変更があったら知らせる</strong> | コア `subscriptions/listen`. | listenリクエストの長時間実行される応答ストリーム。 | クライアント。受信したい通知タイプを指定します。 | 結果がないままストリームが終了します。停止中に行われた変更は再送されません。 | 新しいリクエストIDで再度listenし、その後、依存しているレコードを読み直します。 | [Subscriptionsのラボ](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>このリクエストの進捗を知らせる</strong> | コア `notifications/progress` リクエストの `progressToken`. | そのリクエストの応答ストリーム。 | クライアントが `progressToken`を送信します。報告するかどうかはサーバーが選択します。 | 書き込みの実行後に応答が失われます。 | 新しいリクエストIDと <strong>同じ</strong> 操作キーを使って、新しいリクエストを送信します。 | [Subscriptionsのラボ](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

2つのレイヤーを混同しないでください。

- **プロトコルの仕組みは、** 次にどのリクエスト、ストリーム、またはハンドルを使うかを決めます。
  失われた応答は再開できません。「応答ストリームが切断されると、処理中の
  リクエストは失われます。クライアントは **MUST** 新しいリクエストとして再送し、新しいリクエスト
  IDを使う ([変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  listenストリームが切断された後も変更を受信し続けるには、新しいストリームを開きます。
  また、タスクIDを使えば再度ポーリングできます。
- <strong>ローカルのサイドカーによる復旧</strong> はエンジニアリング上の実践です。操作キー、
  アトミックな要求、正本となるシステムとの照合、結果が不明な場合の停止が含まれます。
  再試行による重複作成を防ぐのは、このレイヤーだけです
  `T-0002`。プロトコルの動作にかかわらず、自分のコード内で実行されます。

以下のトレースは、インメモリトランスポートを使ったラボの実行結果から取得したもので、実際のネットワーク切断は示していません。
以下のトレースは、インメモリトランスポートを使ったラボの実行結果から取得したもので、実際のネットワーク切断は示していません。
[リアルタイムストリーミングのレッスン](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
では、各トレースの全体と、それを取得・確認するコマンドを紹介しています。
各抜粋は、メッセージごとに1行で示しています。 `->` はクライアントからサーバーへのメッセージ、 `<-`
はサーバーからクライアントへのメッセージ、 `XX` はテストリレーが破棄した応答、 `#` は
クライアントアプリが受け取った内容を示します。抜粋では `jsonrpc`、リクエストメタデータ、
一部の結果フィールドを省略しています。省略項目は該当レッスンにすべて記載されています。

### キャンセルの確認応答はロールバックではない

以下は [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
からの抜粋です。ここでは `<taskId>` がランダムなIDを隠しています。

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**この例が示すこと:** サーバーはキャンセルを確認しましたが、次のポーリングでも
が表示されました `working`。
[Tasks仕様](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
では、ステータスが "**MAY** のまま `working` (、またはその他の非終端ステータスのままになる)
可能性があり、さらに **MAY** 最終的に
`cancelled` 以外の終端ステータスに到達する可能性もある」とされています。作業がキャンセルの反映前に完了した場合がこれに当たります。
この作業がチケットへの書き込みであれば、やはり照合が必要です。

### 見逃した変更は再送されない

以下は [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
において、接続後に `A`のlistenストリームが `listen-1` 切断されたときのものです。

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**この例が示すこと:** 新しいストリームには新しいIDと新しい確認応答がある一方で、
ストリームが開いていない間に反映された書き込みは、読み取りによってのみ取得できます。
通知は変更
ログではなく、正本となるシステムを読み取るための手掛かりとして扱ってください。

### 応答が失われた場合も同じ操作キーを使う

以下は [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
において、テストリレーがキー付きの `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**に対する応答を破棄したものです。:** この例が示すこと `T-0001` これは、実際のMCPメッセージでの
流れです。応答が失われる前に書き込みは実行されました。再試行は新しいリクエストで、 (IDは4、) 同じ
操作キーを使うため、サーバーは2つ目のタスクを追加せず、元の結果を返します。
2つ目のタスクを追加せず、元の結果を返します。 `-32001` はPython SDK独自のタイムアウトコードであり、仕様エラーではありません。

## 障害注入演習を実行する

サンプルでは2つのSQLiteファイルを使用します。一方は操作ストア、
もう一方は外部チケットシステムを表します。2つのファイルにまたがるトランザクションはありません。
障害はチケットのコミット後、
サイドカーが完了を記録する前に注入されます。

直接呼び出すPythonメソッドでは、 `caller_id` を認証済みのサーバーコンテキストの代わりに使用します。
モデルが制御するMCP入力スキーマに `caller_id` を追加しないでください。
モデルが制御するMCP入力スキーマに追加しないでください。

テストを実行する前に、結果を予想してください。

| 経路 | 再試行後の結果 | チケット数 |
| --- | --- | --- |
| 無条件の再試行 | 応答を失った後に `T-0002` を作成します `T-0001` | 2 |
| ガード付き再試行 | 見つけて返す `T-0001` | 1 |

Python 3.13とその標準の `sqlite3` モジュールをインストールします。リポジトリの
ルートディレクトリで、次を実行します：

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Windowsでは、同じコマンドをPowerShellで実行できます。必要に応じて、
`python` を `py -3.13`に置き換えてください。コマンドの最後には `Ran 6 tests` があり、 `OK`.
一時的なSQLiteファイルを作成し、テスト後に削除します。

Pythonが見つからない場合は、Python 3.13をインストールしてターミナルを開き直してください。
コマンドで `No module named 'sqlite3'`と表示された場合は、SQLiteを含むPythonインストールを使用してください。
テストが見つからない場合は、現在のディレクトリが
`08-BestPractices/reliability-sidecars/python` であることを確認して、コマンドを再実行してください。

6つのテストで、次のことがわかります：

1. 盲目的に再試行すると重複が作成される。
2. 応答の消失後に再起動すると、永続化されたclaimから1件のチケットが復旧する。
3. 検証済みの再試行では、保存済みの結果が再利用される。
4. 入力の変更や外部証拠の不一致は拒否される。
5. 外部証拠のない既存のclaimがある場合、安全に停止する。
6. 並行するclaimでは、検証済みの結果を後退させることなく、所有者が1つだけ認められる。

サンプルを開きます：

- [Pythonの実装](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [決定論的なテスト](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

テストファイル内の `test_guarded_retry_reconciles_after_response_loss` を追跡します：
最初の呼び出しで応答が失われる箇所、再起動したサイドカーがキーを再利用する箇所、
およびチケット数と最終状態に関するアサーションを確認してください。
これを `test_naive_retry_repeats_a_committed_effect`と比較してください。そのうえで、同じ操作に対して新しい
キーを使うと、なぜガードが機能しなくなるのか説明してください。

説明を確認しましょう。最初の呼び出しは、チケット作成後に永続的な `claimed` レコードを残します。
再起動したサイドカーは、同じキーでチケットを見つけ、
を返し、 `T-0001`を記録します。 `verified`チケット数は
1件のままです。新しいキーは別の操作を示すため、そのclaimを復旧できません。

次に `test_existing_claim_without_evidence_does_not_repeat_effect` と
`test_same_key_with_different_input_is_rejected`をそれぞれ追跡します。それぞれについて、保存された状態または変更された入力、発生する例外、2件目のチケットが作成されるかどうかを書き留めてください。
メモをアサーションと比較してください。不確かなclaimでは例外が発生し、
入力の変更では
が発生し、入力の変更では `OperationInProgress`が発生します。どちらの場合も、チケットを再作成する理由にはなりません。不一致のテストでは、外部証拠が一致しない場合に `OperationKeyConflict`,
が発生することも確認します。
が発生することを確認します。 `ReconciliationConflict`.

最後に、自分の書き込み操作で、操作キーを使って宛先の
レコードを検索する方法を考えてみましょう。宛先が操作のコミット有無を確定できない場合、推測するのではなく、不確かな結果を
どのように
オペレーターに伝えるか説明してください。

このサンプルでは、期限切れclaimのリースを意図的に省略しています。本番環境での引き継ぎ
ポリシーには、期限付きリース、アトミックな所有権移転、実行前の外部確認が
さらに必要です。

## コミュニティによる任意の実装

Agent Enhancer Utilitiesは、このアプリケーションレベルのパターンを実装したコミュニティの一例です。
そのプランナーが復旧方法を選択し、チェックポイントがclaimと不確かな結果の状態を記録します。
実際の操作は引き続き、ドメインツールまたはMCPサーバーが実行して検証します。
このサービスはMCP仕様の一部ではなく、このレッスンにも必要ありません。
このレッスンに必須ではありません。

| レッスンの概念 | Agent Enhancerの要素 | 重要な制限 |
| --- | --- | --- |
| 復旧計画 | `workflow-guard-planner` | ドメインツールを呼び出さない |
| claimと復旧 | `workflow-checkpoint` | `external_proof` 維持される `false` |
| サイドカーの完全な再実行 | `lab.invoke_tool` | 別の冪等性キーを使用する |
| 実際の操作を検証する | 宛先の検索/読み戻し | ドメインMCPが管理する |

1回のサイドカー呼び出しを厳密に再試行する場合、 `lab.invoke_tool` 外側の
`idempotency_key`を受け付けます。このキーはサイドカーの呼び出しを識別するものであり、チケットに使うものではありません。
ビジネス `operation_key` チケットに使用されるものです。

タグ付きの公開コントラクトと、任意で利用できるネットワーク接続型の例は
こちらにあります：

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [プランナーとモックドメインの例](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

これらのリンクはアプリケーションパターンを示すものです。
ホストされたサービスがMCPに準拠していると主張するものでは `2026-07-28`なく、チェックポイントの状態も
チケットの外部証拠にはなりません。

## 本番環境向けチェックリスト

- [ ] 最初の外部試行より前に、操作キーを作成して保存する。
- [ ] キーを呼び出し元、ツールのバージョン、正規化した入力のハッシュに紐付ける。
- [ ] 既存のキーで入力が変更されていたら拒否する。
- [ ] 共有ストアでのアトミックな操作により、所有者を1つだけ認める。
- [ ] 下流プロバイダーが冪等性に対応している場合は、キーを転送する。
- [ ] 別の書き込みを行う前に、不確かな結果を照合する。
- [ ] 検証済みの結果と証拠を、再試行期間全体にわたって保持する。
- [ ] 外部の結果を安全に確定できない場合は、レビューのために停止する。

## まとめと次のステップ

タイムアウトが発生すると、書き込みの結果は不明になります。操作キーを変えずに使い続け、
宛先のレコードを検証し、証拠が欠けている場合や矛盾している場合は停止してください。
このローカルサンプルが示すのはアプリケーションの復旧であり、MCPのエンドポイントや
本番環境向けの完全な実装ではありません。

前へ： [MCP開発のベストプラクティス](../README.md).
次へ： [ケーススタディ](../../09-CaseStudy/README.md).

## 参考資料

- [MCP仕様 `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` ツールに関するガイダンス](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks拡張](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` サブスクリプション](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` キャンセル](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` 変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0仕様](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->