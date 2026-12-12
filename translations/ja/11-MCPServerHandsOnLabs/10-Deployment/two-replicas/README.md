# 2つの実レプリカで同じ呼び出しを実行する

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この選択課題では、 [ラボ10、デプロイ戦略](../README.md)を発展させます。まず
2つのMCPサーバーを別々のOSプロセスとして起動し、ラウンドロビンプロキシを
その前段に置き、共有ストアを1つ使います。その後、片方を意図的に
停止させ、呼び出し元がそれに気づかないことを確認します。

係員が2人いて、ラックが1つある手荷物預かり所を想像してください。引換券の番号は
係員の記憶ではなくラックに記録されるので、どちらの係員でも預けた
コートを取り出せます。それでも係員は引換券が本人のものか確認します。係員の片方が
休憩に入っても、もう片方が同じラックを使って対応できます。

ローカル部分には45～60分かかります。Azure部分は任意です。

## 学習内容

- 2026-07-28版のサーバーでセッションアフィニティが不要な理由と、その代わりとなるもの。
- サーバーが発行したハンドルを、それを作成した呼び出し元に
  すべてのレプリカで紐付ける方法。
- コミット後にレプリカが停止した場合に安全に再試行する方法：新しいJSON-RPC
  `id`ID、同じアプリケーション操作キー、重複する副作用なし。
- W3C `traceparent` を使って、 `_meta` 異なるレプリカのスパンを結び付ける方法。
  方法。
- コールド／ウォームレイテンシ、レプリカごとの呼び出し数、ストアの
  操作数を測定し、件数をコスト <em>見積もり</em>.
- 長時間の `subscriptions/listen` ストリームとサーバーレスの時間制限が
  相反する理由。

## 前提条件

- 「 [ステートレスなリクエストと明示的なハンドル](../../../03-GettingStarted/17-stateless-core/README.md).
  」を完了してください。このラボでは、プロセス内のレプリカを実際のプロセスに移します。
- 「 [サブスクリプションと変更イベント](../../../03-GettingStarted/19-subscriptions/README.md)
  」を読んでください。このラボ後半の比較表で対比します。
- CPython 3.13.17 (（このコースの対象バージョン）) および `mcp==2.3.0`を使用します。記録された実行
  では、Windows上のCPython 3.13.14を使用しました。
- ローカル部分では、Docker、クラウドアカウント、モデルAPI、認証情報は不要です。

## フィクスチャの構成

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
| `server.py` | 1つのレプリカ。JSONレスポンスを使うステートレスなStreamable HTTP `MCPServer` 。ツール `create_basket`, `add_item`と `view_basket`。ベアラートークンをプリンシパルに対応付け、 `x-replica` と `x-replica-pid` レスポンスヘッダーを追加し、公開します。 `/healthz`. |
| `balancer.py` | 小規模なラウンドロビン式リバースプロキシ。呼び出し元を特定のレプリカに固定しません。接続できない場合は次のレプリカを試します。リクエスト送信後にレプリカが停止した場合は、ツールがコミットしたかどうか判断できないため、 `502` と `x-upstream-error: after-send`を返します。 |
| `fleet.py` | 両方のレプリカとロードバランサーをエフェメラルなループバックポートで起動し、期限を設けて `/healthz` を待機し、レプリカを停止または再起動します。 |
| `client.py` | シナリオを実行し、各リクエストを処理したレプリカを記録して、安全に再試行し、測定値を出力します。 |
| `cost_estimate.py` | 測定した件数を、ラベル付きのコスト見積もりに変換します。 |
| `test_two_replicas.py` | 不変条件を証明する7つのテスト。 |
| `Dockerfile`, `../infra/` | 任意のAzure Container Appsへのデプロイ。コースの作成者は実行していません。 |

ロードバランサーはクライアント側のラウンドロビンではなく、別プロセスです。
クライアント側のループでレプリカを選ぶこともできますが、そうするとクライアントがレプリカを認識することになります。これは実際のロードバランサーが隠すものです。プロキシを使えば、
クライアントに見えるのはAzureの場合と同じように1つのURLだけです。
。

## 実行する

リポジトリのルートから実行します。

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOSまたはLinuxでは、 `python3` が `python` パスにない場合は、こちらを使ってください。

### 想定される出力

プロセスID、ポート、トレースID、実行時間は毎回異なります。レプリカの
順序は `B`から始まる場合があります。これは記録された実行結果です。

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

各 `[A#9:502 -> B#10:200]` 実行履歴には、レプリカ、JSON-RPC `id`、および
各試行のHTTPステータスが記録されます。Windowsでは、強制終了されたプロセスの終了コードは
`1`です。終了コードの `70` は、レプリカの
コミット後にクラッシュさせるテストフックによるものです。

## セッションアフィニティが不要な理由

仕様では、MCPはステートレスなプロトコルと定められています。
[ステートレス性](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
サーバーは、 <strong>クライアントが同じ接続または</strong> プロセスを再利用することを要求すべきではなく、リクエストをまたいで存続する状態は
各リクエストでクライアントが渡す明示的な <strong>識別子で</strong> 参照しなければなりません。
Streamable HTTP
[トランスポートでは、](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
プロトコルレベルのセッションがなくなったため、ルーティングに使う `Mcp-Session-Id` ものはありません。

そのため、コードには次の2つの役割が残ります。

1. **プロセスの外部に状態を保持する.** 両方のレプリカが同じSQLiteファイルを開きます。
   各ツール呼び出しは独自の短いトランザクションを開き、書き込みには
   `BEGIN IMMEDIATE`を使うため、2つのプロセスが書き込みの途中状態を交互に処理することはありません。
2. **ハンドルの使用ごとに認可する.** `create_basket` は予測不能な
   を返し、 `basket_id`ストアはその所有者であるプリンシパルを
   記録します。 `view_basket` と `add_item` はバスケット <em>と</em> 所有者を検索します。他人のバスケットに対して、bob
   が受け取る `Basket unavailable` 応答は、存在しない
   バスケットに対するものと同じです。そのため、エラーからハンドルが
   実在するかどうかは分かりません。

どちらの役割もコードとデータで実現するため、Azure Container Appsの
[セッションアフィニティ](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
設定は既定値のままにします。 `none`.

## レプリカを入れ替えても状態を維持する

`fleet.kill("A")` によってレプリカAのプロセスが終了します。ロードバランサーの接続試行が
失敗するため、リクエストはBに送られ、Bはストアからバスケットを読み取ります。
`fleet.restart("A")` は新しいプロセスIDと新しい
ポートで新しいプロセスを起動し、ロードバランサーに新しいアドレスが通知されます。その後、再起動したAは、作成時には見ていなかったバスケットを処理します。これがスケールアウトの特性です。どのレプリカも
何も所有しません。
。

## 副作用を重複させずに再試行する

危険なのは、レプリカがコミットした後、応答する前に停止するケースです。テストフックは
呼び出しに対してまさにこの状況を起こします。 `cheese` ：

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

次の2つのルールで安全に再試行できます。

- **試行ごとに新しいJSON-RPC `id` を使う.** は `id` レスポンスと
  リクエストを対応付けるだけです。仕様では、送信側がまだ応答を待っている他のリクエストとは異なる必要があるとされていますが、処理が
  すでに実行されたかどうかについては何も定めていません。SDKは試行ごとに新しい
  を割り当てるため、重複を検出する目的で `id` 使わないでください。
  を使ってください。 `id` 。
- **同じ意図には同じ操作キーを使う.** `add_item` は
  `create_basket` を必須とします。 `operation_key`ストアは各キーを、引数のフィンガープリントと結果とともに、プリンシパルごとに保存します。変更と同じ
  トランザクション内で保存されます。同じ引数で再度呼び出すと、
  保存済みの結果が
  とともに返されます。引数が `replayed: true`異なる *場合、繰り返しの呼び出しは* を伴って
  拒否されます。 `Operation key already used for a different request`.

`client.py` は読み取り専用のツールか、操作キーを伴う呼び出しのみ再試行します。
キーとバスケットには有効期限があり、ストアのサイズは一定範囲に保たれます。

## レプリカをまたいでトレースを相関させる

仕様では `traceparent`, `tracestate`を予約し、 `baggage` キーを
に定めています。 [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
これはW3C Trace Context用です。 `client.py` は操作全体で1つのトレースIDを送り、試行ごとに新しいスパンIDを使います。 `cheese`
：

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

ロードバランサーは転送したトレースIDをログに記録し、各レプリカはJSON形式のログ行に
`tool_call` 、 `trace_id`, `parent_span_id`, `jsonrpc_id`、および
`operation_key`を記録します。想定される出力では、レプリカAはコミットした試行を記録し、レプリカBは再実行を記録します。両方ともトレース
の配下です。
`ba68082fee58d280957fa593d06a6a0d`そのIDを検索すれば、両方のスパンが見つかります。
不正な形式の `traceparent` は無視され、レプリカは新しいトレースを開始します。

このラボではOpenTelemetryスパンをエクスポートせず、ログ行を書き出します。そのため、
コレクターなしでログを読めます。フィールド名は、
エクスポーターが送信するものと一致します。

## レイテンシ、呼び出し数、ストア操作数を測定する

レイテンシ表にはレプリカ *プロセスごとに1行があり、*, そのため再起動したレプリカには
新しい行が割り当てられます。

- **起動時間（ms）**: プロセスの起動から、正常な `/healthz`.
- **コールド時間（ms）**: そのプロセスが処理した最初のMCPリクエストまで。
- **ウォーム時のp50（ms）**: 残りのリクエストの中央値。
- <strong>リクエスト数</strong> と <strong>ストア操作数</strong>: はクライアントと各
  レプリカの `/stats` ルート、およびログ行で数えます。テストでは、
  3つの値が一致することを確認します。

これらは1台のマシン上でのループバック測定値です。インタープリターの起動など、処理時間の内訳は分かりますが、クラウドのレイテンシではありません。テストで確認するのは
タイミングのしきい値ではなく、不変条件です。両方のレプリカが処理し、状態が保持されることを確認します。
。

## 測定値からコストを見積もる

`cost_estimate.py` は、エンジニアリング上の実践としてラベル付けされた <strong>見積もり</strong>, です。これは
請求額でも価格表でも、プロトコル上の要件でもありません。

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

コースには価格情報を含めていません。価格は変動し、リージョンや通貨によって異なるためです。
を `prices.example.json` にコピーし、リンク先のAzure料金ページから単価を入力して、 `prices.json`次を実行してください。
：

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

この見積もりでは、 `infra/main.bicep`に対応するvCPUとメモリのサイズを使います。
サブスクリプション内のすべてのアプリで共有されるため、月間無料枠は差し引きません。
負荷の高いアプリでは線形スケーリングによってコンピューティング費用を過大評価し、
がアイドル状態のレプリカを稼働させ続ける場合は、 `minReplicas` 過小評価するため、デプロイする場合は実際の数値と比較してください。
。

## 長時間ストリームとホスティング制限

短いツール呼び出しなら、ほとんどのホストで問題ありません。 `subscriptions/listen` ストリームは
別物です。1つのリクエストに対するレスポンスが開いたままになります。

| 項目 | `subscriptions/listen` (プロトコル) | Azure Container Apps | Azure Functions、HTTPトリガー |
| --- | --- | --- | --- |
| 1つのリクエストはどれだけ継続できますか？ | プロトコル上の最大時間はありません。クライアントがキャンセルするか、サーバーが終了するか、トランスポートが閉じるまでストリームは開いたままです。 | イングレスの [リクエストタイムアウトは240秒です](https://learn.microsoft.com/azure/container-apps/ingress-overview)。課金対象の専用ワークロードプロファイルで動作するPremiumイングレスでは、 [アイドル状態のリクエストタイムアウトを4～30分に設定できます](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (（既定値は4分）。). | HTTPトリガーの関数は、どのプランでも [230秒以内に](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) 応答する必要があります。それを過ぎると、呼び出し元には `502` が返されますが、関数の実行は続きます。 |
| 個別の実行制限 | なし。 | イングレス以外、リクエスト単位の制限はありません。レプリカはスケールインするまで実行されます。 | 関数のタイムアウト：従量課金プランでは既定で5分、最大10分。Flex Consumption、Premium、Dedicatedでは既定で30分。 |
| ストリームが予期せず終了するとどうなりますか？ | トランスポートが [完了結果を返さずに閉じます](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)。クライアントは再接続して、再度 `subscriptions/listen` 送信する必要があります。また、見逃した通知は再送されないため、現在の状態を取得する必要があります。 | プロトコル上のルールは同じです。スケールインや新しいリビジョンによって、開いているストリームが終了することもあります。 | プロトコル上のルールは同じですが、はるかに頻繁に発生します。 |
| このラボへの適合性 | 使用しません。このラボのツール呼び出しは短時間です。 | 短い呼び出しには適しています。長時間のストリームには、再接続して再取得するクライアントが必要です。 | 短い呼び出しには適しています。長時間のリッスンストリームはHTTPの制限に適合しません。 |

ホスティング制限はプラットフォーム固有の事実です。頻繁な再接続を許容するかどうかは
プロトコル上の要件ではなく、エンジニアリング上の判断です。240秒の
Container Appsの制限によって、イベントを送り続けるストリームが切断されるかどうかは、ここでは検証していません。
依存する前に、独自のデプロイ環境でテストしてください。

## 任意：低予算でAzure Container Appsにデプロイする

> [!IMPORTANT]
> **未検証のデプロイ.** コースの作成者はBicep CLI 0.49.2でコンパイルとlintを実施しましたが、イメージをビルドしておらず、
> `infra/main.bicep` とも連携していませんでした
> デプロイします。手順では課金対象のリソースが作成されます。Basic
> コンテナー レジストリ、ストレージ アカウント、Log Analytics ワークスペース、および
> コンテナー アプリです。予算はアラートを送信しますが支出を停止せず、コスト
> データの反映には8～24時間かかることがあります。完了したら、すべて削除してください。

`infra/main.bicep` デプロイを小規模に保ちます。

- `minReplicas: 0` デフォルトでは、アプリは [ゼロまでスケールダウンし](https://learn.microsoft.com/azure/container-apps/scale-app)
  アイドル時の使用料金は発生しません。
- `maxReplicas: 2`, テンプレートで許可される最大値です。
- セッション アフィニティ `none`, 単一リビジョン モード、およびレプリカあたり0.25 vCPUと0.5 GiBのメモリ。
  です。
- Log Analyticsの日次取り込み上限と30日間の保持期間。
- 実際のコストの50%と90%、および予測コストの100%でアラートを送信する月次予算。
  の予測コスト。
- マネージド ID で取得したイメージと、シークレットとして渡されるランダムなベアラートークン。サーバーはループバック以外で、公開用のフィクスチャー
  トークンを使って起動することを拒否します。
  トークンを使って起動することを拒否します。

> [!WARNING]
> このテンプレートでは、SQLiteファイルをAzure Files共有からマウントします。これにより
> この演習では変動要素を1つに抑えていますが、ネットワーク ファイル システム上のSQLiteは
> 低い同時実行数でのみ安全です。詳細は
> [SQLiteの公式ガイダンス](https://www.sqlite.org/useovernet.html)を参照してください。実際の
> トラフィックには、同じストア契約をマネージド データベースに実装してください。

PowerShell 7とAzure CLIを使ってデプロイします。 `az acr build` イメージを
Azureでビルドするため、Dockerは不要です。

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

スクリプトはMCP URLを表示し、 `TWO_REPLICAS_TOKEN` および
`TWO_REPLICAS_BOB_TOKEN` をPowerShellセッションに設定しますが、値は表示しません。

ウォーム状態のレプリカ2つを測定するには、測定中だけ最小数を増やします。

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

コールドスタートを測定するには、アプリがゼロまでスケールダウンするのを待ちます。スケールインはクールダウン後に
行われるため、
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
で確認してください。その後、クライアントを再度実行します。最初のリクエストにはレプリカの起動時間が含まれます。

レプリカ名は `CONTAINER_APP_REPLICA_NAME` 環境変数から取得されます。
ストア操作とトレースの関連付けは
[Log Analyticsのコンソールログから確認できます。](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

実際のコストをAzure portalで測定します。「 **Cost Management** > **」の「Cost
analysis**, 」を開き、スコープをリソース グループに設定して、 **Meter**, でグループ化し、
日単位の粒度を使用します。結果を `cost_estimate.py` の出力と比較し、
前提を調整してください。データが届くまで1日ほど待ちます。

すべて削除します。

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

2つ目のコマンドは、削除が完了すると `false` を表示します。

## 検証

テストは `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

から実行します。期待される結果： `7 passed`。各テストでは独自のレプリカのペアを起動するため、
スイートの実行には1～2分かかります。 `-s` を追加すると、レイテンシの表が表示されます。

| 基準 | テスト |
| --- | --- |
| 呼び出しは2つのプロセス間で交互に行われ、セッション ヘッダーがなくても、一方のレプリカのハンドルをもう一方で使用できる | `test_calls_alternate_and_handle_works_on_both_replicas` |
| 別のプリンシパルは両方のレプリカで拒否され、トークンのないリクエストには `401` | `test_other_principal_is_denied_on_either_replica` |
| ハンドルを作成したレプリカを強制終了し、もう一方で作業を続けてから再起動すると、両方で同じ状態を読み取れる。bobは引き続き拒否される | `test_recycling_a_replica_preserves_authorized_state` |
| コミット後のクラッシュは、新しいJSON-RPC `id` と同じ操作キーで再試行され、項目は重複しない。異なる引数でキーを再利用すると拒否される | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| 1つのトレースIDでロードバランサーと両方のレプリカが関連付けられる。不正な `traceparent` は新しいトレースを開始する | `test_traceparent_correlates_spans_across_replicas` |
| コールドおよびウォーム時のレイテンシ、レプリカごとのリクエスト数、ストア操作を測定し、3つの方法で集計して、ラベル付きの推定値に反映する | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| ループバック以外にバインドされたレプリカは、公開用のフィクスチャートークンを拒否する | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

理解度を確認しましょう。

- ロードバランサーは接続エラー時にはフェイルオーバーできますが、リクエストを
  送信した後にはできないのはなぜですか？
- 再試行時に操作キーを再利用しながら、
  項目を変更すると何が問題になりますか？
- 表の数値のうち、Azureで変わるものと
  変わらないものはどれですか？

## 出典と根拠

仕様 (2026-07-28):

- [ステートレス性](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  と [`_meta` トレース コンテキスト](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [ストリーミング可能なHTTPトランスポート](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [サブスクリプションとキャンセル](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([リリース](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`、および `streamable_http_app()` を使用し、
  `stateless_http=True` と `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` クライアントの `_meta`を引き継ぎます。これには
  `traceparent`: `src/mcp/server/mcpserver/context.py` や
  `src/mcp/server/context.py`.
- リクエストごとの新しいJSON-RPC `id` が含まれます。 `src/mcp/shared/jsonrpc_dispatcher.py`.
- ロードバランサーからの `502` は、 `MCPError` コードで表面化します。 `-32603`:
  `src/mcp/client/streamable_http.py`.

Microsoft LearnのAzure関連ドキュメント：

- [イングレスの概要](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [セッション アフィニティ](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  と [環境のイングレス設定](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [スケーリング規則とレプリカの上限](https://learn.microsoft.com/azure/container-apps/scale-app),
  [ヘルス プローブ](https://learn.microsoft.com/azure/container-apps/health-probes),
  と [Azure Filesストレージ マウント](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [課金と無料枠](https://learn.microsoft.com/azure/container-apps/billing)
  および [組み込みの環境変数](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functionsのタイムアウト](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  および [HTTPトリガーの制限](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [予算の作成](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  および [Log Analyticsの日次上限](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- 料金： [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)、および
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

コースの作成者は `infra/main.bicep` (Bicep CLI 0.49.2を使ってコンパイルとLintを行い、
警告がないことを確認し、) 解析したところ、 `infra/deploy.ps1` エラーはありませんでした。未検証の項目：テンプレートの
デプロイ、イメージのビルド、デプロイスクリプトの実行、
Azure FilesでのSQLiteロック、予算の削除、KQLクエリ、実際のコスト、
およびContainer AppsやFunctionsが長い `subscriptions/listen`
ストリームをどのように扱うか。

## 次のステップ

「 [ラボ10：デプロイ戦略](../README.md)」に戻るか、
[ステートレスなMCPアプリケーションのスケーリング](../../../05-AdvancedTopics/mcp-scaling/README.md)
で本番環境向けのパターンを確認してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->