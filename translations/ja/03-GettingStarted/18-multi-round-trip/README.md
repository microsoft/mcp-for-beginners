# 複数回の往復を伴うユーザー入力

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

元のツール要求を開いたままにせず、ユーザーにノートのスタイルを選んでもらいます
を開いたままにせず、サーバーは `input_required`を返します。クライアントは選択結果を取得して
新しいリクエストIDで再試行します。このツールはテキストをプレビューするだけで、
モデルの呼び出し、ファイルの保存、現実世界での操作は行いません。

## 学習目標

- 各リクエストのクライアント機能でフォームによるエリシテーションを通知する。
- を認識し、保護された `input_required`, `inputRequests`を認識する `requestState`.
- 状態を変更せずにそのまま返し、 `inputResponses` 新しいJSON-RPC IDを使用する。
- 承諾、拒否、キャンセル、不正な回答、期限切れ状態を処理する。
- 再生防止を主張したり、ユーザー入力を認可として扱ったりせずに、呼び出し元と引数に継続状態を結び付ける
  処理を行う。
- クライアントが認識しない `resultType` を拒否し、それを完了として扱わない
  ようにする。
- URLモードのエリシテーションで秘密情報を収集する。正確な宛先を表示して同意を求め、事前取得は決して行わず、結果を得るために元のリクエストを再試行する。
  同意を求め、事前取得は決して行わず、結果を得るために元のリクエストを再試行する。

## 前提条件

を完了してください [クライアントのレッスン](../02-client/README.md) と
[ステートレスリクエスト](../17-stateless-core/README.md)。実装を選択してください。

| 言語 | ランタイム | 固定するSDKバージョン | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonの解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | モジュラーパッケージ 2.4.0、Nodeアダプター 2.1.2 | [TypeScriptの解答](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404、 `net10.0` | `ModelContextProtocol` および ASP.NET Core 統合 2.4.1 | [C# の解答](solution/dotnet/README.md) |

クラウドリソースやモデルの認証情報は必要ありません。これらはリポジトリの
対象バージョンであり、最初にサポートされたリリースではありません。詳しくは
[サポート下限の表](../../working/mcp-2026-07-28-migration.md#sdk-support).
JavaにはURLモードのクライアントのみあります。以下を参照してください。
[互換性演習 (Java)](#parity-exercise-java)。Rustはここでは実装されていません。
実装がないことは、SDKの機能上の制限を示すものではありません。

## やり取りを実行して確認する

各言語のREADMEに従ってください。クライアントは既定で実際のSTDIOサーバーを起動します。
HTTPの場合は、サーバーを次のように起動し、 `--http`を
`--url http://127.0.0.1:8018/mcp` クライアントに渡します。

| 段階 | 実際の動作 |
| --- | --- |
| 入力前 | クライアントは `preview_note` を `topic: "MCP"` フォームによるエリシテーション機能のメタデータとともに呼び出します。 |
| 入力が必要 | サーバーはそのリクエストに対し、 `resultType: "input_required"`、 `style` メソッドが `elicitation/create`である入力リクエスト、および保護された継続状態を返します。 |
| ユーザーの判断 | クライアントは `brief`, `detailed`, `decline`または `cancel`を尋ねます。認識されない入力は承認として扱われません。サーバーからクライアントへのリクエストはプッシュされません。 |
| 再試行 | クライアントは同じ引数で同じツールを、新しいJSON-RPC ID、正確な `requestState`、および `inputResponses.style`を使って呼び出します。必要なメタデータはすべて再送されます。 |
| 完了 | サーバーは状態と回答を検証し、 `resultType: "complete"`を返します。承諾の場合は `brief` が返され、 `brief note about MCP`拒否の場合は/キャンセルの場合は、ノートを含まないエラー結果が返されます。 |

PythonとTypeScriptでは2回の呼び出しを明示的に示します。C# ではSDKの
エリシテーションハンドラーと自動再試行を使用します。ワイヤーテストでは、新しいID、
変更されていない状態、引数、入力レスポンスを検証し、それらを前提とはしません。

この機能がない状態でフォーム入力を要求すると、 `-32021`が返されます。PythonとC#
ではツール呼び出しごとに明示的に確認します。TypeScriptのエリシテーションヘルパーは、入力リクエストを返す際に
を確認します。回答がない場合の再質問も含まれます。
すでに完了したプレビューを返すのにエリシテーションは必要ありません。3つすべての
SDKクライアントは再試行でもフォーム機能を通知し続けます。

### を確認する `resultType` 操作の前に

の [基本プロトコル](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
では、結果について3つのルールを定めています。

- 結果には <strong>必ず</strong> 含めなければなりません `resultType`。リビジョン 2026-07-28 のサーバーがこれを省略すると、
  無効な結果を送信したことになります。
- クライアントが認識しない `resultType` 値は <strong>必ず</strong> 無効として扱わなければなりません
  。サポート対象はコア値、 `complete` 、および
  `input_required`機能を通じて通知された拡張機能の値です。このクライアントは何も通知しません。
  機能を通じて通知された拡張機能の値です。このクライアントは何も通知しません。
- クライアントは <strong>必ず</strong> が存在しない場合、 `resultType` を `complete` に限って
  扱わなければなりません
  このフィールドを送信しない旧バージョンのプロトコルを使うサーバーとの後方互換性のために限ります。

Python SDKは、2026-07-28の `resultType` 接続で
がないツール結果を拒否しますが、 `"mystery"`のような未知の文字列は受け入れます。Python
クライアントは、小さな `known()` チェックを追加してこの問題を補い、結果を表示する代わりにエラーを発生させます。
結果を表示する代わりにエラーを発生させます。 `test_result_type.py` 実際のサーバーに対して両方のケースを検証します。
両方のケースを実際のサーバーに対して検証します。

## 継続状態を保護する

> [!WARNING]
> HTTPモードでは、教材用の公開IDである `Bearer local-alice` と
> `Bearer local-bob`を使用します。これらは本番環境での認証ではありません。別のローカル
> ユーザーがどちらのIDにもなりすますことができます。リスナーはループバックにバインドし、Hostを制限し、
> ブラウザーのOriginヘッダーを拒否します。外部公開やトンネル接続はしないでください。

サーバーはこのローカル境界でIDを特定し、決して `clientInfo`
やツール引数から特定しません。STDIOではプロセス境界を使用し、 `local-process`.
本番環境では、独立して検証された認証情報と呼び出しごとの
認可が必要です。

| 実装 | 状態の保護 |
| --- | --- |
| Python | `RequestStateSecurity` ランダムなプロセス内キー、有効期限、SDKのリクエストバインディング、呼び出し元バインディングのコールバックを使用します。 |
| TypeScript | `createRequestStateCodec` ランダムなキーと有効期限を使用します。署名されたメソッドと/呼び出し元のバインディングに加え、保護されたツールの/トピック値を再試行時に検証します。トークンには署名が付けられますが、 <strong>暗号化はされません</strong>. |
| C# | ASP.NET Coreの一時的で有効期限付きのデータ保護を使用します。保護された呼び出し元、メソッド、ツール、トピックを再試行時に検証します。キーはユーザープロファイルに書き込みません。 |

状態は10分後に期限切れになります。テストでは `SAMPLE_STATE_TTL_SECONDS=1` を設定し、
長時間待たずに期限切れを検証します。すべての実装で、再起動するとキーは失われます。
実際のマルチインスタンス環境では、安全に共有されるキーと
一貫したID境界が必要です。

トークンはクライアントにとって不透明なままにし、秘密情報を含めないでください。整合性と
有効期限があっても、トークンが一度しか使えないとは限りません。テストでは有効な
継続状態を意図的に再生し、同じ無害なプレビューが返されることを確認します。変更を伴うツールには、
永続的で呼び出し元に結び付いた冪等性、またはトランザクションによるノンス消費が必要です。
入力検証とユーザーの同意は、認可の代わりにはなりません。

## 動作を検証する

各言語では、実際のSDKサーバーに対して同じ5つのテストを実行します。テストでは、
両方のトランスポート、実際のSDKクライアント、宣言された機能、承諾、/拒否、/
キャンセル、無効なスタイル、回答の欠落、改ざん、呼び出し元、/トピックの変更、
有効期限、安全な再生を検証します。転送HTTPレコーダーは、SDKクライアントの再試行IDが新しいことと、状態が正確にエコーされることを確認します。テストでは決定的な回答を、
テストで起動したクライアントにのみ与えます。通常のクライアントはユーザーの選択を待ちます。
通常のクライアントはユーザーの選択を待ちます。

Inspector 2.18.0をモダンモードで使用して各サーバーを検出し、 `preview_note`.
ツールの検出を行います。記録されているInspector 2.17.0の確認では **ツールの検出を行いましたが、**, 対話型のMRTR完了は確認していません
完全な入力のやり取りにはSDKクライアントかテストを使用してください。

HTTPテストは、サーバーが実際の `server/discover`
リクエストに応答してから開始します。共通の `readiness.py` ヘルパーはバックオフしながら最大20
秒間再試行し、その後は最後のエラーを返して失敗します。これにより、マシンの動作が遅くても誤った失敗にはなりません。
サーバーはURLを出力する前にリッスンを開始します。

## 認証情報を漏らさず、ブラウザーで確認する

フォームは、受付係の質問に声を出して答えるようなものです。受付係が
あなたの答えを聞いて伝えます。URLモードは、受付係が銀行専用の
個室を案内するようなものです。個室で暗証番号を入力するので、受付係には
聞こえません。戻ってくると、
受付係が銀行に再度問い合わせ、手続きが完了したかを伝えます。

この演習では、受付係はMCPクライアント、個室はサーバーが
ホストする小さなページ `127.0.0.1`で、再度問い合わせることは元のツール呼び出しを
再試行することです。 `demo_forecast` ツールは、架空の予報を返す前に架空のAPIキーを必要とします。
キーがクライアント、そのログ、モデルに渡ることはありません。
この部分はPythonのみで実装されています。

### フォームモードとURLモードを選ぶ

| | フォームモード (`preview_note`) | URLモード (`demo_forecast`) |
| --- | --- | --- |
| サーバーが送信するもの | `mode: "form"`, `message`、および `requestedSchema` | `mode: "url"`, `message`、および `url`。フィールドなし |
| ユーザーが回答する場所 | クライアント独自のUI | ブラウザー内のサーバーページ |
| クライアントが返すもの | `accept` とともに `content`, `decline`、または `cancel` | `accept` (同意のみ), `decline`、または `cancel`。内容なし |
| 回答を見る人 | クライアント、その後サーバー | サーバーのみ |
| 用途 | ノートのスタイルなど、機密性のない選択 | パスワード、APIキー、アクセストークン、支払い認証情報 |
| クライアントのオプトイン | `elicitation.form` (空の `elicitation` オブジェクトもフォームモードを意味します) | `elicitation.url` |

> [!IMPORTANT]
> サーバーは <strong>決して</strong> パスワード、APIキー、アクセス
> トークン、支払い認証情報の要求にフォームモードを使用してはならず、 <strong>必ず</strong> それらにはURLモードを使用しなければなりません
> ([エリシテーション：ユーザーとの対話モデル](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> デモであっても、フォームにパスワード欄を追加してはいけません。

### やり取りを追う

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **オプトインする.** クライアントは
   `{"elicitation": {"form": {}, "url": {}}}` 各リクエストの
   `_meta["io.modelcontextprotocol/clientCapabilities"]`で機能を宣言します。サーバーは <strong>決して</strong>
   クライアントがサポートしないモードを送信してはなりません
   ([機能](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   がない場合、サーバーは `url`エラーを返し、 `-32021` を含めます
   `data.requiredCapabilities` リンクは作成されません。秘密情報にはフォームモードを使用できないため、フォームへのフォールバックはありません。
   秘密情報にはフォームモードを使用できないため、フォームへのフォールバックはありません。Python SDKは、何らかの
   を渡すと、常に両方のモードを通知するため、 `elicitation_callback`は `url_client.py` 表示できない
   フォームリクエストをキャンセルします。
2. **不透明な方法で関連付ける.** リンクの末尾にはランダムな32文字のIDがあります。そこには
   ユーザー名、都市名、キーは含まれません。サーバーは所有者と有効期限を独自のメモリに保持し、同じIDを
   に含めます。そのIDは `requestState`によって `MCPServer` 保護されるため、
   クライアントが読み取ったり変更したりすることはできません。
3. **同意を求める.** クライアントは、要求元のサーバーと理由、
   完全なURL、強調表示したホストを示し、さらにPunycode、URLより
   前のテキスト、 `@`HTTPSでないページへの警告を表示します。ブラウザーを `open` 開くのは
   だけです。クライアントはURLもそのメタデータも取得しません。
4. **別の経路で完了する.** ページがキーを受け付けるのは、リクエストを開始した本人から、
   ページ自身のオリジン経由で、一度だけです。
5. **結果を得るために再試行する.** `accept` は「同意した」という意味であり、「完了した」という意味ではありません。
   クライアントは元の `tools/call` を新しいJSON-RPC ID、
   同じ引数、正確な `requestState`、および `inputResponses.connect`.
   を使って再試行します。サーバーは独自のストアを確認します。ページでの手続きが完了していない場合、サーバーは
   同じリンクを含む別の `input_required` を返し、クライアントは
   再度同意を求めません
   ([URLモードのリクエスト](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

リビジョン 2026-07-28では `notifications/elicitation/complete` と
`elicitationId` フィールドが削除されました。クライアントは元の
リクエストを再試行して結果を確認します。再試行を関連付ける必要があるサーバーは、独自の識別子を
`requestState` ([変更履歴の項目11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
完了通知を待たないでください。

### URLモードのラボを実行する

次の `solution/python`を、
[Pythonのソリューション](solution/python/README.md) からの環境を有効にした状態で実行します:

```powershell
python -W error url_client.py
```

次を入力します `open`。既定のブラウザーでページが開きます。次のユーザーとしてサインインします: `local-process`,
たとえば `demo-key-12345` (8～64文字の英字、数字、ハイフン、または
アンダースコア)を入力し、 <strong>接続</strong>. ターミナルに戻り、Enterキーを押します。
ポートとリンクIDは実行するたびに異なります:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

入力が終わる前にEnterキーを押すと、2つ目の
`input_required` 行が表示されます。また `The server says the browser step isn't finished yet.`
もう一度実行して `decline` を入力すると、明確な失敗結果が表示されます:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

を使うと、ブラウザーを開かずにURLを出力できます。HTTPの場合は、 `--no-browser` を実行します。
別のターミナルで `python -W error url_server.py --http` を実行し、
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` をもう一方のターミナルで実行します。
クライアントは `Bearer local-alice`を送信するため、ページにサインインする際は `local-alice`.
これらの学習用サインインは公開されています。実際のページでは、たとえば
OpenID Connectセッションなど、独自のサインインを使用します。

### ラボがセキュリティルールを満たす仕組み

すべてのルールは、特に注記がない限り
[エリシテーションのページ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
に記載されています。

| ルール | 強度 | このラボでの実装 |
| --- | --- | --- |
| 情報を要求しているサーバーを明示する | クライアント <strong>必須</strong> | プロンプトにサーバー名とトランスポートが表示されます。 |
| 明確な拒否およびキャンセルの選択肢を提示する | クライアント <strong>必須</strong> | `decline` および `cancel` がプロンプトに表示されます。 `cancel` 待機中にも表示されます。 |
| URLやそのメタデータを事前取得しない | クライアント <strong>禁止</strong> | クライアントはページに接続しません。テストでは、ページへのすべてのリクエストがカウントされます。 |
| 明示的な同意なしにURLを開かない | クライアント <strong>禁止</strong> | のみが `open` ブラウザーを起動します。 |
| 同意を得る前にURL全体を表示する | クライアント <strong>必須</strong> | `Full URL:` 行では、非ASCII文字がエスケープされます。 |
| ドメインを強調表示し、Punycodeについて警告する | クライアント <strong>推奨</strong> | `Destination: >>> host <<<` および警告が表示されます。 |
| クライアントとモデルにコンテンツや入力を見せずにURLを開く | クライアント <strong>必須</strong> | システムブラウザーで開き、クライアントはページを読み取りません。 |
| URLにエンドユーザーデータや認証済みアクセス情報を含めない | サーバー <strong>禁止</strong> | リンクにはランダムなIDのみが含まれ、ページへのサインインは引き続き必要です。 |
| 手順を完了するユーザーは、開始したユーザーと同じである | サーバー <strong>必須</strong> | ページへのサインインは、リンクを作成した呼び出し元と一致する必要があります。 |
| エリシテーションをクライアントとユーザーのIDに紐付ける | サーバー <strong>必須</strong> | リンクと封印済みの `requestState` は呼び出し元に紐付けられます。 |
| 認証情報はクライアントを経由せず、サーバーからクライアントに送信されない | <strong>必須</strong> ([OAuthフローのセクション](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | ツールの結果には、キーがサーバー上に留まったことだけが示されます。 |
| 拒否とキャンセルを処理する | サーバー <strong>必須</strong> | サーバーはリンクを破棄し、エラー結果を返します。 |
| 開発時以外はHTTPSを使用する | サーバー <strong>推奨</strong> | ループバックHTTPはこのラボでのみ使用します。 |

これらの選択は練習用であり、プロトコルのルールではありません。各リンクは一度だけ使用でき、
10分後にリクエスト状態とともに期限切れになります。また、ページは `Host`
と `Origin` を確認し、 `no-store` 制限的なコンテンツセキュリティポリシーを送信します。
URLモードはサードパーティーのサービスに接続するもので、MCPサーバーへのサインインではありません。
サーバーは <strong>禁止</strong> 自サーバーのユーザー認証にURLモードを利用すること。

### URLモードを検証する

では、 `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

と `Ran 27 tests` を確認します。テストでは、注記がない限り、注入された `OK`コールバックを通じてユーザーに代わって回答し、ローカルHTTPクライアントを使ってブラウザーとして動作するため、実際のブラウザーは
起動しません。
検証できたこと

| テスト対象 | では `test_url_mode.py` を確認します（注記がない限り）。 |
| --- | --- |
| ローカルでのオプトイン | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| 宛先と同意の厳密な確認 | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| 事前取得なし | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| 不透明な相関ID | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| シークレットがクライアントに渡らない | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| 結果の再試行。 `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| フォームとURL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| 拒否は明確な失敗結果になる | `test_decline_discards_the_link_and_a_replay_starts_over` |
| 開始と完了のユーザーが同一 | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| 不明な `resultType` は無効 | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### 同等性の演習 (Java)

URLモードのクライアントをJava SDKの最新APIに移植します
(`io.modelcontextprotocol.modern`)。実装例は
[Java URLモードクライアント](solution/java/README.md)にあります。これはクライアントのみで、
Pythonの `url_server.py`.

1. 各リクエストのクライアント機能で `elicitation.url` を通知します。
2. ツールが `input_required` をURLモードのリクエストとともに返したら、
   サーバー名、URL全体、ホストを表示し、その後 `open`, `decline`または
   `cancel`.
3. の後にのみURLを開きます `open`、 `java.awt.Desktop.browse` または
   を出力します。クライアントからURLへHTTPリクエストを送信してはいけません。
4. 元の `tools/call` を、新しいリクエストID、同じ
   引数、正確な `requestState`、および `inputResponses.connect`.
5. 次のもの以外の `resultType` を拒否します: `complete` または `input_required`.
6. を指定し、 `url_server.py --http` と
   `complete:` の行がPythonクライアントと同じように出力されることを確認します。 `error: decline:` 実装例にはJUnitテストが4つあり、

6つのシナリオを実行して、JavaとPythonのトランスクリプトを行ごとに比較します。未解決の問題が1つあります: `parity_check.py` Java SDK 2.2.0は
がない結果を
として受け入れます。 `resultType` これは `complete`の場合も同様で、
2026-07-28のサーバーからの応答でも該当し、同等性テストで記録されています。実際のブラウザーを開く動作は
<strong>未検証</strong>; 自動チェックでは `--no-browser`.

## 置き換えるもの

エリシテーションでは、現在の
[MRTRパターン](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
を使用します。非推奨のSamplingやRootsのペイロードを、推奨APIとして扱うものではありません。
モデル生成には、既存の
[直接プロバイダーのクライアント](../03-llm-client/README.md) または
[モデルを直接呼び出す方法 (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
を使用します。コンテキストには、 [許可リストに登録したドキュメント引数](../17-stateless-core/README.md).
を参照してください。 [レッスン3.14で移動された内容は、](../14-sampling/README.md) および
[非推奨レジストリ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## 出典情報

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  および `src/mcp/server/mcpserver/tools/base.py`;
  [MRTRガイド](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  と `packages/server/src/server/requestStateCodec.ts`
  ([ソース](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  と `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([ソース](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URLモードは、インストール済みの `mcp==2.3.0` 型 `ElicitRequestURLParams` を使用し、
  `InputRequiredResult` (`mcp_types/_types.py`)。クライアント機能は
  に由来し、 `ClientSession` (`mcp/client/session.py`)フォームモードとURLモードを両方とも宣言します。これは、
  が設定されている場合は常に `elicitation_callback` ためです。
- 仕様: [エリシテーション](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [マルチラウンドトリップリクエスト (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` のルール](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  および [変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

記録された実行内容と制限事項は、 [移行レポート](../../working/mcp-2026-07-28-migration.md).
に記載されています。 [モジュールの学習パス](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->