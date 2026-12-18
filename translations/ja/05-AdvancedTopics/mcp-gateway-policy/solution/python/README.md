# Pythonでのゲートウェイポリシー

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ポリシーゲートウェイ、MCPサーバー、プロバイダースタブをループバック上で実行し、
ホストクライアントがヘッダーをミラーリングし、スコープを段階的に引き上げ、トレースを引き継ぎ、
失われた書き込みを安全に再試行する様子を確認します。まず [レッスンの概要](../../README.md) を読んでください。

## 前提条件とセットアップ

Python 3.13.17を使用してください。このディレクトリで次を実行します。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSでは/Linuxでは、次のコマンドで有効化し `source .venv/bin/activate` てください。
固定されている依存関係はMCP SDK 2.3.0だけです。このラボではさらに `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`と `opentelemetry-api`をインポートします。これらは
そのSDKリリースでインストールされます。

## 実行

```powershell
python -W error client.py
```

クライアントはプロバイダー、MCPサーバー、ゲートウェイを空いている
ループバックポートで起動し、ウォークスルーを1回実行して、JSONを5行出力します。これらを
次の [期待される出力](../../README.md#run-the-lab).

と比較してください。スタックを起動したままにして独自のリクエストを送信するには、次を実行します
`python gateway.py --port 8765`。ゲートウェイのURLとラボの発行者を出力し、
Ctrl+Cを押すまで実行し続けます。同じディレクトリの別のターミナルで、ゲートウェイ用の
ラボトークンを発行します。

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

次のように送信します `Authorization: Bearer <token>` レッスンで説明されているルーティングヘッダーとともに。
ゲートウェイは `Origin` ヘッダーを含むリクエストをすべて拒否するため、
などのブラウザー以外のクライアントを使用してください。 `curl`.

## ファイル

| ファイル | 内容 |
| --- | --- |
| `gateway.py` | ポリシーゲートウェイ、 `running_stack()` ヘルパー、および応答を破棄する障害。 |
| `server.py` | `MCPServer` と `get_forecast` および `book_slot`、冪等な `BookingStore`、および `ProviderStub`. |
| `client.py` | `HostClient`：ヘッダーのミラーリング、上限付きの段階的な権限引き上げ、トレースコンテキスト、安全な再試行。 |
| `tokens.py` | ラボの発行者：HS256トークン、スコープ階層、同意、およびコード交換と `iss`. |
| `tracing.py` | W3C `traceparent` の解析、バゲージのフィルタリング、メモリー内のスパンログ。 |
| `test_gateway.py` | 基準別に分類された44件のテスト。 |

## 検証

```powershell
python -W error -m unittest -v test_gateway
```

44件のテストがすべて成功することを確認してください。オフラインで実行され、次のポートにのみバインドされます `127.0.0.1` 上の
エフェメラルポートを使用します。 `python -m pytest -q` でも同じテストが実行されます。

| テストクラス | 基準 |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`、およびプロトコルバージョンが本文と一致し、 `tools/list` なしで `Mcp-Name` 成功すること。 |
| `McpParamTests` | 有効な `Region` アノテーション、無効なアノテーション、ヘッダーと/本文の不一致。 |
| `AuthorizationTests` | 発行者、対象者、有効期限、署名のエラーは、 (401) スコープのエラーとは別に扱われ、 (403)ヘッダーが認可に使われることはありません。 |
| `StepUpTests` | チャレンジ、同意、スコープの統合、1回の再試行、拒否、上限付き再試行、RFC 9207 `iss`. |
| `TraceTests` | プロバイダーを通じて同じトレースIDと親リンクを維持し、 `tracestate`機密性の高いバゲージは破棄します。 |
| `DroppedResponseTests` | 同じ操作キーで新しいリクエストIDを使うと、予約は1件だけ作成されます。 |
| `DemoTests` | `client.py` には、レッスンに記載された出力が表示されます。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->