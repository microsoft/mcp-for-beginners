# Python منتقلی کارڈ

> اس سبق کا ہدف ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اس کارڈ کی مدد سے Python کے MCP سرور اور کلائنٹ کو SDK 1.x سے منتقل کریں
(2025-11-25 اور اس سے پہلے) MCP Python SDK 2.3.0 پر (2026-07-28). Python اس
لیب کا قابلِ اجرا ٹریک ہے۔ یہاں کے ہر ٹکڑے اور ٹریس کو `mcp==2.3.0`
کے ساتھ Python 3.13 پر چلایا گیا۔ سرکاری رہنما یہ ہے
[v2 پر منتقلی](https://py.sdk.modelcontextprotocol.io/migration/).

## سرور: `FastMCP` بن جاتا ہے `MCPServer`

رہنما کا
[FastMCP کا نام بدل کر MCPServer رکھا گیا](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
حصہ نام کی تبدیلی بتاتا ہے۔ `mcp.server.fastmcp` پیکیج اب موجود نہیں ہے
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

کسی ٹول کے اندر، `ctx.fastmcp` اب یہ ہے `ctx.mcp_server`۔ باقی آپ کے `@server.tool()`
فنکشنز میں کوئی تبدیلی نہیں ہوتی۔ stdio پر، `server.run()` جواب دیتا ہے
`server/discover` اور ہر درخواست کے لیے `_meta` 2026-07-28 کے لیے، اور اب بھی قبول کرتا ہے
ایک `initialize` کسی پرانے کلائنٹ سے مصافحہ۔ اسی لیے ایک ہی عمل ذیل کے پہلے اور بعد کے دونوں ٹریس
تیار کر سکتا ہے۔

## کلائنٹ: واضح تہہ بندی بن جاتی ہے `Client(target)`

1.x میں، آپ نے تین تہیں خود بنائی تھیں: ایک ٹرانسپورٹ، ایک سیشن، اور ایک
`initialize` مصافحہ۔ یہ تہہ بندی اب بھی 2.3.0 پر چلتی ہے، اور اب بھی یہ پروٹوکول استعمال کرتی ہے
2025-11-25۔ اسی طرح لیب پہلے والا ٹریس حاصل کرتی ہے (`capture_before` میں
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

2.3.0 میں، `Client` تینوں تہوں کا انتظام کرتا ہے اور پروٹوکول منتخب کرتا ہے `mode`
([کلائنٹ بطور ڈیفالٹ mode='auto' استعمال کرتا ہے](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | سب سے پہلے کیا چیز بھیجی جاتی ہے | کے مقابلے میں `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (طے شدہ) | `server/discover`۔ پرانے طرز کا جواب ملنے پر، یہ واپس `initialize`. | `2026-07-28` |
| `"2026-07-28"` | کچھ نہیں۔ کلائنٹ بغیر کسی آزمائشی پیغام کے ورژن اپنا لیتا ہے۔ | `2026-07-28` |
| `"legacy"` | `initialize`، بالکل 1.x کی طرح، بائٹ بہ بائٹ۔ | `2025-11-25` |

تیسرا کالم وہ پرنٹ شدہ `client.protocol_version` ہے جو
ہر موڈ کے ساتھ ٹکڑا چلانے سے حاصل ہوتا ہے۔ `mode` فیلڈ اور اس کی ڈاک اسٹرنگ یہاں ہیں
`mcp/client/client.py` L335-342، جبکہ `Client.__aenter__` (L452-475) اس پر برانچ کرتے ہیں:
اسے `"legacy"` کال کرتا ہے `initialize`, `"auto"` کال کرتا ہے `negotiate_auto`، اور ایک
مقررہ ورژن کال کرتا ہے `adopt` بغیر کسی آزمائشی پیغام کے (L467).

### ان ڈیفالٹس کو جان لیں، ان پر بھروسا کرنے سے پہلے

- **`mode="auto"` تقریباً ہر خرابی کی صورت میں واپس چلا جاتا ہے.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) کال کرتا ہے `initialize()` ہر JSON-RPC
  خرابی کے لیے، سوائے اس -32022 خرابی کے جس میں کوئی مشترک ورژن نہ ہو (L71-81). HTTP پر،
  ٹرانسپورٹ سادہ 401 کو JSON-RPC خرابی میں بدل دیتا ہے، اس لیے غائب ٹوکن
  کنکشن کو گھٹا دیتا ہے۔ ٹیسٹ اسے
  `test_sdk_auto_mode_downgrades_on_a_bare_401` ریکارڈ کرتا ہے۔ لیب کا
  `negotiate()` زیادہ سخت ہے: اجازت کی خرابی یا HTTP 401/403 کبھی بھی کسی دور کا انتخاب نہیں کرتا
  ۔
- **مقررہ ورژن `mode` کوئی آزمائشی پیغام نہیں بھیجتا.** ایسے پرانے سرور کے مقابلے میں جو
  کی `initialize`جانچ نہیں کرتا، پہلی درخواست آپ کی اصل `tools/call`درخواست ہوتی ہے، اور پرانا
  سرور اسے چلاتا ہے۔ SDK بعد میں جواب مسترد کر دیتا ہے، کیونکہ نتیجے میں
  کوئی `resultType`نہیں ہوتا۔ ٹیسٹ
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` دکھاتا ہے
  کہ کلائنٹ کو پتا چلنے سے پہلے کال چل چکی تھی۔ اگر ضمنی اثرات اہم ہیں تو پہلے آزمائشی پیغام بھیجیں
  کے ساتھ `negotiate()` اس لیب میں، یا استعمال کریں `mode="auto"` اپنی توثیق
  کو سنبھالنے کے لیے۔

میں آزمائشی پیغام کا ٹائم آؤٹ `mode="auto"` ہے `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)۔ یہ `Client` آرگیومنٹ نہیں ہے، اس لیے لیب کا
`negotiate()` استعمال کرتا ہے `probe_timeout` ، اور ٹیسٹوں میں 0.5 سیکنڈ دیے جاتے ہیں۔

## ریکارڈ شدہ ٹریس

یہی `get_forecast` کال اسی `modern_peer.py`کے مقابلے میں،
جمع شدہ ٹریسز سے ہے۔ سطروں کو `…`.

**پہلے** (`traces/before-2025-11-25.jsonl`)کے ذریعے مختصر کیا گیا ہے: ایک مصافحہ، پھر سادہ درخواستیں۔

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**بعد** (`traces/after-2026-07-28.jsonl`)میں: ایک آزمائشی پیغام، پھر ہر درخواست
اپنا `_meta`لے کر جاتی ہے، اور ہر نتیجے میں ایک `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

شامل ہوتا ہے۔ صرف درآمدات کے نام بدلنے سے یہ بات نظر نہیں آتی۔ ٹریس سے ظاہر ہوتا ہے: نہ کوئی `initialize`، نہ کوئی
`notifications/initialized`، اور ہر درخواست میں ایک ورژن۔ `prove_revision()`
میں `probe_client.py` ٹریس پڑھتا ہے اور `legacy 2025-11-25` لوٹاتا ہے، جو
پہلی فائل کے لیے اور `modern 2026-07-28` دوسری فائل کے لیے ہے۔
`test_committed_traces_prove_old_and_new` اس کی جانچ کرتا ہے، اور
`test_fresh_captures_match_the_committed_traces` ناکام ہوتا ہے اگر کوئی نئی گرفت
جمع شدہ فائلوں سے مختلف ہو۔

## SDK 2.3 کی جانچیں `x-mcp-header` ٹول رجسٹر کرتے وقت

2026-07-28 کے ٹولز کا صفحہ کہتا ہے `x-mcp-header` "صرف ان
پیرامیٹرز پر لاگو ہونا چاہیے جن کی اقسام بنیادی ہوں (integer، string، boolean)۔ جن پیرامیٹرز کی
قسم number ہو، ان کی اجازت نہیں"
([ٹول کی تعریفیں](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 سے SDK اس شرط کا نفاذ ٹول رجسٹر کرتے وقت کرتا ہے، نہ کہ جب کوئی کلائنٹ
اسے کال کرتا ہے۔
[2.3.0 کے اجرا کے نوٹس](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
کہتے ہیں `@mcp.tool()`, `add_tool`، اور `Tool.from_function` اٹھاتے ہیں
`InvalidSignature` (PR #3620)۔ نصب شدہ SDK میں، یہ raise یہاں ہے
`mcp/server/mcpserver/tools/base.py` L109 پر، اور قواعد یہاں ہیں
`mcp/shared/inbound.py` L191-232 پر۔

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` اسے ثابت کرتا ہے: `float`
پیرامیٹر ڈیکوریٹر پر خرابی دیتا ہے، جبکہ اسی annotation کے ساتھ `str`
پیرامیٹر رجسٹر ہو جاتا ہے۔ اگر 1.x سرور میں کسی `float`,
`str | None`، فہرست، یا enum پیرامیٹر پر header annotation تھی، تو اب درآمد کے وقت خرابی آئے گی۔ اختیاری
header کے لیے، اجرا کے نوٹس یہ دیتے ہیں
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## دیگر نام کی تبدیلیاں جن سے آپ کا واسطہ پڑے گا

اس سے [منتقلی کی رہنما](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` اب یہ ہے `MCPError`
  ([McpError کا نام بدل دیا گیا](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` ہٹا دیا گیا ہے۔ استعمال کریں `streamable_http_client`، یا ایک
  URL string بطور `Client`
  ([streamablehttp_client ہٹایا گیا](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` اور `httpx-sse` کی جگہ اب یہ استعمال ہوتے ہیں `httpx2`
  ([httpx2 کی تبدیلی](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- اگر آپ کا stdio ورک فلو سرور کی جانب سے شروع کیے گئے sampling، elicitation، یا
  roots پر منحصر ہے، تو رہنما کہتی ہے کہ یہ پاس کریں `mode="legacy"`۔ 2026-07-28 کا کنکشن
  انہیں مسترد کرتا ہے، اور `NoBackChannelError`.

## مشترکہ ٹرانسکرپٹ چلائیں

اس [بے حالت بنیادی سبق](../../17-stateless-core/README.md) میں ایک
[وائر ٹرانسکرپٹ ہے](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) جسے ہر
زبان کے سرور کو دوبارہ چلانا ہوگا۔ یہاں سے
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

توقع کریں `Ran 1 test` اور `OK`۔ یہ نتیجہ اس کارڈ کے لیے مشاہدہ کیا گیا تھا۔

پھر اس لیب کا ٹیسٹ سوٹ یہاں سے چلائیں
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (اس کا
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

توقع کریں `Ran 20 tests` اور `OK`.

اس پر واپس جائیں [سبق کا جائزہ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->