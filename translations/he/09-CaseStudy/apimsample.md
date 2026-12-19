# מקרה בוחן: חשיפת REST API ב-API Management כשרת MCP

השיעור הזה מתמקד ב- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** בינונית. **משך:** 20–40 דקות, לא כולל הגדרת החשבון ו-
הקצאת משאבי ענן. השלימו את [מקרה הבוחן בתיעוד](./docs-mcp/README.md)
ועיינו תחילה ב- [אבטחה](../02-Security/README.md) . התרגיל ללא עלות
שלהלן דורש רק את התרחיש לדוגמה; ההדרכה האופציונלית בפורטל
דורשת מנוי Azure, מופע של API Management, ייבוא של REST
API, גישה ל-VS Code ול-Copilot. השימוש במשאבי Azure עשוי להיות כרוך בחיובים.

נקודת קצה של API היא כתובת לפעולה. שער נמצא לפני
API ומחיל כללים שהוגדרו על בקשות. אסימון אינטרנט מסוג JSON (JWT) יכול לכלול
תביעות המשמשות להרשאה; מגבלת קצב מגבילה את מספר הבקשות בחלון זמן.

## יעדי הלמידה

- להסביר כיצד פעולת API הופכת לכלי MCP באמצעות שער.
- לבחור פעולה לקריאה בלבד ולזהות את צורכי הגישה והגבלת הקצב שלה.

Azure API Management מציב שער לפני ממשקי API. בהתאם ל-
תצורה, הוא יכול לבדוק פרטי כניסה, להגביל את קצב הבקשות ולנתב
בקשות לנקודות קצה עורפיות. הוא גם מציע יכולות של
[שער AI](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## למה MCP ו-Azure API Management?

כלי MCP יכול להשתמש בפעולת API קיימת. API Management חושף פעולות נבחרות
באמצעות שרת MCP, תוך החלת מדיניות השער שתגדירו.

## סקירה כללית

מקרה הבוחן הזה מדגים כיצד לחשוף פעולות API נבחרות ככלי MCP.

תהליך העבודה האופציונלי בפורטל מבוסס על ההוראות של
[API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
יש לבדוק בנפרד אם הפריסה שלכם תומכת בגרסת היעד.
כדי לוודא תמיכה ב-MCP 2026-07-28 עבור נקודת הקצה Streamable HTTP,
השתמשו בלקוח SDK מודרני ומחמיר
כדי להעביר `server/discover`, לבדוק `supportedVersions`ולהפעיל
`tools/list` וגם פעולה לקריאה בלבד `tools/call`. הלקוח של
[התיעוד](./docs-mcp/solution/python/README.md) מדגים את גבול הגילוי; גם פריסת APIM דורשת הגדרת אימות משלה.
יש להגדיר גם אימות משלכם בפריסת APIM.

## תכונות עיקריות

- לבחור אילו פעולות ייחשפו ככלים.
- להגדיר מדיניות, כגון הגבלת קצב, עבור הפעולות האלה.

## תרגול בלי לפרוס

דמיינו API עם `GET /orders/{id}` וגם `DELETE /orders/{id}`. בחרו בפעולה
לקריאה בלבד `GET` ככלי ראשון. רשמו את מזהה ההזמנה הנדרש,
את ההרשאה הנדרשת מהמשתמש הקורא, ומה אמור לקרות כשההזמנה
חסרה. הגבלת קצב מגינה על הקיבולת, אך אינה מעניקה הרשאה לגישה; אל
תחשפו את פעולת המחיקה ללא צורך עסקי ואישור מפורשים.

## אופציונלי: ייבוא API

אם מופע API Management שלכם אינו מכיל API, פעלו לפי ההוראות בנושא
[ייבוא ופרסום של API עורפי](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## אופציונלי: חשיפת API כשרת MCP

כדי לחשוף את נקודות הקצה של ה-API, פעלו לפי השלבים הבאים:

1. עברו אל Azure Portal ואל הכתובת הבאה <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
עברו אל מופע API Management שלכם.

1. בתפריט הימני, בחרו APIs > MCP Servers > + Create new MCP Server.

1. תחת API, בחרו REST API לחשיפה כשרת MCP.

1. בחרו פעולת API אחת או יותר לחשיפה ככלים. אפשר לבחור את כל הפעולות או רק פעולות מסוימות.

    ![בחירת שיטות לחשיפה](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. בחרו **Create**.

1. עברו לאפשרות התפריט **APIs** ו- **MCP Servers**, ותראו את הפריטים הבאים:

    ![הציגו את שרת MCP בחלונית הראשית](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    שרת MCP נוצר ופעולות ה-API נחשפו ככלים. שרת MCP מופיע בחלונית MCP Servers. העמודה URL מציגה את נקודת הקצה של שרת MCP, שאפשר לקרוא לה לצורך בדיקה או מתוך יישום לקוח.

## אופציונלי: הגדרת מדיניות

מדיניות הן כללי XML שמוחלים על בקשות. הדוגמה הבאה מגבילה קריאות
לפי כתובת IP של הלקוח. הגבלת קצב אינה תחליף לאימות או להרשאה.

כך ניתן להגדיר מדיניות להגבלת הקצב של שרת MCP:

1. בפורטל, תחת APIs, בחרו **MCP Servers**.

1. בחרו את שרת MCP שיצרתם.

1. בתפריט הימני, תחת MCP, בחרו **Policies**.

1. בעורך המדיניות, הוסיפו או ערכו את המדיניות שתרצו להחיל על הכלים של שרת MCP. המדיניות מוגדרת בפורמט XML. לדוגמה, אפשר להוסיף מדיניות להגבלת קריאות לכלים של שרת MCP (בדוגמה הזאת, 5 קריאות לכל כתובת IP של לקוח במשך 30 שניות). הנה XML שיגביל את קצב הקריאות:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    הנה תמונה של עורך המדיניות:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## נסו זאת

נבדוק ששרת MCP שלנו פועל כמצופה.

> [!NOTE]
> Azure API Management חושף כרגע את השרת הזה באמצעות נקודת הקצה
> HTTP `/mcp` . תעבורת HTTP+SSE הישנה יותר `/sse` יצאה משימוש, ויש להשתמש בה
> רק עם לקוחות מדור קודם.

VS Code עם GitHub Copilot הוא יישום המארח; הוא יוצר לקוח MCP
לכל שרת שהוגדר. להגדרה מקורית, השתמשו ב- **MCP: Add Server** ושמרו
את השרת ב- **Copilot Global** או, אם האפשרות מוצעת, בשורש סביבת העבודה. `.mcp.json`.
יעדים מקוריים אלה משתמשים בסכמת `mcpServers` :

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

אל תשתמשו ב- `.vscode/mcp.json` להגדרה חדשה של Copilot. הקובץ הזה, שמנוהל באמצעות העורך,
משתמש בסכמת `servers` של סביבת ההרצה Local שיצאה משימוש. ראו את
[מדריך התצורה של MCP ב-VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
לקבלת מידע על היעדים הנוכחיים ועל פרטי תאימות.

אם מוצר APIM שלכם דורש מפתח מנוי, הגדירו את
**Ocp-Apim-Subscription-Key**. מנגנון הגישה הספציפי הזה של APIM אינו
אסימון bearer של OAuth. ספקו את המפתח ללא `Bearer` קידומת, ואל תשמרו אותו בקובץ תצורה משותף. התצורה המקורית יכולה להפנות למשתנה
סביבה:
אפשר להשתמש במשתנה סביבה:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

הגדירו את `APIM_KEY` בסביבה הזמינה למארח Copilot. עבור פריסת MCP שמוגנת באמצעות
OAuth, פעלו לפי
[הנחיות האבטחה של APIM ל-MCP](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
וגם לפי [מפרט ההרשאה העדכני של MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
מפתח מנוי אינו תחליף להרשאת משתמש.

צילומי המסך של APIM שבקישורים מציגים הגדרה קודמת שנוהלה דרך העורך, וייתכן שאינם
תואמים לממשק המשתמש הנוכחי של Copilot. שלבי ממשק המשתמש של VS Code ונקודת הקצה המרוחקת לא
נבדקו בשיעור הזה.

### שימוש במצב Agent

לאחר הוספת השרת באמצעות יעד מקורי של Copilot, פתחו את מצב Agent
ובדקו אם הכלים שלו מופיעים ברשימה. ממשק המשתמש הנוכחי עשוי להיות שונה מ-
צילומי המסך שבקישורים, המציגים תהליך הגדרה קודם.

אמור להופיע סמל Tools כמו כאן, ובו מופיעים הכלים שנחשפו מהשרת שלכם:

![כלים מהשרת](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. לחצו על סמל הכלים, ותראו רשימת כלים כמו זו:

    ![כלים](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. הזינו הנחיה בצ'אט כדי להפעיל את הכלי. לדוגמה, אם בחרתם כלי לקבלת מידע על הזמנה, תוכלו לשאול את הסוכן על הזמנה. הנה הנחיה לדוגמה:

    ```text
    get information from order 2
    ```

    כעת יופיע סמל כלים שיבקש מכם להמשיך ולקרוא לכלי. בחרו להמשיך בהפעלת הכלי, וכעת אמורה להופיע תוצאה כמו זו:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## בדיקה ופתרון בעיות

עבור כלי הזמנות לקריאה בלבד, צפו לקבלת תגובה לגבי הזמנה שהמשתמש הקורא
מורשה לקרוא, או הודעת שגיאה מפורשת אם ההזמנה אינה קיימת. התגובה המדויקת
תלויה במערכת העורפית; אין ודאות שמזהה ההזמנה שבדוגמה קיים.
אם השרת אינו מופיע ב-VS Code, בדקו את כתובת ה-URL ואת התצורה לפי
[מדריך התצורה של MCP ב-VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
. אם בקשה נדחית, בדקו את המנוי של APIM ואת מדיניות ההרשאה;
לעולם אל תדביקו מפתחות בקבצים שנמצאים תחת ניהול גרסאות. אם הגילוי נכשל, ודאו את
גרסת הפרוטוקול שבה תומך שער הפריסה, במקום להניח שנקודת הקצה של HTTP
עדכנית.

## סיכום

השער חושף פעולות API נבחרות ככלים ומחיל את המדיניות שהוגדרה.
בחירה, הרשאה והגבלת קצב הן החלטות נפרדות.
הסירו משאבים שנוצרו עבור התרגיל הזה כשאין בהם עוד צורך, בהתאם
למדיניות הניקוי והשמירה של הארגון שלכם.


## מקורות

למידע נוסף, עיינו במשאבים הבאים:

- [מדריך לימוד על Azure API Management ו-MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [דוגמת Python: אבטחת שרתי MCP מרוחקים באמצעות Azure API Management (ניסיוני)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [מעבדת הרשאות ללקוח MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [שימוש בתוסף Azure API Management ל-VS Code כדי לייבא ולנהל ממשקי API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [רישום וגילוי של שרתי MCP מרוחקים ב-Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [שער AI](https://github.com/Azure-Samples/AI-Gateway) מאגר נהדר שמציג יכולות AI רבות באמצעות Azure API Management
- [סדנאות של שער AI](https://azure-samples.github.io/AI-Gateway/)  כולל סדנאות שמשתמשות ב-Azure Portal, דרך נהדרת להתחיל להעריך יכולות AI.

## השלב הבא

- מקרה הבוחן האופציונלי הקודם: [Azure DevOps ו-YouTube](./UpdateADOItemsFromYT.md)
- מקרה הבוחן האופציונלי הבא: [פרסום ברשתות חברתיות](./publora-social-publishing.md)
- חזרה אל: [סקירת מקרי הבוחן](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->