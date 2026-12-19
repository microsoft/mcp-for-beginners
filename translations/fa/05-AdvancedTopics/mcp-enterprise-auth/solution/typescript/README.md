# راهکار TypeScript برای آزمایشگاه احراز هویت سازمانی

> این درس با هدف [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

این پورت، قرارداد اصلی آزمایشگاه را درون‌فرایندی اجرا می‌کند و از همان صادرکننده‌های محلی،
مخاطبان و شناسه‌های کلاینتِ [راهکار Python](../python/README.md)استفاده می‌کند. این
به SDK مربوط به MCP نیازی ندارد، زیرا به‌جای انتقال MCP، صدور و بررسی توکن را پوشش می‌دهد. هر بار اجرا کلیدهای امضای خود را تولید می‌کند، بنابراین مخزن هیچ
کلیدی را نگه نمی‌دارد.
کلیدی را نگه نمی‌دارد.

## پیش‌نیازها

- Node.js 26.14.0
- بدون منابع ابری، حساب کاربری یا دسترسی به شبکه

## اجرای آن

از این پوشه اجرا کنید:

```powershell
npm ci
npm run build
npm test
```

انتظار می‌رود `tests 13`, `pass 13`، و `fail 0`را ببینید. برای چاپ خلاصهٔ بدون توکنِ هر سناریو، اجرا کنید
برای چاپ خلاصهٔ بدون توکن، اجرا کنید `npm start`.

## آزمون‌ها چه چیزی را ثابت می‌کنند

هر آزمون با یک ممیزی پایان می‌یابد که در `src/audit.ts`، هر توکن را بررسی می‌کند
که صادر یا پذیرفته شده است و اگر هر جریانی دسترسی را گسترش داده باشد، خطا می‌دهد. جریانی که باید
متوقف شود نیز نه پاسخ توکن دارد و نه نتیجهٔ ابزار.

| معیار | آزمون |
| --- | --- |
| سه مخاطب متمایز در تبادل ID-JAG، و سرور MCP یک ID-JAG را رد می‌کند | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| توکن اعتبارنامهٔ کلاینت موضوع کاربری ندارد و نمی‌تواند ابزاری را که به کاربر واگذار شده فراخوانی کند | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| توکن با مخاطب نادرست رد می‌شود، درحالی‌که توکن کنترل با مخاطب درست پذیرفته می‌شود | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| بازگشت به واگذاری کاربر وقتی EMA اعلام نشده باشد | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| شکست تمیز در صورت الزامی‌بودن EMA یا نبود مسیر جایگزین | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| ناهمخوانیِ `iss` RFC 9207 باعث می‌شود کلاینت پیش از هر درخواست توکن متوقف شود | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| ردشدن توکن تازه‌سازی به صدور مجدد مجوز با همان دامنه‌ها منجر می‌شود | `handles a declined refresh token by re-authorizing with the same scopes` |
| هیچ `offline_access` درخواستی در کار نیست اگر AS آن را فهرست نکرده باشد | `doesn't ask for offline_access when the AS doesn't list it` |
| تازه‌سازی هرگز دامنه‌ها را افزایش نمی‌دهد | `never lets a refresh add scopes` |
| نشانی‌های فرادادهٔ دارای مسیر، به‌ترتیب SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| اعتبارنامه‌ها بر اساس صادرکننده کلیدگذاری می‌شوند | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| واگذاری کاربر با PKCE، `resource`و ارتقای سطح احراز هویت | `user delegation steps up to notes:write and acts for Alice` |

اگر `iss` مقایسه را از `checkAuthorizationResponse` در
`src/client.ts`حذف کنید، دو آزمون RFC 9207 شکست می‌خورند.

## این پورت چه چیزهایی را تکرار نمی‌کند

آزمایشگاه Python این موارد را هم پوشش می‌دهد، اما این پورت نه:

- ارائه‌دهنده‌های احراز هویت MCP Python SDK در برابر نمونه‌های آزمایشی
- ثبت‌نام CIMD و DCR پس از جابه‌جایی سرور، و DCR `application_type`
- جدول‌های تخلف از ادعاهای ID-JAG و خط‌مشی گروه IdP
- آزمونی که سرآیندهای `Mcp-Method` یا `Mcp-Name` ناسازگار را می‌فرستد. سرور منابع آن‌ها را بررسی می‌کند، اما هیچ آزمونی در این پورت ناسازگاری‌ای نمی‌فرستد.
  سرور منابع آن‌ها را بررسی می‌کند، اما هیچ آزمونی در این پورت ناسازگاری‌ای نمی‌فرستد.
- بررسی‌های سازگاری رونوشت و README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->