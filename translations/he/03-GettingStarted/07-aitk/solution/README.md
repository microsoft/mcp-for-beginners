# 📘 פתרון המטלה: הרחבת שרת MCP של מחשבון באמצעות כלי לשורש ריבועי

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

השלימו תחילה את [תרגיל Foundry Toolkit](../README.md) את מקטע הקוד ב-Python
שלהלן כדי להרחיב שרת מחשבון; הוא אינו יישום מלא
עד שתוסיפו בלוק הפעלה.

## מה תלמדו

לרשום כלי לחישוב שורש ריבועי ולטפל בקלט של מספרים שליליים.

## דרישות קדם

השתמשו ב-Python 3.13.17 ובסביבה המתוארת ב
[הגדרת מחשבון Python](../../samples/python/README.md).

## סקירה כללית
במטלה הזו שדרגתם את שרת ה-MCP של המחשבון שלכם באמצעות הוספת כלי חדש שמחשב את השורש הריבועי של מספר. התוספת הזו מאפשרת לסוכן ה-AI שלכם להתמודד עם שאילתות מתמטיות מתקדמות יותר, כגון "מהו השורש הריבועי של 16?" או "חשב את √49", באמצעות הנחיות בשפה טבעית.

## 🛠️ מימוש הכלי לחישוב שורש ריבועי
כדי להוסיף את הפונקציונליות הזו, הגדרתם פונקציית כלי חדשה בקובץ server.py שלכם. כך נראה המימוש:

```python
"""
Sample MCP Calculator Server implementation in Python.

This module demonstrates how to create a simple MCP server with calculator tools
that can perform basic arithmetic operations (add, subtract, multiply, divide).
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
import math

server = MCPServer("calculator")

@server.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a + b

@server.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a and return the result."""
    return a - b

@server.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together and return the result."""
    return a * b

@server.tool()
def divide(a: float, b: float) -> float:
    """
    Divide a by b and return the result.

    Raises:
        ToolError: If b is zero
    """
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b

@server.tool()
def sqrt(a: float) -> float:
    """
    Return the square root of a.

    Raises:
        ToolError: If a is negative.
    """
    if a < 0:
        raise ToolError("Cannot compute the square root of a negative number.")
    return math.sqrt(a)
```

כדי להריץ את הדוגמה הזו כשרת stdio, שמרו את הקוד בשם `server.py` והוסיפו:

```python
if __name__ == "__main__":
    server.run()
```

השתמשו ב [הגדרת מחשבון Python](../../samples/python/README.md) כדי ליצור
סביבה וירטואלית ולהתקין את ה-SDK בגרסה המקובעת. הפעילו את `python server.py` מתוך
התיקייה שמכילה את הקובץ שלכם. התוכנית ממתינה ללקוח MCP בקלט הסטנדרטי
; היא לא פותחת דף אינטרנט.

## 🔍 איך זה עובד

- **ייבוא ה `math` מודול**: כדי לבצע פעולות מתמטיות מעבר לחשבון בסיסי, Python מספקת את המודול המובנה `math` המודול. מודול זה כולל מגוון פונקציות וקבועים מתמטיים. באמצעות ייבוא שלו בעזרת `import math`, תהיה לכם גישה לפונקציות כמו `math.sqrt()`, שמחשבת את השורש הריבועי של מספר.
- **הגדרת הפונקציה**: הדקורטור `@server.tool()` רושם את הפונקציה `sqrt` ככלי שהסוכן שלכם יכול להשתמש בו.
- **פרמטר הקלט**: הפונקציה מקבלת ארגומנט יחיד `a` מטיפוס `float`.
- **טיפול בשגיאות**: אם `a` שלילי, הפונקציה מעלה חריגת `ToolError`
  במקום לקרוא ל `math.sqrt()` עם ערך שאינו נתמך. בדקו את תוצאת הכלי
  בלקוח שלכם כדי לראות כיצד השגיאה מוצגת.
- **ערך ההחזרה**: עבור קלטים שאינם שליליים, הפונקציה מחזירה את השורש הריבועי של `a` באמצעות המתודה המובנית של Python `math.sqrt()` .

## 🔄 הפעלה מחדש של השרת
לאחר הוספת הכלי החדש `sqrt` , חשוב להפעיל מחדש את שרת ה-MCP כדי לוודא שהסוכן מזהה את הפונקציונליות החדשה ויכול להשתמש בה.

## 💬 הנחיות לדוגמה לבדיקת הכלי החדש
הנה כמה הנחיות בשפה טבעית שתוכלו להשתמש בהן כדי לבדוק את פונקציונליות השורש הריבועי:

- "מהו השורש הריבועי של 25?"
- "חשב את השורש הריבועי של 81."
- "מצא את השורש הריבועי של 0."
- "מהו השורש הריבועי של 2.25?"

ייתכן שהסוכן יבחר להפעיל את `sqrt`; בדקו את פרטי הקריאה לכלי.
לדוגמה, `sqrt(25)` מחזיר `5.0`; קלט שלילי מעלה חריגת `ToolError`.

## פתרון בעיות

אם הלקוח אינו רואה את `sqrt`, הפעילו מחדש את השרת לאחר שמירת השינויים
ובדקו שהלקוח מפעיל את הגרסה המעודכנת של `server.py`.

## בדקו את הבנתכם

מה קורה אם `sqrt` מקבל מספר שלילי? הוא מעלה חריגת `ToolError`
במקום להחזיר תוצאה מספרית.

## ✅ סיכום
לאחר השלמת המטלה הזו:

- הרחבתם את שרת ה-MCP של המחשבון שלכם באמצעות כלי חדש ל `sqrt` .
- אפשרתם לסוכן ה-AI שלכם לבצע חישובי שורש ריבועי באמצעות הנחיות בשפה טבעית.
- תרגלתם הוספת כלים חדשים והפעלה מחדש של השרת כדי לשלב פונקציונליות נוספת.

אתם מוזמנים להמשיך להתנסות ולהוסיף כלים מתמטיים נוספים, כגון העלאה בחזקה או פונקציות לוגריתמיות, כדי להמשיך ולשפר את היכולות של הסוכן שלכם!

## מה השלב הבא

חזרו אל [השיעור של Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->