# ゲートウェイポリシー：ゲートウェイが実際に転送するリクエストを認可する

> このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

多くのMCP導入環境では、サーバーの前段にゲートウェイが置かれています。ゲートウェイはトラフィックをルーティングし、
レート制限と認可を行いますが、多くの場合JSONを解析しません。
2026-07-28以降、HTTPクライアントはJSON-RPCメソッド、ツールまたはリソース名、
および選択したツール引数をHTTPヘッダーにコピーするため、ゲートウェイはこれらを
低コストで処理できます。これらのヘッダーはクライアントによる申告であり、事実ではありません。このラボでは、
ヘッダーが本文と一致することを証明し、トークンを認証してから、トークンと転送する本文に基づいて認可するゲートウェイを構築します。認可にヘッダーだけを使うことはありません。
また、転送先で
ヘッダーだけを根拠に認可することはありません。

オフィスビルの受付を思い浮かべてください。来訪者用ステッカーには「3階、サムと面会」と書かれています。警備員は、ステッカーの内容が
来訪者記録の予約内容と一致するか、身分証明書が本人のものかを確認し、予約内容と身分証明書に基づいて判断します。
ステッカーと予約内容が一致しなければ受付に戻されます。身分証明書も確認され、
予約内容と食い違うステッカーがあれば受付に戻されます。
ステッカーだけでドアが開くことはありません。

## 学習目標

- 検証する `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`と `Mcp-Param-*`
  JSON-RPC本文との照合を行い、不一致があればHTTP 400と `-32020`.
- 機密でないツール引数に `x-mcp-header`を付与し、仕様で禁止されている
  アノテーションを見分ける。
- 認証を (署名、発行者、対象者、有効期限) と
  認可を (スコープ)に分け、投影されたヘッダーがアクセス許可を与えないことを証明する。
- を返し、 `403 insufficient_scope` チャレンジを返してから、上限付きのステップアップを実行し、
  スコープの和集合を要求して、ユーザーが拒否した場合にも対応する。
- W3C `traceparent`, `tracestate`を引き継ぎ、 `baggage` MCPホップを越えて
  ダウンストリームプロバイダーに伝搬し、途中で機密情報を含む余分なデータを取り除く。
- レスポンスを失った書き込みを、新しいリクエストIDと同じ
  操作キーで再試行し、書き込みが一度だけ行われるようにする。

## 前提条件

次を完了してください： [OAuthで保護されたMCPの挨拶](../mcp-oauth2-demo/README.md),
[MCPツールリクエストのルーティング](../mcp-routing/README.md)、および
[ステートレスなリクエストと明示的なハンドル](../../03-GettingStarted/17-stateless-core/README.md).
「 [CIMD認可サンプル](../../02-Security/samples/cimd-dcr-auth/README.md)
では、このラボで応用するヘッダー検証とRFC 9207チェックを紹介しています。

| 言語 | ランタイム | 固定バージョンのSDK | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonの解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` および `@modelcontextprotocol/client` 2.4.0 | [TypeScriptの解答](solution/typescript/README.md) |

クラウドのサブスクリプション、実在するIDプロバイダー、本番用の
認証情報は必要ありません。すべて `127.0.0.1` 上で動作し、署名用
キーを意図的に公開しているローカル発行者を使います。決して再利用しないでください。このレッスン末尾のAzure API Managementポリシーは、任意の未テスト課題です。
。

## リクエストの流れ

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

各解答には、同じ4つの部分があります。

| 部分 | Python | TypeScript | 内容 |
| --- | --- | --- | --- |
| ゲートウェイ | `gateway.py` | `src/gateway.ts` | 検証、認証、認可を行い、スパンを記録して、検証したものと完全に同じバイト列を転送します。 |
| MCPサーバー | `server.py` | `src/server.ts` | 次を公開します： `get_forecast(region)` および `book_slot(operation_key, region, slot)`、スコープを再検証してプロバイダーを呼び出します。 |
| ホストクライアント | `client.py` | `src/client.ts` | ヘッダーを複製し、スコープをステップアップし、トレースコンテキストを伝搬し、失われたレスポンスを安全に再試行します。 |
| ラボ用発行者 | `tokens.py` | `src/tokens.ts` | HS256トークンの発行と検証を行い、偽の同意フローとコード交換を実行します。 |

## ラボを実行する

から [`solution/python`](solution/python/README.md)、固定バージョンのSDKをインストールし、
ホストクライアントを実行します。プロバイダー、MCPサーバー、ゲートウェイが
空いているループバックポートで起動します。

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

予想される出力：

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| 出力 | 内容 |
| --- | --- |
| `tools/list` | どちらのツールも除外されていないため、どちらの `x-mcp-header` アノテーションも有効です。 |
| `same_trace` | サーバーのスパンはホストと同じトレースIDを共有します。 |
| `provider hop` | ホストは `tenant=contoso,user.email=alice@example.com`を送信しました。許可リストに含まれる `tenant` メンバーだけがプロバイダーに到達しました。 |
| `step-up consent` | トークンには `forecast:read`がありました。 `book_slot` チャレンジでは `slots:book`が要求され、クライアントは両方の和集合をリクエストしました。 |
| `book_slot` | ゲートウェイは予約が確定した後、最初のレスポンスを破棄しました。再試行では新しいリクエストIDと同じ操作キーを使用したため、ストアは2件目の予約を作成せず、既存の予約を再生しました。 |

TypeScriptの解答にはテストだけがあります。次から
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## 本文とルーティングヘッダーを照合する

Streamable HTTPクライアントは、すべてのPOSTで次のヘッダーを送信します。ゲートウェイは
JSONを解析せずに読み取れるため、まずそれらが正しいことを確かめる必要があります。

| ヘッダー | 本文の参照元 | 必須となる場合 |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | すべてのリクエスト |
| `Mcp-Method` | `method` | すべてのリクエスト |
| `Mcp-Name` | `params.name` | `tools/call` および `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

たとえば `tools/list` または `server/discover`のように、何も指定しないメソッドには
`Mcp-Name`がなく、ゲートウェイはそのまま受け入れます：

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

有効なリクエストを起点に一箇所だけ変更すると、ゲートウェイは転送前に拒否します。これらは、
と同じ否定テストケースを
[2.xセキュリティサンプル](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
がサーバーに送信します：

| 有効なリクエストへの変更 | 結果 | Pythonのテスト |
| --- | --- | --- |
| を削除する `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| を送信する `Mcp-Method: tools/list` を含む `tools/call` 本文 | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| を送信する `tools/call` なしで `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| を送信する `resources/read` を含めて `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| を削除する `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| を送信する `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` を含めて `data.supported` | `test_older_protocol_version_rejected_400_32022` |

上記の有効な `tools/list` リクエストは、 `Mcp-Name`がなければ
`test_tools_list_without_mcp_name_passes`.

に対しては `resources/read`, `Mcp-Name` URIを運びます。たとえば
`Mcp-Name: forecast://regions`です。通常のASCII文字列として転送できない値には
「 `=?base64?...?=` 」センチネルを使用し、比較前にゲートウェイがデコードします。

ゲートウェイは決められた順序でチェックを実行し、どれか一つに失敗すると
転送前にリクエストを停止します。

1. ブラウザー `Origin` (403)、JSON以外の本文 (415)、または
   64 KBを超える本文を拒否する (413).
2. ベアラートークンを認証する (401).
3. JSON-RPCリクエストを1件解析する (`-32700` または `-32600`).
4. 重複したルーティングヘッダー、欠落した `MCP-Protocol-Version`
   (`-32020`)、またはゲートウェイがサポートしないバージョンを拒否する (`-32022`).
5. 本文と照合して `Mcp-Method` および `Mcp-Name` を検証する (`-32020`).
6. ゲートウェイポリシーでツールまたはメソッドを検索する。一覧にないものはすべて拒否する。
   403 `access_denied`.
7. 各 `Mcp-Param-*` ヘッダーをツール引数と照合する (`-32020`).
8. スコープを検証する (403 `insufficient_scope`).
9. ゲートウェイのスパンを記録し、検証済みのバイト列を転送する。

ヘッダーと本文が一致しない場合は、HTTP 400とJSON-RPCエラーを返します。
例：

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## 機密でない引数を `Mcp-Param-Region`

サーバーは、ツール引数を `Mcp-Param-{Name}`
ヘッダーにコピーするようクライアントに求めることができます。天気予報の地域は機密ではないため、Pythonサーバーは次のアノテーションを付与します：

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` 続いてこのプロパティスキーマを返し、クライアントはすべての呼び出しで
`Mcp-Param-Region: north` を送信します：

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

仕様では、値が空である、RFC 9110のトークンではない、または大文字小文字を区別せずに別のアノテーションと重複する場合、そのアノテーションは無効です。
また、次に対するアノテーションも無効です：
また、 `number`, `object`または `array` パラメーター、あるいは次のプロパティ：
を経由して参照される `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
または `$ref`。クライアントは、無効なアノテーションのあるツールをツール一覧から除外する必要があります。
Python SDKはさらに厳しく、そのツールの登録を拒否します。

> [!IMPORTANT]
> プロキシ、ロードバランサー、ログからはヘッダーの値が見えることがあります。
> パスワード、APIキー、トークン、個人データには決してアノテーションを付けないでください。仕様ではサーバーはこれを
> <strong>すべきではない</strong> としています。

ゲートウェイは、認識していない `Mcp-Param-*` ヘッダーも転送します。これは
仕様で求められていることですが、そのヘッダーがポリシーの判断を変えることはありません。

## 認証の後、本文に基づいて認可する

ゲートウェイは2つのチェックを別々に実行し、それぞれの失敗を個別にテストします。
。

<strong>認証</strong> は「誰が呼び出しているか」に答えます。ゲートウェイは
署名、 `iss`, `aud`および `exp`を検証します。すべてのスコープを持っていても、別の発行者のトークンは失敗します。
別のリソース向けに発行されたトークンも、対象者がこのゲートウェイのURLでなければならないため失敗します。どちらも401を返します。
。 `invalid_token`.
トークンのないリクエストは、エラーコードなしで401を返し、さらに `scope` および
`resource_metadata` も返すため、クライアントはどこから始めればよいか分かります：

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

<strong>認可</strong> は「この呼び出し元は本文で要求された操作を実行できるか」に答えます。ゲートウェイは
本文からツール名を読み取り、 (ヘッダーと一致することを確認した後、) そして
必要なスコープを検索します。 `slots:admin` は `slots:book`を意味します。なぜなら、
サーバーはスコープの階層を考慮しなければならないからです。スコープが不足している場合は、操作に必要なすべてのスコープを列挙したチャレンジを1つだけ返します：
。

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

投影されたヘッダーが認可を与えることはありません。ヘッダーでは
`get_forecast` と指定し、本文では `book_slot` を呼び出すリクエストは、
スコープの判定が始まる前にヘッダーチェックで失敗します。呼び出し元のIDは、トークンの `sub`
クレームだけから取得します。ゲートウェイは `clientInfo` を無視し、許可リストにある
ヘッダーだけを転送するため、たとえば `X-User: admin` のようなヘッダーがサーバーに届くことはありません。

MCPサーバーも同じトークンを再検証し、スコープを再確認するため、ゲートウェイを迂回したリクエストでも、トークンで許可された範囲を超える操作はできません。
サーバーがプロバイダーを呼び出すときは、ユーザーのトークンではなく、サーバー自身の認証情報を使います。
。

## スコープが不足している場合のステップアップ

ホストが `403 insufficient_scope`を受け取ると、次の処理を行います：

1. から `scope` を読み取る。
2. 以前に要求したスコープと、チャレンジで要求された
   スコープの和集合をリクエストする。Pythonでは、 `union_scopes()` の `mcp.client.auth.utils` がこれを行います。
3. 同意フローを実行する。ラボ用発行者は同意コールバックを呼び出し、テストで
   承認、拒否、または一部のスコープのみを許可するよう設定できます。
4. 検証する `iss` 認可レスポンス内の値を記録済みの発行者と照合して
   コードを交換する前に (RFC 9207).
5. 新しいトークンと新しいリクエスト ID を使って、元のリクエストを一度だけ再試行する。

クライアントは、サーバーと操作ごとにステップアップを一度だけ許可する。ユーザーが
拒否した場合、クライアントは `StepUpDeclined`を送出し、既存のトークンを保持して、
その操作について再度プロンプトを表示しない。古いトークンで既に許可されていた呼び出しは
引き続き動作する。発行者がスコープの一部しか許可しない場合、再試行も
失敗し、クライアントはループせずに停止する。

> [!NOTE]
> ラボの発行者には、ブラウザーリダイレクト、PKCE、ディスカバリー、クライアント
> 登録の機能がない。表示するのは、同意、スコープの統合、 `iss`および再試行のロジックのみ。
> 完全な認可コードフローには、 [CIMD 認可サンプル](../../02-Security/samples/cimd-dcr-auth/README.md)
> または実際の ID プロバイダーを使用する。

## MCP ホップをまたいでトレースを引き継ぐ

ホストは、リクエストの `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

各ホップは、同じトレース ID と新しいスパン ID を持つ子スパンを開始する。

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

ゲートウェイとサーバーのスパンは兄弟関係になる。ゲートウェイは
本文を変更せずに転送するため、 `_meta.traceparent` は引き続きホストスパンを指す。
ゲートウェイをサーバーの親にするには、検証したばかりの本文を書き換える必要がある。
。

プロバイダーホップでは、サーバーは標準の HTTP ヘッダーでトレースを送信する。
転送するのは `tracestate` 解析された場合に限り、 `traceparent` 許可リストに登録された baggage キーのみを保持する。
キーの許可リストではそれらのプロパティが許可されていないため、セミコロン区切りのメンバープロパティは除去する。これにより、
独立したメンバーとしての場合も、
`user.email` のプロパティとしての場合も、両方が除去される。 `tenant`不正な
`traceparent` であっても呼び出しは失敗しない。サーバーは新しいトレースを開始し、
`tracestate`を破棄する。これは W3C Trace Context の要件である。

## 応答が失われても、副作用を二重に起こさず再試行する

2026-07-28、応答ストリームの破損により、処理中のリクエストが失われる。
再生機能はない。 `Last-Event-ID` そのため、クライアントは新しい
リクエスト ID でリクエストを再送する必要があり、アプリケーション側で安全に再試行できるようにしなければならない。

テスト用ゲートウェイは `book_slot` 呼び出しを転送して予約を確定させ、
その後、空のイベントストリームを返す。クライアントは応答を受け取れず、
`ResponseLost`を送出する。次に、同じ引数と同じ
`operation_key`を含めたリクエストを、新しい JSON-RPC ID で送信する。予約ストアは呼び出し元
と操作キーをキーとしているため、再度予約する代わりに、 `replayed: true`
最初の予約を返す。対応するテストでは、新しいキーを使うと予約が二重に行われること、また別のテストでは、異なる引数で同じキーを再利用すると失敗することを確認する。
。

> [!TIP]
> 最初の試行より前に、ユーザーの意図ごとに操作キーを一度だけ生成し、
> その意図に対するすべての再試行で再利用する。

## 規範的要件とラボでの実践

| ルール | レベル | 出典 | ラボでの証拠 |
| --- | --- | --- | --- |
| すべてのリクエストで `Mcp-Method` を送信し、 `Mcp-Name` には `tools/call`, `resources/read`と `prompts/get` | 必須 | [標準リクエストヘッダー](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | ルーティングテスト |
| ルーティングヘッダーがない場合、または一致しない場合は 400 と `-32020` | 必須 | [サーバーの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | ルーティングテスト |
| ミラーされたヘッダーに依存する中間者は、バージョンがない場合や古い場合に拒否する | 推奨 | [サーバーの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | バージョンテスト |
| サーバーはパラメーターに注釈を付けてもよい。クライアントはそれをミラーし、無効な注釈があるツールを除外する | してもよい / 必須 | [ツールパラメーターからのカスタムヘッダー](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` テスト |
| 機密パラメーターに注釈を付けない | 推奨されない | [ツール: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` が注釈付きの値はこれだけ |
| ヘッダー値を本文と照合して検証し、認識されない `Mcp-Param-*` ヘッダーを転送する | 必須 | [カスタムヘッダーに対するサーバーの動作](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` テスト |
| ヘッダーを検証し、無効な場合は 403 で拒否する `Origin` ヘッダーを検証し、無効な場合は 403 で拒否する | 必須 | [セキュリティとエンドポイント](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin テスト |
| トークンの audience を検証し、無効または期限切れの場合は 401 を返す | 必須 | [トークンの処理](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | 認証テスト |
| クライアントのトークンを上流 API に渡さない | 禁止 | [セキュリティ上の考慮事項](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | プロバイダー資格情報テスト |
| 403 とともに `insufficient_scope`, `scope`および `resource_metadata`を返し、必要なスコープをすべて一つの challenge に列挙する | 推奨 | [実行時の insufficient scope エラー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | スコープテスト |
| スコープ階層を考慮する | 必須 | [ステップアップ認可フロー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` テスト |
| スコープの和集合を要求し、再試行は多くても数回にとどめ、試行回数を追跡する | 推奨 | [ステップアップ認可フロー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | ステップアップテスト |
| 存在する場合は `iss` コードを交換する前に検証する | 必須 | [認可レスポンスの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 テスト |
| 存在する場合、 `traceparent`, `tracestate`および `baggage` を W3C 形式に従わせる | 必須 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | トレーステスト |
| ストリームが破損した場合、新しいリクエスト ID でリクエストを再発行する | 必須 | [変更履歴項目 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | 応答消失テスト |
| 不明なツールを拒否し、転送するヘッダーを許可リストで制限し、baggage をフィルタリングし、操作キーを使用する | 実践 | このラボ | すべてのテストグループ |

## チェック項目を Azure API Management に対応付ける (任意)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) 同じチェック項目を Azure API Management ポリシーとして
概説し、
[APIM 境界の構成](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
認証には `validate-jwt` を使用し、本文を解析して
`preserveContent: true`と `Mcp-Method`, `Mcp-Name`を
`Mcp-Param-Region` 本文と照合し、検証済みトークンからスコープを確認して、
を付けてリクエストを転送する。 `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` は未テストの選択課題であり、デプロイも実行もしていない。これを信頼して使う前に、
> 非本番の API Management インスタンスでテストすること。
> Python と TypeScript のテストが参照動作となる。

## 気づく SDK の違い

- **無効な注釈:** Python では、 `InvalidSignature` を登録すると
  例外が発生する。TypeScript 2.4.0 は警告をログに記録するだけで、そのまま登録する。そのため、
  TypeScript のテストではゲートウェイ独自の注釈スキャナーを確認する。
- **ルーティングチェック:** Python の `classify_inbound_request()` は `Mcp-Name`.
  TypeScript SDK は有無と名前のチェックを内部に保持するため、
  `src/gateway.ts` これらを独自に実行する。
- **トークン欠落時の challenge:** 両方のラボ用ゲートウェイは、RFC 6750 セクション 3.1 の推奨に従い、
  トークンがない場合にエラーコードを送信しない。TypeScript SDK 独自の
  機能は `requireBearerAuth` を追加する。 `invalid_token`.
- **トポロジー:** Python ではゲートウェイ、サーバー、プロバイダーを 3 つの
  ループバックリスナーとして実行する。TypeScript ではゲートウェイのみをループバックで実行し、サーバーとプロバイダーは
  プロセス内で呼び出す。

## 動作を検証する

Python には `test_gateway.py`に 44 個のテストがあり、TypeScript には
`test/gateway.test.ts`に 27 個のテストがある。オフラインで実行され、エフェメラルなループバックポートを使用する。

| 基準 | Python のテスト | TypeScript のテスト |
| --- | --- | --- |
| がない有効なリクエストは `Mcp-Name` 成功する | `test_tools_list_without_mcp_name_passes` | 「tools/リストは Mcp-Name がなくても成功する」 |
| `Mcp-Name` は `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | 未移植 |
| がない、または一致しない場合 `Mcp-Method` は 400 になり、 `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | 「Mcp-Method がない場合は 400 と -32020 で拒否される」「本文と一致しない Mcp-Method は拒否される」 |
| がない、または一致しない場合 `Mcp-Name` 拒否され、転送されない | `test_missing_mcp_name_on_tools_call_rejected` | 「本文と一致しない Mcp-Name は拒否され、転送されない」「tools/呼び出しに Mcp-Name がない場合は拒否され、転送されない」 |
| プロトコルバージョンを確認する | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | 「プロトコルバージョンがない場合は -32020、古いバージョンの場合は -32022」 |
| 重複したヘッダー、 `Origin`および GET は拒否される | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | 「ルーティングヘッダーの重複は拒否される」 |
| 有効な `Mcp-Param-Region` 注釈はミラーされ、検証される | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | 「リストされたスキーマに x-mcp-header があり、SDK クライアントがそれをミラーする」 |
| 無効な注釈は拒否される | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | 「有効および無効な x-mcp-header 注釈」 |
| ヘッダーと/本文の不一致、または欠落した `Mcp-Param` ヘッダーは拒否される | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | 「本文と一致しない Region ヘッダーは拒否され、転送されない」「Region ヘッダーがない場合は拒否される」 |
| 認識されない `Mcp-Param` ヘッダーは転送されるが、何も許可しない | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | 未移植 |
| 認証: トークンの欠落、発行者、audience、有効期限、署名 | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | 「トークンがない場合は、リソースメタデータとエラーコードなしで 401 が返る」「必要なスコープがすべて揃っていても、発行者が異なるトークンには 401 が返る」「別のリソース向けトークンには 401 が返る」「期限切れトークンには 401 が返る」 |
| 認可: スコープは発行者とは別に扱う | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | 「スコープがない場合は 403 が返り、 insufficient_scope 要求するスコープが示される」 |
| 投影されたヘッダーと `clientInfo` は認可に使われない | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | 「投影されたヘッダーでは認可されない。ヘッダーは許可されたツールを示し、本文は別のツールを示す」「ID は clientInfo やヘッダーではなく、トークンから取得する」 |
| サーバーはスコープを再確認する | `test_server_rechecks_scope_when_gateway_bypassed` | 「ゲートウェイを迂回した場合、サーバーはスコープを再確認する」 |
| ステップアップ: challenge、同意、スコープの和集合、一度の再試行 | `test_step_up_challenge_consent_union_and_single_retry` | 「challenge、同意、スコープの和集合、一度の再試行」 |
| ステップアップを拒否しても既存のアクセスは保持され、ループしない | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | 「拒否しても既存のアクセスは保持され、ループしない」 |
| ステップアップの再試行回数には上限がある | `test_step_up_bounded_when_issuer_grants_subset` | 「発行者が一部のスコープしか許可しない場合、再試行回数に上限がある」 |
| RFC 9207 `iss` コード交換前に検証される | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | 「RFC 9207: iss が誤っている、または存在しない場合は、トークン交換の前に停止する」 |
| 同じトレース ID を使用し、プロバイダーへの親リンクが正しい | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | 「同じトレース ID、新しいスパン ID、tracestate は保持、機密 baggage は破棄」 |
| `tracestate` は保持され、機密 baggage は破棄され、ユーザートークンは転送されない | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | 「同じトレース ID、新しいスパン ID、tracestate は保持、機密 baggage は破棄」 |
| 不正な `traceparent` は新しいトレースを開始する | `test_malformed_traceparent_starts_new_trace_not_rejected` | 「不正な traceparent は呼び出しを失敗させず、新しいトレースを開始する」 |
| 応答消失: 新しい ID、同じキー、副作用は一度のみ、 `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | 「新しいリクエスト ID、同じ操作キー、予約は一度のみ」 |
| 応答が失われ、再試行が残っていない場合に発生する `ResponseLost` | `test_fresh_key_retry_would_double_book` | 「再試行が尽きると、失われた応答は ResponseLost として表面化する」 |
| 新しいキーでは二重に予約され、異なる引数でキーを再利用すると失敗する | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | 未移植 |
| ドキュメント記載のデモ出力と一致する | `test_documented_demo_output` | 該当なし |

## このラボで扱わない内容

- 実際のIDプロバイダー、ブラウザーリダイレクト、PKCE、認可サーバーの
  ディスカバリー、クライアント登録、リフレッシュトークン。
- OpenTelemetry SDK とエクスポーター。このラボではスパンをメモリー上に記録するため、テストで
  それらを検証できます。
- ゲートウェイでの応答キャッシュ。共有の中間キャッシュに保存される前に、各結果の `cacheScope` ヘッダーを確認してから
  共有の中間キャッシュに保存される。
- Tasks 拡張機能、レート制限、本番環境でのキー管理。

## ソースの出典

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`、および
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (無効な `x-mcp-header` を登録時に拒否する) および
  `src/mcp/client/auth/utils.py` (`union_scopes` および
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) および
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- このラボのパターンは `02-Security/samples/cimd-dcr-auth` この
  リポジトリに従っており、内容は変更していません。
- [ストリーミング可能なHTTPトランスポート](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [認可](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  および [2026-07-28変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)、および
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

戻る： [Advanced Topics のレッスン](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->