# Протокол за контекст на модела (MCP) за начинаещи

![MCP за начинаещи](../../translated_images/bg/mcp-beginners.2ce2b317996369ff.webp) 

[![Сътрудници в GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Проблеми в GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Заявки за изтегляне в GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Добре дошли с PR-и](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Топ списък на MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Наблюдатели в GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Разклонения в GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Звезди в GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord на Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Тази учебна програма с отворен код представя основите на Протокола за контекст на модела (MCP) чрез примери от реалния свят на различни езици в .NET (C#), Java, TypeScript, JavaScript, Rust и Python. Тя е предназначена за разработчици и се фокусира върху практическите техники за изграждане на модулни, мащабируеми и сигурни работни процеси с ИИ — от първия ви сървър, базиран на заявки, до откриване, оторизация, тестване, внедряване, маршрутизиране и мащабиране.

## Какво ще научите

- Да обяснявате хостовете, клиентите и сървърите на MCP и техните възможности.
- Да обяснявате как работи моделът на MCP без състояние, базиран на заявки: не е необходимо да настройвате сесия, сървърите описват себе си чрез `server/discover`, а всяка заявка носи собствени метаданни.
- Да изграждате и тествате MCP сървър и да свързвате клиент.
- Да прилагате практики за сигурност в MCP приложения.
- Да използвате MCP в практически проекти и да изследвате усъвършенствани шаблони.

## Бърз старт

Необходими са ви основни познания по програмиране, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)и [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), който включва npm.

1. Клонирайте хранилището и го отворете във VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   За да изтеглите без преводи, използвайте инструкциите за sparse-checkout в [Поддръжка на няколко езика](#multi-language-support).
2. Инсталирайте и изградете [примера за първи сървър на TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Изпълнете `npm run inspector` както е описано в примера. Използвайте поправената версия 2.18.0 на Inspector, изберете съвременния протокол, свържете се и извикайте `add` с `1` и `2`; резултатът трябва да бъде `3`. В [ръководството за Inspector](./03-GettingStarted/13-mcp-inspector/README.md) са обяснени инструментът и бюлетинът за сигурност за версия 2.17.0.

   Ако пакетът на Inspector не е наличен във вашия регистър, следвайте [инструкциите за изграждане от изходния код](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), след което изпълнете тази команда от директорията на примера, като замените `<inspector-cli-path>` с пътя до изградения CLI:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Продължете с [урока за първи сървър](./03-GettingStarted/01-first-server/README.md) и [пътеката за обучение](#your-learning-journey). За да използвате друг език, изберете [пример за калкулатор](#basic-mcp-calculator-samples), например [калкулатора на Python](./03-GettingStarted/samples/python/README.md).

## Версия на MCP

Тази учебна програма е съобразена със [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP използва версии на протокола, задавани по дата; вижте [версионирането на спецификацията](https://modelcontextprotocol.io/specification/versioning) и [Какво е променено в MCP](./01-CoreConcepts/mcp-2026-07-28.md) за подробности.

Версията `2026-07-28` премахва `initialize` рукуването и `Mcp-Session-Id` сесията на протокола. Не отваряте сесия преди извикване на инструмент: всяка заявка включва версията на протокола и възможностите на клиента, а клиентът може първо да извика `server/discover` за да научи какво поддържа сървърът. Приложенията все още могат да поддържат собствено състояние; MCP просто не изисква протоколът да го пренася. Уроците, които умишлено запазват по-старото поведение, са обозначени като наследени.

## Текущо състояние

Към 4 декември 2026 г. уроците и примерите от първа страна в модулите 00–12 са предназначени за MCP `2026-07-28`. Външните сървъри, хостове и доставчици, споменати в уроците, може да поддържат други версии.

- **Автоматизирани проверки:** Работният процес за [валидиране на примерите](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([мина](../../.github/workflows/samples-ci.yml)) 60 задачи `main` при комит `7977ad14`; една условна задача беше пропусната. Той включва Rust, Java, JavaScript и TypeScript, .NET и Python. Някои задачи са споделени тестови набори, които обхващат няколко примера. Последващите промени се валидират в собствените им заявки за изтегляне.
- **Какво не доказват проверките:** Те изпълняват офлайн изграждания и тестове. Не изпълняват всеки фрагмент от код в уроците и не проверяват реални доставчици на модели или облачни услуги, процеси на влизане или графични инструменти. За стъпките, които изискват ваши собствени акаунти или ресурси, проверявайте предварителните изисквания към всеки урок.
- **Подробности и история:** В [журнала на промените](./changelog.md) са изброени промените в учебната програма по дати. В [доклада за отстраняване на проблеми](./REMEDIATION_REPORT.md) са записани обхватът на проверката и оставащите пропуски, а [одитният доклад](./AUDIT_REPORT.md) представлява историческа базова версия от 2 декември.
- **Преводи:** Само английските файлове се актуализират ръчно. Преведените копия се генерират и може да изостават спрямо последните промени в английската версия.

## Вашата учебна пътека

Следвайте тези етапи по ред или използвайте таблицата на учебната програма, за да изберете тема.

1. **Запознайте се:** Започнете с [въведението](./00-Introduction/README.md) и [основните понятия](./01-CoreConcepts/README.md).
2. **Изградете:** Създайте [първи сървър](./03-GettingStarted/01-first-server/README.md), [клиент](./03-GettingStarted/02-client/README.md)и [клиент за LLM](./03-GettingStarted/03-llm-client/README.md). След това разгледайте [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)и [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). По желание изпробвайте [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) и други [MCP хостове](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Защитете:** Проучете [сигурността](./02-Security/README.md), [опростеното удостоверяване](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)и [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Приложете:** Разгледайте [тестването](./03-GettingStarted/08-testing/README.md), [внедряването](./03-GettingStarted/09-deployment/README.md), [практическото внедряване](./04-PracticalImplementation/README.md), [най-добрите практики](./08-BestPractices/README.md)и [примерите от практиката](./09-CaseStudy/README.md).
5. **Продължете по-нататък:** Изберете измежду останалите [усъвършенствани теми](./05-AdvancedTopics/README.md), [приноси на общността](./06-CommunityContributions/README.md), [уроци за ранно възприемане](./07-LessonsfromEarlyAdoption/README.md), [работилница](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [лабораторни упражнения с бази данни](./11-MCPServerHandsOnLabs/README.md)и [инструменти](./12-tooling/README.md). По желание разгледайте [усъвършенстваното използване на сървъри](./03-GettingStarted/10-advanced/README.md), [извличането на данни чрез MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)и [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Пълна учебна програма

Посоченото време е приблизителна оценка за планиране, а не измерена продължителност; то не включва настройката, изтеглянията и осигуряването на облачни ресурси. Индексите служат за навигация, а не обозначават допълнителни уроци с определена продължителност. **Начинаещо ниво** предполага, че нямате опит с MCP; **средно ниво** предполага, че можете да изградите локален инструмент; **напреднало ниво** предполага, че можете да защитите и тествате такъв инструмент. Всеки урок в линковете посочва собствените си предварителни изисквания.

| Модул | Тема | Описание | Връзка | Ниво | Ориентировъчно време |
|--------|-------|-------------|------|-------|----------------|
| 00 | Въведение в MCP | Общ преглед на Протокола за контекст на модела и значението му за конвейерите с ИИ | [Прочетете повече](./00-Introduction/README.md) | Начинаещо | 20–40 мин |
| 0.1 | Речник на MCP | Определения на разбираем език за хостове, клиенти, сървъри, откриване, оторизация и други основни термини | [Речник](./00-Introduction/glossary.md) | Начинаещо | Справочник |
| 01 | Обяснение на основните понятия | Задълбочено разглеждане на основните понятия в MCP | [Прочетете повече](./01-CoreConcepts/README.md) | Начинаещо | 20–40 мин |
| 1.1 | Какво е променено в MCP (2026-07-28) | Протокол без състояние, рамка за разширения и остарели функции в текущата спецификация | [Ръководство](./01-CoreConcepts/mcp-2026-07-28.md) | Начинаещо | 20–40 мин |
| 02 | Сигурност в MCP | Заплахи за сигурността и най-добри практики; контрольните списъци за предприятия са незадължителни | [Прочетете повече](./02-Security/README.md) | Начинаещо | 20–40 мин |
| 2.1 | Оторизация с CIMD и DCR | Сравнение на предпочитаната регистрация чрез CIMD с резервния вариант DCR, отбелязан като остарял, чрез защитен MCP сървър | [Пример](./02-Security/samples/cimd-dcr-auth/README.md) | Напреднало | 60–120 мин |
| 03 | Първи стъпки с MCP | Настройка на средата, основни сървъри/клиенти, интеграция | [Прочетете повече](./03-GettingStarted/README.md) | Начинаещо | Навигация |
| 3.1 | Първи сървър | Създайте първия си MCP сървър | [Ръководство](./03-GettingStarted/01-first-server/README.md) | Начинаещо | 45–90 мин |
| 3.2 | Първи клиент | Разработете основен MCP клиент | [Ръководство](./03-GettingStarted/02-client/README.md) | Начинаещо | 45–90 мин |
| 3.3 | Клиент с LLM | Интегрирайте големи езикови модели | [Ръководство](./03-GettingStarted/03-llm-client/README.md) | Начинаещо | 45–90 мин |
| 3.4 | Интеграция с VS Code | Използвайте MCP сървъри във VS Code | [Ръководство](./03-GettingStarted/04-vscode/README.md) | Начинаещо | 45–90 мин |
| 3.5 | stdio сървър | Създавайте сървъри с транспорт stdio | [Ръководство](./03-GettingStarted/05-stdio-server/README.md) | Начинаещо | 45–90 мин |
| 3.6 | HTTP поточно предаване | Внедрете HTTP поточно предаване в MCP | [Ръководство](./03-GettingStarted/06-http-streaming/README.md) | Начинаещо | 45–90 мин |
| 3.7 | Microsoft Foundry Toolkit | Използвайте Microsoft Foundry Toolkit с MCP | [Ръководство](./03-GettingStarted/07-aitk/README.md) | Начинаещо | 45–90 мин |
| 3.8 | Тестване | Тествайте реализацията на MCP сървъра си | [Ръководство](./03-GettingStarted/08-testing/README.md) | Средно | 45–90 мин |
| 3.9 | Внедряване | Внедрете MCP сървъри в продукционна среда | [Ръководство](./03-GettingStarted/09-deployment/README.md) | Средно | 60–120 мин |
| 3.10 | Усъвършенствано използване на сървъри | Използвайте усъвършенствани сървъри за разширени функции и подобрена архитектура | [Ръководство](./03-GettingStarted/10-advanced/README.md) | Напреднало | 60–120 мин |
| 3.11 | Опростено удостоверяване | Глава, която от самото начало ви показва удостоверяването и RBAC | [Ръководство](./03-GettingStarted/11-simple-auth/README.md) | Средно | 60–120 мин |
| 3.12 | MCP хостове | Конфигурирайте Claude Desktop, Cursor, Cline и други MCP хостове | [Ръководство](./03-GettingStarted/12-mcp-hosts/README.md) | Начинаещо | 45–90 мин |
| 3.13 | MCP Inspector | Отстранявайте грешки и тествайте MCP сървъри с инструмента Inspector | [Ръководство](./03-GettingStarted/13-mcp-inspector/README.md) | Начинаещо | 30–45 мин |
| 3.14 | Попитайте потребител или модел (преместено) | Запазено за стари отметки: попитайте потребител в 3.18, попитайте модел в 5.6 или 3.3 | [Как да продължите](./03-GettingStarted/14-sampling/README.md) | Справочник | 5 мин |
| 3.15 | MCP Apps | Създавайте MCP Apps | [Ръководство](./03-GettingStarted/15-mcp-apps/README.md) | Напреднало | 60–120 мин |
| 3.16 | Какво представлява Foundry Toolbox? | **Незадължително – изисква облак.** Избройте инструментите в кутията с инструменти на Microsoft Foundry с MCP Inspector и Python; изисква Azure (платени ресурси) | [Ръководство](./03-GettingStarted/16-foundry-toolbox/README.md) | Средно | 30–45 мин |
| 3.17 | Заявки без състояние и явни манипулатори | Откриване, метаданни, кошници, свързани с извикващия, и две реплики зад маршрутизиране по принципа round-robin; Python, TypeScript, C#, както и портове на основния обмен за Java и Rust | [Ръководство](./03-GettingStarted/17-stateless-core/README.md) | Средно ниво | 45–60 мин |
| 3.18 | Въвеждане от потребителя с множество обиколни заявки | Elicitation, изрично съгласие, защитено състояние за продължаване и безопасни повторни опити; режимът с URL отправя заявката в браузъра, без да разкрива идентификационни данни; Python, TypeScript, C#, както и клиент на Java с паритет за режима с URL | [Ръководство](./03-GettingStarted/18-multi-round-trip/README.md) | Средно ниво | 45–60 мин |
| 3.19 | Абонаменти и събития за промени | Следене на промени, потвърждаване, филтриране, повторно слушане след прекъснат поток и премахване на дублираните повторни опити с ключ за операцията; Python | [Ръководство](./03-GettingStarted/19-subscriptions/README.md) | Средно ниво | 30–45 мин |
| 3.20 | Мигриране на peer от ноември | Проверка на стари и нови peer-и, резервен вариант само когато е разрешен и никога при грешка в оторизацията, както и доказване коя ревизия е изпълнена чрез проследяване по мрежовия протокол; практическа работа с Python и карти за мигриране за Python, TypeScript, C#, Java и Rust | [Ръководство](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Напреднало ниво | 60–75 мин |
| 04 | Практическа реализация | SDK, отстраняване на грешки, тестване, шаблони за повторно използвани prompt-и | [Прочетете още](./04-PracticalImplementation/README.md) | Средно ниво | 60–120 мин |
| 4.1 | Пагинация | Работа с големи набори от резултати чрез пагинация, базирана на курсори | [Ръководство](./04-PracticalImplementation/pagination/README.md) | Средно ниво | 45–90 мин |
| 4.2 | Кеширане | Кеширане на каталог, без споделяне на данните на различни клиенти: `ttlMs`, `cacheScope`, частни кешове за всеки контекст на оторизация и невалидиране при промяна | [Ръководство](./04-PracticalImplementation/caching/README.md) | Средно ниво | 30–45 мин |
| 05 | Разширени теми в MCP | Мултимодален ИИ, мащабиране, корпоративна употреба | [Прочетете още](./05-AdvancedTopics/README.md) | Напреднало ниво | Навигация |
| 5.1 | Интеграция с Azure | Интеграция на MCP с Azure | [Ръководство](./05-AdvancedTopics/mcp-integration/README.md) | Напреднало ниво | 60–120 мин |
| 5.2 | Мултимодалност | Работа с множество модалности | [Ръководство](./05-AdvancedTopics/mcp-multi-modality/README.md) | Напреднало ниво | 60–120 мин |
| 5.3 | Демонстрация на OAuth2 | Реализиране на удостоверяване с OAuth2 | [Ръководство](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Средно ниво | 60–120 мин |
| 5.4 | Изричен контекст | Използвайте аргументи, URI на ресурси и манипулатори, генерирани от сървъра; Legacy Roots е отхвърлен в MCP `2026-07-28` | [Ръководство](./05-AdvancedTopics/mcp-root-contexts/README.md) | Напреднало ниво | 60–120 мин |
| 5.5 | Маршрутизиране | Стратегии за маршрутизиране в MCP | [Ръководство](./05-AdvancedTopics/mcp-routing/README.md) | Напреднало ниво | 60–120 мин |
| 5.6 | Директно извикване на модел | Генериране директно с доставчик на модел, с ограничения на разходите и отделно съгласие; Legacy Sampling е отхвърлен в MCP `2026-07-28` | [Ръководство](./05-AdvancedTopics/mcp-sampling/README.md) | Напреднало ниво | 60–120 мин |
| 5.7 | Мащабиране | Мащабиране на реализации на MCP | [Ръководство](./05-AdvancedTopics/mcp-scaling/README.md) | Напреднало ниво | 60–120 мин |
| 5.8 | Сигурност | Разширени съображения за сигурността | [Ръководство](./05-AdvancedTopics/mcp-security/README.md) | Напреднало ниво | 60–120 мин |
| 5.9 | Търсене в уеб | Реализиране на възможности за търсене в уеб | [Ръководство](./05-AdvancedTopics/web-search-mcp/README.md) | Напреднало ниво | 60–120 мин |
| 5.10 | Поточно предаване в реално време | Създаване на функционалност за поточно предаване в реално време | [Ръководство](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Напреднало ниво | 60–120 мин |
| 5.11 | Търсене в реално време | Реализиране на търсене в реално време | [Ръководство](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Напреднало ниво | 60–120 мин |
| 5.12 | Удостоверяване с Entra ID | Удостоверяване с Microsoft Entra ID | [Ръководство](./05-AdvancedTopics/mcp-security-entra/README.md) | Средно ниво | 60–120 мин |
| 5.13 | Интеграция с Foundry | Интегриране с Microsoft Foundry | [Ръководство](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Напреднало ниво | 60–120 мин |
| 5.14 | Контекстно инженерство | Техники за ефективно контекстно инженерство | [Ръководство](./05-AdvancedTopics/mcp-contextengineering/README.md) | Напреднало ниво | 60–120 мин |
| 5.15 | Персонализиран транспорт за MCP | Реализации на персонализиран транспорт | [Ръководство](./05-AdvancedTopics/mcp-transport/README.md) | Напреднало ниво | 60–120 мин |
| 5.16 | Възможности на протокола | Известия за напредък, отмяна, шаблони за ресурси | [Ръководство](./05-AdvancedTopics/mcp-protocol-features/README.md) | Напреднало ниво | 60–120 мин |
| 5.17 | Състезателно разсъждение с множество агенти | Два агента защитават противоположни позиции с помощта на споделени MCP инструменти, а съдебен агент оценява резултата | [Ръководство](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Напреднало ниво | 60–120 мин |
| 5.18 | Хостван агент с Foundry Toolbox | **Незадължително – необходим е облак.** Хостван агент на Python или .NET, който използва Foundry toolbox, с проверка за одобрение от страна на извикващия, фиксиране на версията и търсене на инструменти; необходим е Azure (платени ресурси) | [Ръководство](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Напреднало ниво | 60–90 мин |
| 5.19 | Бета разширения | **Избираема тема.** Сравняване на Skills, Server Cards и Events по етап от жизнения цикъл; изпълнение на локална тестова фикстура за Events в режим на polling | [Ръководство](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Напреднало ниво | 45–60 мин |
| 5.20 | Разширение Tasks | Връщане на задача, а не обещание: включване, polling, предоставяне на входни данни, отмяна и продължаване след рестартиране (Бета разширение); Python, C# | [Ръководство](./05-AdvancedTopics/mcp-tasks/README.md) | Напреднало ниво | 60–75 мин |
| 5.21 | Правила на шлюза | Оторизирайте заявката, която шлюзът действително препраща: проверете маршрутизирането и `Mcp-Param-*` заглавките спрямо тялото, извършете оторизация чрез токена, повишете нивото на необходимите обхвати, разпространете контекста за проследяване на W3C и безопасно повторете неуспешните записи; Python, TypeScript; незадължителна политика на APIM | [Ръководство](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Напреднало ниво | 75–90 мин |
| 5.22 | Корпоративно удостоверяване (избираема тема) | Кой е издал този токен и за кого е предназначен? Сравнете делегирането от потребител и идентификационните данни на клиента (M2M) и обмена Enterprise-Managed Authorization ID-JAG по издател и аудитория, само с локални издатели; Python, TypeScript | [Ръководство](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Напреднало ниво | 60–90 мин |
| 06 | Принос към общността | Как да допринесете за екосистемата на MCP | [Ръководство](./06-CommunityContributions/README.md) | Средно ниво | 20–40 мин |
| 6.1 | Откриването не означава доверие | Проверете запис в регистър, фиксирайте дефинициите на инструментите и отделете откриването от разрешенията | [Ръководство](./06-CommunityContributions/discover-vs-trust/README.md) | Средно ниво | 45–60 мин |
| 07 | Прозрения от ранното възприемане | Истории от реални реализации | [Ръководство](./07-LessonsfromEarlyAdoption/README.md) | Средно ниво | 20–40 мин |
| 7.1 | MCP сървъри на Microsoft | Разгледайте примери за MCP сървъри на Microsoft | [Ръководство](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Средно ниво | 20–40 мин |
| 08 | Най-добри практики за MCP | Производителност, толерантност към откази, устойчивост | [Ръководство](./08-BestPractices/README.md) | Средно ниво | 20–40 мин |
| 8.1 | Странични компоненти за надеждност | Разгледайте модели за надеждност | [Ръководство](./08-BestPractices/reliability-sidecars/README.md) | Средно ниво | 60–120 мин |
| 8.2 | Проектиране на инструменти | Проектирайте инструменти, които моделът може да избере, а клиентът — да ползва с доверие: структурирани резултати, ограничения на схемата, фиксирани дефиниции | [Ръководство](./08-BestPractices/tool-design/README.md) | Средно ниво | 60–90 мин |
| 09 | Казуси за MCP | Примери за практическа реализация | [Ръководство](./09-CaseStudy/README.md) | Средно ниво | 20–40 мин |
| 9.1 | Казус за MCP в документацията | Разгледайте сценарий със сървър за документация | [Ръководство](./09-CaseStudy/docs-mcp/README.md) | Средно ниво | 45–90 мин |
| 10 | Практически семинар | Създаване на MCP сървър с Microsoft Foundry Toolkit | [Семинар](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Средно ниво | Навигация |
| 10.1 | Модели и агенти | Разгледайте модели и агенти | [Практическо занятие 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Средно ниво | 45–90 мин |
| 10.2 | Браузърен агент | Свързване на браузърен агент | [Практическо занятие 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Средно ниво | 45–90 мин |
| 10.3 | Метеорологичен сървър | Създаване на метеорологичен сървър | [Практическо занятие 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Средно ниво | 45–90 мин |
| 10.4 | Работен процес за разработка | Автоматизиране на работен процес с Git и редактор | [Практическо занятие 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Средно ниво | 45–90 мин |
| 11 | Интеграция на MCP сървър с база данни | Изчерпателен практически учебен план от 13 занятия за интеграция с PostgreSQL | [Практически занятия](./11-MCPServerHandsOnLabs/README.md) | Напреднало ниво | Навигация |
| 11.1 | Въведение | Общ преглед на MCP с интеграция на база данни и случай на употреба за ритейл анализи | [Практическо занятие 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.2 | Основна архитектура | Разбиране на архитектурата на MCP сървър, слоевете на базата данни и моделите за сигурност | [Практическо занятие 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.3 | Сигурност и многонаемателност | Сигурност на ниво редове, удостоверяване и достъп до данни от множество клиенти | [Практическо занятие 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.4 | Настройка на средата | Настройване на среда за разработка, Docker и ресурси на Azure | [Практическо занятие 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.5 | Проектиране на база данни | Настройка на PostgreSQL, проектиране на схема за ритейл и примерни данни | [Практическо занятие 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.6 | Реализация на MCP сървър | Изграждане на сървър с интеграция на база данни | [Практическо занятие 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.7 | Разработка на инструменти | Създаване на инструменти за заявки към бази данни и интроспекция на схемата | [Практическо занятие 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.8 | Семантично търсене | Реализиране на векторни вграждания с Azure OpenAI и pgvector | [Практическо занятие 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.9 | Тестване и отстраняване на грешки | Стратегии за тестване, инструменти за отстраняване на грешки и подходи за валидиране | [Практическо занятие 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.10 | Интеграция с VS Code | Конфигуриране на интеграцията на MCP с VS Code и използването на AI Chat | [Практическо занятие 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.11 | Стратегии за разгръщане | Разгръщане с Docker, Azure Container Apps и съображения за мащабиране | [Практическо занятие 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.11a | Две реални реплики | **Избираема тема.** Изпълнете едно и също извикване в два процеса на реплики със споделено хранилище, рестартирайте единия, повторете безопасно и свържете проследяванията; незадължителен шаблон за Azure с ограничен бюджет | [Ръководство](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Напреднало ниво | 45–60 мин |
| 11.12 | Наблюдение | Application Insights, регистриране, наблюдение на производителността | [Практическо занятие 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 11.13 | Най-добри практики | Оптимизация на производителността, укрепване на сигурността и съвети за продукционна среда | [Практическо занятие 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Напреднало ниво | 45–90 мин за всяко |
| 12 | Инструменти | Свързване на MCP сървъри с хост приложения | [Ръководство](./12-tooling/README.md) | Средно ниво | 20–40 мин |
| 12.1 | Приложение Copilot | Използване на MCP сървъри в приложението Copilot | [Ръководство](./12-tooling/01-copilot-app/README.md) | Средно ниво | 45–90 мин |

## Примерни кодови проекти

Изберете пример с калкулатор, с който да започнете, след което разгледайте практическите реализации.

### Основни примери за MCP калкулатор

| Език | Описание | Връзка |
|----------|-------------|------|
| C# | Пример за MCP сървър | [Преглед на кода](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP калкулатор | [Преглед на кода](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Демо на MCP | [Преглед на кода](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP сървър | [Преглед на кода](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Пример за MCP | [Преглед на кода](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Пример за MCP | [Преглед на кода](./03-GettingStarted/samples/rust/README.md) |

### Разширени реализации на MCP

| Език | Описание | Връзка |
|----------|-------------|------|
| C# | Разширен пример | [Преглед на кода](./04-PracticalImplementation/samples/csharp/README.md) |
| Java със Spring | Пример за контейнерно приложение | [Преглед на кода](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Разширен пример | [Преглед на кода](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Сложна реализация | [Преглед на кода](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Пример за контейнер | [Преглед на кода](./04-PracticalImplementation/samples/typescript/README.md) |

## Основни сведения

MCP е протокол: общ набор от правила за обмен на информация. MCP **хост** е приложение, което управлява взаимодействията с модел и създава MCP **клиент** за всеки MCP **сървър** с който се свързва. Всеки клиент комуникира точно с един сървър. Сървърите предоставят възможности като инструменти, ресурси и подкани. Самият модел не е MCP клиентът.

## Помощ и ресурси

- Използвайте [ръководството за обучение](./study_guide.md) за визуална карта и препоръчани учебни пътеки, [речника](./00-Introduction/glossary.md) за непознати термини и [регистъра на промените](./changelog.md) за актуализациите на учебната програма.
- Присъединете се към [Discord сървъра на Microsoft Foundry](https://discord.gg/nTYy5BXMWG) за да обсъждате MCP или посетете [форума за разработчици на Microsoft Foundry](https://aka.ms/foundry/forum) за обратна връзка за продукта и съобщаване на грешки.
- Разгледайте [документацията за MCP](https://modelcontextprotocol.io/) и [общността на MCP](https://modelcontextprotocol.io/community/communication).

### Поддръжка на множество езици

#### Преводи, поддържани с помощта на [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабски](../ar/README.md) | [Бенгалски](../bn/README.md) | [Български](./README.md) | [Бирмански (Мианмар)](../my/README.md) | [Китайски (Опростен)](../zh-CN/README.md) | [Китайски (Традиционен, Хонконг)](../zh-HK/README.md) | [Китайски (Традиционен, Макао)](../zh-MO/README.md) | [Китайски (Традиционен, Тайван)](../zh-TW/README.md) | [Хърватски](../hr/README.md) | [Чешки](../cs/README.md) | [Датски](../da/README.md) | [Нидерландски](../nl/README.md) | [Естонски](../et/README.md) | [Фински](../fi/README.md) | [Френски](../fr/README.md) | [Немски](../de/README.md) | [Гръцки](../el/README.md) | [Иврит](../he/README.md) | [Хинди](../hi/README.md) | [Унгарски](../hu/README.md) | [Индонезийски](../id/README.md) | [Италиански](../it/README.md) | [Японски](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерски](../km/README.md) | [Корейски](../ko/README.md) | [Литовски](../lt/README.md) | [Малайски](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхи](../mr/README.md) | [Непалски](../ne/README.md) | [Нигерийски пиджин](../pcm/README.md) | [Норвежки](../no/README.md) | [Персийски (Фарси)](../fa/README.md) | [Полски](../pl/README.md) | [Португалски (Бразилия)](../pt-BR/README.md) | [Португалски (Португалия)](../pt-PT/README.md) | [Панджабски (Гурмукхи)](../pa/README.md) | [Румънски](../ro/README.md) | [Руски](../ru/README.md) | [Сръбски (Кирилица)](../sr/README.md) | [Словашки](../sk/README.md) | [Словенски](../sl/README.md) | [Испански](../es/README.md) | [Суахили](../sw/README.md) | [Шведски](../sv/README.md) | [Тагалог (Филипински)](../tl/README.md) | [Тамилски](../ta/README.md) | [Телугу](../te/README.md) | [Тайски](../th/README.md) | [Турски](../tr/README.md) | [Украински](../uk/README.md) | [Урду](../ur/README.md) | [Виетнамски](../vi/README.md)

> **Предпочитате да клонирате локално?**
>
> Това хранилище включва преводи на над 50 езика, което значително увеличава размера на изтеглянето. За да клонирате без преводите, използвайте частично извличане (sparse checkout):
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
> Това ви предоставя всичко необходимо, за да завършите курса, като изтеглянето е значително по-бързо.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Принос към учебната общност

Тази учебна програма става по-добра благодарение на приноса на учащи като вас! Независимо дали поправяте печатна грешка, предлагате по-ясно обяснение или добавяте нов пример, вашият принос помага на други начинаещи да успеят.

Благодарим на Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) за приноса с примерен код.

Процесът на принос е създаден така, че да бъде приветлив и подкрепящ. За повечето приноси е необходимо Споразумение за лицензиране на приносител (CLA), но автоматизираните инструменти ще ви преведат лесно през процеса.

## 📜 Обучение с отворен код

Цялата тази учебна програма е достъпна под лиценза MIT [ЛИЦЕНЗ](../../LICENSE), което означава, че можете свободно да я използвате, променяте и споделяте. Това подкрепя нашата мисия да направим знанията за MCP достъпни за разработчиците навсякъде.
## 🤝 Насоки за принос

Този проект приветства приноси и предложения. За повечето приноси е необходимо да се съгласите с
Споразумение за лицензиране на приносител (CLA) декларирайки, че имате правото и действително ни предоставяте
правата за използване на вашия принос. За подробности посетете <https://cla.opensource.microsoft.com>.

Когато изпратите заявка за изтегляне, ботът за CLA автоматично ще определи дали трябва да предоставите
CLA и ще маркира заявката за изтегляне по подходящ начин (например с проверка на състоянието или коментар). Просто следвайте инструкциите
предоставени от бота. Трябва да направите това само веднъж за всички хранилища, които използват нашето CLA.

Този проект е приел [Кодекса за поведение за отворен код на Microsoft](https://opensource.microsoft.com/codeofconduct/).
За повече информация вижте [често задаваните въпроси за Кодекса за поведение](https://opensource.microsoft.com/codeofconduct/faq/) или
се свържете с [opencode@microsoft.com](mailto:opencode@microsoft.com) при допълнителни въпроси или коментари.

---

*Готови ли сте да започнете своето пътешествие с MCP? Започнете с [Модул 00 – Въведение в MCP](./00-Introduction/README.md) и направете първите си стъпки в света на разработката с Model Context Protocol!*



## 🎒 Други курсове
Нашият екип създава и други курсове! Разгледайте:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j за начинаещи](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js за начинаещи](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain за начинаещи](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Агенти
[![AZD за начинаещи](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI за начинаещи](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP за начинаещи](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI агенти за начинаещи](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Поредица за генеративен AI
[![Генеративен AI за начинаещи](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Генеративен AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Генеративен AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Генеративен AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Основно обучение
[![Машинно обучение за начинаещи](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Наука за данните за начинаещи](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI за начинаещи](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Киберсигурност за начинаещи](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Уеб разработка за начинаещи](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Интернет на нещата за начинаещи](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Разработка на XR за начинаещи](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Поредица за Copilot
[![Copilot за програмиране с помощта на AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot за C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Приключение с Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->