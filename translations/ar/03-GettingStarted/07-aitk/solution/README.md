# 📘 حلّ الواجب: توسيع خادم MCP للحاسبة بإضافة أداة الجذر التربيعي

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

أكمل [تمرين Foundry Toolkit](../README.md) أولًا. يوسّع مقطع
Python أدناه خادم حاسبة؛ لكنه ليس تطبيقًا كاملًا
حتى تضيف كتلة بدء التشغيل.

## ما ستتعلمه

سجّل أداة لحساب الجذر التربيعي وتعامل مع المدخلات السالبة.

## المتطلبات الأساسية

استخدم Python 3.13.17 والبيئة الموضحة في
[إعداد حاسبة Python](../../samples/python/README.md).

## نظرة عامة
في هذا الواجب، عززت خادم MCP للحاسبة بإضافة أداة جديدة تحسب الجذر التربيعي لعدد. تتيح هذه الإضافة لوكيل الذكاء الاصطناعي التعامل مع استفسارات رياضية أكثر تقدمًا، مثل «ما الجذر التربيعي للعدد 16؟» أو «احسب √49»، باستخدام مطالبات باللغة الطبيعية.

## 🛠️ تنفيذ أداة الجذر التربيعي
لإضافة هذه الوظيفة، عرّفت دالة أداة جديدة في ملف server.py. إليك التنفيذ:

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

لتشغيل هذا المثال بوصفه خادم stdio، احفظ الرمز البرمجي باسم `server.py` وأضف:

```python
if __name__ == "__main__":
    server.run()
```

استخدم [إعداد حاسبة Python](../../samples/python/README.md) لإنشاء
بيئة افتراضية وتثبيت SDK المثبّت بإصدار محدد. ابدأ `python server.py` من
المجلد الذي يحتوي على ملفك. وينتظر وصول عميل MCP عبر الإدخال القياسي؛
ولا يفتح صفحة ويب.

## 🔍 آلية العمل

- **استيراد `math` الوحدة**: لإجراء عمليات رياضية تتجاوز العمليات الحسابية الأساسية، توفر Python الوحدة المضمنة `math` الوحدة. وتتضمن هذه الوحدة مجموعة متنوعة من الدوال والثوابت الرياضية. باستيرادها باستخدام `import math`، تحصل على إمكانية استخدام دوال مثل `math.sqrt()`، التي تحسب الجذر التربيعي لعدد.
- **تعريف الدالة**: تسجّل أداة التزيين `@server.tool()` الدالة `sqrt` بوصفها أداة يمكن لوكيل الذكاء الاصطناعي استخدامها.
- **معامل الإدخال**: تقبل الدالة وسيطة واحدة `a` من النوع `float`.
- **معالجة الأخطاء**: إذا كانت `a` سالبة، ترفع الدالة خطأً من نوع `ToolError`
  بدلًا من استدعاء `math.sqrt()` بقيمة غير مدعومة. افحص نتيجة الأداة
  في عميلك لمعرفة كيفية عرضها للخطأ.
- **القيمة المرجعة**: للمدخلات غير السالبة، تُرجع الدالة الجذر التربيعي للقيمة `a` باستخدام الدالة `math.sqrt()` المضمنة في Python.

## 🔄 إعادة تشغيل الخادم
بعد إضافة أداة `sqrt` الجديدة، من الضروري إعادة تشغيل خادم MCP حتى يتعرف الوكيل على الوظيفة المضافة حديثًا ويتمكن من استخدامها.

## 💬 مطالبات نموذجية لاختبار الأداة الجديدة
إليك بعض المطالبات باللغة الطبيعية التي يمكنك استخدامها لاختبار وظيفة الجذر التربيعي:

- «ما الجذر التربيعي للعدد 25؟»
- «احسب الجذر التربيعي للعدد 81.»
- «أوجد الجذر التربيعي للعدد 0.»
- «ما الجذر التربيعي للعدد 2.25؟»

قد يختار الوكيل استدعاء `sqrt`؛ افحص تفاصيل استدعاء الأداة للتحقق.
على سبيل المثال، `sqrt(25)` تُرجع `5.0`؛ أما إدخال عدد سالب فيؤدي إلى رفع `ToolError`.

## استكشاف الأخطاء وإصلاحها

إذا لم يرَ العميل `sqrt`، فأعد تشغيل الخادم بعد حفظ تغييراتك
وتحقق من أن العميل يشغّل الملف المحدّث `server.py`.

## تحقق من فهمك

ماذا يحدث إذا تلقت `sqrt` عددًا سالبًا؟ إنها ترفع `ToolError`
بدلًا من إرجاع نتيجة رقمية.

## ✅ الملخص
بإكمال هذا الواجب، تكون قد:

- وسّعت خادم MCP للحاسبة بإضافة أداة جديدة `sqrt` للجذر التربيعي.
- أتحت لوكيل الذكاء الاصطناعي إجراء حسابات الجذر التربيعي باستخدام مطالبات باللغة الطبيعية.
- تدرّبت على إضافة أدوات جديدة وإعادة تشغيل الخادم لدمج وظائف إضافية.

لا تتردد في إجراء المزيد من التجارب بإضافة أدوات رياضية أخرى، مثل رفع الأعداد إلى أسس أو الدوال اللوغاريتمية، لمواصلة تعزيز قدرات وكيلك!

## ما الخطوة التالية؟

عُد إلى [درس Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->