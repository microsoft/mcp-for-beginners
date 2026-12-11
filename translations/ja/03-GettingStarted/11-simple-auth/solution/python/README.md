# スコープ付きOAuthアクセストークンを検証する

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

信頼できる発行者からのスコープ付きトークンを受け入れるローカルMCPサーバーを実行します。

## 学習する内容

トークンの署名とクレームを検証し、特定のスコープを必須にする方法。

## 前提条件

CPython **3.13.17**, **mcp==2.3.0**, および **PyJWT==2.15.1**.
このローカルリソース向けのアクセストークンを発行できる、信頼された発行者が必要です。
JWT、RS256、JWKSの用語については、
[JWTラボ](../../code/jwt-lab/python/README.md).

## セットアップと実行

このディレクトリで、次の操作を行います。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOSまたはLinuxでは、 `source .venv/bin/activate` を使い、
`[ -e .env ] || cp .env.example .env`を使います。コピー手順では既存の
`.env` ファイルが保持されます。
次を設定します： `OAUTH_ISSUER`, `OAUTH_JWKS_URL`、そして `MCP_RESOURCE` を、信頼する
認可サーバーとローカルエンドポイント用に設定します。リソースは
`http://127.0.0.1:8000/mcp` この起動コマンドで指定する必要があります。
そのリソースを指定してアクセストークンを取得し、/audienceと正確なスコープを指定して
`Admin.Write`を設定します。 `MCP_ACCESS_TOKEN`。検証器は `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`を必須とし、空白区切りの `scope` 文字列を要求します。
発行者の設定は、トークンに記載された正確な発行者URLと一致させてください。
ローカル開発以外では、発行者とJWKSにHTTPSを使用してください。

```powershell
python server.py
```

別のターミナルで同じ環境を有効にして、次を実行します。 `python client.py`.
結果には現在時刻が含まれ、 `+00:00` UTCオフセットが付きます。
を決してコミットしないでください。 `.env`. `util.py` はトークンを検証します。以前のようにトークンを生成したり、認証情報を
に書き込んだりすることはありません。 `.env`.

## 学習して検証する内容

サーバーは設定されたJWKS URLを通じてRS256署名を検証し、
発行者、audience、有効期限、IDクレーム、およびスコープの完全一致を確認します。
SDKの `AuthSettings(validate_token_resource=True)` がリソースバインディングを追加します。
SDKはRFC 9728準拠の保護リソースメタデータと401チャレンジを提供し、
RFC 8707は発行されたトークンをこのリソースに紐付けます。
サーバーがアクセストークンを別のサービスに転送することはありません。

の [基本ステージ](../../code/basic/python/README.md) もこの検証器を共有しますが、
次を必須とします： `mcp:read`このステージでは別の認可ポリシーを示します。
の [JWTラボ](../../code/jwt-lab/python/README.md) では署名を説明しますが、
OAuthの発行については説明しません。どちらのステージも、実際の認可サーバーの代わりにはなりません。

を実行します。 [共通のPythonテスト](../../../tests/python/README.md) を
リポジトリのルートから実行してください。実際のHTTPリスナーとテスト専用のJWKS発行者を使用し、
不正なBearerヘッダー、無効な署名、発行者、/audience、/有効期限、
エラー、スコープの完全一致チェック、メタデータ、UTCタイムスタンプ、およびHost/とOriginのチェックをテストします。
これらのオフラインテストでは、外部発行者との連携や対話型
ログイン、/PKCEを検証できません。これらには別途、認可サーバーの設定が必要です。

実装例： [SDK公式の認可機能](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 理解度を確認する

このサーバーはトークンを発行しますか？いいえ。設定された認可サーバーからのアクセストークンを
検証します。

## トラブルシューティング

クライアントが接続できない場合は、サーバーがポート8000で実行中か確認してください。
401または403が発生した場合は、トークンの発行者、audience、有効期限、および
`Admin.Write` スコープが設定と一致することを確認してください。トークンや、トークンを含むログを共有しないでください。
。

## まとめ

サーバーは発行者から提供されたトークンを検証し、必須スコープを強制します。

## 次のステップ

続いて [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->