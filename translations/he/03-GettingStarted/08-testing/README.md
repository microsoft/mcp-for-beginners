# בדיקה וניפוי באגים

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** בינונית. **הערכת זמן:** 45–90 דקות, לא כולל הכנות.
**דרישה מקדימה:** [Inspector](../13-mcp-inspector/README.md) ואת האבטחה
השלב שמתואר ב [מסלול הלמידה](../README.md#your-learning-path).

**מסלול:**
[הקודם: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[הבא: פריסה](../09-deployment/README.md).

לפני שתתחילו לבדוק את שרת ה-MCP שלכם, חשוב להכיר את הכלים הזמינים ואת שיטות העבודה המומלצות לניפוי באגים. בדיקות יעילות מוודאות שהשרת מתנהג כמצופה ועוזרות לזהות ולפתור בעיות במהירות. בסעיף הבא מפורטות גישות מומלצות לאימות מימוש ה-MCP שלכם.

## סקירה כללית

בשיעור הזה נלמד כיצד לבחור את גישת הבדיקה המתאימה ואת כלי הבדיקה היעיל ביותר.

שער הבדיקות [הנעול במעלה הזרם](../../.github/conformance/README.md) כולל כעת בדיקות של
שני התפקידים: 37 תרחישי שרת נדרשים ו-32 תרחישי לקוח נדרשים של Python SDK,
לצד בקרות שליליות וראיות תעבורה שנשמרות. משימת שרת שעוברת
בהתחשב בקו הבסיס עדיין מדווחת על הכשלים הידועים שלה; היא אינה מעבר נקי של
בדיקות התאימות. לשער הלקוח אין קו בסיס של כשלים, והחריג המתועד שלו עבור
דמה מדור קודם אינו ראיה לתעבורה מיולי.

## יעדי למידה

בסוף השיעור תוכלו:

- לתאר גישות שונות לבדיקה.
- להשתמש בכלים שונים כדי לבדוק את הקוד שלכם ביעילות.


## בדיקת שרתי MCP

MCP מספק כלים שיעזרו לכם לבדוק את השרתים שלכם ולנפות בהם באגים:

- **MCP Inspector**: כלי שורת פקודה שאפשר להפעיל הן ככלי CLI והן ככלי חזותי.
- **בדיקה ידנית**: אפשר להשתמש בכלי כמו curl לשליחת בקשות אינטרנט, אך יתאים כל כלי שמסוגל לשלוח בקשות HTTP.
- **בדיקות יחידה**: אפשר להשתמש במסגרת הבדיקות המועדפת עליכם כדי לבדוק את התכונות של השרת ושל הלקוח.

### שימוש ב-MCP Inspector

Inspector נבנה באמצעות Node.js. הפקודה `npx` יכולה להוריד חבילה
אם היא עדיין אינה זמינה מקומית; npm עשוי לשמור את החבילה שהורדה במטמון.

הכלי [MCP Inspector](https://github.com/modelcontextprotocol/inspector) עוזר לכם:

- **לגלות את יכולות השרת**: לזהות באופן אוטומטי משאבים, כלים והנחיות זמינים
- **לבדוק הפעלת כלים**: לנסות פרמטרים שונים ולראות את התגובות בזמן אמת
- **להציג מטא-נתונים של השרת**: לבחון את פרטי השרת, הסכימות והתצורות

בנו את שרת ה-TypeScript הראשון [שלכם](../01-first-server/solution/typescript/README.md)
והריצו את הפקודה הבאה מהתיקייה שלו:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

הפקודה מפעילה את Inspector ואת השרת המקומי שנבחר. היכנסו לקישור
שמוצג כדי לפתוח את ממשק האינטרנט, בחרו את דור הפרוטוקול המודרני ו
התחברו כדי לבדוק את הכלים, המשאבים וההנחיות של השרת.

בתמונה הבאה מוצג Inspector 0.10.2 לפני חיבור של שרת מקומי;
הממשק הנוכחי עשוי להיות שונה.

![גרסה קודמת של Inspector המציגה שרת Node stdio מנותק.](../../../../translated_images/he/connect.141db0b2bd05f096.webp)

אפשר גם להפעיל את הכלי במצב CLI, ובמקרה כזה מוסיפים `--cli` מאפיין.

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

אם רישום npm שלכם אינו מוצא את Inspector 2.18.0, השתמשו ב
[הוראות לבנייה מקוד המקור](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
כחלופה שמיועדת ל-CLI בלבד.

### בדיקה ידנית

מלבד הפעלת כלי Inspector לבדיקת יכולות השרת, אפשר להשתמש בגישה דומה ולהריץ לקוח שמסוגל להשתמש ב-HTTP, למשל curl.

בקשות HTTP מודרניות אינן תלויות זו בזו. אין לחיצת יד לאתחול ואין
מזהה הפעלה של פרוטוקול. הפעילו את שרת ה-TypeScript [הבסיסי המאומת](../11-simple-auth/code/basic/typescript/README.md)
ב `http://127.0.0.1:8000/mcp`, והגדירו את `MCP_TOKEN` הסוד שנוצר מקומית
בשתי המעטפות. דוגמת Bash הבאה משתמשת ב-curl; ב-PowerShell,
השתמשו ב `curl.exe` ובתחביר המתאים של משתני סביבה.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

תוצאות תעבורה מוצלחות מכילות `resultType: "complete"`. גילוי ורשימות
כוללים גם מטא-נתונים של מטמון, כגון `ttlMs` וגם `cacheScope`. Inspector ושיטות הנוחות של ה-SDK
עשויים לנרמל את השדות האלה ולהסיר אותם: בדקו תגובות גולמיות
בעת אימות חוזה התעבורה. גרסאות שאינן נתמכות מחזירות שגיאה
`-32022`. פרטי הזדהות חסרים מחזירים HTTP 401; מארחים ומקורות שנדחו
מחזירים 403. הדוגמה אינה חושפת זרם GET עצמאי.

השתמשו ב [חבילת פרוטוקול אוטומטית ל-JS/ול-TypeScript](../tests/javascript/README.md) כדי
לבדוק את החוזים האלה באופן חוזר וללא פרטי הזדהות בענן.

### בדיקות יחידה

צרו בדיקות יחידה לכלים ולמשאבים שלכם כדי לוודא שהם פועלים כמצופה. הנה דוגמה לקוד בדיקה.
התקינו את דרישות הבדיקה המשותפות של [Python](../tests/python/README.md),
שמרו את הדוגמה הזאת בשם `test_example.py`והריצו אותה באותה סביבה:

```sh
python -m pytest -q test_example.py
```

הרצה מוצלחת מדווחת על בדיקה אחת.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

הקוד שלמעלה עושה את הדברים הבאים:

- משתמש במסגרת pytest, שמאפשרת ליצור בדיקות כפונקציות ולהשתמש בהצהרות assert.
- יוצר שרת MCP עם `add` כלי.
- משתמש ב `assert` הצהרה כדי לבדוק שתנאים מסוימים מתקיימים.

לדוגמאות נוספות, עיינו ב [בדיקות המתודות לרשימות של Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

על סמך הקובץ שלמעלה, תוכלו לבדוק את השרת שלכם כדי לוודא שהיכולות נוצרות כראוי.

לכל ערכות ה-SDK המרכזיות יש סעיפי בדיקה דומים, כך שתוכלו להתאים את הבדיקות לסביבת הריצה שבחרתם.

### שלושה כלים, שלוש שאלות

תוצאה ירוקה מכלי אחד אינה עונה על השאלה של כלי אחר:

| ראיה | על איזו שאלה היא עונה | מה היא אינה מוכיחה |
| --- | --- | --- |
| קריאה מוצלחת ב-Inspector 2.18.0 | האם הלקוח הזה יכול להתחבר לשרת הזה ולקבל תוצאה פעם אחת? | איזו גרסת פרוטוקול הופעלה, או איך השרת מטפל בקלט שגוי |
| שחזור חבילה | האם גרסת ה-SDK הנעולה הותקנה? | שהקוד משתמש ב-API המודרני או מבצע משא ומתן `2026-07-28` |
| תרחיש תאימות במעלה הזרם שעבר | האם השרת עומד בדרישה מסוימת במפרט? | שהכלים שלכם תקינים, או שתרחישים שלא הרצתם יעברו |

מאגר הקוד הזה מריץ שער בדיקות תאימות נעול במעלה הזרם ב-CI. המדריך של
[שער בדיקות התאימות](../../.github/conformance/README.md) מציין את הגרסה המדויקת של
החבילה, את ה-commit ואת התרחישים, וכולל שרת פגום במכוון שאמור לגרום
למשימה להיכשל. השתמשו בו כמודל ל-CI שלכם: נעלו את
חבילת הבדיקות, תעדו אילו תרחישים הורצו והשאירו מתקן בדיקה שלילי אחד.

## בדקו את הבנתכם

למה לבדוק ארגומנט לא תקין של כלי? כך מוודאים שקלט לא תקין מחזיר
שגיאה ולא נחשב בטעות לתוצאה מוצלחת.

## סיכום

השתמשו ב-Inspector לחקירה אינטראקטיבית, ב-HTTP גולמי לבדיקת פרטי התעבורה וב
בדיקות אוטומטיות לבדיקות חוזרות.

## דוגמאות 

- [מחשבון Java](../samples/java/calculator/README.md)
- [מחשבון .NET](../samples/csharp/README.md)
- [מחשבון JavaScript](../samples/javascript/README.md)
- [מחשבון TypeScript](../samples/typescript/README.md)
- [מחשבון Python](../samples/python/README.md)

## משאבים נוספים

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## מה הלאה

- הבא: [פריסה](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->