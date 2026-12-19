# 複数ラウンドトリップでのユーザー入力

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

元のツールリクエストを開いたままにせず、ユーザーにメモのスタイルを選んでもらいます
open。サーバーは `input_required`を返します。クライアントはユーザーの選択を取得し、
新しいリクエストIDで再試行します。このツールはテキストをプレビューするだけです。
モデルを呼び出したり、ファイルを保存したり、現実世界で何かを実行したりはしません。

## 学習目標

- 各リクエストのクライアント機能でフォームによる elicitation を通知する。
- を認識し、 `input_required`, `inputRequests`および保護された `requestState`.
- を変更せずにエコーし、新しいJSON-RPC IDを使用する。 `inputResponses` と新しいJSON-RPC IDで
- 承認、拒否、キャンセル、不正な回答、期限切れの状態を処理する。
- 再生防止を主張したり、ユーザー入力を認可として扱ったりせずに、継続処理を呼び出し元と引数に
  紐付ける。
- クライアントが認識しない `resultType` を完了として扱わず、拒否する。
  。
- URLモードのelicitationでシークレットを収集する。正確な宛先を表示し、同意を求め、先読みは決して行わず、結果を得るため元のリクエストを再試行する。
  同意を求め、先読みは決して行わず、結果を得るため元のリクエストを再試行する。

## 前提条件

次を完了してください： [クライアントのレッスン](../02-client/README.md) および
[ステートレスリクエスト](../17-stateless-core/README.md)。実装を選択してください：

| 言語 | ランタイム | 固定SDKバージョン | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonの解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0、Node adapter 2.1.2 | [TypeScriptの解答](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404、 `net10.0` | `ModelContextProtocol` およびASP.NET Core integration 2.4.1 | [C# の解答](solution/dotnet/README.md) |

クラウドリソースやモデルの認証情報は不要です。これらはリポジトリで
対象とする固定バージョンであり、対応する最初のリリースではありません。
[対応最低バージョン表](../../working/mcp-2026-07-28-migration.md#sdk-support).
JavaにはURLモードのクライアントのみがあります。次を参照してください：
[同等性演習 (Java)](#parity-exercise-java)。Rustはここでは実装されていません。
これはSDK機能の制限を示すものではありません。

## やり取りを実行して確認する

各言語のREADMEに従ってください。クライアントは既定で実際のSTDIOサーバーを起動します。
HTTPの場合は、次のコマンドでサーバーを起動し、 `--http`をクライアントに渡します。
`--url http://127.0.0.1:8018/mcp` をクライアントに渡します。

| 段階 | 実際の動作 |
| --- | --- |
| 入力前 | クライアントが `preview_note` を `topic: "MCP"` およびフォームelicitation機能のメタデータとともに呼び出す。 |
| 入力が必要 | サーバーはそのリクエストを `resultType: "input_required"`、 `style` メソッドが `elicitation/create`である入力リクエストと、保護された継続状態で完了する。 |
| ユーザーの選択 | クライアントは `brief`, `detailed`, `decline`または `cancel`を尋ねる。認識できない入力は承認とは見なされない。サーバーからクライアントへのリクエストはプッシュされない。 |
| 再試行 | クライアントは同じツールを同じ引数で、新しいJSON-RPC ID、正確な `requestState`、および `inputResponses.style`で呼び出す。必須のメタデータはすべて再送信される。 |
| 完了 | サーバーは状態と回答を検証し、 `resultType: "complete"`を返す。承認の場合は `brief` が `brief note about MCP`となる。拒否または/キャンセルの場合は、メモを含まないエラー結果が返る。 |

PythonとTypeScriptでは2回の呼び出しが明示されています。C# ではSDKの
elicitationハンドラーと自動再試行を使用します。ワイヤーテストで新しいID、
変更されていない状態、引数、入力応答を確認し、これらを前提としません。

その機能なしでフォーム入力を要求すると、 `-32021`が返ります。PythonとC#
では各ツール呼び出しで明示的に確認します。TypeScriptのelicitationヘルパーは、入力リクエストを返す際に
を確認します。回答がない場合の再プロンプトも対象です。すでに完了したプレビューを返すためにelicitationを必須とはしません。3つの
SDKクライアントはいずれも再試行時にフォーム機能を引き続き通知します。
SDKクライアントはいずれも再試行時にフォーム機能を引き続き通知します。

### 実行前に `resultType` を確認する

基本的な [プロトコル](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
では、結果に関する3つの規則が定められています：

- 結果には <strong>必ず</strong> を含めなければなりません。 `resultType`revision 2026-07-28のサーバーがこれを省略すると、
  無効な結果を送信したことになります。
- クライアントが認識しない `resultType` 値は <strong>必ず</strong> 無効として扱わなければなりません。サポートされる値はコアの値、
  、および `complete` から通知された拡張機能の値です。
  `input_required`このクライアントは何も通知しません。
  このクライアントは何も通知しません。
- クライアントは <strong>必ず</strong> が存在しない場合、 `resultType` を `complete` とだけ見なさなければなりません。これは
  このフィールドを送信しない旧プロトコルリビジョンのサーバーとの
  後方互換性のためです。

Python SDKは、2026-07-28の `resultType` 接続で
のないツール結果を拒否しますが、 `"mystery"`のような未知の文字列は受け入れます。Python
クライアントは、小さな `known()` チェックを追加してこの差を埋め、結果を表示する
代わりにエラーを発生させます。 `test_result_type.py` 実際のサーバーに対して両方のケースを検証します。
実際のサーバーに対して両方のケースを検証します。

## 継続状態を保護する

> [!WARNING]
> HTTPモードでは、教育用の公開ID `Bearer local-alice` と
> `Bearer local-bob`を使用します。これらは本番環境で使える認証ではありません。他のローカルユーザーがどちらかになりすますことができます。
> リスナーはloopbackにバインドし、Hostを制限し、ブラウザーのOriginヘッダーを拒否します。
> 外部に公開したり、トンネル経由で接続したりしないでください。

サーバーはこのローカル境界でIDを導出し、 `clientInfo`
やツール引数から導出することはありません。STDIOではプロセス境界を使用し、 `local-process`.
本番環境では、独立して検証された認証情報と呼び出しごとの
認可が必要です。

| 実装 | 状態の保護 |
| --- | --- |
| Python | `RequestStateSecurity` ランダムなプロセスローカルキー、有効期限、SDKリクエストのバインディング、呼び出し元バインディングのコールバックを使用。 |
| TypeScript | `createRequestStateCodec` ランダムキーと有効期限を使用。署名されたメソッド、/呼び出し元のバインディング、および保護されたツールの/トピック値を再試行時に検証します。トークンには署名が施されますが、 <strong>暗号化はされません</strong>. |
| C# | ASP.NET Coreの一時的で有効期限付きのデータ保護を使用。保護された呼び出し元、メソッド、ツール、トピックを再試行時に検証します。ユーザーのプロファイルにはキーを書き込みません。 |

状態は10分後に期限切れになります。テストでは `SAMPLE_STATE_TTL_SECONDS=1` を
に設定し、長時間待たずに期限切れを検証します。すべての実装で、再起動するとキーは失われます。
実際の複数インスタンス環境では、安全に共有されるキーと
一貫したID境界が必要です。

トークンはクライアントから見えないようにし、シークレットを含めないでください。整合性と
有効期限があっても、トークンが一度しか使えないわけではありません。テストでは有効な継続を意図的に再生し、同じ無害なプレビューを受け取ります。
変更を伴うツールでは、永続的で呼び出し元に紐付いた冪等性、またはトランザクションによるノンスの消費が必要です。
入力の検証とユーザーの同意は、認可の代わりにはなりません。
入力の検証とユーザーの同意は、認可の代わりにはなりません。

## 動作を検証する

各言語では、実際のSDKサーバーに対して同じ5つのテストを実行します。テストでは
両方のトランスポート、実際のSDKクライアント、宣言された機能、承認、/拒否、/
キャンセル、不正なスタイル、未回答、改ざん、呼び出し元、/トピックの変更、
有効期限、安全な再生を検証します。HTTP転送レコーダーはSDKクライアントの
新しい再試行IDと正確な状態エコーを確認します。テストでは、テストが起動したクライアントにのみ決定的な回答を与えます。通常のクライアントはユーザーの選択を待ちます。
通常のクライアントはユーザーの選択を待ちます。

Inspector 2.18.0をモダンモードで使用し、各サーバーを検出して `preview_note`.
ツールを一覧表示します。記録されたInspector 2.17.0の確認では、 <strong>ツールの検出を</strong>, 確認しましたが、インタラクティブなMRTRの
完了は対象外です。入力全体のやり取りにはSDKクライアントまたはテストを使用してください。

HTTPテストは、サーバーが実際の `server/discover`
リクエストに応答してから開始します。共通の `readiness.py` ヘルパーは最大20秒間、バックオフを伴って再試行し、
その後、最後のエラーを返して失敗します。そのため、マシンが遅くても
誤った失敗にはなりません。サーバーはURLを出力する前にリッスンを開始します。

## 認証情報を公開せずにブラウザーで尋ねる

フォームは、受付係の質問に声に出して答えるようなものです。受付係は答えを聞いて、それを伝えます。
URLモードは、受付係が銀行の専用個室を案内するようなものです。そこでPINを入力すれば、
受付係に聞かれることはありません。戻ってくると、受付係が銀行にもう一度尋ね、
銀行が完了したかどうかを伝えます。
銀行が完了したかどうかを伝えます。

このラボでは、受付係はMCPクライアント、個室はサーバーがホストする小さなページで、
サーバーがホストする小さなページであり、 `127.0.0.1`もう一度尋ねるとは、元のツール呼び出しを再試行することです。
この `demo_forecast` ツールは、作り物の予報を返す前に、作り物のAPIキーを必要とします。
キーがクライアント、そのログ、モデルに渡ることはありません。
この部分はPythonのみで実装されています。

### フォームモードとURLモードの選択

| | フォームモード (`preview_note`) | URLモード (`demo_forecast`) |
| --- | --- | --- |
| サーバーが送信するもの | `mode: "form"`, `message`および `requestedSchema` | `mode: "url"`, `message`および `url`。フィールドなし |
| ユーザーが回答する場所 | クライアント独自のUI | ブラウザー内のサーバーページ |
| クライアントが返すもの | `accept` と `content`, `decline`、または `cancel` | `accept` (同意のみ), `decline`、または `cancel`。内容なし |
| 回答を見られる人 | クライアント、次にサーバー | サーバーのみ |
| 用途 | メモのスタイルなど、機密ではない選択肢 | パスワード、APIキー、アクセストークン、支払い認証情報 |
| クライアントのオプトイン | `elicitation.form` (空の `elicitation` オブジェクトもフォームを意味します) | `elicitation.url` |

> [!IMPORTANT]
> サーバーは <strong>絶対にしてはならない</strong> パスワード、APIキー、アクセス
> トークン、または支払い認証情報の要求にフォームモードを使うことはできません。また、 <strong>必ず</strong> これらにはURLモードを使用しなければなりません
> ([Elicitation：ユーザーインタラクションモデル](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> デモであっても、フォームにパスワード欄を追加しないでください。

### やり取りの流れ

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

1. **オプトインする.** クライアントは各リクエストの
   `{"elicitation": {"form": {}, "url": {}}}` で
   `_meta["io.modelcontextprotocol/clientCapabilities"]`を宣言します。サーバーは <strong>絶対に</strong>
   クライアントがサポートしていないモードを送信してはなりません
   ([機能](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   がなければ、 `url`サーバーはエラーを返し、 `-32021` となります。
   `data.requiredCapabilities` リンクは作成されません。シークレットにはフォームモードを使えないため、フォームへのフォールバックもありません。
   Python SDKは、何らかの
   を渡すと、常に両方のモードを通知するため、 `elicitation_callback`が `url_client.py` 表示しないフォームリクエストはキャンセルされます。
   表示しないフォームリクエストはキャンセルされます。
2. **情報を露出させずに関連付ける.** リンクの末尾にはランダムな32文字のIDがあります。そこには
   ユーザー名、都市名、キーは含まれません。サーバーは所有者と有効期限を独自のメモリに保持し、同じIDを
   にも格納します。 `requestState`これにより `MCPServer` クライアントが読み取ったり変更したりできないよう封印します。
   クライアントが読み取ったり変更したりできないよう封印します。
3. **同意を求める.** クライアントは、どのサーバーが何のために要求しているかを、
   完全なURLと強調表示されたホストとともに示し、Punycode、テキストの
   前置、 `@`HTTPSではないページに対する警告も表示します。ブラウザーを開くのは `open` だけです。それ以外の回答はすべてキャンセルになります。クライアントはURLやそのメタデータを取得しません。
   クライアントはURLやそのメタデータを取得しません。
4. **別経路で完了する.** ページは、リクエストを開始した本人からのみキーを受け付け、
   そのオリジンからのみ、一度だけ受け付けます。
5. **結果を得るために再試行する.** `accept` は「同意しました」を意味し、「完了しました」を意味するものではありません。
   クライアントは元の `tools/call` を、新しいJSON-RPC ID、
   同じ引数、正確な `requestState`、および `inputResponses.connect`.
   で再試行します。サーバーは独自のストアを確認します。ページでの処理が完了していなければ、サーバーは
   を同じリンクとともに再度返し、クライアントは `input_required` を同じリンクとともに再度返し、クライアントは
   同意を再び求めません
   ([URLモードのリクエスト](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

revision 2026-07-28では、 `notifications/elicitation/complete` と
`elicitationId` フィールドが削除されました。クライアントは元の
リクエストを再試行して結果を確認します。再試行を関連付ける必要があるサーバーは、独自の識別子を
`requestState` ([changelog item 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
完了通知を待たないでください。

### URLモードのラボを実行する

次の `solution/python`で、
[Pythonの解答](solution/python/README.md) を有効にして:

```powershell
python -W error url_client.py
```

入力します `open`。既定のブラウザーでページが開きます。次の名前でサインインし、 `local-process`,
次のような架空のキーを入力します（ `demo-key-12345` (8～64文字の英字、数字、ハイフン、または
アンダースコア)）を使い、［ <strong>接続</strong>. ターミナルに戻り、Enterキーを押します。
ポートとリンクIDは実行ごとに異なります:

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

入力が終わる前にEnterキーを押すと、2行目が
`input_required` 表示され、 `The server says the browser step isn't finished yet.`
もう一度実行して、 `decline` と入力すると、明確な失敗結果が表示されます:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

ブラウザーを開かずにURLを表示するには、 `--no-browser` を使います。HTTPの場合は、
を1つ目のターミナルで実行し、 `python -W error url_server.py --http` をもう1つのターミナルで
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` 実行します。
クライアントは `Bearer local-alice`を送信するため、ページにサインインする際は `local-alice`.
学習用のサインインは公開されています。実際のページでは、独自のサインイン（
OpenID Connectセッションなど）を使います。

### ラボがセキュリティルールを満たす方法

特に記載がない限り、すべてのルールは
[elicitationページ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
に由来します。

| ルール | 強度 | このラボでの実装 |
| --- | --- | --- |
| 情報を要求しているサーバーを示す | クライアント **MUST** | プロンプトにサーバー名とトランスポートを表示します。 |
| 明確な拒否とキャンセルの選択肢を提示する | クライアント **MUST** | `decline` と `cancel` をプロンプトに表示し、 `cancel` 待機中にも表示します。 |
| URLやそのメタデータを事前取得しない | クライアント **MUST NOT** | クライアントはページに接続しません。テストではすべてのページリクエストをカウントします。 |
| 明示的な同意なしにURLを開かない | クライアント **MUST NOT** | ブラウザーを起動するのは `open` だけです。 |
| 同意を得る前にURL全体を表示する | クライアント **MUST** | `Full URL:` 行を表示し、非ASCII文字はエスケープします。 |
| ドメインを強調表示し、Punycodeについて警告する | クライアント **SHOULD** | `Destination: >>> host <<<` と警告を表示します。 |
| クライアントとモデルがコンテンツや入力を見られないようにURLを開く | クライアント **MUST** | システムブラウザーで開き、クライアントはページを読み取りません。 |
| URLにエンドユーザーデータや事前認証済みアクセスを含めない | サーバー **MUST NOT** | リンクに含まれるのはランダムIDのみで、ページへのサインインは引き続き必要です。 |
| 手順を完了するユーザーと開始したユーザーを一致させる | サーバー **MUST** | ページへのサインインは、リンクを作成した呼び出し元と一致する必要があります。 |
| elicitationをクライアントとユーザーのIDに紐付ける | サーバー **MUST** | リンクと封印された `requestState` は呼び出し元に紐付けられます。 |
| 認証情報はクライアントを経由せず、サーバーからクライアントにも送信されない | **MUST** ([OAuthフローのセクション](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | ツールの結果には、キーがサーバー上に留まったことだけが示されます。 |
| 拒否とキャンセルを処理する | サーバー **MUST** | サーバーはリンクを破棄し、エラー結果を返します。 |
| 開発環境以外ではHTTPSを使う | サーバー **SHOULD** | ループバックHTTPを使うのは、このラボに限ります。 |

これらの選択は練習用であり、プロトコルのルールではありません。各リンクは1回だけ使え、
10分後にリクエスト状態とともに期限切れになります。また、ページは `Host`
と `Origin` を確認し、 `no-store` と制限的なContent Security Policyを送信します。
URLモードはサードパーティーのサービスに接続するもので、MCPサーバーへのサインインではありません。
サーバーは **MUST NOT** ユーザー自身の認証にURLモードを使ってはなりません。

### URLモードを検証する

では、 `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

と `Ran 27 tests` を想定します。 `OK`テストでは、注入されたコールバックを使って利用者の代わりに回答し、ローカルHTTPクライアントをブラウザーとして動作させるため、実際のブラウザーは
起動されません。
起動されません。

| 検証される内容 | のテストでは、 `test_url_mode.py` 特に記載がない限り、 |
| --- | --- |
| ローカルでのオプトイン | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| 宛先と同意の厳密な確認 | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| 事前取得なし | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| 不透明な相関付け | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| シークレットがクライアントに渡らない | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| 結果を得るための再試行。 `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| フォームとURLの使い分け | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| 拒否は明確な失敗結果になる | `test_decline_discards_the_link_and_a_replay_starts_over` |
| 開始時と完了時のユーザーが同じ | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| 不明な `resultType` は無効 | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### 同等性の演習 (Java)

URLモードのクライアントをJava SDKの最新APIに移植します
(`io.modelcontextprotocol.modern`)。
[Java URLモードクライアント](solution/java/README.md)。クライアントのみの実装で、通信先は
Pythonの `url_server.py`.

1. 各リクエストのクライアント機能で `elicitation.url` を宣言します。
2. ツールが `input_required` URLモードのリクエストとともに返したら、次を表示します:
   サーバー名、URL全体、ホストを表示し、その後 `open`, `decline`を読み取るか、
   `cancel`.
3. 次の場合に限りURLを開きます `open`を使うか、 `java.awt.Desktop.browse` または
   表示します。クライアントからURLにHTTPリクエストを送信してはいけません。
4. 元の `tools/call` を、新しいリクエストID、同じ
   引数、正確な `requestState`および `inputResponses.connect`.
5. を拒否します。 `resultType` 以外の `complete` または `input_required`.
6. に向けて、Pythonクライアントと同じ `url_server.py --http` と
   `complete:` の `error: decline:` 行が表示されることを確認します。

回答例にはJUnitテストが4つあり、 `parity_check.py` 6つのシナリオを実行して
JavaとPythonの出力を1行ずつ比較します。未解決の問題が1つあります:
Java SDK 2.2.0は、 `resultType` を含まない結果を `complete`として受け入れます。
2026-07-28のサーバーからの結果でも同様で、同等性テストでこの動作が記録されています。実際のブラウザーを開く動作は
<strong>未検証</strong>; 自動チェックでは `--no-browser`.

## この演習で置き換えるもの

Elicitationでは、現在の
[MRTRパターン](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
を使います。非推奨のSamplingやRootsのペイロードを、推奨APIに置き換えるわけではありません。
モデル生成には、既存の
[直接プロバイダーを使うクライアント](../03-llm-client/README.md) または
[モデルを直接呼び出す方法 (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
を使います。コンテキストには、 [許可リストに登録されたドキュメント引数](../17-stateless-core/README.md).
を参照してください。 [レッスン3.14で移行した](../14-sampling/README.md) と
[非推奨のレジストリ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## ソースの出典

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  および `src/mcp/server/mcpserver/tools/base.py`;
  [MRTRガイド](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  と `packages/server/src/server/requestStateCodec.ts`
  ([ソース](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  および `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([ソース](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URLモードは、インストール済みの `mcp==2.3.0` 型 `ElicitRequestURLParams` を使います。
  `InputRequiredResult` (`mcp_types/_types.py`)クライアント機能は
  に由来し、これはフォームモードとURLモードを、 `ClientSession` (`mcp/client/session.py`)が設定されるたびに一緒に宣言します。
  モードをまとめて宣言します。 `elicitation_callback` が設定されている場合に。
- 仕様: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [マルチラウンドトリップリクエスト (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` ルール](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  および [変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

記録された実行と制限事項については、 [移行レポート](../../working/mcp-2026-07-28-migration.md).
に戻る: [モジュール学習パス](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->