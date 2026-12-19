# مطالعهٔ موردی: نمایش REST API در API Management به‌عنوان یک سرور MCP

این درس به [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** متوسط. **زمان:** ۲۰ تا ۴۰ دقیقه، بدون احتساب راه‌اندازی حساب و
تأمین منابع ابری. ابتدا [مطالعهٔ موردی مستندات](./docs-mcp/README.md)
را تکمیل کنید و [امنیت](../02-Security/README.md) را بررسی کنید. تمرین رایگان
زیر فقط به سناریوی نمونه نیاز دارد؛ راهنمای اختیاری پورتال
به اشتراک Azure، یک نمونهٔ API Management، یک REST API واردشده،
VS Code و دسترسی Copilot نیاز دارد. منابع Azure ممکن است هزینه داشته باشند.

نقطهٔ پایانی API نشانی یک عملیات است. یک دروازه جلوی یک
API قرار می‌گیرد و قوانین پیکربندی‌شده را روی درخواست‌ها اعمال می‌کند. یک توکن وب JSON (JWT) می‌تواند
ادعاهای مورد استفاده برای مجوزدهی را در خود داشته باشد؛ محدودیت نرخ، تعداد درخواست‌ها را در یک بازهٔ زمانی محدود می‌کند.

## اهداف یادگیری

- توضیح دهید که چگونه یک عملیات API از طریق یک دروازه به ابزار MCP تبدیل می‌شود.
- یک عملیات فقط‌خواندنی انتخاب کنید و نیازهای دسترسی و محدودیت نرخ آن را مشخص کنید.

Azure API Management دروازه‌ای را جلوی APIها قرار می‌دهد. بسته به
پیکربندی شما، می‌تواند اعتبارنامه‌ها را بررسی کند، نرخ درخواست‌ها را محدود کند و درخواست‌ها را به
نقاط پایانی بک‌اند هدایت کند. همچنین قابلیت‌های
[دروازهٔ هوش مصنوعی](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## چرا MCP + Azure API Management؟

یک ابزار MCP می‌تواند از یک عملیات API موجود استفاده کند. API Management عملیات منتخب را از طریق یک
سرور MCP در معرض استفاده قرار می‌دهد و هم‌زمان خط‌مشی‌های دروازه‌ای را که پیکربندی می‌کنید اعمال می‌کند.

## نمای کلی

این مطالعهٔ موردی بررسی می‌کند که چگونه عملیات API منتخب را به‌عنوان ابزارهای MCP در معرض استفاده قرار دهیم.

روند اختیاری پورتال از
[دستورالعمل‌های API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
پشتیبانی استقرار شما از بازبینی هدف باید جداگانه آزمایش شود.
برای تأیید پشتیبانی از MCP 2026-07-28 برای نقطهٔ پایانی Streamable HTTP،
از یک کلاینت SDK مدرن و سخت‌گیرانه
برای ارسال `server/discover`، بازرسی `supportedVersions`و آزمایش
`tools/list` و یک عملیات فقط‌خواندنی `tools/call`استفاده کنید. کلاینت
[مستندات](./docs-mcp/solution/python/README.md) مرز کشف را نشان می‌دهد؛ استقرار APIM همچنین به پیکربندی احراز هویت مخصوص خود نیاز دارد.
؛ استقرار APIM همچنین به پیکربندی احراز هویت مخصوص خود نیاز دارد.

## ویژگی‌های کلیدی

- انتخاب کنید کدام عملیات به‌عنوان ابزار در معرض استفاده قرار بگیرند.
- برای آن عملیات، خط‌مشی‌هایی مانند محدودیت نرخ پیکربندی کنید.

## تمرین بدون استقرار

یک API را با `GET /orders/{id}` و `DELETE /orders/{id}`تصور کنید. عملیات
فقط‌خواندنی `GET` را برای نخستین ابزار انتخاب کنید. شناسهٔ سفارش موردنیاز،
مجوز لازم برای فراخواننده و رفتار مورد انتظار در صورت
نبودن سفارش را یادداشت کنید. محدودیت نرخ از ظرفیت محافظت می‌کند، اما دسترسی را مجاز نمی‌کند؛
عملیات حذف را بدون نیاز تجاری و تأیید صریح در معرض استفاده قرار ندهید.

## اختیاری: وارد کردن یک API

اگر نمونهٔ API Management شما API ندارد، دستورالعمل
[وارد کردن و انتشار یک API بک‌اند](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## اختیاری: نمایش یک API به‌عنوان سرور MCP

برای نمایش نقاط پایانی API، این مراحل را دنبال می‌کنیم:

1. به Azure Portal و نشانی زیر بروید <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
به نمونهٔ API Management خود بروید.

1. در منوی سمت چپ، APIs را انتخاب کنید > MCP Servers > + Create new MCP Server را انتخاب کنید.

1. در بخش API، یک REST API را برای نمایش به‌عنوان سرور MCP انتخاب کنید.

1. یک یا چند عملیات API را برای نمایش به‌عنوان ابزار انتخاب کنید. می‌توانید همهٔ عملیات یا فقط عملیات مشخصی را انتخاب کنید.

    ![روش‌های قابل‌نمایش را انتخاب کنید](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. روی **Create**.

1. به گزینهٔ منو بروید **APIs** و **MCP Servers**, باید موارد زیر را ببینید:

    ![سرور MCP را در پنل اصلی ببینید](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    سرور MCP ایجاد شده و عملیات API به‌عنوان ابزار در معرض استفاده قرار گرفته‌اند. سرور MCP در پنل MCP Servers فهرست شده است. ستون URL نقطهٔ پایانی سرور MCP را نشان می‌دهد که می‌توانید برای آزمایش یا در یک برنامهٔ کلاینت آن را فراخوانی کنید.

## اختیاری: پیکربندی خط‌مشی‌ها

خط‌مشی‌ها قواعد XML هستند که روی درخواست‌ها اعمال می‌شوند. نمونهٔ زیر فراخوانی‌ها را
بر اساس نشانی IP کلاینت محدود می‌کند. محدودیت نرخ جایگزین احراز هویت یا مجوزدهی نیست.

در اینجا روش تنظیم خط‌مشی برای محدود کردن نرخ درخواست‌های سرور MCP آمده است:

1. در پورتال، زیر بخش APIs، گزینهٔ **MCP Servers**.

1. را انتخاب کنید. سرور MCPای را که ایجاد کرده‌اید انتخاب کنید.

1. در منوی سمت چپ، زیر بخش MCP، گزینهٔ **Policies**.

1. را انتخاب کنید. در ویرایشگر خط‌مشی، خط‌مشی‌هایی را که می‌خواهید روی ابزارهای سرور MCP اعمال شوند اضافه یا ویرایش کنید. خط‌مشی‌ها با قالب XML تعریف می‌شوند. برای مثال، می‌توانید خط‌مشی‌ای اضافه کنید تا فراخوانی‌های ابزارهای سرور MCP را محدود کند (در این مثال، ۵ فراخوانی در هر ۳۰ ثانیه برای هر نشانی IP کلاینت). در ادامه XMLای آمده است که محدودیت نرخ را اعمال می‌کند:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    تصویری از ویرایشگر خط‌مشی در اینجا آمده است:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## آن را امتحان کنید

مطمئن شویم که سرور MCP ما طبق انتظار کار می‌کند.

> [!NOTE]
> Azure API Management در حال حاضر این سرور را از طریق نقطهٔ پایانی
> HTTP `/mcp` Streamable ارائه می‌کند. انتقال قدیمی‌تر HTTP+SSE `/sse` منسوخ شده است و
> باید فقط با کلاینت‌های قدیمی استفاده شود.

VS Code با GitHub Copilot برنامهٔ میزبان است؛ این برنامه برای هر سرور پیکربندی‌شده یک کلاینت MCP ایجاد می‌کند. برای راه‌اندازی بومی، از
استفاده کنید و **MCP: Add Server** را ذخیره کنید
تا سرور به **Copilot Global** یا، در صورت ارائه، به ریشهٔ فضای کاری `.mcp.json`.
افزوده شود. این مقصدهای بومی از طرح‌وارهٔ `mcpServers` استفاده می‌کنند:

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

برای راه‌اندازی جدید Copilot از `.vscode/mcp.json` استفاده نکنید. آن فایل مدیریت‌شده از طریق ویرایشگر
طرح‌وارهٔ `servers` مربوط به Local harness منسوخ‌شده را به‌کار می‌برد. برای اطلاعات بیشتر، راهنمای پیکربندی MCP در
[VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
را دربارهٔ مقصدهای فعلی و جزئیات سازگاری ببینید.

اگر محصول APIM شما به کلید اشتراک نیاز دارد،
**Ocp-Apim-Subscription-Key**. را پیکربندی کنید. این سازوکار دسترسی ویژهٔ APIM، یک
توکن حامل OAuth نیست. کلید را بدون پیشوند ارائه کنید و آن را در یک فایل پیکربندی مشترک `Bearer` ذخیره نکنید. پیکربندی بومی می‌تواند به یک متغیر محیطی ارجاع دهد:
یک متغیر محیطی:
تعریف کنید:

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

مقدار `APIM_KEY` را در محیطی تنظیم کنید که میزبان Copilot به آن دسترسی دارد. برای یک استقرار MCP محافظت‌شده با
OAuth، از
[راهنمای امنیت MCP در APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
و [مشخصات فعلی مجوزدهی MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
پیروی کنید؛ کلید اشتراک جایگزین مجوزدهی کاربر نیست.

تصاویر صفحهٔ پیوندشدهٔ APIM، راه‌اندازی قدیمی‌تری را نشان می‌دهند که از طریق ویرایشگر مدیریت می‌شد و ممکن است
با رابط کاربری فعلی Copilot مطابقت نداشته باشند. مراحل رابط کاربری VS Code و نقطهٔ پایانی راه‌دور
در این درس آزمایش نشده‌اند.

### از حالت Agent استفاده کنید

پس از افزودن سرور از طریق یکی از مقصدهای بومی Copilot، حالت Agent را باز کنید
و بررسی کنید که آیا ابزارهای آن فهرست شده‌اند. رابط کاربری فعلی ممکن است با
تصاویر صفحهٔ پیوندشده که روند راه‌اندازی قدیمی‌تری را نشان می‌دهند متفاوت باشد.

باید نمادی برای ابزارها، مانند تصویر زیر، وجود داشته باشد که ابزارهای نمایش‌داده‌شده از سرور شما در آن فهرست شده‌اند:

![ابزارهای سرور](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. روی نماد ابزارها کلیک کنید تا فهرستی از ابزارها مانند زیر ببینید:

    ![ابزارها](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. برای فراخوانی ابزار، در گفت‌وگو درخواستی وارد کنید. برای مثال، اگر ابزاری را برای دریافت اطلاعات یک سفارش انتخاب کرده‌اید، می‌توانید دربارهٔ سفارشی از عامل سؤال کنید. نمونه‌ای از درخواست:

    ```text
    get information from order 2
    ```

    اکنون نمادی برای ابزارها به شما نشان داده می‌شود که از شما می‌خواهد فراخوانی یک ابزار را ادامه دهید. برای ادامه انتخاب کنید؛ سپس باید خروجی‌ای مانند زیر ببینید:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## بررسی و عیب‌یابی

برای ابزار فقط‌خواندنی سفارش، انتظار پاسخ دربارهٔ سفارشی را داشته باشید که فراخواننده مجاز به خواندن آن است،
یا در صورت نبودن سفارش، یک خطای صریح دریافت کنید. پاسخ دقیق
به بک‌اند بستگی دارد؛ تضمینی نیست که شناسهٔ سفارش نمونه وجود داشته باشد.
اگر سرور در VS Code فهرست نشده است، URL و پیکربندی را با راهنمای پیکربندی MCP در
[VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
مقایسه کنید. برای درخواست ردشده، اشتراک APIM و خط‌مشی مجوزدهی را بررسی کنید؛
هرگز کلیدها را در فایل‌هایی که تحت کنترل نسخه هستند قرار ندهید. اگر کشف ناموفق بود، نسخهٔ پروتکل پشتیبانی‌شده در
دروازهٔ مستقرشده را بررسی کنید و فرض نکنید که یک نقطهٔ پایانی HTTP
به‌روز است.

## خلاصه

دروازه، عملیات API منتخب را به‌عنوان ابزار در معرض استفاده قرار می‌دهد و خط‌مشی‌های پیکربندی‌شده را
اعمال می‌کند. انتخاب، مجوزدهی و محدودیت نرخ تصمیم‌هایی جداگانه هستند.
پس از پایان نیاز، هر منبعی را که برای این تمرین ایجاد کرده‌اید، مطابق
خط‌مشی‌های پاک‌سازی و نگهداری سازمان خود حذف کنید.


## مراجع

در ادامه می‌توانید اطلاعات بیشتری کسب کنید:

- [آموزش Azure API Management و MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [نمونهٔ Python: ایمن‌سازی سرورهای MCP راه‌دور با استفاده از Azure API Management (آزمایشی)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [آزمایشگاه مجوزدهی کلاینت MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [استفاده از افزونهٔ Azure API Management برای VS Code جهت وارد کردن و مدیریت APIها](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [ثبت و کشف سرورهای MCP راه‌دور در Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [دروازهٔ هوش مصنوعی](https://github.com/Azure-Samples/AI-Gateway) مخزن عالی‌ای که قابلیت‌های متعدد هوش مصنوعی را با Azure API Management نشان می‌دهد
- [کارگاه‌های دروازهٔ هوش مصنوعی](https://azure-samples.github.io/AI-Gateway/)  شامل کارگاه‌هایی با استفاده از Azure Portal است که راهی عالی برای ارزیابی قابلیت‌های هوش مصنوعی به‌شمار می‌رود.

## گام بعدی

- مطالعهٔ موردی اختیاری قبلی: [Azure DevOps و YouTube](./UpdateADOItemsFromYT.md)
- مطالعهٔ موردی اختیاری بعدی: [انتشار در شبکه‌های اجتماعی](./publora-social-publishing.md)
- بازگشت به: [مرور کلی مطالعات موردی](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->