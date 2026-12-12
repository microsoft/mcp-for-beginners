# このトークンの発行者と対象者は誰ですか？

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

すべてのアクセストークンは、2つの問いに答えます。発行者は誰か、そして誰を対象としているかです。
このラボでは、MCPサーバー用のトークンを取得する3つの方法を、ローカルのフィクスチャを相手に並べて実行します。
次に、各トークンの発行者 (`iss`)、サブジェクト
(`sub`)、オーディエンス (`aud`)を読み取り、どちらかの問いに誤って答えるトークンをサーバーが拒否する様子を確認します。
。

オフィスビルを思い浮かべてください。 <strong>来訪者バッジ</strong> はユーザー委任です。受付が
ゲストのサインイン後、そのゲスト用に、特定のフロアへのバッジを発行します。 **配達用
バン用の通行証** はクライアント資格情報です。車両は入館できますが、人は乗っていないため、誰のオフィスも開けられません。
。 <strong>社員バッジ</strong> は本社から発行され、
エンタープライズ管理認可 (EMA)です。本社が社員を保証し、現地の受付はその保証書をフロアバッジに交換します。誰も本社の保証書を使って、ドアを直接開けることはありません。
社員を保証し、現地の受付はその保証書をフロアバッジに交換します。誰も
本社の保証書を使って、ドアを直接開けることはありません。

このラボでは、Stableの認可拡張機能2つ、クライアントによるメタデータの検出方法の変更1つ、そしてトークンの不正使用を防ぐチェックを扱います。
次のとおりです。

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
  発行者ごとに保持される資格情報

> [!IMPORTANT]
> ここに登場するものはすべて、学習用のフィクスチャです。IDプロバイダー、認可サーバー、MCPサーバーは、使い捨ての
> ES256鍵と固定クロックでトークンに署名するPythonオブジェクトです。リクエストがプロセスの外に出ることはありません。フィクスチャを本番環境にコピーしないでください。代わりに、ご利用のIDプロバイダーとMCP SDKを使用してください。
> リクエストがプロセスの外に出ることはありません。フィクスチャを本番環境にコピーしないでください。
> ご利用のIDプロバイダーとMCP SDKを使用してください。

## 学習目標

- 次の3つのフローを図にする：認可コードとPKCEによるユーザー委任、
  マシン間通信 (M2M) クライアント資格情報拡張によるフロー、およびEMAによる
  IDアサーションからアクセストークンへの交換。
- 各フローの各トークンについて、発行者、サブジェクト、オーディエンスを挙げ、
  IDトークン、ID-JAG、アクセストークンのオーディエンスがそれぞれ異なる理由を
  説明する。
- サービスIDと、エンタープライズIDプロバイダーを通じて委任されたユーザーを
  比較する (IdP).
- 認可サーバーが拡張機能を公開していない場合を検出し、コアフローにフォールバックするか、適切に失敗させる。
  コアフローにフォールバックするか、適切に失敗させる。
- MCPが求める順序で、パスを含む発行者のメタデータURLを組み立てる。
- リフレッシュトークンの発行を拒否する認可サーバーに対処する。
  アクセスを追加で要求せずに対処する。
- 次の3つの発行者チェックを区別する：メタデータの発行者、認可応答の発行者、
  アクセストークンの発行者。
- クライアント資格情報を認可サーバーの発行者ごとに保持し、推奨される順序で登録する。
  推奨される順序で登録する。

## 前提条件

OAuthの各セクションを読む [MCPのセキュリティ](../../02-Security/README.md)。
[Entra IDのレッスン](../mcp-security-entra/README.md) と
[OAuth 2.0のデモ](../mcp-oauth2-demo/README.md) では、実際のテナントとSpring認可サーバーを紹介しています。
このラボでは、どちらも必要ありません。

| 言語 | ランタイム | 固定SDK | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonソリューション](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | なし。TypeScript `6.0.3` ビルド用 | [TypeScriptソリューション](solution/typescript/README.md) |
| HTTP | 任意のMarkdownビューアー | なし | [トランスクリプト](#run-the-lab) |

クラウドリソース、アカウント、ネットワークアクセスは不要です。TypeScript版は、同じローカル発行者を使ってコアコントラクトを実行します。
Pythonのすべてのテストを再現するわけではありません。
READMEを参照してください。

所要時間は60～90分です。

## 登場する関係者

| 関係者 | 識別子 | 役割 |
| --- | --- | --- |
| エンタープライズIdP | `https://idp.example.com` | ユーザーをサインインさせ、IDトークンとID-JAGを発行する |
| MCP認可サーバー、テナント1 | `https://auth.example.com/tenant1` | 両方のMCPサーバー向けにアクセストークンを発行する。発行者にはパスがあります。 |
| MCP認可サーバー、テナント2 | `https://auth.example.com/tenant2` | ノートサーバーが移動する場合にのみ使用 |
| MCPサーバーA | `https://mcp.example.com/notes` | ノート用ツール： `list_my_notes`, `create_note`, `index_stats` |
| MCPサーバーB | `https://mcp.example.com/reports` | レポート用ツール： `nightly_summary` |
| ユーザー | `00u-alice` (財務), `00u-bob` (営業) | エンタープライズポリシーにより、財務は読み書き可能、営業は読み取り専用 |

クライアントは `notes-desktop` (ユーザーがサインインするデスクトップアプリ),
`notes-agent` (エンタープライズIdPが保証するAIエージェント)、および2つのサービス
（ユーザーなし）： `notes-indexer` と `nightly-report-bot`.

## アクセストークンを取得する3つの方法

### 認可コードとPKCEによるユーザー委任

これはMCPのコアフローです。Aliceはデスクトップアプリを使います。アプリはPKCEチャレンジを付けて、彼女のブラウザーをMCP認可サーバーに誘導します。
PKCEチャレンジ
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) と `resource`
パラメーター ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) は対象の
MCPサーバーを指定します。返されるアクセストークンは、Aliceについてのものであり、その1つのサーバー向けです。
その1つのサーバー向けです。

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

次の場合 `create_note` が返されると `403 insufficient_scope`、アプリは
[ステップアップフロー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
を実行し、以前に要求したものと、チャレンジが指定するものの和集合を要求します。
を指定する (SEP-2350)。 [トランスクリプト01](transcripts/01-user-delegation.md).

### クライアント資格情報拡張によるマシン間通信

夜間ジョブにはユーザーがいません。署名付きクライアント
アサーション ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) を使って自らのIDを証明し、
そのうえで `client_credentials` グラントを使用します。ブラウザーも同意画面もありません。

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

参照： [トランスクリプト02](transcripts/02-client-credentials.md)。ここでは
`notes-indexer`クライアントシークレットで認証する2つ目のサービスも紹介します。

### エンタープライズ管理認可

Aliceはすでに会社のIdPを通じてAIエージェントにサインインしているため、エージェントは彼女のIDトークンを保持しています。エージェントはIdPに、そのIDトークンを次のものに交換するよう要求します。
IdPに、そのIDトークンを
ID Assertion JWT Authorization Grant (ID-JAG) トークン交換
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))を使って交換します。その後、エージェントは
JWTベアラーグラントを使い、ID-JAGをMCP認可サーバーに提示します。Aliceに同意画面は表示されず、エージェントに何が許可されるかはIdPのポリシーが決定します。
エージェントに何が許可されるかはIdPのポリシーが決定します。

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
最後のリクエストはID-JAGをMCPサーバーに直接送信し、サーバーはそれを拒否します。

## 各トークンの発行者とオーディエンスを確認する

### ID-JAG交換における発行者とオーディエンス

3つのトークン、2つの発行者、3つのオーディエンス。それぞれのトークンが有効なのは、次のホップだけです。
ラベルにはフィクスチャ内の実際のクレーム値が記載されており、テストではそれらを実際にやり取りされるトークンと照合します。
実際にやり取りされるトークンと照合します。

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

- その **IDトークン**'のオーディエンスはSSOクライアントです。 (`notes-agent-sso`)。これは
  Aliceがエージェントにサインインしたことを証明します。それ以外では役に立ちません。
- その **ID-JAG**'のオーディエンスはMCP認可サーバーの発行者です。EMA
  仕様では、トークン交換の `audience` "**MUST** は「Resource Authorization Serverの発行者
  識別子でなければならない」と定められています。また、 `resource`が設定されている場合、
  "**MUST** は「MCP ServerのResource Identifierでなければならない」と定められています。
  ([EMAセクション4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- その <strong>アクセストークン</strong>'のオーディエンスはMCPサーバーです。認可サーバーは
  "**MUST**" 「 `resource` クレームで特定されるMCPサーバー
  だけに制限しなければならない」と定められています。 (EMAセクション5.1).

MCPサーバーが受け入れるのは、自身の認可サーバーからの `at+jwt` トークン
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) だけで、オーディエンスも自身であるものに限られます。したがって、Aliceがどちらのトークンでもサブジェクトであるにもかかわらず、
ID-JAGを受け入れることはありません。
ID-JAGを受け入れることはありません。

### クライアント資格情報コントラクトにおける発行者とオーディエンス

M2Mでは、クライアントが自分自身のアサーションを発行し、ユーザーは一切関与しません。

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
クライアントIDであり、 `aud` は認可サーバーの発行者識別子で、「
唯一の値」であり、トークンエンドポイントURLではないと定めています。
([OAuthクライアント資格情報](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
このフィクスチャは、トークンエンドポイントを宛先とするアサーションを拒否し、
再利用されたアサーションも拒否します。

### ラボ内のすべてのトークン

| トークン | 発行者 (`iss`) | サブジェクト (`sub`) | オーディエンス (`aud`) | 代理する対象 | 検証者 |
| --- | --- | --- | --- | --- | --- |
| ユーザー委任アクセストークン | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice、経由： `notes-desktop` | MCPサーバーA |
| クライアントアサーション | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | 誰もいない。クライアントのIDを証明する。 | MCP認可サーバー |
| クライアント資格情報アクセストークン | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | サービス自体 | MCPサーバーB |
| IDトークン | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice、エージェントへのサインイン | エージェント |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice、経由： `notes-agent` | MCP認可サーバー |
| EMAアクセストークン | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice、経由： `notes-agent` | MCPサーバーA |

サーバーB向けのトークンはサーバーAで拒否されます。オーディエンスに両方のサーバーが含まれるトークン、テナント2からのトークン、ルート発行者を指定するトークン
、および期限切れのトークンも同様です。いずれも
`https://auth.example.com`拒否されます。
`401 invalid_token`.

## サービスIDとユーザー委任の違い

どちらの拡張機能もブラウザーを省略するため、混同しやすいものです。違いはトークンが誰についてのものかです。
ここでは、 `notes-indexer` はクライアント資格情報を使用し、
`notes-agent` は同じノートサーバーに対してEMAを使用します。

| 問い | クライアント資格情報 (サービスID) | エンタープライズ管理認可 (ユーザー委任) |
| --- | --- | --- |
| 拡張機能 | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| 開始するのは誰か | ユーザーがその場にいない定期実行ジョブ | サインイン済みのAIエージェントを通じたAlice |
| 呼び出し元を保証するのは誰か | シークレットまたは署名付きアサーションを使うクライアント自身 | AliceについてのID-JAGを使うエンタープライズIdP |
| MCP認可サーバーでのグラント | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| ブラウザーリダイレクト | なし | なし。エージェントがMCP認可サーバーの認可エンドポイントを訪れることはありません。 |
| アクセストークン `sub` | `notes-indexer`、クライアント | `00u-alice`、ユーザー |
| アクセストークン `client_id` | `notes-indexer` | `notes-agent` |
| アクセストークン `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| スコープに上限を設けるのは誰か | そのクライアントに対する認可サーバーの許可範囲 (`notes:read`) | ユーザーのグループに対するIdPポリシー、その後に認可サーバー |
| `list_my_notes` (ユーザーの代理として動作) | 403 `user_delegation_required` | 200、代理している対象 `00u-alice` |
| `index_stats` (サービスツール) | 200、ユーザーなし：サービス自体として動作 | 200、代理で動作 `00u-alice` |
| リフレッシュトークン | なし。同じ認証情報で新しいトークンを要求する。 | なし。IdPから新しいID-JAGを取得する。 |

クライアント認証情報トークンの `sub` 次の値は `client_id`。ノートサーバーは
これを「ユーザーなし」として扱い、ユーザーの代理で動作するツールを拒否します。これはこのラボにおけるサーバーの
ポリシーであり、拡張機能の規則ではありません。どの
ツールをサービスが呼び出せるかは、サーバーが決定します。ユーザーの
subjectとたまたま一致するクライアントIDを、そのユーザーとして動作させてはいけません。このラボの認可サーバーはそのようなクライアントの
登録を拒否します。

EMAでもポリシーは同じように機能します。ボブは営業部門に所属しているため、IdPが彼に付与するのは
`notes:read` のみです。 `create_note` を要求すると、 `notes:write`エージェントは
段階を引き上げますが、IdPは引き続き読み取り専用と応答するため、エージェントは
`403 insufficient_scope` で再試行せずに停止します。

## 拡張機能をネゴシエートし、存在しない場合はフォールバックする

拡張機能はオプトインです。「拡張機能はオプトインであり、デフォルトでは有効になりません」
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
各側はサポートする機能を示します。

- クライアントは各リクエストの
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`に拡張機能を含めます。
  トランスクリプトでは、すべての `tools/call`.
- EMAでは、クライアントはMCP認可サーバーのメタデータで
  `urn:ietf:params:oauth:grant-profile:id-jag` の
  `authorization_grant_profiles_supported` (EMAセクション6)を確認し、IdPの
  メタデータで `urn:ietf:params:oauth:token-type:id-jag` を確認します。
  `identity_chaining_requested_token_types_supported`.
- クライアント認証情報の場合、認可サーバーは `client_credentials`
  に `grant_types_supported`を記載します。MCPサーバーも
  の `server/discover` 機能で拡張機能を通知できます。拡張機能の仕様ではこれは任意ですが、
  推奨されています。

一方が拡張機能をサポートしていない場合、「サポートする側は、
コアプロトコルの動作にフォールバックするか、拡張機能が必須であれば
適切なエラーでリクエストを拒否する必要があります」
([グレースフルデグラデーション](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
このラボでは、どちらの結果もテストします。

| 状況 | クライアントの動作 | アクセス許可 |
| --- | --- | --- |
| 認可サーバーがID-JAGプロファイルを通知せず、エージェントにフォールバック手段がある | コアの認可コードフローを使用する。IdPは呼び出さない。 | 同じ `notes:read` 要求していたはずの |
| 同じだが、エージェントはEMAを必須とする | を発生させる `ExtensionUnavailable` トークンリクエストを送信する前に | 何もない |
| 認可サーバーがサポートしていない `client_credentials` | を発生させる `ExtensionUnavailable`。認証情報は送信されない。 | 何もない |
| MCPサーバーがクライアント認証情報拡張機能を通知していない | 引き続き動作する。判断するのは認可サーバーのメタデータ | `reports:read` のみ |

フォールバックは、より多くの権限を要求することではありません。フォールバックするクライアントは、
拡張機能が許可していた可能性のあるものではなく、MCPサーバーが指定したスコープを要求します。
[トランスクリプト04](transcripts/04-extension-not-advertised.md).

## パスを含むissuerのメタデータを検出する

テナント1のissuerにはパスがあります。 `https://auth.example.com/tenant1`次の2つの
方法で、 `/.well-known/` のようなURLに名前を含められます。

- <strong>パス挿入</strong> ホストとパスの間にwell-known名を挿入する。
- <strong>パス追加</strong> パスの後ろにwell-known名を追加する。

パス要素を含むissuer URLの場合、「クライアントは <strong>必ず</strong> 次の優先順位でエンドポイントを
試す
([認可サーバー検出](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. パス挿入によるOAuth 2.0認可サーバーメタデータ：
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. パス挿入によるOpenID Connect検出：
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. パス追加によるOpenID Connect検出：
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdPのようにパスのないissuerの場合、クライアントはまず
`/.well-known/oauth-authorization-server` を試し、次に
`/.well-known/openid-configuration` ルートで試します。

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

フィクスチャは、テナント1のメタデータを3つのURLのどれでも配信できます。また、ホストのルートには、issuerを指定し
、 `https://auth.example.com`
スコープを提供するおとりも `notes:admin` 配信します。クライアントは最初の `200`で停止し、決して
ルートURLを要求しません。また、 `issuer` が検索対象の
issuerと完全に一致しない文書を拒否します。仕様では、issuerが異なる場合、
「クライアントは <strong>絶対に</strong> そのメタデータを使用してはならない」とされています。MCP Python SDKも同じ
リストを作成し、テストで両者を比較します。次を参照してください：
[トランスクリプト05](transcripts/05-pathful-issuer-discovery.md)。ここでは最初の2つの
URLが `404`.

## リフレッシュトークンを当てにしない

「 [リフレッシュトークンの規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) がクライアントに与えるのは許可であり、保証ではありません。クライアントは "<strong>してもよい</strong> 追加する
`offline_access` を `scope` パラメーターに。ただし、認可サーバーが
に `scopes_supported`記載している場合に限り、また、クライアントは "<strong>絶対に</strong> リフレッシュトークンが発行されると
想定してはならない。ASは裁量を保持する」と定めています。MCPサーバーは "<strong>すべきではない</strong>" 記載する
`offline_access` 保護対象リソースのメタデータに。

テナント1は `offline_access` と `refresh_token` グラントを記載していますが、この
シナリオでは発行を見送ります。 `notes:read` を許可し、を破棄します。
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

クライアントは追加スコープで再試行せず、リフレッシュ
トークンを持っていないのにリフレッシュリクエストを送信することもありません。アクセストークンの有効期限が切れると、最初に要求したのとまったく同じスコープで再認可します。
トランスクリプト06
[を参照してください。](transcripts/06-refresh-token-declined.md).

ラボ全体で、次の2つの関連ルールが適用されます。

- リフレッシュでスコープが広がることはありません。元の許可より多くの権限を求めるリフレッシュリクエストは、
  拒否されます。 `invalid_scope`
  ([RFC 6749セクション6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  リフレッシュトークンを別のリソースに移すことはできず、ローテーションされた各リフレッシュトークンは1回だけ使用できます。より広いスコープが必要な場合は、必ずユーザーに再度要求します。
  。
- EMAアクセストークンにはリフレッシュトークンが付属しません。認可サーバーは
  ID-JAGに対して「リフレッシュトークンを返すべきではない」とされており、アクセストークンの有効期限が切れると、クライアントは新しい
  ID-JAGを取得します。
  ([ID-JAGセクション4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## 3種類のissuerを確認する

「issuer」は別々の3つの検証で登場し、それぞれ異なる攻撃を防ぎます
。

| 検証 | 比較対象 | 照合先 | 規則 | 不一致の場合 |
| --- | --- | --- | --- | --- |
| メタデータのissuer | `issuer` メタデータ文書内の | URLの構築元となったissuer | [RFC 8414セクション3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | メタデータを使用しない |
| 認可レスポンスのissuer | `iss` アプリへのリダイレクトで返される | ユーザーを送った先のissuer | [RFC 9207セクション2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | コードを交換せず、エラーも表示しない |
| アクセストークンのissuer | `iss` トークン内の | MCPサーバー自身の認可サーバー | [RFC 9068セクション4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

2つ目の検証は、悪意のある認可サーバーがアプリをだまして別のサーバーのコードを自分に送信させる
ミックスアップ攻撃を防ぎます。MCPクライアントは "<strong>必ず</strong>
認可コードをいずれかのトークンエンドポイントに送信する前に、RFC 9207セクション2.4の検証を
適用しなければならず」、単純な文字列
比較で照合します。大文字小文字の変換や末尾スラッシュの正規化は行いません。
([認可レスポンスの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` レスポンス内 | クライアントの動作 |
| --- | --- | --- |
| `true` | あり | 記録されたissuerと比較 |
| `true` | なし | レスポンスを拒否 |
| `false` またはなし | あり | 記録されたissuerと比較 |
| `false` またはなし | なし | 続行 |

ラボのテストでは、この表のすべての行をMCP Python SDKの
`validate_authorization_response_iss`検証に適用し、不一致があると
トークンリクエストの前にクライアントが停止することを確認します。
[MCPセキュリティ](../../02-Security/samples/cimd-dcr-auth/README.md) にあるTypeScriptのサンプルでも、同じ
検証を行います。
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
「issuerが一致しない場合は、トークン交換の前に停止しなければならない」。

> [!WARNING]
> トークンのsubjectから発行者を特定することはできません。ID-JAGもアクセストークンも、どちらも
> に関するものです。必ず `00u-alice`を確認し、 `iss`, `aud`も `typ`
> 併せて確認して、設定した発行者だけを信頼してください。

## 認可サーバーごとに一度だけ登録する

すべてのオプションをサポートするクライアントは、 "<strong>すべきです</strong>" 次の順序で登録する
([クライアント登録](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. その認可サーバー向けに事前登録されたクライアント情報。
2. クライアントIDメタデータ文書 (CIMD)認可サーバーが設定している場合に限り、
   `client_id_metadata_document_supported`.
3. 動的クライアント登録 (DCR)。これは非推奨ですが、後方
   互換性のために維持されています。
4. ユーザーに尋ねる。

認証情報は、それを発行した認可サーバーに属します。クライアントは
"<strong>必ず</strong> 認証情報を、それを発行した特定の認可サーバーに関連付けなければならず、
認可サーバーの `issuer` 識別子をキーとして使用します。また、クライアントは
"<strong>絶対に</strong> 別の認可サーバーからのクライアント認証情報を再利用してはなりません」
(同ページの「認可サーバーへのバインド」).

では [トランスクリプト07](transcripts/07-client-registration.md)で、ノートサーバーは
テナント1からテナント2に移ります。3つのデスクトップクライアントは、テナント1が発行した `notes-desktop`,
を保持していますが、どのクライアントもそれをテナント2に送信しません。

- CIMDクライアントはHTTPSのクライアントIDを使用します。これはCIMDをサポートするすべての認可
  サーバーで機能します。登録エンドポイントは呼び出しません。
- を省略したDCRクライアントは拒否されます。OIDCでは `application_type` が
  として扱われ、 `web` ループバックリダイレクトURIをDCR `web` アプリで使用できないためです。DCR
  クライアントは "<strong>必ず</strong> 適切な `application_type`".
- を送信したDCRクライアントは `application_type: "native"` 成功し、新しい
  クライアントIDをテナント2のissuerに紐付けて保存します。

DCRでもサービスIDは作成できません。この
ラボの認可サーバーは、 `authorization_code` および
`refresh_token` グラントを持つパブリッククライアントのみを登録し、CIMD文書が自分自身に
`client_credentials`.

## サーバーが検証できるリクエストメタデータを送信する

トランスクリプト内のすべてのMCPリクエストには、 `Mcp-Method` と `Mcp-Name`
ヘッダーがJSON-RPC本文とともに含まれています。
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
フィクスチャのMCPサーバーはトークンを確認した後、ヘッダーと本文が一致しないリクエストをHTTP
とJSON-RPCエラー `400` で拒否し、 `-32020`ツールを
実行する前に処理を中断します。
クライアントは、セッションにそれらの情報が保存されないため、プロトコルバージョンとクライアント情報も `_meta` すべての
リクエストで送信します。

## ラボを実行する

次の [Pythonソリューション](solution/python/README.md) に従ってセットアップし、その後
からデモを実行します。 `solution/python`:

```powershell
python -W error demo.py
```

デモでは8つのシナリオを実行し、1つのJSONレポートを出力します。コミット済みのHTTP
トランスクリプトには、同じリクエストが通信上でどのように見えるかが示されています。

| トランスクリプト | 確認する内容 |
| --- | --- |
| [01 ユーザー委任](transcripts/01-user-delegation.md) | PKCE、 `resource`, `iss` リダイレクトでの `notes:read notes:write` |
| [02 クライアント認証情報](transcripts/02-client-credentials.md) | クライアントアサーション、 `sub` が次と等しい `client_id`, `403 user_delegation_required` |
| [03 エンタープライズ管理の認可](transcripts/03-enterprise-managed-authorization.md) | トークン交換 `audience`、JWTベアラーグラント、MCPサーバーによるID-JAGの拒否 |
| [04 拡張機能が通知されない](transcripts/04-extension-not-advertised.md) | IdPリクエストなし。認可コードフローにフォールバック |
| [05 パスを含むissuerの検出](transcripts/05-pathful-issuer-discovery.md) | 2つの `404` 応答の後、3つ目のURLでメタデータを取得 |
| [06 更新トークンの拒否](transcripts/06-refresh-token-declined.md) | `offline_access` 要求され、 `notes:read` 許可され、再認可 |
| [07 クライアント登録](transcripts/07-client-registration.md) | CIMD、拒否されたDCRリクエスト、その後の `application_type` `native` |

### 期待される出力

レポートはここでは要約しています。一部のキーを省略し、表示する各値はすべて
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

## 動作の検証

から `solution/python`を実行します。

```powershell
python -W error -m pytest -q
```

33件のテストがすべて成功することを確認します。各テストの最後に監査を実行し、リクエスト
ログを読み取り、発行または受け入れられた各トークンを検証して、
設定から得た制限と照合します。各MCPサーバーが定義するスコープ、各
サービスの許可範囲、および各グループのIdPポリシーです。リフレッシュも
その元となった許可に照らして検証します。したがって、どのテストも、あるフローがひそかにアクセス範囲を
拡大したまま成功することはなく、メタテストによって監査が各種の拡大を検出することも証明されます。

| 基準 | テスト |
| --- | --- |
| ID-JAG交換図の発行者とオーディエンスが実際のトークンと一致する | `test_c1_id_jag_exchange_issuers_and_audiences` |
| クライアントクレデンシャルの契約図の発行者とオーディエンスが実際のトークンと一致する | `test_c1_client_credentials_contract_issuers_and_audiences` |
| サービスIDとユーザー委任の表がフィクスチャと一致する | `test_c2_service_identity_versus_user_delegation_table` |
| ソケットを無効にしたローカルメタデータのみ | `test_c3_all_metadata_comes_from_local_fixtures` |
| パスを含むissuer：SEP-2351の順序で挿入してから追加 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| 認可サーバーが更新トークンを拒否し、クライアントが同じスコープで再認可する | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCEを使ったユーザー委任と `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| 3つの異なるオーディエンスがあり、MCPサーバーはID-JAGを決して受け入れない | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 誤ったオーディエンスを持つトークンは拒否される | `test_wrong_audience_token_rejected` |
| EMAが広告されていない場合のフォールバック | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| クライアントクレデンシャルはサポートされない | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` 不一致はトークンリクエストの前に拒否される | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| 3つの発行者チェックはそれぞれ異なる | `test_three_issuer_checks_are_distinct` |
| リフレッシュによってスコープが拡大することはない | `test_refresh_never_broadens_scope` |
| EMAは更新トークンではなく、新しいID-JAGで更新する | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| 認可サーバーは不正なID-JAGを拒否する：誤った `aud`, `resource`, `client_id`, `typ`、または署名鍵、期限切れ、subjectなし、あるいはID-JAGの範囲を超えるスコープ | `test_as_rejects_id_jag_claim_violations` |
| IdPはトークン交換時にグループポリシーとオーディエンスルールを適用する | `test_idp_enforces_policy_on_token_exchange` |
| クライアントクレデンシャルは各サービスの許可範囲内にとどまる | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| 両方のトークンエンドポイントは、複数のクライアント認証方式をHTTP 400で拒否する `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` と `Mcp-Name` は本文と一致しなければならない | `test_mcp_request_headers_must_match_body` |
| 発行者をキーとするクレデンシャル | `test_credentials_keyed_by_issuer_after_server_moves` |
| 登録順序、CIMD、DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDKプロバイダーはフィクスチャを使って動作する | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| 監査は範囲の拡大を検出する | `test_audit_detects_each_kind_of_broadening` |
| トランスクリプトとこのREADMEはフィクスチャと一致する | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

この [TypeScript版](solution/typescript/README.md) は
同じ監査を使ってテストを実行します。 `solution/typescript`から実行します `npm ci`, `npm run build`、および
`npm test`。3つのオーディエンス、誤ったオーディエンスの拒否、
フォールバックと正常な失敗、RFC 9207の `iss` 不一致、拒否された
更新トークン、パスを含むディスカバリー、発行者をキーとするクレデンシャルを対象とします。

## 実際のテナントで試す

実際のIDプロバイダーを使ってこのラボを再現するには、まず公開されている
メタデータを確認してください。 `authorization_grant_profiles_supported` がMCP
認可サーバーにあり、 `identity_chaining_requested_token_types_supported`
がIdPにあるかを確認します。どちらかがなければ、そのプロバイダーはEMAをサポートしていないため、
クライアントはトランスクリプト04と同様にフォールバックしてください。その後、デコードしたトークンを
の表と [ラボ内のすべてのトークン](#every-token-in-the-lab).

> [!NOTE]
> このラボはMicrosoft Entra ID、Okta、またはその他の
> ホスト型IdPに対して実行していません。特定のプロバイダーがID-JAGを発行するか、またどのクレームを含めるかは、ここでは
> <strong>未検証</strong> です。 [Entra IDのレッスン](../mcp-security-entra/README.md)
> では、実際のテナントを使ったユーザー委任の設定例を示しています。

## このラボで検証していないこと

これらはテストで実行していない項目であり、各項目には <strong>未検証</strong>:

- Microsoft Entra IDやOktaなど、実際のIDプロバイダーの動作。
- 実際のネットワーク通信とTLS。すべてのリクエストはプロセス内の関数呼び出しです。
- TypeScript版では再現していないPythonラボの一部。たとえば、
  SDKプロバイダーのテスト、CIMDおよびDCRによる登録です。READMEに記載しています。
- このREADMEのMarkdown lintとMermaidのレンダリング。
- MCPサーバーの完全な適合性。フィクスチャのサーバーが応答するのは `tools/call` だけです。
  そのcapabilitiesオブジェクトは、 `server/discover` の結果に含まれるものですが、
  メソッドは提供して `server/discover` いません。
- トークン交換のsubjectとしてのSAMLアサーションまたはIdP更新トークン。
- 本番環境の鍵管理。フィクスチャでは起動時に使い捨ての鍵を生成します。

## 他のレッスンとの関係

- [MCPセキュリティ](../../02-Security/README.md) ではMCP向けOAuthを紹介し、
  TypeScriptによるCIMDおよびDCRのサンプルがあります。
- [Entra ID](../mcp-security-entra/README.md) ではユーザー委任向けの汎用Entraアクセストークンを
  発行します。ID-JAG交換は示していません。
- [OAuth 2.0デモ](../mcp-oauth2-demo/README.md) ではSpring認可
  サーバーを `client_credentials`使って実行します。クライアントクレデンシャル拡張の契約（クライアントアサーションのオーディエンスなど）が定められる前のものです。
  など、クライアントアサーションのオーディエンスといった契約

## ソースの出典

以下の公開ページに基づき、2026-12-03に確認しました。2つの認可
拡張はいずれも <strong>安定版</strong> として
[拡張機能の概要](https://modelcontextprotocol.io/extensions/overview).

### 規範的な情報源

| トピック | 出典 | ステータス |
| --- | --- | --- |
| EMA：トークン交換 `audience` および `resource` (MUST)、アクセストークンのオーディエンス (MUST)、次を介したディスカバリー `authorization_grant_profiles_supported` | [EMAの概要](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA仕様 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) セクション4、5.1、6 | SEP-990、安定版 |
| ID-JAG形式、 `typ` `oauth-id-jag+jwt`、更新トークンなし (SHOULD NOT)、IdPメタデータ | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) セクション4.4.1、4.4.3、7 | IETFインターネットドラフト |
| クライアントクレデンシャル：アサーション `iss`, `sub`、および `aud` (発行者のみ)、クライアント機能は `_meta`、サーバーによる広告は任意 | [OAuthクライアントクレデンシャル](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [仕様 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046、安定版 |
| 拡張機能はオプトイン方式。未対応の場合はフォールバックするか拒否する | [拡張機能の概要](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | 現行 |
| パスを含むissuerのディスカバリー順序 (MUST)、メタデータのissuerが完全一致すること (MUST) | [認可サーバーのディスカバリー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351、2026-07-28 |
| `offline_access` (MAY)、更新トークンを前提としない (MUST NOT)、リソースメタデータには含めない (SHOULD NOT) | [更新トークン](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207、2026-07-28 |
| ステップアップではスコープの和集合を要求する | [ステップアップ認可フロー](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350、2026-07-28 |
| 認可レスポンス `iss` の検証 (MUST)、正規化しない (MUST NOT) | [認可レスポンスの検証](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| 登録順序 (SHOULD), `application_type` (MUST)、発行者をキーとするクレデンシャル (MUST) | [クライアント登録](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28；DCRは非推奨 |
| リフレッシュによってスコープを拡大できない | [RFC 6749セクション6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| メタデータURLとissuerの一致 | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) セクション3.1および3.3 | RFC |
| アクセストークン `typ` `at+jwt` および `iss` および `aud` チェック | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) セクション4 | RFC |
| トークン交換、JWTベアラーグラントとクライアントアサーション、PKCE、リソースインジケーター、保護されたリソースのメタデータ | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### 仕様ではなくラボでの慣行

- この `user_delegation_required` エラーと、サービス用トークンでユーザーツールを
  呼び出せないというルールは、このラボのサーバーポリシーです。
- IdPのグループポリシー、サービスごとのスコープ許可、および
  認可サーバーが `offline_access` を破棄する選択は、フィクスチャの設定です。
- 更新トークンが拒否された後、同じスコープで再認可することは安全な
  慣行であり、上記のMUST NOTから導かれます。仕様は、クライアントが次に何をするかを
  規定していません。
- ユーザーsubjectと一致するクライアントIDを拒否すること、再利用された
  アサーションを拒否すること、アサーションの有効期間を300秒に制限することは、いずれもセキュリティ強化の
  選択です。
- `X-Fixture-User` はブラウザーセッションの代わりです。実際の認可サーバーでは
  Cookieとサインインページを使います。

戻る： [応用トピック](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->