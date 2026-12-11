# MCPでリアルタイムデータを処理する

> このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

実行可能なサンプルではPython **3.13.17** および `mcp` **2.3.0** の
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ステージ5 · 上級 · 所要時間の目安：60～120分**, セットアップ、ダウンロード、
クラウドのプロビジョニングを除く。 [モジュール09](../../09-CaseStudy/README.md)
を完了し、 [ローカルテスト環境](../README.md#run-and-validate).
ブローカーとは、アプリケーション間でイベントを受信して配信するサービスです。
Pulsarサブスクリプションは、コンシューマーがメッセージを共有して確認する方法を定義します。
サーバー送信イベント (SSE) は、サーバーがHTTP経由でイベントを送信する方法です。

## 学習目標

- ブローカーのデータストリーミングとMCPレスポンスのストリーミングを区別する。
- リクエスト単位の進捗報告を伴う、上限付きイベントバッチを処理する。
- バックプレッシャー、キャンセル、順序付け、再生のポリシーを適用する。
- タスクハンドル、サブスクリプション、リクエストの進捗報告のいずれを選ぶか判断し、
  それぞれの障害から復旧する。
- Kafka/とPulsarの統合を、相互運用可能なMCPエンドポイントの背後に設計する。

## サンプルを実行する

まず `stream_observations` から
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)を実行します。1～10件の
合成観測値を処理し、それぞれの処理後に進捗を報告して、最終的な
構造化結果を返します。合成値は明示的なテスト用データであり、
ブローカー障害時の本番用フォールバックではありません。

以下のコマンドで `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

テストでは公式SDKを介して呼び出し、観測値の順序と
3回の進捗更新を確認し、最終的な `resultType: "complete"`.
クライアント出力で、観測値が3件含まれ、
シーケンス値が `0`, `1`で、 `2`である結果を探してください。Pythonのインポートに失敗する場合は、
環境を [モジュールのセットアップ](../README.md#run-and-validate).
キューアダプターは、 [キュー](../../../../05-AdvancedTopics/samples/queue_transport.py) を上限付きの
1メッセージキューと、決定的なトランスポートのクリーンアップで実演します。

## 3種類のストリーム

| ストリーム | 目的 | 存続期間 |
| --- | --- | --- |
| ブローカートピック | 永続イベントとチェックポイント | MCPとは独立 |
| ツールレスポンス/の進捗報告 | 1つの操作の作業を報告 | そのリクエスト |
| `subscriptions/listen` | オプトインされた変更通知 | 1つのPOSTストリーム |

任意のテレメトリをMCPリソース変更通知として送信したり、汎用ブローカーサブスクリプションとして
ツールリクエストをいつまでも開いたままにしたりしないでください。アプリケーションに適した、上限付きの
クエリ、スナップショット、またはサーバーが発行するカーソルハンドルを公開してください。ハンドルは期限切れにでき、取り消し可能で、使用のたびに認可される必要があります。
アプリケーションに適したものにします。

MCPには、接続全体に適用される初期化やプロトコルセッションはありません。
レスポンスストリームが切断されると、進行中のリクエストは失われます。現在のStreamable HTTPでは、SSEイベントIDや
による再開はできません。 `Last-Event-ID`アプリケーションカーソルを使えば意図的な再生を実現できますが、トランスポートの再開機能ではありません。
これはトランスポートの再開機能ではありません。

## あとでもう一度聞く、変更があったら知らせてもらう、または進捗を教えてもらう

クライアントが単に返信を待つだけでは済まない場合、求めているのは3つの
質問のいずれかです。MCP 2026-07-28では、それぞれに異なる仕組みで答え、各仕組みは
異なる形で失敗します。「ストリーミング」という言葉ではなく、尋ねている内容に応じて選んでください。
：

| パターン | MCPの仕組み | 使用するストリーム | 開始するのは誰か | 障害時の動作 | クライアントが次に行うこと | ラボ |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>あとでもう一度聞く</strong> | Tasks拡張機能、 `io.modelcontextprotocol/tasks`。オプトインして使うベータ拡張機能であり、コアプロトコルではありません。呼び出しはタスクハンドルを返し、その後、 `tasks/get`, `tasks/update`と `tasks/cancel`. | 開いたまま保持されるストリームはありません。ポーリングはそれぞれ独立したレスポンスを持つ短いリクエストです。 | クライアントが拡張機能を宣言します。サーバーはリクエストごとにハンドルを返すかどうかを決定します。 | 別の呼び出し元の `tasks/get` は `-32602`を返します。タスクがまだ `tasks/cancel` の間に `working`. | タスクIDを永続ストレージに保存し、タスクが終端状態になるまで `pollIntervalMs` を使ってポーリングします。 | [Tasksラボ](../mcp-tasks/README.md#run-the-lab) |
| <strong>カタログが変更されたら知らせてもらう</strong> | コア機能の `subscriptions/listen`。たとえば `toolsListChanged` や `resourceSubscriptions`などのフィルター、確認応答、サブスクリプションIDが付与された通知を使用します。 | リッスンリクエスト自体の、長時間存続するレスポンスストリーム。 | クライアントが、必要な通知タイプを指定して開始します。 | 結果を伴わずにストリームが終了します。停止中に発生した変更は再生されません。 `subscriptions/listen` 新しいリクエストIDで再度リッスンし、新しい確認応答を待ってから、依存しているデータを再読み込みします。 | サブスクリプションのラボ | [このリクエストの進捗を教えてもらう](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>コア機能の</strong> | 。リクエストが送信した `notifications/progress`と、 `progressToken` で照合されます。 `_meta`. | その1つのリクエストのレスポンスストリーム。 | クライアントが `progressToken`を送信して開始します。報告するかどうかはサーバーが決定します。 | 進捗が2/2に達した後で返信が失われます。ストリームを再開したり、返信を再配信したりする手段はありません。 | 結果を知るには再読み込みするか、新しいリクエストIDで新しいリクエストを送信します。書き込み操作では操作キーを送信してください。 | [サブスクリプションのラボ、呼び出しストリーム](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

これらは組み合わせて使えます。サブスクリプションのラボでは、リッスンストリームを開いたままにしながら、
進捗を報告するツールを呼び出します。クライアントは2つを
と `subscriptionId` によって区別します。 `progressToken`.

### トレースを取得して確認する

以下の障害トレースは、手書きの例ではなく、ラボ独自のサーバーコードを実際に実行して得られたものです。
各シナリオは [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) によって
個別のPythonプロセスで実行され、すべてのメッセージが記録され、
1つの障害が注入されます。 `05-AdvancedTopics/mcp-realtimestreaming/traces`から次を実行してください。

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` 両方のラボを再実行し、新たに取得したデータを保存済みの
フィクスチャと比較します。 `Checked 3 fixtures: a fresh capture of each lab matches.`
スクリプトを `--check` なしで実行すると、ラボに変更があった後にフィクスチャを書き換えます。
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) は保存済みのフィクスチャだけを読み込むため、
ネットワークは不要です。最後に `Ran 19 tests` と `OK`を出力し、各テストには
確認する主張を示す名前が付いています。例：
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

各抜粋は、メッセージごとに1行にまとめています。

- `->` はクライアントからサーバーへのメッセージ、 `<-` はサーバーからクライアントへのメッセージ、 `XX` はテスト用リレーが破棄したサーバー
  メッセージです。
- `#` の行は、クライアントアプリが確認した内容、またはラボが実行した手順を示します。
- 抜粋では、 `jsonrpc`、リクエストごとの `_meta` (プロトコルバージョン、
  クライアント情報、ケイパビリティ、)キャッシュヒント、TTL、タスクのタイムスタンプ、
  `isError: false`コンテンツ、 `type`およびリソースの `uri` と `mimeType` を読み取り結果から省略しています。また、
  の `server/discover` と `tools/list`
  のやり取りも省略しています。 `progressToken` とサブスクリプションIDは残しています。フィクスチャには
  すべてのメッセージが含まれており、 `test_readme_excerpts_come_from_the_fixtures`
  はすべての抜粋行をフィクスチャと照合します。

### 障害トレース：あとでもう一度聞く

出典： [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
から取得。 [Python Tasksラボ](../mcp-tasks/solution/python/README.md)
のインメモリStreamable HTTP上で取得しました。各 `->` と `<-` の組み合わせは、1つのPOSTとその
HTTPレスポンスです。AliceとBobは、それぞれ独自のベアラートークンを持つ別々のクライアントです。そのため、どちらもリクエストID 1から始まり、
はランダムなタスクIDを置き換えます。フィクスチャには `server/discover`. `<taskId>`
ヘッダーは記録されません。 `Authorization`
ヘッダー。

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

**このトレースが示すこと:** タスクハンドルは認証情報ではなく、キャンセル
の確認応答も作業の終了を意味しません。Bobの要求は拒否され、Aliceのタスクは
の状態にとどまり、 `working` 後のポーリングで `cancelled`.

になることが示されます。 `tasks/get` への返信では、 `resultType: "complete"` は返信自体を示し、
は `status` タスクを示します。これらの規則は
[Tasks仕様](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [タスクのキャンセル](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  「成功した場合、サーバーは空の **MUST** 結果を含む応答でリクエストを確認しなければなりません。」タスクの観測可能な状態は
  で示されます。 "**MAY** のまま、 `working` (または何らかの
  非終端状態のままであってもかまいません。確認応答後も、」。「キャンセルは) 協調的
  **です。**: リクエストは意図を伝え、サーバーは
  それに応じるかどうか、またいつ応じるかを決定します。」
- [セキュリティに関する考慮事項](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  「サーバーは **MUST** タスク関連の各リクエストで認証および認可の確認を実施し、
  クライアントにそのタスクへのアクセス権があることを確かめなければなりません。」
  タスク。」
- [タスクのポーリング](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  「クライアントは **SHOULD** クラッシュや再起動後にポーリングを
  再開できるよう、タスクIDを永続ストレージに保存することが推奨されます。」

「無効または存在しない `taskId`」の場合、仕様の
[プロトコルエラー](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
には「サーバーは **MUST** このエラーを次の場合に返さなければなりません： `tasks/get`」とあり、これは `-32602`を意味します。
仕様では、別の呼び出し元のタスクに対するエラーは定義されていません。同じ
`-32602` を返すのはラボの
[慣例](../mcp-tasks/README.md#practice-in-this-lab)であり、呼び出し元が他人のタスクの存在を
知ることができないようにしています。また仕様では、クライアントは
を呼び出した後、ポーリングを停止できます。結果が重要であれば、 `tasks/cancel`ポーリングを続けてください。作業は
として完了する可能性があります。 `completed`.

### 障害トレース：カタログが変更されたら知らせてもらう

出典：
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
から取得。 [サブスクリプションのラボ](../../03-GettingStarted/19-subscriptions/README.md)
の公式SDKインメモリストリーム上で取得しました。このストリームでは、
stdioと同じメッセージが送信されます。 `A`, `writer`、および `B` は、1つのサーバーと
1つのボードに接続した3つのクライアント接続です。リクエストIDはSDK独自のもので、マスキングは行われていません。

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

**このトレースが示すこと:** 新しいリッスンストリームには新しいIDと新しい
確認応答が届きますが、見逃した変更は届きません。クライアントが
`Missed during disconnect` 知るにはボードを再読み込みする必要があります。ボードのリビジョンは
0から1に変わっています。

これらの規則は
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
ページに記載されています。

- [確認応答](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  「サーバーは **MUST** 送信しなければなりません。 `notifications/subscriptions/acknowledged` サブスクリプションIDを含む最初のメッセージとして、
  を `_meta` の下で
  `io.modelcontextprotocol/subscriptionId`".
- [正常な切断](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  完了結果を伴わずにトランスポートが切断された場合、「予期しない切断を
  示します。クライアントはこれを、 **MAY** 再接続のきっかけとして扱ってもかまいません。」stdioでは、「クライアントは
  MUST **再送信しなければなりません。** を再確立するには `subscriptions/listen` します。サーバーは再接続をまたいでサブスクリプションの状態を
  保持しません。」
  サーバーはサブスクリプションの状態を保持しません。」

新しいストリームでは見逃した変更が再配信されないため、新しい確認応答の後に再読み込みすることで、クライアントは最新の状態に追いつきます。ラボは1つのリソースの更新をサブスクライブします。
ラボでは、1つのリソースの更新をサブスクライブします。
の `toolsListChanged`, `promptsListChanged`と
`resourcesListChanged` フィルターでも同じリッスンストリーム、確認応答、
復旧が使われますが、このトレースでは検証していません。

### 障害トレース：このリクエストの進捗を教えてもらう

出典： [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
から取得。サブスクリプションのラボの `import_tasks` と `add_task` ツールを、
同じインメモリストリーム上で実行しました。接続 `C` では、リッスンストリームがすでに開いています。
`listen-1` リレーは2つの返信を破棄します。 `import_tasks` の後の
両方の進捗通知に続く結果と、キー付き `add_task`への返信です。SDKの
1秒のタイムアウトにより、その後 `-32001`.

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

**このトレースが示すこと:** 進捗は2/2に達しましたが返信は届かなかったため、
進捗通知は、作業が進行中であることをクライアントに伝えたが、最終的な結果は伝えなかった。クライアントは
インポートの結果を読み取って把握し、書き込みを新しいリクエストとして再試行する
(リクエストID 4であり、3ではない) 同じ操作キーを使って。サーバーはそれを
二度適用しない。

これらのルールは仕様に由来する。

- [変更履歴、重大な変更4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「リクエスト単位の通知（たとえば `notifications/progress` や
  `notifications/message` など）は、関連する
  リクエストのレスポンスストリーム上を流れ、 `subscriptions/listen` ストリーム上ではない。」
- [変更履歴、重大な変更9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「レスポンスストリームが途切れると、処理中のリクエストは失われる。クライアントは <strong>必ず</strong>
  新しいリクエストIDを使って、新しいリクエストとして再送しなければならない。」
- [進捗](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  「進捗通知は、処理完了後に <strong>必ず</strong> 停止しなければならない。」
- [キャンセル](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdioでは、「クライアントは <strong>必ず</strong> リクエストIDを参照する通知を `notifications/cancelled`
  Streamable HTTPでは、「
  SSEレスポンスストリームを閉じることがキャンセルのシグナルとなる。」

これらのインメモリストリームでは、stdioと同様に、リッスン更新と進捗が
1つのチャネルを共有する。 `subscriptionId` また、 `progressToken` 両者を分けておく。
Streamable HTTPでは、進捗は `tools/call` POST自身のSSE
レスポンスストリーム上を流れる。 `-32001` これは仕様のエラーではなく、Python SDKのタイムアウトコードである。
変更履歴では `-32000` は `-32019` 実装依存とされている。
`operation_key` という引数はラボでのエンジニアリング上の慣行であり、プロトコルの
機能ではない。詳しくは [信頼性サイドカーを参照。](../../08-BestPractices/reliability-sidecars/README.md).

## ツールの背後にKafkaまたはPulsarを接続する

標準のMCPサーバーを公開インターフェースとして維持し、内部ではブローカーのコンシューマーを使用する。Kafkaでは、トピックの
パーティションに対する認可、/コンシューマーグループの所有権、オフセットのコミット、重複処理を定義する。Pulsarでは、
サブスクリプションの種類、確認応答、否定応答、および
再配信ポリシーを定義する。モデルが指定したトピックやサブスクリプションを使って
許可リストを回避させてはならない。
内部キューに上限を設け、メモリを無制限に使うのではなく、バックプレッシャーを利用する。

期限とキャンセルを伝播させ、ライフサイクルの
クリーンアップ時にコンシューマーを閉じる。受信確認と処理の成功を分ける。
アプリケーションの不変条件が満たされた後にのみ、安全なチェックポイントを記録する。
MCPもブローカーも、副作用を自動的に厳密な一回限りの処理にするわけではない。
IoTではイベント時刻を使い、遅れて届く測定値を許容する。金融や運用上の

判断では、低レイテンシを正確さと同一視してはならない。古いデータや
順序が入れ替わったデータの扱いを定義する。分析では、リプレイの
バックフィル処理と/インタラクティブなリクエストを分離し、共有クォータを保護する。
制限の検証と証拠

## 合成データの観測イベント生成器を、自分で管理するブローカーに置き換え、

ツールインターフェースには引き続き上限を設ける。重複イベントや順序が入れ替わったイベント、コンシューマーの
障害、期限切れのカーソル、キャンセル、内部キューの満杯をテストする。
リクエストのレイテンシだけでなく、イベントのエンドツーエンドの経過時間も測定する。
ローカルの例で検証できるのはMCPの境界であり、実際の

Kafka
やPulsarとの接続、永続的なリプレイ、クラウドへのデプロイ、スループット、あるいは/完全なイベント処理プラットフォームを実証するものではない。これらは、用意したブローカーを使ってテストする。
障害のトレースにはインメモリトランスポートと疑似クロックを使用している。

実際のネットワーク切断や、Streamable HTTPのレスポンスストリームが進捗の途中で途切れること、あるいは
C
Tasksラボの動作を示すものではない。# 確認とまとめ

## 1つのツール呼び出しからの進捗ストリームは、永続的なブローカーのサブスクリプションですか？

いいえ。それはそのリクエストに属するものです。永続的なリプレイとチェックポイントは、別途
アプリケーションとブローカーで扱う課題です。ローカルの例では、上限付きの
合成バッチを処理するのであり、ライブイベントを処理するのではありません。
サーバーがあなたの

を受け付けました。作業は停止したのでしょうか？ `tasks/cancel`必ずしもそうとは限りません。キャンセルは協調的に行われるため、結果が
重要ならポーリングを続けてください。また、リッスンストリームが切断された場合は、再度リッスンして読み直してください。新しい
ストリームでは、見逃した内容は再生されません。
次の内容

## 前へ

**ウェブ検索:** [次へ](../web-search-mcp/README.md) ·
**リアルタイムウェブ検索:** [リアルタイムウェブ検索](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->