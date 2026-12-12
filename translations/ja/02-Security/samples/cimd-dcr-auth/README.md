# CIMD認可サンプル

このレッスンの対象は [MCP仕様 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**任意の上級ラボ。所要時間の目安:** 60～120分（セットアップ、
ダウンロード、プロバイダーの設定、クラウドのプロビジョニングを除く）。まず
[セキュリティのレッスン](../../README.md), [シンプルな認証](../../../03-GettingStarted/11-simple-auth/README.md),
と [OAuthのレッスン](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) を完了してください。
このラボには、互換性のある外部認可プロバイダーとパブリックな
HTTPSエンドポイントが必要です。ローカルテストには必要ありません。
「 [上級編の用語](../../README.md#terms-for-the-advanced-references)
」では、JWT、PKCE、および関連する認可の概念を定義します。

このTypeScriptサンプルでは、保護されたMCPサーバーにアクセスする前にOAuthクライアントがIDを取得する
2つの方法を比較します。

- **クライアントIDメタデータドキュメント (CIMD)** では、安定したHTTPS URLを
  `client_id`として使用します。これは、クライアントと認可サーバーの間に事前の関係がない場合に推奨される方式です。
  事前の関係がないサーバーに適しています。
- **動的クライアント登録 (DCR)** では、認可サーバーに
  実行時に不透明なクライアントIDを発行するよう要求します。MCPでは `2026-07-28` DCRを後方互換性のためだけに
  維持しています。

このサンプルでは、安定版MCP TypeScript SDK v2とステートレスな
MCP `2026-07-28` リクエストモデルを使用します。Auth0などの外部OAuth 2.1/OpenID
Connect認可サーバーを想定しています。MCPサーバーはリソースサーバーであり、アクセストークンを検証しますが、ユーザーの認証やトークンの発行は
行いません。
。

**対象:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScriptサーバー/クライアント/コア **2.4.0**, Nodeアダプター **2.1.2**, およびExpress
アダプター **2.0.2**. サーバーはレガシートラフィックを拒否します。テストクライアントでは
自動的なレガシーフォールバックを有効にせず、リビジョンを固定します。
[認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
と [セキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## 学習目標

このサンプルを完了すると、次のことができるようになります。

- 新しいMCPクライアントでDCRよりCIMDが推奨される理由を説明する。
- パブリックなネイティブクライアント用の有効なCIMDドキュメントを公開する。
- OAuthディスカバリーとJWT検証のためにMCPリソースサーバーを設定する。
- 同じMCPサーバーと認可サーバーでCIMDとDCRを試す。
- MCPツール内でOAuthスコープを強制する。
- クライアント、リソースサーバー、
  認可サーバーそれぞれの責務を見分ける。

## アーキテクチャ

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

認可サーバーが登録方式を選択し、検証します。
MCPサーバーが認識するのは、検証済みの結果である `client_id` クレームのみです。パスを含むHTTPS URL
はCIMD識別子の形式ですが、プロバイダーがメタデータドキュメントを検証した証明にはなりません。
不透明なIDだけではDCRの証明になりません。不透明なIDは事前登録済みクライアントも使用できるためです。任意の
設定は、プロバイダー固有のデモ用ヒントを
`DCR_CLIENT_ID_PREFIX` 提供します。

## 登録の優先順位

すべての方式に対応するMCPクライアントは、次の順序で使用してください。

1. 事前登録済みのクライアント情報がすでにある場合は、それを使用する。
2. 認可サーバーが
   `client_id_metadata_document_supported: true`.
3. を通知している場合は、CIMDを使用する。
   `registration_endpoint`.
4. サーバーが通知している場合に限り、フォールバックとしてDCRを使用する。
   前述のいずれも利用できない場合は、事前登録済みクライアント情報の入力をユーザーに求める。

## プロジェクトの構成

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## 前提条件

- Node.js **26.14.0 LTS** 以降。スクリプトでは `--env-file` と `--import`.
- OAuth 2.1/OpenID Connect認可サーバーが必要です。以下に対応している必要があります。
  - S256 PKCEを使用する認可コードフロー。
  - OAuth Protected Resource MetadataとResource Indicators。
  - JWTアクセストークンとJWKSエンドポイント。
  - CIMD、および従来のフォールバックを比較する場合はDCR。
- MCP Inspector **2.18.0** または、明示的に最新のMCPに対応する他の `2026-07-28` クライアント。
- CIMDドキュメント用のパブリックHTTPS URL。開発用トンネルは
  ラボには適していますが、本番環境では安定したドメインを使用してください。

## インストールとテスト

リポジトリのルートからサンプルディレクトリに移動します。

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShellでは `cd 02-Security\samples\cimd-dcr-auth` を使用してください。次に、以下を実行します。

```bash
npm ci
npm run build
npm test
```

テストでは、一時的なローカル署名キー、ループバックのテスト発行者、および
と同じHTTPアプリケーションとJWT検証機能を使用します。 `npm start`認可サーバーのアカウントは
不要です。正常に実行されると、失敗したテストがない状態で終了します。
テストの対象は次のとおりです。

- CIMDドキュメントの形式とURLの制約。
- URLと不透明なクライアントIDの正確な分類。
- DCRリクエストとレスポンスの処理。
- 安全でない非ループバックDCRエンドポイントの拒否。
- JWTの署名、発行者、オーディエンス、有効期限、クライアントID、スコープの検証。
- ハンドシェイクやセッションヘッダーを使わない、実際のHTTP経由でのディスカバリーと両ツールの実行。
- `resultType`、プライベートキャッシュのヒント、必須HTTPヘッダー、および `-32022` エラー。
- ホスト/Originチェック、Bearerの解析、トークンの拒否、およびHTTP `403` スコープの追加要求。
- RFC 8707の `resource` と発行者をキーとする
  認証情報を使用した、公式SDKクライアントによるS256認可コード交換。フィクスチャではユーザーの同意をシミュレートします。
  対話型ブラウザーや実際のプロバイダーへのサインインをテストするものではありません。
- 認可コード交換前のRFC 9207チェック。以下が含まれます。存在する `iss` の
  通知がない場合と、サポートが通知されているのに `iss` がない場合。
- 別の認可サーバーを選択した後の新規登録。

フィクスチャはパブリックなCIMD URLを取得せず、本番用の認可サーバーも
実装しません。パブリックHTTPSでのドキュメントのホスティング、およびプロバイダーの同意設定、
CIMD検証、リフレッシュトークンのポリシー、ダッシュボードの設定は、
引き続き手動で確認する必要があります。

### Inspectorとの統合

を `INSPECTOR_CLI` インストール済み、またはソースからビルドしたInspector
2.18.0 CLIエントリポイントの絶対パスに設定し、次を実行します。

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

これにより、分離されたループバックサービスが起動し、実際のInspectorを
`--transport http --protocol-era modern --connect-timeout 15000`で実行して
ツールを一覧表示し、検証済みのテストJWTで両方のツールを呼び出してから、すべてを終了します。
保存済みのOAuth状態は使用しません。

## 認可サーバーを設定する

コントロールの正確な名称はプロバイダーによって異なります。次の機能を設定してください。

1. MCPのURLと完全に一致する識別子を持つAPIまたはリソースサーバーを作成します。
   を含め、 `/mcp`などとします。 `http://127.0.0.1:3001/mcp`.
2. RS256アクセストークンを使用し、 `client_id` または `azp` クレームを含めます。
3. 権限またはスコープを `tool:greet` 追加します。
4. パブリックなネイティブクライアント向けに、S256 PKCEを使用する認可コードフローを有効にします。
5. クライアントIDメタデータドキュメントを有効にします。
6. 比較用に限り、動的クライアント登録を有効にします。
7. 認可サーバーのメタデータで、以下が通知されていることを確認します。
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` DCRが有効な場合
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` レスポンスに
     RFC 9207が含まれる場合 `iss`

### Auth0の例

Auth0では、Client ID Metadata Document Registration、OIDC Dynamic Application Registration、およびResource Parameterの互換性を有効にします。
識別子が正確なMCP URLであるAPIを作成し、
権限を追加します。 `tool:greet` その権限をテストユーザーとサードパーティクライアントに許可します。
。

プロバイダーのダッシュボードや機能の提供状況は、時間とともに変わります。ラボ以外でこれらの設定を使用する前に、
プロバイダーのドキュメントを確認してください。

## サンプルを設定する

例から `.env` を作成します。

```powershell
Copy-Item .env.example .env
```

bash互換シェルの場合：

```bash
cp .env.example .env
```

次の値を設定します。

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

重要な詳細：

- `AUTHORIZATION_SERVER_ISSUER` は、 `issuer` で検出された
  認可サーバーメタデータと、末尾のスラッシュも含めて完全に一致させる必要があります。
- `MCP_SERVER_URL` はアクセストークンのオーディエンスと一致させる必要があります。
- `CLIENT_METADATA_URL` はHTTPSを使用し、ルート以外のパスを含み、
  メタデータルートを提供するパブリックURLである必要があります。クエリ文字列とフラグメントは拒否されるため、ルートと
  は `client_id` 同一のままです。
- `OAUTH_REDIRECT_URIS` はカンマ区切りの許可リストです。デフォルトはMCP
  Inspectorのループバックコールバックです。
- `DCR_CLIENT_ID_PREFIX` は任意で、プロバイダー固有です。
  信頼できるDCRプレフィックスがプロバイダーにない場合は空のままにします。

## CIMDドキュメントを公開する

パブリックHTTPSオリジンから `127.0.0.1:3001`.
への転送を行うトンネルを起動します。 `CLIENT_METADATA_URL` をそのオリジンに `/client-metadata.json`を加えた値に設定し、次を実行します。

```bash
npm run build
npm start
```

両方のディスカバリードキュメントを確認します。

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

ヘルスエンドポイントは `{"status":"ok"}`を返し、メタデータエンドポイントは
JSONを返します。クライアントメタデータ内の `client_id` と、保護されたリソースメタデータ内のリソース識別子が、設定したURLと一致することを確認します。
。

パブリックHTTPSメタデータURLから返される `client_id` は、そのURLとバイト単位で
完全に一致していなければなりません。トークンを発行する前に、認可サーバーがドキュメントと
そのリダイレクトURIを検証する必要があります。

> [!NOTE]
> このサンプルではラボを簡潔にするため、クライアントドキュメントとMCPリソースサーバーを1つのプロセスでホストします。
> 本番環境では、MCPクライアントがリソースサーバーとは独立してCIMDドキュメントを所有し、ホストします。
> 。

## CIMDとDCRを比較する

MCP Inspectorを起動します。

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Streamable HTTPを使用し、 `http://127.0.0.1:3001/mcp`.
に接続します。Inspector 2.18.0では <strong>最新の</strong> プロトコルモードを使用し、自動の
レガシーフォールバックは選択しないでください。レジストリで2.18.0が公開されていない場合は、古いInspectorに置き換えずに、
[公式リリースのソース](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
を使用してください。

### CIMD (推奨)

1. パブリックな `CLIENT_METADATA_URL` をOAuth Client IDとして入力します。
2. をリクエストし、 `tool:greet` プロバイダーが必要とするIDスコープも追加します。
3. サインインと同意を完了します。
4. を呼び出します。 `registration-info`は `mechanism: "cimd"`.
5. と報告します。 `greet` を `{"name":"Ada"}`とともに呼び出します。 `tool:greet`の場合、テキスト結果は
   `Hello, Ada.` そのスコープがない場合、サーバーはリクエストに対して追加スコープを要求します。

### DCR (互換性のためのフォールバック)

1. Inspectorに保存されたOAuth状態を消去します。
2. OAuth Client IDは空欄にし、Inspectorが通知済みの
   `registration_endpoint`.
3. を使用できるようにします。
4. サインインと同意を完了します。 `registration-info`.
5. を呼び出します。 `DCR_CLIENT_ID_PREFIX` がプロバイダーの生成したIDと一致する場合、ツールは
   と報告します。 `mechanism: "dcr"`そうでない場合は、正しく
   `opaque-client-id`.

と報告します。

```bash
npm run build
npm run register:dcr
```

登録リクエストを直接実演することもできます。
ヘルパーは返されたクライアントIDを表示しますが、クライアントシークレットは決して表示しません。

## 返されたシークレットは機密情報として扱い、適切なシークレットストアに保存してください。

- **トラブルシューティング:** 環境変数がない `.env` を `.env.example` と照合してサーバーを再起動してください。サポートを求める際、トークンやシークレットを共有しないでください。
  。
- **発行者またはオーディエンスの不一致:** 設定した発行者がプロバイダーメタデータと完全に一致するか、
  末尾のスラッシュも含めて確認してください。トークンのオーディエンスは
  と `MCP_SERVER_URL`も含めて一致する必要があります。 `/mcp`.
- **スコープ不足:** をプロバイダーに要求し、 `tool:greet` を取得してから、
  を呼び出す前に新しいトークンを取得してください。 `greet`.
- **CIMDが取得されない:** パブリックHTTPSメタデータURLが
  プロバイダーから到達可能であり、プロバイダーが返す値と完全に一致することを確認してください。 `client_id`.
  。
- **Inspectorパッケージが利用できない:** 上記にリンクされた公式ソースリリースを使用してください。
  ローカルテストスイートにInspectorは必要ありません。

完了したら、Ctrl+Cでサーバーを停止し、開発用トンネルも停止してください。

## ツール

| ツール | 必須スコープ | 目的 |
| --- | --- | --- |
| `registration-info` | 検証済みクライアント | クライアントIDの種類を報告する |
| `greet` | `tool:greet` | ツールごとの認可を実演する |

## セキュリティに関する注意

- 認可サーバーのJWKSエンドポイントを使ってJWT署名を検証します。
- 発行者とオーディエンスが完全に一致することを必須とします。
- 有効期限とクライアントIDのクレームを必須とします。
- 別のリソース向けに発行されたトークンは決して受け入れないでください。
- MCPトークンを下流APIに渡さないでください。
- DCRの認証情報は、それを作成した発行者に紐付けてください。
- トークンと登録情報は発行者をキーに管理し、認可サーバーを変更する場合は再登録してください。
  。コードを交換する前に、存在する場合は、リダイレクト前に記録した発行者と
  `iss` が完全に一致することを確認してください。通知されていなかった場合も同様です。
  がない場合は拒否します。 `iss` メタデータでサポートが通知されている場合。
- CIMD のリダイレクト URI を完全一致で検証する。
- 認可サーバーが CIMD URL を取得する際に SSRF 対策を適用する。
- OAuth の解決済みアドレスとリダイレクトのポリシーを適用し/CIMD の取得には上限を設け、
  レスポンスサイズ、/タイムアウト、制限付きのネットワーク送信を設定する。このローカルラボで確認するのは、
  設定されたエンドポイントのスキームと発行者の識別情報であり、任意の公開メタデータに対する汎用的な SSRF
  ポリシーではない。
- ループバック以外の認可およびメタデータのエンドポイントには HTTPS を使用する
  （開発環境を除く）。
- プロバイダーが信頼できる識別子の規則を明記していない限り、不透明なクライアント ID から DCR を
  推測しない。

## 現在のワイヤ動作

各リクエストには、予約済みのプロトコルバージョン、クライアント情報、機能が含まれ、
に `_meta`。HTTP ではさらに `MCP-Protocol-Version`, `Mcp-Method`,
および `Mcp-Name` の `tools/call`が必要です。SDK はこれらのフィールドを提供し、検証します。
を使用し、 `server/discover`ではなく `initialize`を返します。GET と DELETE は `405`.
サーバーは `Host` と、存在する場合は `Origin`を検証し、各 JWT を確認したうえで、
必要に応じて呼び出し前に `greet` に対し `403 insufficient_scope` でチャレンジします。
`registration-info` 検証済みトークンに `tool:greet`.

がなくても引き続き動作します。SDK は `resultType: "complete"` を出力し、キャッシュ可能な discovery/一覧の
結果を `ttlMs: 0`, `cacheScope: "private"`に設定します。このサンプルが公開するのはツール
のみです。リソース、プロンプト、サブスクリプション、MRTR インタラクションは実装されていません。
MRTR の明示的な状態ハンドル、ファイルシステムの分離、リクエストごとのログ記録に関する
ガイダンスは、 [モジュールのチェックリストを参照してください。](../../README.md#secure-the-current-request-model).

### レガシーに関する注記

[Roots、Sampling、Logging、DCR は非推奨ですが、削除されたわけではありません](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
オプションの DCR ヘルパーは登録方式を比較するものであり、
レガシー MCP プロトコルでのサービスを有効にするものではありません。新規クライアントには CIMD または事前登録を推奨します。

## 参考資料

- [MCP 認可仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP クライアント登録](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP セキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 認可ガイド](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth 動的クライアント登録 (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document ドラフト](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## 謝辞

左右に並べて教えるアプローチは、以下に着想を得ています。
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)。この
サンプルは、公式の MCP TypeScript SDK v2 を使用して本カリキュラム向けに構築した、プロバイダーに依存しない独自の実装です。
。

## 学んだこと

ローカルサーバーはリクエストごとにトークンを検証し、 `tool:greet`
を `greet`に要求します。CIMD と DCR はクライアントを識別または登録する方法であり、いずれも
リソースサーバーによるトークン検証や認可に代わるものではありません。

## 次のステップへ

**前へ:** [セキュリティのレッスン](../../README.md) と
[OAuth のレッスン](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**次へ:** [Microsoft Entra のセキュリティ](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->