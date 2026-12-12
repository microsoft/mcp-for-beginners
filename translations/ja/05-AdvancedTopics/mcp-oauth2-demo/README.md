# OAuthで保護されたMCPの挨拶

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring AI 2.1.0、
およびMCP Java SDK 2.2.0です。Spring Bootのバージョンは [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**ステージ3 · 中級 · 推定所要時間60～120分**, セットアップ、
ダウンロード、クラウドのプロビジョニングを除く。最初に [モジュール02のセキュリティ](../../02-Security/README.md)
と [シンプル認証](../../03-GettingStarted/11-simple-auth/README.md).

を完了してください。OAuthを使うと、クライアントは保護されたリソース用のアクセストークンを取得できます。ここでは、
リソースはMCPエンドポイントであり、トークンのaudienceはその
エンドポイントを識別します。この例では、プログラムが自身のために動作する
クライアントクレデンシャルグラントを使います。ユーザーのサインインは扱いません。
アクセストークンはJSON Web Token (JWT)です。これは署名付きのクレームの集合で、
発行者、対象audience、権限などが含まれます。スコープはクライアントが要求する
権限を指定します。

トークンの <strong>発行者</strong> とは、トークンを発行する認可サーバーです。
<strong>ベアラートークン</strong> は、クライアントが対象リソースにアクセスするために提示するものです。
そのため、秘密にしておく必要があります。保護されたリソースのメタデータは、クライアントにどの
リソースが保護されているか、認可サーバーの場所をどこで確認できるかを伝えます。

> [!WARNING]
> これはローカルで学習するためのマシン間通信サンプルであり、本番用のID
> プロバイダーではありません。クライアントとトークンはメモリ内に保存され、署名鍵は
> 起動時に変更されます。共有のクライアントシークレットやソース管理されたシークレットをデプロイしないでください。

## 学習内容

- OAuthクライアントクレデンシャルグラントでアクセストークンを発行する。
- RFC 9728を使って保護されたリソースのメタデータを検出する。
- RFC 8707の `resource` パラメーター
- を使ってMCPリソース用のトークンを要求する。 `mcp.access` を使って、MCPリクエストでJWTの発行者、audience、スコープを検証する。
- 公式SDKとベアラー認証を使って、実際のMCPツールを呼び出す。

この `hello` MCPツールは次の場所で利用できます： `/mcp`。セッションも起動時のハンドシェイクもありません。
SDKがリクエストごとのメタデータとHTTPヘッダーを設定します。

## セットアップ

PowerShellで `05-AdvancedTopics\mcp-oauth2-demo`.
`OAUTH_CLIENT_SECRET` を開き、ソースファイルやシェルの履歴に残らないようにして、固有のローカル値を
設定します。プロンプトで値を入力してください：

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` 設定を一覧表示します。
Spring Bootは自動的には読み込みません。 `.env` ファイルを読み込みません。

```powershell
mvn clean verify
```

テストでは、一時的なローカルシークレットを設定し、ランダムなローカルポートを起動してトークンを取得し、
公式SDKを使って挨拶ツールを検出し、呼び出します。
Azureの認証情報や外部の認可プロバイダーは使用しません。
ビルドの最後に `BUILD SUCCESS`と表示されるはずです。MavenまたはJavaが見つからない場合は、
上記のバージョンをインストールしてターミナルを再度開いてください。ビルドに失敗した場合は、
サーバーコマンドに進む前に、最初のMavenエラーを確認してください。

## ローカルで実行

このディレクトリで、 `OAUTH_CLIENT_SECRET` を設定した状態で実行します：

```powershell
mvn spring-boot:run
```

サービスは `127.0.0.1:8081`にバインドされます。MCPトランスポートで許可されるのはループバック
のHostヘッダーとOriginヘッダーのみです。ベアラートークンがない場合は、保護されたリソースのメタデータへのリンクを含む
`WWW-Authenticate` チャレンジとともに401が返されます：

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

別のPowerShellターミナルで、同じローカル `OAUTH_CLIENT_SECRET`,
を設定し、ファイルに書き込まずにトークンを要求します：

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

認可サーバーは、リソースインジケーターがない場合や異なる場合にリクエストを拒否します。
リソースサーバーが受け入れるのは、このデモの鍵で署名され、設定済みの発行者、MCPリソースをaudienceとする値、必須のスコープを備えたJWTのみです。
公式

`OAuthMcpProtocolTest.java` SDKのすべてのリクエストにトークンを付与する方法を示します：
：

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

を呼び出し、次に `client.discover()`, `client.tools().list()`を呼び出します。その後
`client.tool("hello").arguments(Map.of()).call()`挨拶が返り、
`Hello from MCP OAuth2 Demo!`ツールの結果は `resultType: "complete"`.
となります。リソースとプロンプトは空です。

同じメモリ内の `$token`を使い、Inspectorで挨拶を確認します：
この任意の手順にはNode.js **26.14.0** と、指定された
Inspectorパッケージを取得するためのネットワークアクセスが必要です。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

プロトコルの世代を明示的に指定し、トークンをファイルやソース
管理に含めないでください。 `--stored-auth-only` 予期しない対話型サインインを防ぎます。この
コマンドは、ブラウザーOAuthを使わず、ベアラートークンを直接渡します。
ツールの結果が完了すると `Hello from MCP OAuth2 Demo!` が表示されるはずです。
401が返る場合は、サーバーが実行中か、両方のターミナルで同じシークレットを使っているか、
トークンを `http://127.0.0.1:8081/mcp`用に要求したかを確認してください。終了したら、
Ctrl+Cでサーバーを停止します。

## 理解度を確認

別のAPI用のアクセストークンでは不十分なのはなぜでしょうか？サーバーは、トークンのaudienceが自身のMCPリソースと一致するかを
確認します。このローカルサンプルはその境界を検証しますが、本番用のIDサービスを構築するものではありません。
本番用のIDサービスを構築するものではありません。

## コンテナー

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

コンテナーではJava 25を使用します。公開するホストポートはループバックのみで待ち受けます。
コンテナーの実行はMavenテストとは別です。
がまだ設定されている `OAUTH_CLIENT_SECRET` ターミナルで実行し、Ctrl+Cで停止してください。

ローカルまたは任意のコンテナー演習の後、各PowerShellターミナルで変数と
環境設定を消去します：

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## 本番環境と対話型サインイン

対話型クライアントには外部のOAuth 2.1認可サーバーを使用し、認可コードとPKCE、発行者の検証、永続的な鍵、有効期間の短い
リソースに紐付いたトークン、管理された認証情報を使用してください。このサンプルのクライアント
クレデンシャルグラントでは、ブラウザーサインイン、PKCE、CIMD、DCRを
実装していません。
動的クライアント登録 (DCR) は、クライアントを認可
サーバーに登録します。このデモでは、モデルプロバイダーのトークンをMCPサーバーに中継しません。
PKCEは、認可コードをそのコードを要求したクライアントに紐付けます。S256
方式では、SHA-256ハッシュ関数を使ってチャレンジを生成します。CIMD、
(クライアントIDメタデータドキュメント) では、公開されたメタデータによってクライアントを記述します。
詳しくは [Entraのレッスン](../mcp-security-entra/README.md) で対話型の
フローを解説しています。

ローカルアドレスを変更する場合は、 `DEMO_OAUTH_ISSUER` と
`DEMO_OAUTH_RESOURCE` をトークンリクエストおよびメタデータと一致するように設定し、
HTTPの許可リストを確認してください。このプロセス内認可サーバーを本番サービスとして公開しないでください。
実際のEntra ID、外部プロバイダー、Azureへのデプロイ、コンテナーフローの検証は、認証情報に依存する別の作業です。
認証情報に依存する別の検証として行います。

詳しくは [現在の認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 次のステップ

**前へ:** [シンプル認証](../../03-GettingStarted/11-simple-auth/README.md) ·
**次へ:** [Microsoft Entra IDとMCP認可](../mcp-security-entra/README.md).
「 [Azureへのデプロイ設計](./apimoauth.md) 」は、発展的な内容として任意で再確認できます。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->