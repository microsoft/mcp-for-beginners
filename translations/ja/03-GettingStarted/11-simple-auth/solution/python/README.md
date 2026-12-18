# スコープ付きOAuthアクセストークンを検証する

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

信頼された発行者からのスコープ付きトークンを受け入れるローカルMCPサーバーを実行します。

## 学習内容

トークンの署名とクレームを検証し、特定のスコープを必須にする方法。

## 前提条件

CPython **3.13.17**, **mcp==2.3.0**, と **PyJWT==2.15.1**.
このローカルリソース向けのアクセストークンを発行できる信頼された発行者が必要です。
JWT、RS256、JWKSの用語については、
[JWTラボ](../../code/jwt-lab/python/README.md).

## セットアップと実行

このディレクトリから実行します:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOSまたはLinuxでは、 `source .venv/bin/activate` と
`[ -e .env ] || cp .env.example .env`を使用します。コピー手順では既存の
`.env` ファイルが保持されます。
設定します `OAUTH_ISSUER`, `OAUTH_JWKS_URL`、および `MCP_RESOURCE` 信頼された認可サーバーとローカルエンドポイント用に
リソースは
`http://127.0.0.1:8000/mcp` この起動コマンド用に設定してください。
そのリソースを/オーディエンスおよび正確なスコープとして持つアクセストークンを取得し
`Admin.Write`を設定します `MCP_ACCESS_TOKEN`。検証器は `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`、およびスペース区切りの `scope` 文字列を必須とします。
発行者の設定は、トークンの発行者URLと完全に一致させてください。
ローカル開発以外では、発行者とJWKSにHTTPSを使用してください。

```powershell
python server.py
```

別のターミナルで同じ環境を使って、 `python client.py`.
結果には、UTCオフセット付きの `+00:00` 現在時刻が含まれます。
決してコミットしないでください `.env`. `util.py` トークンを検証します。トークンの生成は行わなくなり、
認証情報を `.env`.

## 学べることと検証内容

サーバーは、設定されたJWKS URLを通じてRS256署名を検証し、
発行者、オーディエンス、有効期限、IDクレーム、およびスコープの完全一致を確認します。
SDKは `AuthSettings(validate_token_resource=True)` リソースバインディングを追加します。
SDKはRFC 9728の保護されたリソースメタデータと401チャレンジを提供し、
RFC 8707は発行されたトークンをこのリソースにバインドします。
サーバーはアクセストークンを別のサービスに転送しません。

この [基本ステージ](../../code/basic/python/README.md) では同じ検証器を使いますが、
次のものが必要です `mcp:read`。このステージでは別の認可ポリシーを紹介します。
この [JWTラボ](../../code/jwt-lab/python/README.md) では署名を説明しますが、
OAuthの発行については説明しません。どちらのステージも、実際の認可サーバーの代わりにはなりません。

次の [共通のPythonテスト](../../../tests/python/README.md) を
リポジトリのルートから実行します。これらは実際のHTTPリスナーとテスト専用JWKSを使用して、
発行者、形式不正なBearerヘッダー、無効な署名、発行者、/オーディエンス、/有効期限、
に関する失敗、スコープの完全一致の確認、メタデータ、UTCタイムスタンプ、Host/およびOriginの検証をテストします。
これらのオフラインテストでは、外部発行者との統合や対話型の
ログイン、/PKCEが実証されるわけではありません。これらには別途設定された認可サーバーが必要です。

ソースのパターン: [公式SDKの認可機能](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 理解度を確認する

このサーバーはトークンを発行しますか？いいえ。設定された認可サーバーからのアクセストークンを
検証します。

## トラブルシューティング

クライアントが接続できない場合は、サーバーがポート8000で実行されていることを確認してください。
401または403が返される場合は、トークンの発行者、オーディエンス、有効期限、および
`Admin.Write` スコープが設定と一致することを確認してください。トークンや、それを含むログを共有しないでください。
共有しないでください。

## まとめ

サーバーは発行者が提供するトークンを検証し、必須スコープを適用します。

## 次のステップ

次のセクションに進んでください: [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->