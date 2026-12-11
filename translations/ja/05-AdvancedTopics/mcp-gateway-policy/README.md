# ゲートウェイポリシー：ゲートウェイが実際に転送するリクエストを認可する

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

多くのMCPデプロイでは、サーバーの前段にゲートウェイを配置します。ゲートウェイはトラフィックをルーティングし、
レート制限と認可を行いますが、多くの場合JSONを解析しません。
2026-07-28以降、HTTPクライアントはゲートウェイが効率よく処理できるよう、JSON-RPCメソッド、ツール名またはリソース名、
および選択したツール引数をHTTPヘッダーにコピーします。これらのヘッダーは
クライアントが主張する内容であり、事実ではありません。この演習では、ヘッダーが本文と一致することを証明し、
トークンを認証してから、転送するトークンと本文に基づいて認可するゲートウェイを構築します。
ヘッダーだけを根拠にすることは決してありません。
これは、オフィスビルの受付のようなものです。来訪者用ステッカーには「3階、

サムとの会議」と書かれています。警備員は、ステッカーが来訪者記録の予約内容と一致するかを確認し、
身分証明書を確認して、予約内容と身分証明書に基づいて判断します。予約内容と食い違うステッカーを持っていると、
受付に戻されます。また、ステッカーだけでドアが開くことはありません。
学習目標
次のことを学びます

## 事前準備

- 確認する `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`、および `Mcp-Param-*`
  JSON-RPC本文と照合し、不一致があればHTTP 400で拒否する `-32020`.
- 秘密情報ではないツール引数に `x-mcp-header`注釈を付け、仕様で禁止されている
  注釈を認識する。
- 認証情報（ (署名、発行者、対象者、有効期限) ）と
  認可情報（ (スコープ)）を分離し、投影されたヘッダーがアクセス権を決して付与しないことを証明する。
- チャレンジを `403 insufficient_scope` 返し、スコープの和集合を要求する、上限付きのステップアップを実行し、
  ユーザーが拒否した場合にも対処する。
- W3C `traceparent`, `tracestate`トレースコンテキストを `baggage` MCPのホップを越えて
  下流プロバイダーまで伝搬し、途中で機密情報を含む余計なデータを取り除く。
- 応答が失われた書き込みを、新しいリクエストIDと同じ
  操作キーで再試行し、書き込みが一度だけ行われるようにする。

## 前提条件

以下を完了してください： [OAuthで保護されたMCPグリーティング](../mcp-oauth2-demo/README.md),
[MCPツールリクエストのルーティング](../mcp-routing/README.md)、および
[ステートレスリクエストと明示的なハンドル](../../03-GettingStarted/17-stateless-core/README.md).
「 [CIMD認可サンプル](../../02-Security/samples/cimd-dcr-auth/README.md)
」では、この演習の基礎となるヘッダーとRFC 9207のチェックを紹介しています。

| 言語 | ランタイム | 固定バージョンのSDK | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonの解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` および `@modelcontextprotocol/client` 2.4.0 | [TypeScriptの解答](solution/typescript/README.md) |

クラウドサブスクリプション、実際のIDプロバイダー、本番用
認証情報は必要ありません。すべて `127.0.0.1` 上で実行できます。署名キーを意図的に公開しているローカル発行者を使うため、決して再利用しないでください。レッスン末尾のAzure API Managementポリシー
は、任意の未テスト課題です。
リクエストの流れ

## 各解答は、同じ4つの部分で構成されています。

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

各解答は、同じ4つの部分で構成されています。

| 部分 | Python | TypeScript | 機能 |
| --- | --- | --- | --- |
| ゲートウェイ | `gateway.py` | `src/gateway.ts` | 検証、認証、認可を行い、スパンを記録して、確認したバイト列をそのまま転送します。 |
| MCPサーバー | `server.py` | `src/server.ts` | 公開するもの： `get_forecast(region)` および `book_slot(operation_key, region, slot)`、スコープを再確認し、プロバイダーを呼び出します。 |
| ホストクライアント | `client.py` | `src/client.ts` | ヘッダーを複製し、スコープをステップアップし、トレースコンテキストを伝搬して、失われた応答を安全に再試行します。 |
| 演習用発行者 | `tokens.py` | `src/tokens.ts` | HS256トークンを発行・検証し、模擬の同意とコード交換を実行します。 |

## 演習を実行する

から [`solution/python`](solution/python/README.md)、固定バージョンのSDKをインストールして
ホストクライアントを実行します。プロバイダー、MCPサーバー、ゲートウェイが
空いているループバックポートで起動します。

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

想定される出力：

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| 出力 | 示される内容 |
| --- | --- |
| `tools/list` | どちらのツールも除外されていないため、両方の `x-mcp-header` 注釈が有効です。 |
| `same_trace` | サーバーのスパンはホストと同じトレースIDを共有します。 |
| `provider hop` | ホストは `tenant=contoso,user.email=alice@example.com`を送信しました。許可リストにある `tenant` メンバーだけがプロバイダーに到達しました。 |
| `step-up consent` | トークンには `forecast:read`が含まれていました。 `book_slot` チャレンジは `slots:book`を要求し、クライアントは両方の和集合を要求しました。 |
| `book_slot` | ゲートウェイは予約が確定した後、最初の応答を破棄しました。再試行では新しいリクエストIDと同じ操作キーを使ったため、ストアは2件目を作成せず、予約を再生しました。 |

TypeScriptの解答にはテストだけがあります。以下から
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## ルーティングヘッダーを本文と照合する

Streamable HTTPクライアントは、POSTのたびに次のヘッダーを送信します。ゲートウェイは
JSONを解析せずにこれらを読み取れるため、まず内容が正しいことを確認する必要があります。

| ヘッダー | 本文内の参照元 | 必須となるリクエスト |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | すべてのリクエスト |
| `Mcp-Method` | `method` | すべてのリクエスト |
| `Mcp-Name` | `params.name` | `tools/call` および `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

たとえば `tools/list` または `server/discover`のように何も指定しないメソッドには
`Mcp-Name`がなく、ゲートウェイは受け入れます。

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

有効なリクエストを起点に1か所変更すると、ゲートウェイは何も転送する前に拒否します。これらは、
同じ否定ケースをサーバーに送る
[2.xセキュリティサンプル](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
と同じです。

| 有効なリクエストに対する変更 | 結果 | Pythonのテスト |
| --- | --- | --- |
| を削除する `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| を送信する `Mcp-Method: tools/list` を `tools/call` 本文とともに | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| を送信する `tools/call` なしで `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| を送信する `resources/read` を付けて `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| を削除する `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| を送信する `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` を付けて `data.supported` | `test_older_protocol_version_rejected_400_32022` |

上記の有効な `tools/list` リクエストには `Mcp-Name`がなく、
`test_tools_list_without_mcp_name_passes`.

の場合、 `resources/read`, `Mcp-Name` にはURIが含まれます。例：
`Mcp-Name: forecast://regions`。通常のASCIIとして転送できない値には
が使われ、 `=?base64?...?=` センチネルを使います。比較の前にゲートウェイがデコードします。

ゲートウェイはチェックを決まった順序で実行し、失敗があるとその時点で
リクエストを停止するため、何も転送されません。

1. ブラウザー `Origin` (403)（403）、JSON以外の本文 (415)（415）、または本文サイズが
   64 KBを超える場合は拒否する (413).
2. ベアラートークンを認証する (401).
3. JSON-RPCリクエストを1つ解析する (`-32700` または `-32600`).
4. 重複したルーティングヘッダー、欠落した `MCP-Protocol-Version`
   (`-32020`)、またはゲートウェイがサポートしないバージョンを拒否する (`-32022`).
5. 本文と照合して `Mcp-Method` と `Mcp-Name` を確認する (`-32020`).
6. ゲートウェイポリシーでツールまたはメソッドを検索する。記載されていないものはすべて拒否する。
   403 `access_denied`.
7. 各 `Mcp-Param-*` ヘッダーをツール引数と照合する (`-32020`).
8. スコープを確認する (403 `insufficient_scope`).
9. ゲートウェイスパンを記録し、検証済みのバイト列を転送する。

本文と一致しないヘッダーがあれば、HTTP 400とJSON-RPCエラーを返します。
例：

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## 秘密情報ではない引数を `Mcp-Param-Region`

で複製する `Mcp-Param-{Name}`
サーバーは、ツール引数をヘッダーにコピーするようクライアントに求めることができます。予報の地域は秘密情報ではないため、Pythonサーバーは次のように注釈を付けます。

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` その後、このプロパティスキーマを返し、クライアントは各呼び出しで
`Mcp-Param-Region: north` を送信します。

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

仕様では、値が空である場合、RFC 9110のトークンではない場合、または大文字小文字を区別せずに別の注釈と重複する場合、注釈は無効です。
また、
パラメーター、またはプロパティに対する注釈も無効です。 `number`, `object`配列 `array` パラメーター、または
を経由して到達するプロパティに対する注釈も `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
または `$ref`の場合も同様です。クライアントは、無効な注釈があるツールをツール一覧から除外しなければなりません。
Python SDKはさらに踏み込み、ツールの登録自体を拒否します。

> [!IMPORTANT]
> プロキシ、ロードバランサー、ログからヘッダー値を見られる可能性があります。パスワード、APIキー、トークン、個人情報には注釈を付けないでください。
> 仕様では、サーバーはこのようなことを
> <strong>すべきではない</strong> とされています。

ゲートウェイは、認識できない `Mcp-Param-*` ヘッダーも仕様の要件どおり
転送しますが、そのヘッダーがポリシー判断を変えることはありません。

## 認証してから、本文に基づいて認可する

ゲートウェイは2つのチェックを別々に実行し、それぞれの失敗を個別にテストします。
各チェックの失敗は、それぞれ単独でテストされています。

<strong>認証</strong> は「誰が呼び出しているか」に答えます。ゲートウェイはトークンの
署名、 `iss`, `aud`および `exp`を検証します。別の発行者のトークンは、すべてのスコープを持っていても失敗します。
また、別のリソース向けに発行されたトークンも失敗します。対象者はこのゲートウェイのURLでなければならないためです。
どちらも401を返します。 `invalid_token`.
トークンのないリクエストには、エラーコードを付けずに401と `scope` および
`resource_metadata` を返し、クライアントがどこから始めればよいかを知らせます。

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

<strong>認可</strong> は「この呼び出し元は本文が求める操作を実行できるか」に答えます。ゲートウェイは
本文からツール名を読み取り、 (ヘッダーが一致することを確認したうえで) 必要なスコープを検索します。
は `slots:admin` を意味します。なぜなら `slots:book`だからです。
サーバーはスコープの階層を考慮する必要があります。スコープが不足している場合、操作に必要なすべてのスコープを列挙したチャレンジを1つだけ返します。
スコープが不足している場合、操作に必要なすべてのスコープを列挙したチャレンジを1つだけ返します。

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

投影されたヘッダーは認可に使われません。ヘッダーには
`get_forecast` と記載されている一方、本文では `book_slot` が呼び出されているリクエストは、スコープの
処理が始まる前にヘッダーチェックで失敗します。呼び出し元のIDはトークンの `sub`
クレームからのみ取得されます。ゲートウェイは `clientInfo` を無視し、許可リストにある
ヘッダーだけを転送するため、 `X-User: admin` のようなヘッダーがサーバーに到達することはありません。

MCPサーバーも同じトークンを再検証し、スコープを再確認するため、ゲートウェイを迂回したリクエストでもトークンが許可する範囲を超える操作はできません。
サーバーがプロバイダーを呼び出す際は、ユーザーのトークンではなく、サーバー自身の認証情報を使います。
スコープが不足しているときのステップアップ

## ホストが

を受け取ったときの処理： `403 insufficient_scope`次の手順を実行します。

1. チャレンジから `scope` を読み取る。
2. 以前に要求したスコープと、チャレンジで求められた
   スコープの和集合を要求する。Pythonでは、 `union_scopes()` の `mcp.client.auth.utils` がこれを行います。
3. 同意を実行する。演習用発行者は、テストで設定できる同意コールバックを呼び出します。コールバックでは、承認、拒否、一部のスコープのみの許可を選べます。
   承認、拒否、または一部のスコープのみの許可を選べます。
4. 検証する `iss` 認可レスポンス内の値を、記録された発行者と照合して
   コードを交換する前に (RFC 9207).
5. 新しいトークンと新しいリクエスト ID を使って、元のリクエストを一度だけ再試行します。

クライアントは、サーバーと操作ごとにステップアップ認可を一度だけ許可します。ユーザーが
拒否した場合、クライアントは `StepUpDeclined`を発生させ、既存のトークンを保持し、
その操作について再度プロンプトを表示しません。古いトークンですでに許可されていた呼び出しは
引き続き機能します。発行者がスコープの一部だけを許可した場合、再試行は
再び失敗し、クライアントはループせずに停止します。

> [!NOTE]
> このラボの発行者には、ブラウザーへのリダイレクト、PKCE、ディスカバリー、クライアント
> 登録機能はありません。表示するのは、同意、スコープの和集合、 `iss`および再試行のロジックのみです。完全な認可コードフローには、
> または [CIMD 認可サンプル](../../02-Security/samples/cimd-dcr-auth/README.md)
> 、あるいは実際の ID プロバイダーを使用してください。

## MCP ホップをまたいでトレースを引き継ぐ

ホストはリクエストの `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

に W3C トレースコンテキストを設定します。各ホップは同じトレース ID と新しいスパン ID を持つ子スパンを開始します。

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

ゲートウェイとサーバーのスパンは兄弟になります。ゲートウェイは
本文を変更せずに転送するため、 `_meta.traceparent` は引き続きホストのスパンを示します。
ゲートウェイをサーバーの親にするには、直前に
検証した本文を書き換える必要があります。

プロバイダーホップでは、サーバーは標準の HTTP ヘッダーでトレースを送信します。
転送するのは `tracestate` 解析された場合に限り、 `traceparent` 許可リストにあるバゲージキーだけを保持します。
キーの許可リストではそのプロパティが認可されていないため、セミコロン区切りのメンバープロパティは取り除きます。これにより、
独立したメンバーとしてのものも、
`user.email` のプロパティとしてのものも、どちらも除去されます。形式が不正な `tenant`でも、呼び出しは失敗しません。サーバーは新しいトレースを開始し、
`traceparent` を破棄します。これは W3C Trace Context の要件です。
`tracestate`。

## 応答が失われても、副作用を二重に起こさず再試行する

2026-07-28、応答ストリームの障害により、処理中のリクエストが失われます。
再生機能は `Last-Event-ID` ありません。クライアントは新しい
リクエスト ID でリクエストを再送する必要があるため、アプリケーション側で安全に再試行できるようにしてください。

テスト用ゲートウェイは `book_slot` 呼び出しを転送し、予約の確定を許可してから、
空のイベントストリームを返します。クライアントは応答を受け取れず、
`ResponseLost`を発生させます。その後、同じ引数と同じ
`operation_key`を使って、別の JSON-RPC ID でリクエストを再送します。予約ストアは呼び出し元と操作キーをキーとしているため、予約を再度行わず、最初の予約を
返します。 `replayed: true`
一致するテストでは、新しいキーを使うと予約が二重に行われることを確認し、別のテストでは、キーを再利用して異なる引数を渡すと失敗することを確認します。
。

> [!TIP]
> 最初の試行より前に、ユーザーの意図ごとに操作キーを一度だけ生成し、
> その意図に対するすべての再試行で同じキーを再利用してください。

## 規範的要件とラボでの実践

| 規則 | レベル | 出典 | ラボでの検証 |
| --- | --- | --- | --- |
| すべてのリクエストで `Mcp-Method` を送信し、 `Mcp-Name` には `tools/call`, `resources/read`を送信する。 `prompts/get` | REQUIRED | [標準リクエストヘッダー](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | ルーティングテスト |
| ルーティングヘッダーがない場合、または一致しない場合は 400 と `-32020` | MUST | [サーバーでの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | ルーティングテスト |
| ミラーされたヘッダーに依存する中間者は、バージョンがない場合や古い場合に拒否する。 | SHOULD | [サーバーでの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | バージョンテスト |
| サーバーはパラメーターに注釈を付けてもよい。クライアントはその注釈をミラーし、無効な注釈が付いたツールを除外する。 | MAY / MUST | [ツールパラメーターからのカスタムヘッダー](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` テスト |
| 機密パラメーターに注釈を付けない。 | SHOULD NOT | [ツール： `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` が注釈付きの唯一の値 |
| ヘッダー値を本文と照合して検証し、認識されない `Mcp-Param-*` ヘッダーを転送する。 | MUST | [カスタムヘッダーに対するサーバーの動作](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` テスト |
| ヘッダーを検証し、無効な場合は 403 で拒否する。 `Origin` 。 | MUST | [セキュリティとエンドポイント](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin テスト |
| トークンの audience を検証し、無効または期限切れの場合は 401 を返す。 | MUST | [トークンの処理](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | 認証テスト |
| クライアントのトークンを上流 API に渡さない。 | MUST NOT | [セキュリティ上の考慮事項](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | プロバイダー認証情報のテスト |
| 403 と `insufficient_scope`, `scope`、および `resource_metadata`を返し、必要なスコープをすべて 1 つのチャレンジに列挙する。 | SHOULD | [実行時のスコープ不足エラー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | スコープテスト |
| スコープ階層を考慮する。 | MUST | [ステップアップ認可フロー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` テスト |
| スコープの和集合を要求し、再試行は数回までに制限し、試行回数を追跡する。 | SHOULD | [ステップアップ認可フロー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | ステップアップテスト |
| 存在する場合は `iss` コードを交換する前に検証する。 | MUST | [認可レスポンスの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 テスト |
| 存在する場合は、 `traceparent`, `tracestate`を使用し、 `baggage` W3C 形式に従う。 | MUST | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | トレーステスト |
| ストリーム障害で失われたリクエストを、新しいリクエスト ID で再発行する。 | MUST | [変更履歴項目 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | 応答喪失テスト |
| 未知のツールを拒否し、転送するヘッダーを許可リスト化し、バゲージをフィルタリングし、操作キーを使用する。 | 実践 | このラボ | すべてのテストグループ |

## チェック項目を Azure API Management に対応付ける (任意)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) 同じチェック項目を Azure API Management ポリシーとして
示し、次の手順に従います。
[APIM 境界を構成する](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
認証には `validate-jwt` を使用し、本文を解析して
`preserveContent: true`を比較し、 `Mcp-Method`, `Mcp-Name`を本文と照合して、
`Mcp-Param-Region` 検証済みトークンからスコープを確認し、
を使ってリクエストを転送します。 `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` は未テストの任意機能です。デプロイも実行もしていません。
> これに依存する前に、非本番の API Management インスタンスでテストしてください。
> Python と TypeScript のテストが、参照すべき動作を示します。

## 気づく SDK の違い

- **無効な注釈:** Python は `InvalidSignature` を登録するときに例外を発生させます。
  TypeScript 2.4.0 は警告をログに記録しますが、そのまま登録するため、
  TypeScript のテストではゲートウェイ独自の注釈スキャナーを検証します。
- **ルーティングのチェック:** Python の `classify_inbound_request()` は `Mcp-Name`.
  をチェックします。TypeScript SDK は存在確認と名前のチェックを内部に保持しているため、
  `src/gateway.ts` それらを独自に実行します。
- **トークン欠落時のチャレンジ:** 両方のラボ用ゲートウェイは、RFC 6750 セクション 3.1 の推奨どおり、
  トークンがない場合にエラーコードを送信しません。TypeScript SDK 独自の
  機能は `requireBearerAuth` を追加します。 `invalid_token`.
- **トポロジー:** Python ではゲートウェイ、サーバー、プロバイダーを 3 つの
  ループバックリスナーとして実行します。TypeScript ではループバック上でゲートウェイのみを実行し、サーバーとプロバイダーは
  プロセス内で呼び出します。

## 動作を検証する

Python には `test_gateway.py`内に 44 件のテストがあり、TypeScript には
`test/gateway.test.ts`内に 27 件のテストがあります。いずれもオフラインで実行され、エフェメラルなループバックポートを使用します。

| 基準 | Python のテスト | TypeScript のテスト |
| --- | --- | --- |
| 有効なリクエストでは、 `Mcp-Name` がなくても成功する。 | `test_tools_list_without_mcp_name_passes` | 「Mcp-Name なしの tools/list が成功する」 |
| `Mcp-Name` は `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | 未移植 |
| がない、または一致しない場合、 `Mcp-Method` は 400 を返し、 `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | 「Mcp-Method がない場合は 400 と -32020 で拒否される」、「本文と異なる Mcp-Method は拒否される」 |
| がない、または一致しない場合、 `Mcp-Name` 拒否され、転送されない。 | `test_missing_mcp_name_on_tools_call_rejected` | 「本文と異なる Mcp-Name は拒否され、転送されない」、「Mcp-Name なしの tools/call は拒否され、転送されない」 |
| プロトコルバージョンを検証する。 | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | 「プロトコルバージョンがない場合は -32020、古い場合は -32022」 |
| 重複したヘッダー、 `Origin`、および GET を拒否する。 | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | 「ルーティングヘッダーの重複は拒否される」 |
| 有効な `Mcp-Param-Region` 注釈をミラーし、検証する。 | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | 「列挙されたスキーマに x-mcp-header が含まれ、SDK クライアントがそれをミラーする」 |
| 無効な注釈を拒否する。 | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | 「有効および無効な x-mcp-header 注釈」 |
| ヘッダーと/本文の不一致、または `Mcp-Param` ヘッダーの欠落を拒否する。 | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | 「本文と異なる Region ヘッダーは拒否され、転送されない」、「Region ヘッダーがない場合は拒否される」 |
| 認識されない `Mcp-Param` ヘッダーは転送されるが、権限は付与されない。 | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | 未移植 |
| 認証：トークン、発行者、audience、有効期限、署名の欠落 | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | 「トークンがない場合、エラーコードなしでリソースメタデータを含む 401 が返される」、「必要なすべてのスコープがあっても、誤った発行者のトークンは 401 になる」、「別のリソース向けのトークンは 401 になる」、「期限切れのトークンは 401 になる」 |
| 認可：発行者とは別に扱うスコープ | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | 「スコープがない場合は 403 と insufficient_scope 要求するスコープが返される」 |
| 投影されたヘッダーと `clientInfo` では認可されない。 | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | 「投影されたヘッダーでは認可されない：ヘッダーが示す許可済みツールと本文が示すツールが異なる」、「ID は clientInfo やヘッダーではなく、トークンから取得する」 |
| サーバーがスコープを再確認する。 | `test_server_rechecks_scope_when_gateway_bypassed` | 「ゲートウェイを迂回した場合も、サーバーはスコープを再確認する」 |
| ステップアップ：チャレンジ、同意、和集合、一度の再試行 | `test_step_up_challenge_consent_union_and_single_retry` | 「チャレンジ、同意、スコープの和集合、および一度の再試行」 |
| ステップアップを拒否しても既存のアクセスを保持し、ループしない。 | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | 「拒否しても既存のアクセスを保持し、ループしない」 |
| ステップアップの再試行回数を制限する。 | `test_step_up_bounded_when_issuer_grants_subset` | 「発行者がスコープの一部だけを許可した場合、再試行回数を制限する」 |
| RFC 9207 `iss` コード交換の前に検証する。 | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | 「RFC 9207：iss が誤っているか欠落している場合、トークン交換の前に停止する」 |
| プロバイダーまで同じトレース ID を引き継ぎ、親リンクを正しく設定する。 | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | 「同じトレース ID、新しいスパン ID、tracestate を保持し、機密情報を含むバゲージを破棄する」 |
| `tracestate` を保持し、機密情報を含むバゲージを破棄し、ユーザートークンを転送しない。 | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | 「同じトレース ID、新しいスパン ID、tracestate を保持し、機密情報を含むバゲージを破棄する」 |
| 形式が不正な `traceparent` は新しいトレースを開始する。 | `test_malformed_traceparent_starts_new_trace_not_rejected` | 「形式が不正な traceparent は、呼び出しを失敗させずに新しいトレースを開始する」 |
| 応答喪失：新しい ID、同じキー、副作用は一度だけ、 `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | 「新しいリクエスト ID、同じ操作キー、予約は一度だけ」 |
| 再試行が残っていない状態で応答が失われると、 `ResponseLost` | `test_fresh_key_retry_would_double_book` | 「再試行を使い切ると、失われた応答はResponseLostとして表面化する」 |
| 新しいキーでは二重に予約され、引数を変えてキーを再利用すると失敗する | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | 未移植 |
| ドキュメントに記載されたデモ出力と一致する | `test_documented_demo_output` | 該当なし |

## このラボで扱わないこと

- 実際のIDプロバイダー、ブラウザーのリダイレクト、PKCE、認可サーバーの
  ディスカバリー、クライアント登録、リフレッシュトークン。
- OpenTelemetry SDKとエクスポーター。このラボではスパンをメモリ内に記録するため、テストで
  それらを検証できます。
- ゲートウェイでの応答キャッシュ。各結果の `cacheScope` を確認してから、
  共有中間キャッシュがそれをキャッシュします。
- Tasks拡張機能、レート制限、本番環境向けのキー管理。

## 出典情報

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`、および
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (登録時に無効な `x-mcp-header` を) および
  `src/mcp/client/auth/utils.py` (`union_scopes` および
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) および
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- このラボのパターンは `02-Security/samples/cimd-dcr-auth` に準拠し、この
  リポジトリに変更を加えていません。
- [ストリーミング可能なHTTPトランスポート](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [認可](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  および [2026-07-28の変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)、および
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

戻る： [Advanced Topicsのレッスン](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->