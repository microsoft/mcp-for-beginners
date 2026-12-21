# Протокол за контекст на модел (MCP) за начинаещи

![MCP за начинаещи](../../translated_images/bg/mcp-beginners.2ce2b317996369ff.webp) 

[![Сътрудници в GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Проблеми в GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Заявки за изтегляне в GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Приемаме заявки за изтегляне](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Топ класация на MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Наблюдатели в GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Разклонения в GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Звезди в GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord на Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Тази учебна програма с отворен код представя основите на протокола за контекст на модел (MCP) чрез практически примери на различни езици в .NET (C#), Java, TypeScript, JavaScript, Rust и Python. Предназначена е за разработчици и се фокусира върху практични техники за изграждане на модулни, мащабируеми и сигурни работни потоци с ИИ — от първия сървър, базиран на заявки, до откриване, оторизация, тестване, внедряване, маршрутизиране и мащабиране.

## Какво ще научите

- Да обяснявате хостовете, клиентите и сървърите на MCP и техните възможности.
- Да обяснявате как работи моделът на MCP без състояние, базиран на заявки: не е необходимо да настройвате сесия, сървърите се описват чрез `server/discover`, а всяка заявка носи собствени метаданни.
- Да изграждате и тествате MCP сървър и да свързвате клиент.
- Да прилагате практики за сигурност в приложенията на MCP.
- Да използвате MCP в практически проекти и да изследвате усъвършенствани модели.

## Бърз старт

Необходими са ви основни познания по програмиране, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)и [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), който включва npm.

1. Клонирайте хранилището и го отворете във VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   За да изтеглите съдържанието без преводите, следвайте инструкциите за sparse-checkout в [Поддръжка на няколко езика](#multi-language-support).
2. Инсталирайте и изградете [примера за първи сървър на TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Стартирайте `npm run inspector` както е описано в примера. Използвайте коригираната версия 2.18.0 на Inspector, изберете съвременния протокол, свържете се и извикайте `add` с `1` и `2`; резултатът трябва да бъде `3`. В [ръководството за Inspector](./03-GettingStarted/13-mcp-inspector/README.md) са обяснени инструментът и препоръката за сигурност 2.17.0.

   Ако пакетът на Inspector не е наличен във вашия регистър, следвайте [инструкциите за изграждане от изходния код](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), след което изпълнете тази команда от директорията на примера, като замените `<inspector-cli-path>` с пътя до изградения CLI:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Продължете с [урока за първи сървър](./03-GettingStarted/01-first-server/README.md) и [учебното пътешествие](#your-learning-journey). За да използвате друг език, изберете [пример с калкулатор](#basic-mcp-calculator-samples), например [калкулатора на Python](./03-GettingStarted/samples/python/README.md).

## Версия на MCP

Тази учебна програма е предназначена за [спецификацията на MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). В MCP се използват версии на протокола, обозначени с дата; вижте [версиониране на спецификацията](https://modelcontextprotocol.io/specification/versioning) и [Какво е променено в MCP](./01-CoreConcepts/mcp-2026-07-28.md) за подробности.

Версията `2026-07-28` премахва `initialize` обмяната на съобщения при установяване на връзка и `Mcp-Session-Id` сесията на протокола. Не е необходимо да отваряте сесия, преди да извикате инструмент: всяка заявка включва версията на протокола и възможностите на клиента, а клиентът може първо да извика `server/discover` за да разбере какво поддържа сървърът. Приложенията все още могат да пазят собственото си състояние; MCP просто не изисква то да се пренася от протокола. Уроците, които умишлено запазват по-старото поведение, го обозначават като наследено.

## Текущ статус

Към 4 декември 2026 г. уроците и примерите от първа страна в модули 00–12 са предназначени за MCP `2026-07-28`. Външните сървъри, хостове и доставчици, споменати в уроците, може да поддържат други ревизии.

- **Автоматизирани проверки:** Работният поток за [проверка на примерите](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([премина дефиницията](../../.github/workflows/samples-ci.yml)) на 60 задачи `main` в комит `7977ad14`; една условна задача беше пропусната. Той включва Rust, Java, JavaScript и TypeScript, .NET и Python. Някои задачи са споделени тестови набори, които обхващат няколко примера. Последващите промени се проверяват в съответните заявки за изтегляне.
- **Какво не доказват проверките:** Те изпълняват компилации и тестове офлайн. Не изпълняват всеки фрагмент от кода в уроците и не проверяват работата с активни модели или облачни доставчици, потоци за влизане или графични инструменти. За стъпките, за които са нужни ваши собствени акаунти или ресурси, вижте предварителните условия за всеки урок.
- **Подробности и история:** В [дневника на промените](./changelog.md) са изброени промените в учебната програма по дата. В [доклада за коригиране](./REMEDIATION_REPORT.md) са записани обхватът на проверката и оставащите пропуски, а [одитният доклад](./AUDIT_REPORT.md) представлява историческата базова версия от 2 декември.
- **Преводи:** Само файловете на английски се актуализират ръчно. Преведените копия се генерират автоматично и може да изостават спрямо последните промени в английската версия.

## Вашето учебно пътешествие

Следвайте тези етапи подред или използвайте таблицата на учебната програма, за да изберете тема.

1. **Запознайте се:** Започнете с [въведението](./00-Introduction/README.md) и [основните понятия](./01-CoreConcepts/README.md).
2. **Изградете:** Създайте [първи сървър](./03-GettingStarted/01-first-server/README.md), [клиент](./03-GettingStarted/02-client/README.md)и [клиент с LLM](./03-GettingStarted/03-llm-client/README.md). След това разгледайте [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)и [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). По желание изпробвайте [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) и други [MCP хостове](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Защитете:** Изучете [сигурността](./02-Security/README.md), [опростеното удостоверяване](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)и [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Приложете:** Разгледайте [тестването](./03-GettingStarted/08-testing/README.md), [внедряването](./03-GettingStarted/09-deployment/README.md), [практическата реализация](./04-PracticalImplementation/README.md), [най-добрите практики](./08-BestPractices/README.md)и [казусите](./09-CaseStudy/README.md).
5. **Продължете по-нататък:** Изберете измежду останалите [усъвършенствани теми](./05-AdvancedTopics/README.md), [приноса на общността](./06-CommunityContributions/README.md), [уроците за ранно внедряване](./07-LessonsfromEarlyAdoption/README.md), [практическия семинар](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [лабораторните упражнения с бази данни](./11-MCPServerHandsOnLabs/README.md)и [инструментите](./12-tooling/README.md). По желание разгледайте [разширеното използване на сървъри](./03-GettingStarted/10-advanced/README.md), [извличането на информация MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)и [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Пълна учебна програма

Посочените времена са приблизителни оценки за планиране, а не измерени продължителности. Те не включват настройката, изтеглянията и осигуряването на облачни ресурси. Индексите служат за навигация, а не са допълнителни уроци с времетраене. **Начинаещо ниво** предполага липса на опит с MCP; **средно ниво** предполага, че можете да изградите локален инструмент; **напреднало ниво** предполага, че можете да защитите и тествате такъв инструмент. За всеки урок има отделни предварителни изисквания.

| Модул | Тема | Описание | Връзка | Ниво | Приблизително време |
|--------|-------|-------------|------|-------|----------------|
| 00 | Въведение в MCP | Общ преглед на протокола за контекст на модел и значението му за ИИ конвейерите | [Прочетете още](./00-Introduction/README.md) | Начинаещо | 20–40 мин |
| 0.1 | Речник на MCP | Определения на разбираем език за хостове, клиенти, сървъри, откриване, оторизация и други основни термини | [Речник](./00-Introduction/glossary.md) | Начинаещо | Справка |
| 01 | Обяснение на основните понятия | Задълбочен преглед на основните понятия в MCP | [Прочетете още](./01-CoreConcepts/README.md) | Начинаещо | 20–40 мин |
| 1.1 | Какво е променено в MCP (2026-07-28) | Протокол без състояние, рамка за разширения и отпаднали възможности в текущата спецификация | [Ръководство](./01-CoreConcepts/mcp-2026-07-28.md) | Начинаещо | 20–40 мин |
| 02 | Сигурност в MCP | Заплахи за сигурността и най-добри практики; контролният списък за предприятия е незадължителен | [Прочетете още](./02-Security/README.md) | Начинаещо | 20–40 мин |
| 2.1 | Оторизация чрез CIMD и DCR | Сравнете предпочитаната регистрация чрез CIMD с оттегления резервен вариант DCR, като използвате защитен MCP сървър | [Пример](./02-Security/samples/cimd-dcr-auth/README.md) | Напреднало | 60–120 мин |
| 03 | Първи стъпки с MCP | Настройка на средата, основни сървъри/клиенти, интеграция | [Прочетете още](./03-GettingStarted/README.md) | Начинаещо | Навигация |
| 3.1 | Първи сървър | Създайте първия си MCP сървър | [Ръководство](./03-GettingStarted/01-first-server/README.md) | Начинаещо | 45–90 мин |
| 3.2 | Първи клиент | Разработете основен MCP клиент | [Ръководство](./03-GettingStarted/02-client/README.md) | Начинаещо | 45–90 мин |
| 3.3 | Клиент с LLM | Интегрирайте големи езикови модели | [Ръководство](./03-GettingStarted/03-llm-client/README.md) | Начинаещо | 45–90 мин |
| 3.4 | Интеграция с VS Code | Използвайте MCP сървъри във VS Code | [Ръководство](./03-GettingStarted/04-vscode/README.md) | Начинаещо | 45–90 мин |
| 3.5 | Сървър stdio | Създавайте сървъри чрез транспорт stdio | [Ръководство](./03-GettingStarted/05-stdio-server/README.md) | Начинаещо | 45–90 мин |
| 3.6 | HTTP стрийминг | Реализирайте HTTP стрийминг в MCP | [Ръководство](./03-GettingStarted/06-http-streaming/README.md) | Начинаещо | 45–90 мин |
| 3.7 | Microsoft Foundry Toolkit | Използвайте Microsoft Foundry Toolkit с MCP | [Ръководство](./03-GettingStarted/07-aitk/README.md) | Начинаещо | 45–90 мин |
| 3.8 | Тестване | Тествайте реализацията на своя MCP сървър | [Ръководство](./03-GettingStarted/08-testing/README.md) | Средно | 45–90 мин |
| 3.9 | Внедряване | Внедрете MCP сървъри в продукционна среда | [Ръководство](./03-GettingStarted/09-deployment/README.md) | Средно | 60–120 мин |
| 3.10 | Разширено използване на сървъри | Използвайте усъвършенствани сървъри за разширени функционалности и подобрена архитектура | [Ръководство](./03-GettingStarted/10-advanced/README.md) | Напреднало | 60–120 мин |
| 3.11 | Опростено удостоверяване | Глава, която ви запознава с удостоверяването от самото начало и с RBAC | [Ръководство](./03-GettingStarted/11-simple-auth/README.md) | Средно | 60–120 мин |
| 3.12 | MCP хостове | Конфигурирайте Claude Desktop, Cursor, Cline и други MCP хостове | [Ръководство](./03-GettingStarted/12-mcp-hosts/README.md) | Начинаещо | 45–90 мин |
| 3.13 | MCP Inspector | Отстранявайте грешки и тествайте MCP сървъри с инструмента Inspector | [Ръководство](./03-GettingStarted/13-mcp-inspector/README.md) | Начинаещо | 30–45 мин |
| 3.14 | Попитайте потребител или модел (преместено) | Запазено за стари отметки: попитайте потребител в 3.18, попитайте модел в 5.6 или 3.3 | [Какво да разгледате сега](./03-GettingStarted/14-sampling/README.md) | Справка | 5 мин |
| 3.15 | MCP Apps | Създавайте MCP Apps | [Ръководство](./03-GettingStarted/15-mcp-apps/README.md) | Напреднало | 60–120 мин |
| 3.16 | Какво представлява Foundry Toolbox? | **Незадължително – изисква облачни ресурси.** Избройте инструментите в Microsoft Foundry toolbox с MCP Inspector и Python; изисква Azure (платени ресурси) | [Ръководство](./03-GettingStarted/16-foundry-toolbox/README.md) | Средно | 30–45 мин |
| 3.17 | Заявки без състояние и изрични манипулатори | Откриване, метаданни, кошници, обвързани с извикващия, и две реплики зад маршрутизиране по кръговата схема; Python, TypeScript, C#, както и реализации на основния обмен за Java и Rust | [Ръководство](./03-GettingStarted/17-stateless-core/README.md) | Средно ниво | 45–60 мин |
| 3.18 | Потребителски вход с множество обменяния | Elicitation, изрично съгласие, защитено състояние за продължаване и безопасни повторни опити; URL режимът задава въпроси в браузъра, без да разкрива идентификационни данни; Python, TypeScript, C#, както и клиент за паритет на URL режима за Java | [Ръководство](./03-GettingStarted/18-multi-round-trip/README.md) | Средно ниво | 45–60 мин |
| 3.19 | Абонаменти и събития при промяна | Следете за промени, потвърждавайте получаването, филтрирайте, подновявайте слушането след прекъснат поток и премахвайте дублирането на повторни опити с ключ за операция; Python | [Ръководство](./03-GettingStarted/19-subscriptions/README.md) | Средно ниво | 30–45 мин |
| 3.20 | Мигриране на peer от ноември | Проверете старите и новите peer-и, преминавайте към резервен вариант само когато е позволено и никога при грешка при оторизация, и докажете коя версия е изпълнена чрез проследяване на обмена по мрежата; лабораторно упражнение на Python с карти за миграция за Python, TypeScript, C#, Java и Rust | [Ръководство](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Напреднало ниво | 60–75 мин |
| 04 | Практическа реализация | SDK, отстраняване на грешки, тестване, шаблони за подкани за многократна употреба | [Научете повече](./04-PracticalImplementation/README.md) | Средно ниво | 60–120 мин |
| 4.1 | Разбиване на страници | Работа с големи набори от резултати чрез разбиване на страници с курсори | [Ръководство](./04-PracticalImplementation/pagination/README.md) | Средно ниво | 45–90 мин |
| 4.2 | Кеширане | Кеширайте каталог, без да споделяте данните на клиента: `ttlMs`, `cacheScope`, частни кешове за всеки контекст на оторизация и обезсилване при промяна | [Ръководство](./04-PracticalImplementation/caching/README.md) | Средно ниво | 30–45 мин |
| 05 | Разширени теми в MCP | Мултимодален ИИ, мащабиране, корпоративна употреба | [Научете повече](./05-AdvancedTopics/README.md) | Напреднало ниво | Навигация |
| 5.1 | Интеграция с Azure | Интеграция на MCP с Azure | [Ръководство](./05-AdvancedTopics/mcp-integration/README.md) | Напреднало ниво | 60–120 мин |
| 5.2 | Мултимодалност | Работа с множество модалности | [Ръководство](./05-AdvancedTopics/mcp-multi-modality/README.md) | Напреднало ниво | 60–120 мин |
| 5.3 | Демонстрация на OAuth2 | Реализиране на удостоверяване с OAuth2 | [Ръководство](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Средно ниво | 60–120 мин |
| 5.4 | Изричен контекст | Използвайте аргументи, URI адреси на ресурси и манипулатори, издадени от сървъра; наследените Roots са отхвърлени в MCP `2026-07-28` | [Ръководство](./05-AdvancedTopics/mcp-root-contexts/README.md) | Напреднало ниво | 60–120 мин |
| 5.5 | Маршрутизиране | Стратегии за маршрутизиране в MCP | [Ръководство](./05-AdvancedTopics/mcp-routing/README.md) | Напреднало ниво | 60–120 мин |
| 5.6 | Извикайте модел директно | Генерирайте съдържание директно чрез доставчик на модел, с ограничения на разходите и отделно съгласие; наследеното Sampling е отхвърлено в MCP `2026-07-28` | [Ръководство](./05-AdvancedTopics/mcp-sampling/README.md) | Напреднало ниво | 60–120 мин |
| 5.7 | Мащабиране | Мащабирайте реализации на MCP | [Ръководство](./05-AdvancedTopics/mcp-scaling/README.md) | Напреднало ниво | 60–120 мин |
| 5.8 | Сигурност | Разширени съображения за сигурността | [Ръководство](./05-AdvancedTopics/mcp-security/README.md) | Напреднало ниво | 60–120 мин |
| 5.9 | Търсене в уеб | Реализиране на възможности за търсене в уеб | [Ръководство](./05-AdvancedTopics/web-search-mcp/README.md) | Напреднало ниво | 60–120 мин |
| 5.10 | Поточно предаване в реално време | Изграждане на функционалност за поточно предаване в реално време | [Ръководство](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Напреднало ниво | 60–120 мин |
| 5.11 | Търсене в реално време | Реализиране на търсене в реално време | [Ръководство](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Напреднало ниво | 60–120 мин |
| 5.12 | Удостоверяване с Entra ID | Удостоверяване с Microsoft Entra ID | [Ръководство](./05-AdvancedTopics/mcp-security-entra/README.md) | Средно ниво | 60–120 мин |
| 5.13 | Интеграция с Foundry | Интегриране с Microsoft Foundry | [Ръководство](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Напреднало ниво | 60–120 мин |
| 5.14 | Инженеринг на контекста | Техники за ефективен инженеринг на контекста | [Ръководство](./05-AdvancedTopics/mcp-contextengineering/README.md) | Напреднало ниво | 60–120 мин |
| 5.15 | Потребителски транспорт за MCP | Реализации на потребителски транспорт | [Ръководство](./05-AdvancedTopics/mcp-transport/README.md) | Напреднало ниво | 60–120 мин |
| 5.16 | Възможности на протокола | Известия за напредъка, отмяна, шаблони на ресурси | [Ръководство](./05-AdvancedTopics/mcp-protocol-features/README.md) | Напреднало ниво | 60–120 мин |
| 5.17 | Състезателно разсъждение с множество агенти | Два агента спорят в защита на противоположни гледни точки с помощта на споделени MCP инструменти, а оценката се извършва от агент съдия | [Ръководство](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Напреднало ниво | 60–120 мин |
| 5.18 | Хостван агент с Foundry Toolbox | **Незадължително – изисква облак.** Хостван агент на Python или .NET, който използва Foundry toolbox, с проверка за одобрение от страна на извикващия, фиксиране на версиите и търсене на инструменти; изисква Azure (платени ресурси) | [Ръководство](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Напреднало ниво | 60–90 мин |
| 5.19 | Бета разширения | **Избираем модул.** Сравнете Skills, Server Cards и Events по етап от жизнения цикъл; изпълнете локална фикстура на Events в режим на периодична проверка | [Ръководство](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Напреднало ниво | 45–60 мин |
| 5.20 | Разширение Tasks | Върнете задача, а не обещание: изберете участие, проверявайте състоянието, предоставяйте входни данни, отменяйте и продължавайте след рестартиране (Бета разширение); Python, C# | [Ръководство](./05-AdvancedTopics/mcp-tasks/README.md) | Напреднало ниво | 60–75 мин |
| 5.21 | Правила на шлюза | Оторизирайте заявката, която шлюзът действително препраща: проверявайте маршрутизирането и `Mcp-Param-*` заглавките спрямо тялото, извършвайте оторизация чрез токена, повишавайте нивото на обхватите, разпространявайте контекста за проследяване W3C и повтаряйте безопасно изгубените операции за запис; Python, TypeScript; незадължителни правила за APIM | [Ръководство](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Напреднало ниво | 75–90 мин |
| 5.22 | Корпоративно удостоверяване (избираем модул) | Кой е издал този токен и за кого е предназначен? Сравнете делегиране от потребител, идентификационни данни на клиент (M2M) и обмена Enterprise-Managed Authorization ID-JAG по издател и аудитория, като използвате само локални издатели; Python, TypeScript | [Ръководство](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Напреднало ниво | 60–90 мин |
| 06 | Принос от общността | Как да допринесете за екосистемата на MCP | [Ръководство](./06-CommunityContributions/README.md) | Средно ниво | 20–40 мин |
| 6.1 | Откриването не означава доверие | Проверете запис в регистър, фиксирайте дефинициите на инструментите и отделете откриването от разрешенията | [Ръководство](./06-CommunityContributions/discover-vs-trust/README.md) | Средно ниво | 45–60 мин |
| 07 | Изводи от ранното приемане | Истории от реални реализации | [Ръководство](./07-LessonsfromEarlyAdoption/README.md) | Средно ниво | 20–40 мин |
| 7.1 | MCP сървъри на Microsoft | Разгледайте примери за MCP сървъри на Microsoft | [Ръководство](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Средно ниво | 20–40 мин |
| 08 | Най-добри практики за MCP | Производителност, толерантност към грешки, устойчивост | [Ръководство](./08-BestPractices/README.md) | Средно ниво | 20–40 мин |
| 8.1 | Странични компоненти за надеждност | Разгледайте шаблони за надеждност | [Ръководство](./08-BestPractices/reliability-sidecars/README.md) | Средно ниво | 60–120 мин |
| 8.2 | Проектиране на инструменти | Проектирайте инструменти, които моделът може да избира, а клиентът — да използва с доверие: структурирани резултати, ограничения на схемата, фиксирани дефиниции | [Ръководство](./08-BestPractices/tool-design/README.md) | Средно ниво | 60–90 мин |
| 09 | Примери от практиката за MCP | Примери за практическа реализация | [Ръководство](./09-CaseStudy/README.md) | Средно ниво | 20–40 мин |
| 9.1 | Пример от практиката за MCP в документацията | Разгледайте сценарий със сървър за документация | [Ръководство](./09-CaseStudy/docs-mcp/README.md) | Средно ниво | 45–90 мин |
| 10 | Практически семинар | Изграждане на MCP сървър с Microsoft Foundry Toolkit | [Семинар](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Средно ниво | Навигация |
| 10.1 | Модели и агенти | Разгледайте модели и агенти | [Лабораторно упражнение 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Средно ниво | 45–90 мин |
| 10.2 | Агент за браузър | Свържете агент за браузър | [Лабораторно упражнение 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Средно ниво | 45–90 мин |
| 10.3 | Сървър за времето | Изградете сървър за времето | [Лабораторно упражнение 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Средно ниво | 45–90 мин |
| 10.4 | Работен процес за разработка | Автоматизирайте работен процес с Git и редактор | [Лабораторно упражнение 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Средно ниво | 45–90 мин |
| 11 | Интеграция на MCP сървър с база данни | Цялостна практическа програма с 13 лабораторни упражнения за интеграция с PostgreSQL | [Лабораторни упражнения](./11-MCPServerHandsOnLabs/README.md) | Напреднало ниво | Навигация |
| 11.1 | Въведение | Общ преглед на MCP с интеграция с база данни и сценарий за анализ на търговията на дребно | [Лабораторно упражнение 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.2 | Основна архитектура | Разбиране на архитектурата на MCP сървъра, слоевете на базата данни и шаблоните за сигурност | [Лабораторно упражнение 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.3 | Сигурност и множество клиенти | Сигурност на ниво ред, удостоверяване и достъп до данни за множество клиенти | [Лабораторно упражнение 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.4 | Настройка на средата | Настройка на средата за разработка, Docker и Azure ресурси | [Лабораторно упражнение 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.5 | Проектиране на база данни | Настройка на PostgreSQL, проектиране на схема за търговия на дребно и примерни данни | [Лабораторно упражнение 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.6 | Реализация на MCP сървър | Изграждане на сървър с интеграция с база данни | [Лабораторно упражнение 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.7 | Разработка на инструменти | Създаване на инструменти за заявки към базата данни и интроспекция на схемата | [Лабораторно упражнение 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.8 | Семантично търсене | Реализиране на векторни вграждания с Azure OpenAI и pgvector | [Лабораторно упражнение 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.9 | Тестване и отстраняване на грешки | Стратегии за тестване, инструменти за отстраняване на грешки и подходи за валидиране | [Лабораторно упражнение 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.10 | Интеграция с VS Code | Конфигуриране на интеграцията с MCP във VS Code и използването на AI Chat | [Лабораторно упражнение 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.11 | Стратегии за разгръщане | Разгръщане с Docker, Azure Container Apps и съображения за мащабиране | [Лабораторно упражнение 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.11a | Две реални реплики | **Избираем модул.** Изпълнете едно и също извикване в два процеса на реплики със споделено хранилище, рестартирайте единия, повторете безопасно и свържете проследяванията; незадължителен шаблон за Azure с ограничен бюджет | [Ръководство](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Напреднало ниво | 45–60 мин |
| 11.12 | Наблюдение | Application Insights, регистриране, наблюдение на производителността | [Лабораторно упражнение 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Напреднало ниво | 45–90 мин всяко |
| 11.13 | Най-добри практики | Оптимизация на производителността, укрепване на сигурността и съвети за продукционна среда | [Лабораторно упражнение 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Напреднало ниво | 45–90 мин всяко |
| 12 | Инструменти | Свързване на MCP сървъри с хост приложения | [Ръководство](./12-tooling/README.md) | Средно ниво | 20–40 мин |
| 12.1 | Приложение Copilot | Използвайте MCP сървъри в приложението Copilot | [Ръководство](./12-tooling/01-copilot-app/README.md) | Средно ниво | 45–90 мин |

## Примерни проекти с код

Изберете пример с калкулатор, за да започнете, а след това разгледайте практическите реализации.

### Основни примери за MCP калкулатор

| Език | Описание | Връзка |
|----------|-------------|------|
| C# | Пример за MCP сървър | [Преглед на кода](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP калкулатор | [Преглед на кода](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Демонстрация на MCP | [Преглед на кода](./03-GettingStarted/samples/javascript/README.md) |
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
| TypeScript | Пример с контейнер | [Преглед на кода](./04-PracticalImplementation/samples/typescript/README.md) |

## Необходими основни знания

MCP е протокол: общ набор от правила за обмен на информация. Един MCP **хост** е приложение, което управлява взаимодействията с модел и създава MCP **клиент** за всеки MCP **сървър** , към който се свързва. Всеки клиент комуникира точно с един сървър. Сървърите предоставят възможности като инструменти, ресурси и подкани. Самият модел не е MCP клиентът.

## Помощ и ресурси

- Използвайте [учебното ръководство](./study_guide.md) за визуална карта и предложени учебни пътеки, [речника](./00-Introduction/glossary.md) за непознати термини и [дневника на промените](./changelog.md) за актуализации на учебната програма.
- Присъединете се към [Discord на Microsoft Foundry](https://discord.gg/nTYy5BXMWG) , за да обсъждате MCP, или посетете [форума за разработчици на Microsoft Foundry](https://aka.ms/foundry/forum) за обратна връзка за продукта и сигнали за грешки.
- Разгледайте [документацията за MCP](https://modelcontextprotocol.io/) и [общността на MCP](https://modelcontextprotocol.io/community/communication).

### Поддръжка на множество езици

#### Преводите се поддържат с помощта на [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабски](../ar/README.md) | [Бенгалски](../bn/README.md) | [Български](./README.md) | [Бирмански (Мианмар)](../my/README.md) | [Китайски (Опростен)](../zh-CN/README.md) | [Китайски (Традиционен, Хонконг)](../zh-HK/README.md) | [Китайски (Традиционен, Макао)](../zh-MO/README.md) | [Китайски (Традиционен, Тайван)](../zh-TW/README.md) | [Хърватски](../hr/README.md) | [Чешки](../cs/README.md) | [Датски](../da/README.md) | [Нидерландски](../nl/README.md) | [Естонски](../et/README.md) | [Фински](../fi/README.md) | [Френски](../fr/README.md) | [Немски](../de/README.md) | [Гръцки](../el/README.md) | [Иврит](../he/README.md) | [Хинди](../hi/README.md) | [Унгарски](../hu/README.md) | [Индонезийски](../id/README.md) | [Италиански](../it/README.md) | [Японски](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерски](../km/README.md) | [Корейски](../ko/README.md) | [Литовски](../lt/README.md) | [Малайски](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхи](../mr/README.md) | [Непалски](../ne/README.md) | [Нигерийски пиджин](../pcm/README.md) | [Норвежки](../no/README.md) | [Персийски (Фарси)](../fa/README.md) | [Полски](../pl/README.md) | [Португалски (Бразилия)](../pt-BR/README.md) | [Португалски (Португалия)](../pt-PT/README.md) | [Панджабски (Гурмукхи)](../pa/README.md) | [Румънски](../ro/README.md) | [Руски](../ru/README.md) | [Сръбски (Кирилица)](../sr/README.md) | [Словашки](../sk/README.md) | [Словенски](../sl/README.md) | [Испански](../es/README.md) | [Суахили](../sw/README.md) | [Шведски](../sv/README.md) | [Тагалог (Филипински)](../tl/README.md) | [Тамилски](../ta/README.md) | [Телугу](../te/README.md) | [Тайски](../th/README.md) | [Турски](../tr/README.md) | [Украински](../uk/README.md) | [Урду](../ur/README.md) | [Виетнамски](../vi/README.md)

> **Предпочитате да клонирате локално??**
>
> Това хранилище включва преводи на над 50 езика, което значително увеличава размера за изтегляне. За да клонирате без преводите, използвайте частично извличане:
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
> Така ще получите всичко необходимо, за да завършите курса, с много по-бързо изтегляне.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Принос към учебната общност

Тази учебна програма става все по-добра благодарение на приноса на обучаващи се като вас! Независимо дали поправяте печатна грешка, предлагате по-ясно обяснение или добавяте нов пример, вашият принос помага на други начинаещи да успеят.

Благодарности на Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) за приноса с примерен код.

Процесът на принос е разработен така, че да бъде приветлив и подкрепящ. За повечето приноси е необходимо Споразумение за лиценз за сътрудник (CLA), но автоматизираните инструменти ще ви преведат безпроблемно през процеса.

## 📜 Обучение с отворен код

Цялата тази учебна програма е достъпна под лиценза MIT [ЛИЦЕНЗ](../../LICENSE), което означава, че можете свободно да я използвате, променяте и споделяте. Това подкрепя мисията ни да направим знанията за MCP достъпни за разработчици навсякъде.
## 🤝 Насоки за принос

Този проект приветства приноси и предложения. За повечето приноси е необходимо да приемете
Споразумение за лиценз за сътрудник (CLA) и да заявите, че имате право да ни предоставите и действително ни предоставяте
правата за използване на вашия принос. За подробности посетете <https://cla.opensource.microsoft.com>.

Когато изпратите заявка за изтегляне, ботът за CLA автоматично ще определи дали трябва да предоставите
CLA и ще отбележи заявката за изтегляне по подходящ начин (например чрез проверка на състоянието или коментар). Просто следвайте инструкциите
на бота. Ще трябва да направите това само веднъж за всички хранилища, които използват нашето CLA.

Този проект е приел [Кодекса за поведение за отворен код на Microsoft](https://opensource.microsoft.com/codeofconduct/).
За повече информация вижте [често задаваните въпроси за Кодекса за поведение](https://opensource.microsoft.com/codeofconduct/faq/) или
се свържете с [opencode@microsoft.com](mailto:opencode@microsoft.com) при допълнителни въпроси или коментари.

---

*Готови ли сте да започнете своето пътешествие с MCP? Започнете с [Модул 00 – Въведение в MCP](./00-Introduction/README.md) и направете първите си стъпки в света на разработката с Model Context Protocol!*



## 🎒 Други курсове
Екипът ни създава и други курсове! Разгледайте:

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
 
### Серия за генеративен ИИ
[![Генеративен ИИ за начинаещи](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Генеративен ИИ (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Генеративен ИИ (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Генеративен ИИ (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Основно обучение
[![Машинно обучение за начинаещи](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Наука за данните за начинаещи](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![ИИ за начинаещи](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Киберсигурност за начинаещи](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Уеб разработка за начинаещи](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Интернет на нещата за начинаещи](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR разработка за начинаещи](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серия Copilot
[![Copilot за програмиране с помощта на ИИ](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot за C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Приключение с Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->