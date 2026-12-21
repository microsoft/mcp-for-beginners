# サブスクリプションと変更イベント

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ポーリングする代わりに、変更を通知で受け取る方法を学びます。クライアントは
`subscriptions/listen` ストリームを開き、関心のある変更を指定して、再取得します
サーバーが変更を通知したときだけデータを取得します。また、
ストリームが終了したときの対処も学びます。見逃したイベントは再送されないためです。

サブスクリプションは、配達通知のようなものだと考えてください。玄関先を
何度も確認するのではなく、通知を待ってから荷物を取りに行きます。もし
スマートフォンの電源が切れていたら、再び使えるようになったときに玄関先を一度確認します。

## 学習目標

- を開き、 `subscriptions/listen` 通知フィルターを指定したストリームを開始する。
- 確認応答されたフィルターとサブスクリプションIDを確認する。
- リソースの `ResourceUpdated` イベントが届いたら再取得し、
  SDKがまずキャッシュ済みのコピーを破棄する理由を理解する。
- 正常な終了とストリームの切断を見分ける。
- ストリームが終了したら再度リッスンし、再取得する。
- 記録したワイヤートレースを使って、リッスン用ストリームと進行状況を報告する別個の呼び出しを
  見分ける。
- 応答を失った書き込みを、アプリケーションレベルの操作キーを使って二重適用せずに再試行する。
  操作キーを使う。

## 前提条件

完了してください： [クライアントのレッスン](../02-client/README.md) および
[ステートレスリクエスト](../17-stateless-core/README.md)。
[キャッシュの演習](../../04-PracticalImplementation/caching/README.md) では
`ttlMs` と `cache_mode`を説明します。このレッスンではこれらを使用します。

| 言語 | ランタイム | 固定SDKバージョン | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonの解答](solution/python/README.md) |

クラウドリソースやモデルの認証情報は不要です。この演習ではstdio
トランスポートのみを使用します。TypeScript版とC版は# ここでは実装されていません。それらが
ないからといって、SDKの制限があることを示すわけではありません。

## サブスクリプションの仕組み

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

クライアントは、以下のフィルターフィールドを使って受け取りたいイベントを選びます。すべて
任意です。省略したフィールドに該当するイベントは届きません。

| フィールド | クライアントが受信するイベント |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` 指定されたURIに対して |

この [サブスクリプション仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
では、次のルールが定められています。

- サーバーは <strong>してはならない</strong> クライアントが要求していない種類の通知を送信することを。
- サーバーは <strong>必ず</strong> 送信しなければなりません `notifications/subscriptions/acknowledged` 最初に。
  フィルターは、サーバーが対応に同意した部分集合です。クライアントは <strong>べきです</strong>
  要求した内容と照合する
- ストリーム上のすべてのメッセージには
  `io.modelcontextprotocol/subscriptionId` 内に `_meta`が含まれます。その値は
  リクエストのJSON-RPC IDです。stdioでは、クライアントは `subscriptions/listen` リクエストのJSON-RPC IDです。stdioでは、クライアントは
  <strong>必ず</strong> これを使って通知をサブスクリプションに対応付けなければなりません。
- クライアントは <strong>複数のサブスクリプションを同時に</strong> 保持できます。
- サブスクリプションを自ら終了するサーバーは <strong>べきです</strong> 元のリクエストに対して
  `subscriptions/listen` 結果で `complete` 応答すること。これは正常な
  終了です。
- stdioで再接続した後、クライアントは <strong>必ず</strong> 再度送信しなければなりません
  `subscriptions/listen` 。サーバーはサブスクリプションの状態を保持しません。

## 演習を実行する

に従ってください： [Python解答のREADME](solution/python/README.md)。クライアントは
サーバーをサブプロセスとして起動し、次の操作を行います。

1. 空のボードを読み取る。
2. の更新をリッスンする。 `board://tasks`.
3. タスクを追加し、イベントを待ってから、もう一度ボードを読み取る。
4. を呼び出し、 `import_tasks` リッスン用ストリームを開いたまま、進行状況コールバックを使う。
   呼び出しとともに進行状況が届き、変更イベントが1つ、
   リッスン用ストリームに届く。
5. を呼び出す。これによりサーバーは、 `drain_subscriptions`開いているすべての
   ストリームを正常に終了する。デプロイ時などに起こり得る動作です。
6. 誰もリッスンしていない間に、もう1つタスクを追加する。
7. 再度リッスンしてから、ボードを2回読み取る。1回はキャッシュから、もう1回は
   を使う。 `cache_mode="refresh"`.

空白を詰めた期待される出力。ボードの `revision` はタスクの
件数です。

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| 出力 | 説明 |
| --- | --- |
| `honored` | サーバーはフィルター全体に対応することを確認しました。要求内容と比較してください。 |
| `board_after_event` | ボードの `ttlMs` は60秒ですが、読み取りでは最新データが返されました。SDKはイベントを渡す前に、キャッシュ済みのボードを破棄しました。 |
| `import_progress` | `[done, total]` の組は `notifications/progress`からのものです。これはサブスクリプションではなく、 `import_tasks` 呼び出しに属します。 |
| `import_event` | バッチによって、リッスン用ストリームに変更イベントが1つ生成されました。 |
| `first_stream_end` | エラーなしでループが終了したため、サーバーは意図的にストリームを閉じました。 |
| `cached_board_revision` | 誰もリッスンしていない間に4つ目のタスクが追加されました。イベントは届かなかったため、キャッシュにはリビジョン3が残っています。 |
| `refetched_board` | 再度リッスンした後に再取得すると、見逃した変更が返されます。 |

## リッスン用ストリームと呼び出しストリームを見分ける

サブスクリプションと進行状況を報告する呼び出しは別々のリクエストであり、それぞれに
独自のメッセージがあります。混同しないでください。

| 知りたいこと | 使用するリクエスト | メッセージに含まれるもの |
| --- | --- | --- |
| 「ボードが変更されたら教えて」 | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`。リッスン用リクエストのIDと同じ |
| 「このリクエストの進行状況を教えて」 | を含む任意のリクエスト `_meta.progressToken` | `params.progressToken`。そのリクエストが送信したトークンと同じ |

実際の通信を記録して確認してください。 `--record` はサーバーを背後で起動し、
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)stdioプロキシを介して
メッセージごとに1つのJSONオブジェクトを書き出します。

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

記録された実行からの次の抜粋では、1つのstdio接続上で2つのストリームが交互に流れる様子を、
メッセージごとに1行にまとめて示しています。

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

チェッカーは、次の場合にトレースを不合格にします。リクエストが `server/discover` 以外なのに
プロトコルバージョン `2026-07-28`がない場合、確認応答にサブスクリプションIDがない場合、
更新がリッスン用リクエストに関連付けられていない場合、進行状況を報告する
呼び出しがリッスンIDを再利用している場合、進行状況にサブスクリプションIDが含まれている場合、または
呼び出しが結果を返さない場合です。完全なトレースの最後の行は、多くの場合、開いたままの
リクエスト `listen-2` に対するエラーです。 `-32000 Connection closed`：クライアントは、リッスンを先に終了せずに
接続を閉じました。

記録ツールはどの言語でも使えます。クライアントが起動するサーバーコマンドの前に配置してください。
：

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## 失われた書き込みを重複させずに再試行する

2026-07-28のトランスポートでは、失われた応答を再開できません。応答が
届かなかった場合、クライアントができるのはリクエストを再送することだけです。再試行は、新しい **リクエストです。新しいJSON-RPC IDを持つ
リクエストです。**. プロトコルでは、
最初の試行がすでに実行されたかどうかをクライアントが判断できません。読み取りなら問題ありませんが、書き込みでは
変更が二重に適用される可能性があります。

`add_task` では、省略可能な `operation_key` 8～128文字の値を受け付けます。
クライアントは意図する変更ごとに1つのキーを作成し、その変更を
再試行するたびに同じキーを送信します。サーバーはキーごとに結果を記録します。
同じキーで再度要求すると `Already applied: <original message>` が返され、再度書き込みや
公開は行われません。

テストでは応答が失われる状況を再現します。記録用リレーが最初の
`add_task` 応答を破棄するため、クライアントは1秒後にタイムアウトして
`MCPError(-32001, "Request 'tools/call' timed out")`を受け取り、SDKは
`notifications/cancelled`を送信します。書き込みはすでに実行済みです。その後、クライアントは再試行します。

| 再試行 | その後のボード | ワイヤー上の更新 | 再試行の応答 |
| --- | --- | --- | --- |
| キーあり `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| キーなし | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDKは、まだ読み取っていない同一イベントをまとめるため、
> リッスン用ストリームから返されたイベントは、 <strong>どちらの</strong> 実行でも1つでしたが、キーなしではサーバーは2つ送信しました。
> イベントは変更ログではなく、再取得を促すヒントとして扱ってください。
> 変更数はデータまたはワイヤーから数え、返されたイベントからは数えないでください。

以下はプロトコルの規則ではなく、エンジニアリング上の実践です。

- タイムアウトや接続切断時は、同じキーで再試行してください。認証または認可の失敗は、黙って
  再試行しないでください。
  `isError: true` は呼び出しが実行されたことを意味します。むやみに再試行しないでください。
- キャンセルはリクエストであり、保証ではありません。サーバーは
  を受け取る前に書き込みを完了する可能性があります。 `notifications/cancelled`.
- このボードにはユーザーが1人しかいないため、キーはボード全体で共有されます。実際のサービスではキーを呼び出し元とツールごとに分け、
  保持期間が過ぎたら期限切れにし、各キーを書き込みと同じトランザクション内に
  保存します。

## ストリームのあらゆる終了方法に対処する

イベントは再送されないため、どのように終了しても同じ復旧手順になります。再度リッスンし、依存するデータを
キャッシュ済みのコピーを迂回して再取得します。違いは、ストリームの終了を知る方法だけです。
です。

| 終了方法 | Python SDKの動作 | 対応方法 |
| --- | --- | --- |
| 正常終了：サーバーが `complete` 結果を送信する | ループは `async for` 正常に終了する | 準備ができたら再度リッスンし、再取得する |
| ストリーム切断：結果がないまま接続に失敗する | ループは例外を発生させる `SubscriptionLost` | 必要なら再接続し、再度リッスンしてから再取得する |
| コードが `async with` ブロックを抜ける | SDKが `subscriptions/listen` リクエストをキャンセルする | イベントが引き続き必要な場合を除き、何もしない |
| 未読イベントが1,024件を超える | SDKはストリームを消失として終了し、例外を発生させる `SubscriptionLost` | イベントを速やかに読み取り、再度リッスンして再取得する |

切断されたクライアントで、 `listen()` を繰り返し呼び出さないでください。
[切断テスト](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) では
復旧手順を示します。

1. サーバーのトランスポート出力が、最後の `SubscriptionLost` 結果を返さずに閉じたことを検知する。
   最終 `subscriptions/listen` 結果。
2. 古いサブスクリプションとクライアントのコンテキストを終了し、タスクをクリーンアップする。
3. 新しい **トランスポートとクライアントを開く。**. 共有レスポンスキャッシュには、
   最新に見えても古いボードが残っている可能性があります。再接続しても最新にはなりません。
4. を再度送信し、新しい確認応答とフィルターを確認する。 `subscriptions/listen` を再度送信し、新しい確認応答とフィルターを確認する。
5. を使ってボードを読み取り、 `cache_mode="refresh"` 見逃した変更を反映する。
6. 以降のイベントには通常どおり対処します。SDKは各イベントを渡す前に該当するエントリーを破棄するため、読み取りに
   は不要です。 `refresh`.

テストでは、接続を置き換える間もボードをメモリに保持します。EOFを発生させるため、最初のストリームに
を注入したり正常終了ツールを呼び出したりする代わりに、SDKのメモリーストリームトランスポートを閉じます。
`SubscriptionLost` を注入したり正常終了ツールを呼び出したりする代わりに、SDKのメモリーストリームトランスポートを閉じます。
続いて、切断中に変更を加え、見逃したイベントが再送されないことを確認し、復旧後に新しい更新を受け取ります。
これは決定論的なトランスポート喪失テストであり、TCP障害やサブプロセス再起動のテストではありません。
ではありません。

本番環境での復旧ループでは、切断を報告し、ジッターを加えた上限付きバックオフを適用し、キャンセルを尊重してください。
認証または認可の失敗を黙って再試行しないでください。
共有キャッシュを再利用する前に認可コンテキストを再検証してください。
共有キャッシュを再利用する前に認可コンテキストを再検証してください。 [キャッシュの分割](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
は再接続後も引き続き適用されます。

> [!TIP]
> 再取得は、 <em>後に</em> 新しいストリームの確認応答が届いてから行ってください。それより前に行うと、再取得後、確認応答の前に行われた変更を
> 見逃すことになります。

## サーバーを理解する

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) は低レベルの `Server` を使用するため、
リッスン用ハンドラーへの参照を保持できます。

- `InMemorySubscriptionBus` は1つのプロセス内でイベントを運びます。 `add_task`
  は `ResourceUpdated(uri="board://tasks")` を公開します。ボードを変更した後に
  を公開します。
- `ListenHandler(bus)` は `subscriptions/listen`を提供します。イベントを
  確認応答し、ストリームごとにフィルターし、各フレームに
  サブスクリプションIDを付与します。 `drain_subscriptions` はその `close()` メソッドを呼び出し、
  すべてのストリームの正常終了を開始しますが、終了を待ちません。
- ボードの結果には `ttlMs: 60000`が含まれます。
  有効期限が切れる前にコピーを削除しますが、見逃したイベントでは削除できません。再リスニング後に更新してください。

`MCPServer` はバスとハンドラーを作成します。ツールから公開するには
`await ctx.notify_resource_updated(uri)` または
`await ctx.notify_tools_changed()`。 `subscriptions=False` をオフに
`subscriptions/listen` してください。

ボードとバスはメモリ内にあるため、サンプルのサブプロセスを再起動すると
タスクは失われます。サーバーの再起動後に状態を復元する必要がある場合は、永続的なアプリケーションストレージを使用してください。
再接続しただけではデータは永続化されません。

メモリ内のバスがイベントを届けられるのは、同じプロセスに接続しているクライアントだけです。
ロードバランサーの背後で複数のレプリカを実行する場合は、 `MCPServer` または
`ListenHandler` 共有の `SubscriptionBus` パブリッシュ／サブスクライブ
サービスを使用して、すべてのレプリカがすべてのイベントを受信できるようにしてください。

## 動作を確認する

から [`solution/python`](solution/python/README.md)、14個のテストを実行してください
`test_subscriptions.py`。実際のSDKクライアントを使用して、次の点を検証します。

- 確認応答にサブスクリプションIDと要求されたフィルターが含まれること。
- 更新イベントによってキャッシュされたボードが無効化され、次の読み取りでサーバーにアクセスすること。
- サブスクリプションがない場合、キャッシュされたボードはTTLが切れるまで古い状態のままであること
  、または更新するまで古い状態のままであること。
- イベントは、フィルターが一致するストリームにのみ届くこと。
- 正常にクローズするとエラーなしでループが終了すること。2回目のリッスンでは新しい
  IDが取得され、再取得すると見逃した変更が返されること。
- トランスポートのEOFによって `SubscriptionLost`が発生します。新しいクライアントとトランスポートが
  新しいIDで再リッスンし、まだキャッシュされているボードを更新しますが、見逃したイベントは再生されず、
  以降の更新は通常どおり受信します。
- からの進行状況通知は `import_tasks` 呼び出しの進行状況トークンを含み、サブスクリプションIDは含みません。一方、変更イベントはリッスンストリームに届きます。
  呼び出しの進行状況トークンを含み、サブスクリプションIDは含みません。一方、変更イベントはリッスンストリームに届きます。
- 返信を失った後の再試行では、新しいJSON-RPC IDが使われます。操作キーがある場合、ボードにはタスクが1つだけ保持され、ワイヤ上の更新も1回だけです。
  返信を失った後の再試行では、新しいJSON-RPC IDが使われます。操作キーがある場合、ボードにはタスクが1つだけ保持され、ワイヤ上の更新も1回だけです。操作キーがない場合、ボードには2つのタスクが保持され、ワイヤ上の更新も2回です。
  返信を失った後の再試行では、新しいJSON-RPC IDが使われます。操作キーがある場合、ボードにはタスクが1つだけ保持され、ワイヤ上の更新も1回だけです。操作キーがない場合、ボードには2つのタスクが保持され、ワイヤ上の更新も2回です。
- トレースチェッカーは、相関付けされていない更新、
  サブスクリプションIDを含む進行状況通知、および次を宣言するリクエストを拒否します。 `2025-11-25`.
- `add_task` 空のタイトルと、8文字未満の操作キーを拒否します。
  文字未満の操作キーを拒否します。 `import_tasks` 空のバッチを拒否します。
- 説明されているクライアントは前述の出力を表示し、その記録された
  stdioトレースはチェッカーに合格します。

## 置き換えるもの

`subscriptions/listen` は `resources/subscribe`,
`resources/unsubscribe`、単独のHTTP GETイベントストリームも置き換えます。HTTPでは、
各リッスンリクエストが独自のレスポンスストリームを取得し、クライアントは
それを閉じてキャンセルします。それ以前のプロトコルバージョンで接続がネゴシエートされた場合、
Python SDKは `ListenNotSupportedError` を送出し、以前の
`subscribe_resource()` APIを案内します。
[2026-07-28の変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
および [2026-07-28の変更点](../../01-CoreConcepts/mcp-2026-07-28.md).

## ソースの出典

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`、および
  `src/mcp/server/mcpserver/context.py`.
- トランスポート喪失のフィクスチャでは
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Subscriptions仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

次に戻る： [モジュールの学習パス](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->