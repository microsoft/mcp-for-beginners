# OAuthで保護されたMCPへの挨拶

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring AI 2.1.0、
およびMCP Java SDK 2.2.0です。Spring Bootのバージョンは [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**ステージ3・中級・所要時間の目安 60～120分**, セットアップ、
ダウンロード、クラウドのプロビジョニングを除く。まず、 [モジュール02のセキュリティ](../../02-Security/README.md)
と [シンプルな認証](../../03-GettingStarted/11-simple-auth/README.md).

を完了してください。OAuthを使うと、クライアントは保護されたリソース用のアクセストークンを取得できます。ここでの
リソースはMCPエンドポイントであり、トークンのaudienceはその
エンドポイントを識別します。この例では、プログラムが自らの権限で動作するためのクライアントクレデンシャルグラントを使用しており、
ユーザーのサインインを示すものではありません。
アクセストークンはJSON Web Token (JWT)です。署名付きクレームの集合で、発行者、対象audience、権限などが含まれます。
スコープは、クライアントが要求する権限を表します。
クライアントが要求する権限を表します。

トークンの <strong>発行者</strong> とは、トークンを発行する認可サーバーです。
<strong>ベアラートークン</strong> は、クライアントが対象リソースにアクセスするために提示するもので、
秘密にしておく必要があります。保護リソースのメタデータにより、クライアントはどのリソースが保護されているか、また認可サーバーの場所を確認できます。
クライアントは、どのリソースが保護されているか、また認可サーバーの場所を確認できます。

> [!WARNING]
> これは、マシン間認証を学ぶためのローカルサンプルであり、本番用のIDプロバイダーではありません。
> クライアントとトークンはメモリ内に保存され、署名キーは起動時に変更されます。
> 共有されたクライアントシークレットやソース管理されたクライアントシークレットを、決してデプロイしないでください。

## 学習内容

- OAuthクライアントクレデンシャルグラントでアクセストークンを発行する。
- RFC 9728を使って保護リソースのメタデータを検出する。
- RFC 8707の `resource` パラメーターを使ってMCPリソース用のトークンを要求する。
- MCPリクエストでJWTの発行者、audience、および `mcp.access` スコープを検証する。
- 公式SDKとベアラー認証を使って、実際のMCPツールを呼び出す。

この `hello` MCPツールは次の場所で利用できます `/mcp`。セッションや起動時のハンドシェイクはありません。
SDKはリクエストごとのメタデータとHTTPヘッダーを設定します。

## セットアップ

PowerShellを開き、 `05-AdvancedTopics\mcp-oauth2-demo`で
`OAUTH_CLIENT_SECRET` を一意のローカル値に設定します。ソース
ファイルやシェルの履歴には残さないでください。プロンプトで値を入力します。

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` 設定が一覧表示されます。
Spring Bootは自動的に `.env` ファイルを読み込みません。

```powershell
mvn clean verify
```

テストでは一時的なローカルシークレットを設定し、ランダムなローカルポートを起動して、
トークンを取得し、公式SDKで挨拶ツールを検出して呼び出します。
Azureの認証情報や外部の認可プロバイダーは使いません。
ビルドの最後に表示されるのは `BUILD SUCCESS`です。MavenまたはJavaが見つからない場合は、
上記のバージョンをインストールしてターミナルを開き直してください。ビルドが失敗した場合は、
サーバーコマンドに進む前に、最初に出たMavenエラーを確認してください。

## ローカルで実行する

このディレクトリで、 `OAUTH_CLIENT_SECRET` を設定して実行します。

```powershell
mvn spring-boot:run
```

サービスは `127.0.0.1:8081`にバインドされます。MCPトランスポートでは、ループバック
以外のHostおよびOriginヘッダーは許可されません。ベアラートークンがない場合、401と、保護リソースのメタデータへのリンクを含む
`WWW-Authenticate` チャレンジが返されます。

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

別のPowerShellターミナルで、同じローカルの `OAUTH_CLIENT_SECRET`,
を設定し、トークンをファイルに書き込まずに要求します。

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

認可サーバーは、リソースインジケーターがない場合や異なる場合に要求を拒否します。
リソースサーバーが受け入れるのは、このデモのキーで署名され、設定済みの発行者、MCPリソースをaudienceとする設定、および必要なスコープを備えたJWTだけです。
必要なスコープを備えたJWTだけです。

`OAuthMcpProtocolTest.java` では、公式
SDKのすべてのリクエストにトークンを添付する方法を示します。

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

を呼び出してから、 `client.discover()`, `client.tools().list()`を呼び出し、続いて
`client.tool("hello").arguments(Map.of()).call()`を呼び出します。挨拶は
`Hello from MCP OAuth2 Demo!`です。ツールの結果には `resultType: "complete"`.
が含まれます。リソースとプロンプトは空です。

同じメモリ内の `$token`を使って、Inspectorで挨拶を確認します。
この任意の手順にはNode.js **26.14.0** と、指定されたInspectorパッケージを取得するためのネットワーク接続が
必要です。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

プロトコルの時代を明示的に指定し、トークンをファイルやソース管理に
含めないでください。 `--stored-auth-only` により、予期しない対話型サインインを防げます。この
コマンドは、ブラウザーOAuthを使わず、ベアラートークンを直接指定します。
を実行すると、 `Hello from MCP OAuth2 Demo!` ツールの処理結果が得られます。
401が返される場合は、サーバーが実行中であること、両方のターミナルで同じシークレットを使っていること、
およびトークンが `http://127.0.0.1:8081/mcp`用に要求されたことを確認してください。終了したら、
Ctrl+Cでサーバーを停止します。

## 理解度を確認する

ここで別のAPI用アクセストークンでは不十分なのはなぜでしょうか。サーバーはトークンのaudienceを自身のMCPリソースと照合します。
このローカルサンプルはその境界を検証しますが、本番用のIDサービスを構築するものではありません。
本番用のIDサービスを構築するものではありません。

## コンテナー

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

コンテナーではJava 25を使用します。公開されるホストポートはループバックのみに制限されます。
コンテナーの実行はMavenテストとは別です。
が `OAUTH_CLIENT_SECRET` 設定されたままのターミナルで実行し、Ctrl+Cで停止してください。

ローカルまたは任意のコンテナー演習の後、各PowerShellターミナルで変数と
環境設定をクリアします。

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## 本番環境と対話型サインイン

対話型クライアントには外部のOAuth 2.1認可サーバーを使用し、
認可コードとPKCE、発行者の確認、永続化されたキー、有効期間の短い
リソースに紐づいたトークン、および管理された認証情報を使用します。このサンプルのクライアント
クレデンシャルグラントは、ブラウザーサインイン、PKCE、CIMD、DCRを実装していません。
動的クライアント登録 (DCR) では、クライアントを認可
サーバーに登録します。このデモでは、モデルプロバイダーのトークンをMCPサーバーに引き渡しません。
PKCEは、認可コードをそれを要求したクライアントに紐づけます。S256
方式では、SHA-256ハッシュ関数を使ってチャレンジを導出します。CIMDは、
(クライアントIDメタデータドキュメント) で、公開されたメタデータを通じてクライアントを説明します。
詳しくは、 [Entraのレッスン](../mcp-security-entra/README.md) で対話型認可
フローについて説明しています。

ローカルアドレスを変更する場合は、 `DEMO_OAUTH_ISSUER` と
`DEMO_OAUTH_RESOURCE` をトークン要求およびメタデータと一貫するように設定し、
HTTPの許可リストを確認してください。このプロセス内認可サーバーを本番サービスとして公開しないでください。
実際のEntra ID、外部プロバイダー、Azureへのデプロイ、およびコンテナーのフローは、別途、認証情報が必要な検証項目です。
認証情報が必要な検証項目です。

詳しくは、 [現在の認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 次のステップ

**前へ:** [シンプルな認証](../../03-GettingStarted/11-simple-auth/README.md) ·
**次へ:** [Microsoft Entra IDとMCP認可](../mcp-security-entra/README.md).
「 [Azureデプロイ設計](./apimoauth.md) 」は、上級者向けの任意の再確認項目です。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->