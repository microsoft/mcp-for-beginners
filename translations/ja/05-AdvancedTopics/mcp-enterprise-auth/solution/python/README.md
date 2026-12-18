# Pythonでのエンタープライズ認証

> このレッスンは、 [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ユーザー委任、クライアント資格情報拡張、およびEnterprise-Managed
Authorizationを、ローカルIdP、ローカルMCP認可サーバー、および2つの
ローカルMCPサーバーに対して実行します。まず [レッスンの概要](../../README.md) をお読みください。

> [!CAUTION]
> これらは学習用のフィクスチャであり、本番用コードではありません。メモリ内で生成した使い捨てのES256鍵を使って
> トークンに署名し、固定クロックを使用します。また、
> 「HTTP」リクエストは関数呼び出し経由で処理します。JWKSの公開や鍵のローテーションは行わず、
> シークレットを安全に保存することも、ソケットを開くこともしません。実際のデプロイでは、IDプロバイダーと
> MCP SDKのOAuthサポートを使用してください。

## 前提条件とセットアップ

Python 3.13.17を使用してください。このディレクトリで次を実行します。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSでは/Linuxでは、次を使って有効化します `source .venv/bin/activate` 。
固定している依存関係はMCP SDK 2.3.0のみです。これによりPyJWTと `cryptography`がインストールされます。これは
フィクスチャがトークンへの署名に使用します。pytestでテストを実行するには、さらに
`"pytest>=9.2.0,<10"`をインストールします。標準ライブラリの `unittest` ランナーも使えます。

## 実行

```powershell
python -W error demo.py
```

デモでは8つのシナリオが実行され、JSONレポートが1つ出力されます。レポートにトークンが
含まれることはありません。レポートを
[期待される出力](../../README.md#expected-output).

と比較してください。HTTPトランスクリプトを `../../transcripts`再生成するには、次を実行します。

```powershell
python -W error demo.py --write-transcripts
```

テストでは、コミット済みのトランスクリプトと新たに生成した出力を比較します。そのため、フィクスチャを変更したら
必ず再生成してください。

## 検証

```powershell
python -W error -m pytest -q
```

または、pytestを使わない場合は次を実行します。

```powershell
python -W error -m unittest -v test_enterprise_auth
```

33件のテストが成功することを確認してください。ネットワークは不要です。1つのテストでソケットを無効にし、
すべてのシナリオを実行します。すべてのテストは、発行または受け入れた各トークンを、
設定から取得した制限と照合する監査で終了します。そのため、アクセス範囲を拡大するフローは、
そのフローを実行したテストで失敗します。
[動作の検証](../../README.md#verify-the-behavior) では、各基準に対応するテストを
確認できます。

## このディレクトリの内容

| ファイル | 役割 |
| --- | --- |
| `idp.py` | エンタープライズIdP。ユーザーをサインインさせた後、IDトークンをRFC 8693のID-JAGに交換します (RFC 8693) をグループポリシーに基づいて処理します。 |
| `authorization_server.py` | パスを含むissuerを持つMCP認可サーバー。次に対応します `authorization_code` PKCEを使用し、 `refresh_token`, `client_credentials`さらにID-JAG用のJWTベアラーグラントに対応します。設定されていない限り、リフレッシュトークンは拒否します。 |
| `resource_server.py` | MCPサーバーのHTTPレイヤー。 `typ`, `iss`, `aud`、スコープ、および `Mcp-Method` と `Mcp-Name` ヘッダーを確認し、保護されたリソースのメタデータを提供します。 |
| `discovery.py` | SEP-2351で定められた順序でメタデータURLを構築し、メタデータを検証します `issuer`. |
| `client.py` | 3種類のクライアント（ユーザー委任、サービス、EMAエージェント）。RFC 9207チェック、拡張ネゴシエーション、フォールバック、およびissuerごとに管理する資格情報も含みます。 |
| `world.py` | 関係者を1つのインメモリ環境に接続し、ホストとパスに基づいてリクエストを振り分けます。また、管理対象外のホストはすべて拒否します。 |
| `tokens.py` | 学習専用のJWT署名・検証ヘルパー。 |
| `wire.py` | HTTP形式の簡易なリクエスト型とレスポンス型。 |
| `asgi.py` | MCP SDKのOAuthプロバイダーがフィクスチャをプロセス内で呼び出せるようにするASGIアダプター。 |
| `demo.py` | シナリオを実行し、レポートを出力して、トランスクリプトを生成します。 |
| `test_enterprise_auth.py` | テスト。 |

## フィクスチャ設定を変更してみる

`world.build_world()` は、1つの設定だけを変更するキーワード引数を受け取ります。
たとえば、認可サーバーのメタデータでID-JAGプロファイルを無効にし、
EMAエージェントにフォールバッククライアントを設定してみましょう。このディレクトリで次を実行します。

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

期待される出力：

```text
200 ['fallback:authorization_code']
```

なしで `fallback=`の場合、エージェントは `ExtensionUnavailable` トークンリクエストを送信する前に例外を発生させます。ほかの設定については
を確認してください。 `build_world` には、 `world.py` などの
、 `metadata_location`, `issue_refresh_tokens`, `include_iss`も含まれます。
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->