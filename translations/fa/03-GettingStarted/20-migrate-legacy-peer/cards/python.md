# راهنمای مهاجرت پایتون

> این درس برای [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

از این راهنما برای انتقال سرور و کلاینت MCP پایتون از SDK نسخهٔ 1.x
(و پیش از آن، در 2025-11-25) به MCP Python SDK نسخهٔ 2.3.0 (2026-07-28)استفاده کنید. پایتون
مسیر اجرایی آزمایشگاه است. همهٔ قطعه‌کدها و ردپاهای اینجا با `mcp==2.3.0`
روی Python 3.13 اجرا شده‌اند. راهنمای رسمی
[مهاجرت به v2](https://py.sdk.modelcontextprotocol.io/migration/).

## سرور: `FastMCP` تبدیل می‌شود به `MCPServer`

در راهنما، بخش
[تغییر نام FastMCP به MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
این تغییر نام را شرح می‌دهد. بستهٔ `mcp.server.fastmcp` دیگر در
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

درون یک ابزار، `ctx.fastmcp` اکنون `ctx.mcp_server`است. در غیر این صورت، توابع شما تغییری نمی‌کنند. روی stdio، `@server.tool()`
پاسخ می‌دهد `server.run()` و برای هر درخواست
`server/discover` با نسخهٔ 2026-07-28، و همچنان `_meta` می‌پذیرد
یک `initialize` دست‌دهی از کلاینتی قدیمی‌تر. به همین دلیل یک فرایند می‌تواند
هر دو ردپای قبل و بعد را که در ادامه می‌بینید تولید کند.

## کلاینت: لایه‌بندی صریح به `Client(target)`

در نسخهٔ 1.x، سه لایه را خودتان می‌ساختید: یک انتقال، یک نشست و یک
`initialize` دست‌دهی. این لایه‌بندی همچنان در نسخهٔ 2.3.0 کار می‌کند و همچنان از نسخهٔ
2025-11-25 پشتیبانی می‌کند. آزمایشگاه به این شکل ردپای قبل را ثبت می‌کند (`capture_before` در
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

در نسخهٔ 2.3.0، `Client` هر سه لایه را مدیریت می‌کند و پروتکل را با استفاده از `mode`
([کلاینت به‌طور پیش‌فرض از mode='auto' استفاده می‌کند](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | چه چیزی ابتدا روی سیم ارسال می‌شود | در ارتباط با `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (پیش‌فرض) | `server/discover`. در پاسخ قدیمی، به `initialize`. | `2026-07-28` |
| `"2026-07-28"` | هیچ‌چیز. کلاینت نسخه را بدون کاوش می‌پذیرد. | `2026-07-28` |
| `"legacy"` | `initialize`، دقیقاً بایت‌به‌بایت مثل نسخهٔ 1.x. | `2025-11-25` |

ستون سوم، `client.protocol_version` چاپ‌شدهٔ حاصل از اجرای
قطعه‌کد با هر حالت را نشان می‌دهد. فیلد `mode` و docstring آن در
`mcp/client/client.py` L335-342 قرار دارند و `Client.__aenter__` (L452-475) بر اساس آن شاخه‌بندی می‌کند:
فراخوانی می‌کند `"legacy"` فراخوانی می‌کند `initialize`, `"auto"` ، و `negotiate_auto`فراخوانی می‌کند
فراخوانیِ نسخهٔ ثابت را `adopt` بدون کاوش انجام می‌دهد (در L467).

### دو پیش‌فرضی که باید پیش از اتکا به آن‌ها بدانید

- **`mode="auto"` تقریباً در هر خطایی به نسخهٔ جایگزین برمی‌گردد.** `negotiate_auto`
  (`mcp/client/_probe.py` در L52-114) فراخوانی می‌کند `initialize()` برای هر خطای JSON-RPC
  به‌جز خطای -32022 که در آن نسخهٔ مشترکی وجود ندارد (در L71-81). در HTTP،
  انتقال، پاسخ 401 ساده را به خطای JSON-RPC تبدیل می‌کند؛ بنابراین نبود توکن
  باعث تنزل نسخهٔ اتصال می‌شود. آزمون
  `test_sdk_auto_mode_downgrades_on_a_bare_401` این را ثبت می‌کند. آزمایشگاه،
  `negotiate()` را سخت‌گیرانه‌تر مدیریت می‌کند: خطای مجوز یا HTTP 401/یا 403 هرگز نسخه‌ای از دوره‌های پروتکل را انتخاب نمی‌کند.
  هیچ دوره‌ای را انتخاب نمی‌کند.
- **نسخهٔ ثابتی که `mode` هیچ کاوشی نمی‌فرستد.** در ارتباط با سرور قدیمی‌ای که بررسی نمی‌کند
  برای `initialize`، نخستین درخواست، درخواست واقعی شماست؛ `tools/call`و سرور قدیمی
  آن را اجرا می‌کند. SDK سپس پاسخ را رد می‌کند، چون نتیجه
  فاقد `resultType`است. آزمون
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` نشان می‌دهد
  فراخوانی پیش از آنکه کلاینت متوجه شود اجرا شده است. اگر عوارض جانبی مهم‌اند، ابتدا کاوش کنید
  با استفاده از `negotiate()` در این آزمایشگاه، یا از `mode="auto"` همراه با مدیریت احراز هویت خودتان
  استفاده کنید.

مهلت زمانی کاوش در `mode="auto"` برابر است با `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). این یک `Client` آرگومان نیست؛ بنابراین آزمایشگاه
`negotiate()` به‌جای آن از `probe_timeout` استفاده می‌کند و آزمون‌ها 0.5 ثانیه را به‌عنوان زمان مهلت می‌گذرانند.

## ردپای ثبت‌شده

در اینجا همان `get_forecast` فراخوانی را در برابر همان `modern_peer.py`، از
ردپاهای ثبت‌شده می‌بینید. خطوط با استفاده از `…`.

**قبل** (`traces/before-2025-11-25.jsonl`): یک دست‌دهی و سپس درخواست‌های ساده.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**بعد** (`traces/after-2026-07-28.jsonl`): یک کاوش و سپس هر درخواست
دارای `_meta`خود است و هر نتیجه یک `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

تغییرنام importها هیچ‌کدام از این‌ها را نشان نمی‌دهد. ردپا نشان می‌دهد: نه `initialize`، نه
`notifications/initialized`، و نسخه‌ای در هر درخواست. `prove_revision()`
در `probe_client.py` یک ردپا را می‌خواند و برای `legacy 2025-11-25` فایل اول
و برای فایل دوم `modern 2026-07-28` برمی‌گرداند.
`test_committed_traces_prove_old_and_new` این را بررسی می‌کند و
`test_fresh_captures_match_the_committed_traces` اگر ثبت جدیدی
با فایل‌های ثبت‌شده تفاوت داشته باشد، آزمون شکست می‌خورد.

## بررسی‌های SDK 2.3 `x-mcp-header` هنگام ثبت یک ابزار

صفحهٔ ابزارهای 2026-07-28 می‌گوید `x-mcp-header` «باید فقط برای
پارامترهایی با نوع‌های ابتدایی (عدد صحیح، رشته، مقدار بولی)اعمال شود. پارامترهایی با
نوع number مجاز نیستند»
([تعریف ابزارها](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
از نسخهٔ 2.3.0، SDK این شرط را هنگام ثبت ابزار اعمال می‌کند، نه زمانی که کلاینت
آن را فراخوانی می‌کند. یادداشت‌های انتشار
[نسخهٔ 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
می‌گویند `@mcp.tool()`, `add_tool`، و `Tool.from_function` باعث می‌شوند
`InvalidSignature` (در PR #3620)شود. در SDK نصب‌شده، این خطا در
`mcp/server/mcpserver/tools/base.py` L109 رخ می‌دهد و قواعد در
`mcp/shared/inbound.py` L191-232 هستند.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` این موضوع را ثابت می‌کند: `float`
پارامتر هنگام تعریف دکوراتور باعث بروز خطا می‌شود، اما همان حاشیه‌نویسی برای یک پارامتر `str`
ثبت می‌شود. اگر سرور نسخهٔ 1.x برای پارامتر سرآیند، `float`,
`str | None`فهرست یا enum حاشیه‌نویسی داشته باشد، اکنون هنگام import شکست می‌خورد. برای یک سرآیند اختیاری،
یادداشت‌های انتشار
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## تغییرنام‌های دیگری که با آن‌ها روبه‌رو می‌شوید

طبق [راهنمای مهاجرت](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` اکنون به `MCPError`
  ([تغییر نام به McpError](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` حذف شده است. از `streamable_http_client`استفاده کنید یا یک رشتهٔ
  URL به `Client`
  ([streamablehttp_client حذف‌شده](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` و `httpx-sse` با `httpx2`
  ([جایگزین می‌شوند](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- اگر گردش‌کار stdio شما به نمونه‌گیری، برانگیزش یا
  ریشه‌هایی وابسته است که سرور آغاز می‌کند، راهنما می‌گوید `mode="legacy"`را ارسال کنید. اتصال 2026-07-28
  آن‌ها را با `NoBackChannelError`.

## اجرای رونوشت مشترک

درس [هستهٔ بدون حالت](../../17-stateless-core/README.md) یک
[رونوشت روی سیم](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) دارد که سرور هر
زبان باید دوباره اجرا کند. از
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

انتظار می‌رود `Ran 1 test` و `OK`. این نتیجه برای این راهنما مشاهده شد.

سپس مجموعهٔ آزمون این آزمایشگاه را از
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (اجرا کنید تا
[README آن را ببینید](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

انتظار می‌رود `Ran 20 tests` و `OK`.

بازگردید به [نمای کلی درس](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->