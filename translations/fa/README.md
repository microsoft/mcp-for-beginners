# پروتکل زمینهٔ مدل (MCP) برای مبتدیان

![MCP برای مبتدیان](../../translated_images/fa/mcp-beginners.2ce2b317996369ff.webp) 

[![مشارکت‌کنندگان گیت‌هاب](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![مسائل گیت‌هاب](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![درخواست‌های ادغام گیت‌هاب](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![از درخواست‌های ادغام استقبال می‌کنیم](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![فهرست برترین‌های MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![ناظران گیت‌هاب](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![انشعاب‌های گیت‌هاب](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![ستاره‌های گیت‌هاب](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![دیسکورد Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

این برنامهٔ آموزشی متن‌باز، مبانی پروتکل زمینهٔ مدل را معرفی می‌کند (MCP) از طریق نمونه‌های واقعی و چندزبانه در دات‌نت (C#)، جاوا، تایپ‌اسکریپت، جاوااسکریپت، راست و پایتون. این برنامه برای توسعه‌دهندگان طراحی شده و بر روش‌های عملی ساخت گردش‌کارهای هوش مصنوعی ماژولار، مقیاس‌پذیر و امن تمرکز دارد؛ از نخستین سرور مبتنی بر درخواست شما گرفته تا کشف، مجوزدهی، آزمایش، استقرار، مسیریابی و مقیاس‌پذیری.

## آنچه یاد می‌گیرید

- میزبان‌ها، کلاینت‌ها، سرورها و قابلیت‌های MCP را توضیح دهید.
- نحوهٔ کار مدل بدون‌حالت و مبتنی بر درخواست MCP را توضیح دهید: نیازی به راه‌اندازی نشست نیست، سرورها خود را با `server/discover`معرفی می‌کنند و هر درخواست فرادادهٔ مخصوص خود را دارد.
- یک سرور MCP بسازید و آزمایش کنید و یک کلاینت را به آن متصل کنید.
- روش‌های امنیتی را در برنامه‌های MCP به‌کار بگیرید.
- از MCP در پروژه‌های عملی استفاده کنید و الگوهای پیشرفته را بررسی کنید.

## شروع سریع

به دانش پایهٔ برنامه‌نویسی، [گیت](https://git-scm.com/downloads), [ویژوال استودیو کد](https://code.visualstudio.com/)و [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)که شامل npm است، نیاز دارید.

1. مخزن را کلون کنید و در VS Code باز کنید:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   برای بارگیری بدون ترجمه‌ها، از دستورالعمل‌های sparse-checkout در [پشتیبانی چندزبانه](#multi-language-support).
2. را نصب و بسازید [نمونهٔ نخستین سرور تایپ‌اسکریپت](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. اجرا کنید `npm run inspector` طبق توضیحات نمونه. از نسخهٔ اصلاح‌شدهٔ Inspector 2.18.0 استفاده کنید، پروتکل جدید را انتخاب و متصل شوید و `add` را با `1` و `2`فراخوانی کنید؛ نتیجه باید `3`باشد. راهنمای [Inspector](./03-GettingStarted/13-mcp-inspector/README.md) ابزار و توصیهٔ امنیتی نسخهٔ 2.17.0 را توضیح می‌دهد.

   اگر بستهٔ Inspector در مخزن بسته‌های شما موجود نیست، از [دستورالعمل‌های ساخت از منبع](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)پیروی کنید، سپس این فرمان را از پوشهٔ نمونه اجرا کنید و مسیر CLI ساخته‌شده را جایگزین `<inspector-cli-path>` کنید:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
۴. با [درس نخستین سرور](./03-GettingStarted/01-first-server/README.md) و [مسیر یادگیری](#your-learning-journey)ادامه دهید. برای استفاده از زبان دیگری، یک نمونهٔ [ماشین‌حساب](#basic-mcp-calculator-samples)را انتخاب کنید؛ برای مثال [ماشین‌حساب پایتون](./03-GettingStarted/samples/python/README.md).

## نسخهٔ MCP

این برنامهٔ آموزشی مبتنی بر [مشخصات MCP مورخ ۲۰۲۶-۰۷-۲۸](https://modelcontextprotocol.io/specification/2026-07-28)است. نسخه‌های پروتکل MCP بر اساس تاریخ هستند؛ برای جزئیات، به [نسخه‌بندی مشخصات](https://modelcontextprotocol.io/specification/versioning) و [تغییرات MCP](./01-CoreConcepts/mcp-2026-07-28.md) مراجعه کنید.

نسخهٔ `2026-07-28` دست‌دهی را حذف می‌کند و `initialize` نشست پروتکل را نیز کنار می‌گذارد. پیش از فراخوانی یک ابزار، نشست باز نمی‌کنید: هر درخواست شامل نسخهٔ پروتکل و قابلیت‌های کلاینت است و کلاینت می‌تواند ابتدا `Mcp-Session-Id` را فراخوانی کند تا از قابلیت‌های سرور باخبر شود. برنامه‌ها همچنان می‌توانند وضعیت خود را حفظ کنند؛ MCP صرفاً پروتکل را ملزم نمی‌کند که آن را منتقل کند. درس‌هایی که عمداً رفتار قدیمی را حفظ می‌کنند، آن را با برچسب میراثی مشخص می‌کنند. `server/discover` را

## وضعیت کنونی

تا ۴ دسامبر ۲۰۲۶، درس‌ها و نمونه‌های رسمی ما در ماژول‌های ۰۰ تا ۱۲ مبتنی بر MCP هستند `2026-07-28`. سرورها، میزبان‌ها و ارائه‌دهندگان بیرونی که در درس‌ها به آن‌ها اشاره شده ممکن است از بازبینی‌های دیگری پشتیبانی کنند.

- **بررسی‌های خودکار:** گردش‌کار [اعتبارسنجی نمونه](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([تعریف](../../.github/workflows/samples-ci.yml)) ۶۰ کار را با موفقیت پشت سر گذاشت `main` در کامیت `7977ad14`؛ یک کار شرطی رد شد. این گردش‌کار شامل راست، جاوا، جاوااسکریپت و تایپ‌اسکریپت، دات‌نت و پایتون است. برخی کارها مجموعه‌آزمایش‌های مشترکی هستند که چند نمونه را پوشش می‌دهند. تغییرات بعدی در درخواست‌های ادغام مربوط به خودشان اعتبارسنجی می‌شوند.
- **آنچه بررسی‌ها اثبات نمی‌کنند:** این بررسی‌ها ساخت‌ها و آزمون‌های آفلاین را اجرا می‌کنند. همهٔ قطعه‌کدهای درس‌ها را اجرا نمی‌کنند و ارائه‌دهندگان زندهٔ مدل یا فضای ابری، فرایندهای ورود یا ابزارهای گرافیکی را نمی‌آزمایند. برای مراحلی که به حساب‌ها یا منابع خودتان نیاز دارند، پیش‌نیازهای هر درس را بررسی کنید.
- **جزئیات و تاریخچه:** فهرست [تغییرات](./changelog.md) تغییرات برنامهٔ آموزشی را بر اساس تاریخ فهرست می‌کند. گزارش [اصلاح](./REMEDIATION_REPORT.md) دامنهٔ راستی‌آزمایی و شکاف‌های باقی‌مانده را ثبت می‌کند و [گزارش ممیزی](./AUDIT_REPORT.md) مبنای تاریخی ۲ دسامبر است.
- **ترجمه‌ها:** فقط فایل‌های انگلیسی به‌صورت دستی به‌روزرسانی می‌شوند. نسخه‌های ترجمه‌شده به‌طور خودکار تولید می‌شوند و ممکن است از تغییرات جدید انگلیسی عقب بمانند.

## مسیر یادگیری شما

این مراحل را به‌ترتیب دنبال کنید یا با استفاده از جدول برنامهٔ آموزشی موضوعی را انتخاب کنید.

1. **درک:** با [مقدمه](./00-Introduction/README.md) و [مفاهیم اصلی](./01-CoreConcepts/README.md).
2. **ساخت:** یک [سرور نخست](./03-GettingStarted/01-first-server/README.md), [کلاینت](./03-GettingStarted/02-client/README.md)و [کلاینت LLM](./03-GettingStarted/03-llm-client/README.md)بسازید. سپس [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [HTTP جریانی](./03-GettingStarted/06-http-streaming/README.md)و [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)را بررسی کنید. در صورت تمایل، [مجموعه‌ابزار Foundry](./03-GettingStarted/07-aitk/README.md) و دیگر [میزبان‌های MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **را امتحان کنید.:** ایمن‌سازی [امنیت](./02-Security/README.md), [احراز هویت ساده](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)را مطالعه کنید و [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **را بررسی کنید.:** به‌کارگیری [آزمایش](./03-GettingStarted/08-testing/README.md), [استقرار](./03-GettingStarted/09-deployment/README.md), [پیاده‌سازی عملی](./04-PracticalImplementation/README.md), [بهترین روش‌ها](./08-BestPractices/README.md)و [مطالعات موردی](./09-CaseStudy/README.md).
5. **را بررسی کنید.:** پیشرفت بیشتر [از میان موارد باقی‌مانده انتخاب کنید:](./05-AdvancedTopics/README.md), [موضوعات پیشرفته](./06-CommunityContributions/README.md), [مشارکت‌های جامعهٔ کاربران](./07-LessonsfromEarlyAdoption/README.md), [درس‌های پذیرش زودهنگام](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [کارگاه](./11-MCPServerHandsOnLabs/README.md)آزمایشگاه‌های پایگاه داده [و](./12-tooling/README.md)ابزارها [. در صورت تمایل،](./03-GettingStarted/10-advanced/README.md), [استفادهٔ پیشرفته از سرور](./05-AdvancedTopics/mcp-protocol-features/README.md)برانگیزش MRTR [و](./03-GettingStarted/15-mcp-apps/README.md).

## برنامهٔ آموزشی کامل

زمان‌ها برآوردهای تقریبی برای برنامه‌ریزی هستند، نه مدت‌زمان‌های اندازه‌گیری‌شده؛ همچنین زمان راه‌اندازی، بارگیری و فراهم‌سازی منابع ابری را دربرنمی‌گیرند. شماره‌ها برای پیمایش هستند و درس‌های زمان‌بندی‌شدهٔ اضافی محسوب نمی‌شوند. **مبتدی** پیش‌فرض می‌گیرد که تجربه‌ای با MCP ندارید؛ سطح **متوسط** پیش‌فرض می‌گیرد که می‌توانید یک ابزار محلی بسازید؛ سطح **پیشرفته** پیش‌فرض می‌گیرد که می‌توانید یک ابزار را ایمن و آزمایش کنید. هر درس پیوندخورده پیش‌نیازهای خودش را دارد.

| ماژول | موضوع | توضیحات | پیوند | سطح | زمان تخمینی |
|--------|-------|-------------|------|-------|----------------|
| 00 | آشنایی با MCP | مروری بر پروتکل زمینهٔ مدل و اهمیت آن در خط لوله‌های هوش مصنوعی | [اطلاعات بیشتر](./00-Introduction/README.md) | مبتدی | ۲۰ تا ۴۰ دقیقه |
| 0.1 | واژه‌نامهٔ MCP | تعریف‌های سادهٔ میزبان‌ها، کلاینت‌ها، سرورها، کشف، مجوزدهی و دیگر اصطلاحات پایه | [واژه‌نامه](./00-Introduction/glossary.md) | مبتدی | مرجع |
| 01 | توضیح مفاهیم اصلی | بررسی عمیق مفاهیم اصلی MCP | [اطلاعات بیشتر](./01-CoreConcepts/README.md) | مبتدی | ۲۰ تا ۴۰ دقیقه |
| 1.1 | تغییرات MCP (2026-07-28) | پروتکل بدون‌حالت، چارچوب افزونه‌ها و منسوخ‌شدن قابلیت‌ها در مشخصات کنونی | [راهنما](./01-CoreConcepts/mcp-2026-07-28.md) | مبتدی | ۲۰ تا ۴۰ دقیقه |
| 02 | امنیت در MCP | تهدیدهای امنیتی و بهترین روش‌ها؛ فهرست‌های بررسی سازمانی اختیاری هستند | [اطلاعات بیشتر](./02-Security/README.md) | مبتدی | ۲۰ تا ۴۰ دقیقه |
| 2.1 | مجوزدهی CIMD و DCR | مقایسهٔ ثبت‌نام ترجیحی CIMD با راهکار جایگزین منسوخ‌شدهٔ DCR در استفاده از سرور MCP محافظت‌شده | [نمونه](./02-Security/samples/cimd-dcr-auth/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 03 | شروع کار با MCP | راه‌اندازی محیط، سرورهای پایه،/کلاینت‌ها و یکپارچه‌سازی | [اطلاعات بیشتر](./03-GettingStarted/README.md) | مبتدی | پیمایش |
| 3.1 | نخستین سرور | نخستین سرور MCP خود را بسازید | [راهنما](./03-GettingStarted/01-first-server/README.md) | مبتدی | ۴۵ تا ۹۰ دقیقه |
| 3.2 | نخستین کلاینت | یک کلاینت پایهٔ MCP بسازید | [راهنما](./03-GettingStarted/02-client/README.md) | مبتدی | ۴۵ تا ۹۰ دقیقه |
| 3.3 | کلاینت دارای LLM | مدل‌های زبانی بزرگ را یکپارچه کنید | [راهنما](./03-GettingStarted/03-llm-client/README.md) | مبتدی | ۴۵ تا ۹۰ دقیقه |
| 3.4 | یکپارچه‌سازی با VS Code | از سرورهای MCP در VS Code استفاده کنید | [راهنما](./03-GettingStarted/04-vscode/README.md) | مبتدی | ۴۵ تا ۹۰ دقیقه |
| 3.5 | سرور stdio | با استفاده از انتقال stdio سرور بسازید | [راهنما](./03-GettingStarted/05-stdio-server/README.md) | مبتدی | ۴۵ تا ۹۰ دقیقه |
| 3.6 | جریان‌سازی HTTP | جریان‌سازی HTTP را در MCP پیاده‌سازی کنید | [راهنما](./03-GettingStarted/06-http-streaming/README.md) | مبتدی | ۴۵ تا ۹۰ دقیقه |
| 3.7 | مجموعه‌ابزار Microsoft Foundry | از مجموعه‌ابزار Microsoft Foundry همراه با MCP استفاده کنید | [راهنما](./03-GettingStarted/07-aitk/README.md) | مبتدی | ۴۵ تا ۹۰ دقیقه |
| 3.8 | آزمایش | پیاده‌سازی سرور MCP خود را آزمایش کنید | [راهنما](./03-GettingStarted/08-testing/README.md) | متوسط | ۴۵ تا ۹۰ دقیقه |
| 3.9 | استقرار | سرورهای MCP را در محیط عملیاتی مستقر کنید | [راهنما](./03-GettingStarted/09-deployment/README.md) | متوسط | ۶۰ تا ۱۲۰ دقیقه |
| 3.10 | استفادهٔ پیشرفته از سرور | برای استفاده از قابلیت‌های پیشرفته و بهبود معماری، از سرورهای پیشرفته استفاده کنید | [راهنما](./03-GettingStarted/10-advanced/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 3.11 | احراز هویت ساده | فصلی که احراز هویت از پایه و RBAC را آموزش می‌دهد | [راهنما](./03-GettingStarted/11-simple-auth/README.md) | متوسط | ۶۰ تا ۱۲۰ دقیقه |
| 3.12 | میزبان‌های MCP | Claude Desktop، Cursor، Cline و دیگر میزبان‌های MCP را پیکربندی کنید | [راهنما](./03-GettingStarted/12-mcp-hosts/README.md) | مبتدی | ۴۵ تا ۹۰ دقیقه |
| 3.13 | MCP Inspector | سرورهای MCP را با ابزار Inspector اشکال‌زدایی و آزمایش کنید | [راهنما](./03-GettingStarted/13-mcp-inspector/README.md) | مبتدی | ۳۰ تا ۴۵ دقیقه |
| 3.14 | از یک کاربر یا یک مدل بپرسید (منتقل شده) | برای نشانک‌های قدیمی نگه داشته شده است: پرسش از کاربر در ۳.۱۸، پرسش از مدل در ۵.۶ یا ۳.۳ | [گام بعدی کجاست](./03-GettingStarted/14-sampling/README.md) | مرجع | ۵ دقیقه |
| 3.15 | برنامه‌های MCP | برنامه‌های MCP بسازید | [راهنما](./03-GettingStarted/15-mcp-apps/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 3.16 | Foundry Toolbox چیست؟ | **اختیاری – نیازمند فضای ابری.** ابزارهای موجود در جعبه‌ابزار Microsoft Foundry را با MCP Inspector و پایتون فهرست کنید؛ به Azure نیاز دارد (منابع پولی) | [راهنما](./03-GettingStarted/16-foundry-toolbox/README.md) | متوسط | ۳۰ تا ۴۵ دقیقه |
| 3.17 | درخواست‌های بدون حالت و شناسه‌های صریح | کشف، فراداده، سبدهای وابسته به فراخواننده و دو نسخهٔ تکراری پشت مسیریابی نوبتی؛ Python، TypeScript، C#، به‌علاوه پورت‌های Java و Rust برای تبادل هسته | [راهنما](./03-GettingStarted/17-stateless-core/README.md) | متوسط | ۴۵ تا ۶۰ دقیقه |
| 3.18 | ورودی کاربر در چند رفت‌وبرگشت | استخراج اطلاعات، رضایت صریح، وضعیت ادامهٔ محافظت‌شده و تلاش مجدد ایمن؛ حالت URL در مرورگر درخواست می‌کند، بدون افشای اطلاعات محرمانه؛ Python، TypeScript، C#، به‌علاوه یک کلاینت هم‌تراز با حالت URL در Java | [راهنما](./03-GettingStarted/18-multi-round-trip/README.md) | متوسط | ۴۵ تا ۶۰ دقیقه |
| 3.19 | اشتراک‌ها و رویدادهای تغییر | تغییرات را شنود کنید، تأیید کنید، فیلتر کنید، پس از قطع‌شدن جریان دوباره شنود کنید و تلاش‌های مجدد را با کلید عملیات حذف تکرار کنید؛ Python | [راهنما](./03-GettingStarted/19-subscriptions/README.md) | متوسط | ۳۰ تا ۴۵ دقیقه |
| 3.20 | مهاجرت یک همتای نوامبر | همتایان قدیمی و جدید را بررسی کنید، فقط در صورت مجاز بودن جایگزین کنید و هرگز هنگام خطای مجوز این کار را نکنید؛ با ردگیری روی سیم مشخص کنید کدام نسخه اجرا شده است؛ آزمایشگاه Python همراه با کارت‌های مهاجرت برای Python، TypeScript، C#، Java و Rust | [راهنما](./03-GettingStarted/20-migrate-legacy-peer/README.md) | پیشرفته | ۶۰ تا ۷۵ دقیقه |
| 04 | پیاده‌سازی عملی | SDKها، اشکال‌زدایی، آزمون و قالب‌های پرامپت قابل‌استفادهٔ مجدد | [بیشتر بخوانید](./04-PracticalImplementation/README.md) | متوسط | ۶۰ تا ۱۲۰ دقیقه |
| 4.1 | صفحه‌بندی | مدیریت مجموعه‌نتایج بزرگ با صفحه‌بندی مبتنی بر مکان‌نما | [راهنما](./04-PracticalImplementation/pagination/README.md) | متوسط | ۴۵ تا ۹۰ دقیقه |
| 4.2 | ذخیره‌سازی در حافظهٔ نهان | فهرستی را بدون اشتراک‌گذاری داده‌های یک مستأجر ذخیره کنید: `ttlMs`, `cacheScope`، حافظه‌های نهان خصوصی برای هر بافت مجوز و بی‌اعتبارسازی هنگام تغییر | [راهنما](./04-PracticalImplementation/caching/README.md) | متوسط | ۳۰ تا ۴۵ دقیقه |
| 05 | موضوعات پیشرفته در MCP | هوش مصنوعی چندوجهی، مقیاس‌پذیری و استفادهٔ سازمانی | [بیشتر بخوانید](./05-AdvancedTopics/README.md) | پیشرفته | پیمایش |
| 5.1 | یکپارچه‌سازی Azure | یکپارچه‌سازی MCP با Azure | [راهنما](./05-AdvancedTopics/mcp-integration/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.2 | چندوجهی | کار با چندوجهی‌ها | [راهنما](./05-AdvancedTopics/mcp-multi-modality/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.3 | نمایش OAuth2 | پیاده‌سازی احراز هویت OAuth2 | [راهنما](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | متوسط | ۶۰ تا ۱۲۰ دقیقه |
| 5.4 | بافت صریح | از آرگومان‌ها، URIهای منبع و شناسه‌های صادرشده از سرور استفاده کنید؛ Roots قدیمی در MCP منسوخ شده است `2026-07-28` | [راهنما](./05-AdvancedTopics/mcp-root-contexts/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.5 | مسیریابی | راهبردهای مسیریابی MCP | [راهنما](./05-AdvancedTopics/mcp-routing/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.6 | فراخوانی مستقیم یک مدل | با ارائه‌دهندهٔ مدل مستقیماً تولید کنید، همراه با محدودیت هزینه و رضایت جداگانه؛ Sampling قدیمی در MCP منسوخ شده است `2026-07-28` | [راهنما](./05-AdvancedTopics/mcp-sampling/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.7 | مقیاس‌پذیری | پیاده‌سازی‌های MCP را مقیاس‌پذیر کنید | [راهنما](./05-AdvancedTopics/mcp-scaling/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.8 | امنیت | ملاحظات پیشرفتهٔ امنیتی | [راهنما](./05-AdvancedTopics/mcp-security/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.9 | جست‌وجوی وب | پیاده‌سازی قابلیت‌های جست‌وجوی وب | [راهنما](./05-AdvancedTopics/web-search-mcp/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.10 | جریان بلادرنگ | ایجاد قابلیت جریان بلادرنگ | [راهنما](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.11 | جست‌وجوی بلادرنگ | پیاده‌سازی جست‌وجوی بلادرنگ | [راهنما](./05-AdvancedTopics/mcp-realtimesearch/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.12 | احراز هویت Entra ID | احراز هویت با Microsoft Entra ID | [راهنما](./05-AdvancedTopics/mcp-security-entra/README.md) | متوسط | ۶۰ تا ۱۲۰ دقیقه |
| 5.13 | یکپارچه‌سازی Foundry | یکپارچه‌سازی با Microsoft Foundry | [راهنما](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.14 | مهندسی بافت | تکنیک‌هایی برای مهندسی مؤثر بافت | [راهنما](./05-AdvancedTopics/mcp-contextengineering/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.15 | انتقال سفارشی MCP | پیاده‌سازی‌های انتقال سفارشی | [راهنما](./05-AdvancedTopics/mcp-transport/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.16 | قابلیت‌های پروتکل | اعلان‌های پیشرفت، لغو و الگوهای منبع | [راهنما](./05-AdvancedTopics/mcp-protocol-features/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.17 | استدلال خصمانهٔ چندعاملی | دو عامل با استفاده از ابزارهای مشترک MCP از دو دیدگاه مخالف دفاع می‌کنند و یک عامل داور آن‌ها را ارزیابی می‌کند | [راهنما](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | پیشرفته | ۶۰ تا ۱۲۰ دقیقه |
| 5.18 | عامل میزبانی‌شده با جعبه‌ابزار Foundry | **اختیاری – به فضای ابری نیاز دارد.** عامل میزبانی‌شده با Python یا .NET که از جعبه‌ابزار Foundry استفاده می‌کند، همراه با بررسی تأیید در سمت فراخواننده، تثبیت نسخه و جست‌وجوی ابزار؛ به Azure نیاز دارد (منابع پولی) | [راهنما](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | پیشرفته | ۶۰ تا ۹۰ دقیقه |
| 5.19 | افزونه‌های بتا | **انتخابی.** Skills، Server Cards و Events را بر اساس مرحلهٔ چرخهٔ عمر مقایسه کنید؛ یک نمونهٔ Events محلی در حالت poll اجرا کنید | [راهنما](./05-AdvancedTopics/mcp-beta-extensions/README.md) | پیشرفته | ۴۵ تا ۶۰ دقیقه |
| 5.20 | افزونهٔ Tasks | یک وظیفه برگردانید، نه یک وعده: انتخاب کنید، نظرسنجی کنید، ورودی ارائه دهید، لغو کنید و پس از راه‌اندازی مجدد از سر بگیرید (افزونهٔ بتا)؛ Python، C# | [راهنما](./05-AdvancedTopics/mcp-tasks/README.md) | پیشرفته | ۶۰ تا ۷۵ دقیقه |
| 5.21 | سیاست درگاه | درخواست واقعی‌ای را که درگاه ارسال می‌کند مجاز کنید: مسیریابی و `Mcp-Param-*` سرآیندها را با بدنه تطبیق دهید، بر اساس توکن مجوزدهی کنید، دامنه‌های دسترسی را ارتقا دهید، بافت ردگیری W3C را منتقل کنید و نوشتن‌های ازدست‌رفته را ایمن دوباره امتحان کنید؛ Python، TypeScript؛ سیاست APIM اختیاری | [راهنما](./05-AdvancedTopics/mcp-gateway-policy/README.md) | پیشرفته | ۷۵ تا ۹۰ دقیقه |
| 5.22 | احراز هویت سازمانی (انتخابی) | این توکن را چه کسی صادر کرده و برای چه کسی است؟ واگذاری کاربر و اعتبارنامه‌های کلاینت را مقایسه کنید (M2M) و تبادل Enterprise-Managed Authorization ID-JAG را بر اساس صادرکننده و مخاطب، فقط با صادرکننده‌های محلی؛ Python، TypeScript | [راهنما](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | پیشرفته | ۶۰ تا ۹۰ دقیقه |
| 06 | مشارکت‌های جامعه | نحوهٔ مشارکت در زیست‌بوم MCP | [راهنما](./06-CommunityContributions/README.md) | متوسط | ۲۰ تا ۴۰ دقیقه |
| 6.1 | کشف با اعتماد یکی نیست | فهرست رجیستری را اعتبارسنجی کنید، تعریف‌های ابزار را تثبیت کنید و کشف را از مجوز جدا نگه دارید | [راهنما](./06-CommunityContributions/discover-vs-trust/README.md) | متوسط | ۴۵ تا ۶۰ دقیقه |
| 07 | بینش‌هایی از پذیرش اولیه | داستان‌های پیاده‌سازی در دنیای واقعی | [راهنما](./07-LessonsfromEarlyAdoption/README.md) | متوسط | ۲۰ تا ۴۰ دقیقه |
| 7.1 | سرورهای MCP مایکروسافت | نمونه‌های سرور MCP مایکروسافت را بررسی کنید | [راهنما](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | متوسط | ۲۰ تا ۴۰ دقیقه |
| 08 | بهترین شیوه‌ها برای MCP | کارایی، تحمل خطا و تاب‌آوری | [راهنما](./08-BestPractices/README.md) | متوسط | ۲۰ تا ۴۰ دقیقه |
| 8.1 | سایدکارهای قابلیت اطمینان | الگوهای قابلیت اطمینان را بررسی کنید | [راهنما](./08-BestPractices/reliability-sidecars/README.md) | متوسط | ۶۰ تا ۱۲۰ دقیقه |
| 8.2 | طراحی ابزار | ابزارهایی طراحی کنید که مدل بتواند انتخاب کند و کلاینت بتواند به آن‌ها اعتماد کند: نتایج ساخت‌یافته، محدودیت‌های طرح‌واره و تعریف‌های تثبیت‌شده | [راهنما](./08-BestPractices/tool-design/README.md) | متوسط | ۶۰ تا ۹۰ دقیقه |
| 09 | مطالعات موردی MCP | نمونه‌های پیاده‌سازی عملی | [راهنما](./09-CaseStudy/README.md) | متوسط | ۲۰ تا ۴۰ دقیقه |
| 9.1 | مطالعهٔ موردی MCP برای مستندسازی | سناریوی یک سرور مستندسازی را بررسی کنید | [راهنما](./09-CaseStudy/docs-mcp/README.md) | متوسط | ۴۵ تا ۹۰ دقیقه |
| 10 | کارگاه عملی | ساخت سرور MCP با Microsoft Foundry Toolkit | [کارگاه](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | متوسط | پیمایش |
| 10.1 | مدل‌ها و عامل‌ها | مدل‌ها و عامل‌ها را بررسی کنید | [آزمایشگاه ۱](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | متوسط | ۴۵ تا ۹۰ دقیقه |
| 10.2 | عامل مرورگر | یک عامل مرورگر متصل کنید | [آزمایشگاه ۲](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | متوسط | ۴۵ تا ۹۰ دقیقه |
| 10.3 | سرور آب‌وهوا | یک سرور آب‌وهوا بسازید | [آزمایشگاه ۳](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | متوسط | ۴۵ تا ۹۰ دقیقه |
| 10.4 | گردش کار توسعه | گردش کار Git و ویرایشگر را خودکار کنید | [آزمایشگاه ۴](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | متوسط | ۴۵ تا ۹۰ دقیقه |
| 11 | یکپارچه‌سازی پایگاه داده با سرور MCP | مسیر یادگیری عملی جامع شامل ۱۳ آزمایشگاه برای یکپارچه‌سازی PostgreSQL | [آزمایشگاه‌ها](./11-MCPServerHandsOnLabs/README.md) | پیشرفته | پیمایش |
| 11.1 | مقدمه | نمای کلی MCP با یکپارچه‌سازی پایگاه داده و کاربرد تحلیل خرده‌فروشی | [آزمایشگاه ۰۰](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.2 | معماری هسته | درک معماری سرور MCP، لایه‌های پایگاه داده و الگوهای امنیتی | [آزمایشگاه ۰۱](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.3 | امنیت و چندمستاجری | امنیت سطح ردیف، احراز هویت و دسترسی چندمستاجری به داده‌ها | [آزمایشگاه ۰۲](./11-MCPServerHandsOnLabs/02-Security/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.4 | راه‌اندازی محیط | راه‌اندازی محیط توسعه، Docker و منابع Azure | [آزمایشگاه ۰۳](./11-MCPServerHandsOnLabs/03-Setup/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.5 | طراحی پایگاه داده | راه‌اندازی PostgreSQL، طراحی طرح‌وارهٔ خرده‌فروشی و داده‌های نمونه | [آزمایشگاه ۰۴](./11-MCPServerHandsOnLabs/04-Database/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.6 | پیاده‌سازی سرور MCP | ساخت سرور با یکپارچه‌سازی پایگاه داده | [آزمایشگاه ۰۵](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.7 | توسعهٔ ابزار | ایجاد ابزارهای پرس‌وجوی پایگاه داده و بررسی درون‌نگرانهٔ طرح‌واره | [آزمایشگاه ۰۶](./11-MCPServerHandsOnLabs/06-Tools/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.8 | جست‌وجوی معنایی | پیاده‌سازی بردارهای تعبیه با Azure OpenAI و pgvector | [آزمایشگاه ۰۷](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.9 | آزمون و اشکال‌زدایی | راهبردهای آزمون، ابزارهای اشکال‌زدایی و روش‌های اعتبارسنجی | [آزمایشگاه ۰۸](./11-MCPServerHandsOnLabs/08-Testing/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.10 | یکپارچه‌سازی VS Code | پیکربندی یکپارچه‌سازی VS Code با MCP و استفاده از گفت‌وگوی هوش مصنوعی | [آزمایشگاه ۰۹](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.11 | راهبردهای استقرار | استقرار Docker، Azure Container Apps و ملاحظات مقیاس‌پذیری | [آزمایشگاه ۱۰](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.11a | دو نسخهٔ تکراری واقعی | **انتخابی.** یک فراخوانی یکسان را روی دو فرایند نسخهٔ تکراری با مخزن مشترک اجرا کنید، یکی را بازیافت کنید، با ایمنی دوباره تلاش کنید و ردگیری‌ها را هم‌بسته کنید؛ الگوی اختیاری Azure با سقف بودجه | [راهنما](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | پیشرفته | ۴۵ تا ۶۰ دقیقه |
| 11.12 | پایش | Application Insights، ثبت گزارش و پایش کارایی | [آزمایشگاه ۱۱](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 11.13 | بهترین شیوه‌ها | بهینه‌سازی کارایی، تقویت امنیت و نکات تولید | [آزمایشگاه ۱۲](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | پیشرفته | هرکدام ۴۵ تا ۹۰ دقیقه |
| 12 | ابزارها | سرورهای MCP را به برنامه‌های میزبان متصل کنید | [راهنما](./12-tooling/README.md) | متوسط | ۲۰ تا ۴۰ دقیقه |
| 12.1 | برنامهٔ Copilot | از سرورهای MCP در برنامهٔ Copilot استفاده کنید | [راهنما](./12-tooling/01-copilot-app/README.md) | متوسط | ۴۵ تا ۹۰ دقیقه |

## پروژه‌های کد نمونه

برای شروع یک نمونهٔ ماشین‌حساب انتخاب کنید و سپس پیاده‌سازی‌های عملی را بررسی کنید.

### نمونه‌های سادهٔ ماشین‌حساب MCP

| زبان | توضیحات | پیوند |
|----------|-------------|------|
| C# | نمونهٔ سرور MCP | [مشاهدهٔ کد](./03-GettingStarted/samples/csharp/README.md) |
| Java | ماشین‌حساب MCP | [مشاهدهٔ کد](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | دموی MCP | [مشاهدهٔ کد](./03-GettingStarted/samples/javascript/README.md) |
| Python | سرور MCP | [مشاهدهٔ کد](./03-GettingStarted/samples/python/README.md) |
| TypeScript | نمونهٔ MCP | [مشاهدهٔ کد](./03-GettingStarted/samples/typescript/README.md) |
| Rust | نمونهٔ MCP | [مشاهدهٔ کد](./03-GettingStarted/samples/rust/README.md) |

### پیاده‌سازی‌های پیشرفتهٔ MCP

| زبان | توضیحات | پیوند |
|----------|-------------|------|
| C# | نمونهٔ پیشرفته | [مشاهدهٔ کد](./04-PracticalImplementation/samples/csharp/README.md) |
| Java با Spring | نمونهٔ برنامهٔ کانتینری | [مشاهدهٔ کد](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | نمونهٔ پیشرفته | [مشاهدهٔ کد](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | پیاده‌سازی پیچیده | [مشاهدهٔ کد](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | نمونهٔ کانتینری | [مشاهدهٔ کد](./04-PracticalImplementation/samples/typescript/README.md) |

## پیش‌نیازهای ضروری

MCP یک پروتکل است: مجموعه‌ای مشترک از قواعد برای تبادل اطلاعات. یک **میزبان** برنامه‌ای است که تعامل با یک مدل را مدیریت می‌کند و برای هر **کلاینت** یک **سرور** MCP که به آن متصل می‌شود ایجاد می‌کند. هر کلاینت دقیقاً با یک سرور ارتباط برقرار می‌کند. سرورها قابلیت‌هایی مانند ابزارها، منابع و اعلان‌ها را در دسترس قرار می‌دهند. خود مدل کلاینت MCP نیست.

## راهنماها و منابع

- از [راهنمای مطالعه](./study_guide.md) برای مشاهدهٔ نقشهٔ تصویری و مسیرهای یادگیری پیشنهادی، از [واژه‌نامه](./00-Introduction/glossary.md) برای آشنایی با اصطلاحات ناآشنا، و از [گزارش تغییرات](./changelog.md) برای اطلاع از به‌روزرسانی‌های برنامهٔ درسی استفاده کنید.
- به [دیسکورد Microsoft Foundry](https://discord.gg/nTYy5BXMWG) بپیوندید تا دربارهٔ MCP گفت‌وگو کنید، یا برای ارسال بازخورد و گزارش خطا دربارهٔ محصولات به [انجمن توسعه‌دهندگان Microsoft Foundry](https://aka.ms/foundry/forum) سر بزنید.
- مستندات [MCP](https://modelcontextprotocol.io/) و [انجمن MCP](https://modelcontextprotocol.io/community/communication).

### پشتیبانی از چند زبان

#### ترجمه‌های نگهداری‌شده با کمک [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[عربی](../ar/README.md) | [بنگالی](../bn/README.md) | [بلغاری](../bg/README.md) | [برمه‌ای (میانمار)](../my/README.md) | [چینی (ساده‌شده)](../zh-CN/README.md) | [چینی (سنتی، هنگ‌کنگ)](../zh-HK/README.md) | [چینی (سنتی، ماکائو)](../zh-MO/README.md) | [چینی (سنتی، تایوان)](../zh-TW/README.md) | [کرواتی](../hr/README.md) | [چکی](../cs/README.md) | [دانمارکی](../da/README.md) | [هلندی](../nl/README.md) | [استونیایی](../et/README.md) | [فنلاندی](../fi/README.md) | [فرانسوی](../fr/README.md) | [آلمانی](../de/README.md) | [یونانی](../el/README.md) | [عبری](../he/README.md) | [هندی](../hi/README.md) | [مجاری](../hu/README.md) | [اندونزیایی](../id/README.md) | [ایتالیایی](../it/README.md) | [ژاپنی](../ja/README.md) | [کانّادا](../kn/README.md) | [خِمری](../km/README.md) | [کره‌ای](../ko/README.md) | [لیتوانیایی](../lt/README.md) | [مالایی](../ms/README.md) | [مالایالامی](../ml/README.md) | [مراتی](../mr/README.md) | [نپالی](../ne/README.md) | [پیجین نیجریه‌ای](../pcm/README.md) | [نروژی](../no/README.md) | [فارسی (فارسی)](./README.md) | [لهستانی](../pl/README.md) | [پرتغالی (برزیل)](../pt-BR/README.md) | [پرتغالی (پرتغال)](../pt-PT/README.md) | [پنجابی (گورموخی)](../pa/README.md) | [رومانیایی](../ro/README.md) | [روسی](../ru/README.md) | [صربی (سیریلیک)](../sr/README.md) | [اسلواکی](../sk/README.md) | [اسلوونیایی](../sl/README.md) | [اسپانیایی](../es/README.md) | [سواحیلی](../sw/README.md) | [سوئدی](../sv/README.md) | [تاگالوگ (فیلیپینی)](../tl/README.md) | [تامیل](../ta/README.md) | [تلوگو](../te/README.md) | [تایلندی](../th/README.md) | [ترکی](../tr/README.md) | [اوکراینی](../uk/README.md) | [اردو](../ur/README.md) | [ویتنامی](../vi/README.md)

> **ترجیح می‌دهید مخزن را به‌صورت محلی کلون کنید؟?**
>
> این مخزن شامل ترجمه‌هایی به بیش از ۵۰ زبان است که حجم دانلود را به‌طور چشمگیری افزایش می‌دهد. برای کلون‌کردن مخزن بدون ترجمه‌ها، از بررسی پراکنده استفاده کنید:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> به این ترتیب همهٔ چیزهایی را که برای گذراندن دوره نیاز دارید، با دانلودی بسیار سریع‌تر دریافت می‌کنید.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 مشارکت در جامعهٔ یادگیری

این برنامهٔ درسی با مشارکت یادگیرندگانی مثل شما غنی‌تر می‌شود! چه یک اشتباه تایپی را اصلاح کنید، چه توضیحی روشن‌تر پیشنهاد دهید یا نمونه‌ای تازه اضافه کنید، مشارکت شما به موفقیت دیگر تازه‌کارها کمک می‌کند.

با سپاس از Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) برای مشارکت در نمونه‌کدها.

فرایند مشارکت به‌گونه‌ای طراحی شده است که پذیرا و پشتیبان باشد. بیشتر مشارکت‌ها به توافق‌نامهٔ مجوز مشارکت‌کننده (CLA)نیاز دارند، اما ابزارهای خودکار شما را به‌آسانی در این فرایند راهنمایی می‌کنند.

## 📜 یادگیری متن‌باز

تمام این برنامهٔ درسی تحت مجوز MIT ارائه شده است؛ [مجوز](../../LICENSE)یعنی می‌توانید آزادانه از آن استفاده کنید، تغییرش دهید و به اشتراک بگذارید. این کار از مأموریت ما برای در دسترس قرار دادن دانش MCP برای توسعه‌دهندگان در همه‌جا پشتیبانی می‌کند.
## 🤝 راهنمای مشارکت

این پروژه از مشارکت‌ها و پیشنهادها استقبال می‌کند. بیشتر مشارکت‌ها مستلزم موافقت شما با
توافق‌نامهٔ مجوز مشارکت‌کننده (CLA) است که در آن اعلام می‌کنید حق اعطای مجوز استفاده از مشارکتتان را دارید و واقعاً این مجوز را به ما اعطا می‌کنید.
برای جزئیات، به این نشانی مراجعه کنید <https://cla.opensource.microsoft.com>.

وقتی درخواست ادغام ارسال می‌کنید، یک ربات CLA به‌طور خودکار بررسی می‌کند که آیا لازم است
یک CLA ارائه دهید و درخواست ادغام را متناسب با آن مشخص می‌کند (برای مثال، با بررسی وضعیت یا درج دیدگاه)؛ فقط دستورالعمل‌های
ارائه‌شده توسط ربات را دنبال کنید. این کار را فقط یک بار برای همهٔ مخزن‌هایی که از CLA ما استفاده می‌کنند انجام می‌دهید.

این پروژه از [آیین‌نامهٔ رفتاری متن‌باز Microsoft](https://opensource.microsoft.com/codeofconduct/).
پیروی می‌کند. برای اطلاعات بیشتر، [پرسش‌های متداول آیین‌نامهٔ رفتاری](https://opensource.microsoft.com/codeofconduct/faq/) را ببینید یا
با [opencode@microsoft.com](mailto:opencode@microsoft.com) برای هرگونه پرسش یا دیدگاه دیگر تماس بگیرید.

---

*آماده‌اید سفر خود را در دنیای MCP آغاز کنید؟ با [ماژول 00 - مقدمه‌ای بر MCP](./00-Introduction/README.md) شروع کنید و نخستین گام‌های خود را در دنیای توسعهٔ پروتکل زمینهٔ مدل بردارید!*



## 🎒 دوره‌های دیگر
تیم ما دوره‌های دیگری هم تولید می‌کند! نگاهی بیندازید:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j برای مبتدیان](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js برای مبتدیان](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain برای مبتدیان](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / عامل‌ها
[![AZD برای مبتدیان](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![هوش مصنوعی لبه برای مبتدیان](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP برای مبتدیان](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![عامل‌های هوش مصنوعی برای مبتدیان](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### مجموعهٔ هوش مصنوعی مولد
[![هوش مصنوعی مولد برای مبتدیان](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![هوش مصنوعی مولد (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![هوش مصنوعی مولد (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![هوش مصنوعی مولد (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### یادگیری مبانی
[![یادگیری ماشین برای مبتدیان](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![علم داده برای مبتدیان](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![هوش مصنوعی برای مبتدیان](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![امنیت سایبری برای مبتدیان](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![توسعهٔ وب برای مبتدیان](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![اینترنت اشیا برای مبتدیان](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![توسعهٔ واقعیت گسترده برای مبتدیان](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### مجموعهٔ Copilot
[![Copilot برای برنامه‌نویسی جفتی با هوش مصنوعی](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot برای C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![ماجراجویی با Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->