# Microsoft Foundry Toolkit for Visual Studio Code کے ساتھ سرور استعمال کرنا

یہ سبق اس ہدف کو سامنے رکھتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** ابتدائی؛ اختیاری۔ **منصوبہ بندی کا تخمینہ:** 45–90 منٹ، اس کے علاوہ
سیٹ اپ۔ **پیشگی شرط:** [آپ کا پہلا سرور](../01-first-server/README.md).

**اختیاری راستہ:** یہاں سے [آپ کا پہلا سرور](../01-first-server/README.md);
پھر واپس آئیں [سیکھنے کے راستے پر](../README.md#your-learning-path).

جب آپ کوئی AI ایجنٹ بنا رہے ہوں، تو بات صرف ذہین جوابات تیار کرنے تک محدود نہیں ہوتی؛ اپنے ایجنٹ کو کارروائی کرنے کی صلاحیت دینا بھی ضروری ہے۔ اسی کام کے لیے Model Context Protocol (MCP) کام آتا ہے۔ MCP ایجنٹس کے لیے بیرونی ٹولز اور سروسز تک یکساں طریقے سے رسائی آسان بناتا ہے۔ اسے یوں سمجھیں جیسے اپنے ایجنٹ کو ایسے ٹول باکس سے جوڑنا جسے وہ *واقعی* استعمال کر سکے۔
یہ صرف ایک مثال ہے، Microsoft Foundry Toolbox پروڈکٹ نہیں؛ دیکھیے
[Toolkit، Toolbox اور bridge میں فرق](#toolkit-vs-toolbox-vs-bridge).

فرض کریں آپ کسی ایجنٹ کو اپنے calculator MCP server سے جوڑتے ہیں۔ اب آپ کا ایجنٹ صرف ایک پرامپٹ، مثلاً “47 ضرب 89 کیا ہے؟”، ملنے پر ریاضی کے عمل انجام دے سکتا ہے—منطق کو ہارڈ کوڈ کرنے یا حسبِ ضرورت APIs بنانے کی ضرورت نہیں۔

## جائزہ

اس سبق میں بتایا گیا ہے کہ calculator MCP server کو ایجنٹ سے کیسے جوڑیں، اس کے لیے
[Visual Studio Code کے لیے Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
تاکہ آپ کا ایجنٹ قدرتی زبان کے ذریعے ریاضی کے عمل انجام دے سکے۔

Microsoft Foundry Toolkit مقامی اور کلاؤڈ پر ہوسٹ کیے گئے ماڈلز کے ساتھ تخلیقی
AI ایپلیکیشنز کی تیاری اور جانچ کو آسان بناتا ہے۔

*نوٹ*: Toolkit فی الحال Python اور TypeScript کے MCP ٹیمپلیٹس کو سپورٹ کرتا ہے۔

## Toolkit، Toolbox اور bridge میں فرق

تین ملتے جلتے ناموں کے مطلب مختلف ہیں
([لغت](../../00-Introduction/glossary.md#foundry-toolkit)).

| نام | یہ کیا ہے | اسے کب استعمال کریں | مزید جانیں |
| --- | --- | --- | --- |
| **Foundry Toolkit** | VS Code ایکسٹینشن، جو اس سبق میں استعمال ہوتی ہے | آپ اپنے ایڈیٹر میں ایجنٹس اور MCP سرورز تیار کرتے ہیں | [Toolkit کا جائزہ](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Foundry پروجیکٹ میں کئی ٹولز کے لیے ایک منظم MCP اینڈ پوائنٹ: MCP سرورز، OpenAPI، A2A، ویب سرچ اور مزید | کئی ایجنٹس کو ایک مشترکہ زیرِ نگرانی اینڈ پوائنٹ درکار ہو؛ Azure کی ضرورت ہے (بامعاوضہ وسائل) | [Toolbox کا جائزہ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | کورس کا ایک طریقۂ کار: آپ کا ہوسٹ کوڈ، MCP ٹولز کو Foundry ایجنٹ کے لیے فنکشن ٹولز کے طور پر فراہم کرتا ہے | آپ چاہتے ہیں کہ آپ کا کوڈ ہر کال کی منظوری دے اور اسے چلائے | [سبق 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) اور [فنکشن کالنگ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit کسی toolbox کے لیے ابتدائی کوڈ تیار کر سکتا ہے۔ اگر کسی Toolbox ٹول پر یہ نشان لگا ہو
`require_approval=always` روکتا نہیں `tools/call`، تو آپ کے ایجنٹ کے کوڈ کو لازماً
[پہلے صارف سے پوچھنا چاہیے](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **پروٹوکول سے متعلق نوٹ:** MCP 2026-07-28 کے ساتھ Toolbox کی مطابقت کی
> جانچ نہیں کی گئی؛ یہ کورس مطابقت کا کوئی دعویٰ نہیں کرتا۔ اسے یہاں ٹریک کریں
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## سیکھنے کے مقاصد

اس سبق کے اختتام تک آپ یہ کر سکیں گے:

- Microsoft Foundry Toolkit کے ساتھ MCP سرور استعمال کرنا۔
- ایجنٹ کی کنفیگریشن ترتیب دینا تاکہ وہ MCP سرور کے فراہم کردہ ٹولز دریافت اور استعمال کر سکے۔
- قدرتی زبان کے ذریعے MCP ٹولز استعمال کرنا۔

## طریقۂ کار

یہاں اعلیٰ سطح پر ہمارا طریقۂ کار یہ ہوگا:

- ایک ایجنٹ بنائیں اور اس کا سسٹم پرامپٹ متعین کریں۔
- کیلکولیٹر ٹولز کے ساتھ ایک MCP سرور بنائیں۔
- Agent Builder کو MCP سرور سے جوڑیں۔
- قدرتی زبان کے ذریعے ایجنٹ کی ٹول کال کرنے کی صلاحیت آزمائیں۔

اب جب کہ ہمیں عمل کا طریقہ سمجھ آ گیا ہے، تو آئیے MCP کے ذریعے بیرونی ٹولز استعمال کرنے کے لیے AI ایجنٹ ترتیب دیں اور اس کی صلاحیتیں بڑھائیں!

## پیشگی ضروریات

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code کے لیے Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17 اور ایک ماڈل ڈیپلائمنٹ والا Microsoft Foundry پروجیکٹ۔
  ماڈل کی درخواستوں پر اخراجات آ سکتے ہیں۔

## مشق: سرور استعمال کرنا

اس مشق میں آپ ایک AI ایجنٹ بنائیں گے، اسے چلائیں گے اور بہتر بنائیں گے، جس میں ٹولز فراہم کیے جائیں گے
Visual Studio Code کے اندر Microsoft Foundry Toolkit کا استعمال کرتے ہوئے ایک MCP سرور سے۔

### -0- ابتدائی مرحلہ: Microsoft Foundry GPT-5.1 ڈیپلائمنٹ شامل کریں

Microsoft Foundry وسیلہ بنائیں، **GPT-5.1**, ڈیپلائے کریں اور ڈیپلائمنٹ کو شامل کریں
میں **My Models**. ڈیپلائمنٹ منتخب کرتے وقت
[ماڈل کی ریٹائرمنٹ کا شیڈول](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
دیکھ لیں۔

1. کھولیں **Microsoft Foundry Toolkit** یہاں سے **Activity Bar**.
1. میں **Catalog** سیکشن میں، منتخب کریں **Models** کھولنے کے لیے **Model Catalog**. منتخب کرنے سے **Models** کھلتا ہے **Model Catalog** ایک نئے ایڈیٹر ٹیب میں۔
1. اپنے Microsoft Foundry پروجیکٹ سے جڑیں اور اپنا **GPT-5.1** ڈیپلائمنٹ منتخب کریں۔
1. کلک کریں **+ Add** ڈیپلائمنٹ کو اپنی **My Models** فہرست میں شامل کرنے کے لیے۔
1. میں **Activity Bar**, تصدیق کریں کہ ڈیپلائمنٹ فہرست میں نظر آ رہی ہے۔

### -1- ایک ایجنٹ بنائیں

یہ **Agent (Prompt) Builder** آپ کو اپنے AI سے چلنے والے ایجنٹس بنانے اور حسبِ ضرورت ترتیب دینے کی سہولت دیتا ہے۔ اس حصے میں آپ ایک نیا ایجنٹ بنائیں گے اور گفتگو چلانے کے لیے اسے ایک ماڈل تفویض کریں گے۔

1. کھولیں **Microsoft Foundry Toolkit** یہاں سے **Activity Bar**.
1. میں **Tools** سیکشن میں، منتخب کریں **Agent (Prompt) Builder**. منتخب کرنے سے **Agent (Prompt) Builder** کھلتا ہے **Agent (Prompt) Builder** ایک نئے ایڈیٹر ٹیب میں۔
1. کلک کریں **+ New Agent** بٹن پر۔ ایکسٹینشن، **Command Palette**.
1. نام درج کریں **Calculator Agent** اور دبائیں **Enter**.
1. میں **Agent (Prompt) Builder**, اپنا **GPT-5.1** Foundry ڈیپلائمنٹ منتخب کریں۔

### -2- ایجنٹ کے لیے سسٹم پرامپٹ بنائیں

ایجنٹ کا ابتدائی ڈھانچہ تیار ہونے کے بعد، اس کی شخصیت اور مقصد متعین کرنے کا وقت ہے۔ اس حصے میں آپ **Generate system prompt** فیچر استعمال کر کے ایجنٹ کے مطلوبہ رویے کی وضاحت کریں گے—اس صورت میں، ایک کیلکولیٹر ایجنٹ—اور ماڈل سے اپنے لیے سسٹم پرامپٹ لکھوائیں گے۔

1. کے لیے **Prompts** سیکشن میں، کلک کریں **Generate system prompt** بٹن پر۔ یہ بٹن پرامپٹ بلڈر کھولتا ہے، جو ایجنٹ کے لیے سسٹم پرامپٹ تیار کرنے میں AI سے مدد لیتا ہے۔
1. میں **Generate a prompt** ونڈو میں، درج ذیل لکھیں: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. کلک کریں **Generate** بٹن پر۔ نیچے دائیں کونے میں ایک اطلاع ظاہر ہوگی جو تصدیق کرے گی کہ سسٹم پرامپٹ تیار کیا جا رہا ہے۔ پرامپٹ تیار ہونے کے بعد، وہ **System prompt** فیلڈ میں ظاہر ہوگا، جو **Agent (Prompt) Builder**.
1. میں ہے۔ **System prompt** کا جائزہ لیں اور ضرورت کے مطابق اس میں تبدیلی کریں۔

### -3- ایک MCP سرور بنائیں

اب جب کہ آپ نے ایجنٹ کا سسٹم پرامپٹ متعین کر دیا ہے—جو اس کے رویے اور جوابات کی رہنمائی کرتا ہے—تو ایجنٹ کو عملی صلاحیتیں دینے کا وقت ہے۔ اس حصے میں آپ ایک calculator MCP server بنائیں گے، جس میں جمع، تفریق، ضرب اور تقسیم کے حساب انجام دینے والے ٹولز ہوں گے۔ یہ سرور ایجنٹ کو قدرتی زبان کے پرامپٹس کے جواب میں حقیقی وقت میں ریاضی کے عمل انجام دینے کے قابل بنائے گا۔

![Microsoft Foundry Toolkit for Visual Studio Code میں Calculator Agent انٹرفیس کے نچلے حصے کا اسکرین شاٹ۔](../../../../translated_images/ur/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit میں MCP سرور بنانے کے ٹیمپلیٹس شامل ہیں۔ ہم
کیلکولیٹر MCP سرور کے لیے Python ٹیمپلیٹ استعمال کریں گے۔

اس مقامی مشق کے لیے سرور کو loopback پر باندھ کر رکھیں۔ حساس معلومات پرامپٹس میں نہ بھیجیں
اور اسناد دوسروں کے ساتھ شیئر نہ کریں؛ ماڈل فراہم کرنے والے کو پرامپٹس موصول ہوتے ہیں۔

*نوٹ*: Toolkit فی الحال Python اور TypeScript کے MCP ٹیمپلیٹس کو سپورٹ کرتا ہے۔

1. میں **Tools** سیکشن میں، **Agent (Prompt) Builder**, پر کلک کریں **+ MCP Server** بٹن پر۔ ایکسٹینشن، **Command Palette**.
1. منتخب کریں **+ Add Server**.
1. منتخب کریں **Create a New MCP Server**.
1. منتخب کریں **python-weather** بطور ٹیمپلیٹ۔
1. منتخب کریں **Default folder** MCP سرور ٹیمپلیٹ محفوظ کرنے کے لیے۔
1. سرور کے لیے درج ذیل نام درج کریں: **Calculator**
1. ایک نئی Visual Studio Code ونڈو کھلے گی۔ منتخب کریں **Yes, I trust the authors**.
1. ٹرمینل استعمال کرتے ہوئے (**Terminal** > **New Terminal**)، ایک ورچوئل ماحول بنائیں: `python -m venv .venv`
1. ٹرمینل استعمال کرتے ہوئے ورچوئل ماحول فعال کریں:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. کھولیں **pyproject.toml** اور یقینی بنائیں کہ `mcp` انحصار اس سبق میں استعمال ہونے والے 2.x Python SDK کے لیے متعین ہے: `"mcp[cli]>=2.3.0,<3"`.
1. ٹرمینل استعمال کرتے ہوئے انحصارات انسٹال کریں: `pip install -e .[dev]`
1. کے **Explorer** منظر میں **Activity Bar**, ڈائریکٹری پھیلائیں **src** اور منتخب کریں **server.py** فائل کو ایڈیٹر میں کھولنے کے لیے۔
1. اس میں موجود کوڈ کی جگہ **server.py** فائل میں درج ذیل کوڈ لکھیں اور محفوظ کریں:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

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
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. کھولیں **src/\_\_init\_\_.py**. mcp 2.x میں، `host` اور `port` کو `server.run()` میں مقرر کرنے کے بجائے، وہاں منتقل کیا جاتا ہے۔ `server.settings`۔ اگر ٹیمپلیٹ میں `server.settings.port = port` اور `server.settings.host = "127.0.0.1"`شامل ہوں، تو یہ دونوں سطریں ہٹا دیں اور `server.run(...)` کال کو اسی برانچ میں تبدیل کریں، تاکہ سرور Streamable HTTP ٹرانسپورٹ (اینڈ پوائنٹ `/mcp`) استعمال کرے، فرسودہ SSE ٹرانسپورٹ کے بجائے:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. کھولیں **.aitk/mcp.json**. اگر سرور کے اندراج میں `"type": "sse"` استعمال ہو اور URL کا اختتام `/sse`پر ہوتا ہو، تو اسے تبدیل کریں تاکہ Agent Builder، Streamable HTTP اینڈ پوائنٹ سے جڑ سکے (سرور کا نام اور پورٹ وہی رکھیں جو ٹیمپلیٹ نے تیار کیے ہیں):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- کیلکولیٹر MCP سرور کے ساتھ ایجنٹ چلائیں

اب جب کہ آپ کے ایجنٹ کے پاس ٹولز ہیں، تو انہیں استعمال کرنے کا وقت ہے! اس حصے میں آپ ایجنٹ کو پرامپٹس بھیجیں گے تاکہ جانچ اور تصدیق کی جا سکے کہ آیا ایجنٹ calculator MCP server سے مناسب ٹول استعمال کرتا ہے۔

![Microsoft Foundry Toolkit میں Calculator Agent کے MCP کیلکولیٹر ٹولز استعمال کرنے کا اسکرین شاٹ۔](../../../../translated_images/ur/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

آپ اپنے مقامی کمپیوٹر پر calculator MCP server چلائیں گے۔ **Agent
Builder** ایک MCP کلائنٹ ہوسٹ کرتا ہے جو اس سے جڑتا ہے۔

1. دبائیں `F5` MCP سرور کی ڈیبگنگ شروع کرنے کے لیے۔ **Agent (Prompt) Builder** ایک نئے ایڈیٹر ٹیب میں کھلے گا۔ سرور کی حالت ٹرمینل میں دیکھی جا سکتی ہے۔
1. میں **User prompt** فیلڈ میں **Agent (Prompt) Builder**, درج ذیل پرامپٹ لکھیں: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. کلک کریں **Run** ایجنٹ کا جواب تیار کرنے کے لیے بٹن پر۔
1. ایجنٹ کے آؤٹ پٹ کا جائزہ لیں۔ درست حسابی نتیجہ یہ ہے **$55**.
1. ٹول کال کی تفصیلات دیکھیں۔ ماڈل مختلف ٹولز منتخب کر سکتا ہے یا جواب دے سکتا ہے
   بغیر کسی ٹول کے۔ ٹول استعمال کرنے والا عمل کچھ یوں ہو سکتا ہے:
    - ایجنٹ منتخب کرتا ہے **multiply** اور **subtract** ٹولز۔
    - متعلقہ `a` اور `b` قدریں **multiply** ٹول کے لیے مقرر کی جاتی ہیں۔
    - متعلقہ `a` اور `b` قدریں **subtract** ٹول کے لیے مقرر کی جاتی ہیں۔
    - ہر ٹول کا جواب متعلقہ **Tool Response**.
    - ماڈل کا حتمی آؤٹ پٹ آخری **Model Response**.
1. ایجنٹ کی مزید جانچ کے لیے اضافی پرامپٹس بھیجیں۔ آپ موجودہ پرامپٹ کو **User prompt** فیلڈ میں کلک کر کے اور موجودہ پرامپٹ کی جگہ نیا پرامپٹ لکھ کر تبدیل کر سکتے ہیں۔
1. ایجنٹ کی جانچ مکمل ہونے پر، آپ **ٹرمینل** میں **CTRL/CMD+C** لکھ کر سرور روک سکتے ہیں۔

## مسائل کا ازالہ

اگر انحصارات کی تنصیب ناکام ہو جائے، تو Python ورژن اور ٹرمینل
آؤٹ پٹ دیکھیں، پھر ورچوئل ماحول فعال کرنے کے بعد دوبارہ کوشش کریں۔ اگر ایجنٹ
جڑ نہ سکے، تو تیار کردہ پورٹ اور سرور کے ٹرمینل آؤٹ پٹ کو دیکھیں۔

## اسائنمنٹ

اپنی **server.py** فائل میں ایک اضافی ٹول اندراج شامل کرنے کی کوشش کریں (مثلاً: کسی عدد کا جذر واپس کریں)ایسے اضافی پرامپٹس بھیجیں جن کے لیے ایجنٹ کو آپ کا نیا ٹول (یا موجودہ ٹولز استعمال کرنے پڑیں)۔ نئے شامل کیے گئے ٹولز لوڈ کرنے کے لیے سرور دوبارہ شروع کرنا نہ بھولیں۔

## حل

[حل](./solution/README.md)

## اہم نکات

اس باب کے اہم نکات یہ ہیں:

- Microsoft Foundry Toolkit، MCP سرورز اور ان کے ٹولز استعمال کر سکتا ہے۔
- آپ MCP سرورز میں نئے ٹولز شامل کر کے بدلتی ہوئی ضروریات کے مطابق ایجنٹ کی صلاحیتیں بڑھا سکتے ہیں۔
- Microsoft Foundry Toolkit میں حسبِ ضرورت ٹولز بنانے کے لیے MCP سرور ٹیمپلیٹس شامل ہیں۔

## اپنی سمجھ جانچیں

چلتے ہوئے سرور میں ٹول شامل کرنے کے بعد آپ کو کیا کرنا چاہیے؟
سرور دوبارہ شروع کریں، پھر دیکھیں کہ ہوسٹ نیا ٹول دریافت کر کے استعمال کرتا ہے۔

## اضافی وسائل

- [Microsoft Foundry Toolkit کی دستاویزات](https://aka.ms/AIToolkit/doc)

## اگلا کیا ہے

واپس جائیں [سیکھنے کے راستے پر](../README.md#your-learning-path) جاری رکھنے کے لیے
بنیادی اسباق اور سیکیورٹی کا مرحلہ۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->