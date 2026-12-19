# דוגמאות MCP מתקדמות שניתן להריץ

הדוגמאות האלה מיועדות ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
יש להשתמש ב-Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, ו-
`azure-ai-ml` **1.35.2**, עם כל גרסאות התלויות המקובעות במלואן בקובץ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). הבדיקות משתמשות ב- `pytest` **9.2.0**.
בקשות מרובות הלוך ושוב (MRTR) מאפשרות לשרת לבקש קלט לפני שהלקוח
מנסה שוב פעולה עם התשובה.

פעלו לפי [הגדרת המודול](../README.md#run-and-validate) כדי ליצור ולהפעיל
סביבה וירטואלית. מתוך `05-AdvancedTopics`, הריצו:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| מקור | שיעור | שירות חיצוני |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) ו- [לקוח](../../../../05-AdvancedTopics/samples/advanced_client.py) | טיפולי הקשר, ניתוב, מדיה, התקדמות, משאבים, הנחיות ו-MRTR | אין; נתוני בדיקה סינתטיים ציבוריים |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP ניתן להזרמה ללא שמירת מצב, בדיקות Host ו-/Origin | אין; פעולות חשבון בלבד, מקומיות וללא אימות |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | מתאם זרם מוגבל וניקוי | אין; תורי SDK בתוך התהליך |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | החלפה ישירה של ספק עבור Sampling | פריסת מודל Foundry מוגדרת |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | כלי שנבדקו עבור משימת Azure ML ומודל רשום | סביבת עבודה, משימה ומודל מוגדרים |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | שני סוכנים בעלי עמדות מנוגדות ושופט, המשתמשים בראיות MCP משותפות | לקוח ספק שהוזרק |
| [שרת חיפוש](../../../../05-AdvancedTopics/web-search-mcp/server.py) | ארבעה כלים של SerpAPI | מפתח SerpAPI להרצה חיה |
| [גשר Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | קריאות מאושרות לפונקציות סוכן באמצעות MCP מודרני | פרויקט Foundry מוגדר |

הבדיקות מדמות ספקי ענן בתשלום/בגבול שלהם, ולעולם לא כפתרון
חלופי בסביבת ייצור. הבדיקות המקומיות אינן בודקות Azure חי/Foundry, SerpAPI או
מתווכים מבוזרים; אלה דורשים משאבים שהוקצו מראש ופרטי גישה. אין
בדיקה מקומית שעוברת מהווה הצהרה על הרשאה לענן או על קיבולת.

קשירת הזהות של שרת ההקשר היא למשתמש מערכת ההפעלה שהפעיל אותו, ומתאימה
רק ל-stdio מקומי. אל תחשפו אותו כשירות HTTP משותף. השתמשו ב-
[דוגמת OAuth](../mcp-oauth2-demo/README.md) וב-
[הנחיות אבטחה](../mcp-security/README.md) עבור משאבים מרוחקים מוגנים.

לממשקי ה-API הבסיסיים של ה-SDK, עיינו ב-
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[קריאות לפונקציות Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
וב- [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

חזרו אל [אינדקס המודולים](../README.md) כדי לבחור שיעור ואת התרגיל שלו.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->