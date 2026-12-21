# 📘 اسائنمنٹ کا حل: اپنے Calculator MCP سرور میں مربع جذر کا ٹول شامل کرنا

یہ سبق اس ہدف کے مطابق ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

پہلے [Foundry Toolkit کی مشق](../README.md) مکمل کریں۔ Python کا
ذیل کا ٹکڑا کیلکولیٹر سرور میں توسیع کرتا ہے؛ آغاز کا بلاک شامل کیے بغیر یہ مکمل ایپلیکیشن نہیں ہے
۔

## آپ کیا سیکھیں گے

مربع جذر کا ٹول رجسٹر کریں اور منفی اِن پٹس کو سنبھالیں۔

## شرائط

Python 3.13.17 اور اس ماحول کا استعمال کریں جس کی وضاحت
[Python کیلکولیٹر سیٹ اپ](../../samples/python/README.md).

## جائزہ
اس اسائنمنٹ میں، آپ نے ایک نیا ٹول شامل کرکے اپنے کیلکولیٹر MCP سرور کو بہتر بنایا، جو کسی عدد کا مربع جذر نکالتا ہے۔ اس اضافے سے آپ کا AI ایجنٹ قدرتی زبان کی ہدایات کے ذریعے مزید پیچیدہ ریاضیاتی سوالات، جیسے ”16 کا مربع جذر کیا ہے؟“ یا ”√49 کا حساب لگائیں“، سنبھال سکتا ہے۔

## 🛠️ مربع جذر کا ٹول نافذ کرنا
یہ فعالیت شامل کرنے کے لیے، آپ نے اپنی server.py فائل میں ایک نیا ٹول فنکشن متعین کیا۔ اس کا نفاذ یہ ہے:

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

اس مثال کو stdio سرور کے طور پر چلانے کے لیے، کوڈ کو اس نام سے محفوظ کریں `server.py` اور یہ شامل کریں:

```python
if __name__ == "__main__":
    server.run()
```

استعمال کریں [Python کیلکولیٹر سیٹ اپ](../../samples/python/README.md) تاکہ ایک
ورچوئل ماحول بنائیں اور متعین SDK انسٹال کریں۔ آغاز کریں `python server.py` سے
اس ڈائریکٹری سے جس میں آپ کی فائل موجود ہے۔ یہ معیاری
اِن پٹ پر MCP کلائنٹ کا انتظار کرتا ہے؛ یہ ویب صفحہ نہیں کھولتا۔

## 🔍 یہ کیسے کام کرتا ہے

- **درآمد کریں `math` ماڈیول**: بنیادی حساب سے آگے ریاضیاتی کارروائیاں کرنے کے لیے، Python میں پہلے سے شامل `math` ماڈیول موجود ہے۔ اس ماڈیول میں ریاضیاتی فنکشنز اور مستقلات کی ایک وسیع قسم شامل ہے۔ اسے `import math`کے ذریعے درآمد کرنے پر، آپ کو ایسے فنکشنز تک رسائی ملتی ہے جیسے `math.sqrt()`، جو کسی عدد کا مربع جذر نکالتا ہے۔
- **فنکشن کی تعریف**: یہ `@server.tool()` ڈیکوریٹر `sqrt` فنکشن کو ایک ایسے ٹول کے طور پر رجسٹر کرتا ہے جسے آپ کا AI ایجنٹ استعمال کر سکتا ہے۔
- **اِن پٹ پیرامیٹر**: فنکشن ایک ہی دلیل `a` قبول کرتا ہے، جس کی نوع `float`.
- **غلطی کو سنبھالنا**: اگر `a` منفی ہو، تو فنکشن `ToolError`
  کو غیر معاون قدر کے ساتھ کال کرنے کے بجائے `math.sqrt()` اٹھاتا ہے۔ یہ دیکھنے کے لیے کہ کلائنٹ میں غلطی کیسے ظاہر ہوتی ہے،
  ٹول کا نتیجہ دیکھیں۔
- **واپسی کی قدر**: غیر منفی اِن پٹس کے لیے، فنکشن `a` کا مربع جذر Python کے بلٹ اِن `math.sqrt()` میتھڈ کے ذریعے لوٹاتا ہے۔

## 🔄 سرور دوبارہ شروع کرنا
نیا `sqrt` ٹول شامل کرنے کے بعد، اپنے MCP سرور کو دوبارہ شروع کرنا ضروری ہے تاکہ ایجنٹ نئی فعالیت کو پہچان سکے اور استعمال کر سکے۔

## 💬 نئے ٹول کو آزمانے کے لیے مثال کے پرامپٹس
مربع جذر کی فعالیت آزمانے کے لیے آپ قدرتی زبان میں یہ پرامپٹس استعمال کر سکتے ہیں:

- ”25 کا مربع جذر کیا ہے؟“
- ”81 کا مربع جذر نکالیں۔“
- ”0 کا مربع جذر معلوم کریں۔“
- ”2.25 کا مربع جذر کیا ہے؟“

ایجنٹ ممکن ہے کہ `sqrt`کو چلانے کا انتخاب کرے؛ تفصیلات جانچنے کے لیے ٹول کال کی معلومات دیکھیں۔
مثال کے طور پر، `sqrt(25)` یہ نتیجہ دیتا ہے `5.0`؛ منفی اِن پٹ پر `ToolError`.

## خرابیوں کا ازالہ

اگر کلائنٹ کو `sqrt`نظر نہ آئے، تو تبدیلیاں محفوظ کرنے کے بعد سرور دوبارہ شروع کریں
اور تصدیق کریں کہ کلائنٹ اپ ڈیٹ شدہ `server.py`.

## اپنی سمجھ جانچیں

اگر `sqrt` کو منفی عدد دیا جائے تو کیا ہوتا ہے؟ یہ عددی نتیجہ لوٹانے کے بجائے `ToolError`
اٹھاتا ہے۔

## ✅ خلاصہ
اس اسائنمنٹ کو مکمل کرکے، آپ نے:

- اپنے کیلکولیٹر MCP سرور میں ایک نیا `sqrt` ٹول شامل کیا۔
- اپنے AI ایجنٹ کو قدرتی زبان کے پرامپٹس کے ذریعے مربع جذر کے حسابات کرنے کے قابل بنایا۔
- نئے ٹولز شامل کرنے اور اضافی فعالیتیں ضم کرنے کے لیے سرور دوبارہ شروع کرنے کی مشق کی۔

اپنے ایجنٹ کی صلاحیتیں مزید بڑھانے کے لیے، بلا جھجھک ریاضی کے مزید ٹولز، مثلاً قوت یا لوگارتھم کے فنکشنز، شامل کرکے تجربہ کریں!

## اس کے بعد کیا ہے

واپس جائیں [Foundry Toolkit کے سبق](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->