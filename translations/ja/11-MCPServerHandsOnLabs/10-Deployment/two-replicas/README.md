# 同じ呼び出しを2つの実際のレプリカで実行する

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この選択科目では [ラボ10「デプロイ戦略」](../README.md)。まず
2つのMCPサーバーを別々のオペレーティングシステムプロセスとして起動し、ラウンドロビンプロキシを
その前段に置いて、両方に1つの共有ストアを使わせます。次に、片方を意図的に
停止させ、呼び出し元に気づかれないことを確認します。

係員が2人いて、荷物棚が1つあるクロークを想像してください。引換券の番号は
係員の記憶ではなく棚に記録されているため、どちらの係員でもあなたの
コートを取り出せます。それでも係員は、その引換券があなたのものか確認します。片方の係員が
休憩に入っても、もう片方は同じ棚を使って作業を続けます。

ローカルでの作業には45～60分を見込んでください。Azureの作業は任意です。

## 学習内容

- 2026-07-28版サーバーでセッションアフィニティが不要な理由と、その代わりとなるもの。
- サーバーが発行したハンドルを、それを作成した呼び出し元に
  すべてのレプリカで紐付ける方法。
- レプリカがコミット後に停止した場合に安全に再試行する方法：新しいJSON-RPC
  `id`、同じアプリケーション操作キーを使い、副作用を重複させない。
- W3C `traceparent` を使って `_meta` 異なるレプリカ間のスパンを
  関連付ける方法。
- コールド／ウォームレイテンシ、レプリカごとの呼び出し数、ストアの
  操作数を測定し、その件数からコスト <em>の見積もり</em>.
- を作成する方法。長時間の `subscriptions/listen` ストリームとサーバーレスの実行時間制限が
  相反する理由。

## 前提条件

- 「 [ステートレスなリクエストと明示的なハンドル](../../../03-GettingStarted/17-stateless-core/README.md).
  」を完了していること。このラボでは、プロセス内のレプリカを実際のプロセスに移します。
- 「 [サブスクリプションと変更イベント](../../../03-GettingStarted/19-subscriptions/README.md)
  」を読んでおくこと。このラボの後半にある比較表で対比します。
- CPython 3.13.17 (（コースの対象バージョン）) および `mcp==2.3.0`。以下の記録済み実行結果では
  Windows上のCPython 3.13.14を使用しました。
- ローカルでの作業にはDocker、クラウドアカウント、モデルAPI、認証情報は不要です。

## 構成要素の概要

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| ファイル | 役割 |
| --- | --- |
| `server.py` | 1つのレプリカ。JSONレスポンスを返すステートレスなStreamable HTTP。ツール `MCPServer` 、および `create_basket`, `add_item`。ベアラートークンをプリンシパルに対応付け、 `view_basket`と `x-replica` レスポンスヘッダーを追加し、 `x-replica-pid` を公開します。 `/healthz`. |
| `balancer.py` | 小規模なラウンドロビンリバースプロキシ。呼び出し元を特定のレプリカに固定しません。接続できない場合は、次のレプリカを試します。リクエスト送信後にレプリカが停止した場合は、ツールの処理がコミットされたかどうか判断できないため、 `502` を `x-upstream-error: after-send`とともに返します。 |
| `fleet.py` | 両方のレプリカとロードバランサーをエフェメラルなループバックポートで起動し、 `/healthz` を期限付きで待機し、レプリカを停止または再起動します。 |
| `client.py` | シナリオを実行し、各リクエストを処理したレプリカを記録して、安全に再試行し、測定結果を出力します。 |
| `cost_estimate.py` | 測定した件数から、ラベル付きのコスト見積もりを作成します。 |
| `test_two_replicas.py` | 不変条件を検証する7つのテスト。 |
| `Dockerfile`, `../infra/` | 任意のAzure Container Appsへのデプロイ。コース作成者は実行していません。 |

ロードバランサーはクライアント側のラウンドロビンではなく、別プロセスです。クライアント側で
レプリカを自分で選ぶこともできますが、その場合クライアントがレプリカを認識することになり、これは実際のロードバランサーが隠すものです。プロキシを使えば、
クライアントからはAzureで使う場合と同じように、1つのURLだけが見えます。
—

## 実行する

リポジトリのルートから実行します。

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOSまたはLinuxでは、 `python3` が `python` PATHにない場合に使います。

### 予想される出力

プロセスID、ポート、トレースID、実行時間は実行ごとに異なります。レプリカの
順序は `B`から始まる場合があります。これは記録済みの実行結果です。

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

各 `[A#9:502 -> B#10:200]` 履歴には、レプリカ、JSON-RPC `id`、および
各試行のHTTPステータスが記録されます。プロセスを停止したときのWindowsの終了コードは
`1`です。終了コード `70` は、レプリカが
コミットした後にクラッシュさせるテストフックによるものです。

## セッションアフィニティが不要な理由

仕様では、MCPはステートレスなプロトコルとされています。「
[ステートレス性](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
サーバーは **SHOULD NOT** クライアントに同じ接続または
プロセスの再利用を要求してはならず、リクエストをまたぐ状態は、クライアントが各リクエストで渡す明示的な **MUST** 識別子で参照しなければならない」とされています。
Streamable HTTPトランスポートでは
[プロトコルレベルのセッションが](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
なくなったため、ルーティングに使う `Mcp-Session-Id` ものはありません。

そのため、コードで行うべきことは2つです。

1. **状態をプロセスの外に保つ.** 両方のレプリカが同じSQLiteファイルを開きます。
   各ツール呼び出しは個別の短いトランザクションを開き、書き込みには
   `BEGIN IMMEDIATE`を使うため、2つのプロセスが書き込みの途中で交錯することはありません。
2. **ハンドルの利用を毎回認可する.** `create_basket` は予測不能な
   を返し、 `basket_id`ストアはそれを所有するプリンシパルを
   記録します。 `view_basket` は `add_item` バスケットと <em>その</em> 所有者を照合します。bobには、他人のバスケットについても、存在しない
   バスケットについても同じ `Basket unavailable` 応答が返るため、エラーによってハンドルが
   実在するかどうかが明らかになることはありません。
   —

両方の役割をコードとデータで担うため、Azure Container Appsの
[セッションアフィニティ](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
設定は既定値のままにします。 `none`.

## レプリカを入れ替えても状態を維持する

`fleet.kill("A")` によってレプリカAのプロセスが終了します。ロードバランサーの接続試行が
失敗するため、リクエストはBに送られ、Bはストアからバスケットを読み込みます。
`fleet.restart("A")` は新しいプロセスIDと新しいポートでプロセスを再起動し、ロードバランサーには新しいアドレスが通知されます。再起動したAは、作成時に一度も見ていない
バスケットを処理します。これがスケールアウトの特性です。どのレプリカも
何も所有しません。
—

## 副作用を重複させずに再試行する

危険なのは、レプリカが処理をコミットした後、応答を返す前に
停止するケースです。テストフックは `cheese` 呼び出しでまさにこれを行います。

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

次の2つのルールにより、安全に再試行できます。

- **試行ごとに新しいJSON-RPC `id` を使う.** は `id` レスポンスを
  リクエストとだけ対応付けます。仕様では、送信側がまだ応答を待っている他のリクエストとは異なる必要がありますが、処理が
  すでに実行されたかどうかについては何も定めていません。SDKは試行ごとに新しい
  を割り当てるため、 `id` 重複の検出に
  を `id` 使わないでください。
- **同じ意図には同じ操作キーを使う.** `add_item` は
  `create_basket` を必須にし、 `operation_key`を保存します。ストアは各キーをプリンシパルごとに、引数のフィンガープリントと結果とともに、変更と同じ
  トランザクション内に保存します。同じ引数で再度呼び出すと、
  保存済みの結果が
  とともに返されます。引数が `replayed: true`異なる *場合は、* で
  拒否されます。 `Operation key already used for a different request`.

`client.py` は、読み取り専用ツール、または操作キーを伴う呼び出しのみ再試行します。
キーとバスケットには有効期限があるため、ストアのサイズは上限内に保たれます。

## レプリカ間のトレースを関連付ける

仕様では `traceparent`, `tracestate`と `baggage` キーを
で [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context用に予約しています。 `client.py` は操作全体で1つのトレースIDを、各試行で新しいスパンIDを送信します。 `cheese`
：

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

ロードバランサーは転送したトレースIDをログに記録し、各レプリカはJSON形式のログ行を出力します。
`tool_call` そこには `trace_id`, `parent_span_id`, `jsonrpc_id`と
`operation_key`が含まれます。予想される出力では、レプリカAはコミットした
試行を、レプリカBは再実行を記録しており、どちらもトレースID
`ba68082fee58d280957fa593d06a6a0d`に紐付いています。このIDを検索すると、両方のスパンが見つかります。
不正な形式の `traceparent` は無視され、レプリカは新しいトレースを開始します。

このラボではOpenTelemetryのスパンをエクスポートせず、ログ行を書き出すため、コレクターがなくても
内容を確認できます。フィールド名は、エクスポーターが送信するものと
一致しています。

## レイテンシ、呼び出し数、ストア操作数を測定する

レイテンシ表には、レプリカ <em>プロセス</em>, ごとに1行があり、再起動したレプリカには
新しい行が追加されます。

- **起動時間（ms）**: プロセスの起動から、健全な状態になるまでの時間。 `/healthz`.
- **コールド（ms）**: そのプロセスが処理した最初のMCPリクエスト。
- **ウォームp50（ms）**: 残りのリクエストの中央値。
- <strong>リクエスト数</strong> および <strong>ストア操作数</strong>: は、クライアント、各レプリカの
  ルート、ログ行から `/stats` 数えます。テストでは、
  これら3つが一致することを確認します。

これは1台のマシンで測定したループバックの値です。インタープリターの起動など、時間の使われ方を把握するのに役立ちますが、クラウドのレイテンシではありません。
テストで確認するのは時間のしきい値ではなく、不変条件です。両方のレプリカがリクエストを処理し、状態が維持されることを確認します。
—

## 測定値からコストを見積もる

`cost_estimate.py` は、エンジニアリング上の実践としてラベル付けされた <strong>見積もり</strong>, です。
請求額でも、価格表でも、プロトコル要件でもありません。

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

コースでは価格情報を提供しません。価格は変動し、リージョンや通貨にも左右されるためです。
をコピーして `prices.example.json` に `prices.json`、リンク先のAzure料金ページから単価を入力し、次を実行します。
—

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

この見積もりでは、 `infra/main.bicep`に合ったvCPUとメモリのサイズを使用します。
月ごとの無料枠はサブスクリプション内のすべてのアプリで共有されるため、見積もりから差し引きません。アプリの負荷が高い場合、線形スケーリングはコンピューティングコストを過大評価し、
がアイドル状態のレプリカを稼働させ続ける場合には
過小評価するため、デプロイする場合は実際の数値と比較してください。 `minReplicas` —
—

## 長時間のストリームとホスティングの制限

短いツール呼び出しなら、ほとんどのホストで問題ありません。 `subscriptions/listen` ストリームは
異なります。レスポンスを開いたままにする1つのリクエストだからです。

| 項目 | `subscriptions/listen` (プロトコル) | Azure Container Apps | Azure Functions、HTTPトリガー |
| --- | --- | --- | --- |
| 1つのリクエストはどれくらい続けられるか？ | プロトコル上の上限はありません。クライアントがキャンセルするか、サーバーが終了するか、トランスポートが閉じるまでストリームは開いたままです。 | イングレスの [リクエストタイムアウトは240秒](https://learn.microsoft.com/azure/container-apps/ingress-overview)です。課金対象の専用ワークロードプロファイルで実行されるPremiumイングレスでは、 [リクエストのアイドルタイムアウトは4～30分](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (（既定値は4分）です。). | HTTPトリガーの関数は、すべてのプランで [230秒以内に](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) 応答する必要があります。それを過ぎると、呼び出し元には `502` が返されますが、関数の実行は続きます。 |
| 個別の実行時間制限 | ありません。 | イングレスによるリクエストごとの制限はありません。スケールインまでレプリカは実行されます。 | 関数のタイムアウト：従量課金プランでは既定値5分、最大10分。Flex従量課金、Premium、Dedicatedでは既定値30分。 |
| ストリームが予期せず終了したらどうなるか？ | トランスポートが [完了結果を返さずに閉じます](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)。クライアントは再接続し、再度 `subscriptions/listen` 送信し、現在の状態を取得する必要があります。失われた通知は再送されないためです。 | プロトコル上のルールは同じです。スケールインや新しいリビジョンによって、開いたままのストリームが終了する場合もあります。 | プロトコル上のルールは同じですが、より頻繁に発生します。 |
| このラボへの適合性 | 使用しません。このラボのツール呼び出しは短時間です。 | 短い呼び出しには適しています。長時間のストリームでは、再接続して状態を再取得するクライアントが必要です。 | 短い呼び出しには適しています。長時間のリッスンストリームはHTTPの制限に適合しません。 |

ホスティングの制限はプラットフォーム上の事実です。頻繁な再接続を許容するかどうかは
エンジニアリング上の判断であり、プロトコル要件ではありません。240秒の
Container Appsの制限によって、イベントを送り続けるストリームが切断されるかどうかは
ここでは検証していません。依存する前に、ご自身のデプロイ環境でテストしてください。

## 任意：予算を抑えてAzure Container Appsにデプロイする

> [!IMPORTANT]
> **未検証のデプロイ.** コース作成者は、
> `infra/main.bicep` をBicep CLI 0.49.2でコンパイルしてlintを実行しましたが、イメージのビルドは行っていません。また
> デプロイします。手順では課金対象のリソースが作成されます。Basic
> コンテナーレジストリ、ストレージアカウント、Log Analytics ワークスペース、および
> Container Apps が作成されます。予算はアラートを送信しますが、支出を止めることはなく、コスト
> データの反映には8～24時間かかる場合があります。完了したら、すべて削除してください。

`infra/main.bicep` デプロイを小規模に保つには:

- `minReplicas: 0` デフォルトでは [ゼロまでスケール](https://learn.microsoft.com/azure/container-apps/scale-app)
  するため、アイドル時に使用料金はかかりません。
- `maxReplicas: 2`テンプレートで許可される最大値です。
- セッションアフィニティ `none`、単一リビジョンモード、およびレプリカあたり0.25 vCPU、0.5 GiBの
  設定です。
- Log Analytics の日次取り込み上限と30日間の保持期間。
- 月次予算を設定し、実際のコストの50%と90%、および
  予測コストの100%でアラートを送信します。
- マネージドIDでイメージを取得し、ランダムなベアラートークンを
  シークレットとして渡します。サーバーは、公開用フィクスチャ
  トークンを使ってループバック以外で起動することを拒否します。

> [!WARNING]
> テンプレートは SQLite ファイルを Azure Files 共有からマウントします。これにより
> この演習の可動要素を1つに抑えられますが、ネットワークファイルシステム上の SQLite が
> 安全なのは低並行性の場合に限られます。詳しくは
> [SQLite 独自のガイダンス](https://www.sqlite.org/useovernet.html)を参照してください。実際の
> トラフィックには、同じストア契約をマネージドデータベースに実装してください。

PowerShell 7 と Azure CLI を使ってデプロイします。 `az acr build` イメージを
Azure 上でビルドするため、Docker は不要です:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

スクリプトは MCP URL を出力し、 `TWO_REPLICAS_TOKEN` および
`TWO_REPLICAS_BOB_TOKEN` を出力せずに PowerShell セッションに設定します。

ウォーム状態のレプリカ2つを計測するには、計測中だけ最小レプリカ数を増やします:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

コールドスタートを計測するには、アプリがゼロまでスケールしたことを確認してから待ちます。スケールインは
クールダウン後に行われるため、
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
で確認してください。その後、クライアントを再実行します。最初のリクエストにはレプリカの起動時間が含まれます。

レプリカ名は `CONTAINER_APP_REPLICA_NAME` 環境変数から取得します。
ストア操作とトレースの相関情報は、
[Log Analytics のコンソールログから取得します:](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Azure ポータルで実際のコストを計測します。 **Cost Management** > **の
Cost analysis**, を開き、スコープをリソースグループに設定し、 **Meter**, でグループ化して、
日単位の粒度を使用します。結果を `cost_estimate.py` 出力と比較して、
前提を調整してください。データの到着まで1日かかる場合があります。

すべて削除します:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

2つ目のコマンドは、削除が完了すると `false` を出力します。

## 検証

からテストを実行します。 `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

期待される結果: `7 passed`。各テストではレプリカのペアがそれぞれ起動するため、
テスト一式には1～2分かかります。 `-s` を追加すると、レイテンシーの表が表示されます。

| 評価項目 | テスト |
| --- | --- |
| 呼び出しが2つのプロセス間で交互に行われ、片方のレプリカで取得したハンドルがセッションヘッダーなしでもう片方で機能する | `test_calls_alternate_and_handle_works_on_both_replicas` |
| 別のプリンシパルは両方のレプリカで拒否され、トークンのないリクエストは `401` | `test_other_principal_is_denied_on_either_replica` |
| ハンドルを作成したレプリカを停止し、もう一方で作業を続けてから再起動する。両方で同じ状態を読み取れ、bob は引き続き拒否される | `test_recycling_a_replica_preserves_authorized_state` |
| コミット後のクラッシュを新しい JSON-RPC と `id` 同じ操作キーで再試行しても項目が重複せず、異なる引数でキーを再利用すると拒否される | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| 1つのトレースIDがロードバランサーと両方のレプリカを結び付け、不正な `traceparent` は新しいトレースを開始する | `test_traceparent_correlates_spans_across_replicas` |
| コールド時とウォーム時のレイテンシー、レプリカごとのリクエスト数、ストア操作を計測し、3通りに集計して、ラベル付きの推定値に反映する | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| ループバック以外にバインドされたレプリカは、公開用フィクスチャトークンを拒否する | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

理解度を確認しましょう:

- ロードバランサーは接続エラー時にはフェイルオーバーできますが、リクエストを
  送信した後にはなぜできないのでしょうか?
- 再試行で操作キーを再利用しながら、
  項目を変更したら何が起こるでしょうか?
- 表の数値のうち、Azure で変わるものと、
  変わらないものはどれでしょうか?

## 出典情報

仕様 (2026-07-28):

- [ステートレス性](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  および [`_meta` トレースコンテキスト](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [ストリーミング可能な HTTP トランスポート](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [サブスクリプションとキャンセル](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([リリース](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`、および `streamable_http_app()` を使用し、
  `stateless_http=True` と `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` クライアントの `_meta`（
  `traceparent`: `src/mcp/server/mcpserver/context.py` と
  `src/mcp/server/context.py`.
- 新しい JSON-RPC `id` をリクエストごとに使用: `src/mcp/shared/jsonrpc_dispatcher.py`.
- ロードバランサーからの `502` は `MCPError` コードで表される `-32603`:
  `src/mcp/client/streamable_http.py`.

Microsoft Learn の Azure 関連情報:

- [イングレスの概要](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [セッションアフィニティ](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  および [環境のイングレス設定](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [スケーリング規則とレプリカの上限](https://learn.microsoft.com/azure/container-apps/scale-app),
  [ヘルスプローブ](https://learn.microsoft.com/azure/container-apps/health-probes),
  および [Azure Files のストレージマウント](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [課金と無料利用枠](https://learn.microsoft.com/azure/container-apps/billing)
  および [組み込み環境変数](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions のタイムアウト](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  および [HTTP トリガーの制限](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [予算の作成](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  および [Log Analytics の日次上限](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- 料金: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)、および
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

コースの作成者は、 `infra/main.bicep` (Bicep CLI 0.49.2 を使ってコンパイルと lint を実行し、
警告がないことを確認し、) エラーなしで解析しました。確認していないもの: `infra/deploy.ps1` テンプレートの
デプロイ、イメージのビルド、デプロイスクリプトの実行、
Azure Files 上での SQLite のロック、予算の削除、KQL クエリ、実際のコスト、
および Container Apps や Functions が長時間の `subscriptions/listen`
ストリームをどのように処理するか。

## 次のステップ

戻る: [ラボ10「デプロイ戦略」](../README.md)、または
[本番環境向けのパターンについて、ステートレスな MCP アプリケーションのスケーリングを読む。](../../../05-AdvancedTopics/mcp-scaling/README.md)
。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->