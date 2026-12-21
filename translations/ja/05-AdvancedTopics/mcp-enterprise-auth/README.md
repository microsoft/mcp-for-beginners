# このトークンの発行者と対象者は誰か？

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

すべてのアクセストークンは、2つの問いに答えます。誰が発行したのか、そして誰を対象としているのか。
この演習では、MCPサーバー用のトークンを取得する3つの方法を、ローカルのテスト用環境で並べて実行します。
次に、各トークンの発行者 (`iss`)、サブジェクト
(`sub`)、オーディエンス (`aud`)を確認し、どちらかの問いに誤って答えるトークンをサーバーが拒否する様子を見ます。
を確認します。

オフィスビルに例えてみましょう。 <strong>来訪者バッジ</strong> はユーザー委任です。受付が
来訪者がサインインした後、1人の来訪者に1フロア限定で発行します。 **配送
車両用通行証** はクライアント資格情報です。車両の入館を許可しますが、人物は紐づいて
いないため、誰かのオフィスを開けることはできません。 <strong>従業員バッジ</strong> を本社が発行するのが
エンタープライズ管理認可 (EMA)です。本社が
従業員の身元を保証し、現地の受付がその証明書をフロア用バッジと交換します。本社の証明書を使ってドアを直接開けることはありません。
。

この演習では、2つのStable認可拡張、クライアントによるメタデータの検索方法の変更、および
トークンの誤用を防ぐ検証を取り上げます。

- [エンタープライズ管理認可](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`、SEP-990、Stable)
- [OAuthクライアント資格情報](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`、SEP-1046、Stable)
- [認可サーバーの検出](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  パスを含む発行者向け (SEP-2351)
- [リフレッシュトークン](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  認可サーバーが発行を拒否する場合がある (SEP-2207)
- 認可応答の発行者チェック
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))、およびクライアント
  発行者ごとに保持する資格情報

> [!IMPORTANT]
> ここにあるものはすべて学習用のテスト環境です。IDプロバイダー、認可
> サーバー、MCPサーバーは、使い捨てのES256鍵と固定時計でトークンに署名するPythonオブジェクトです。
> リクエストがプロセス外に出ることはありません。このテスト環境を本番環境にコピーしないでください。
> 代わりに、実際のIDプロバイダーとMCP SDKを使用してください。

## 学習目標

- 3つのフローを図示する。認可コードとPKCEを使ったユーザー委任、
  マシン間通信 (M2M) クライアント資格情報拡張を使うフロー、およびEMAによる
  IDアサーションからアクセストークンへの交換。
- 各フローのすべてのトークンについて、発行者、サブジェクト、オーディエンスを特定し、
  IDトークン、ID-JAG、アクセストークンのオーディエンスがそれぞれ
  異なる理由を説明する。
- サービスIDと、エンタープライズ
  IDプロバイダーを通じて委任されたユーザーを対比する。 (IdP).
- 認可サーバーが拡張を公開していない場合を検出し、コアフローに
  フォールバックするか、適切に失敗させる。
- MCPが要求する順序で、パスを含む発行者のメタデータURLを組み立てる。
- 認可サーバーがリフレッシュトークンの発行を拒否した場合に、
  追加のアクセスを要求せずに対処する。
- 3種類の発行者チェックを区別する。メタデータの発行者、認可応答の
  発行者、アクセストークンの発行者。
- クライアント資格情報を認可サーバーの発行者ごとに管理し、推奨される順序で
  登録する。

## 前提条件

OAuthのセクションを読んでください。 [MCPセキュリティ](../../02-Security/README.md)。
[Entra IDのレッスン](../mcp-security-entra/README.md) と
[OAuth 2.0のデモ](../mcp-oauth2-demo/README.md) では、実際のテナントとSpring認可サーバーを使用します。
この演習では、どちらも必要ありません。

| 言語 | ランタイム | 固定バージョンのSDK | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonの解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | なし。TypeScript `6.0.3` ビルド用 | [TypeScriptの解答](solution/typescript/README.md) |
| HTTP | 任意のMarkdownビューアー | なし | [トランスクリプト](#run-the-lab) |

クラウドリソース、アカウント、ネットワークアクセスは必要ありません。TypeScript版は
同じローカル発行者を使ってコアの契約を実行します。すべてのPythonテストを再現するわけではありません。
READMEを参照してください。

所要時間は60～90分です。

## 登場人物を確認する

| 登場人物 | 識別子 | 役割 |
| --- | --- | --- |
| エンタープライズIdP | `https://idp.example.com` | ユーザーをサインインさせ、IDトークンとID-JAGを発行する |
| MCP認可サーバー、テナント1 | `https://auth.example.com/tenant1` | 両方のMCPサーバー用のアクセストークンを発行する。発行者にはパスが含まれる。 |
| MCP認可サーバー、テナント2 | `https://auth.example.com/tenant2` | ノートサーバーを移動する場合にのみ使用 |
| MCPサーバーA | `https://mcp.example.com/notes` | ノート用ツール： `list_my_notes`, `create_note`, `index_stats` |
| MCPサーバーB | `https://mcp.example.com/reports` | レポート用ツール： `nightly_summary` |
| ユーザー | `00u-alice` (finance), `00u-bob` (sales) | エンタープライズポリシーにより、financeには読み取りと書き込み、salesには読み取りのみが許可される |

クライアントは `notes-desktop` (ユーザーがサインインするデスクトップアプリ),
`notes-agent` (エンタープライズIdPが身元を保証するAIエージェント)、および2つのサービス
ユーザーなしのもの： `notes-indexer` と `nightly-report-bot`.

## アクセストークンを取得する3つの方法

### 認可コードとPKCEによるユーザー委任

これはMCPのコアフローです。Aliceはデスクトップアプリを使います。アプリはブラウザーを
PKCEチャレンジとともにMCP認可サーバーへ誘導します。
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) および `resource`
パラメーター ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) で
MCPサーバーを指定します。返されるアクセストークンはAliceに関するもので、その1台の
サーバーを対象とします。

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

もし `create_note` が返されたら `403 insufficient_scope`、アプリは
[ステップアップフロー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
を実行し、以前に要求したものとチャレンジで指定されたものの和集合を
要求します (SEP-2350)。 [トランスクリプト01](transcripts/01-user-delegation.md).

### クライアント資格情報拡張によるマシン間通信

夜間ジョブにはユーザーがいません。署名付きクライアント
アサーション ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) を使って自身のIDを証明し、
この `client_credentials` グラントを使用します。ブラウザーも同意画面もありません。

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

参照： [トランスクリプト02](transcripts/02-client-credentials.md)。また、
`notes-indexer`クライアントシークレットで認証する2つ目のサービスも示しています。

### エンタープライズ管理認可

Aliceはすでに会社のIdPを通じてAIエージェントにサインインしているため、エージェントは彼女のIDトークンを
保持しています。エージェントはIdPに、そのIDトークンを次のものに交換するよう求めます。
Identity Assertion JWT Authorization Grant (ID-JAG) トークン交換
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))を使用します。その後、
JWTベアラーグラントとともにID-JAGをMCP認可サーバーに提示します。Aliceには
同意画面が表示されず、エージェントに何が許可されるかはIdPのポリシーによって決まります。

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

参照： [トランスクリプト03](transcripts/03-enterprise-managed-authorization.md)。その
最後のリクエストではID-JAGをMCPサーバーに直接送信し、拒否されます。

## 各トークンの発行者とオーディエンスを確認する

### ID-JAG交換における発行者とオーディエンス

トークンは3つ、発行者は2つ、オーディエンスは3つです。それぞれのトークンが有効なのは
次のホップだけです。ラベルはテスト環境の実際のクレーム値であり、テストでは
実際のトークンと照合します。

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- この **IDトークン**'のオーディエンスはSSOクライアント (`notes-agent-sso`)です。これは、
  Aliceがエージェントにサインインしたことを証明します。それ以外では役に立ちません。
- この **ID-JAG**'のオーディエンスはMCP認可サーバーの発行者です。EMA
  仕様では、トークン交換の `audience` "**MUST** は「Resource Authorization Serverの発行者
  識別子」でなければならず、 `resource`設定されている場合、
  "**MUST** は「MCP ServerのResource Identifier」でなければならないとされています。
  ([EMAセクション4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- この <strong>アクセストークン</strong>'のオーディエンスはMCPサーバーです。認可サーバーは、
  "**MUST**" 「ID-JAG内の `resource` クレーム
  によって識別されるMCPサーバーに限定」しなければなりません。 (EMAセクション5.1).

MCPサーバーが受け入れるのは、独自の認可サーバーからの `at+jwt` トークン
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) だけで、オーディエンスは自身を示す必要があります。だからこそ、
Aliceが両方のトークンのサブジェクトであっても、ID-JAGを決して受け入れません。
。

### クライアント資格情報の契約における発行者とオーディエンス

M2Mでは、クライアントが独自のアサーションを発行し、ユーザーは一切関与しません。

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

クライアント資格情報拡張では、アサーションの `iss` と `sub` は
クライアントIDであり、 `aud` は認可サーバーの発行者識別子です。「
唯一の値」であり、トークンエンドポイントURLではありません。
([OAuthクライアント資格情報](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
テスト環境では、トークンエンドポイントを対象とするアサーションを拒否し、
再利用されたアサーションも拒否します。

### 演習で使うすべてのトークン

| トークン | 発行者 (`iss`) | サブジェクト (`sub`) | オーディエンス (`aud`) | 代理する対象 | 検証者 |
| --- | --- | --- | --- | --- | --- |
| ユーザー委任のアクセストークン | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice（経由： `notes-desktop` | MCPサーバーA） |
| クライアントアサーション | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | 誰もいない。クライアントの身元を証明する。 | MCP認可サーバー |
| クライアント資格情報のアクセストークン | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | サービス自体 | MCPサーバーB |
| IDトークン | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice（エージェントへのサインイン） | エージェント |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice（経由： `notes-agent` | MCP認可サーバー） |
| EMAアクセストークン | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice（経由： `notes-agent` | MCPサーバーA） |

サーバーB用のトークンはサーバーAで拒否されます。両方の
サーバーをオーディエンスに含むトークン、テナント2のトークン、ルート発行者を指定するトークン
`https://auth.example.com`、期限切れのトークンも同様です。いずれも
`401 invalid_token`.

## サービスIDとユーザー委任の違い

どちらの拡張もブラウザーを省略するため、混同しやすいものです。違いは、
トークンが誰に関するものかです。ここでは、 `notes-indexer` はクライアント資格情報を使い、
`notes-agent` は同じノートサーバーに対してEMAを使います。

| 質問 | クライアント資格情報 (サービスID) | エンタープライズ管理認可 (ユーザー委任) |
| --- | --- | --- |
| 拡張 | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| 誰が開始するか | ユーザーがいない定期実行ジョブ | サインイン済みのAIエージェントを通じたAlice |
| 呼び出し元の身元を保証するのは誰か | シークレットまたは署名付きアサーションを使ったクライアント自身 | Aliceに関するID-JAGを使うエンタープライズIdP |
| MCP認可サーバーでのグラント | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| ブラウザーリダイレクト | なし | なし。エージェントはMCP認可サーバーの認可エンドポイントにアクセスしません。 |
| アクセストークン `sub` | `notes-indexer`、クライアントが | `00u-alice`、ユーザーが |
| アクセストークン `client_id` | `notes-indexer` | `notes-agent` |
| アクセストークン `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| スコープの上限を決めるのは誰か | そのクライアントに対する認可サーバーの許可範囲 (`notes:read`) | ユーザーのグループに対するIdPポリシー、その後に認可サーバー |
| `list_my_notes` (ユーザーの代理として動作する) | 403 `user_delegation_required` | 200、代理として動作 `00u-alice` |
| `index_stats` (サービスツール) | 200、ユーザーなし: サービス自身として動作 | 200、代理として動作 `00u-alice` |
| リフレッシュトークン | なし。同じ認証情報で新しいトークンを要求する。 | なし。IdPから新しいID-JAGを取得する。 |

クライアント認証情報トークンの値は `sub` と等しい `client_id`。ノートサーバーは
これを「ユーザーなし」とみなし、ユーザーに代わって動作するツールを拒否する。これはこのラボにおけるサーバーの
ポリシーであり、拡張仕様の規則ではない。どの
ツールをサービスが呼び出せるかはサーバーが決める。ユーザーの
subjectと偶然一致するクライアントIDを、そのユーザーとして動作させてはならない。このラボの認可サーバーは、そのようなクライアントの
登録を拒否する。

EMA経由でも同じポリシーが適用される。Bobは営業部門に所属しているため、IdPは彼に
`notes:read` のみを付与する。 `create_note` が要求されると、エージェントは `notes:write`ステップアップを試みるが、IdPは引き続き読み取り専用と応答し、エージェントは
で停止する。
`403 insufficient_scope` 再試行するのではなく。

## 拡張をネゴシエートし、存在しない場合はフォールバックする

拡張はオプトイン方式です。「拡張はオプトイン方式であり、デフォルトでは有効になりません」
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
各側はサポート内容を示す:

- クライアントは各リクエストの
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`に拡張を列挙する。
  トランスクリプトでは、すべての `tools/call`.
- EMAの場合、クライアントはMCP認可サーバーのメタデータで
  `urn:ietf:params:oauth:grant-profile:id-jag` を
  `authorization_grant_profiles_supported` (EMA section 6)に、IdPの
  メタデータで `urn:ietf:params:oauth:token-type:id-jag` を
  `identity_chaining_requested_token_types_supported`.
- クライアント認証情報の場合、認可サーバーは `client_credentials`
  に列挙する。 `grant_types_supported`MCPサーバーは拡張を
  その `server/discover` 機能として公開することもできる。拡張仕様では任意とされているが、
  推奨されている。

一方が拡張をサポートしない場合、「サポートしている側は、
コアプロトコルの動作にフォールバックするか、拡張が必須であれば
適切なエラーを返してリクエストを拒否する必要がある」
([グレースフルデグラデーション](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
このラボでは両方の結果をテストする:

| 状況 | クライアントの動作 | アクセス許可 |
| --- | --- | --- |
| 認可サーバーがID-JAGプロファイルを公開しておらず、エージェントにはフォールバックがある | コアの認可コードフローを使用する。IdPは呼び出さない。 | 同じ `notes:read` 要求していたはずの |
| 同じ状況だが、エージェントはEMAを必須としている | 送信前に `ExtensionUnavailable` を発生させる | 何もない |
| 認可サーバーが `client_credentials` | を発生させる `ExtensionUnavailable`。認証情報は送信されない。 | 何もない |
| MCPサーバーがクライアント認証情報拡張を公開していない | 引き続き動作する: 認可サーバーのメタデータによって決まる | `reports:read` のみ |

フォールバックしても、より多くを要求することにはならない。フォールバックするクライアントは
MCPサーバーが指定したスコープを要求し、拡張が許可した可能性のあるものは要求しない。
[トランスクリプト04を参照](transcripts/04-extension-not-advertised.md).

## パスを含むissuerのメタデータを検出する

テナント1のissuerにはパスが含まれる: `https://auth.example.com/tenant1`。これをURLに含める方法は
次の2通りある: `/.well-known/` このようなURLに

- <strong>パス挿入</strong> では、ホストとパスの間にwell-known名を挿入する。
- <strong>パス追加</strong> では、パスの後にwell-known名を追加する。

パス要素を含むissuer URLの場合、クライアントは <strong>必ず</strong> 次の優先順位に従ってエンドポイントを
試す必要がある」
([認可サーバーの検出](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. パス挿入によるOAuth 2.0認可サーバーメタデータ:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. パス挿入によるOpenID Connect検出:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. パス追加によるOpenID Connect検出:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdPのようにパスを含まないissuerの場合、クライアントは
`/.well-known/oauth-authorization-server` を試し、その後
`/.well-known/openid-configuration` ルートで試す。

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

フィクスチャは、テナント1のメタデータを3つのURLのどこからでも提供できる。また、ホストのルートには、issuerとして
を指定し、 `https://auth.example.com`
スコープを提示する偽のメタデータも `notes:admin` 最初に見つかったものを使って停止し、 `200`は行わず、
が正確に `issuer` と一致しない文書は拒否する。仕様では、issuerが異なる場合、
と記載されている。
クライアントはメタデータを <strong>使用してはならない</strong> 。MCP Python SDKも同じ
リストを構築し、テストで両者を比較する。
[トランスクリプト05を参照](transcripts/05-pathful-issuer-discovery.md)。最初の2つの
URLが返す内容は `404`.

## リフレッシュトークンを当てにしない

この [リフレッシュトークンの規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) はクライアントに許可を与えるものであり、保証ではない。クライアントは "<strong>してもよい</strong> を追加して
`offline_access` を `scope` 認可サーバーが
に列挙している場合に、パラメーター」 `scopes_supported`。また、クライアントは "<strong>してはならない</strong> リフレッシュトークンが発行されると
想定すること。認可サーバーには裁量がある」。MCPサーバーは "<strong>べきではない</strong>" を
`offline_access` 保護対象リソースのメタデータに列挙すること。

テナント1は `offline_access` および `refresh_token` グラントを列挙しているが、この
シナリオでは発行を見送る。 `notes:read` を付与し、リフレッシュトークンは発行しない。
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

クライアントは追加のスコープを指定して再試行せず、持っていないリフレッシュトークンを使った
リクエストも送信しない。アクセストークンが期限切れになると、最初に要求したものとまったく同じスコープで再認可する。
トランスクリプト06を参照
[トランスクリプト06](transcripts/06-refresh-token-declined.md).

ラボ全体で、次の2つの関連ルールが適用される:

- リフレッシュによってスコープが拡大することはない。元の許可より広い範囲を求めるリフレッシュリクエストは、
  元の許可を超えるものとして `invalid_scope`
  ([RFC 6749 section 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  リフレッシュトークンを別のリソースに移すことはできず、ローテーション後の各リフレッシュトークンは1回しか使えない。スコープを広げるには、必ずユーザーに再度要求する。
  スコープを広げるには、必ずユーザーに再度要求する。
- EMAのアクセストークンにはリフレッシュトークンが付属しない。認可サーバーは
  ID-JAGに対してリフレッシュトークンを返すべきではなく、アクセストークンの有効期限が切れたらクライアントは新しい
  ID-JAGを取得する
  ([ID-JAG section 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## 3種類の異なるissuerを確認する

「issuer」は3つの別々のチェックに登場し、それぞれ異なる攻撃を防ぐ:
攻撃を防ぐ:

| チェック | 比較対象 | 基準 | 規則 | 不一致の場合 |
| --- | --- | --- | --- | --- |
| メタデータのissuer | `issuer` メタデータ文書内の | URLの作成元となったissuer | [RFC 8414 section 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | メタデータを使用しない |
| 認可レスポンスのissuer | `iss` アプリへのリダイレクト時の | ユーザーを誘導したissuer | [RFC 9207 section 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | コードを交換せず、エラーも表示しない |
| アクセストークンのissuer | `iss` トークン内のclaim | MCPサーバー自身の認可サーバー | [RFC 9068 section 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

2つ目のチェックは、悪意のある認可サーバーが
アプリをだまして別のサーバーのコードを自分に送信させる、ミックスアップ攻撃を防ぐ。MCPクライアントは "<strong>必ず</strong>
送信前にRFC9207 Section 2.4の検証を
いずれかのトークンエンドポイントへ認可コードを送信する前に適用する必要があり」、単純な文字列比較で照合する。
大文字小文字の変換や末尾スラッシュの正規化は行わない
([認可レスポンスの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` レスポンス内にある場合 | クライアントの動作 |
| --- | --- | --- |
| `true` | 存在する | 記録済みのissuerと比較する |
| `true` | 存在しない | レスポンスを拒否する |
| `false` 存在するか、存在しない | 存在する | 記録済みのissuerと比較する |
| `false` 存在するか、存在しない | 存在しない | 続行する |

ラボのテストでは、この表の全行をMCP Python SDKの
`validate_authorization_response_iss`と照合し、不一致がある場合は
トークンリクエストを送る前にクライアントが停止することを確認する。
[MCPのセキュリティ](../../02-Security/samples/cimd-dcr-auth/README.md) にあるTypeScriptのサンプルも、同じ
チェックを実施する
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
「issuerが不一致なら、トークン交換前に必ず停止する」。

> [!WARNING]
> トークンのsubjectだけでは、誰が発行したかは分からない。ID-JAGとアクセストークンは、どちらも
> についてのものだ。 `00u-alice`を必ず確認し、 `iss`, `aud`と `typ`
> を照合したうえで、設定したissuerのみを信頼する。

## 認可サーバーごとに一度だけ登録する

すべての選択肢をサポートするクライアントは、 "<strong>すべき</strong>" この順序で登録する
([クライアント登録](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. その認可サーバーに事前登録されたクライアント情報。
2. Client ID Metadata Document (CIMD)。認可サーバーが設定している場合は
   `client_id_metadata_document_supported`.
3. 動的クライアント登録 (DCR)を使用する。これは非推奨であり、
   下位互換性のために残されている。
4. ユーザーに尋ねる。

認証情報は、それを発行した認可サーバーに属する。クライアントは
"<strong>必ず</strong> 認証情報を、特定の認可サーバーに紐付けて
管理する必要がある。紐付けには、その認可サーバーの `issuer` 識別子を使用し、
"<strong>決して</strong> 別の認可サーバーのクライアント認証情報を再利用してはならない」
(同じページの「認可サーバーへのバインド」).

では、 [トランスクリプト07](transcripts/07-client-registration.md)ノートサーバーが
テナント1からテナント2に切り替わる。3つのデスクトップクライアントは、テナント1が発行した `notes-desktop`,
を保持しているため、いずれもテナント2には送信しない:

- CIMDクライアントはHTTPSのクライアントIDを使うため、CIMDをサポートする任意の認可サーバーで動作する。登録エンドポイントは呼び出さない。
  登録エンドポイントは呼び出さない。
- を省略したDCRクライアントは拒否される。OIDCでは `application_type` これが
  とみなされ、また、 `web` アプリはループバックリダイレクトURIを使用できないためだ。DCR `web` クライアントは
  必ず "<strong>適切な</strong> を指定する必要がある。 `application_type`".
- を送信するDCRクライアントは `application_type: "native"` 成功し、新しいクライアントIDをテナント2のissuerに紐付けて保存する。
  新しいクライアントIDをテナント2のissuerに紐付けて保存する。

DCRでもサービスIDは作成できない。このラボの認可サーバーは、
と `authorization_code` のクライアントのみを登録し、CIMD文書が自らに
`refresh_token` を付与することもできない。
`client_credentials`.

## サーバーが検証できるリクエストメタデータを送信する

トランスクリプト内のすべてのMCPリクエストには、 `Mcp-Method` と `Mcp-Name`
のヘッダーがJSON-RPC本文とともに含まれる
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
フィクスチャのMCPサーバーはトークンを確認した後、ヘッダーと本文が一致しないリクエストをHTTP
およびJSON-RPCエラー `400` で拒否する。これは `-32020`ツールを実行する前に行われる。
また、
クライアントはプロトコルのバージョンとクライアント情報も `_meta` すべての
リクエストで送信する。セッションにこれらの情報は保持されないためだ。

## ラボを実行する

次の [Pythonソリューション](solution/python/README.md) に従ってセットアップし、その後
からデモを実行する: `solution/python`:

```powershell
python -W error demo.py
```

デモでは8つのシナリオを実行し、1つのJSONレポートを出力する。コミット済みのHTTP
トランスクリプトには、同じリクエストが通信上でどのように見えるかが示されている:

| トランスクリプト | 確認する内容 |
| --- | --- |
| [01 ユーザー委任](transcripts/01-user-delegation.md) | PKCE、 `resource`, `iss` リダイレクト時、 `notes:read notes:write` |
| [02 クライアント認証情報](transcripts/02-client-credentials.md) | クライアントアサーション、 `sub` と等しい `client_id`, `403 user_delegation_required` |
| [03 エンタープライズ管理の認可](transcripts/03-enterprise-managed-authorization.md) | トークン交換 `audience`、JWT bearer grant、MCPサーバーによるID-JAGの拒否 |
| [04 拡張が公開されていない](transcripts/04-extension-not-advertised.md) | IdPへのリクエストなし。認可コードフローにフォールバック |
| [05 パスを含むissuerの検出](transcripts/05-pathful-issuer-discovery.md) | 2つの `404` 応答を経て、3つ目のURLからメタデータを取得 |
| [06 リフレッシュトークンの拒否](transcripts/06-refresh-token-declined.md) | `offline_access` 要求、 `notes:read` 許可、再認可 |
| [07 クライアント登録](transcripts/07-client-registration.md) | CIMD、DCR要求の拒否、その後 `application_type` `native` |

### 期待される出力

ここではレポートを簡略化しており、一部のキーを省略しています。表示されている各値はすべて
デモと完全に一致します。テストではこのブロックを `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## 動作を検証する

から `solution/python`を実行します：

```powershell
python -W error -m pytest -q
```

33件のテストがすべて成功することを確認します。各テストの最後に監査を実行し、リクエスト
ログを読み込み、発行または受け入れられた各トークンを検証して、次の設定上の
制限と照合します。各MCPサーバーが定義するスコープ、各
サービスの許可範囲、各グループのIdPポリシーです。リフレッシュも、元となる
グラントと照合されます。そのため、どのテストも、いずれかのフローがひそかにアクセスを
拡大している状態で成功することはありません。また、メタテストによって監査が各種の拡大を検出することを証明します。

| 基準 | テスト |
| --- | --- |
| ID-JAG交換図の発行者と対象者が実際のトークンと一致する | `test_c1_id_jag_exchange_issuers_and_audiences` |
| クライアント認証情報の契約図の発行者と対象者が実際のトークンと一致する | `test_c1_client_credentials_contract_issuers_and_audiences` |
| サービスIDとユーザー委任の表がフィクスチャと一致する | `test_c2_service_identity_versus_user_delegation_table` |
| ローカルメタデータのみを使用し、ソケットを無効にする | `test_c3_all_metadata_comes_from_local_fixtures` |
| パス付き発行者：SEP-2351の順序で挿入し、その後に追加する | `test_c4_pathful_issuer_insertion_then_appending_order` |
| 認可サーバーがリフレッシュトークンを拒否し、クライアントが同じスコープで再認可する | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCEを使用したユーザー委任と `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| 3つの異なる対象者があり、MCPサーバーはID-JAGを決して受け入れない | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 対象者が誤ったトークンを拒否する | `test_wrong_audience_token_rejected` |
| EMAが通知されない場合のフォールバック | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| クライアント認証情報はサポートされない | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` 不一致はトークン要求の前に拒否される | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| 3つの発行者チェックはそれぞれ別個である | `test_three_issuer_checks_are_distinct` |
| リフレッシュによってスコープが拡大されることはない | `test_refresh_never_broadens_scope` |
| EMAはリフレッシュトークンではなく、新しいID-JAGで更新する | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| 認可サーバーは不正なID-JAGを拒否する：対象者が誤っている `aud`, `resource`, `client_id`, `typ`、または署名鍵が誤っている、有効期限切れ、サブジェクトがない、あるいはID-JAGの範囲を超えるスコープ | `test_as_rejects_id_jag_claim_violations` |
| IdPはトークン交換時にグループポリシーと対象者ルールを適用する | `test_idp_enforces_policy_on_token_exchange` |
| クライアント認証情報は各サービスの許可範囲内に収まる | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| 両方のトークンエンドポイントが複数のクライアント認証方式をHTTP 400で拒否する `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` と `Mcp-Name` は本文と一致する必要がある | `test_mcp_request_headers_must_match_body` |
| 発行者をキーとする認証情報 | `test_credentials_keyed_by_issuer_after_server_moves` |
| 登録順序、CIMD、DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDKプロバイダーがフィクスチャに対して動作する | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| 監査で拡大を検出する | `test_audit_detects_each_kind_of_broadening` |
| トランスクリプトとこのREADMEがフィクスチャと一致する | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

この [TypeScript版](solution/typescript/README.md) でテストを実行し、
同じ監査を行います。 `solution/typescript`から `npm ci`, `npm run build`を実行すると、
`npm test`3つの対象者、対象者が誤った場合の拒否、
フォールバックとその正常な失敗、RFC 9207の `iss` 不一致、拒否された
リフレッシュトークン、パス付きディスカバリー、発行者をキーとする認証情報を検証できます。

## 実際のテナントで試す

実際のIDプロバイダーに対してこのラボを再現するには、まず公開されている
メタデータを確認してください。次の項目を探します： `authorization_grant_profiles_supported` MCPの
認可サーバー上の `identity_chaining_requested_token_types_supported`
およびIdP上の項目です。どちらかが欠けている場合、そのプロバイダーはEMAをサポートしていないため、クライアントはトランスクリプト04のようにフォールバックする必要があります。次に、デコードしたトークンを
の表と比較します。
トークンごとの情報は、 [ラボ内の各トークン](#every-token-in-the-lab).

> [!NOTE]
> このラボはMicrosoft Entra ID、Okta、その他の
> ホスト型IdPに対して実行されていません。各プロバイダーがID-JAGを発行するか、またどのクレームを含めるかは、
> <strong>未検証</strong> です。 [Entra IDのレッスン](../mcp-security-entra/README.md)
> では、実際のテナントを使ったユーザー委任の動作する設定を紹介しています。

## このラボで検証していないこと

以下はテストの実行範囲外であり、それぞれ <strong>未検証</strong>:

- Microsoft Entra IDやOktaを含む、実際のIDプロバイダーの動作。
- 実際のネットワーク通信とTLS。すべてのリクエストはプロセス内の関数呼び出しです。
- TypeScript版では再現していないPythonラボの一部。たとえば、
  SDKプロバイダーテストやCIMDおよびDCR登録です。READMEに記載されています。
- このREADMEのMarkdown lintとMermaidレンダリング。
- 完全なMCPサーバー準拠。フィクスチャサーバーは `tools/call` のみを返します。
  そのcapabilitiesオブジェクトは、 `server/discover` の結果に含まれるものと同じですが、
  メソッドは提供しません。 `server/discover` メソッド。
- トークン交換のサブジェクトとしてのSAMLアサーションやIdPリフレッシュトークン。
- 本番環境の鍵管理。フィクスチャは起動時に使い捨ての鍵を生成します。

## 他のレッスンとの関係

- [MCPセキュリティ](../../02-Security/README.md) ではMCP向けOAuthを紹介し、
  TypeScriptのCIMDおよびDCRサンプルを掲載しています。
- [Entra ID](../mcp-security-entra/README.md) はユーザー委任用に汎用的なEntraアクセストークンを
  発行します。ID-JAG交換は紹介していません。
- [OAuth 2.0デモ](../mcp-oauth2-demo/README.md) ではSpring認可
  サーバーを実行します。 `client_credentials`。クライアント認証情報の拡張仕様にある、クライアントアサーションの対象者などの
  契約が定められる前のものです。

## 情報源の出典

以下の公開ページを基に2026-12-03に確認しました。両方の認可
拡張機能は <strong>安定版</strong> として
[拡張機能の概要](https://modelcontextprotocol.io/extensions/overview).

### に掲載されています。

| トピック | 情報源 | 状態 |
| --- | --- | --- |
| EMA：トークン交換 `audience` および `resource` (必須)、アクセストークンの対象者 (必須)、次を通じたディスカバリー `authorization_grant_profiles_supported` | [EMAの概要](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA仕様 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) 第4、5.1、6節 | SEP-990、安定版 |
| ID-JAG形式、 `typ` `oauth-id-jag+jwt`、リフレッシュトークンなし (すべきではない)、IdPメタデータ | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) 第4.4.1、4.4.3、7節 | IETFインターネットドラフト |
| クライアント認証情報：アサーション `iss`, `sub`および `aud` (発行者のみ)、クライアント機能は `_meta`、サーバーによる通知は任意 | [OAuthクライアント認証情報](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [仕様 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046、安定版 |
| 拡張機能はオプトイン。未対応の場合はフォールバックするか拒否する | [拡張機能の概要](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | 現行 |
| パス付き発行者のディスカバリー順序 (必須)、メタデータの発行者が正確に一致すること (必須) | [認可サーバーのディスカバリー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351、2026-07-28 |
| `offline_access` (してもよい)、リフレッシュトークンがあると想定しない (してはならない)、リソースメタデータには含めない (すべきではない) | [リフレッシュトークン](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207、2026-07-28 |
| ステップアップではスコープの和集合を要求する | [ステップアップ認可フロー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350、2026-07-28 |
| 認可レスポンス `iss` の検証 (必須)、正規化しない (してはならない) | [認可レスポンスの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| 登録順序 (すべき), `application_type` (必須)、認証情報は発行者をキーとする (必須) | [クライアント登録](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28；DCRは非推奨 |
| リフレッシュでスコープを拡大することはできない | [RFC 6749第6節](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| メタデータURLと発行者の一致 | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) 第3.1節および第3.3節 | RFC |
| アクセストークン `typ` `at+jwt` および `iss` および `aud` の検証 | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) 第4節 | RFC |
| トークン交換、JWTベアラーグラントとクライアントアサーション、PKCE、リソースインジケーター、保護されたリソースのメタデータ | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### 仕様ではなく、ラボでの実践

- この `user_delegation_required` エラーと、サービスのトークンではユーザーツールを
  呼び出せないというルールは、このラボのサーバーポリシーです。
- IdPのグループポリシー、サービスごとのスコープ許可範囲、および
  認可サーバーが破棄する `offline_access` 設定はフィクスチャの設定です。
- リフレッシュトークンが拒否された後に同じスコープで再認可することは、安全な
  慣行であり、上記の「してはならない」という要件から導かれます。仕様は、
  その後にクライアントが何をするかを規定していません。
- ユーザーのサブジェクトと一致するクライアントIDを拒否すること、再利用された
  アサーションを拒否すること、アサーションの有効期間を300秒に制限することは、
  セキュリティ強化のための選択です。
- `X-Fixture-User` はブラウザーセッションの代わりです。実際の認可サーバーでは
  Cookieとサインインページを使用します。

戻る： [高度なトピック](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->