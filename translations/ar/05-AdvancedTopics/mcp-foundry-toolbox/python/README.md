# عينة Python: وكيل مستضاف باستخدام Foundry Toolbox

**اختياري — يتطلب السحابة.** تنتمي هذه العينة إلى
[الدرس 5.18](../README.md)، وهو خارج المسار المجاني للمبتدئين.

> [!WARNING]
> **يتطلب Azure (موارد مدفوعة).** تحتاج إلى اشتراك Azure و
> ومشروع Microsoft Foundry يتضمن صندوق أدوات، ونموذج منشور. قد
> تترتب تكاليف على هذه الموارد ما دامت موجودة. اتبع إرشادات
> [التنظيف](#clean-up) عند الانتهاء.

<!-- Separate callouts. -->

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**تنبيه بشأن نقطة النهاية المستضافة:** ينطبق هذا الهدف على الشيفرة والأدوات المحلية في هذه الدورة،
وليس على نقطة نهاية Foundry Toolbox المستضافة. لا تؤكد هذه العينة
إصدار MCP الذي تستخدمه نقطة النهاية. اقرأ التنبيه في
[الدرس 5.18](../README.md) قبل أن تعتمد على أي `2026-07-28` سلوك، و
تابع التقدم في [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## محتويات هذا القسم

| الملف | الغرض |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | وكيل مستضاف على `http://localhost:8088`. يستمد أدواته من صندوق أدوات يتضمن `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | يرسل سؤالًا إلى الوكيل ويطلب موافقتك قبل تشغيل أي أداة تتطلب الموافقة. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | التحقق من الموافقة: يستخدم المكتبة القياسية فقط، لذا يسهل اختباره. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | اختبارات دون اتصال بالإنترنت للتحقق من الموافقة. لا حاجة إلى Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | قالب لإعداداتك. انسخه إلى `.env`؛ ولا تودعه أبدًا `.env`. |

## المتطلبات الأساسية

- Python 3.13 أو إصدار أحدث.
- اشتراك Azure ومشروع Foundry ونموذج محادثة منشور و
  صندوق أدوات. لتجربة الموافقة، عيّن إحدى أدوات صندوق الأدوات على أنها
  `require_approval=always`. راجع
  [الحصول على نقطة نهاية صندوق الأدوات](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- يجب أن تكون [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  مسجّلًا للدخول باستخدام `az login`، مع إمكانية الوصول إلى المشروع.

## الإعداد

شغّل هذه الأوامر من هذا `python` المجلد:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

عدّل `.env` وحدّد ما يلي:

- `FOUNDRY_PROJECT_ENDPOINT`: نقطة نهاية مشروعك،
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: اسم نشر النموذج.
- `TOOLBOX_NAME`: اسم صندوق الأدوات. يستخدم الوكيل الإصدار الافتراضي لصندوق الأدوات
  الإصدار.
- اختياري `TOOLBOX_ENDPOINT`: حدّده إلى نقطة نهاية ذات إصدار
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) لتثبيت إصدار واحد
  من الإصدار. وتكون له الأولوية على `TOOLBOX_NAME`.

## تشغيل الاختبارات دون اتصال بالإنترنت

تتحقق هذه الاختبارات من قواعد الموافقة دون الحاجة إلى Azure:

```bash
python -m pytest -q
```

## تشغيل الوكيل والبرنامج المستدعي

1. ابدأ الوكيل المستضاف في نافذة طرفية:

   ```bash
   python main.py
   ```

2. في نافذة طرفية ثانية (مع تفعيل البيئة الافتراضية نفسها)، اطرح
   سؤالًا يتطلب موافقتك على استخدام الأداة:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. عندما يريد الوكيل استخدام أداة تتطلب الموافقة، يعرض البرنامج المستدعي اسم الأداة
   ومعاملاتها ويطلب منك `Approve this MCP tool call? (y/N):`أو `n`
   (أو اضغط Enter) ثم أكّد أن الأداة لم تعمل. شغّل البرنامج المستدعي
   مرة أخرى واكتب `y` لتشغيلها.

إذا مرّرت مدخلات إلى البرنامج المستدعي عبر أنبوب أو شغّلته دون نافذة طرفية، فسيرفض كل
طلب موافقة دون أن يسألك. لا يرسل البرنامج المستدعي أبدًا `"store": false`,
لأن المضيف يحتاج إلى حالة مخزّنة ليربط إجابتك بطلبه. راجع
[الموافقة مسؤولية شيفرتك](../README.md#approval-is-your-codes-job).

## التنظيف

1. أوقف الوكيل باستخدام Ctrl+C، واحذف `.env`، ثم
   ألغِ تفعيل البيئة الافتراضية واحذف `.venv` إذا لم تكن بحاجة إليها.
2. احذف صندوق الأدوات وأي موارد أخرى أنشأتها. اتبع إرشادات
   [التنظيف عند الانتهاء](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->