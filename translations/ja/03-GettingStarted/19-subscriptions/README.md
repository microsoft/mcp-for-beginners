# サブスクリプションと変更イベント

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ポーリングする代わりに、変更を通知で受け取る方法を学びます。クライアントは
`subscriptions/listen` ストリームを開き、関心のある変更を指定して、
サーバーから変更が報告されたときだけデータを再取得します。また、
ストリームが終了したときの対処方法も学びます。見逃したイベントは再送されないためです。

サブスクリプションは配達通知のようなものだと考えてください。玄関先を
何度も確認するのではなく、メッセージを待ってから荷物を取りに行きます。もし
スマートフォンの電源が切れていたなら、再び使えるようになった時に玄関先を一度確認します。

## 学習目標

- 通知フィルターを指定して `subscriptions/listen` ストリームを開く。
- 確認応答されたフィルターとサブスクリプションIDを確認する。
- リソースの再取得を行うのは、 `ResourceUpdated` イベントを受け取ったときであり、またその理由として
  SDKがまずキャッシュされたコピーを破棄することを理解する。
- 正常な終了とストリームの切断を見分ける。
- ストリームが終了したら再度待ち受け、再取得する。
- 待ち受けストリームと、進行状況を報告する別個の呼び出しを、
  記録したワイヤートレースを使って見分ける。
- アプリケーションレベルの操作キーを使い、返信を失った書き込みを二重に適用せず再試行する。
  操作キーを使う。

## 前提条件

まず [クライアントのレッスンを完了し、](../02-client/README.md) さらに
[ステートレスなリクエスト](../17-stateless-core/README.md)を読んでください。
[キャッシュのラボ](../../04-PracticalImplementation/caching/README.md) では、
`ttlMs` と `cache_mode`について説明しており、このレッスンでも使用します。

| 言語 | ランタイム | 固定するSDK | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonの解答](solution/python/README.md) |

クラウドリソースやモデルの認証情報は必要ありません。このラボで使うのはstdio
トランスポートだけです。TypeScript版とC版は# ここでは実装されていませんが、
これはSDKの制約を示すものではありません。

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

クライアントは、次のフィルターフィールドを使って受け取りたいイベントを選びます。すべて
省略可能で、省略したフィールドに対応するイベントは受信しません。

| フィールドをフィルター | クライアントが受信するイベント |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` 指定されたURIについて |

この [サブスクリプション仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
では、次のルールが定められています。

- サーバーは **してはならず、** クライアントが要求していない種類の通知を送信してはなりません。
- サーバーは <strong>必ず</strong> 最初に `notifications/subscriptions/acknowledged` 送信しなければなりません。
  フィルターは、サーバーが受け入れたサブセットです。クライアントは **すべきであり、**
  要求した内容と比較してください。
- ストリーム上のすべてのメッセージには、
  `io.modelcontextprotocol/subscriptionId` が `_meta`含まれます。その値は、
  リクエストのJSON-RPC IDです。stdioでは、クライアントは `subscriptions/listen` リクエストのJSON-RPC IDです。stdioでは、クライアントは
  <strong>必ず</strong> このIDを使って通知をサブスクリプションに対応付けます。
- クライアントは <strong>複数のサブスクリプションを同時に</strong> 保持できます。
- サーバーがサブスクリプションを終了する場合、 <strong>元の</strong> リクエストに対して
  `subscriptions/listen` 結果を `complete` 返すべきです。これは正常な
  終了です。
- stdioでは、再接続後にクライアントは <strong>必ず</strong> 再度送信しなければなりません。
  `subscriptions/listen` サーバーはサブスクリプションの状態を保持しません。

## ラボを実行する

次の手順に従ってください。 [Python解答のREADME](solution/python/README.md)。クライアントは
サーバーをサブプロセスとして起動し、次の処理を行います。

1. 空のボードを読み取る。
2. 更新を待ち受ける対象として `board://tasks`.
3. タスクを追加し、イベントを待ってから、もう一度ボードを読み取る。
4. 進行状況コールバックを指定して `import_tasks` 呼び出しを行う一方、待ち受けストリームは開いたままにします。
   進行状況は呼び出しとともに届き、変更イベントは
   待ち受けストリームに届きます。
5. 次を呼び出す。 `drain_subscriptions`これにより、サーバーはすべての
   開いているストリームを正常に終了します。デプロイ中などに行われる処理です。
6. 誰も待ち受けていない間に、別のタスクを追加する。
7. もう一度待ち受けてから、ボードを2回読み取る。1回目はキャッシュから、もう1回は
   を使って読み取る。 `cache_mode="refresh"`.

空白を詰めた期待出力です。ボードの `revision` はタスクの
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

| 出力 | 内容 |
| --- | --- |
| `honored` | サーバーはフィルター全体を受け入れました。要求内容と比較してください。 |
| `board_after_event` | ボードの `ttlMs` 有効期間は60秒ですが、読み取り結果は最新でした。SDKはイベントを渡す前に、キャッシュされたボードを破棄しました。 |
| `import_progress` | `[done, total]` の組は `notifications/progress`からのものです。これらは `import_tasks` 呼び出しに属し、サブスクリプションには属しません。 |
| `import_event` | バッチ処理によって、待ち受けストリームに変更イベントが1つ生成されました。 |
| `first_stream_end` | エラーなくループが終了したため、サーバーは意図的にストリームを閉じました。 |
| `cached_board_revision` | 誰も待ち受けていない間に4つ目のタスクが追加されました。イベントは届かなかったため、キャッシュには依然としてリビジョン3が保持されています。 |
| `refetched_board` | 再び待ち受けてから再取得すると、見逃した変更を取得できます。 |

## 待ち受けストリームと呼び出しストリームを見分ける

サブスクリプションと進行状況を報告する呼び出しは別々のリクエストであり、それぞれに
独自のメッセージがあります。混同しないでください。

| 知りたいこと | 指定する内容 | メッセージに含まれるもの |
| --- | --- | --- |
| 「ボードが変更されたら教えて」 | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`。待ち受けリクエストのIDと同じです |
| 「このリクエストの進行状況を教えて」 | を含む任意のリクエスト `_meta.progressToken` | `params.progressToken`。そのリクエストが送信したトークンと同じです |

実際の通信を記録して確認しましょう。 `--record` はサーバーを背後で実行し、
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)stdioプロキシを介して
メッセージごとに1つのJSONオブジェクトを書き出します。

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

記録した実行からの次の抜粋では、stdio接続1つで交互に流れる2つのストリームを、
メッセージごとに1行にまとめています。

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

チェッカーは、 `server/discover` 以外のリクエストに
プロトコルバージョン `2026-07-28`がない場合、確認応答にサブスクリプションIDがない場合、
更新イベントが待ち受けリクエストに関連付けられていない場合、進行状況を報告する
呼び出しが待ち受けIDを再利用している場合、進行状況にサブスクリプションIDが含まれている場合、または
呼び出しが結果を返さない場合、トレースを不合格にします。完全なトレースの最後の行は、多くの場合、開いたままの
リクエストに対するエラーです。 `listen-2` これは、 `-32000 Connection closed`待ち受けを終了せずに、クライアントが
接続を閉じたことを意味します。

記録ツールはどの言語でも使えます。クライアントが起動するサーバーコマンドの前に配置してください。
クライアントが起動するサーバーコマンドの前に配置してください。

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## 返信を失った書き込みを重複させずに再試行する

2026-07-28版のトランスポートでは、失われた応答を再開できません。返信が
届かない場合、クライアントにできるのはリクエストを再送することだけであり、再試行は **新しい
JSON-RPC IDを持つリクエストです。**. プロトコルでは、
最初の試行がすでに実行されたかどうかをクライアントに知らせることはできません。読み取りなら問題ありませんが、書き込みでは
変更が2回適用される可能性があります。

`add_task` は省略可能な `operation_key` 8～128文字のキーを受け付けます。
クライアントは、実行しようとする変更ごとにキーを1つ作成し、その変更を再試行するたびに同じキーを送信します。
サーバーは各キーの結果を記録します。
同じキーで再度リクエストすると、 `Already applied: <original message>` の結果が返され、書き込みも再
公開も行われません。

テストでは返信の喪失をシミュレートします。記録用リレーが最初の
`add_task` 応答を破棄するため、クライアントは1秒後にタイムアウトし、
`MCPError(-32001, "Request 'tools/call' timed out")`を受け取ります。その後、SDKは
`notifications/cancelled`を送信します。書き込みはすでに行われています。そこでクライアントは再試行します。

| 再試行 | その後のボード | 通信上の更新 | 再試行への返信 |
| --- | --- | --- | --- |
| キーあり `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| キーなし | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDKは、まだ読み取っていない同一イベントをまとめるため、
> 待ち受けストリームからは1つのイベントだけが返されました。 <strong>どちらの</strong> 実行でも、サーバーはキーなしで2つのイベントを送信しました。
> イベントは変更ログではなく、再取得を促すヒントとして扱ってください。
> 変更数は、返されたイベント数ではなく、データか通信内容から数えてください。

これらはプロトコルの規則ではなく、エンジニアリング上の実践です。

- タイムアウトや接続切断を再試行する場合は、同じキーを使ってください。認証または認可の失敗を黙って再試行しないでください。ツールの結果が
  を示しているなら、呼び出しは実行済みです。むやみに再試行しないでください。
  `isError: true` を示しているなら、呼び出しは実行済みです。むやみに再試行しないでください。
- キャンセルはリクエストであり、保証ではありません。サーバーは
  を受け取る前に書き込みを完了する場合があります。 `notifications/cancelled`.
- このボードにはユーザーが1人しかいないため、キーはボード全体で共有されます。実際のサービスでは、
  キーを呼び出し元とツールの単位でスコープし、保持期間の経過後に期限切れにし、
  各キーをその書き込みと同じトランザクションに保存します。

## ストリームのあらゆる終了方法に対処する

イベントは再送されないため、どのように終了しても復旧方法は同じです。再度待ち受けてから、依存するデータをキャッシュされたコピーを使わずに再取得します。
違いは、ストリームの終了をどう知るかだけです。
違いは、ストリームの終了をどう知るかだけです。

| 終了方法 | Python SDKの動作 | 行うこと |
| --- | --- | --- |
| 正常終了：サーバーが `complete` 結果を送信する | すると、 `async for` ループは通常どおり終了する | 準備ができたら再度待ち受け、その後に再取得する |
| ストリーム切断：結果が返らずに接続が失敗する | ループは例外を発生させる `SubscriptionLost` | 必要に応じて再接続し、再度待ち受けてから再取得する |
| コードが `async with` ブロックを抜ける | SDKは `subscriptions/listen` リクエストをキャンセルする | イベントがまだ必要でなければ、何もしない |
| 未読イベントが1,024件を超える | SDKはストリームを喪失したものとして終了し、例外を発生させる `SubscriptionLost` | イベントを速やかに読み取り、再度待ち受けてから再取得する |

切断されたクライアントで `listen()` を繰り返し呼び出さないでください。
[接続切断のテスト](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) では、
復旧手順を実演します。

1. サーバーのトランスポート出力が、最後の `SubscriptionLost` を返さずに閉じることを確認します。
   最後の `subscriptions/listen` 結果を返さずに閉じることを確認します。
2. 古いサブスクリプションとクライアントのコンテキストを残し、タスクがクリーンアップされるようにします。
3. 新しい **トランスポートとクライアントを作成する。**. 共有レスポンスキャッシュには、
   新しそうに見えるが古いボードが残っている場合があります。再接続しても最新になるわけではありません。
4. を再度送信し、新しい確認応答とフィルターを確認する。 `subscriptions/listen` を再度送信し、新しい確認応答とフィルターを確認する。
5. ボードを `cache_mode="refresh"` で読み取り、見逃した変更を反映する。
6. 以降のイベントは通常どおり処理します。SDKは各イベントを渡す前に対応するキャッシュ項目を破棄するため、これらの読み取りでは
   は必要ありません。 `refresh`.

このテストでは、接続を置き換えている間もボードをメモリ内に保持します。SDKのメモリーストリームトランスポートを閉じてEOFを発生させ、
を注入したり、最初のストリームで正常終了ツールを呼び出したりすることはありません。
`SubscriptionLost` を注入したり、最初のストリームで正常終了ツールを呼び出したりすることはありません。
次に、切断中に変更を加えて、見逃したイベントが再送されないことを確認し、復旧後に新しい更新イベントを受信します。
これは決定論的なトランスポート喪失テストであり、TCP障害やサブプロセス再起動のテストではありません。
これは決定論的なトランスポート喪失テストであり、TCP障害やサブプロセス再起動のテストではありません。

本番環境での復旧ループでは、切断を報告し、ジッターを加えた上限付きバックオフを適用し、キャンセルに従う必要があります。
認証または認可の失敗を黙って再試行しないでください。
共有キャッシュを再利用する前に、認可コンテキストを再検証してください。
。 [キャッシュの分割](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
は再接続後も必要です。

> [!TIP]
> 再取得は、 <em>後に</em> 新しいストリームが確認応答されてから行い、それより前には行わないでください。再取得と確認応答の間に変更があると、
> 見逃してしまいます。

## サーバーの仕組みを理解する

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) は低レベルの `Server` を使うため、
待ち受けハンドラーへの参照を保持できます。

- `InMemorySubscriptionBus` はイベントを単一プロセス内で受け渡します。 `add_task`
  は `ResourceUpdated(uri="board://tasks")` を発行し、
  ボードを変更します。
- `ListenHandler(bus)` は `subscriptions/listen`を提供します。ストリームごとにイベントをフィルターし、各フレームに
  確認応答を送信し、ストリームごとにイベントをフィルターし、各フレームに
  サブスクリプションIDを付与します。 `drain_subscriptions` はその `close()` メソッドを呼び出し、
  すべてのストリームを正常に終了させますが、終了を待ちません。
- ボードの結果には `ttlMs: 60000`。配信された更新イベントはクライアントの
  コピーを期限切れ前に無効化しますが、取りこぼしたイベントでは無効化できません。再リッスン後に更新してください。

`MCPServer` がバスとハンドラーを作成します。ツールから公開するには
`await ctx.notify_resource_updated(uri)` または
`await ctx.notify_tools_changed()`。を渡して `subscriptions=False` を無効にするには
`subscriptions/listen` してください。

ボードとバスはメモリ上にあります。サンプルのサブプロセスを再起動すると、その
タスクは失われます。状態を
サーバーの再起動後にも復元する必要がある場合は、永続的なアプリケーションストレージを使用してください。再接続するだけではデータは永続化されません。

メモリ上のバスがイベントを配信できるのは、同じプロセスに接続されたクライアントだけです。
ロードバランサーの背後で複数のレプリカを実行する場合は、 `MCPServer` または
`ListenHandler` 共有パブリッシュ・サブスクライブ `SubscriptionBus` サービスを基盤とする
ものを渡すことで、すべてのレプリカがすべてのイベントを受信できるようにしてください。

## 動作を確認する

次の場所から [`solution/python`](solution/python/README.md)、14個のテストを実行してください。これらのテストでは実際のSDKクライアントを使用し、次のことを確認します。
`test_subscriptions.py`。

- 確認応答にはサブスクリプションIDと、要求されたフィルターが含まれます。
- 更新イベントによってキャッシュされたボードが無効化されるため、次の読み取りではサーバーにアクセスします。
- サブスクリプションがない場合、キャッシュされたボードはTTLの期限が切れるまで古い状態のままです
  。または、更新してください。
- イベントは、フィルターに一致するストリームにのみ届きます。
- 正常にクローズすると、ループはエラーなしで終了します。2回目のリッスンでは新しい
  IDが割り当てられ、再取得すると取りこぼした変更が返されます。
- トランスポートのEOFが発生すると、 `SubscriptionLost`が送出されます。新しいクライアントとトランスポートが
  新しいIDで再リッスンし、まだキャッシュされているボードを更新します。取りこぼしたイベントの再生は受けず、
  その後の更新は通常どおり受信します。
- からの進捗通知には `import_tasks` 呼び出しの進捗トークンが含まれ、
  サブスクリプションIDは含まれません。一方、その変更イベントはリッスンストリームに届きます。
- 応答を失った後の再試行では、新しいJSON-RPC IDが使用されます。操作キーを指定すると、ボードにはタスクが1つ保持され、ワイヤー上には更新が1つ送信されます。
  キーを指定しない場合、ボードにはタスクが2つ保持され、ワイヤー上には更新が2つ送信されます。
  ボードにはタスクが2つ保持され、ワイヤー上には更新が2つ送信されます。
- トレースチェッカーは、相関付けされていない更新、サブスクリプションIDを含む進捗通知、および
  を宣言するリクエストを拒否します。 `2025-11-25`.
- `add_task` 空白のみのタイトルと、8文字未満の操作キーを拒否します。
  は `import_tasks` 空のバッチを拒否します。
- ドキュメントに記載されたクライアントは前述の出力を表示し、記録された
  stdioトレースはチェッカーに合格します。

## 置き換えるもの

`subscriptions/listen` を置き換えます `resources/subscribe`,
`resources/unsubscribe`、および単独のHTTP GETイベントストリームです。HTTPでは、
各リッスンリクエストに専用の応答ストリームが割り当てられ、クライアントはそれを
閉じることでキャンセルします。以前のプロトコルバージョンでネゴシエートされた接続では、
Python SDKは `ListenNotSupportedError` を送出し、旧バージョンの
`subscribe_resource()` APIを案内します。次を参照してください。
[2026-07-28の変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
および [2026-07-28に変更された内容](../../01-CoreConcepts/mcp-2026-07-28.md).

## ソースの出典

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`、および
  `src/mcp/server/mcpserver/context.py`.
- トランスポート喪失のフィクスチャでは、
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Subscriptions仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

次に戻る： [モジュールの学習パス](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->