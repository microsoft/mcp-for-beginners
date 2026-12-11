# テナントのデータを共有せずにカタログをキャッシュする

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** 45～60分（セットアップを除く）
とダウンロード。CPython `3.13.17` および公式 `mcp` SDK `2.3.0`.

開始する前に、 [ページネーションのレッスン](../pagination/README.md).
を完了してください。同じカタログの考え方と同じコマンドを使います。

サーバーが結果の鮮度をどれだけ保つか、また誰がそれを
再利用できるかをクライアントに伝える方法を学びます。次に、SDKクライアントが
実行可能な [サーバー](../../../../04-PracticalImplementation/caching/server.py) と [クライアント](../../../../04-PracticalImplementation/caching/client.py) で、キャッシュから繰り返し読み取る様子を確認します。公式SDKを使用します。
同じシナリオを実行する [TypeScript版](typescript/README.md) も
TypeScript SDKで利用できます。

## 学習目標

- 結果に `ttlMs` と `cacheScope` を設定するか、サーバー全体のヒントから値を補います。
- どのクライアント呼び出しがサーバーに到達し、どれがキャッシュから返されるかを予測し、
  リクエスト数を数えて実証する。
- 1回の呼び出しに対する `cache_mode` 値を選ぶ： `use`, `refresh`、または `bypass`.
- キャッシュストアを共有する場合、プライベートな結果を1つの認可コンテキスト内に
  保持する。
- 変更通知が届いたら鮮度のあるエントリーを無効化し、複数ラウンドトリップの
  再試行を (MRTR) キャッシュしない。
- プロンプトプレフィックスの安定性とカタログキャッシュのヒット率を分けて測定する。

## キャッシュする理由

クライアントは、モデルの各ターンの前、再接続後、ユーザーがパネルを開いたときなど、同じリストやリソースを
何度も要求することがあります。回答が
変わっていなければ、リクエストのたびに時間とサーバー容量が無駄になります。
[キャッシュ仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) では、サーバーが完了した結果に2つのヒントを付加できます。

| フィールド | 意味 | このレッスンでの例 |
| --- | --- | --- |
| `ttlMs` | クライアントが結果を新鮮だと見なしてよい時間（ミリ秒）。 `0` は、即座に古くなります。 | カタログ一覧： `60000`。ライブステータス： `0`. |
| `cacheScope` | `"public"` 結果にユーザー固有のデータがない場合は `"private"` 、ある場合は | カタログ項目： `public`。プロフィール： `private`. |

サーバーは <strong>必ず</strong> 完了した結果にこれらのヒントを含める必要があります。対象は
`server/discover`、4つの一覧メソッド、および `resources/read`です。
`input_required` の結果は
[複数ラウンドトリップのやり取り](../../03-GettingStarted/18-multi-round-trip/README.md)
から生成されるため、キャッシュできません。

### TTLはポーリング間隔ではない

を `ttlMs` アラームではなく、賞味期限として考えてください。クライアントは
データが必要になった時点で鮮度を確認し、コピーが古い場合にのみ再取得します。
仕様では、クライアントはTTLを自動的なバックグラウンド再取得を **SHOULD NOT** 引き起こすポーリング間隔として扱わない
とされています。ポーリングを選択する実装では、
ポーリングする **MUST** ジッターとバックオフを適用します。

コールド、ウォーム、期限切れのテストでこれを確認できます。エントリーの期限が切れても、
コードが再びエントリーを読み取るまで、リクエスト数は変化しません。

## 完全なサンプルを実行する

このディレクトリからPython `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

クライアントはサーバーをサブプロセスとして起動し、いくつかのリソースを複数回読み取り、
返された内容を出力します。サーバーの各応答には、サーバーに到達した読み取りごとに
増加する番号が付いています。同じ番号が繰り返される場合、その読み取りはクライアントの
キャッシュから返されています。

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

実際の出力はさらに数行にわたってインデントされています。次のように読み取ります。

- 2回目の項目読み取りはキャッシュヒットなので、応答1が繰り返されています。
- ライブステータスの `ttlMs: 0`は、どちらの読み取りもサーバーに到達することを意味します。
- 3回目のプロフィール読み取りでは `cache_mode="refresh"`を使います。応答5を取得して
  保存するため、4回目の読み取りでは応答5が再利用されます。

PowerShellで有効化がブロックされる場合は、 `.\.venv\Scripts\python.exe` の代わりに
を `python` 各コマンドで実行してください。

## サーバーを理解する

[server.py](../../../../04-PracticalImplementation/caching/server.py) は低レベルSDKを使い、 `Server` ヒントを2つの
方法で設定します。

- **サーバー全体のヒント.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  は、各 `resources/list` ページの両方のフィールドを補います。仕様では、1つのリストのすべてのページで
  同じ `cacheScope`を使うことが求められています。サーバー全体のヒントを使えば、
  この条件を満たせます。
- **結果ごとの値.** の `resources/read` ハンドラーは、各 `ttl_ms` に対して
  `cache_scope` と `ReadResourceResult`を返します。URIごとに
  異なる値が必要なためです。ハンドラーが設定したフィールドは、サーバー全体の
  ヒントより常に優先されます。

| リソース | `ttlMs` | `cacheScope` | 理由 |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | 誰にとっても同じで、ほとんど変化しない。 |
| `account://profile` | `30000` | `private` | 要求者によって内容が異なる。 |
| `status://live` | `0` | `private` | 読み取りごとに変化する。 |
| `report://export` | `30000` | `private` | 最初に複数ラウンドトリップのやり取りを通じて形式を要求する。ヒントの内容にかかわらず、クライアントはこれをキャッシュしない。 |

`resources/list` は、これら6つのリソースを3件ずつ返すため、2ページ目にはカーソル
があります。プロフィールとレポートのテキストには、 `catalog-v1:3`受け取る
呼び出し元が記載されています。この引数は、認証ミドルウェアが解決する `build_server(caller=...)` IDを表します。既定値は「
サインインしているユーザー」です。
」です。

結果に呼び出し元固有の情報が何も含まれない場合にのみ、 `public` を選択してください。
共有ゲートウェイまたはプロキシは、元のリクエストが認証済みであっても、公開結果を任意のユーザーに提供することがあります。
このため注意が必要です。

## クライアントを理解する

SDKはデフォルトで `Client` キャッシュします。 `Client(server, mode="2026-07-28")` は
クライアントごとにプライベートなインメモリストアを使い、サーバーのヒントに従います。共有ストアを使わない場合でも、クライアントのライフタイム全体で認可コンテキストを固定してください。
を渡すと
キャッシュを無効にできます。 `cache=None` 。

クライアントがキャッシュするのは次のものだけです。

- の <strong>最初のページ</strong> 、および `tools/list`, `prompts/list`, `resources/list`。カーソルを含む継続ページは、必ずサーバーに到達します。
  `resources/templates/list`。空文字列のカーソルもカーソルとして扱われ、最初の
  ページとは見なされません。
  。
- `resources/read` URIをキーとする結果。

を渡す呼び出しは、 `meta` 必ずサーバーに到達してから、キャッシュされたエントリーを
置き換えます。

### MRTRの再試行をキャッシュしない

の [複数ラウンドトリップのやり取り](../../03-GettingStarted/18-multi-round-trip/README.md)
は、まずリクエストに `resultType: "input_required"`で応答し、その後クライアントが
と `inputResponses` を使って `requestState`再試行します。仕様では、途中の
結果はキャッシュできず、 `resultType: "input_required"` キャッシュヒントも付与されないと定めています。また、
複数ラウンドトリップリクエスト機構、つまり
または
`inputResponses` を含むリクエストを通じた再試行で生成された結果は、 `requestState`—**MUST NOT** キャッシュしてはならないとも定めています。これらの結果は、キャッシュキーに含まれない
入力に依存するためです。

`report://export` はその理由を示しています。最終結果には `ttlMs: 30000` と
`cacheScope: "private"`が含まれますが、テキストはユーザーが選んだ形式に依存します。
クライアントがURIだけをキーにしてキャッシュすると、次の読み取りでは再度要求せずに
前の回答を再利用してしまいます。

Python SDKクライアントは、このルールに従います。結果が
を経由して `input_required`生成された場合はキャッシュしません。また、
`input_responses` または `request_state` を使ってシードされた呼び出しは、キャッシュの読み書きをせずに必ずサーバーに到達します。
各ラウンドは実際のリクエストとして数えられます。
を `report://export` 2回読み取ると、サーバーには4回到達します。

### キャッシュモードを選ぶ

キャッシュ可能な各呼び出しでは、次の `cache_mode`:

| `cache_mode` | キャッシュを読み取る？ | キャッシュに書き込む？ | 使用する場面 |
| --- | --- | --- | --- |
| `"use"` (デフォルト) | はい | はい | 通常の読み取り。 |
| `"refresh"` | いいえ | はい | たとえば自分で書き込んだ後など、データが変更されたと分かっている場合。 |
| `"bypass"` | いいえ | いいえ | キャッシュに影響を与えず、一度だけ新鮮な回答が必要な場合。 |

### エントリーが削除される場合

エントリーが古くなる原因はTTLだけではありません。クライアントは次の場合にも削除します。

- 継続カーソルが `-32602`
  (`Invalid Params`)を返したときのリストの最初のページ。仕様では、カーソルが
  無効になった場合、クライアントは **SHOULD** キャッシュされたページをすべて破棄し、
  最初から再取得することになっています。
- 一致する変更イベントが
  `subscriptions/listen` ストリーム上で届いたときのリストまたはリソース。
  [サブスクリプションのレッスン](../../03-GettingStarted/19-subscriptions/README.md)
  ではストリームそのものを扱います。

### 変更通知で無効化する

仕様では、関連する通知を受信したときにキャッシュされた応答がまだ新鮮であれば、通知によって
その応答が **無効化され、** キャッシュされた
応答は即座に古くなったものとして扱うべきだと定めています。 `2026-07-28`では、変更
通知は `subscriptions/listen` ストリームで届くため、
ブロックが開いている `client.listen(...)` 間だけ受信できます。

Python SDKでは、この無効化は <strong>自動</strong>. で行われます。独自の削除コードを書く必要はありません。リッスン用ストリームが開いている間、イベントがループに届く前にクライアントが一致する
エントリーを削除します。
。

| イベント | SDKが削除するエントリー |
| --- | --- |
| ツール一覧の変更 | キャッシュされた `tools/list` 最初のページ。 |
| プロンプト一覧の変更 | キャッシュされた `prompts/list` 最初のページ。 |
| リソース一覧の変更 | キャッシュされた `resources/list` と `resources/templates/list` 最初のページ。一覧の変更では、 `resources/read` エントリーは削除されません。 |
| リソースの更新 | キャッシュされた `resources/read` そのURIのエントリーのみ。 |

したがって、イベント後の次の読み取りはちょうど1回だけサーバーに到達し、その次の読み取りでは再びキャッシュが使われます。
Webhookなど別の方法で変更を検知した場合は、
次の読み取りで自分で `cache_mode="refresh"` を渡してください。

`build_server(bus=...)` は `subscriptions/listen` ハンドラーをインメモリイベントバスに接続するため、テスト中にエントリーが
まだ新鮮な状態で変更を発行できます。
。

## キャッシュストアを安全に共有する

ストアを共有するゲートウェイやマルチユーザーホストでは、 **認可
コンテキスト**, を分離する必要があり、ユーザーだけでは不十分です。同じ主体でも、スコープ、
テナント、認証情報、または実効権限が異なる場合があります。仕様では、プライベートな
キャッシュは <strong>共有してはならないと</strong> 定められており、異なるアクセストークン間も対象です。
。

の `AuthorizationContext` ヘルパーは [client.py](../../../../04-PracticalImplementation/caching/client.py) でパーティションを生成します。
発行者、主体、テナント、オーディエンス、実効スコープ、認証情報の
識別情報、および認可ポリシーのリビジョンに基づいて生成します。フィールドをハッシュ化する前にスコープをソートするため、
スコープの順序が変わってもパーティションは変わりません。

この実行可能な設定例では、 **テスト用フィクスチャを使っており、**, 実際の
認証情報ではありません。アプリケーションでは、認証・認可ミドルウェアが認証情報を検証し、実効権限を解決した後に、信頼できる情報源からすべてのフィールドを設定してください。
。
：

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` はカスタムストアで必須です。プリンシパル
  IDだけを使ったり、 `clientInfo`、ツール引数、未検証のトークンクレームをパーティションの選択に信頼したりしないでください。
  フィールドをハッシュ化しても、認証情報が検証されたり権限が付与されたりするわけではありません。
- `credential_id` は、信頼できるミドルウェアが
  検証済みの1つの認証情報に割り当てる不透明な識別子です。主体とスコープが変わらなくても、トークンのローテーション時には変更してください。キャッシュキーやログにベアラートークンを含めないでください。
  。
- `policy_revision` は、新しいトークンがなくても権限が取り消される場合など、実効認可が変更されたときに変わります。
  この例ではスコープベースのポリシーを使っています。ポリシーが依存する追加のロールやクレームも含めるか、同等のコンテキストを確実に特定できない場合はキャッシュの再利用を無効にしてください。
  。
  。
- 新しいパーティションを使って新しい `Client` を作成してください。 <strong>これらの</strong> いずれかが
  変更された場合は、同じ主体のスコープ縮小も含めて作成し直します。
  認可が変更された後は、古いクライアントを再利用しないでください。
- `target_id` サーバーを識別します。カスタムストアを使用する場合、
  サーバーがURLではなく、たとえばstdioサブプロセスである場合に必要です。

キャッシュされた非公開データを検索する前に、認証と認可を行ってください。TTLは
認証情報の有効期間を延長せず、 `cacheScope` また、
リソースごとのアクセス制御に代わるものでもありません。このラボのプロファイルテキストとコンテキスト値は
テスト用のデータです。このラボではトークン検証機能や権限サービスを実装していません。

> [!WARNING]
> `share_public=True` サーバーが `"public"` とマークしたエントリを、これを有効にしたすべての
> パーティションに提供します。結果に正しいラベルを付けると信頼できるサーバーに対してのみ有効にしてください。
> 非公開の結果に誤ったラベルが付くと、ユーザー間で漏えいする
> おそれがあります。この設定にかかわらず、非公開エントリは共有されません。

## サーバーに到達するリクエスト数を数える

クライアントの状態だけを調べるキャッシュテストは、クライアントが依然としてサーバーを呼び出していたり、
ある呼び出し元のデータを別の呼び出し元に提供していたりしても、合格することがあります。このラボの
サーバーは、ハンドラーが受け取るすべてのリクエストを `(method, cursor or
URI)` ペアとして `Counters.requests`に記録します。TypeScript版も同じ記録を
に保持します。 `RequestLog`各テストはこの記録を検証し、TTLが切れるまで待つ代わりにテストクロックを
使用します。

| シナリオ | サーバーに到達するリクエスト数 | Pythonテスト | TypeScriptテスト |
| --- | --- | --- | --- |
| キャッシュなしでの読み取り | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| TTL内のキャッシュ済み読み取り | 追加で0件 | 同じテスト | 同じテスト |
| 期限切れ後の読み取り | 次の読み取りで追加1件。期限切れになっただけでは何も送信されません。 | 同じテスト | 同じテスト |
| 異なるカーソル | 最初のページで1件、その後はカーソルが繰り返された場合も含め、続きの呼び出しごとに1件 | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| 空のカーソル `""` | カーソルとして送信される1件。キャッシュ済みの最初のページは提供されません。 | 同じPythonテスト、および [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| 共有ストアでの呼び出し元の切り替え | 非公開プロファイルでは認可コンテキストごとに1件、つまり呼び出し元が2人なら2件。どちらの呼び出し元にも、もう一方のエントリは決して表示されません。 | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| リストがキャッシュされている間にリソース一覧が変更された場合 | 追加で1件のみ。その後の読み取りは再びキャッシュから提供され、読み取り済みエントリはキャッシュに残ります。 | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| リソースの更新 | そのURIに対してのみ追加で1件 | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTRの交換またはシード済み再試行 | 毎回、すべてのラウンドで発生します。読み取り完了ごとに2件、シード済み再試行ごとに1件 | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

この [TypeScript版](typescript/README.md) には、カウントに表れるいくつかの違いが
あります。クライアントはカーソルを指定しない
`listResources()` 呼び出しではすべてのページを取得して結合したリストをキャッシュするため、リストの初回取得ではここで2件の
リクエストを送信します。また、 `-32602`時にキャッシュ済みページを削除しないため、ラボ側で
それらを更新します。その `readResource()` は、
`input_required`経由で取得した結果もキャッシュするため、TypeScript版のラボではキャッシュの外側でMRTRラウンドを実行します。

### プロンプトプレフィックスの安定性は別に測定する

カタログキャッシュのヒットはMCPリクエストを節約します。モデルプロバイダーのプロンプトキャッシュが節約するのは
別のものです。プロンプトの先頭部分が前回とバイト単位で完全に一致する場合に限り、処理を再利用します。これは
別々の数値なので、
それぞれ個別に測定してください。

[client.py](../../../../04-PracticalImplementation/caching/client.py) は、モデルプロンプト用にカタログを
`catalog_prompt_prefix()`でレンダリングします。サーバーの順序を保ち、取得ごとに変化する
情報は除外します。モデルターンを5回実行し、 (キャッシュなし、キャッシュ済み、期限切れ、
リスト変更後、再びキャッシュ済み),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
の各状態で、2つの数値を記録します。

| 測定項目 | 5ターンでの結果 | 理由 |
| --- | --- | --- |
| カタログキャッシュのヒット率 | 最初のページの読み取り5回中2回 | 期限切れとリストの変更の両方で再取得が発生します。 |
| 安定したプロンプトプレフィックス | 異なるプレフィックスは1つ | カタログの内容は変わらないため、再取得しても同じバイト列がレンダリングされます。 |
| 取得時刻付きのプレフィックス | 異なるプレフィックスは5つ | 変動する値が1つあるだけで、キャッシュヒット時でさえプロンプトキャッシュの再利用が妨げられます。 |

カタログのヒット率が低くても、プロンプトキャッシュの再利用が必ず失われるわけではありません。また、
ヒット率が高くても保証されません。実践では、モデルに渡すテキストを
カタログの内容だけから安定した順序でレンダリングし、タイムスタンプやリクエスト
IDをプロンプトプレフィックスに含めないようにします。プロンプトキャッシュは
MCPではなくモデルプロバイダーの機能です。このラボはモデルを呼び出さず、プロバイダーのキャッシュも測定しません。

### 分離テストが失敗することを確認する

実践として、分離テストを書いたら、そのテストが保護するコードに意図的な不具合を入れ、
期待する理由でテストが失敗することを確認しましょう。
[client.py](../../../../04-PracticalImplementation/caching/client.py)で、 `cache_partition()` がどのコンテキストに対しても同じ文字列を
返すようにしてから、次を実行します。

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

これでBobにAliceのキャッシュ済みプロファイルが返され、テストは失敗します。出力には
次の内容が含まれます。

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

先に進む前に変更を元に戻し、もう一度テストを実行してください。パーティションを定数にしても
合格するテストでは、呼び出し元が互いに分離されていることを証明できません。

## 動作を検証する

この [キャッシュテスト](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) では、このサーバーに対して実際のSDK
クライアントを実行します。待機する代わりにテストクロックを使用し、
次の点を検証します。

- リストのヒントが、ちょうど `ttlMs` 経過するまで尊重され、その後に再取得されること。
- 続きのページは常にサーバーに到達し、古くなったカーソルによってキャッシュ済みの最初のページが削除されること。
  こと。
- `ttlMs: 0`, `refresh`と `bypass` が、上の表の説明どおりに動作すること。
- 共有ストアでは、2人目のプリンシパルが非公開の結果を再取得すること。両方のクライアントで
  `share_public` を有効にすると、公開結果は再利用されますが、
  非公開の結果は再利用されないこと。
- 同じサブジェクトが非公開エントリを再利用できるのは、同じ認可
  コンテキストの場合に限られること。スコープの縮小、認証情報のローテーション、ポリシーリビジョンの変更
  またはテナントの変更があれば、 `share_public=True`.
- キャッシュなし、キャッシュ済み、期限切れの読み取り、異なるカーソル、呼び出し元の切り替え、リストの
  変更、リソースの更新、MRTRラウンドで、
  [リクエスト数の表に記載された件数どおりにリクエストが送信されること。](#count-the-requests-that-reach-the-server).
- プロンプトプレフィックスの安定性は、カタログキャッシュのヒット率とは
  別に測定されます。5ターンを通じてプレフィックスは1つですが、キャッシュヒットは2回だけです。
- 記載されているクライアントを実行すると、前述の出力が表示されます。

この [ページネーションテスト](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) では、
空のカーソルとカーソルの省略が別々に処理されることを確認します。

このディレクトリからPythonテストスイートを実行します。

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

TypeScriptで同じシナリオを実行するには、
[TypeScript版](typescript/README.md).

## 学習を続ける

**確認:** サーバーが `ttlMs: 300000` を `tools/list`として返します。クライアントは5分ごとに
を呼び出すべきでしょうか。いいえ。TTLが示すのは、クライアントのコピーが `tools/list` どのくらいの間、新しい状態であるかです。次にリストが必要になったとき、
コピーの期限が切れていれば再取得します。
。

次は、ポーリングを変更イベントで置き換える方法を
[サブスクリプションのレッスン](../../03-GettingStarted/19-subscriptions/README.md)で学ぶか、
に戻って [実践的な実装](../README.md).

## ソースの出典

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`および `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` および `@modelcontextprotocol/server@2.4.0`
  については、 [TypeScript版](typescript/README.md).
- [キャッシュ仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  および [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [ページネーション仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->