# ページネーションと大きな結果セット

このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** 45～90分（セットアップを除く）
およびダウンロード。CPython `3.13.17` と公式の `mcp` SDK `2.3.0`.

開始する前に、 [実践的な実装](../README.md) を完了するか、
標準入力を介してPythonクライアントとサーバーを実行することに/標準出力
(`stdio`)慣れていること。カーソルは次のページ用にサーバーが提供するブックマークであり、
不透明なカーソルとは、クライアントが解釈せずそのまま扱う値です。

上限付きのページを返し、不透明なカーソルを引き継ぎ、安定した順序を維持し、
実行可能な
[サーバー](../../../../04-PracticalImplementation/pagination/server.py) と [クライアント](../../../../04-PracticalImplementation/pagination/client.py) では公式SDKを使用します。

## ページネーションを使う理由

データベースやディレクトリ全体を返すと、メモリを使い果たし、有用な
応答が届くまで時間がかかり、クライアントのコンテキストやリクエストの予算を超えるおそれがあります。取得して
一度に処理するのは、上限付きのページにしましょう。

MCPは、 `tools/list`, `resources/list`,
`prompts/list`と `resources/templates/list`でカーソルページネーションをサポートしています。ページにはエントリーと、
次のページがある場合は `nextCursor`が含まれます。クライアントはその値をそのまま
`cursor` 次のリクエストで送信します。カーソルが存在しない、またはnullの場合は `nextCursor` ページの走査を終了します。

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

## 完全な例を実行する

このディレクトリから、Python `3.13.17`:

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
次を確認してください： `"items": ["Item 001", ... "Item 012"]` および
`"supported_versions"` を含む `2026-07-28`。正確なJSONが
1行で出力されます。途中で終了するには、Ctrl+Cを押します。

PowerShellで有効化がブロックされる場合は、代わりにインタープリターを直接使用します：
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
次に `.\.venv\Scripts\python.exe client.py` および
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` その後
インストールします。インポートに失敗する場合は、アクティブな環境でインストールコマンドが成功したことを
確認してください。

**Windowsのトラブルシューティング:** たとえ
`PYTHONUNBUFFERED=1`があっても、ディスカバリーがタイムアウトすることがあります。クライアントまたはテストが
`server/discover`の応答を待ってタイムアウトする場合は、Pythonと `mcp` のバージョンを確認し、エラーを記録して、
カタログを最後まで走査できたと思い込まないでください。

カタログは公開され、変更されることがなく、意図的に小規模です。12個のリソースを
4件ずつのページで提供します。データベースの性能や
認可を実証するものではありません。どちらのエンドポイントもローカルのstdioプロセスであり、リモートサービスではありません。

## 実装を理解する

### サーバーコールバック

[server.py](../../../../04-PracticalImplementation/pagination/server.py) は、低レベルSDKの `on_list_resources` コールバック
を使用します。ページネーションを明示的に制御する必要があるためです。コールバックとは、リクエストが届いたときに
SDKが呼び出す関数です。このコールバックはページネーションの
パラメーターを受け取り、 `ListResourcesResult`を返します。SDKはサーバーの
詳細とキャッシュヒントを追加します。privateは結果が共有キャッシュ向けではないことを意味し、
有効期間がゼロの場合、その結果を新しい結果として再利用すべきではないことを意味します。

サーバーは、カタログのバージョン
に対して `v1`発行できる正確なブックマークだけを認識します。任意の入力を検証なしでリストのオフセットに変換することはありません。
空、不正、範囲外、または古いカーソルに対しては、最初のページから黙って再開するのではなく、 `-32602`
(`Invalid Params`)を返します。この
サーバーは `""`を発行しないため、ここでは空のカーソルは単にサーバーが発行しなかった値です。
別のサーバーは、 `""` を実際のカーソルとして発行する場合があります。
[空のカーソルと省略されたカーソルを区別する](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` は同じカタログ内に存在するURIのみを解決します。不明な
項目に対しても `-32602`.

これらのブックマークの文字列表現は、クライアント向けAPIではありません。クライアントは
それを解析、インクリメントしたり、独自のブックマークを作成したりしてはいけません。

### クライアントによるページ走査

[client.py](../../../../04-PracticalImplementation/pagination/client.py) は現在のプロトコルを選択し、
`server/discover` を送信して、サーバーがサポートする機能を確認します。バージョンを選択すると、SDKは事前入力された
ディスカバリー結果も保持します。このローカルの結果だけではサーバーがリクエストを受信した証拠にならないため、クライアントは実際の応答を
確認して
使用します。

続いて、ページの走査を次のように行います：

1. カーソルを指定せずに最初のページをリクエストする。
2. 返されたエントリーを処理し、それらのリソースを読み取る。
3. 返された `next_cursor` を変更せずに引き継ぐ。
4. 次のカーソルが存在しない場合にのみ終了する。確認には `cursor is None`を使うため、
   空文字列のカーソルがある場合は走査を続けます。
5. 同じカーソルが繰り返された場合は、無限ループを避けるために拒否する。

の `iter_pages(client)` ヘルパーは [client.py](../../../../04-PracticalImplementation/pagination/client.py) で、手順1、
3、4、5を実装し、1ページずつ返します。

この小さなデモでは、出力を読みやすくするため、12個の項目名を蓄積します。
大規模なデータセットでは、すべてのエントリーを保持するのではなく、ループ内で各ページを処理するか、順次返してください。
また、アプリケーションの予算に応じて、総ページ数、経過時間、後続の
リソース読み取りにも上限を設けてください。

## 空のカーソルと省略されたカーソルを区別する

を指定しないリクエストは、最初のページを要求します。 `cursor` を指定したリクエストは、サーバーが空文字列で指定したページを
`cursor: ""` 要求します。
これらは異なるリクエストなので、異なるものとして扱ってください。

ページネーションの [仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
には、次のように記載されています：

- クライアントは、カーソルを不透明なトークンとして <strong>必ず</strong> 扱わなければなりません。
- 空文字列は有効なカーソルであるため、 <strong>決して</strong> 結果の
  終了として扱ってはなりません。
- クライアントは、欠落した <strong>を</strong> 結果の終了として扱うことが `nextCursor` 望まれます。
- 無効なカーソルは <strong>望ましくは</strong> のコードを含むエラーを返すべきです。 `-32602`.
- クライアントは <strong>決して</strong> 固定のページサイズを前提としてはなりません。

キャッシュの [仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
では、サーバーは <strong>必ず</strong> 同じ `cacheScope` を、同じリストリクエストに対するすべての応答ページに
適用しなければならないことも定めています。

練習：Pythonではカーソルを `None`. `if not cursor` と比較し、
`if cursor:` のどちらも `""` を「ページの続きなし」として扱うと、走査が早期に終了し、リストの残りが黙って失われます。TypeScriptでは、真偽値を調べるのではなく
と比較します。
`undefined` を使用します。

ページネーション [のテストでは、小規模な](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) フィクスチャサーバーを使います。最初の
は `nextCursor` です。各ケースを `""`個別にテストします：
：

| テスト | リクエスト | 確認できること |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | カーソルなし | サーバーが最初のページを返し、その `nextCursor` が `""`となるため、続きがあることを示します。 |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | サーバーが最初のページではなく、2番目のページを返します。 |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | 走査ではカーソルなしでリクエストした後、 `""`続いて `page-3`を送信し、5項目すべてを返します。また、各ページで同じ `ttlMs` と `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | キャッシュされた最初のページの後に、 `cursor: ""` | SDKクライアントがキャッシュしたのはカーソルなしのページだけであることを確認します。 `""` リクエストは引き続きサーバーに届きます。 |

テストを自分で確認するには、 `if cursor is None` を `iter_pages` から
`if not cursor` に変更して実行してください。最初の
ページしか取得されないため、走査のテストは失敗します。変更後は元に戻してください。

## カーソル方式を選ぶ

| データ | 適切な方法 | 重要な制限 |
| --- | --- | --- |
| 不変のカタログ | バージョン管理された正確なブックマーク | 古いバージョンを拒否する |
| 変更されるテーブル | 安定したキーとタイブレーカー | 挿入時の/削除時の動作を定義する |
| ある時点で固定されたスナップショットレポート | スナップショットIDと最後のキー | 保持されたスナップショットを期限切れにする |
| プライベートクエリ | 状態を保護し、呼び出し元に結び付ける | ページごとに再認可する |

複数の行でソート値が同じ場合、タイブレーカーは一意の値を追加して、
項目IDなどを使い、順序を一定に保ちます。

不透明であることは、暗号化されていることや推測不能であることを意味しません。カーソルは認証情報でも、項目を読み取る
権限でもありません。Base64はデータをテキストとして表現するもので、簡単に
デコードできます。暗号化ではありません。Base64だけでは完全性も機密性も
確保できません。機密データを扱う場合は、カーソルの状態を検証済みの
呼び出し元、クエリ、ソート順、データセットのバージョン、有効期限に結び付けてください。改ざんされた状態や
期限切れの状態を拒否し、カーソルに秘密情報を含めないようにしてください。

データベースでは、データソース側で順序付け、フィルタリング、ページ上限の適用を行ってください。
すべての行を読み込んでからスライスしても、メモリ不足の解決にはなりません。
ディレクトリの反復順序がページリクエスト間で安定していると決めつけないでください。

## 動作を検証する

プロトコル [テストでは、実際のSDK](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) クライアントとサブプロセスを使用します。次の項目を検証します：
：

- 3つすべてのページに上限があり、順序が正しく、完全で、重複しない。
- 最後のページに継続カーソルがない。
- 最初のページへのリクエストを繰り返しても、結果が決定的である。
- 無効なカーソルや古いカーソルでは、成功したようなページを返さずに失敗する。
- 一覧にあるリソースは読み取れ、不明なリソースは失敗する。
- 現在の結果型とキャッシュフィールドが存在する。

ページネーション [のテストでは、](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) を個別に確認します。これは、
で説明したように、カーソルの省略と空文字列をそれぞれ確認するものです。
[空のカーソルと省略されたカーソルを区別する](#tell-an-empty-cursor-from-an-omitted-one).
このディレクトリから、両方のファイルを実行します：

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

を使った [Inspector CLIのセットアップ](../README.md#inspector-cli-setup)では、次を実行します：

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspectorのlistコマンドはカーソルを自動的にたどり、12個すべての
エントリーを表示できます。SDKのテストを使うと、4件ずつの個々のページを確認できます。

## 学習を続ける

**確認問題：:** クライアントが `nextCursor` を変更せずに引き継がなければならないのはなぜでしょうか。サーバーが
ブックマークの意味を管理しています。ブックマークを作成したり変更したりすると、
誤ったページが選択されたり、無効なカーソルのエラーが発生したりする可能性があります。

上限付きの3ページをたどり、カーソルが認可の付与ではないことを学びました。
に戻るか、 [実践的な実装](../README.md)に戻るか、
ベストプラクティス [に進み、](../../08-BestPractices/README.md) と
[事例](../../09-CaseStudy/README.md)を確認してください。コンテキスト管理についてさらに詳しく知るには、
任意の [コンテキストエンジニアリング](../../05-AdvancedTopics/mcp-contextengineering/README.md) レッスンを参照してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->