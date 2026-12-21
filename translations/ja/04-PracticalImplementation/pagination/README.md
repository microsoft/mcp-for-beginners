# ページネーションと大規模な結果セット

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** セットアップを除き45～90分
とダウンロード。CPython `3.13.17` および公式 `mcp` SDK `2.3.0`.

開始する前に、 [実践的な実装](../README.md) を完了するか、
標準入力/出力を介してPythonクライアントとサーバーを実行することに
(`stdio`)慣れておいてください。カーソルとは、次のページ用にサーバーが提供するブックマークです。
不透明なカーソルとは、クライアントが内容を解釈せず、そのまま扱うものです。

上限付きのページを返し、不透明なカーソルを引き継ぎ、順序を安定させ、
無効なカーソルを拒否する方法を学びます。実行可能な
[サーバー](../../../../04-PracticalImplementation/pagination/server.py) と [クライアント](../../../../04-PracticalImplementation/pagination/client.py) では公式SDKを使用します。

## なぜページネーションを使うのか

データベースやディレクトリ全体を返すと、メモリを使い果たしたり、最初の
有用な応答が遅れたり、クライアントのコンテキストやリクエストの上限を超えたりする可能性があります。取得して
上限付きのページ単位で処理しましょう。

MCPはカーソルページネーションを次の項目でサポートしています。 `tools/list`, `resources/list`,
`prompts/list`と `resources/templates/list`。ページにはエントリーが含まれ、
次のページがある場合は、 `nextCursor`が含まれます。クライアントは次のリクエストで、その値をそのまま
`cursor` として送信します。値がない、またはnullの場合は `nextCursor` 走査が終了します。

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## 完全なサンプルを実行する

このディレクトリから、Pythonで次を実行します。 `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

クライアントは独自のサブプロセスを起動し、12個すべての項目名をJSONで出力します。
テストスイートでは、このカタログ、空カーソルのフィクスチャ、キャッシュの演習、
および実践的なPythonサンプルをテストします。
次を確認してください。 `"items": ["Item 001", ... "Item 012"]` と
`"supported_versions"` を含む `2026-07-28`。正確なJSONが
1行に出力されます。途中で停止するには、Ctrl+Cを押します。

PowerShellで有効化がブロックされる場合は、代わりにインタープリターを直接使用してください。
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
その後、 `.\.venv\Scripts\python.exe client.py` を実行し、
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` の後に
インストールします。インポートに失敗する場合は、現在の環境でインストールコマンドが正常に完了したことを確認してください。
アクティブな環境でコマンドが正常に完了したことを確認してください。

**Windowsでのトラブルシューティング:** があっても、ディスカバリーがタイムアウトすることがあります。クライアントまたはテストが
`PYTHONUNBUFFERED=1`を待っている間にタイムアウトした場合は、Pythonと
`server/discover`のバージョンを確認し、エラーを記録してください。 `mcp` のバージョンを確認し、エラーを記録してください。
カタログを最後まで走査できたと思い込まないでください。

カタログは公開され、変更されず、意図的に小規模に保たれています。12個のリソースを
4件ずつのページで提供します。データベースの性能や
認可を示すものではありません。どちらのエンドポイントもローカルのstdioプロセスであり、リモートサービスではありません。

## 実装を理解する

### サーバーのコールバック

[server.py](../../../../04-PracticalImplementation/pagination/server.py) は低レベルSDKの `on_list_resources` コールバック
を使います。これはページネーションを明示的に制御する必要があるためです。コールバックとは、リクエストの到着時に
SDKが呼び出す関数です。このコールバックはページネーション
パラメーターを受け取り、 `ListResourcesResult`を返します。SDKはサーバーの
詳細とキャッシュヒントを追加します。privateは結果が共有キャッシュ向けではないことを、
有効期間がゼロであることは、新鮮な結果として再利用すべきでないことを示します。

サーバーは、カタログのバージョン
に対して `v1`発行できる正確なブックマークのみを認識します。任意の入力を、検証されていないリストのオフセットに変換することはありません。
空、形式不正、範囲外、または古いカーソルの場合は、最初のページから黙って再開するのではなく、 `-32602`
(`Invalid Params`)を返します。この
サーバーは `""`を発行しないため、ここでは空のカーソルは単に、このサーバーが
発行しなかったものです。別のサーバーは、実際のカーソルとして `""` を発行する場合があります。
[空のカーソルと省略されたカーソルを区別する](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` は、同じカタログ内に存在するURIのみを解決します。不明な
項目も `-32602`.

を返します。これらのブックマークの文字列表現は、クライアント向けAPIではありません。クライアントは
解析したり、値を増やしたり、自分でブックマークを作成したりしてはいけません。

### クライアントの走査

[client.py](../../../../04-PracticalImplementation/pagination/client.py) は現在のプロトコルを選択し、
`server/discover` を送信して、サーバーがサポートする内容を確認します。SDKはバージョン選択時に、
事前入力されたディスカバリー結果も保持します。このローカルの結果だけでは、サーバーがリクエストを受け取った証拠にはならないため、クライアントは実際の応答を確認して
使用します。
実際の応答を確認して使用します。

次に、走査では以下を行います。

1. カーソルを指定せず、最初のページをリクエストする。
2. 返されたエントリーを処理し、そのリソースを読み取る。
3. を `next_cursor` 変更せずに渡す。
4. 次のカーソルがなくなった場合にのみ停止する。判定は `cursor is None`であるため、
   空文字列のカーソルがあれば走査を続けます。
5. カーソルの繰り返しを検出したら、無限ループを避けるため拒否する。

の `iter_pages(client)` ヘルパーは [client.py](../../../../04-PracticalImplementation/pagination/client.py) で手順1、
3、4、5を実装し、1ページずつ返します。

この小さなデモでは、出力を読みやすくするため、12個の項目名を蓄積します。
大規模なデータセットでは、すべてのエントリーを保持するのではなく、
ループ内で各ページを処理するか、順次返してください。また、アプリケーションの予算に応じて、総ページ数、経過時間、後続の
リソース読み取りにも上限を設けてください。

## 空のカーソルと省略されたカーソルを区別する

を指定しないリクエストは、最初のページを要求します。 `cursor` を指定したリクエストは、サーバーが空文字列で示したページを要求します。
`cursor: ""` を指定したリクエストは、サーバーが空文字列で示したページを要求します。
これらは異なるリクエストなので、異なるものとして扱ってください。

この [ページネーション仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
には次のように記されています。

- クライアントは <strong>必ず</strong> カーソルを不透明なトークンとして扱わ
- なければなりません。空文字列は有効なカーソルであるため、 <strong>絶対に</strong> 結果の終わりとして扱っては
  なりません。
- クライアントは **推奨される方法として、** がない場合は `nextCursor` 結果の終わりとして扱います。
- 無効なカーソルは **推奨される方法として、** コードを含むエラーを返すべきです。 `-32602`.
- クライアントは <strong>絶対に</strong> 固定のページサイズを前提にしてはいけません。

この [キャッシュ仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
では、サーバーは <strong>必ず</strong> 同じ `cacheScope` を、
同一のリストリクエストに対するすべての応答ページに適用しなければならないとされています。

練習：Pythonでは、カーソルを `None`. `if not cursor` と比較し、
`if cursor:` のどちらも `""` を「これ以上ページがない」として扱うと、走査が早期に停止し、リストの残りが黙って破棄されます。
TypeScriptでは、真偽値を判定するのではなく、
`undefined` と比較してください。

この [ページネーションテスト](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) では、最初の
が `nextCursor` である小さなフィクスチャサーバーを `""`使用します。各ケースを個別に
確認します。

| テスト | リクエスト | 確認できること |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | カーソルなし | サーバーが最初のページを返し、その `nextCursor` が `""`であるため、続きがあることを示します。 |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | サーバーが最初のページではなく、2番目のページを返します。 |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | 走査はカーソルなしでリクエストし、続いて `""`、さらに `page-3`を送信し、5個すべての項目を返します。また、各ページの `ttlMs` と `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | キャッシュ済みの最初のページ、その後の `cursor: ""` | SDKクライアントがキャッシュしたのは、カーソルを指定しないページだけです。 `""` リクエストは引き続きサーバーに届きます。 |

テストを自分で確認するには、 `if cursor is None` を `iter_pages` で変更し、テストを実行してください。走査テストでは最初の
`if not cursor` ページしか取得されないため失敗します。変更後は元に戻してください。
ページしか取得されません。変更後は元に戻してください。

## カーソル戦略を選ぶ

| データ | 適切な方法 | 重要な制約 |
| --- | --- | --- |
| 変更されないカタログ | バージョン指定の正確なブックマーク | 古いバージョンを拒否する |
| 変更されるテーブル | 安定したキーとタイブレーカー | 挿入時の/削除時の動作を定義する |
| ある時点に固定されたスナップショットレポート | スナップショットIDと最後のキー | 保持したスナップショットを期限切れにする |
| プライベートクエリ | 呼び出し元に紐付けて保護した状態 | 各ページで再認可する |

複数の行が同じソート値を持つ場合、タイブレーカーとは、
項目IDのような追加の一意な値で、順序を一貫させるものです。

不透明であることは、暗号化されている、または推測困難であるという意味ではありません。カーソルは認証情報でも、項目を読み取る
権限でもありません。Base64はデータをテキストとして表現するもので、簡単にデコードできます。暗号化ではありません。Base64だけでは、完全性も
機密性も保証されません。機密データを扱う場合は、カーソルの状態を検証済みの
呼び出し元、クエリ、ソート順、データセットのバージョン、有効期限に紐付けてください。改ざんされた状態や
期限切れの状態を拒否し、カーソルに秘密情報を含めないでください。
期限切れの状態を拒否し、カーソルに秘密情報を含めないでください。

データベースでは、データソース側で並べ替え、フィルタリング、ページ上限の適用を行ってください。
すべての行を読み込んでからスライスしても、メモリの逼迫は解決しません。
ページリクエスト間で、ディレクトリの反復順序が安定していると思い込まないでください。

## 動作を検証する

この [プロトコルテスト](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) では実際のSDK
クライアントとサブプロセスを使用します。以下を検証します。

- 3ページすべてが上限内で、順序が正しく、完全で、重複していない。
- 最後のページには継続カーソルがない。
- 最初のページを繰り返しリクエストしても、結果が一定である。
- 無効または古いカーソルは、成功したようなページを返さず、エラーになる。
- 一覧にあるリソースは読み取れ、不明なリソースはエラーになる。
- 現在の結果型とキャッシュフィールドが存在する。

この [ページネーションテスト](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) では、
省略されたカーソルと空文字列のカーソルを個別に確認します。これは
[空のカーソルと省略されたカーソルを区別する](#tell-an-empty-cursor-from-an-omitted-one).
で説明したとおりです。このディレクトリから、次の両方のファイルを実行してください。

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

の [Inspector CLIのセットアップ](../README.md#inspector-cli-setup)が済んだら、次を実行します。

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspectorのlistコマンドはカーソルを自動的にたどり、すべての
12件を表示できます。個々の4件ずつのページを確認するには、SDKテストを使用してください。

## 学習を続ける

**確認問題：:** クライアントはなぜ `nextCursor` を変更せずに渡さなければならないのでしょうか。サーバーが
ブックマークの意味を決めているためです。ブックマークを作成したり変更したりすると、
間違ったページが選択されたり、無効なカーソルエラーが発生したりする可能性があります。

上限付きの3ページをたどり、カーソルが認可の許可ではないことを学びました。
に戻って [実践的な実装](../README.md)を続けるか、
次に [ベストプラクティス](../../08-BestPractices/README.md) と
[事例](../../09-CaseStudy/README.md)に進んでください。コンテキスト管理についてさらに詳しく知るには、
任意のレッスンである [コンテキストエンジニアリング](../../05-AdvancedTopics/mcp-contextengineering/README.md) をご覧ください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->