# テナントのデータを共有せずにカタログをキャッシュする

このレッスンの対象は [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** 45～60分（セットアップ
とダウンロードを除く）。CPython `3.13.17` と公式の `mcp` SDK `2.3.0`.

開始する前に、 [ページネーションのレッスン](../pagination/README.md).
を完了してください。同じカタログの考え方と同じコマンドを使います。

サーバーが結果の鮮度を保つ期間と、誰がその結果を
再利用できるかをクライアントに伝える方法を学びます。次に、SDKクライアントが繰り返しの読み取りをキャッシュから返す様子を確認します。実行可能な
サーバー [と](../../../../04-PracticalImplementation/caching/server.py) クライアント [は公式SDKを使用します。](../../../../04-PracticalImplementation/caching/client.py) を使います。
同じシナリオを実行する [TypeScript版](typescript/README.md) も、
TypeScript SDKを使用します。

## 学習目標

- 結果に `ttlMs` と `cacheScope` を設定するか、サーバー全体のヒントから値を設定する。
- どのクライアント呼び出しがサーバーに到達し、どれがキャッシュから返されるかを予測し、
  リクエスト数を数えて実証する。
- 単一の呼び出しに対する `cache_mode` 値を選択する： `use`, `refresh`、または `bypass`.
- キャッシュストアを共有する場合でも、非公開の結果を1つの認可コンテキスト内に保つ。
  共有される場合でも。
- 変更通知が届いたら鮮度のあるエントリを無効化し、
  複数往復の (MRTR) 再試行は決してキャッシュしない。
- プロンプトプレフィックスの安定性とカタログキャッシュのヒット率を別々に測定する。

## なぜキャッシュするのか？

クライアントは同じリストやリソースを何度も要求することがあります。たとえば、各
モデルターンの前、再接続後、またはユーザーがパネルを開いたときです。回答が
変わっていなければ、リクエストのたびに時間とサーバー容量が無駄になります。
[キャッシュ仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) では、サーバーが完全な結果に2つのヒントを付けられます：

| フィールド | 意味 | このレッスンでの例 |
| --- | --- | --- |
| `ttlMs` | クライアントが結果を新鮮とみなしてよい時間（ミリ秒）。 `0` は直ちに古くなります。 | カタログ一覧： `60000`。ライブステータス： `0`. |
| `cacheScope` | `"public"` 結果にユーザー固有のデータがない場合は `"private"` 、ある場合は。 | カタログ項目： `public`。プロフィール： `private`. |

サーバーは <strong>必ず</strong> 次の完全な結果にこれらのヒントを含める必要があります：
`server/discover`、4つの一覧メソッド、および `resources/read`。
`input_required` 結果は
[複数往復のやり取り](../../03-GettingStarted/18-multi-round-trip/README.md)
から返されるため、キャッシュできません。

### TTLはポーリング間隔ではない

はアラームではなく、賞味期限 `ttlMs` として考えてください。クライアントはデータが必要なときに
鮮度を確認し、コピーが古い場合にのみ再取得します。
仕様では、クライアントは <strong>すべきではない</strong> TTLを自動バックグラウンド再取得を開始するポーリング間隔として
扱うことを、仕様は推奨していません。
ポーリングすることを選ぶ実装は、 <strong>必ず</strong> ジッターとバックオフを適用する必要があります。

コールド、ウォーム、期限切れのテストでこれを確認できます。エントリの有効期限が切れても、
コードが再びエントリを読み取るまでは、リクエスト数は変わりません。

## 完全な例を実行する

このディレクトリから、Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

クライアントはサーバーをサブプロセスとして起動し、いくつかのリソースを複数回読み取り、
返された内容を出力します。サーバーの各応答には、
サーバーに到達した読み取りごとに増加する番号が付いています。同じ番号が繰り返される場合は、
その読み取りがクライアントのキャッシュから返されたことを意味します：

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

実際の出力は、より多くの行にわたってインデントされています。次のように読み取ります：

- 2回目の項目読み取りはキャッシュヒットなので、応答1が繰り返されます。
- ライブステータスの `ttlMs: 0`は、両方の読み取りがサーバーに到達することを意味します。
- 3回目のプロフィール読み取りでは `cache_mode="refresh"`を使用します。応答5を取得して
  保存するため、4回目の読み取りでは応答5が再利用されます。

PowerShellでアクティベーションがブロックされる場合は、各コマンドで `.\.venv\Scripts\python.exe` の代わりに
を実行してください。 `python` を実行してください。

## サーバーを理解する

[server.py](../../../../04-PracticalImplementation/caching/server.py) は低レベルSDKを使用し、 `Server` つの方法でヒントを設定します：
。

- **サーバー全体のヒント.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  は、各 `resources/list` ページに両方のフィールドを設定します。仕様では、1つのリストの
  すべてのページで同じ `cacheScope`を使用することが求められており、サーバー全体のヒントを使えば
  それを確実に守れます。
- **結果ごとの値.** では、 `resources/read` ハンドラーが `ttl_ms` と
  `cache_scope` を各 `ReadResourceResult`に返します。URIごとに
  異なる値が必要だからです。ハンドラーが設定したフィールドは、常にサーバー全体の
  ヒントより優先されます。

| リソース | `ttlMs` | `cacheScope` | 理由 |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | 誰に対しても同じで、ほとんど変化しない。 |
| `account://profile` | `30000` | `private` | 要求した人によって内容が異なる。 |
| `status://live` | `0` | `private` | 読み取りごとに変わる。 |
| `report://export` | `30000` | `private` | まず複数往復のやり取りを通じて形式を要求する。ヒントの内容にかかわらず、クライアントはキャッシュしない。 |

`resources/list` はこれら6つのリソースを一度に3つ返すため、2番目の
ページにはカーソル `catalog-v1:3`が含まれます。プロフィールとレポートのテキストには、
受け取る `build_server(caller=...)` 呼び出し元が記載されています。この引数は、
認証ミドルウェアが解決するIDを表します。デフォルトは「
ログイン中のユーザー」です。

を選択するのは、 `public` 結果に呼び出し元固有の情報が一切含まれない場合に限ってください。
共有ゲートウェイやプロキシは、元のリクエストが認証済みであっても、公開結果をどのユーザーにも返すことがあります。
。

## クライアントを理解する

SDKはデフォルトで `Client` キャッシュします。 `Client(server, mode="2026-07-28")` は
そのクライアント専用のインメモリストアを使用し、サーバーのヒントに従います。
共有ストアを使用しない場合でも、クライアントの存続期間中は認可コンテキストを固定してください。
を渡すと、キャッシュを無効にできます。 `cache=None` を渡してください。

クライアントがキャッシュするのは次のものだけです：

- の <strong>最初のページ</strong> のみ。 `tools/list`, `prompts/list`, `resources/list`、および
  `resources/templates/list`。カーソル付きの続きのページは、常に
  サーバーに到達します。空文字列のカーソルもカーソルとして扱われ、最初の
  ページとはみなされません。
- `resources/read` 結果はURIをキーにして保存されます。

を渡す呼び出しは、 `meta` 常にサーバーに到達してから、キャッシュされた
エントリを置き換えます。

### MRTRの再試行は決してキャッシュしない

の [複数往復のやり取り](../../03-GettingStarted/18-multi-round-trip/README.md)
では、まず `resultType: "input_required"`を返してから、クライアントは再試行します。
には `inputResponses` と `requestState`が含まれます。仕様では、中間の
結果に含まれる `resultType: "input_required"` はキャッシュ不可で、キャッシュ
ヒントも付かないとされています。また、
複数往復リクエストの仕組みを通じてリクエストを再試行して生成された結果、つまり
`inputResponses` または `requestState`—**を含むリクエストの結果は、キャッシュしてはならない** とされています。キャッシュキーに含まれない
入力に依存するためです。

`report://export` はその理由を示しています。最終結果には `ttlMs: 30000` と
`cacheScope: "private"`が含まれますが、テキストの内容はユーザーが選んだ形式に依存します。
クライアントがURIだけをキーにキャッシュしていれば、次の読み取りでは再度要求せず、
前回の回答を再利用してしまいます。

Python SDKクライアントは、このルールを自動的に守ります。
を経由した `input_required`結果は決してキャッシュせず、
`input_responses` または `request_state` を使ってシードした呼び出しも、キャッシュを読み書きせずに常にサーバーに到達します。
。各往復は実際のリクエストとして数えられます。
を2回読み取ると、 `report://export` サーバーには4回到達します。

### キャッシュモードを選択する

キャッシュ可能な呼び出しでは、次の `cache_mode`:

| `cache_mode` | キャッシュを読むか？ | キャッシュに書き込むか？ | 使用する状況 |
| --- | --- | --- | --- |
| `"use"` (デフォルト) | はい | はい | 通常の読み取り。 |
| `"refresh"` | いいえ | はい | 自分が行った書き込みの後など、データが変更されたとわかっている場合。 |
| `"bypass"` | いいえ | いいえ | キャッシュに影響を与えず、一度だけ最新の結果が必要な場合。 |

### エントリが削除される場合

エントリが古くなる原因はTTLだけではありません。クライアントは次の場合にも削除します：

- 継続カーソルが返されたときに、リストの最初のページを `-32602`
  (`Invalid Params`)。仕様では、カーソルが
  無効になった場合、クライアントは <strong>すべきである</strong> キャッシュ済みの全ページを破棄し、
  先頭から再取得する。
- 一致する変更イベントが
  `subscriptions/listen` ストリーム上で届いたときに、リストまたはリソースを削除します。
  [サブスクリプションのレッスン](../../03-GettingStarted/19-subscriptions/README.md)
  では、ストリームそのものを説明します。

### 変更通知で無効化する

仕様では、キャッシュされた応答がまだ新鮮な間に関連する通知を受信した場合、
その通知は <strong>キャッシュされた</strong> 応答を無効化し、直ちに古いものとして扱うとされています。
。 `2026-07-28`では、変更
通知は `subscriptions/listen` ストリーム上で届くため、
ブロックが開いている `client.listen(...)` 間だけ受信できます。

Python SDKでは、この無効化は <strong>自動</strong>. です。
削除処理を自分で実装する必要はありません。リッスンストリームが開いている間、クライアントはループがイベントを受け取る
前に、一致するエントリを削除します：

| イベント | SDKが削除するエントリ |
| --- | --- |
| ツール一覧の変更 | キャッシュされた `tools/list` 最初のページ。 |
| プロンプト一覧の変更 | キャッシュされた `prompts/list` 最初のページ。 |
| リソース一覧の変更 | キャッシュされた `resources/list` と `resources/templates/list` の最初のページ。リストの変更では `resources/read` エントリは削除されません。 |
| リソースの更新 | キャッシュされた `resources/read` 該当URIのエントリのみ。 |

したがって、イベント後の次の読み取りはちょうど1回サーバーに到達し、その
次の読み取りでは再びキャッシュが使われます。別の方法で変更を知った場合は、
Webhookなどを使い、次の読み取りで自分で `cache_mode="refresh"` を渡してください。

`build_server(bus=...)` は、 `subscriptions/listen` ハンドラーを
インメモリイベントバスに接続します。そのためテストでは、エントリがまだ新鮮な間に
変更を発行できます。

## キャッシュストアを安全に共有する

ストアを共有するゲートウェイやマルチユーザーホストでは、 **認可
コンテキストを分離する必要があります。**, ユーザーだけで分けるのでは不十分です。同じ主体でも、スコープ、
テナント、認証情報、有効な権限が異なることがあります。仕様では、非公開の
キャッシュは <strong>共有してはならない</strong> と定められており、異なるアクセストークンを使う
場合も含まれます。

の `AuthorizationContext` ヘルパーは [client.py](../../../../04-PracticalImplementation/caching/client.py) にあり、次の情報からパーティションを作成します：発行者、主体、テナント、対象者、有効なスコープ、認証情報の
ID、および認可ポリシーのリビジョン。フィールドをハッシュ化する前に
スコープをソートするため、スコープの順序が変わっても
パーティションは変わりません。

この実行可能な設定例では **テスト用フィクスチャを使用しており、**, 実際の
認証情報ではありません。アプリケーションでは、認証情報を検証し、有効な権限を解決した後に、信頼できる
認証・認可ミドルウェアからすべてのフィールドを設定してください：
。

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

- `partition` カスタムストアでは必須です。主体の
  IDだけを使用したり、 `clientInfo`、ツール引数、検証されていないトークンクレームを信頼して
  パーティションを選んだりしてはいけません。フィールドをハッシュ化しても、認証情報の検証や権限の付与にはなりません。
- `credential_id` は、信頼できるミドルウェアが
  検証済みの1つの認証情報に割り当てる不透明な識別子です。主体やスコープが同じでも、トークンをローテーションしたら変更してください。
  ベアラートークンをキャッシュキーやログに含めないでください。
- `policy_revision` は、新しいトークンを発行せずに権限が取り消される場合など、有効な認可が変更されたときに変わります。
  この例ではスコープベースのポリシーを使用しています。ポリシーが依存する追加のロールやクレームも含めてください。
  同等のコンテキストを確実に識別できない場合は、
  キャッシュの再利用を無効にしてください。
- 新しいパーティションで `Client` を新たに作成するのは、 <strong>次のいずれかの</strong> コンテキスト
  フィールドが変更されたときです。同じ主体でもスコープが縮小された場合を含みます。
  認可の変更後は、古いクライアントを再利用しないでください。
- `target_id` サーバーを識別します。カスタムストアを使用し、
  サーバーがURLではない場合（stdioサブプロセスなど）に必要です。

キャッシュされた非公開データを検索する前に、認証と認可を行ってください。TTL
は認証情報の有効期限を延長せず、 `cacheScope` また、
リソースごとのアクセス制御に取って代わるものでもありません。このラボのプロファイルテキストとコンテキスト値は
テスト用の固定データです。このラボにはトークン検証機能も権限サービスも実装されていません。

> [!WARNING]
> `share_public=True` は、サーバーが `"public"` に提供すると指定したエントリーを、これを有効にした
> すべてのパーティションに提供します。結果に正しくラベルを付けると信頼できるサーバーでのみ有効にしてください。
> 非公開の結果に誤ったラベルが付くと、
> ユーザー間で漏えいします。この設定にかかわらず、非公開エントリーは共有されません。

## サーバーに到達するリクエスト数を数える

クライアントの状態だけを調べるキャッシュテストでは、クライアントが依然としてサーバーを
呼び出していたり、ある呼び出し元のデータを別の呼び出し元に提供していたりしても、テストに合格することがあります。このラボの
サーバーは、ハンドラーが受け取るすべてのリクエストを `(method, cursor or
URI)` ペアとして `Counters.requests`に記録します。TypeScript版も同じ記録を
に保持します。 `RequestLog`各テストではこの記録を検証し、TTLが切れるのを待つ代わりにテストクロックを
使用します。

| シナリオ | サーバーに到達するリクエスト数 | Pythonテスト | TypeScriptテスト |
| --- | --- | --- | --- |
| 初回読み取り | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| TTL内の再読み取り | 追加で0件 | 同じテスト | 同じテスト |
| 期限切れ後の読み取り | 次の読み取りで1件追加。期限切れだけでは何も送信されません。 | 同じテスト | 同じテスト |
| 異なるカーソル | 最初のページで1件、その後は継続呼び出しのたびに1件。カーソルを繰り返した場合も同様です | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| 空のカーソル `""` | カーソルとして1件送信。キャッシュされた最初のページは提供されません。 | 同じPythonテスト、および [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| 共有ストアでの呼び出し元の切り替え | 非公開プロファイルでは認可コンテキストごとに1件。呼び出し元が2人なら2件です。どちらの呼び出し元にも、もう一方のエントリーは表示されません。 | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| 一覧が新鮮な間にリソース一覧が変更された場合 | 一度だけ1件追加。その後の読み取りは再びキャッシュから提供され、読み取り済みエントリーはキャッシュされたままです。 | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| リソースの更新 | そのURIに対してのみ1件追加 | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR交換またはシード済み再試行 | 毎回、各ラウンドで、完了した読み取りごとに2件、シード済み再試行ごとに1件 | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

この [TypeScript版](typescript/README.md) には、カウントに現れるいくつかの違いが
あります。カーソルなしの呼び出しではクライアントがすべてのページをたどり、結合した一覧をキャッシュする
`listResources()` ため、ここでは初回の一覧取得でリクエストが2件送信されます。
また、キャッシュされたページを `-32602`時に削除しないため、ラボ側で
ページを更新します。さらに、 `readResource()` 経由で取得した結果もキャッシュするため、
`input_required`TypeScript版のラボではキャッシュの外側でMRTRラウンドを実行します。

### プロンプトのプレフィックスの安定性を別途測定する

カタログキャッシュのヒットはMCPリクエストを節約します。モデルプロバイダーのプロンプトキャッシュが節約するものは
別です。プロンプトの先頭部分が前回とバイト単位で完全に同じ場合にのみ、処理を再利用します。これらは
異なる2つの数値なので、
別々に測定してください。

[client.py](../../../../04-PracticalImplementation/caching/client.py) は、モデルプロンプト用のカタログを
`catalog_prompt_prefix()`で描画します。サーバーの順序を保ち、取得ごとに変わるものは除外します。
5回のモデルターンにわたって (初回、キャッシュからの読み取り、期限切れ後、一覧変更後、
さらに再びキャッシュからの読み取りを行い、),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
両方の数値を記録します。

| 測定項目 | 5回のターンでの結果 | 理由 |
| --- | --- | --- |
| カタログキャッシュのヒット率 | 最初のページの読み取り5回中2回 | 期限切れと一覧の変更のどちらでも再取得が発生します。 |
| 安定したプロンプトプレフィックス | 異なるプレフィックスは1つ | カタログの内容は変わらないため、再取得しても同じバイト列が描画されます。 |
| 取得時刻を含むプレフィックス | 異なるプレフィックスは5つ | 揮発性の値が1つあるだけで、キャッシュヒット時であってもプロンプトキャッシュの再利用が妨げられます。 |

カタログのヒット率が低くても、プロンプトキャッシュの再利用が必ずしも損なわれるわけではありません。また、
ヒット率が高くても再利用が保証されるわけではありません。実践では、モデルに渡すテキストは
カタログの内容だけから安定した順序で描画し、タイムスタンプやリクエストIDをプロンプトのプレフィックスに
含めないようにします。プロンプトキャッシュはMCPではなくモデルプロバイダーの機能です。このラボではモデルを呼び出さず、プロバイダーのキャッシュも測定しません。
。

### 分離テストが失敗することを確かめる

実践: 分離テストを書いたら、そのテストが保護するコードを壊し、期待した理由でテストが失敗するか
確認します。
[client.py](../../../../04-PracticalImplementation/caching/client.py)で、 `cache_partition()` がすべてのコンテキストに対して同じ文字列を
返すようにしてから、次を実行します。

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

するとBobにはAliceのキャッシュ済みプロファイルが渡り、テストは失敗します。出力には
次の内容が含まれます。

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

続行する前に変更を元に戻し、テストを再実行してください。パーティションを固定値にしても
合格するテストでは、呼び出し元が分離されていることを証明できません。

## 動作を検証する

この [キャッシュテスト](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) では、このサーバーに対して実際のSDK
クライアントを実行します。待ち時間の代わりにテストクロックを使用し、
次のことを検証します。

- 一覧のヒントは、正確に `ttlMs` が経過するまで尊重され、その後に再取得されます。
- 継続ページは常にサーバーに到達し、古くなったカーソルによってキャッシュ済みの最初のページが削除されます。
  。
- `ttlMs: 0`, `refresh`および `bypass` は、上の表に記載したとおりに動作します。
- 共有ストアでは、2人目のプリンシパルが非公開の結果を再取得します。両方のクライアントで
  `share_public` を有効にすると、公開結果は再利用されますが、
  非公開の結果は再利用されません。
- 同じサブジェクトが非公開エントリーを再利用できるのは、同じ認可
  コンテキストの場合に限られます。スコープの縮小、認証情報のローテーション、ポリシーリビジョンの変更、
  またはテナントの変更があると、たとえ `share_public=True`.
- 初回、キャッシュからの読み取り、期限切れ後の読み取り、異なるカーソル、呼び出し元の切り替え、一覧の変更、
  リソースの更新、MRTRラウンドであっても、新たに読み取るリクエスト数は
  [リクエスト数の表に記載されたとおりです。](#count-the-requests-that-reach-the-server).
- プロンプトプレフィックスの安定性は、カタログキャッシュのヒット率とは別に測定されます。
  5回のターンでプレフィックスは1つですが、キャッシュヒットはそのうち2回だけです。
- ドキュメントに記載されたクライアントを実行すると、前述の出力が表示されます。

この [ページネーションテスト](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) では、
空のカーソルとカーソルの省略が別々に処理されることを確認します。

このディレクトリからPythonのテストスイートを実行します。

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

TypeScriptで同じシナリオを実行するには、
[TypeScript版](typescript/README.md).

## 学習を続ける

**確認:** サーバーが `ttlMs: 300000` に対して `tools/list`を返します。クライアントは
5分ごとに `tools/list` 呼び出すべきでしょうか？いいえ。TTLが示すのは、クライアントが保持するコピーの
鮮度が保たれる期間です。次に一覧が必要になったとき、コピーが古くなっていれば再取得します。
。

次は、変更イベントによってポーリングを置き換える方法を
[サブスクリプションのレッスン](../../03-GettingStarted/19-subscriptions/README.md)で学ぶか、
に [実践的な実装](../README.md).

## ソースの出典

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`と `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` 、および `@modelcontextprotocol/server@2.4.0`
  の [TypeScript版](typescript/README.md).
- [キャッシュ仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  と [2026-07-28の変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [ページネーション仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->