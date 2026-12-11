# Pythonでのエンタープライズ認証

> このレッスンでは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ユーザー委任、クライアント資格情報拡張、およびエンタープライズ管理型
認可を、ローカルIdP、ローカルMCP認可サーバー、2つの
ローカルMCPサーバーに対して実行します。まず [レッスンの概要](../../README.md) をお読みください。

> [!CAUTION]
> これらは学習用のフィクスチャであり、本番コードではありません。メモリ内で生成した使い捨てのES256鍵を使ってトークンに署名し、
> 固定クロックを使い、
> 「HTTP」リクエストを関数呼び出しとして処理します。JWKSを公開したり、鍵をローテーションしたり、
> シークレットを安全に保管したり、ソケットを開いたりはしません。実際のデプロイでは、利用するIdPと
> MCP SDKのOAuthサポートを使用してください。

## 前提条件とセットアップ

Python 3.13.17を使用してください。このディレクトリで:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSでは/Linuxでは、 `source .venv/bin/activate` 代わりにこれを使って有効化してください。
固定されている依存関係はMCP SDK 2.3.0だけです。これによりPyJWTと `cryptography`もインストールされます。これらは
フィクスチャでトークンへの署名に使います。pytestでテストを実行するには、さらに
`"pytest>=9.2.0,<10"`もインストールしてください。標準ライブラリの `unittest` ランナーも使用できます。

## 実行

```powershell
python -W error demo.py
```

デモでは8つのシナリオを実行し、JSONレポートを1つ出力します。レポートにトークンが
含まれることはありません。これを
[期待される出力](../../README.md#expected-output).

と比較してください。HTTPトランスクリプトを再生成するには、 `../../transcripts`次を実行します。

```powershell
python -W error demo.py --write-transcripts
```

テストでは、コミット済みのトランスクリプトと新たに生成した出力を比較するため、フィクスチャを変更したら
必ず再生成してください。

## 検証

```powershell
python -W error -m pytest -q
```

または、pytestを使わずに:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

テストは33件すべて成功するはずです。ネットワークは不要です。1つのテストでソケットを無効にし、
すべてのシナリオを実行します。各テストの最後には監査が行われ、発行または
受け入れられた各トークンが設定から取得した制限に照らして確認されます。そのため、アクセス範囲を広げる
フローがあれば、そのフローを実行したテストは失敗します。
[動作の検証](../../README.md#verify-the-behavior) 各基準に対応するテストについては、
をご覧ください。

## このディレクトリの内容

| ファイル | 機能 |
| --- | --- |
| `idp.py` | エンタープライズIdP。ユーザーをサインインさせた後、IDトークンをID-JAGに交換します。 (RFC 8693) に基づき、グループポリシーを適用します。 |
| `authorization_server.py` | パスを含むissuerを持つMCP認可サーバー。以下をサポートします。 `authorization_code` PKCEを使った `refresh_token`, `client_credentials`およびID-JAG用のJWTベアラーグラント。設定されていない限り、リフレッシュトークンは拒否します。 |
| `resource_server.py` | MCPサーバーのHTTP層。以下を検証します。 `typ`, `iss`, `aud`、スコープ、および `Mcp-Method` と `Mcp-Name` ヘッダーを確認し、保護されたリソースのメタデータを提供します。 |
| `discovery.py` | SEP-2351で定められた順序でメタデータURLを構築し、メタデータを検証します。 `issuer`. |
| `client.py` | 3種類のクライアント、すなわちユーザー委任、サービス、EMAエージェント。また、RFC 9207のチェック、拡張機能のネゴシエーション、フォールバック、およびissuerをキーとする資格情報も含みます。 |
| `world.py` | 各関係者を1つのメモリ内ワールドに接続し、ホストとパスに基づいてリクエストをルーティングします。所有していないホストへのリクエストは拒否します。 |
| `tokens.py` | 学習用途に限ったJWT署名・検証ヘルパー。 |
| `wire.py` | HTTP形式の小さなリクエスト／レスポンス型。 |
| `asgi.py` | MCP SDKのOAuthプロバイダーがフィクスチャをプロセス内で呼び出せるようにするASGIアダプター。 |
| `demo.py` | シナリオを実行し、レポートを出力して、トランスクリプトを生成します。 |
| `test_enterprise_auth.py` | テスト。 |

## 別のフィクスチャ設定を試す

`world.build_world()` は、1つずつ変更するキーワード引数を受け取ります。
たとえば、認可サーバーのメタデータでID-JAGプロファイルを無効にし、
EMAエージェントにフォールバッククライアントを設定します。このディレクトリで:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

期待される出力:

```text
200 ['fallback:authorization_code']
```

を使わない場合、 `fallback=`エージェントは `ExtensionUnavailable` 送信する前に例外を発生させます。
他の設定については、 `build_world` の `world.py` を参照してください。たとえば、
などや、 `metadata_location`, `issue_refresh_tokens`, `include_iss`などがあります。
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->