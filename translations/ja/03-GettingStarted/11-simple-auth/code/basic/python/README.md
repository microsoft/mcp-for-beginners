# MCPエンドポイントを保護する

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ローカルのMCPクライアントを、発行者が提供するトークンで保護されたサーバーに接続します。

## 学べること

トークン検証を設定し、認証とトークン発行の違いを理解します。

## 前提条件

CPythonを使用します **3.13.17**, **mcp==2.3.0**, および **PyJWT==2.15.1**.
このローカルリソース用のアクセストークンを発行できる、信頼された発行者が必要です。
JWT、RS256、JWKSの用語については、 [JWTラボ](../../jwt-lab/python/README.md).

## セットアップと実行

このディレクトリで、次の操作を行います。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOSまたはLinuxでは、 `source .venv/bin/activate` と
`[ -e .env ] || cp .env.example .env`。コピー手順では既存の
`.env` ファイルが保持されます。
次のように設定します： `OAUTH_ISSUER` および `OAUTH_JWKS_URL` には、信頼できる発行者とその公開
キーセットURLを設定し、さらに
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
その発行者から、audience/resourceが等しい
となる `MCP_RESOURCE` と正確なスコープ `mcp:read`を持つRS256アクセストークンを取得し、 `MCP_ACCESS_TOKEN`.
ローカル開発以外では、発行者とJWKSにHTTPSを使用してください。

```powershell
python server.py
```

実行します `python client.py` 同じ環境を使い、別のターミナルで
クライアントは最新のサーバーを検出し、 `get_time`を呼び出します。これにより
タイムゾーン対応のUTCタイムスタンプが返されます。をコミットしたり、 `.env` プロバイダーAPIキーを
MCPアクセストークンとして使用したりしないでください。

## 学べること

公式SDKの `TokenVerifier` と `AuthSettings` が認証、
正確なスコープ、リソースのバインディングを適用します。この段階では、共通の
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py)がRS256
署名をJWKS、発行者、audience、必須のIDクレーム、および
有効期限に照らして検証します。解決編では `Admin.Write` ではなく `mcp:read`.
固定トークンや独自のヘッダー解析ミドルウェアは使用しません。

SDKは `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
未認証の呼び出しには401が返され、 `WWW-Authenticate` とメタデータの
参照先が含まれます。必須スコープを持たない有効なトークンには403が返されます。
正確なリソースを対象にトークンを要求する方法は、RFC 8707に準拠しています。
このサンプルは既存のトークンを使用しますが、対話型の
ログイン、同意、PKCEについては説明しません。

次を実行します： [共通のPythonテスト](../../../../tests/python/README.md) リポジトリの
ルートから実行してください。テストでは、実際のRSA署名を使うテスト専用のローカルJWKS発行者を使用し、検証を迂回する仕組みは使いません。外部の発行者との統合には、
認証情報と信頼できる発行者が必要です。
認証情報と信頼できる発行者が必要です。

ソースのパターン： [公式SDKの認可](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 理解度を確認する

このサンプルはアクセストークンを発行しますか？いいえ。信頼された発行者からのトークンを
検証します。

## トラブルシューティング

クライアントが接続できない場合は、サーバーがポート8000で実行されていることを確認してください。
401または403が返される場合は、トークンの発行者、audience、有効期限、および `mcp:read`
スコープが設定と一致していることを確認してください。トークンや、トークンを含むログを共有しないでください。

## まとめ

サーバーは、リクエストを処理する前に、発行者が提供したトークンを検証します。

## 次のステップ

続いて、 [認証の解決編](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->