# .NET نمونہ: Foundry Toolbox کے ساتھ ہوسٹ کیا گیا ایجنٹ

**اختیاری — کلاؤڈ درکار ہے.** یہ نمونہ اس کا حصہ ہے
[سبق 5.18](../README.md)، جو مفت ابتدائی ٹریک سے باہر ہے۔

> [!WARNING]
> **Azure درکار ہے (بامعاوضہ وسائل).** آپ کو Azure سبسکرپشن، ایک
> Microsoft Foundry پروجیکٹ درکار ہے جس میں ٹول باکس ہو، اور ایک تعینات کردہ ماڈل۔ یہ
> وسائل موجود رہنے کے دوران پیسے خرچ ہو سکتے ہیں۔ عمل کریں
> [صفائی](#clean-up) جب آپ کام مکمل کر لیں۔

<!-- Separate callouts. -->

> یہ سبق اس ہدف کے لیے ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ہوسٹ کردہ اینڈ پوائنٹ سے متعلق وضاحت:** یہ ہدف اس کورس کے مقامی کوڈ
اور ٹولنگ پر لاگو ہوتا ہے، ہوسٹ کردہ Foundry Toolbox اینڈ پوائنٹ پر نہیں۔ یہ نمونہ اس بات کی تصدیق نہیں کرتا کہ
یہ اینڈ پوائنٹ MCP کا کون سا ورژن استعمال کرتا ہے۔ انحصار کرنے سے پہلے
[سبق 5.18](../README.md) میں وضاحت پڑھیں، اس سے پہلے کہ آپ کسی بھی `2026-07-28` رویہ پر بھروسا کریں، اور
پیش رفت دیکھیں [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## یہاں کیا ہے

| پروجیکٹ | مقصد |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | پر ہوسٹ کیا گیا ایجنٹ `http://localhost:8088`۔ یہ اپنے ٹولز ایسے ٹول باکس سے حاصل کرتا ہے جس میں `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | ایجنٹ کو ایک سوال بھیجتا ہے اور منظوری درکار ہونے والے کسی بھی ٹول کے چلنے سے پہلے آپ سے پوچھتا ہے۔ |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | منظوری کی جانچ۔ کوئی پیکیج انحصار نہیں، اس لیے جانچنا آسان ہے۔ |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | منظوری کی جانچ کے آف لائن اسموک ٹیسٹ۔ Azure درکار نہیں۔ |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | آپ کی ترتیبات کے لیے سانچہ۔ اسے نقل کر کے یہاں رکھیں `.env`؛ اسے کبھی commit نہ کریں `.env`. |

`HostedAgent` استعمال کرتا ہے `Microsoft.Agents.AI.Foundry` اور
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`، جو
پری ریلیز پیکیجز ہیں۔

## ضروریات

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- ایک Azure سبسکرپشن، ایک Foundry پروجیکٹ، ایک تعینات کردہ چیٹ ماڈل، اور ایک
  ٹول باکس۔ منظوری کے ڈیمو کے لیے، ٹول باکس کے ایک ٹول کو
  `require_approval=always`نشان زد کریں۔ دیکھیں
  [ٹول باکس کا اینڈ پوائنٹ حاصل کریں](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- یہ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  کے ساتھ سائن ان کیا ہوا ہو `az login`، اور اسے پروجیکٹ تک رسائی حاصل ہو۔

## سیٹ اپ

یہ کمانڈز اس `dotnet` فولڈر سے چلائیں:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ترمیم کریں `.env` اور یہ سیٹ کریں:

- `FOUNDRY_PROJECT_ENDPOINT`: آپ کے پروجیکٹ کا اینڈ پوائنٹ،
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: آپ کے ماڈل کی تعیناتی کا نام۔
- `TOOLBOX_NAME`: آپ کے ٹول باکس کا نام۔

اگر ان میں سے کوئی بھی موجود نہ ہو تو ایجنٹ ایک خرابی کے ساتھ رک جاتا ہے۔ `AddFoundryToolboxes`
ٹول باکس کے صارف اینڈ پوائنٹ سے منسلک ہوتا ہے، اس لیے یہ نمونہ ہمیشہ
ٹول باکس کا طے شدہ ورژن استعمال کرتا ہے۔ نیا ورژن استعمال کرنے کے لیے اسے پروموٹ کریں؛ دیکھیں
[ٹول باکس کا ورژن پن کریں](../README.md#pin-a-toolbox-version).

## آف لائن ٹیسٹ چلائیں

```bash
dotnet run --project tests
```

چلانے سے ہر جانچ کے لیے `PASS` چھاپا جاتا ہے، اور اگر کوئی بھی
جانچ ناکام ہو تو یہ صفر کے علاوہ کوڈ کے ساتھ ختم ہوتا ہے۔

## ایجنٹ اور کالر چلائیں

1. ایک ٹرمینل میں ہوسٹ کردہ ایجنٹ شروع کریں:

   ```bash
   dotnet run --project HostedAgent
   ```

2. دوسرے ٹرمینل میں ایسا سوال پوچھیں جس کے لیے آپ کے منظوری والے ٹول کی ضرورت ہو:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. جب ایجنٹ کسی ایسے ٹول کو استعمال کرنا چاہے جس کے لیے منظوری درکار ہو، تو کالر ٹول کا
   نام اور دلائل دکھاتا ہے اور پوچھتا ہے `Approve this MCP tool call? (y/N):`۔ ٹائپ کریں `n`
   ((یا Enter دبائیں)) اور تصدیق کریں کہ ٹول نہیں چلتا۔ کالر کو
   دوبارہ چلائیں اور ٹائپ کریں `y` تاکہ اسے چلنے دیا جائے۔

اگر آپ کالر میں ان پٹ ری ڈائریکٹ کرتے ہیں تو وہ منظوری کی ہر درخواست کو
پوچھے بغیر مسترد کر دیتا ہے۔ کالر کبھی بھی `"store": false`نہیں بھیجتا، کیونکہ ہوسٹ کو
ایسی محفوظ کردہ حالت درکار ہے جو آپ کے جواب کو اس کی درخواست سے ملائے۔ دیکھیں
[منظوری دینا آپ کے کوڈ کی ذمہ داری ہے](../README.md#approval-is-your-codes-job).

## صفائی

1. ایجنٹ کو Ctrl+C سے روکیں اور حذف کریں `.env`.
2. ٹول باکس اور اپنے بنائے ہوئے دیگر تمام وسائل حذف کریں۔ عمل کریں
   [کام مکمل ہونے پر صفائی کریں](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->