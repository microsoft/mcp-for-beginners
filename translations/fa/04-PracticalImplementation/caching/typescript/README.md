# کش‌گذاری یک کاتالوگ در TypeScript

> این درس با هدف [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

این نسخهٔ انتقال‌یافته از [درس کش‌گذاری](../README.md) همان کاتالوگ را با
SDK تایپ‌اسکریپت ارائه می‌کند. آزمون‌های آن تعداد درخواست‌هایی را می‌شمارند که در هر
سناریو از
[جدول شمارش واکشی](../README.md#count-the-requests-that-reach-the-server),
به سرور می‌رسند؛ پس ابتدا درس پایتون را تمام کنید.

## پیش‌نیازها و راه‌اندازی

از Node.js 26.14.0 استفاده کنید. در این پوشه:

```powershell
npm ci
npm run build
```

بسته‌های ماژولار client، server و core روی نسخهٔ 2.4.0 تثبیت شده‌اند و Zod روی نسخهٔ
4.6.7, `@types/node` روی نسخهٔ 26.0.0 و TypeScript روی نسخهٔ 6.0.3.

این `cross-spawn` نسخهٔ commit انتشار بالادستی 7.1.1 را تثبیت می‌کند
`f408280b07671b1c24d22c7282259016da80403a`، مطابق با قرارداد مخزن
برای وابستگی وصله‌شدهٔ ایجاد فرایند در ویندوز. npm یکپارچگی آرشیو
فایل قفل را بررسی می‌کند؛ نیازی به دور زدن TLS نیست.

## اجرا کنید

```powershell
npm run client
```

کلاینت سرور را از طریق stdio راه‌اندازی می‌کند و نتیجهٔ هر خواندن را چاپ می‌کند.
همانند درس پایتون، تکرار شمارهٔ پاسخ یعنی کلاینت آن خواندن را
از حافظهٔ پنهان خود ارائه کرده است:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

خروجی واقعی در خطوط بیشتری تورفته شده است. هر خواندن گزارش دو
درخواست می‌گیرد: یک `input_required` دور، سپس یک تلاش مجدد که پاسخ را همراه دارد.
هیچ‌کدام کش نمی‌شوند، بنابراین شماره‌ها می‌پرند.

`npm start` همان کاتالوگ را از طریق stdio برای هر کلاینت MCP ارائه می‌کند.

## درک فایل‌ها

| فایل | کارکرد |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | سرور کاتالوگ، یک `RequestLog` از هر درخواستی که به آن می‌رسد، و یک نقطهٔ پایانی Streamable HTTP درون‌فرایندی پشت توکن‌های bearer آزمایشی. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` برای یک زمینهٔ مجوزدهی، `createCatalogClient()`، و `readWithInput()` برای دورهای MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) و [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | نمایش stdio بالا. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | یک آزمون برای هر سناریوی شمارش واکشی. |

سرور از API سطح پایین `Server` استفاده می‌کند، چون کاتالوگ خودش
صفحه‌ها را کنترل می‌کند. راهنمای فهرست‌سازی را در سطح سرور با `cacheHints` تنظیم می‌کند و در هر خواندن، مانند سرور پایتون،
`ttlMs` و `cacheScope` را برمی‌گرداند.

`createCatalogClient()` تثبیت می‌کند `2026-07-28`، عبور می‌دهد `cachePartition` و یک
اختیاریِ مشترک `responseCacheStore`، و تکمیل خودکار MRTR را غیرفعال می‌کند.
بخش بعدی دلیلش را توضیح می‌دهد.

## نحوهٔ کش‌کردن کلاینت TypeScript

کلاینت TypeScript به‌طور پیش‌فرض کش می‌کند و برای هر
کلاینت یک مخزن درون‌حافظه‌ای خصوصی دارد. تفاوت‌هایش با کلاینت پایتون در آزمون‌ها آشکار می‌شوند:

| رفتار | پایتون `mcp` 2.3.0 | کلاینت TypeScript 2.4.0 |
| --- | --- | --- |
| فهرست بدون نشانگر | فقط صفحهٔ اول را کش می‌کند. | همهٔ صفحه‌ها را پیمایش می‌کند و یک تجمیع را با راهنمای صفحهٔ اول کش می‌کند. فهرست سرد در اینجا دو درخواست می‌فرستد. |
| فهرست دارای نشانگر، از جمله `""` | همیشه به سرور می‌رسد. خطای `-32602` ، صفحهٔ اول کش‌شده را حذف می‌کند. | همیشه به سرور می‌رسد. خطای `-32602` هیچ چیزی را حذف نمی‌کند، بنابراین آزمایشگاه می‌گذرد `cacheMode: 'refresh'` تا دوباره شروع کند. |
| بخش خصوصی | `CacheConfig(partition=...)` | گزینهٔ `cachePartition` . |
| ساعت | `CacheConfig(clock=...)` | `Date.now`، هنگام ساخت کلاینت خوانده می‌شود. آزمون‌ها شبیه‌سازی می‌کنند `Date` ابتدا. |
| تغییر فهرست یا به‌روزرسانی منبع در یک `subscriptions/listen` جریان | SDK ورودی را خودکار حذف می‌کند. | SDK ورودی را خودکار حذف می‌کند. |
| نتیجه‌ای که از طریق `input_required`، یا یک تلاش مجددِ بذرگذاری‌شده به‌دست آمده باشد | هرگز کش نمی‌شود. | `readResource()` نتیجهٔ نهایی یک تبادلِ تکمیل‌شدهٔ خودکار را فقط با URI به‌عنوان کلید کش می‌کند و آن ورودی را در اختیار تلاش مجددِ بذرگذاری‌شدهٔ بعدی می‌گذارد. |

مشخصات می‌گوید نتایجِ تلاش مجددی که همراه دارد `inputResponses` یا
`requestState` **نباید** کش شوند. همچنین می‌گوید کلاینت‌ها **نباید** ارائه کنند
پاسخ کش‌شده‌ای را برای درخواستی که روش یا پارامترهایش با
درخواستی که آن پاسخ را تولید کرده متفاوت است. ردیف آخر هر دو قاعده را نقض می‌کند. آزمون canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` این را ثابت می‌کند: یک تلاش مجددِ بذرگذاری‌شده `json` گزارش کش‌شده را دریافت می‌کند. `csv` را.

بنابراین کلاینت آزمایشگاه تنظیم می‌کند `inputRequired: { autoFulfill: false }`. سپس
`readResource()` یک `input_required` نتیجه را با
`UNSUPPORTED_RESULT_TYPE`رد می‌کند و `readWithInput()` هر دور را از طریق
`client.request()`پیش می‌برد؛ این سازوکار هرگز حافظهٔ پاسخ را نمی‌خواند یا در آن نمی‌نویسد. اگر
canary پس از ارتقای SDK شروع به شکست کرد، پیش از
حذف این محافظ، یادداشت‌های انتشار را بررسی کنید.

مشخصات هر صفحه را پاسخی مستقل و قابل کش توصیف می‌کند.
تجمیع، انتخاب طراحی SDK است؛ اینجا امن می‌ماند چون
سرور یک `cacheScope` را برای هر صفحه اعمال می‌کند، همان‌طور که مشخصات
الزام می‌کند.

## راستی‌آزمایی

```powershell
npm test
```

انتظار داشته باشید `pass 8` و `fail 0`. آزمون‌ها سرور را درون‌فرایندی از طریق
Streamable HTTP با یک `fetch`سفارشی اجرا می‌کنند، بنابراین چیزی به پورتی گوش نمی‌دهد. این
توکن‌های آزمایشی `Bearer local-alice` و `Bearer local-bob` جایگزین
اعتبارنامه‌های اعتبارسنجی‌شده هستند؛ احراز هویت واقعی نیستند.

برای تمرین، کاری کنید که `cachePartition()` یک مقدار ثابت برگرداند و
آزمون‌ها را دوباره اجرا کنید. آزمون تعویض فراخواننده شکست می‌خورد، چون نمایهٔ کش‌شدهٔ آلیس به باب ارائه می‌شود:
را

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

پیش از ادامه، هش را بازیابی کنید.

## خاستگاه منابع

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` و
  `ClientResponseCache` در `dist` بستهٔ منتشرشده.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` و `acceptedContent()`.
- [مشخصات کش‌گذاری](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  و [مشخصات صفحه‌بندی](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->