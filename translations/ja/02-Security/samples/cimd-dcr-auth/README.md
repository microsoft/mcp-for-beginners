# CIMD認可サンプル

このレッスンの対象は [MCP仕様 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**任意の上級ラボ。所要時間の目安:** 60～120分（セットアップを除く）
、ダウンロード、プロバイダーの設定、クラウドのプロビジョニング。まず
[セキュリティのレッスン](../../README.md), [シンプル認証](../../../03-GettingStarted/11-simple-auth/README.md),
と [OAuthのレッスン](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) を完了してください。
このラボには、互換性のある外部認可プロバイダーと公開
HTTPSエンドポイントが必要です。ローカルテストでは必要ありません。
「 [上級者向け用語](../../README.md#terms-for-the-advanced-references)
」では、JWT、PKCE、および関連する認可の概念を定義します。

このTypeScriptサンプルでは、保護されたMCPサーバーにアクセスする前に、OAuthクライアントがIDを取得する
2つの方法を比較します。

- **クライアントIDメタデータドキュメント (CIMD)** では、安定したHTTPS URLを
  `client_id`として使用します。これは、クライアントと、既存の関係がない
  サーバーの両方に推奨される方式です。
- **動的クライアント登録 (DCR)** では、認可サーバーに
  実行時に不透明なクライアントIDを発行するよう求めます。MCP `2026-07-28` ではDCRを後方
  互換性のためだけに維持しています。

このサンプルでは、安定版MCP TypeScript SDK v2とステートレスな
MCP `2026-07-28` リクエストモデルを使用します。Auth0などの外部OAuth 2.1/OpenID
Connect認可サーバー向けに設計されています。MCPサーバーはリソース
サーバーです。アクセストークンを検証しますが、ユーザーの認証やトークンの発行は行いません。
。

**対象バージョン:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScriptサーバー/クライアント/コア **2.4.0**, Nodeアダプター **2.1.2**, およびExpress
アダプター **2.0.2**. サーバーはレガシートラフィックを拒否します。テストクライアントは
自動的なレガシーフォールバックを有効にせず、リビジョンを固定します。
[認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
と [セキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## 学習目標

このサンプルを完了すると、次のことができるようになります。

- 新しいMCPクライアントでDCRよりCIMDが推奨される理由を説明する。
- 公開ネイティブクライアント向けの有効なCIMDドキュメントを公開する。
- OAuthディスカバリーとJWT検証のためにMCPリソースサーバーを設定する。
- 同じMCPサーバーと認可サーバーでCIMDとDCRを試す。
- MCPツール内でOAuthスコープを強制する。
- クライアント、リソースサーバー、認可サーバーそれぞれの責任を
  特定する。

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

登録方式の選択と検証は認可サーバーが行います。
MCPサーバーが参照するのは、検証済みの結果として得られる `client_id` クレームだけです。パスを含むHTTPS URLは
CIMD識別子の形式ですが、プロバイダーがメタデータドキュメントを検証した証明にはなりません。不透明なIDだけではDCRの証明には不十分です。
事前登録されたクライアントも不透明なIDを使えるためです。オプションの
設定を使うと、プロバイダー固有のデモ用ヒントを
`DCR_CLIENT_ID_PREFIX` 指定できます。

## 登録方式の優先順位

すべての方式に対応するMCPクライアントは、次の順序で使用してください。

1. 事前登録済みのクライアント情報がすでに利用可能な場合は、それを使用します。
2. 認可サーバーが
   `client_id_metadata_document_supported: true`.
3. を通知している場合はCIMDを使用します。
   `registration_endpoint`.
4. サーバーが通知している場合に限り、フォールバックとしてDCRを使用します。
   利用可能な方式がない場合は、ユーザーに事前登録済みのクライアント情報を求めます。

## プロジェクト構成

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

- Node.js **26.14.0 LTS** 以降。このスクリプトでは `--env-file` と `--import`.
- OAuth 2.1/OpenID Connect認可サーバーが必要です。次に対応していることを確認してください。
  - S256 PKCEを使用する認可コードフロー。
  - OAuth Protected Resource MetadataとResource Indicators。
  - JWTアクセストークンとJWKSエンドポイント。
  - CIMD。レガシーフォールバックを比較する場合はDCRも必要です。
- MCP Inspector **2.18.0** または、明示的にモダンな別のMCP `2026-07-28` クライアント。
- CIMDドキュメント用の公開HTTPS URL。開発トンネルは
  ラボには適していますが、本番環境では安定したドメインを使用してください。

## インストールとテスト

リポジトリのルートから、サンプルディレクトリに移動します。

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShellでは、代わりに `cd 02-Security\samples\cimd-dcr-auth` を使用します。次に実行します。

```bash
npm ci
npm run build
npm test
```

テストでは、一時的なローカル署名鍵、ループバックテスト発行者、および
と同じHTTPアプリケーションとJWT検証器を使用します。 `npm start`。認可サーバーのアカウントは
必要ありません。テストがすべて成功すると、失敗したテストなしで終了します。
テスト内容：

- CIMDドキュメントの形式とURLの制約。
- URL形式と不透明なクライアントIDの適切な分類。
- DCRリクエストとレスポンスの処理。
- 安全でない非ループバックDCRエンドポイントの拒否。
- JWT署名、発行者、オーディエンス、有効期限、クライアントID、スコープの検証。
- 実際のHTTPを介したディスカバリーと両方のツール。ハンドシェイクやセッションヘッダーは不要。
- `resultType`、プライベートキャッシュヒント、必須HTTPヘッダー、および `-32022` エラー。
- ホストと/Originのチェック、Bearerの解析、トークンの拒否、HTTP `403` スコープのステップアップ。
- RFC 8707の `resource` および発行者をキーとする
  認証情報を使った、S256認可コード交換。公式SDKクライアントを使用します。このフィクスチャはユーザーの同意をシミュレートします。
  対話型ブラウザーや実際のプロバイダーへのサインインテストではありません。
- コード交換前のRFC 9207チェック。次を含みます。 `iss` が
  通知されていない状態での `iss` および、サポートが通知されている場合にそれがない状態。
- 別の認可サーバーを選択した後の新規登録。

このフィクスチャは公開CIMD URLを取得せず、本番用認可サーバーも実装しません。
公開HTTPSドキュメントのホスティング、およびプロバイダーの同意設定、
CIMDの検証、リフレッシュトークンポリシー、ダッシュボード設定については、
引き続き手動で確認する必要があります。

### Inspectorとの統合

を `INSPECTOR_CLI` インストール済みまたはソースからビルドしたInspector
2.18.0 CLIエントリーポイントの絶対パスに設定し、次を実行します。

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

これにより、分離されたループバックサービスが起動し、実際のInspectorが
`--transport http --protocol-era modern --connect-timeout 15000`で実行され、
ツールが一覧表示されます。検証済みのテストJWTで両方のツールを呼び出し、すべてを終了します。
保存済みのOAuth状態は使用しません。

## 認可サーバーの設定

コントロールの名称はプロバイダーによって異なります。次の機能を設定してください。

1. 識別子がMCPのURLと完全に一致するAPIまたはリソースサーバーを作成します。
   以下を含め、 `/mcp`例： `http://127.0.0.1:3001/mcp`.
2. RS256アクセストークンを使用し、 `client_id` または `azp` クレームを含めます。
3. 権限またはスコープ `tool:greet` を追加します。
4. パブリックネイティブクライアント向けに、S256 PKCEを使用する認可コードフローを有効にします。
5. Client ID Metadata Documentsを有効にします。
6. 比較用としてのみ、Dynamic Client Registrationを有効にします。
7. 認可サーバーのメタデータで、次が通知されることを確認します。
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` DCRが有効な場合
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` レスポンスにRFC 9207が
     含まれる場合 `iss`

### Auth0の例

Auth0では、Client ID Metadata Document Registration、OIDC Dynamic
Application Registration、およびResource Parameter互換性を有効にします。
識別子が正確なMCP URLであるAPIを作成し、 `tool:greet` 権限を追加します。
テストユーザーとサードパーティークライアントに、その権限の要求を許可します。

プロバイダーのダッシュボードや機能の提供状況は、時間とともに変わります。
このラボ以外でこれらの設定を使用する前に、プロバイダーのドキュメントを確認してください。

## サンプルの設定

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

- `AUTHORIZATION_SERVER_ISSUER` は `issuer` 検出された
  認可サーバーメタデータ内の値と、末尾のスラッシュも含めて完全に一致させる必要があります。
- `MCP_SERVER_URL` はアクセストークンのオーディエンスと一致させる必要があります。
- `CLIENT_METADATA_URL` はHTTPSを使用し、ルート以外のパスを含み、
  メタデータルートを提供する公開URLである必要があります。クエリ文字列とフラグメントは拒否されるため、ルートと
  は同一のままになります。 `client_id` 。
- `OAUTH_REDIRECT_URIS` はカンマ区切りの許可リストです。デフォルトはMCP
  Inspectorのループバックコールバックです。
- `DCR_CLIENT_ID_PREFIX` はオプションで、プロバイダー固有です。
  プロバイダーに信頼できるDCRプレフィックスがない場合は、空のままにします。

## CIMDドキュメントの公開

公開HTTPSオリジンから `127.0.0.1:3001`.
へのトンネルを起動します。 `CLIENT_METADATA_URL` をそのオリジンに `/client-metadata.json`を加えた値に設定し、次を実行します。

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
JSONを返します。クライアントメタデータの `client_id` と、Protected Resource Metadataのリソース識別子
が、設定したURLと一致することを確認します。

公開HTTPSメタデータURLから返される `client_id` は、そのURLとバイト単位で
完全に一致する必要があります。トークンを発行する前に、認可サーバーがドキュメントと
リダイレクトURIを検証する必要があります。

> [!NOTE]
> このサンプルではラボを簡潔にするため、クライアントドキュメントとMCPリソースサーバーを1つのプロセスでホストします。
> 本番環境では、MCPクライアントがリソースサーバーとは独立してCIMD
> ドキュメントを所有し、ホストします。

## CIMDとDCRの比較

MCP Inspectorを起動します。

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Streamable HTTPを使用して、次に接続します。 `http://127.0.0.1:3001/mcp`.
Inspector 2.18.0を使用し、 <strong>モダンな</strong> プロトコルモードにします。自動の
レガシーフォールバックは選択しないでください。レジストリに2.18.0が公開されていない場合は、
[公式リリースソース](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
を使用し、古いInspectorで代用しないでください。

### CIMD (（推奨）)

1. 公開されている `CLIENT_METADATA_URL` をOAuth Client IDとして入力します。
2. 次を要求します。 `tool:greet` および、プロバイダーが必要とするIDスコープ。
3. サインインと同意を完了します。
4. を呼び出します。 `registration-info`次を報告します。 `mechanism: "cimd"`.
5. を `greet` で呼び出します。 `{"name":"Ada"}`を指定すると `tool:greet`、そのテキスト結果は
   `Hello, Ada.` となります。このスコープがない場合、サーバーはリクエストにチャレンジを返します。

### DCR (（互換性フォールバック）)

1. Inspectorに保存されたOAuth状態を消去します。
2. Inspectorが通知された
   `registration_endpoint`.
3. を使用できるように、OAuth Client IDを空欄にします。サインインと同意を完了します。
4. を呼び出します。 `registration-info`.
5. が `DCR_CLIENT_ID_PREFIX` プロバイダーが生成したIDと一致する場合、ツールは
   を報告します。 `mechanism: "dcr"`それ以外の場合は、正しく
   `opaque-client-id`.

を報告します。登録リクエストを直接実演することもできます。

```bash
npm run build
npm run register:dcr
```

ヘルパーは返されたクライアントIDを表示しますが、クライアントシークレットは決して表示しません。
返されたシークレットは機密情報として扱い、適切なシークレットストアに保存してください。

## トラブルシューティング

- **環境変数が見つからない:** を `.env` と照合して確認し、 `.env.example` サーバーを再起動してください。サポートを求める際にトークンやシークレットを共有しないでください。
  。
- **発行者またはオーディエンスの不一致:** 設定した発行者をプロバイダーのメタデータと照合してください。末尾のスラッシュも含め、
  完全に一致させてください。トークンのオーディエンスは
  と一致し、 `MCP_SERVER_URL`も含めて一致する必要があります。 `/mcp`.
- **スコープ不足:** プロバイダーから `tool:greet` を要求し、
  呼び出す前に新しいトークンを取得してください。 `greet`.
- **CIMDが取得されない:** 公開HTTPSメタデータURLに
  プロバイダーから到達でき、返されたURLと完全に一致することを確認してください。 `client_id`.
  。プロバイダーのサポート状況と同意設定は異なります。
- **Inspectorパッケージを利用できない:** 上記にリンクされている公式ソースリリースを使用してください。
  ローカルのテストスイートにInspectorは必要ありません。

完了したら、Ctrl+Cでサーバーを停止し、開発トンネルも停止してください。

## ツール

| ツール | 必須スコープ | 目的 |
| --- | --- | --- |
| `registration-info` | 検証済みクライアント | クライアントIDの種類を報告する |
| `greet` | `tool:greet` | ツール単位の認可を実演する |

## セキュリティ上の注意

- 認可サーバーのJWKSエンドポイントを通じてJWT署名を検証する。
- 発行者とオーディエンスが完全に一致することを必須にする。
- 有効期限とクライアントIDのクレームを必須にする。
- 別のリソース向けに発行されたトークンを決して受け入れない。
- MCPトークンを下流APIに決して渡さない。
- DCRの認証情報を、それを作成した発行者に結び付けて保持する。
- トークンと登録情報は発行者ごとにキー付けし、認可サーバーを変更するときは
  再登録します。コードを交換する前に、リダイレクト前に記録した発行者と、存在する場合は
  `iss` を正確に比較してください。通知されていなかった場合も同様です。
  メタデータでサポートが通知されている場合は、 `iss` がないリクエストを拒否してください。
- CIMDのリダイレクトURIは完全一致で検証してください。
- 認可サーバーがCIMD URLを取得する際は、SSRF対策を適用してください。
- OAuth向けに、解決済みアドレスとリダイレクトのポリシーを適用し/CIMDの取得を制限し
  レスポンスサイズ/とタイムアウトを制限し、ネットワークの送信先を制限してください。このローカルラボで確認するのは
  設定済みエンドポイントのスキームと発行者の識別情報であり、任意の公開メタデータに対する汎用的なSSRF
  ポリシーではありません。
- ループバック以外の認可エンドポイントとメタデータエンドポイントにはHTTPSを使用してください。
  開発環境では。
- プロバイダーが信頼できる識別子の規則を文書化していない限り、不透明なクライアントIDからDCRを
  推測しないでください。

## 現在のワイヤ動作

各リクエストには、予約済みのプロトコルバージョン、クライアント情報、ケイパビリティが含まれます
で `_meta`。HTTPではさらに `MCP-Protocol-Version`, `Mcp-Method`,
と `Mcp-Name` に対する `tools/call`が必要です。SDKはこれらのフィールドを設定し、検証します。
次を使用してください `server/discover`ではなく `initialize`。GETとDELETEは次を返します `405`.
サーバーは `Host` と、存在する場合は `Origin`を検証し、各JWTを検証して、
必要に応じて呼び出し前に `greet` を `403 insufficient_scope` で要求します。
`registration-info` 検証済みトークンに `tool:greet`.

がなくても動作します。SDKは `resultType: "complete"` を出力し、キャッシュ可能なディスカバリー/リスト
の結果はデフォルトで `ttlMs: 0`, `cacheScope: "private"`になります。このサンプルが公開するのはツール
のみです。リソース、プロンプト、サブスクリプション、MRTRインタラクションは実装されていません。
MRTRについては、明示的な状態ハンドル、ファイルシステムの分離、リクエストごとのログ記録に関する
ガイダンスを、 [モジュールのチェックリスト](../../README.md#secure-the-current-request-model).

### レガシーに関する注記

[Roots、Sampling、Logging、DCRは非推奨ですが、削除されてはいません](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
任意のDCRヘルパーは登録方式を比較するものであり、
レガシーなMCPプロトコルの提供を有効にするものではありません。新しいクライアントにはCIMDまたは事前登録を推奨します。

## 参考資料

- [MCP認可仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCPクライアント登録](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCPセキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 認可ガイド](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth動的クライアント登録 (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuthクライアントIDメタデータドキュメントのドラフト](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## 謝辞

並べて教えるこのアプローチは、
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)から着想を得ています。この
サンプルは、このカリキュラムのために公式の
MCP TypeScript SDK v2を使用して構築した、独自のプロバイダー中立な実装です。

## 学んだこと

ローカルサーバーは各リクエストでトークンを検証し、 `tool:greet`
を `greet`に要求します。CIMDとDCRはクライアントを識別または登録する方法ですが、どちらも
リソースサーバーによるトークン検証や認可に取って代わるものではありません。

## 学習を続ける

**前へ:** [セキュリティのレッスン](../../README.md) と
[OAuthのレッスン](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**次へ:** [Microsoft Entraのセキュリティ](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->