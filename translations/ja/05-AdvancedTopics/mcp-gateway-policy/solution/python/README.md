# Pythonでのゲートウェイポリシー

> このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ループバック上でポリシーゲートウェイ、MCPサーバー、プロバイダースタブを起動し、
ホストクライアントがヘッダーを引き継ぎ、スコープを段階的に追加し、トレースを伝播させ、失われた書き込みを安全に再試行する様子を確認します。
まず [レッスンの概要](../../README.md) をお読みください。

## 前提条件とセットアップ

Python 3.13.17を使用します。このディレクトリで次を実行してください。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linuxでは、 `source .venv/bin/activate` を使って有効化します。
固定されている依存関係はMCP SDK 2.3.0のみです。このラボではさらに `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`と `opentelemetry-api`をインポートします。これらは
そのSDKリリースでインストールされます。

## 実行

```powershell
python -W error client.py
```

クライアントはプロバイダー、MCPサーバー、ゲートウェイを空いている
ループバックポートで起動し、ウォークスルーを1回実行して、5行のJSONを出力します。それらを
と [期待される出力](../../README.md#run-the-lab).

照らし合わせてください。スタックを起動したままにして独自のリクエストを送信するには、次を実行します。
`python gateway.py --port 8765`。ゲートウェイのURLとラボの発行者を出力し、
Ctrl+Cを押すまで実行を続けます。このディレクトリで別のターミナルを開き、ゲートウェイ用のラボトークンを発行します。
次のように送信します。

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

これを `Authorization: Bearer <token>` レッスンで説明されているルーティングヘッダーとともに送信してください。
ゲートウェイは `Origin` ヘッダーを含むリクエストをすべて拒否するため、
などのブラウザー以外のクライアントを使用してください。 `curl`.

## ファイル

| ファイル | 内容 |
| --- | --- |
| `gateway.py` | ポリシーゲートウェイ、 `running_stack()` ヘルパー、および応答破棄フォールト。 |
| `server.py` | `MCPServer` と `get_forecast` 、 `book_slot`、冪等性を備えた `BookingStore`、および `ProviderStub`. |
| `client.py` | `HostClient`：ヘッダーの引き継ぎ、制限付きの段階的スコープ追加、トレースコンテキスト、安全な再試行。 |
| `tokens.py` | ラボの発行者：HS256トークン、スコープ階層、同意、および次とのコード交換 `iss`. |
| `tracing.py` | W3C `traceparent` の解析、バゲージのフィルタリング、インメモリのスパンログ。 |
| `test_gateway.py` | 基準ごとに分類された44件のテスト。 |

## 検証

```powershell
python -W error -m unittest -v test_gateway
```

44件のテストがすべて成功することを確認します。テストはオフラインで実行され、 `127.0.0.1` のみで
一時ポートにバインドされます。 `python -m pytest -q` も同じテストを実行します。

| テストクラス | 基準 |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`およびプロトコルバージョンが本文と一致すること。 `tools/list` なしで `Mcp-Name` 成功すること。 |
| `McpParamTests` | 有効な `Region` アノテーション、無効なアノテーション、およびヘッダー/と本文の不一致。 |
| `AuthorizationTests` | 発行者、オーディエンス、有効期限、署名の各エラー (401) はスコープエラーとは別に扱われる (403)。ヘッダーが認可に使われることはありません。 |
| `StepUpTests` | チャレンジ、同意、スコープの統合、1回の再試行、拒否、回数を制限した再試行、およびRFC 9207 `iss`. |
| `TraceTests` | プロバイダーを通じて同じトレースIDと親リンクを維持し、 `tracestate`機密性の高いバゲージは破棄する。 |
| `DroppedResponseTests` | 同じ操作キーで新しいリクエストIDを使うと、予約は1件だけ作成されます。 |
| `DemoTests` | `client.py` レッスンに記載された出力を表示します。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->