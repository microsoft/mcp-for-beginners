# כרטיס מעבר ל-Python

> השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

היעזרו בכרטיס הזה כדי להעביר שרת ולקוח MCP של Python מ-SDK 1.x
(2025-11-25 ומוקדם יותר) אל MCP Python SDK 2.3.0 (2026-07-28). Python הוא המסלול הניתן להרצה של המעבדה. כל קטעי הקוד והעקבות כאן הורצו עם
המעבדה הניתן להרצה. כל קטעי הקוד והעקבות כאן הורצו עם `mcp==2.3.0`
ב-Python 3.13. המדריך הרשמי הוא
[מעבר ל-v2](https://py.sdk.modelcontextprotocol.io/migration/).

## שרת: `FastMCP` הופך ל- `MCPServer`

המדריך כולל את
[FastMCP שונה לשם MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
הסעיף מציג את שינוי השם. החבילה `mcp.server.fastmcp` אינה קיימת עוד ב-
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

בתוך כלי, `ctx.fastmcp` הוא כעת `ctx.mcp_server`. הפונקציות שלכם `@server.tool()`
אינן משתנות מעבר לכך. ב-stdio, `server.run()` משיב
`server/discover` ולכל בקשה `_meta` עבור 2026-07-28, והוא עדיין מקבל
לחיצת יד `initialize` מלקוח ישן יותר. לכן תהליך אחד יכול
להפיק גם את העקבות שלפני השינוי וגם את אלה שאחריו, המוצגים בהמשך.

## לקוח: שכבות מפורשות הופכות ל- `Client(target)`

ב-1.x, בניתם בעצמכם שלוש שכבות: תעבורה, הפעלה ו-
`initialize` לחיצת יד. השכבות האלה עדיין פועלות ב-2.3.0, והיא עדיין משתמשת ב-
2025-11-25. כך המעבדה לוכדת את העקבה שלפני השינוי (`capture_before` ב-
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

ב-2.3.0, `Client` אחראי לכל שלוש השכבות ובוחר את הפרוטוקול באמצעות `mode`
([ברירת המחדל של הלקוח היא mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | מה נשלח תחילה על החוט | מול `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (ברירת מחדל) | `server/discover`. אם מתקבלת תשובה מדור קודם, חוזר ל- `initialize`. | `2026-07-28` |
| `"2026-07-28"` | שום דבר. הלקוח מאמץ את הגרסה בלי לבצע בדיקה מקדימה. | `2026-07-28` |
| `"legacy"` | `initialize`, בית אחר בית, בדיוק כמו ב-1.x. | `2025-11-25` |

העמודה השלישית היא הפלט המודפס `client.protocol_version` מהרצת
קטע הקוד בכל מצב. השדה `mode` והתיעוד שלו נמצאים ב-
`mcp/client/client.py` L335-342, והענפים `Client.__aenter__` (L452-475) מתבססים עליו:
קורא ל- `"legacy"` קורא ל- `initialize`, `"auto"` קורא ל- `negotiate_auto`, ו-
במצב נעול קורא ל- `adopt` בלי בדיקה מקדימה (L467).

### שתי ברירות מחדל שכדאי להכיר לפני שמסתמכים עליהן

- **`mode="auto"` חוזר לגרסה קודמת כמעט בכל שגיאה.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) קורא ל- `initialize()` עבור כל שגיאת JSON-RPC
  למעט ‎-32022 כשאין גרסה משותפת (L71-81). דרך HTTP, ה-
  תעבורה הופכת 401 חשוף לשגיאת JSON-RPC, כך שאסימון חסר
  מוביל לירידה לגרסה ישנה יותר של החיבור. הבדיקה
  `test_sdk_auto_mode_downgrades_on_a_bare_401` מתעדת זאת. ה-
  `negotiate()` מחמיר יותר: שגיאת הרשאה או HTTP 401/403 לעולם לא בוחרים
  דור.
- **מצב נעול `mode` אינו שולח בדיקה מקדימה.** מול שרת ישן שאינו בודק
  את `initialize`, הבקשה הראשונה היא הבקשה האמיתית שלכם, כלומר `tools/call`, והשרת הישן
  מריץ אותה. ה-SDK דוחה את התשובה לאחר מכן, מכיוון שהתוצאה אינה כוללת
  את `resultType`. הבדיקה
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` מראה
  שהקריאה רצה לפני שהלקוח הבחין בכך. אם תופעות הלוואי חשובות, בצעו בדיקה מקדימה
  באמצעות `negotiate()` במעבדה הזאת, או השתמשו ב- `mode="auto"` עם טיפול אימות משלכם
  .

זמן הקצאת הזמן לבדיקה המקדימה ב- `mode="auto"` הוא `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). הוא אינו `Client` ארגומנט, ולכן ה-
`negotiate()` משתמש ב- `probe_timeout` במקום זאת, והבדיקות מעבירות 0.5 שניות.

## העקבה שנלכדה

הנה אותה `get_forecast` קריאה מול אותו `modern_peer.py`, מתוך
העקבות שנשמרו במאגר. השורות מקוצרות באמצעות `…`.

**לפני** (`traces/before-2025-11-25.jsonl`): לחיצת יד, ואחריה בקשות חשופות.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**אחרי** (`traces/after-2026-07-28.jsonl`): בדיקה מקדימה אחת, ואחריה כל בקשה
נושאת בעצמה את `_meta`, ולכל תוצאה יש `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

ייבוא בשמות החדשים לא חושף דבר מכל זה. העקבה כן: אין `initialize`, אין
`notifications/initialized`, ויש גרסה בכל בקשה. `prove_revision()`
ב- `probe_client.py` קורא עקבה ומחזיר `legacy 2025-11-25` עבור
הקובץ הראשון ו- `modern 2026-07-28` עבור הקובץ השני.
`test_committed_traces_prove_old_and_new` בודק זאת, ו-
`test_fresh_captures_match_the_committed_traces` נכשל אם לכידה חדשה
שונה מהקבצים שנשמרו במאגר.

## בדיקות SDK 2.3 `x-mcp-header` בעת רישום כלי

דף הכלים של 2026-07-28 קובע `x-mcp-header` "יש להחיל רק על
פרמטרים מטיפוסים פרימיטיביים (מספר שלם, מחרוזת, ערך בוליאני). פרמטרים מטיפוס
number אינם מותרים"
([הגדרות הכלים](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
החל מ-2.3.0, ה-SDK אוכף זאת בעת רישום הכלי, ולא כשהלקוח
קורא לו. הערות
[הגרסה 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
מציינות `@mcp.tool()`, `add_tool`, ו- `Tool.from_function` מעלים
`InvalidSignature` (PR #3620). ב-SDK המותקן, ההעלאה נמצאת ב-
`mcp/server/mcpserver/tools/base.py` L109, והכללים נמצאים ב-
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` מוכיח זאת: פרמטר ה- `float`
גורם להעלאה כבר בעת הפעלת הדקורטור, בעוד שאותה הערה על פרמטר `str`
נרשם. אם לשרת 1.x הייתה הערת כותרת על פרמטר מסוג `float`,
`str | None`, רשימה או enum, הייבוא שלו נכשל כעת. עבור כותרת
אופציונלית, הערות הגרסה מציגות
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## שינויי שמות נוספים שתיתקלו בהם

ב- [מדריך המעבר](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` הופך ל- `MCPError`
  ([שמו של McpError שונה](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` הוסר. השתמשו ב- `streamable_http_client`, או העבירו מחרוזת
  URL אל `Client`
  ([streamablehttp_client הוסר](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` ו- `httpx-sse` מוחלפים ב- `httpx2`
  ([החלפה ל-httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- אם תהליך העבודה שלכם עם stdio מסתמך על דגימה, בקשת מידע או
  שורשים ביוזמת השרת, המדריך אומר להעביר `mode="legacy"`. חיבור מתאריך 2026-07-28
  דוחה אותם עם `NoBackChannelError`.

## הריצו את התמליל המשותף

ל- [שיעור הליבה ללא מצב](../../17-stateless-core/README.md) יש
[תמליל חוט](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) שכל שרת של
שפה חייב לנגן מחדש. מתוך
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

צפו ל- `Ran 1 test` ול- `OK`. התוצאה הזאת נצפתה עבור הכרטיס הזה.

לאחר מכן הריצו את חבילת הבדיקות של המעבדה הזאת מתוך
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (כדי לעיין ב-
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

צפו ל- `Ran 20 tests` ול- `OK`.

חזרו אל [סקירת השיעור](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->