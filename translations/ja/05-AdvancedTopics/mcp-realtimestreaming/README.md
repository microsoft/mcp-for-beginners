# リアルタイムデータをMCP経由で処理する

> このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

実行可能な例ではPython **3.13.17** と `mcp` **2.3.0** から
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ステージ5 · 上級 · 推定60～120分**, セットアップ、ダウンロード、
およびクラウドのプロビジョニングを除く。完了していること [モジュール09](../../09-CaseStudy/README.md)
と準備しておくこと [ローカルテスト環境](../README.md#run-and-validate).
ブローカーとは、アプリケーション間でイベントを受信して配信するサービスです。
Pulsarサブスクリプションは、コンシューマーがメッセージを共有し、確認応答する方法を定義します。
サーバー送信イベント (SSE) は、サーバーがHTTP経由でイベントを送信する方法です。

## 学習目標

- ブローカーのデータストリーミングとMCPレスポンスのストリーミングを区別する。
- リクエスト単位の進捗報告を行いながら、上限付きイベントバッチを処理する。
- バックプレッシャー、キャンセル、順序、再生のポリシーを適用する。
- タスクハンドル、サブスクリプション、リクエスト進捗のいずれかを選び、
  それぞれの障害から復旧する。
- Kafka/とPulsarの連携を、相互運用可能なMCPエンドポイントの背後に設計する。

## サンプルを実行する

まず `stream_observations` 内の
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)から始めます。これは1～10個の
合成観測値を処理し、それぞれの後に進捗を報告して、最終的な
構造化結果を返します。合成値は明示的なフィクスチャであり、
ブローカー障害時の本番用フォールバックではありません。

次のコマンドで `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

テストでは公式SDKを呼び出し、観測値の順序と3回の進捗更新を検証し、
最終結果も確認します。 `resultType: "complete"`.
クライアントの出力で、観測値が3つ含まれ、
シーケンス値が `0`, `1`、および `2`となっている結果を探してください。Pythonのインポートに失敗する場合は、
モジュールのセットアップで作成した環境を [有効化してください。](../README.md#run-and-validate).
この [キューアダプターは](../../../../05-AdvancedTopics/samples/queue_transport.py) 上限付きの
1メッセージキューと決定論的なトランスポートのクリーンアップを実演します。

## 3種類の異なるストリーム

| ストリーム | 目的 | 存続期間 |
| --- | --- | --- |
| ブローカートピック | 永続イベントとチェックポイント | MCPとは独立 |
| ツールレスポンス/進捗 | 1つの操作の作業を報告 | そのリクエスト |
| `subscriptions/listen` | オプトインされた変更通知 | 1つのPOSTストリーム |

任意のテレメトリをMCPリソース変更通知として送信したり、
汎用ブローカーサブスクリプションとしてツールリクエストを無期限に開いたりしないでください。上限付きの
クエリ、スナップショット、またはアプリケーションに適したサーバー発行のカーソルハンドルを公開してください。ハンドルには
有効期限と取り消し機能を設け、使用のたびに認可してください。

MCPには、接続全体に適用される初期化やプロトコルセッションはありません。切断された
レスポンスストリームでは処理中のリクエストが失われます。現在のStreamable HTTPはSSEイベントIDや
を使って再開することはありません。 `Last-Event-ID`アプリケーションカーソルで
意図的な再生をサポートできますが、トランスポートの再開機能ではありません。

## あとでもう一度聞く、変更時に知らせてもらう、または進捗を教えてもらう

クライアントが単に返信を待てないとき、尋ねていることは3つのうちのいずれかです。
MCP 2026-07-28はそれぞれに異なる仕組みで応え、それぞれ
異なる障害が発生します。「ストリーミング」という言葉ではなく、
尋ねている内容に基づいて選んでください。

| パターン | MCPの仕組み | 使用するストリーム | 開始する側 | 障害時の動作 | クライアントの次の動作 | ラボ |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>あとでもう一度聞く</strong> | Tasks拡張機能。 `io.modelcontextprotocol/tasks`これはオプトインするベータ拡張機能であり、コアプロトコルではありません。呼び出しはタスクハンドルを返し、その後 `tasks/get`, `tasks/update`および `tasks/cancel`. | 開いたままにするものはありません。ポーリングはそれぞれ、専用のレスポンスを持つ短いリクエストです。 | クライアントが拡張機能を宣言します。サーバーはリクエストごとにハンドルを返すかどうかを決定します。 | 別の呼び出し元の `tasks/get` は `-32602`を取得します。タスクがまだ `tasks/cancel` の間に `working`. | が確認応答されます。 `pollIntervalMs` タスクIDを永続ストレージに保存し、タスクが終端状態になるまで | [でポーリングします。](../mcp-tasks/README.md#run-the-lab) |
| **Tasksラボ** | カタログが変更されたら知らせてもらう `subscriptions/listen`コア機能の `toolsListChanged` で、 `resourceSubscriptions`や | などのフィルター、確認応答、サブスクリプションIDが付与された通知を使用します。 | リッスンリクエスト自体の長時間存続するレスポンスストリーム。 | クライアントが希望する通知タイプを指定して開始します。 `subscriptions/listen` ストリームは | の結果なしで終了します。接続が切れている間に発生した変更は再生されません。 | [新しいリクエストIDで再度リッスンし、新たな確認応答を待ってから、依存するデータを読み直します。](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>サブスクリプションのラボ</strong> | このリクエストの進捗を教えてもらう `notifications/progress`コア機能の `progressToken` を、 `_meta`. | でリクエストが送信した | に対応付けます。 `progressToken`その1つのリクエストのレスポンスストリーム。 | クライアントが | を送信します。報告するかどうかはサーバーが決定します。 | [進捗が2/2に達した後で返信が失われます。ストリームの再開も返信の再配信もありません。](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

結果を把握するには読み直すか、新しいリクエストIDで新しいリクエストを送信します。書き込みには操作キーを付けてください。
サブスクリプションのラボ、呼び出しストリーム
これらは組み合わせて使用できます。サブスクリプションのラボではリッスンストリームを開いたままにし、 `subscriptionId` 進捗を報告するツールを呼び出します。クライアントは2つを `progressToken`.

### と

によって区別します。
トレースを取得して確認する [capture_traces以下の障害トレースは、手書きの例ではなく、各ラボ独自のサーバーコードを実際に実行して得たものです。](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) .py
は各シナリオを別々のPythonプロセスで実行し、すべてのメッセージを記録して、
1つの障害を注入します。 `05-AdvancedTopics/mcp-realtimestreaming/traces`から

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` を実行します。
両方のラボを再実行し、新たに取得したトレースを保存済みの `Checked 3 fixtures: a fresh capture of each lab matches.`
フィクスチャと比較します。出力には `--check` が表示されます。
[test_tracesを指定せずにスクリプトを実行すると、ラボに変更があった場合にフィクスチャを書き換えます。](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) .py
は保存済みのフィクスチャだけを読み込むため、 `Ran 19 tests` ネットワークは不要です。実行の最後に `OK`と
が表示され、各テストには
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

など、検証対象の主張を示す名前が付いています。

- `->` 各抜粋は、メッセージごとに1行にまとめています。 `<-` はクライアントからサーバー、 `XX` はサーバーからクライアント、
  はテストリレーが破棄したサーバーメッセージです。
- `#` の行は、クライアントアプリが認識した内容、またはラボで行われた手順を示します。
- 抜粋では `jsonrpc`、リクエストごとの `_meta` (プロトコルバージョン、
  クライアント情報、機能を省略しています。)、キャッシュヒント、有効期間、タスクのタイムスタンプ、
  `isError: false`、コンテンツ、 `type`、リソースの `uri` と `mimeType` を
  読み取り結果から省略しています。また、 `server/discover` と `tools/list`
  のやり取りも省略しています。 `progressToken` とサブスクリプションIDは残しています。フィクスチャには
  すべてのメッセージが含まれ、 `test_readme_excerpts_come_from_the_fixtures`
  ですべての抜粋行を照合します。

### 障害トレース：あとでもう一度聞く

ソース： [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
から取得。 [Python Tasksラボ](../mcp-tasks/solution/python/README.md)
をメモリ内のStreamable HTTP経由で使用しています。各 `->` と `<-` のペアは、1つのPOSTとその
HTTPレスポンスです。AliceとBobはそれぞれ別のクライアントで、独自のベアラー
トークンを持つため、各クライアントはリクエストID 1から開始します。 `server/discover`. `<taskId>`
はランダムなタスクIDを置き換えます。フィクスチャには `Authorization`
ヘッダーは記録されません。

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**このトレースから分かること:** タスクハンドルは認証情報ではなく、キャンセルの
確認応答は作業の終了を意味しません。Bobは拒否され、Aliceのタスクは
後続のポーリングで `working` が示されるまで `cancelled`.

の状態を維持します。 `tasks/get` 返信では、 `resultType: "complete"` は返信自体を表し、
と `status` はタスクを表します。これらのルールは
[Tasks仕様](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [から引用しています。](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  タスクのキャンセル **「成功時、サーバーは** 空の
  結果を返してリクエストに確認応答しなければなりません（MUST）。」タスクの可視状態は "**「** のまま `working` (、または何らかの
  非終端状態にとどまってもよい（MAY）。」「確認応答後でもよい」という意味です。キャンセルは) 「
  **協調的です。**: リクエストは意図を伝え、サーバーは
  それに応じるかどうか、いつ応じるかを決定します。」
- [セキュリティに関する考慮事項](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  「サーバーは **、** クライアントがタスクにアクセスする権限を持つことを確認するため、
  タスク関連の各リクエストに対して認証および認可チェックを実行しなければなりません（MUST）。」
  タスクのポーリング
- [「クライアントは](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  、 **クラッシュや再起動後にポーリングを再開できるよう、タスクIDを永続ストレージに保存するべきです（SHOULD）。」** 「無効または存在しない
  」の場合、仕様の

プロトコルエラーには `taskId`「サーバーはこのエラーを
[に対して返さなければならない（MUST）」とあり、これは](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
を意味します。 **仕様では、別の呼び出し元のタスクに対するエラーは定義されていません。同じ** を返すのはラボの `tasks/get`実装上の慣行であり、 `-32602`呼び出し元が他者のタスクの存在を知ることを防ぎます。仕様では、クライアントは
を呼び出した後にポーリングを止めることも認められています。結果が重要であれば、
`-32602` ポーリングを続けてください。作業は
[として完了する可能性があります。](../mcp-tasks/README.md#practice-in-this-lab)障害トレース：カタログが変更されたら知らせてもらう
ソース：
subscriptions-catalog-changes.json `tasks/cancel`から取得。
サブスクリプションラボ `completed`.

### の、公式SDKのメモリ内ストリーム経由で実行したものです。このストリームでは

stdioと同じメッセージが転送されます。
[、および](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
は、1つのサーバーと [1つのボードに接続された3つのクライアント接続です。リクエストIDはSDK独自のもので、マスクされていません。](../../03-GettingStarted/19-subscriptions/README.md)
このトレースから分かること
新しいリッスンストリームは新しいIDと新しい `A`, `writer`確認応答を受け取りますが、見逃した変更は受け取りません。クライアントが `B` を知る方法はボードを読み直すことだけで、ボードのリビジョンは
0から1に進んでいます。

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**これらのルールは:** Subscriptions
ページから引用しています。
`Missed during disconnect` 確認応答
「サーバーは

を
[の下でサブスクリプションIDを含む最初のメッセージとして送信しなければならない（MUST）。」](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
正常な切断

- [完了結果なしにトランスポートが閉じると、予期しない切断を示し、クライアントはこれを](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  のきっかけとして扱ってもよい（MAY）。再接続後、stdioでは、サブスクリプションを **再確立するため、クライアントは「** を再送信しなければならない（MUST）。再接続をまたいでサーバーがサブスクリプション状態を保持することはありません。」 `notifications/subscriptions/acknowledged` 新しいストリームでは見逃した変更が再配信されないため、新しい確認応答の後に読み直すことでクライアントは追いつけます。ラボでは1つのリソースの更新をサブスクライブします。
  と `_meta` フィルターも同じリッスンストリーム、確認応答、復旧を使用しますが、このトレースでは検証していません。
  `io.modelcontextprotocol/subscriptionId`".
- [障害トレース：このリクエストの進捗を教えてもらう](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  ソース：
  progress-request-status.json **から取得。** サブスクリプションラボの
  と **ツールを、** 同じメモリ内ストリーム経由で実行しています。接続 `subscriptions/listen` には、すでにリッスンストリームが
  開いています。リレーは2つの返信を破棄します。
  両方の進捗通知の後の結果と、キー付き

への返信です。SDKの
1秒のタイムアウトにより、
が報告されます。 `toolsListChanged`, `promptsListChanged`このトレースから分かること
`resourcesListChanged` 進捗は2/2に達しましたが返信は届きませんでした。そのため、
。

### 。

。 [。](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
。 `import_tasks` 。 `add_task` 。
。 `C` 。
`listen-1` 。 `import_tasks` 。
。 `add_task`。
。 `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**このトレースから分かること:** 進捗は2/2に達しましたが、返信は届きませんでした。そのため
進捗通知は作業が進行中であることをクライアントに伝えるが、最終的な結果は伝えなかった。クライアントは
読み取りによってインポートの結果を把握し、書き込みを新しいリクエストとして再試行する。その際、同じ操作キーを使い、サーバーがそれを適用するのは
(ID 3ではなくID 4) となるため、
二重適用は起こらない。

これらのルールは仕様に基づいている。

- [変更履歴、重大な変更4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「リクエストに関連する通知、たとえば `notifications/progress` や
  `notifications/message` は、
  関連するリクエストの応答ストリーム上を流れ、 `subscriptions/listen` 別のストリーム上では流れない」
- [変更履歴、重大な変更9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「応答ストリームが途切れると、処理中のリクエストは失われる。クライアントは <strong>必ず</strong>
  新しいリクエストIDを使って、新しいリクエストとして再送すること」
- [進捗](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  「進捗通知は、完了後に <strong>必ず</strong> 停止すること」
- [キャンセル](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdioでは、「クライアントは <strong>必ず</strong> リクエストIDを参照する `notifications/cancelled`
  通知を送信すること」。Streamable HTTPでは、「
  SSE応答ストリームを閉じることがキャンセルのシグナルとなる」

stdioと同様、これらのメモリ内ストリームでは、リッスン更新と進捗は
1つのチャネルを共有する。 `subscriptionId` そして `progressToken` 両者を分離する。
Streamable HTTPでは、進捗は `tools/call` POST自体のSSE
応答ストリームを通じて送られる。 `-32001` これは仕様上のエラーではなく、Python SDKのタイムアウトコードだ。
変更履歴では、 `-32000` は `-32019` 実装依存とされている。
`operation_key` 引数はラボのエンジニアリング上の実践であり、プロトコルの機能ではない。詳しくは
を参照。 [信頼性サイドカー](../../08-BestPractices/reliability-sidecars/README.md).

## ツールの背後にKafkaまたはPulsarを接続する

標準のMCPサーバーを公開インターフェースとして維持し、内部ではブローカーコンシューマーを使う。
Kafkaでは、トピックの/パーティション認可、
コンシューマーグループの所有権、オフセットのコミット、重複への対処を定義する。Pulsarでは、
サブスクリプションの種類、確認応答、否定確認応答、再配信ポリシーを定義する。
許可リストを回避するために、モデルから渡されたトピックやサブスクリプションを
使ってはならない。

内部キューに上限を設け、メモリを無制限に使うのではなく、バックプレッシャーを利用する。
デッドラインとキャンセルを伝播させ、ライフサイクルのクリーンアップ時にコンシューマーを閉じる。
受信確認と処理成功を分ける。
アプリケーションの不変条件が満たされた後にのみ、安全なチェックポイントを記録する。
MCPもブローカーも、副作用を自動的に厳密に一度だけ実行するわけではない。

IoTではイベント時刻を使い、遅れて到着する測定値を許容する。金融や運用上の
判断では、低レイテンシを正確性と同一視せず、古いデータや
順序が逆転したデータのポリシーを定める。分析用途では、リプレイの/バックフィル処理を
対話型リクエストから分離し、共有クォータを保護する。

## 制限の検証と証拠

合成観測データの生成元を、自分で管理するブローカーに置き換え、
上限付きのツールインターフェースは維持する。重複イベントや順序が逆転したイベント、コンシューマーの
障害、期限切れのカーソル、キャンセル、内部キューの満杯をテストする。
リクエストのレイテンシだけでなく、エンドツーエンドのイベント経過時間も測定する。

ローカルの例で検証できるのはMCPの境界であり、稼働中の
Kafka/またはPulsarとの接続、永続的なリプレイ、クラウドへのデプロイ、スループット、あるいは
完全なイベント処理プラットフォームを実証するものではない。これらはプロビジョニング済みのブローカーでテストすること。

障害のトレースではメモリ内トランスポートと偽のクロックを使用している。実際のネットワーク切断や、Streamable HTTPの応答ストリームが進捗の途中で
途切れる状況、あるいは
C# Tasksラボでの状況を示すものではない。

## 確認とまとめ

あるツール呼び出しの進捗ストリームは、永続的なブローカーのサブスクリプションですか？
いいえ。そのリクエストに属するものです。永続的なリプレイとチェックポイントは、別個の
アプリケーションおよびブローカー上の課題です。ローカルの例では、上限付きの
合成バッチを処理するだけで、ライブイベントは扱いません。

サーバーが `tasks/cancel`を確認応答しました。作業は停止しましたか？必ずしも
そうとは限りません。キャンセルは協調的なため、結果が重要ならポーリングを続けてください。また、リッスンストリームが切断された場合は、再度リッスンして読み直してください。新しい
ストリームでは、取りこぼした内容は再生されません。
新しいストリームでは、取りこぼした内容は再生されません。

## 次の内容

**前へ:** [ウェブ検索](../web-search-mcp/README.md) ·
**次へ:** [リアルタイムウェブ検索](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->