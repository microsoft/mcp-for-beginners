# Python移行ガイド

> このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このガイドを使って、Python製のMCPサーバーとクライアントをSDK 1.xから
(2025-11-25以前) MCP Python SDK 2.3.0 (2026-07-28)へ移行します。Pythonは
ラボで実行するトラックです。ここにあるすべてのスニペットとトレースは、 `mcp==2.3.0`
を使い、Python 3.13で実行しました。公式ガイドは
[v2への移行](https://py.sdk.modelcontextprotocol.io/migration/).

## サーバー： `FastMCP` になります `MCPServer`

ガイドの
[FastMCPからMCPServerへの名称変更](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
セクションに名称変更が記載されています。 `mcp.server.fastmcp` パッケージは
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

ツール内では、 `ctx.fastmcp` になりました `ctx.mcp_server`。それ以外、 `@server.tool()`
関数に変更はありません。stdioでは、 `server.run()` が
`server/discover` とリクエストごとの `_meta` に応答します。2026-07-28向けで、引き続き
古いクライアントとの `initialize` ハンドシェイクを受け付けます。そのため、1つのプロセスで以下の移行前後両方のトレースを
生成できます。

## クライアント：明示的なレイヤー構成から `Client(target)`

1.xでは、トランスポート、セッション、
`initialize` ハンドシェイクの3つのレイヤーを自分で構築していました。この構成は2.3.0でも引き続き動作し、
2025-11-25を使用します。ラボではこのようにして移行前のトレースを (`capture_before` で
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

| `mode` | 最初にワイヤー上を流れるもの | に対して `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (デフォルト) | `server/discover`です。レガシーな応答の場合は、フォールバックして `initialize`. | `2026-07-28` |
| `"2026-07-28"` | 何もありません。クライアントはプローブなしでバージョンを採用します。 | `2026-07-28` |
| `"legacy"` | `initialize`。バイト単位で1.xと同じです。 | `2025-11-25` |

3列目は、 `client.protocol_version` を実行して出力された
値です。各モードでスニペットを実行しています。 `mode` フィールドとそのdocstringは
`mcp/client/client.py` L335-342にあり、 `Client.__aenter__` (L452-475) の分岐で
判定します： `"legacy"` を呼び出し、 `initialize`, `"auto"` を呼び出します `negotiate_auto`。また、
を固定すると `adopt` プローブなしで (L467).

### 依存する前に知っておくべき2つのデフォルト

- **`mode="auto"` は、ほぼあらゆるエラーでフォールバックします.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114では) が、相互に利用可能なバージョンがない-32022を除くすべてのJSON-RPC `initialize()` エラーに対して
  呼び出されます (L71-81。)HTTPでは、
  トランスポートが認証情報のない401をJSON-RPCエラーに変換するため、トークンがないと
  接続がダウングレードされます。テストではそれを
  `test_sdk_auto_mode_downgrades_on_a_bare_401` 記録します。ラボの
  `negotiate()` はより厳格で、権限エラーやHTTP 401/403では決して
  時代を選択しません。
- **固定された `mode` はプローブを送信しません.** 対処が
  ない古いサーバーでは、最初のリクエストは実際の `initialize`であり、古い `tools/call`サーバーがそれを実行します。その後、結果に
  が
  含まれていないため、SDKは応答を拒否します。テストでは `resultType`そのことが
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 示されています。クライアントが気づく前に呼び出しが実行されます。副作用が問題になる場合は、まず
  このラボでは
  を使ってプローブするか、独自の認証 `negotiate()` を使ってください。 `mode="auto"` 処理。
  」

のプローブタイムアウトは `mode="auto"` です `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)。これは `Client` 引数ではないため、ラボでは
`negotiate()` 代わりに `probe_timeout` を使用し、テストでは0.5秒を渡します。

## 記録されたトレース

同じ `get_forecast` 呼び出しを同じ `modern_peer.py`に対して実行した結果を、
コミット済みのトレースから見てみましょう。行は `…`.

<strong>でトリミングしています</strong> (`traces/before-2025-11-25.jsonl`)：ハンドシェイクの後に、ヘッダーのないリクエストが続きます。

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

<strong>移行後</strong> (`traces/after-2026-07-28.jsonl`)：プローブを1回行い、その後のすべてのリクエストに
それぞれ独自の `_meta`が含まれ、各結果には `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

名称変更されたインポートからは、こうした違いはわかりません。トレースを見ると、 `initialize`も
`notifications/initialized`もなく、すべてのリクエストにバージョンが含まれています。 `prove_revision()`
は `probe_client.py` トレースを読み込み、 `legacy 2025-11-25` を返します。
1つ目のファイルには `modern 2026-07-28` 、2つ目には
`test_committed_traces_prove_old_and_new` が含まれます。
`test_fresh_captures_match_the_committed_traces` がそれを検証し、新しいキャプチャが
コミット済みファイルと異なる場合は失敗します。

## SDK 2.3のチェック： `x-mcp-header` ツールを登録するとき

2026-07-28版のtoolsページには、次のように記載されています `x-mcp-header` 「適用できるのは、
プリミティブ型の (integer、string、boolean)のパラメーターのみです。
type numberのパラメーターは許可されません」
([ツール定義](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0では、クライアントが
呼び出すときではなく、ツールを登録するときにSDKがこれを強制します。
[2.3.0のリリースノート](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
には `@mcp.tool()`, `add_tool`と記載されており、 `Tool.from_function` を発生させる
`InvalidSignature` (PR #3620)です。インストール済みSDKでは、例外の発生箇所は
`mcp/server/mcpserver/tools/base.py` L109で、ルールは
`mcp/shared/inbound.py` L191-232にあります。

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` で確認できます。 `float`
パラメーターはデコレーターで例外を発生させますが、同じ注釈を付けた `str`
パラメーターは登録できます。1.xサーバーでヘッダー注釈が付いた `float`,
`str | None`、list、またはenum型のパラメーターを使っていた場合、インポート時にエラーになります。
オプションのヘッダーについては、リリースノートに
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## その他の変更される名称

から [移行ガイド](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` は `MCPError`
  ([McpErrorに名称変更](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` は削除されました。代わりに `streamable_http_client`を使うか、
  にURL文字列を渡します `Client`
  ([streamablehttp_client は削除されました](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` と `httpx-sse` は次のものに置き換えられます `httpx2`
  ([httpx2への切り替え](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- stdioのワークフローで、サーバー起点のサンプリング、エリシテーション、または
  rootsに依存している場合、ガイドでは `mode="legacy"`を渡すよう記載されています。2026-07-28の接続は
  を返して拒否します。 `NoBackChannelError`.

## 共有トランスクリプトを実行する

この [ステートレスコアのレッスン](../../17-stateless-core/README.md) には
[ワイヤートランスクリプト](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) があり、各
言語のサーバーで再生する必要があります。
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

次を予期します `Ran 1 test` および `OK`。この結果は、このガイドで確認したものです。

次に、このラボのテストスイートを次の場所から実行します：
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (その
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

次を予期します `Ran 20 tests` および `OK`.

に戻る [レッスンの概要](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->