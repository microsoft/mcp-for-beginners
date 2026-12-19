# خادم MCP عبر stdio - حل .NET

يستهدف هذا الدرس [مواصفات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) مع C# الرسمي# SDK 2.4.1.

## نظرة عامة

يتواصل هذا الحل عبر الإدخال والإخراج القياسيين بدلاً من فتح مستمع HTTP. تنفّذ SDK آليات الاكتشاف وبيانات الإصدار والإمكانات لكل طلب، وحقول `resultType` .

## ما ستتعلمه

تشغيل خادم stdio وفحص أدواته الأربع.

## المتطلبات الأساسية

- [حزمة تطوير برامج .NET 10، الإصدار 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (وقت التشغيل 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) لاستخدام Inspector 2.18.0
- معرفة أساسية بحقن التبعيات في .NET
- راجع [درس stdio](../../README.md).

## تعليمات الإعداد

نفّذ هذه الأوامر من هذا الدليل.

### الخطوة 1: استعادة التبعيات

```bash
dotnet restore
```

### الخطوة 2: إنشاء المشروع

```bash
dotnet build
```

## تشغيل الخادم

يعمل خادم stdio بطريقة مختلفة عن الخادم القديم المستند إلى HTTP. فبدلاً من بدء تشغيل خادم ويب، يتواصل عبر stdin/وstdout:

```bash
dotnet run
```

**مهم**: سيبدو الخادم وكأنه متوقف عن الاستجابة - وهذا طبيعي! فهو ينتظر رسائل JSON-RPC من stdin.
يسجّل الخادم الأسماء والأرقام المقدمة إلى stderr. استخدم أمثلة
غير حساسة وراجع السجلات قبل مشاركتها.

## اختبار الخادم

لإجراء الفحوصات الآلية، اتبع [تعليمات اختبارات .NET](../../../tests/dotnet/README.md) من نسخة كاملة من المستودع. فهي تثبّت إصدار البروتوكول `2026-07-28` وتختبر الاكتشاف والأدوات الأربع كلها.

### الطريقة 1: استخدام MCP Inspector (موصى به)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

سيؤدي ذلك إلى:
1. تشغيل خادمك كعملية فرعية
2. فتح واجهة ويب للاختبار
3. إتاحة اختبار جميع أدوات الخادم تفاعلياً

### الطريقة 2: الاختبار مباشرةً من سطر الأوامر

اعرض قائمة الأدوات من دون فتح واجهة المستخدم التفاعلية:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

إذا لم يتضمن سجل npm لديك إصدار Inspector المثبّت، فإن
[تعليمات اختبارات .NET](../../../tests/dotnet/README.md) توضح كيفية
إنشائه من المصدر. احرص على إبقاء `--protocol-era modern` لتجنب
الإعداد الافتراضي القديم لواجهة CLI.

### الأدوات المتاحة

يوفر الخادم الأدوات التالية:

- **add_numbers(a, b)**: جمع عددين
- **multiply_numbers(a, b)**: ضرب عددين
- **get_greeting(name)**: إنشاء تحية شخصية
- **get_server_info()**: الحصول على معلومات حول الخادم

تُستدعى أساليب C# بأسماء `AddNumbers`, `MultiplyNumbers`وما إلى ذلك؛ وينشر SDK الخاص بـ MCP C# أسماءها بصيغة snake_case، لذا استخدم هذه الأسماء عند استدعاء الأدوات.

### الاختبار باستخدام Claude Desktop

لاستخدام هذا الخادم مع Claude Desktop، أضف هذا الإعداد إلى `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

أنشئ المشروع أولاً واستخدم المسار المطلق إلى ملف DLL المترجم، لأن Claude
Desktop لا يبدأ تشغيل الخادم من هذا المجلد. ويساعد ذلك أيضاً على إبقاء مخرجات الإنشاء
خارج تدفق بروتوكول stdio.

## بنية المشروع

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## اختيار وسيلة النقل

يستخدم هذا التطبيق الطرفي `Host.CreateApplicationBuilder()` و `WithStdioServerTransport()`. أما لخدمة شبكية، فاستخدم العينة المنفصلة [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md)التي تستخدم ASP.NET Core و `app.MapMcp()`.

**ملاحظة حول الطريقة القديمة:** تم إهمال HTTP+SSE. لا يزال Streamable HTTP مدعوماً؛ لكنه ليس وسيلة النقل نفسها المستخدمة في أسلوب HTTP+SSE المهمل.

## ميزات التطوير

- **حقن التبعيات**: دعم كامل لـ DI للخدمات وتسجيل الأحداث
- **تسجيل منظّم**: تسجيل مناسب إلى stderr باستخدام `ILogger<T>`
- **سمات الأدوات**: تعريف واضح للأدوات باستخدام `[McpServerTool]` السمات
- **دعم العمليات غير المتزامنة**: تدعم جميع الأدوات العمليات غير المتزامنة
- **معالجة الأخطاء**: معالجة الأخطاء وتسجيلها بسلاسة

## نصائح للتطوير

- استخدم `ILogger` لتسجيل الأحداث (ولا تكتب أبداً مباشرةً إلى stdout)
- أنشئ المشروع باستخدام `dotnet build` قبل الاختبار
- اختبر باستخدام Inspector للتصحيح المرئي
- تُرسل جميع السجلات إلى stderr: `Program.cs` يضبط `LogToStandardErrorThreshold = LogLevel.Trace` على مسجل وحدة التحكم، الذي يكون هدفه الافتراضي stdout
- يتعامل الخادم مع إشارات الإيقاف بسلاسة

يوضح هذا الحل استخدام وسيلة نقل stdio مع .NET ومواصفات MCP الحالية
.

## استكشاف الأخطاء وإصلاحها

إذا تعذّر على Inspector بدء تشغيل الخادم، فتحقق من اكتمال `dotnet build` عملية الإنشاء ووجود
ملف DLL المترجم في المسار الموضح أعلاه.

## تحقق من فهمك

لماذا ينبغي إرسال سجلات الخادم إلى stderr؟ يحمل stdout رسائل MCP المرسلة إلى العميل.

## الملخص

يتعامل الخادم مع استدعاءات الأدوات عبر stdio من دون فتح منفذ HTTP.

## الخطوة التالية

تابع إلى [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->