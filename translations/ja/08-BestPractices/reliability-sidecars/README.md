# MCPツールの安全な再試行：信頼性サイドカーのパターン

応答がないからといって、アクションが実行されていないとは限りません。サポートチケットツールは
チケットを作成して `T-0001` から、クライアントが応答を受け取る前に接続を失うことがあります。
結果。クライアントが何も考えずに再試行すると、作成してしまう可能性があります。 `T-0002`.

このレッスンでは、不確実な結果を見分け、実行しようとしたアクションに一貫した
識別子を割り当て、再試行する前にチケットシステムを確認する方法を紹介します。
付属のPython演習は、標準ライブラリとSQLiteを使ってローカルで実行できます。
。

> このレッスンは、 [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** 60～120分（セットアップとダウンロードを除く）。
この任意の分岐では、 [MCP開発のベストプラクティス](../README.md);
にあるドキュメント検索を先に完了します。Pythonを読んでコマンドを実行し、
MCPツールとJSONオブジェクトを理解できることが前提です。クラウドアカウントも
モデルAPIキーも必要ありません。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- 応答が失われても、書き込みが失敗した証拠にはならない理由を説明する。
- 操作キーを、リクエストID、タスクID、チケットIDと区別する。
- 付属のテストを使って、無条件の再試行とガード付き再試行を比較する。
- 結果を照合すべきときと、再試行せず停止すべきときを判断する。
- タスク、サブスクリプション、進捗通知に関するプロトコル上の復旧と、
  独自のサイドカーによる復旧を区別する。

## タイムアウトが「結果不明」を意味する理由

クライアントが次を呼び出すとします。 `create_support_ticket` 操作キー
`op-login-ticket-0001`。操作キーは、1つの
意図したアクションを表す一貫した識別子で、そのアクションを再試行する場合にも再利用します。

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

チケットのコミット後、結果が届く前に接続が失われます。
クライアントにわかるのは、応答が届かなかったことだけです。
チケットが存在しないかどうかはわかりません。操作キーを再利用すれば、ツールはチケットを検索して返せます。
`T-0001` 新たに作成する代わりに `T-0002`.

## 信頼性サイドカーの役割

信頼性サイドカーとは、ツールの周囲に復旧状態を保持するアプリケーションコードです。
ライブラリ、ミドルウェア、データベースを利用するサービス、あるいは単に
ツール実装の一部である場合もあります。別のプロセスである必要はなく、
MCPプロトコルの機能でもありません。

サイドカーには4つの役割があります。

1. 外部システムを呼び出す前に、実行するアクションを保存する。
2. そのアクションを取得できるワーカーを1つだけにする。
3. クラッシュ後に復旧できるだけの状態を記録する。
4. 結果が不確かな場合に、外部システムを確認する。

MCP `2026-07-28`では、MCPには
プロトコルレベルのセッションがないため、操作キーは永続的なアプリケーション状態で管理する通常のツール引数です。
このパターンは以前の
MCPバージョンでも機能します。

## 異なる役割を持つ4つのID

これらの識別子には関連がありますが、相互に置き換えられるものではありません。

| 識別子 | 識別対象 | 再試行後も維持されるか |
| --- | --- | --- |
| JSON-RPC ID | 1つのリクエストと応答 | いいえ。新しいリクエストIDを使う |
| MCP Task ID | 1つの長時間実行タスク | はい。ポーリング時も維持する |
| 操作キー | 1つの意図したアクション | はい。そのアクションには同じキーを再利用する |
| チケットID | 保存された結果 | はい。確認後に返す |

進捗通知とトレースコンテキストは、リクエストの状況把握に役立ちます。
キャンセルは処理の停止を要求します。いずれもチケットの重複を防ぐものではありません。

## ガードを構築する

最初のツール呼び出しより前に操作キーを作成し、
ワークフローとともに保存します。同じチケットを作成する各試行では、同じキーを使います。

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

別のチケットを作成する場合は、新しいキーを使います。本番環境では、顧客データをキーに含めず、推測困難な不透明な値を生成してください。
。

以下は、このヘルパーをラップするアダプター向けに提案するMCPツール定義です。
以下の演習では通常のPythonメソッドを呼び出します。この定義を登録したり、
これらのスキーマを検証したり、MCPワイヤーエンドポイントを公開したりはしません。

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

認証済みの呼び出し元IDは、モデルから渡されたツール入力ではなく、サーバーコンテキストから取得します。保存する各操作のスコープは、次の要素で指定します。
。

- その呼び出し元、テナント、またはサービスアカウント
- ツール名とバージョン
- 外部アクションを定義する正規化済み入力のハッシュ

入力ハッシュは、「この再試行は同じチケットを要求しているか」という単純な問いに答えます。
キーがすでに別のタイトルに紐付いている場合は、呼び出しを拒否します。
入力が変わったのに以前の結果を返すと、契約上のエラーを隠すことになります。

単一のアトミックなデータベース操作で要求を保存します。「アトミック」とは、
2つのワーカーが同時に空のレコードを見て、両方が所有者になることがないという意味です。別のサーバーインスタンスが再試行を受け取る可能性がある場合、プロセス内ロックだけでは不十分です。
。

ワークフローは、アクションが `planned`の時点でキーを作成します。サンプルではその後、
次の状態を永続化します。

- `claimed`：1つのワーカーが操作を予約済み
- `completed`：チケットシステムが結果を返した
- `verified`：チケットシステムからの読み取りで結果を確認した

クラッシュすると、チケットが `claimed` 作成された後でも、保存された状態が
のままになることがあります。外部の証拠によって確定するまで、終端状態ではないすべての要求を不確実なものとして扱います。
が `claimed` 「何も起きなかった」という意味だと決めつけないでください。

## 再試行する前に復旧する

ツール呼び出しが失敗したら、外部への書き込みをもう一度送る前に、何がわかっているかを判断します。
。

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

チケットAPIの呼び出し前に失敗した検証は、既知の失敗です。
同じ無効な入力を再試行しないでください。まず修正します。修正によって
意図するチケットが変わる場合は、その新しいアクションに新しいキーを作成します。

リクエストがチケットシステムに届いた可能性がある場合は、まず結果を照合します。
照合とは、保存した要求と、権威あるチケットレコードを比較することです。
一致するレコードがちょうど1件見つかった場合は、既存のチケットを返します。
チケットが存在しないと確定でき、下流システムの契約上、もう一度試しても安全な場合に限り、再試行します。
。

「見つからない」が常に確定的とは限りません。結果整合性のある検索を使うプロバイダーでは、
一定時間待ってから再確認する必要がある場合があります。システムを検索できない、
結果が食い違う、あるいは安全に重複排除して再試行できない場合は、
停止して報告します `outcome unknown`。このような停止は
「フェイルクローズ」と呼ばれることがあります。ワークフローは推測を拒みます。

## 証拠、Tasks、キャンセル

ツール応答は、ツールが報告した内容を示します。保存されたチェックポイントは、
ワークフローが記録した内容を示します。最も強い証拠は、結果を管理する
システムから得られます。この例では、チケットシステムを読み取り、条件に一致する
チケットがちょうど1件見つかることです。

リスクに応じて証拠を選びます。リスクの低い通知なら、プロバイダーのメッセージIDで
十分かもしれません。決済、デプロイ、破壊的なアクションでは、プロバイダーの状態、台帳、または人による確認の証拠が必要になる場合があります。
。

MCP Tasks拡張機能は、長時間実行される処理にこのパターンを補完します。Task
IDを使えば、切断後にクライアントがポーリングを再開できますが、チケット自体を識別したり
重複排除したりするものではありません。Tasksを使う場合、識別子は次のように連携します。
。

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

キャンセルは協調的な停止であり、ロールバックではありません。キャンセルが確認された後もチケットが作成される可能性があるため、
結果が不確かな場合は引き続き照合が必要です。
。

## 待機方法ごとに復旧する

サイドカーが答えるのは、「自分の書き込みは実行されたか」という問いです。MCP 2026-07-28では、
クライアントが処理を待つ方法がほかに3つあり、それぞれ異なる失敗の仕方をします。いずれも、
その問いに代わって答えてはくれません。

| パターン | MCPの仕組み | 使用するストリーム | 開始する側 | 失敗時に起きること | クライアントが次に行うこと | 演習 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>後でもう一度尋ねる</strong> | Tasks拡張機能、 `io.modelcontextprotocol/tasks`：オプトインするベータ拡張機能であり、コアプロトコルには含まれません。呼び出しはポーリング用のタスクIDを返します `tasks/get`. | 開いたままにするストリームはありません。ポーリングごとに個別のリクエストを送ります。 | クライアントが拡張機能を宣言します。サーバーはリクエストごとに、タスクを返すかどうかを決めます。 | が `tasks/cancel` されている間にも確認されます `working`. | タスクIDを操作キーとともに保持します。キャンセル後は、再度書き込む前に照合してください。 | [Tasksの演習](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| <strong>カタログに変更があったら知らせて</strong> | コア `subscriptions/listen`. | listenリクエストの長時間応答ストリーム。 | クライアント。受け取りたい通知タイプを指定します。 | ストリームが結果を返さずに終了します。停止中に行われた変更は再送されません。 | 新しいリクエストIDで再度listenし、依存するレコードを読み直します。 | [Subscriptionsの演習](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>このリクエストの進行状況を知らせて</strong> | コア `notifications/progress` リクエストの `progressToken`. | 応答ストリーム。 | クライアントが `progressToken`を送信します。サーバーは報告するかどうかを選択します。 | 書き込みの実行後に応答が失われます。 | 新しいリクエストIDで新しいリクエストを送り、 <strong>同じ</strong> 操作キーを使います。 | [Subscriptionsの演習](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

次の2つの層を分けて考えてください。

- <strong>プロトコルの仕組み</strong> は、次にどのリクエスト、ストリーム、ハンドルを使うかを決めます。
  失われた応答は再開できません。「応答ストリームが切れると、処理中のリクエストは失われます。クライアントは
  それを **MUST** 新しいリクエストとして再発行し、新しいリクエスト
  IDを使わなければなりません」 ([変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  listenストリームが切断された後も変更を受け取り続けるには、新しいストリームを開きます。
  タスクIDを使えば、再びポーリングできます。
- <strong>ローカルのサイドカーによる復旧</strong> はエンジニアリング上の実践です。操作キー、
  アトミックな要求、記録システムとの照合、そして
  結果不明時の停止が含まれます。再試行によるチケットの重複作成を防ぐのは、この層だけです。
  `T-0002`。プロトコルの動作にかかわらず、独自のコード内で実行します。

以下のトレースは、インメモリトランスポートを使った各演習の実行結果です。そのため、
実際のネットワーク切断は示していません。
[リアルタイムストリーミングのレッスン](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
では、これらを取得して確認するコマンドとともに、それぞれを完全な形で示しています。
各抜粋では、メッセージごとに1行を示し、 `->` はクライアントからサーバーへの通信、 `<-`
はサーバーからクライアントへの通信、 `XX` はテストリレーが破棄した応答、 `#` は
クライアントアプリケーションが確認した内容を表します。抜粋では、 `jsonrpc`、リクエストメタデータ、
一部の結果フィールドを省略しています。省略箇所はそのレッスンにすべて記載されています。

### キャンセル確認はロールバックではない

次の [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
から。 `<taskId>` はランダムなIDをマスクします。

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**わかること:** サーバーはキャンセルを確認しましたが、次のポーリングでも
が示されました。 `working`。
[Tasks仕様](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
では、状態は "**MAY** のまま、 `working` (または別の非終端状態のままとなり、)
確認後も **MAY** 最終的に
`cancelled` 以外の終端状態に達することがあるとされています。作業がキャンセルの反映前に完了した場合が該当します。」
その作業がチケットの書き込みなら、引き続き照合が必要です。

### 見逃した変更は再送されない

次の [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
で、接続後に `A`のlistenストリームが `listen-1` 切断されたケースです。

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**わかること:** 新しいストリームには新しいIDと新しい確認応答がありますが、
ストリームが開いていない間に行われた書き込みは、読み取りによってのみ確認できます。
通知は変更
ログではなく、記録システムを読み取るためのヒントとして扱ってください。

### 応答が失われた場合も、同じ操作キーが必要

次の [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
から。テストリレーは、キー付き `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**への応答を破棄します。わかること:** これは、 `T-0001` 実際のMCPメッセージにおける流れです。書き込みは、
応答が失われる前に実行されました。再試行は新しいリクエストで、 (ID 4) を使い、同じ
操作キーを指定するため、サーバーは2つ目のタスクを追加せず、元の結果を返します。
。 `-32001` はPython SDK独自のタイムアウトコードであり、仕様上のエラーではありません。

## 障害注入演習を実行する

サンプルでは2つのSQLiteファイルを使います。1つは操作ストア、
もう1つは外部のチケットシステムを表します。2つのファイルにまたがるトランザクションはありません。
障害は、チケットがコミットされた後、
サイドカーが完了を記録する前に注入されます。

直接呼び出すPythonメソッドは、 `caller_id` 認証済みサーバーコンテキストの代わりとして受け取ります。
を `caller_id` モデルが制御するMCP入力
スキーマに追加しないでください。

テストを実行する前に、結果を予想してください。

| 経路 | 再試行後の結果 | チケット数 |
| --- | --- | --- |
| 無条件の再試行 | 応答を失った後に `T-0002` を作成する `T-0001` | 2 |
| ガード付き再試行 | 検索して返します `T-0001` | 1 |

標準の `sqlite3` モジュールとともに Python 3.13 をインストールします。リポジトリの
ルートで次を実行します:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Windows では、同じコマンドを PowerShell で実行できます。必要に応じて
`python` を `py -3.13`に置き換えてください。コマンドの末尾には `Ran 6 tests` と `OK`.
一時的な SQLite ファイルを作成し、テスト後に削除します。

Python が見つからない場合は、Python 3.13 をインストールしてターミナルを開き直してください。
コマンドで `No module named 'sqlite3'`と表示された場合は、SQLite を
含む Python のインストールを使用してください。テストが見つからない場合は、現在のディレクトリが
`08-BestPractices/reliability-sidecars/python` であることを確認してから、コマンドを再実行してください。

6 つのテストで、次のことを確認できます:

1. 盲目的に再試行すると重複が作成される。
2. 応答の消失後に再起動すると、永続化された claim からチケットが 1 件復元される。
3. 検証済みの再試行では保存済みの結果が再利用される。
4. 入力の変更や、矛盾する外部証拠は拒否される。
5. 外部証拠のない既存の claim は安全に停止する。
6. 同時の claim では所有者が 1 人だけ認められ、検証済みの結果が後退しない。

サンプルを開きます:

- [Python の実装](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [決定論的なテスト](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

テストファイル内の `test_guarded_retry_reconciles_after_response_loss` をトレースします:
最初の呼び出しで応答が失われる箇所、再起動したサイドカーがキーを
再利用する箇所、チケット数と最終状態に関するアサーションを特定します。次に
と `test_naive_retry_repeats_a_committed_effect`を比較してください。そのうえで、同じ操作に新しい
キーを使うと、なぜガードが無効になるのか説明してください。

説明を確認しましょう。最初の呼び出しでは、チケット作成後に永続化された `claimed` レコードが
残ります。再起動したサイドカーは同じキーでチケットを見つけ、
を返して `T-0001`を記録します。チケット数は `verified`のままです。新しいキーは別の操作を識別するため、その claim を復元できません。
1 件

次に `test_existing_claim_without_evidence_does_not_repeat_effect` と
`test_same_key_with_different_input_is_rejected`をトレースします。それぞれについて、
保存された状態または変更された入力、発生する例外、2 件目のチケットが作成されるかを記録してください。記録した内容をアサーションと比較しましょう。不確かな claim は
例外を発生させます。不確かな claim
では `OperationInProgress`、入力の変更では `OperationKeyConflict`,
例外が発生します。どちらの場合も、チケットを新たに作成する理由にはなりません。競合テストではさらに、外部証拠が一致しない場合に
が発生することも確認します。 `ReconciliationConflict`.

最後に、自分の書き込み操作で、操作キーを使って宛先の
レコードを検索する方法を考えてみましょう。宛先が操作のコミット有無を
確定できない場合は、推測するのではなく、不確かな結果をどのように
オペレーターに伝えるか説明してください。

このサンプルでは、意図的に古い claim のリースを省略しています。本番環境での引き継ぎ
ポリシーには、有効期間が限定されたリース、原子的な所有権の移転、実行前の
追加の外部確認が必要です。

## 任意のコミュニティ実装

Agent Enhancer Utilities は、このアプリケーションレベルのパターンを実装したコミュニティ製の
例の 1 つです。プランナーが復旧方法を選択し、チェックポイントが claim と不確かな結果の状態を
記録します。実際の操作は、ドメインツールまたは MCP
サーバーが引き続き実行・検証します。このサービスは MCP 仕様の一部ではなく、
このレッスンで必要となるものでもありません。

| レッスンの概念 | Agent Enhancer の要素 | 重要な制限 |
| --- | --- | --- |
| 復旧計画 | `workflow-guard-planner` | ドメインツールを呼び出さない |
| Claim と復旧 | `workflow-checkpoint` | `external_proof` が維持される `false` |
| サイドカーの完全一致リプレイ | `lab.invoke_tool` | 別個の冪等性キーを使用する |
| 実際の操作を検証する | 宛先の検索/読み戻し | ドメイン MCP が管理する |

1 回のサイドカー呼び出しを完全一致で再試行する場合、 `lab.invoke_tool` は外側の
`idempotency_key`を受け取ります。このキーが識別するのはサイドカー呼び出しであり、チケットに使われる
業務上の `operation_key` キーではありません。

タグ付きの公開コントラクトと、任意のネットワーク接続型の例を
こちらで確認できます:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [プランナーとモックドメインの例](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

これらのリンクはアプリケーションパターンを示すものであり、ホストされたサービスが
MCP に準拠していると主張するものではありません `2026-07-28`。また、チェックポイントの状態がチケットの外部証拠として扱われることもありません。
外部証拠として扱われることもありません。

## 本番環境チェックリスト

- [ ] 最初に外部へ試行する前に、操作キーを作成して保存する。
- [ ] キーを呼び出し元、ツールのバージョン、正規化した入力ハッシュに紐付ける。
- [ ] 既存のキーに対する入力の変更を拒否する。
- [ ] 共有ストア上の原子的な操作で、所有者を 1 人だけ認める。
- [ ] 冪等性に対応する場合は、キーを下流プロバイダーに渡す。
- [ ] 別の書き込みを行う前に、不確かな結果を照合する。
- [ ] 再試行期間全体にわたって、検証済みの結果と証拠を保持する。
- [ ] 外部の結果を安全に確定できない場合は、確認のために停止する。

## まとめと次のステップ

タイムアウトが発生すると、書き込みの結果は不明になります。操作キーを変えずに維持し、
宛先のレコードを検証し、証拠がない場合や
矛盾する場合は停止してください。このローカルサンプルが示すのはアプリケーションレベルの復旧であり、MCP
エンドポイントや、本番環境向けの完全な実装ではありません。

前へ: [MCP 開発のベストプラクティス](../README.md).
次へ: [ケーススタディ](../../09-CaseStudy/README.md).

## 参考資料

- [MCP 仕様 `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP の `2026-07-28` ツールに関するガイダンス](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks 拡張](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP の `2026-07-28` サブスクリプション](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP の `2026-07-28` キャンセル](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP の `2026-07-28` 変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 仕様](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->