# کیس اسٹڈی: API Management میں REST API کو MCP سرور کے طور پر ظاہر کریں

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** درمیانی۔ **وقت:** 20–40 منٹ، اکاؤنٹ کے سیٹ اپ اور
کلاؤڈ کی فراہمی کو چھوڑ کر۔ مکمل کریں [دستاویزی کیس](./docs-mcp/README.md)
اور پہلے [سیکیورٹی](../02-Security/README.md) کا جائزہ لیں۔ بغیر لاگت کی یہ مشق
صرف ذیل کے نمونہ منظرنامے کی ضرورت رکھتی ہے؛ اختیاری پورٹل واک تھرو کے لیے
Azure سبسکرپشن، API Management انسٹینس، درآمد شدہ REST
API، VS Code اور Copilot تک رسائی درکار ہے۔ Azure کے وسائل پر اخراجات آ سکتے ہیں۔

API اینڈپوائنٹ کسی آپریشن کا پتہ ہوتا ہے۔ گیٹ وے APIs کے سامنے موجود ہوتا ہے اور
درخواستوں پر ترتیب دیے گئے قواعد لاگو کرتا ہے۔ JSON Web Token (JWT) میں
اجازت دینے کے لیے استعمال ہونے والے دعوے شامل ہو سکتے ہیں؛ شرح کی حد ایک مقررہ وقت میں درخواستوں کی تعداد محدود کرتی ہے۔

## سیکھنے کے مقاصد

- وضاحت کریں کہ گیٹ وے کے ذریعے API آپریشن کس طرح MCP ٹول بنتا ہے۔
- صرف پڑھنے کے لیے آپریشن منتخب کریں اور اس کی رسائی اور شرح کی حد سے متعلق ضروریات کی نشاندہی کریں۔

Azure API Management، APIs کے سامنے گیٹ وے رکھتا ہے۔ آپ کی
ترتیب کے لحاظ سے، یہ اسناد کی جانچ، درخواستوں کی شرح محدود کرنے اور
درخواستوں کو بیک اینڈ اینڈپوائنٹس تک پہنچانے کا کام کر سکتا ہے۔ یہ
[AI گیٹ وے کی صلاحیتیں](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## MCP + Azure API Management کیوں؟

MCP ٹول موجودہ API آپریشن استعمال کر سکتا ہے۔ API Management منتخب
آپریشنز کو MCP سرور کے ذریعے ظاہر کرتا ہے اور آپ کی ترتیب کردہ گیٹ وے پالیسیاں لاگو کرتا ہے۔

## جائزہ

یہ کیس دریافت کرتا ہے کہ منتخب API آپریشنز کو MCP ٹولز کے طور پر کیسے ظاہر کیا جائے۔

اختیاری پورٹل ورک فلو میں
[API Management کی ہدایات](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
آپ کی تعیناتی میں ہدفی ریویژن کی معاونت کی الگ سے جانچ ضروری ہے۔
Streamable HTTP اینڈپوائنٹ کے لیے MCP 2026-07-28 کی معاونت کی تصدیق کے لیے،
ایک سخت جدید SDK کلائنٹ استعمال کریں
بھیجنے کے لیے `server/discover`، جانچنے کے لیے `supportedVersions`، اور آزمائش کرنے کے لیے
`tools/list` اور صرف پڑھنے کے لیے `tools/call`۔
[دستاویزی کلائنٹ](./docs-mcp/solution/python/README.md) ظاہر کرتا ہے
کہ دریافت کی حد کہاں ہے؛ APIM کی تعیناتی کے لیے اپنی توثیق کی ترتیب بھی درکار ہوتی ہے۔

## اہم خصوصیات

- منتخب کریں کہ کون سے آپریشنز کو ٹولز کے طور پر ظاہر کیا جائے۔
- ان آپریشنز کے لیے پالیسیاں ترتیب دیں، مثلاً شرح کی حد۔

## تعیناتی کے بغیر مشق کریں

ایک ایسی API کا تصور کریں جس میں `GET /orders/{id}` اور `DELETE /orders/{id}`ہوں۔ پہلے ٹول کے لیے
صرف پڑھنے کے لیے `GET` آپریشن منتخب کریں۔ اس کا مطلوبہ آرڈر ID،
کال کرنے والے کی مطلوبہ اجازت، اور آرڈر
موجود نہ ہونے کی صورت میں کیا ہونا چاہیے، یہ تحریر کریں۔ شرح کی حد گنجائش کا تحفظ کرتی ہے، لیکن رسائی کی اجازت نہیں دیتی؛ واضح کاروباری ضرورت اور منظوری کے بغیر حذف کرنے کا آپریشن
ظاہر نہ کریں۔

## اختیاری: API درآمد کریں

اگر آپ کے API Management انسٹینس میں کوئی API موجود نہیں ہے تو،
[بیک اینڈ API درآمد اور شائع کریں](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## اختیاری: API کو MCP سرور کے طور پر ظاہر کریں

API اینڈپوائنٹس ظاہر کرنے کے لیے، ان مراحل پر عمل کریں:

1. Azure Portal پر جائیں اور درج ذیل پتے پر کھولیں <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
اپنے API Management انسٹینس پر جائیں۔

1. بائیں مینو میں APIs منتخب کریں > MCP Servers > + نیا MCP Server بنائیں۔

1. API میں، MCP سرور کے طور پر ظاہر کرنے کے لیے REST API منتخب کریں۔

1. ٹولز کے طور پر ظاہر کرنے کے لیے ایک یا زیادہ API آپریشنز منتخب کریں۔ آپ تمام آپریشنز یا صرف مخصوص آپریشنز منتخب کر سکتے ہیں۔

    ![ظاہر کرنے کے لیے طریقے منتخب کریں](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. منتخب کریں **بنائیں**.

1. مینو کے اختیار پر جائیں **APIs** اور **MCP Servers**, آپ کو یہ نظر آنا چاہیے:

    ![مرکزی پین میں MCP سرور دیکھیں](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP سرور بن گیا ہے اور API آپریشنز ٹولز کے طور پر ظاہر کر دیے گئے ہیں۔ MCP سرور، MCP Servers پین میں درج ہے۔ URL کالم میں MCP سرور کا اینڈپوائنٹ دکھایا گیا ہے، جسے آپ جانچ کے لیے یا کلائنٹ ایپلیکیشن میں کال کر سکتے ہیں۔

## اختیاری: پالیسیاں ترتیب دیں

پالیسیاں XML قواعد ہیں جو درخواستوں پر لاگو ہوتے ہیں۔ درج ذیل مثال
کلائنٹ IP پتے کے لحاظ سے کالز محدود کرتی ہے۔ شرح کی حد توثیق یا اجازت کا متبادل نہیں ہے۔

اپنے MCP سرور کے لیے شرح کی حد کی پالیسی ترتیب دینے کا طریقہ یہ ہے:

1. پورٹل میں، APIs کے تحت، منتخب کریں **MCP Servers**.

1. اپنا بنایا ہوا MCP سرور منتخب کریں۔

1. بائیں مینو میں، MCP کے تحت، منتخب کریں **Policies**.

1. پالیسی ایڈیٹر میں، وہ پالیسیاں شامل یا ترمیم کریں جنہیں آپ MCP سرور کے ٹولز پر لاگو کرنا چاہتے ہیں۔ پالیسیاں XML فارمیٹ میں لکھی جاتی ہیں۔ مثال کے طور پر، آپ MCP سرور کے ٹولز پر کالز محدود کرنے کے لیے پالیسی شامل کر سکتے ہیں (اس مثال میں، ہر کلائنٹ IP پتے سے ہر 30 سیکنڈ میں 5 کالز)۔ شرح محدود کرنے کے لیے یہ XML استعمال کریں:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    پالیسی ایڈیٹر کی تصویر یہ ہے:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## آزما کر دیکھیں

آئیے تصدیق کریں کہ ہمارا MCP سرور حسبِ توقع کام کر رہا ہے۔

> [!NOTE]
> Azure API Management فی الحال اس سرور کو Streamable
> HTTP `/mcp` اینڈپوائنٹ کے ذریعے ظاہر کرتا ہے۔ پرانا HTTP+SSE `/sse` ٹرانسپورٹ متروک قرار دیا گیا ہے اور
> اسے صرف پرانے کلائنٹس کے ساتھ استعمال کیا جانا چاہیے۔

VS Code میں GitHub Copilot میزبان ایپلیکیشن ہے؛ یہ ہر ترتیب شدہ سرور کے لیے ایک MCP کلائنٹ
بناتا ہے۔ مقامی سیٹ اپ کے لیے استعمال کریں **MCP: Add Server** اور سرور کو محفوظ کریں
مقام پر **Copilot Global** یا، دستیاب ہونے پر، ورک اسپیس کی جڑ میں `.mcp.json`.
ان مقامی مقامات میں یہ `mcpServers` اسکیما استعمال ہوتا ہے:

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

استعمال نہ کریں `.vscode/mcp.json` نئے Copilot سیٹ اپ کے لیے۔ یہ ایڈیٹر کے زیر انتظام فائل
متروک Local ہارنس کا `servers` اسکیما استعمال کرتی ہے۔ دیکھیں
[VS Code کی MCP کنفیگریشن گائیڈ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
تازہ ترین مقامات اور مطابقت کی تفصیلات کے لیے۔

اگر آپ کے APIM پروڈکٹ کے لیے سبسکرپشن کلید درکار ہے تو، ترتیب دیں
**Ocp-Apim-Subscription-Key**. رسائی کا یہ مخصوص APIM طریقہ
OAuth بیئرر ٹوکن نہیں ہے۔ کلید بغیر کسی `Bearer` سابقے کے فراہم کریں، اور اسے کسی مشترکہ کنفیگریشن فائل میں
محفوظ نہ کریں۔ مقامی کنفیگریشن کسی ماحولیاتی متغیر کا حوالہ دے سکتی ہے:
مثلاً:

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

ماحولیاتی متغیر مقرر کریں `APIM_KEY` اس ماحول میں جو Copilot میزبان کو دستیاب ہو۔
OAuth سے محفوظ MCP تعیناتی کے لیے، دیکھیں
[APIM کی MCP سیکیورٹی رہنمائی](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
اور [موجودہ MCP اجازت کی specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
سبسکرپشن کلید صارف کی اجازت کا متبادل نہیں ہے۔

APIM کے منسلک اسکرین شاٹس ایڈیٹر کے زیر انتظام پہلے کے سیٹ اپ کو دکھاتے ہیں اور شاید
Copilot کے موجودہ UI سے مطابقت نہ رکھتے ہوں۔ اس سبق میں VS Code کے UI مراحل اور ریموٹ
اینڈپوائنٹ کی جانچ نہیں کی گئی۔

### Agent mode استعمال کریں

مقامی Copilot مقام کے ذریعے سرور شامل کرنے کے بعد، Agent mode کھولیں
اور دیکھیں کہ آیا اس کے ٹولز فہرست میں دکھائی دیتے ہیں۔ موجودہ UI،
منسلک اسکرین شاٹس سے مختلف ہو سکتا ہے، جن میں پہلے کا سیٹ اپ ورک فلو دکھایا گیا ہے۔

آپ کو کچھ اس طرح Tools آئیکن نظر آنا چاہیے، جہاں آپ کے سرور کے ظاہر کردہ ٹولز درج ہوں گے:

![سرور کے ٹولز](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. ٹولز کے آئیکن پر کلک کریں؛ آپ کو کچھ اس طرح ٹولز کی فہرست نظر آنی چاہیے:

    ![ٹولز](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. ٹول چلانے کے لیے چیٹ میں ایک پرامپٹ درج کریں۔ مثال کے طور پر، اگر آپ نے آرڈر کی معلومات حاصل کرنے والا ٹول منتخب کیا ہے تو آپ ایجنٹ سے کسی آرڈر کے بارے میں پوچھ سکتے ہیں۔ مثال کے طور پر یہ پرامپٹ استعمال کریں:

    ```text
    get information from order 2
    ```

    اب آپ کو ٹول چلانے کی اجازت طلب کرنے والا ٹولز آئیکن دکھائی دے گا۔ جاری رکھنے کے لیے منتخب کریں؛ اس کے بعد آپ کو کچھ اس طرح کا نتیجہ نظر آنا چاہیے:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## جانچ اور خرابیوں کا ازالہ

صرف پڑھنے کے لیے آرڈر ٹول کے لیے، توقع کریں کہ کال کرنے والے کو وہ آرڈر دکھائی دے گا جسے پڑھنے کی اسے
اجازت ہے، یا اگر آرڈر موجود نہ ہو تو واضح خرابی ملے گی۔ درست جواب
بیک اینڈ پر منحصر ہے؛ اس بات کی ضمانت نہیں کہ مثال والا آرڈر ID موجود ہو۔
اگر سرور VS Code میں فہرست میں نہیں ہے تو، URL اور کنفیگریشن کا تقابل
[VS Code کی MCP کنفیگریشن گائیڈ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
سے کریں۔ درخواست مسترد ہونے پر، APIM سبسکرپشن اور اجازت کی پالیسی دیکھیں؛
کلیدیں کبھی بھی سورس کنٹرول والی فائلوں میں نہ چسپاں کریں۔ اگر دریافت ناکام ہو تو،
یہ فرض کرنے کے بجائے کہ کوئی HTTP
اینڈپوائنٹ موجودہ ہے، تعینات شدہ گیٹ وے کے معاون پروٹوکول ورژن کی تصدیق کریں۔

## خلاصہ

گیٹ وے منتخب API آپریشنز کو ٹولز کے طور پر ظاہر کرتا ہے اور ترتیب شدہ
پالیسیاں لاگو کرتا ہے۔ انتخاب، اجازت اور شرح کی حد الگ الگ فیصلے ہیں۔
اس مشق کے لیے بنائے گئے وسائل مزید درکار نہ ہوں تو انہیں حذف کریں،
اور اپنی تنظیم کی صفائی اور ڈیٹا برقرار رکھنے کی پالیسیوں پر عمل کریں۔


## حوالہ جات

مزید جاننے کے لیے یہ ملاحظہ کریں:

- [Azure API Management اور MCP کا ٹیوٹوریل](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python نمونہ: Azure API Management کے ذریعے ریموٹ MCP سرورز کو محفوظ بنائیں (تجرباتی)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP کلائنٹ اجازت کی لیب](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [APIs درآمد اور منظم کرنے کے لیے VS Code کی Azure API Management ایکسٹینشن استعمال کریں](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Azure API Center میں ریموٹ MCP سرورز رجسٹر اور دریافت کریں](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) بہترین ریپو جس میں Azure API Management کی AI صلاحیتوں کی بہت سی مثالیں ہیں
- [AI Gateway ورکشاپس](https://azure-samples.github.io/AI-Gateway/)  اس میں Azure Portal کے ذریعے ورکشاپس شامل ہیں، جو AI صلاحیتوں کا جائزہ لینے کا بہترین طریقہ ہے۔

## اگلا کیا ہے

- پچھلا اختیاری کیس: [Azure DevOps اور YouTube](./UpdateADOItemsFromYT.md)
- اگلا اختیاری کیس: [سوشل پبلشنگ](./publora-social-publishing.md)
- واپس جائیں: [کیس اسٹڈیز کا جائزہ](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->