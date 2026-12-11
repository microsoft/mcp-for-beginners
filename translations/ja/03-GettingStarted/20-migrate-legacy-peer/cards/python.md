# Python移行カード

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このカードを使って、Python製のMCPサーバーとクライアントをSDK 1.xから移行します
(2025-11-25以前) MCP Python SDK 2.3.0へ (2026-07-28)。Pythonは
ラボで実行可能なトラックです。ここにあるすべてのスニペットとトレースは `mcp==2.3.0`
Python 3.13で実行しました。公式ガイドは
[v2への移行](https://py.sdk.modelcontextprotocol.io/migration/).

## サーバー: `FastMCP` になります `MCPServer`

ガイドの
[FastMCPからMCPServerへの名称変更](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
のセクションで名称変更が説明されています。 `mcp.server.fastmcp` ではパッケージがなくなりました。
2.3.0.

```python
# Before: SDK 1.x
from mcp.server.fastmcp import FastMCP

server = FastMCP("modern-weather")
```

```python
# After: SDK 2.3.0 (solution/python/modern_peer.py)
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ツール内では、 `ctx.fastmcp` に変わりました `ctx.mcp_server`。 `@server.tool()`
関数自体はそれ以外変わりません。stdioでは、 `server.run()` が
`server/discover` そしてリクエストごとの `_meta` 2026-07-28に対応し、引き続き
古いクライアントからの `initialize` ハンドシェイクを受け付けます。そのため、1つのプロセスで
以下の移行前後のトレースを両方生成できます。

## クライアント: 明示的なレイヤリングから `Client(target)`

1.xでは、トランスポート、セッション、
`initialize` ハンドシェイクという3つのレイヤーを自分で構築していました。このレイヤリングは2.3.0でも引き続き動作し、
2025-11-25にも対応します。これが、ラボで移行前のトレースを取得する方法です (`capture_before` の
`probe_client.py`).

```python
# Before: explicit transport, session, and handshake
from mcp import ClientSession, StdioServerParameters, stdio_client

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        init = await session.initialize()  # always 2025-11-25 here
        result = await session.call_tool("get_forecast", {"city": "Seattle"})
```

2.3.0では、 `Client` が3つのレイヤーすべてを担い、 `mode`
([クライアントのデフォルトはmode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | 最初にワイヤー上で送信されるもの | 相手が `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (デフォルトの場合) | `server/discover`。レガシーな応答の場合は、フォールバックして `initialize`. | `2026-07-28` |
| `"2026-07-28"` | 何もありません。クライアントはプローブなしでバージョンを採用します。 | `2026-07-28` |
| `"legacy"` | `initialize`、1.xとバイト単位で同一です。 | `2025-11-25` |

3列目は、各モードで `client.protocol_version` を実行したときに出力される
スニペットの `mode` フィールドとそのdocstringは
`mcp/client/client.py` L335-342にあり、 `Client.__aenter__` (L452-475の分岐では) これに基づいて処理します:
これを呼び出し、 `"legacy"` を呼び出し、 `initialize`, `"auto"` を呼び出し、 `negotiate_auto`、そして
を固定すると、 `adopt` プローブなしで呼び出します (L467).

### デフォルトに頼る前に知っておくべき2つのこと

- **`mode="auto"` はほぼあらゆるエラーでフォールバックします.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) は、 `initialize()` に対して、
  相互に利用可能なバージョンがない場合の-32022を除くすべてのJSON-RPCエラーで呼び出されます (L71-81)。HTTP経由では、
  トランスポートが単独の401をJSON-RPCエラーに変換するため、トークンがないと
  接続がダウングレードされます。テストでは
  `test_sdk_auto_mode_downgrades_on_a_bare_401` それを記録します。ラボの
  `negotiate()` はより厳格で、権限エラーやHTTP 401/403が発生しても、
  の時代は選択されません。
- **固定された `mode` はプローブを送信しません.** チェックしない古いサーバーに対しては、
  の `initialize`最初のリクエストが実際の `tools/call`となり、古い
  サーバーはそれを実行します。結果に
  がないため、SDKはその後で応答を拒否します `resultType`。テストは
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 呼び出しが実行されてから、クライアントが気づくことを示しています。副作用が問題になる場合は、まず
  をプローブするか
  を使ってください `negotiate()` このラボでは、または `mode="auto"` 独自の認証
  処理を用意してください。

のプローブタイムアウトは `mode="auto"` です `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)。これは `Client` 引数ではないため、ラボの
`negotiate()` は代わりに `probe_timeout` を受け取り、テストでは0.5秒を渡します。

## 取得したトレース

同じ `get_forecast` 呼び出しを、同じ `modern_peer.py`に対して実行した結果を、
コミット済みのトレースから見てみましょう。行は `…`.

<strong>移行前</strong> (`traces/before-2025-11-25.jsonl`): ハンドシェイクの後、ペイロードだけのリクエスト。

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

<strong>移行後</strong> (`traces/after-2026-07-28.jsonl`): 1回のプローブの後、すべてのリクエストに
独自の `_meta`が含まれ、すべての結果に `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

名称変更されたインポートだけでは、これらは分かりません。トレースを見ると、 `initialize`も
`notifications/initialized`もなく、すべてのリクエストにバージョンが含まれています。 `prove_revision()`
の `probe_client.py` はトレースを読み込み、 `legacy 2025-11-25` を返します。
1つ目のファイルには `modern 2026-07-28` を、2つ目のファイルには
`test_committed_traces_prove_old_and_new` を返します。
`test_fresh_captures_match_the_committed_traces` はこれを検査し、新しいキャプチャが
コミット済みのファイルと異なる場合に失敗します。

## SDK 2.3のチェック `x-mcp-header` ツールを登録するとき

2026-07-28のツールページには、次のようにあります。 `x-mcp-header` 「適用できるのは
プリミティブ型のパラメーター (integer、string、boolean)のみです。
型がnumberのパラメーターは許可されません」
([ツール定義](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0以降、SDKはクライアントが
呼び出したときではなく、ツール登録時にこれを適用します。
[2.3.0のリリースノート](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
には、 `@mcp.tool()`, `add_tool`そして `Tool.from_function` が発生することが
`InvalidSignature` (PR #3620)に記されています。インストール済みのSDKでは、raiseは
`mcp/server/mcpserver/tools/base.py` L109にあり、ルールは
`mcp/shared/inbound.py` L191-232にあります。

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` で確認できます。デコレーターでは `float`
パラメーターが例外を発生させますが、同じアノテーションを `str`
パラメーターに付けると登録できます。1.xのサーバーでヘッダーアノテーションが `float`,
`str | None`、リスト、または列挙型のパラメーターに付いていた場合、インポート時にエラーになります。
省略可能なヘッダーについては、リリースノートに
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## その他、遭遇する名称変更

から [移行ガイド](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` は現在 `MCPError`
  ([McpErrorという名称に変更](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` は削除されました。代わりに `streamable_http_client`を使うか、
  にURL文字列を渡してください `Client`
  ([streamablehttp_client 削除されました](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` および `httpx-sse` は次のものに置き換えられます `httpx2`
  ([httpx2への置き換え](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- stdioのワークフローで、サーバー起点のサンプリング、エリシテーション、または
  ルートに依存している場合、ガイドでは `mode="legacy"`を渡すよう説明されています。2026-07-28の接続では
  それらが拒否されます `NoBackChannelError`.

## 共有トランスクリプトを実行する

この [ステートレスコアのレッスン](../../17-stateless-core/README.md) には1つの
[ワイヤートランスクリプト](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) があり、すべての
言語のサーバーがこれを再現する必要があります。
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

次を期待してください `Ran 1 test` および `OK`。この結果は、このカードで確認済みです。

次に、このラボのテストスイートを
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (から実行し、
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

次を期待してください `Ran 20 tests` および `OK`.

に戻る [レッスンの概要](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->