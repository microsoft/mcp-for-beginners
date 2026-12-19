# ماڈل کانٹیکسٹ پروٹوکول (MCP) ابتدائی افراد کے لیے

![MCP-for-beginners](../../translated_images/ur/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub کے معاونین](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub کے مسائل](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub پل ریکویسٹس](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![پل ریکویسٹس کا خیرمقدم ہے](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP ٹاپ لسٹ](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub کے ناظرین](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub کے فورکس](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub کے ستارے](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

یہ اوپن سورس نصاب ماڈل کانٹیکسٹ پروٹوکول کی بنیادی باتوں کا تعارف کراتا ہے (MCP) حقیقی دنیا کی، مختلف زبانوں میں مثالوں کے ذریعے، .NET (C#), Java، TypeScript، JavaScript، Rust، اور Python میں۔ یہ ڈویلپرز کے لیے تیار کیا گیا ہے اور ماڈیولر، قابلِ توسیع، اور محفوظ AI ورک فلو بنانے کی عملی تکنیکوں پر توجہ دیتا ہے—آپ کے پہلے درخواست پر مبنی سرور سے لے کر دریافت، اجازت نامے، ٹیسٹنگ، تعیناتی، روٹنگ، اور توسیع تک۔

## آپ کیا سیکھیں گے

- MCP ہوسٹس، کلائنٹس، سرورز، اور ان کی صلاحیتوں کی وضاحت کریں۔
- وضاحت کریں کہ MCP کا اسٹیٹ لیس، درخواست پر مبنی ماڈل کیسے کام کرتا ہے: کوئی سیشن ترتیب دینے کی ضرورت نہیں، سرور اپنی وضاحت `server/discover`کے ذریعے کرتے ہیں، اور ہر درخواست اپنا میٹاڈیٹا ساتھ لے کر آتی ہے۔
- MCP سرور بنائیں اور ٹیسٹ کریں، اور کسی کلائنٹ کو اس سے جوڑیں۔
- MCP ایپلیکیشنز میں حفاظتی طریقے اپنائیں۔
- عملی منصوبوں میں MCP استعمال کریں اور جدید انداز دریافت کریں۔

## فوری آغاز

آپ کو پروگرامنگ کا بنیادی علم درکار ہوگا، [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), اور [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), جس میں npm شامل ہے۔

1. ریپوزٹری کلون کریں اور اسے VS Code میں کھولیں:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   ترجموں کے بغیر ڈاؤن لوڈ کرنے کے لیے، [کثیر لسانی معاونت](#multi-language-support).
2. انسٹال کریں اور بنائیں [TypeScript کا پہلا سرور نمونہ](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. چلائیں `npm run inspector` جیسا کہ نمونے میں بتایا گیا ہے۔ پیچ شدہ Inspector 2.18.0 ریلیز استعمال کریں، جدید پروٹوکول منتخب کریں، کنیکٹ کریں، اور `add` کو چلائیں `1` اور `2`؛ نتیجہ یہ ہونا چاہیے `3`۔ [Inspector کی رہنما ہدایات](./03-GettingStarted/13-mcp-inspector/README.md) اس ٹول اور 2.17.0 کے حفاظتی مشورے کی وضاحت کرتی ہیں۔

   اگر Inspector پیکیج آپ کی رجسٹری میں دستیاب نہ ہو تو [سورس سے بنانے کی ہدایات](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)پر عمل کریں، پھر نمونے کی ڈائریکٹری سے یہ کمانڈ چلائیں اور `<inspector-cli-path>` کی جگہ بنے ہوئے CLI کا راستہ دیں:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4۔ آگے جاری رکھیں [پہلے سرور کے سبق](./03-GettingStarted/01-first-server/README.md) اور [سیکھنے کے سفر](#your-learning-journey)کے ساتھ۔ کوئی دوسری زبان استعمال کرنے کے لیے، ایک [کیلکولیٹر نمونہ](#basic-mcp-calculator-samples)منتخب کریں، مثلاً [Python کیلکولیٹر](./03-GettingStarted/samples/python/README.md).

## MCP ورژن

یہ نصاب ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)۔ MCP میں پروٹوکول کے ورژنز تاریخ کے مطابق ہوتے ہیں؛ دیکھیے [specification کی ورژن بندی](https://modelcontextprotocol.io/specification/versioning) اور [MCP میں کیا تبدیل ہوا](./01-CoreConcepts/mcp-2026-07-28.md) مزید تفصیلات کے لیے۔

ورژن `2026-07-28` کو ہٹاتا ہے `initialize` ہینڈشیک اور `Mcp-Session-Id` پروٹوکول سیشن۔ کسی ٹول کو کال کرنے سے پہلے سیشن شروع نہیں کرتے: ہر درخواست میں پروٹوکول ورژن اور کلائنٹ کی صلاحیتیں شامل ہوتی ہیں، اور کلائنٹ پہلے `server/discover` چلا کر جان سکتا ہے کہ سرور کیا کچھ سپورٹ کرتا ہے۔ ایپلیکیشنز اب بھی اپنی حالت برقرار رکھ سکتی ہیں؛ MCP بس یہ تقاضا نہیں کرتا کہ پروٹوکول اسے اپنے ساتھ لے کر چلے۔ جو اسباق جان بوجھ کر پرانا طرزِ عمل برقرار رکھتے ہیں، انہیں لیگیسی کے طور پر نشان زد کیا گیا ہے۔

## موجودہ صورتِ حال

4 دسمبر 2026 تک، ماڈیولز 00-12 کے اسباق اور فرسٹ پارٹی نمونے MCP کو ہدف بناتے ہیں `2026-07-28`۔ اسباق میں مذکور بیرونی سرورز، ہوسٹس، اور فراہم کنندگان دوسرے نظرثانی شدہ ورژنز کو سپورٹ کر سکتے ہیں۔

- **خودکار جانچ:** یہ [نمونوں کی توثیق کا ورک فلو](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([تعریف](../../.github/workflows/samples-ci.yml)) نے `main` کمٹ پر 60 جابز پاس کیے `7977ad14`؛ ایک مشروط جاب چھوڑ دی گئی۔ اس میں Rust، Java، JavaScript اور TypeScript، .NET، اور Python شامل ہیں۔ بعض جابز مشترکہ ٹیسٹ سوئٹس ہیں جو کئی نمونوں کا احاطہ کرتی ہیں۔ بعد کی تبدیلیوں کی توثیق ان کی اپنی پل ریکویسٹس میں کی جاتی ہے۔
- **جانچ سے کیا ثابت نہیں ہوتا:** ان میں آف لائن بلڈز اور ٹیسٹ چلائے جاتے ہیں۔ یہ اسباق کے ہر کوڈ اسنیپٹ کو نہیں چلاتے، نہ ہی لائیو ماڈل یا کلاؤڈ فراہم کنندگان، سائن اِن کے مراحل، یا گرافیکل ٹولز کو آزماتے ہیں۔ ان مراحل کے لیے ہر سبق کی پیشگی شرائط دیکھیں جن میں آپ کے اپنے اکاؤنٹس یا وسائل درکار ہوں۔
- **تفصیلات اور تاریخ:** یہ [تبدیلیوں کی فہرست](./changelog.md) نصاب کی تبدیلیوں کو تاریخ کے لحاظ سے درج کرتی ہے۔ [تدارک کی رپورٹ](./REMEDIATION_REPORT.md) توثیق کے دائرۂ کار اور باقی ماندہ خلا کا ریکارڈ رکھتی ہے، اور [آڈٹ رپورٹ](./AUDIT_REPORT.md) 2 دسمبر کی تاریخی بنیادی صورت ہے۔
- **تراجم:** صرف انگریزی فائلیں دستی طور پر اپ ڈیٹ کی جاتی ہیں۔ ترجمہ شدہ نقول خودکار طور پر تیار ہوتی ہیں اور حالیہ انگریزی تبدیلیوں سے پیچھے رہ سکتی ہیں۔

## آپ کا سیکھنے کا سفر

ان مراحل پر ترتیب سے عمل کریں، یا کسی موضوع کے انتخاب کے لیے نصاب کا جدول استعمال کریں۔

1. **سمجھیں:** آغاز کریں [تعارف](./00-Introduction/README.md) اور [بنیادی تصورات](./01-CoreConcepts/README.md).
2. **بنائیں:** بنائیں [پہلا سرور](./03-GettingStarted/01-first-server/README.md), [کلائنٹ](./03-GettingStarted/02-client/README.md)، اور [LLM کلائنٹ](./03-GettingStarted/03-llm-client/README.md)۔ پھر دریافت کریں [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)، اور [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)۔ چاہیں تو آزمائیں [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) اور دیگر [MCP ہوسٹس](./03-GettingStarted/12-mcp-hosts/README.md).
3. **محفوظ کریں:** مطالعہ کریں [سیکیورٹی](./02-Security/README.md), [سادہ توثیق](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)، اور [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **استعمال کریں:** دریافت کریں [ٹیسٹنگ](./03-GettingStarted/08-testing/README.md), [تعیناتی](./03-GettingStarted/09-deployment/README.md), [عملی نفاذ](./04-PracticalImplementation/README.md), [بہترین طریقے](./08-BestPractices/README.md)، اور [کیس اسٹڈیز](./09-CaseStudy/README.md).
5. **مزید آگے بڑھیں:** باقی میں سے انتخاب کریں [جدید موضوعات](./05-AdvancedTopics/README.md), [کمیونٹی کی شراکتیں](./06-CommunityContributions/README.md), [ابتدائی اپنانے کے اسباق](./07-LessonsfromEarlyAdoption/README.md), [ورکشاپ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [ڈیٹابیس لیبز](./11-MCPServerHandsOnLabs/README.md)، اور [ٹولنگ](./12-tooling/README.md)۔ چاہیں تو دریافت کریں [سرور کا جدید استعمال](./03-GettingStarted/10-advanced/README.md), [MRTR کی رہنمائی](./05-AdvancedTopics/mcp-protocol-features/README.md)، اور [MCP ایپس](./03-GettingStarted/15-mcp-apps/README.md).

## مکمل نصاب

اوقات صرف منصوبہ بندی کے تخمینے ہیں، ناپی گئی مدت نہیں، اور ان میں سیٹ اپ، ڈاؤن لوڈز، اور کلاؤڈ کی فراہمی شامل نہیں۔ اشاریے صرف رہنمائی کے لیے ہیں، اضافی وقت والے اسباق نہیں۔ **ابتدائی** سطح کے لیے MCP کا کوئی تجربہ درکار نہیں؛ **درمیانی** سطح کے لیے فرض کیا گیا ہے کہ آپ مقامی ٹول بنا سکتے ہیں؛ **اعلیٰ** سطح کے لیے فرض کیا گیا ہے کہ آپ اسے محفوظ اور ٹیسٹ کر سکتے ہیں۔ ہر منسلک سبق اپنی پیشگی شرائط فراہم کرتا ہے۔

| ماڈیول | موضوع | تفصیل | لنک | سطح | تخمینی وقت |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP کا تعارف | ماڈل کانٹیکسٹ پروٹوکول کا جائزہ اور AI پائپ لائنز میں اس کی اہمیت | [مزید پڑھیں](./00-Introduction/README.md) | ابتدائی | 20–40 منٹ |
| 0.1 | MCP کی اصطلاحات | ہوسٹس، کلائنٹس، سرورز، دریافت، اجازت نامے، اور دیگر بنیادی اصطلاحات کی سادہ زبان میں تعریفیں | [اصطلاحات](./00-Introduction/glossary.md) | ابتدائی | حوالہ |
| 01 | بنیادی تصورات کی وضاحت | MCP کے بنیادی تصورات کا گہرائی سے جائزہ | [مزید پڑھیں](./01-CoreConcepts/README.md) | ابتدائی | 20–40 منٹ |
| 1.1 | MCP میں کیا تبدیل ہوا (2026-07-28) | موجودہ specification میں اسٹیٹ لیس پروٹوکول، Extensions فریم ورک، اور فیچرز کی فرسودگی | [رہنما](./01-CoreConcepts/mcp-2026-07-28.md) | ابتدائی | 20–40 منٹ |
| 02 | MCP میں سیکیورٹی | سیکیورٹی خطرات اور بہترین طریقے؛ انٹرپرائز چیک لسٹس اختیاری ہیں | [مزید پڑھیں](./02-Security/README.md) | ابتدائی | 20–40 منٹ |
| 2.1 | CIMD اور DCR کی اجازت | محفوظ MCP سرور کے ذریعے ترجیحی CIMD رجسٹریشن کا فرسودہ DCR متبادل سے موازنہ | [نمونہ](./02-Security/samples/cimd-dcr-auth/README.md) | اعلیٰ | 60–120 منٹ |
| 03 | MCP کے ساتھ شروعات | ماحول کی تیاری، بنیادی سرورز/کلائنٹس، انضمام | [مزید پڑھیں](./03-GettingStarted/README.md) | ابتدائی | رہنمائی |
| 3.1 | پہلا سرور | اپنا پہلا MCP سرور بنائیں | [رہنما](./03-GettingStarted/01-first-server/README.md) | ابتدائی | 45–90 منٹ |
| 3.2 | پہلا کلائنٹ | ایک بنیادی MCP کلائنٹ تیار کریں | [رہنما](./03-GettingStarted/02-client/README.md) | ابتدائی | 45–90 منٹ |
| 3.3 | LLM کے ساتھ کلائنٹ | بڑے زبان کے ماڈلز کو مربوط کریں | [رہنما](./03-GettingStarted/03-llm-client/README.md) | ابتدائی | 45–90 منٹ |
| 3.4 | VS Code انضمام | VS Code میں MCP سرورز استعمال کریں | [رہنما](./03-GettingStarted/04-vscode/README.md) | ابتدائی | 45–90 منٹ |
| 3.5 | stdio سرور | stdio ٹرانسپورٹ استعمال کرتے ہوئے سرورز بنائیں | [رہنما](./03-GettingStarted/05-stdio-server/README.md) | ابتدائی | 45–90 منٹ |
| 3.6 | HTTP اسٹریمنگ | MCP میں HTTP اسٹریمنگ نافذ کریں | [رہنما](./03-GettingStarted/06-http-streaming/README.md) | ابتدائی | 45–90 منٹ |
| 3.7 | Microsoft Foundry Toolkit | MCP کے ساتھ Microsoft Foundry Toolkit استعمال کریں | [رہنما](./03-GettingStarted/07-aitk/README.md) | ابتدائی | 45–90 منٹ |
| 3.8 | ٹیسٹنگ | اپنے MCP سرور کے نفاذ کو ٹیسٹ کریں | [رہنما](./03-GettingStarted/08-testing/README.md) | درمیانی | 45–90 منٹ |
| 3.9 | تعیناتی | MCP سرورز کو پروڈکشن میں تعینات کریں | [رہنما](./03-GettingStarted/09-deployment/README.md) | درمیانی | 60–120 منٹ |
| 3.10 | سرور کا جدید استعمال | جدید فیچرز کے استعمال اور بہتر آرکیٹیکچر کے لیے جدید سرورز استعمال کریں | [رہنما](./03-GettingStarted/10-advanced/README.md) | اعلیٰ | 60–120 منٹ |
| 3.11 | سادہ توثیق | ایک باب جو ابتدا سے توثیق اور RBAC دکھاتا ہے | [رہنما](./03-GettingStarted/11-simple-auth/README.md) | درمیانی | 60–120 منٹ |
| 3.12 | MCP ہوسٹس | Claude Desktop، Cursor، Cline، اور دیگر MCP ہوسٹس ترتیب دیں | [رہنما](./03-GettingStarted/12-mcp-hosts/README.md) | ابتدائی | 45–90 منٹ |
| 3.13 | MCP Inspector | Inspector ٹول کے ذریعے MCP سرورز کی ڈیبگنگ اور ٹیسٹنگ کریں | [رہنما](./03-GettingStarted/13-mcp-inspector/README.md) | ابتدائی | 30–45 منٹ |
| 3.14 | کسی صارف یا ماڈل سے پوچھیں (منتقل کیا گیا) | پرانے بُک مارکس کے لیے برقرار رکھا گیا: 3.18 میں صارف سے پوچھیں، 5.6 یا 3.3 میں ماڈل سے پوچھیں | [اب آگے کہاں جائیں](./03-GettingStarted/14-sampling/README.md) | حوالہ | 5 منٹ |
| 3.15 | MCP ایپس | MCP ایپس بنائیں | [رہنما](./03-GettingStarted/15-mcp-apps/README.md) | اعلیٰ | 60–120 منٹ |
| 3.16 | Foundry Toolbox کیا ہے؟ | **اختیاری — کلاؤڈ درکار ہے.** MCP Inspector اور Python کے ذریعے Microsoft Foundry toolbox میں موجود ٹولز کی فہرست دیکھیں؛ Azure درکار ہے (بامعاوضہ وسائل) | [رہنما](./03-GettingStarted/16-foundry-toolbox/README.md) | درمیانی | 30–45 منٹ |
| 3.17 | بغیر حالت کی درخواستیں اور واضح ہینڈلز | دریافت، میٹا ڈیٹا، کالر سے منسلک باسکٹس، اور راؤنڈ رابن روٹنگ کے پیچھے دو ریپلیکس؛ Python، TypeScript، C#، نیز بنیادی تبادلے کے Java اور Rust پورٹس | [رہنما](./03-GettingStarted/17-stateless-core/README.md) | درمیانی | 45–60 منٹ |
| 3.18 | متعدد راؤنڈ ٹرپس پر مشتمل صارف کا اِن پٹ | ایلیسیٹیشن، واضح رضامندی، محفوظ تسلسل کی حالت، اور محفوظ ری ٹرائز؛ URL موڈ براؤزر میں سوال کرتا ہے، اس طرح اسناد ظاہر نہیں ہوتیں؛ Python، TypeScript، C#، نیز Java کا URL موڈ پیریٹی کلائنٹ | [رہنما](./03-GettingStarted/18-multi-round-trip/README.md) | درمیانی | 45–60 منٹ |
| 3.19 | سبسکرپشنز اور تبدیلی کے ایونٹس | تبدیلیوں کو سنیں، تصدیق کریں، فلٹر کریں، منقطع اسٹریم کے بعد دوبارہ سنیں، اور آپریشن کی کلید کے ذریعے ری ٹرائز کی نقلیں ختم کریں؛ Python | [رہنما](./03-GettingStarted/19-subscriptions/README.md) | درمیانی | 30–45 منٹ |
| 3.20 | نومبر کے ایک پیئر کو منتقل کریں | پرانے اور نئے پیئرز کو جانچیں، صرف اجازت ہونے پر متبادل اختیار کریں اور اجازت کی خرابی کی صورت میں کبھی نہیں، اور وائر ٹریس سے ثابت کریں کہ کون سی ریویژن چلی؛ Python لیب، جس میں Python، TypeScript، C#، Java، اور Rust کے لیے مائیگریشن کارڈز ہیں | [رہنما](./03-GettingStarted/20-migrate-legacy-peer/README.md) | اعلیٰ | 60–75 منٹ |
| 04 | عملی نفاذ | SDKs، ڈیبگنگ، ٹیسٹنگ، دوبارہ قابلِ استعمال پرامپٹ ٹیمپلیٹس | [مزید پڑھیں](./04-PracticalImplementation/README.md) | درمیانی | 60–120 منٹ |
| 4.1 | صفحہ بندی | کرسر پر مبنی صفحہ بندی کے ذریعے بڑے نتائج کے مجموعوں کو سنبھالیں | [رہنما](./04-PracticalImplementation/pagination/README.md) | درمیانی | 45–90 منٹ |
| 4.2 | کیشنگ | کسی ٹیننٹ کا ڈیٹا دوسروں کے ساتھ شیئر کیے بغیر کیٹلاگ کیش کریں: `ttlMs`, `cacheScope`، اجازت کے سیاق و سباق کے مطابق نجی کیشز، اور تبدیلی پر ان کی تنسیخ | [رہنما](./04-PracticalImplementation/caching/README.md) | درمیانی | 30–45 منٹ |
| 05 | MCP کے اعلیٰ موضوعات | ملٹی موڈل AI، اسکیلنگ، انٹرپرائز کا استعمال | [مزید پڑھیں](./05-AdvancedTopics/README.md) | اعلیٰ | نیویگیشن |
| 5.1 | Azure انٹیگریشن | Azure کے ساتھ MCP انٹیگریشن | [رہنما](./05-AdvancedTopics/mcp-integration/README.md) | اعلیٰ | 60–120 منٹ |
| 5.2 | ملٹی موڈیلٹی | متعدد موڈیلٹیز کے ساتھ کام کرنا | [رہنما](./05-AdvancedTopics/mcp-multi-modality/README.md) | اعلیٰ | 60–120 منٹ |
| 5.3 | OAuth2 ڈیمو | OAuth2 توثیق نافذ کریں | [رہنما](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | درمیانی | 60–120 منٹ |
| 5.4 | واضح سیاق و سباق | آرگیومنٹس، ریسورس URIs، اور سرور کے جاری کردہ ہینڈلز استعمال کریں؛ MCP میں پرانے Roots متروک ہیں `2026-07-28` | [رہنما](./05-AdvancedTopics/mcp-root-contexts/README.md) | اعلیٰ | 60–120 منٹ |
| 5.5 | روٹنگ | MCP روٹنگ کی حکمتِ عملیاں | [رہنما](./05-AdvancedTopics/mcp-routing/README.md) | اعلیٰ | 60–120 منٹ |
| 5.6 | ماڈل کو براہِ راست کال کریں | لاگت کی حدود اور الگ رضامندی کے ساتھ، ماڈل فراہم کنندہ کے ذریعے براہِ راست مواد تیار کریں؛ MCP میں پرانی Sampling متروک ہے `2026-07-28` | [رہنما](./05-AdvancedTopics/mcp-sampling/README.md) | اعلیٰ | 60–120 منٹ |
| 5.7 | اسکیلنگ | MCP نفاذات کو اسکیل کریں | [رہنما](./05-AdvancedTopics/mcp-scaling/README.md) | اعلیٰ | 60–120 منٹ |
| 5.8 | سیکیورٹی | اعلیٰ درجے کے سیکیورٹی پہلو | [رہنما](./05-AdvancedTopics/mcp-security/README.md) | اعلیٰ | 60–120 منٹ |
| 5.9 | ویب تلاش | ویب تلاش کی صلاحیتیں نافذ کریں | [رہنما](./05-AdvancedTopics/web-search-mcp/README.md) | اعلیٰ | 60–120 منٹ |
| 5.10 | ریئل ٹائم اسٹریمنگ | ریئل ٹائم اسٹریمنگ کی فعالیت بنائیں | [رہنما](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | اعلیٰ | 60–120 منٹ |
| 5.11 | ریئل ٹائم تلاش | ریئل ٹائم تلاش نافذ کریں | [رہنما](./05-AdvancedTopics/mcp-realtimesearch/README.md) | اعلیٰ | 60–120 منٹ |
| 5.12 | Entra ID توثیق | Microsoft Entra ID کے ساتھ توثیق | [رہنما](./05-AdvancedTopics/mcp-security-entra/README.md) | درمیانی | 60–120 منٹ |
| 5.13 | Foundry انٹیگریشن | Microsoft Foundry کے ساتھ انٹیگریٹ کریں | [رہنما](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | اعلیٰ | 60–120 منٹ |
| 5.14 | سیاق و سباق کی انجینئرنگ | موثر سیاق و سباق کی انجینئرنگ کی تکنیکیں | [رہنما](./05-AdvancedTopics/mcp-contextengineering/README.md) | اعلیٰ | 60–120 منٹ |
| 5.15 | MCP کسٹم ٹرانسپورٹ | کسٹم ٹرانسپورٹ کے نفاذات | [رہنما](./05-AdvancedTopics/mcp-transport/README.md) | اعلیٰ | 60–120 منٹ |
| 5.16 | پروٹوکول کی خصوصیات | پیش رفت کی اطلاعات، منسوخی، ریسورس ٹیمپلیٹس | [رہنما](./05-AdvancedTopics/mcp-protocol-features/README.md) | اعلیٰ | 60–120 منٹ |
| 5.17 | مخاصمانہ کثیر ایجنٹ استدلال | دو ایجنٹس مشترکہ MCP ٹولز استعمال کرتے ہوئے مخالف مؤقف پیش کرتے ہیں، اور ایک جج ایجنٹ ان کا جائزہ لیتا ہے | [رہنما](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | اعلیٰ | 60–120 منٹ |
| 5.18 | Foundry Toolbox کے ساتھ ہوسٹڈ ایجنٹ | **اختیاری – کلاؤڈ درکار ہے.** Python یا .NET کا ہوسٹڈ ایجنٹ جو Foundry toolbox استعمال کرتا ہے، اس میں کالر کی جانب سے منظوری کی جانچ، ورژن پننگ، اور ٹول سرچ شامل ہیں؛ Azure درکار ہے (معاوضے والے وسائل) | [رہنما](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | اعلیٰ | 60–90 منٹ |
| 5.19 | بیٹا ایکسٹینشنز | **اختیاری.** لائف سائیکل کے مرحلے کے لحاظ سے Skills، Server Cards، اور Events کا موازنہ کریں؛ مقامی پول موڈ Events فکسچر چلائیں | [رہنما](./05-AdvancedTopics/mcp-beta-extensions/README.md) | اعلیٰ | 45–60 منٹ |
| 5.20 | Tasks ایکسٹینشن | وعدہ نہیں، ایک ٹاسک واپس کریں: آپٹ اِن کریں، پول کریں، اِن پٹ فراہم کریں، منسوخ کریں، اور دوبارہ شروع ہونے کے بعد پھر جاری کریں (بیٹا ایکسٹینشن)؛ Python، C# | [رہنما](./05-AdvancedTopics/mcp-tasks/README.md) | اعلیٰ | 60–75 منٹ |
| 5.21 | گیٹ وے پالیسی | اس درخواست کو مجاز قرار دیں جسے گیٹ وے حقیقتاً آگے بھیجتا ہے: روٹنگ اور `Mcp-Param-*` باڈی کے مقابلے میں ہیڈرز کی جانچ کریں، ٹوکن سے اجازت دیں، اسکوپس کی سطح بڑھائیں، W3C ٹریس سیاق و سباق آگے منتقل کریں، اور ضائع شدہ رائٹس کو محفوظ طریقے سے دوبارہ آزمائیں؛ Python، TypeScript؛ اختیاری APIM پالیسی | [رہنما](./05-AdvancedTopics/mcp-gateway-policy/README.md) | اعلیٰ | 75–90 منٹ |
| 5.22 | انٹرپرائز توثیق (اختیاری) | یہ ٹوکن کس نے جاری کیا، اور کس کے لیے؟ صارف کی ڈیلیگیشن، کلائنٹ اسناد (M2M) اور Enterprise-Managed Authorization ID-JAG تبادلے کا، جاری کنندہ اور آڈینس کے لحاظ سے موازنہ کریں؛ صرف مقامی جاری کنندگان کے ساتھ؛ Python، TypeScript | [رہنما](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | اعلیٰ | 60–90 منٹ |
| 06 | کمیونٹی میں شراکت | MCP ایکو سسٹم میں تعاون کرنے کا طریقہ | [رہنما](./06-CommunityContributions/README.md) | درمیانی | 20–40 منٹ |
| 6.1 | دریافت، اعتماد کے برابر نہیں | رجسٹری کی فہرست کی توثیق کریں، ٹول کی تعریفیں پن کریں، اور دریافت کو اجازت سے الگ رکھیں | [رہنما](./06-CommunityContributions/discover-vs-trust/README.md) | درمیانی | 45–60 منٹ |
| 07 | ابتدائی اختیار سے حاصل ہونے والی بصیرتیں | حقیقی دنیا کے نفاذ کی کہانیاں | [رہنما](./07-LessonsfromEarlyAdoption/README.md) | درمیانی | 20–40 منٹ |
| 7.1 | Microsoft MCP سرورز | Microsoft MCP سرور کی مثالیں دیکھیں | [رہنما](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | درمیانی | 20–40 منٹ |
| 08 | MCP کے بہترین طریقے | کارکردگی، خرابیوں سے تحفظ، لچک | [رہنما](./08-BestPractices/README.md) | درمیانی | 20–40 منٹ |
| 8.1 | قابلِ اعتماد سائیڈ کارز | قابلِ اعتماد ہونے کے نمونے دیکھیں | [رہنما](./08-BestPractices/reliability-sidecars/README.md) | درمیانی | 60–120 منٹ |
| 8.2 | ٹول ڈیزائن | ایسے ٹولز ڈیزائن کریں جنہیں ماڈل منتخب کر سکے اور کلائنٹ قابلِ اعتماد سمجھے: ساختہ نتائج، اسکیما کی حدود، پن کی گئی تعریفیں | [رہنما](./08-BestPractices/tool-design/README.md) | درمیانی | 60–90 منٹ |
| 09 | MCP کیس اسٹڈیز | عملی نفاذ کی مثالیں | [رہنما](./09-CaseStudy/README.md) | درمیانی | 20–40 منٹ |
| 9.1 | دستاویزات MCP کیس اسٹڈی | دستاویزات کے سرور کا منظرنامہ دیکھیں | [رہنما](./09-CaseStudy/docs-mcp/README.md) | درمیانی | 45–90 منٹ |
| 10 | عملی ورکشاپ | Microsoft Foundry Toolkit کے ساتھ MCP سرور بنانا | [ورکشاپ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | درمیانی | نیویگیشن |
| 10.1 | ماڈلز اور ایجنٹس | ماڈلز اور ایجنٹس دیکھیں | [لیب 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | درمیانی | 45–90 منٹ |
| 10.2 | براؤزر ایجنٹ | براؤزر ایجنٹ منسلک کریں | [لیب 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | درمیانی | 45–90 منٹ |
| 10.3 | موسم کا سرور | موسم کا سرور بنائیں | [لیب 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | درمیانی | 45–90 منٹ |
| 10.4 | ترقیاتی ورک فلو | Git اور ایڈیٹر کے ورک فلو کو خودکار بنائیں | [لیب 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | درمیانی | 45–90 منٹ |
| 11 | MCP سرور کا ڈیٹابیس انٹیگریشن | PostgreSQL انٹیگریشن کے لیے 13 لیبز پر مشتمل جامع عملی تعلیمی راستہ | [لیبز](./11-MCPServerHandsOnLabs/README.md) | اعلیٰ | نیویگیشن |
| 11.1 | تعارف | ڈیٹابیس انٹیگریشن اور ریٹیل اینالیٹکس کے استعمال کے معاملے کے ساتھ MCP کا جائزہ | [لیب 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.2 | بنیادی آرکیٹیکچر | MCP سرور آرکیٹیکچر، ڈیٹابیس کی تہوں، اور سیکیورٹی کے نمونوں کو سمجھنا | [لیب 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.3 | سیکیورٹی اور ملٹی ٹیننسی | Row Level Security، توثیق، اور متعدد ٹیننٹس کے ڈیٹا تک رسائی | [لیب 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.4 | ماحول کی سیٹ اپ | ترقیاتی ماحول، Docker، اور Azure وسائل کی سیٹ اپ | [لیب 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.5 | ڈیٹابیس ڈیزائن | PostgreSQL سیٹ اپ، ریٹیل اسکیما ڈیزائن، اور نمونہ ڈیٹا | [لیب 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.6 | MCP سرور کا نفاذ | ڈیٹابیس انٹیگریشن کے ساتھ سرور بنانا | [لیب 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.7 | ٹول کی تیاری | ڈیٹابیس کوئری ٹولز اور اسکیما کی خودکار جانچ بنانا | [لیب 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.8 | سیمینٹک تلاش | Azure OpenAI اور pgvector کے ساتھ ویکٹر ایمبیڈنگز نافذ کرنا | [لیب 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.9 | ٹیسٹنگ اور ڈیبگنگ | ٹیسٹنگ کی حکمتِ عملیاں، ڈیبگنگ ٹولز، اور توثیق کے طریقے | [لیب 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.10 | VS Code انٹیگریشن | VS Code MCP انٹیگریشن اور AI Chat کے استعمال کی تشکیل | [لیب 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.11 | تعیناتی کی حکمتِ عملیاں | Docker تعیناتی، Azure Container Apps، اور اسکیلنگ کے پہلو | [لیب 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.11a | دو حقیقی ریپلیکس | **اختیاری.** مشترکہ اسٹور کے ساتھ دو ریپلیکا پراسیسز پر ایک ہی کال چلائیں، ایک کو دوبارہ شروع کریں، محفوظ طریقے سے دوبارہ کوشش کریں، اور ٹریسز کو باہم مربوط کریں؛ اختیاری بجٹ کی حد والا Azure ٹیمپلیٹ | [رہنما](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | اعلیٰ | 45–60 منٹ |
| 11.12 | مانیٹرنگ | Application Insights، لاگنگ، کارکردگی کی نگرانی | [لیب 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 11.13 | بہترین طریقے | کارکردگی کی بہتری، سیکیورٹی کو مضبوط بنانا، اور پروڈکشن کے مشورے | [لیب 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | اعلیٰ | ہر ایک 45–90 منٹ |
| 12 | ٹولنگ | MCP سرورز کو ہوسٹ ایپلیکیشنز سے منسلک کریں | [رہنما](./12-tooling/README.md) | درمیانی | 20–40 منٹ |
| 12.1 | Copilot ایپ | Copilot ایپ میں MCP سرورز استعمال کریں | [رہنما](./12-tooling/01-copilot-app/README.md) | درمیانی | 45–90 منٹ |

## نمونہ کوڈ پروجیکٹس

شروع کرنے کے لیے کیلکولیٹر کا نمونہ منتخب کریں، پھر عملی نفاذات دیکھیں۔

### MCP کیلکولیٹر کے بنیادی نمونے

| زبان | تفصیل | لنک |
|----------|-------------|------|
| C# | MCP سرور کی مثال | [کوڈ دیکھیں](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP کیلکولیٹر | [کوڈ دیکھیں](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP ڈیمو | [کوڈ دیکھیں](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP سرور | [کوڈ دیکھیں](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP مثال | [کوڈ دیکھیں](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP مثال | [کوڈ دیکھیں](./03-GettingStarted/samples/rust/README.md) |

### اعلیٰ درجے کی MCP تنفیذات

| زبان | تفصیل | لنک |
|----------|-------------|------|
| C# | اعلیٰ درجے کی مثال | [کوڈ دیکھیں](./04-PracticalImplementation/samples/csharp/README.md) |
| Java with Spring | کنٹینر ایپ کی مثال | [کوڈ دیکھیں](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | اعلیٰ درجے کی مثال | [کوڈ دیکھیں](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | پیچیدہ تنفیذ | [کوڈ دیکھیں](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | کنٹینر کی مثال | [کوڈ دیکھیں](./04-PracticalImplementation/samples/typescript/README.md) |

## ضروری پس منظر

MCP ایک پروٹوکول ہے: معلومات کے تبادلے کے لیے مشترکہ اصولوں کا ایک مجموعہ۔ MCP **میزبان** ایک ایسی ایپلیکیشن ہے جو ماڈل کے ساتھ تعاملات کا انتظام کرتی ہے اور ہر MCP کے لیے ایک **کلائنٹ** بناتی ہے جس سے یہ **سرور** جڑتا ہے۔ ہر کلائنٹ صرف ایک سرور کے ساتھ رابطہ کرتا ہے۔ سرورز ٹولز، وسائل اور پرامپٹس جیسی صلاحیتیں فراہم کرتے ہیں۔ ماڈل بذاتِ خود MCP کلائنٹ نہیں ہے۔

## مدد اور وسائل

- استعمال کریں [مطالعے کی رہنما کتاب](./study_guide.md) بصری نقشے اور تجویز کردہ سیکھنے کے راستوں کے لیے، [اصطلاحات کی لغت](./00-Introduction/glossary.md) نامانوس اصطلاحات کے لیے، اور [تبدیلیوں کا ریکارڈ](./changelog.md) نصاب کی تازہ کاریوں کے لیے۔
- شامل ہوں [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) MCP پر گفتگو کے لیے، یا تشریف لائیں [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) مصنوعات کے بارے میں رائے اور مسائل کے لیے۔
- دیکھیں [MCP دستاویزات](https://modelcontextprotocol.io/) اور [MCP کمیونٹی](https://modelcontextprotocol.io/community/communication).

### کثیر لسانی معاونت

#### ترجمے جن کی دیکھ بھال کی جاتی ہے [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[عربی](../ar/README.md) | [بنگالی](../bn/README.md) | [بلغاری](../bg/README.md) | [برمی (میانمار)](../my/README.md) | [چینی (آسان چینی)](../zh-CN/README.md) | [چینی (روایتی، ہانگ کانگ)](../zh-HK/README.md) | [چینی (روایتی، مکاؤ)](../zh-MO/README.md) | [چینی (روایتی، تائیوان)](../zh-TW/README.md) | [کروشیائی](../hr/README.md) | [چیک](../cs/README.md) | [ڈینش](../da/README.md) | [ڈچ](../nl/README.md) | [ایسٹونین](../et/README.md) | [فنش](../fi/README.md) | [فرانسیسی](../fr/README.md) | [جرمن](../de/README.md) | [یونانی](../el/README.md) | [عبرانی](../he/README.md) | [ہندی](../hi/README.md) | [ہنگیرین](../hu/README.md) | [انڈونیشی](../id/README.md) | [اطالوی](../it/README.md) | [جاپانی](../ja/README.md) | [کنڑ](../kn/README.md) | [خمیر](../km/README.md) | [کوریائی](../ko/README.md) | [لتھوانیائی](../lt/README.md) | [ملائی](../ms/README.md) | [ملیالم](../ml/README.md) | [مراٹھی](../mr/README.md) | [نیپالی](../ne/README.md) | [نائجیریائی پِجن](../pcm/README.md) | [نارویجین](../no/README.md) | [فارسی (فارسی)](../fa/README.md) | [پولش](../pl/README.md) | [پرتگالی (برازیل)](../pt-BR/README.md) | [پرتگالی (پرتگال)](../pt-PT/README.md) | [پنجابی (گورمکھی)](../pa/README.md) | [رومانیائی](../ro/README.md) | [روسی](../ru/README.md) | [سربیائی (سیریلک)](../sr/README.md) | [سلوواک](../sk/README.md) | [سلووینیائی](../sl/README.md) | [ہسپانوی](../es/README.md) | [سواحلی](../sw/README.md) | [سویڈش](../sv/README.md) | [تاگالوگ (فلپائنی)](../tl/README.md) | [تمل](../ta/README.md) | [تیلگو](../te/README.md) | [تھائی](../th/README.md) | [ترکی](../tr/README.md) | [یوکرینی](../uk/README.md) | [اردو](./README.md) | [ویتنامی](../vi/README.md)

> **مقامی طور پر کلون کرنا پسند ہے؟?**
>
> اس ریپوزٹری میں 50 سے زیادہ زبانوں کے تراجم شامل ہیں، جس سے ڈاؤن لوڈ کا سائز خاصا بڑھ جاتا ہے۔ تراجم کے بغیر کلون کرنے کے لیے sparse checkout استعمال کریں:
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
> اس طرح آپ کو کورس مکمل کرنے کے لیے درکار ہر چیز بہت تیز ڈاؤن لوڈ کے ساتھ مل جائے گی۔
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 سیکھنے کی کمیونٹی میں تعاون

آپ جیسے سیکھنے والوں کے تعاون سے یہ نصاب مزید مضبوط ہوتا ہے! چاہے آپ کوئی املا کی غلطی درست کر رہے ہوں، زیادہ واضح وضاحت تجویز کر رہے ہوں یا کوئی نئی مثال شامل کر رہے ہوں، آپ کا تعاون دوسرے مبتدیوں کو کامیاب ہونے میں مدد دیتا ہے۔

Microsoft کے معزز پیشہ ور کا شکریہ [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) کوڈ کے نمونے فراہم کرنے پر۔

تعاون کا عمل خوش آئند اور معاون ہونے کے لیے بنایا گیا ہے۔ زیادہ تر تعاون کے لیے Contributor License Agreement (CLA)درکار ہوتا ہے، لیکن خودکار ٹولز اس عمل میں آپ کی آسانی سے رہنمائی کریں گے۔

## 📜 اوپن سورس کے ذریعے سیکھنا

یہ پورا نصاب MIT [لائسنس](../../LICENSE)کے تحت دستیاب ہے، یعنی آپ اسے آزادانہ طور پر استعمال، ترمیم اور شیئر کر سکتے ہیں۔ اس سے دنیا بھر کے ڈویلپرز کے لیے MCP کا علم قابلِ رسائی بنانے کے ہمارے مشن کو تقویت ملتی ہے۔
## 🤝 تعاون کے رہنما اصول

یہ منصوبہ تعاون اور تجاویز کا خیرمقدم کرتا ہے۔ زیادہ تر تعاون کے لیے آپ کو اس بات سے اتفاق کرنا ہوگا کہ آپ
Contributor License Agreement (CLA) پر رضامند ہیں، جس میں آپ اقرار کرتے ہیں کہ آپ کو ہمیں یہ حق دینے کا اختیار حاصل ہے، اور آپ واقعی یہ حق ہمیں دیتے ہیں
کہ ہم آپ کے تعاون کو استعمال کر سکیں۔ تفصیلات کے لیے ملاحظہ کریں <https://cla.opensource.microsoft.com>.

جب آپ پل ریکویسٹ جمع کرائیں گے، تو CLA بوٹ خودکار طور پر تعین کرے گا کہ آیا آپ کو فراہم کرنا ہوگا
CLA، اور PR کو مناسب طور پر نشان زد کرے گا (مثلاً، اسٹیٹس چیک، تبصرہ)۔ بس ان ہدایات پر عمل کریں
جو بوٹ فراہم کرے گا۔ ہمارے CLA کو استعمال کرنے والے تمام ریپوز میں یہ عمل آپ کو صرف ایک بار کرنا ہوگا۔

اس منصوبے نے اختیار کیا ہے [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
مزید معلومات کے لیے دیکھیں [ضابطۂ اخلاق کے اکثر پوچھے جانے والے سوالات](https://opensource.microsoft.com/codeofconduct/faq/) یا
رابطہ کریں [opencode@microsoft.com](mailto:opencode@microsoft.com) اگر آپ کے مزید سوالات یا تبصرے ہوں۔

---

*کیا آپ اپنا MCP کا سفر شروع کرنے کے لیے تیار ہیں؟ آغاز کریں [ماڈیول 00 - MCP کا تعارف](./00-Introduction/README.md) اور Model Context Protocol کی ترقی کی دنیا میں اپنے پہلے قدم اٹھائیں!*



## 🎒 دیگر کورسز
ہماری ٹیم دوسرے کورسز بھی تیار کرتی ہے! یہ بھی دیکھیں:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![مبتدیوں کے لیے LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![مبتدیوں کے لیے LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![مبتدیوں کے لیے LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / ایجنٹس
[![مبتدیوں کے لیے AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![مبتدیوں کے لیے Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![مبتدیوں کے لیے MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![مبتدیوں کے لیے AI ایجنٹس](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### جنریٹو AI سلسلہ
[![مبتدیوں کے لیے جنریٹو AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![جنریٹو AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![جنریٹو AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![جنریٹو AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### بنیادی تعلیم
[![مبتدیوں کے لیے ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![مبتدیوں کے لیے ڈیٹا سائنس](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![مبتدیوں کے لیے AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![مبتدیوں کے لیے سائبر سیکیورٹی](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![مبتدیوں کے لیے ویب ڈویلپمنٹ](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![مبتدیوں کے لیے IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![مبتدیوں کے لیے XR ڈویلپمنٹ](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot سلسلہ
[![AI کے ساتھ جوڑی پروگرامنگ کے لیے Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C کے لیے Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot ایڈونچر](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->