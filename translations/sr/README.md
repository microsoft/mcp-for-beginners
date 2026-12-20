# Протокол контекста модела (MCP) за почетнике

![MCP за почетнике](../../translated_images/sr/mcp-beginners.2ce2b317996369ff.webp) 

[![Сарадници на GitHub-у](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Проблеми на GitHub-у](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Захтеви за повлачење на GitHub-у](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Доприноси су добродошли](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Најбоље на MCP Toplist-у](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Посматрачи на GitHub-у](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Рачвања на GitHub-у](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Звездице на GitHub-у](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord за Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Овај наставни програм отвореног кода уводи у основе Протокола контекста модела (MCP) кроз практичне примере на више језика у .NET-у (C#), Java, TypeScript-у, JavaScript-у, Rust-у и Python-у. Намењен је програмерима и усредсређен је на практичне технике за изградњу модуларних, скалабилних и безбедних AI токова рада — од првог сервера заснованог на захтевима до откривања, ауторизације, тестирања, примене, усмеравања и скалирања.

## Шта ћете научити

- Објасните MCP хостове, клијенте, сервере и њихове могућности.
- Објасните како функционише MCP модел без стања, заснован на захтевима: нема сесије коју треба успоставити, сервери описују себе помоћу `server/discover`, а сваки захтев садржи сопствене метаподатке.
- Направите и тестирајте MCP сервер и повежите клијента.
- Примените безбедносне праксе у MCP апликацијама.
- Користите MCP у практичним пројектима и истражите напредне обрасце.

## Брзи почетак

Биће вам потребно основно познавање програмирања, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)и [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), који укључује npm.

1. Клонирајте репозиторијум и отворите га у VS Code-у:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Да бисте преузели верзију без превода, пратите упутства за sparse-checkout у одељку [Подршка за више језика](#multi-language-support).
2. Инсталирајте и изградите пример [првог TypeScript сервера](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Покрените `npm run inspector` према упутствима у примеру. Користите закрпљено издање Inspector-а 2.18.0, изаберите савремени протокол, повежите се и позовите `add` са `1` и `2`; резултат би требало да буде `3`. У [водичу за Inspector](./03-GettingStarted/13-mcp-inspector/README.md) објашњени су алат и безбедносно обавештење за верзију 2.17.0.

   Ако пакет Inspector-а није доступан у вашем регистру, пратите [упутства за изградњу изворног кода](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), а затим покрените ову команду из директоријума примера, замењујући `<inspector-cli-path>` путањом до изграђеног CLI-ја:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Наставите са лекцијом о [првом серверу](./03-GettingStarted/01-first-server/README.md) и [путовањем кроз градиво](#your-learning-journey). Да бисте користили други језик, изаберите пример [калкулатора](#basic-mcp-calculator-samples), на пример [Python калкулатор](./03-GettingStarted/samples/python/README.md).

## Верзија MCP-а

Овај наставни програм је намењен спецификацији [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP користи верзије протокола засноване на датуму; погледајте [верзионисање спецификације](https://modelcontextprotocol.io/specification/versioning) и одељак [Шта је промењено у MCP-у](./01-CoreConcepts/mcp-2026-07-28.md) за детаље.

Верзија `2026-07-28` уклања `initialize` руковање успостављањем везе и `Mcp-Session-Id` сесију протокола. Не отварате сесију пре позивања алата: сваки захтев садржи верзију протокола и могућности клијента, а клијент најпре може да позове `server/discover` да би сазнао шта сервер подржава. Апликације и даље могу да чувају сопствено стање; MCP једноставно не захтева да га протокол преноси. Лекције које намерно задржавају старије понашање означене су као застареле.

## Тренутни статус

На дан 4. децембра 2026, лекције и примери прве стране у модулима 00–12 намењени су за MCP `2026-07-28`. Спољни сервери, хостови и провајдери поменути у лекцијама могу подржавати друге верзије.

- **Аутоматизоване провере:** Дефиниција тока рада за [проверу примера](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([је](../../.github/workflows/samples-ci.yml)) успешно прошла 60 задатака на `main` у комиту `7977ad14`; један условни задатак је прескочен. Обухвата Rust, Java, JavaScript и TypeScript, .NET и Python. Неки задаци су заједнички тестни скупови који покривају више примера. Касније измене се проверавају у сопственим захтевима за повлачење.
- **Шта ове провере не доказују:** Оне покрећу израду и тестове без мрежне везе. Не покрећу сваки исечак кода из лекција нити проверавају моделе или услуге у облаку уживо, токове пријављивања или графичке алате. У предусловима сваке лекције проверите кораке за које су вам потребни сопствени налози или ресурси.
- **Детаљи и историја:** У [дневнику измена](./changelog.md) наведене су измене наставног програма по датуму. У [извештају о отклањању проблема](./REMEDIATION_REPORT.md) бележи се обим провере и преостали недостаци, а [извештај о ревизији](./AUDIT_REPORT.md) представља историјску основну верзију од 2. децембра.
- **Преводи:** Ручно се ажурирају само датотеке на енглеском. Преведене копије се генеришу и могу каснити за недавним изменама енглеске верзије.

## Ваше путовање кроз градиво

Пратите ове фазе редом или користите табелу наставног програма да бисте изабрали тему.

1. **Разумевање:** Почните са [уводом](./00-Introduction/README.md) и [основним концептима](./01-CoreConcepts/README.md).
2. **Израда:** Направите [први сервер](./03-GettingStarted/01-first-server/README.md), [клијента](./03-GettingStarted/02-client/README.md), као и [LLM клијента](./03-GettingStarted/03-llm-client/README.md). Затим истражите [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md), као и [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). По жељи испробајте [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) и друге [MCP хостове](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Безбедност:** Проучите [безбедност](./02-Security/README.md), [једноставну аутентификацију](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)и [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Примена:** Истражите [тестирање](./03-GettingStarted/08-testing/README.md), [примену](./03-GettingStarted/09-deployment/README.md), [практичну имплементацију](./04-PracticalImplementation/README.md), [најбоље праксе](./08-BestPractices/README.md)и [студије случаја](./09-CaseStudy/README.md).
5. **Напредније теме:** Изаберите неку од преосталих тема: [напредне теме](./05-AdvancedTopics/README.md), [доприноси заједнице](./06-CommunityContributions/README.md), [лекције о раном усвајању](./07-LessonsfromEarlyAdoption/README.md), [радионица](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [лабораторијске вежбе са базама података](./11-MCPServerHandsOnLabs/README.md)и [алати](./12-tooling/README.md). По жељи истражите [напредну употребу сервера](./03-GettingStarted/10-advanced/README.md), [MRTR elicitation](./05-AdvancedTopics/mcp-protocol-features/README.md)и [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Комплетан наставни програм

Времена су оквирне процене за планирање, а не измерена трајања; не укључују подешавање, преузимања ни обезбеђивање ресурса у облаку. Бројеви индекса служе за навигацију, а не означавају додатне временски ограничене лекције. **почетни ниво** подразумева да немате искуства са MCP-ом; **средњи ниво** подразумева да умете да направите локални алат; **напредни ниво** подразумева да умете да га обезбедите и тестирате. Свака лекција садржи сопствене предуслове.

| Модул | Тема | Опис | Веза | Ниво | Процењено време |
|--------|-------|-------------|------|-------|----------------|
| 00 | Увод у MCP | Преглед Протокола контекста модела и његовог значаја у AI токовима рада | [Сазнајте више](./00-Introduction/README.md) | Почетни | 20–40 мин |
| 0.1 | Речник MCP-а | Дефиниције хостова, клијената, сервера, откривања, ауторизације и других основних појмова, објашњене једноставним језиком | [Речник](./00-Introduction/glossary.md) | Почетни | Референца |
| 01 | Објашњење основних концепата | Детаљно истраживање основних концепата MCP-а | [Сазнајте више](./01-CoreConcepts/README.md) | Почетни | 20–40 мин |
| 1.1 | Шта је промењено у MCP-у (2026-07-28) | Протокол без стања, оквир Extensions и застаревање могућности у тренутној спецификацији | [Водич](./01-CoreConcepts/mcp-2026-07-28.md) | Почетни | 20–40 мин |
| 02 | Безбедност у MCP-у | Безбедносне претње и најбоље праксе; контролне листе за предузећа су опционе | [Сазнајте више](./02-Security/README.md) | Почетни | 20–40 мин |
| 2.1 | CIMD и DCR ауторизација | Упоредите пожељну регистрацију CIMD-а са застарелим резервним решењем DCR-а помоћу заштићеног MCP сервера | [Пример](./02-Security/samples/cimd-dcr-auth/README.md) | Напредни | 60–120 мин |
| 03 | Први кораци са MCP-ом | Подешавање окружења, основни сервери/клијенти, интеграција | [Сазнајте више](./03-GettingStarted/README.md) | Почетни | Навигација |
| 3.1 | Први сервер | Направите свој први MCP сервер | [Водич](./03-GettingStarted/01-first-server/README.md) | Почетни | 45–90 мин |
| 3.2 | Први клијент | Развијте основни MCP клијент | [Водич](./03-GettingStarted/02-client/README.md) | Почетни | 45–90 мин |
| 3.3 | Клијент са LLM-ом | Интегришите велике језичке моделе | [Водич](./03-GettingStarted/03-llm-client/README.md) | Почетни | 45–90 мин |
| 3.4 | Интеграција са VS Code-ом | Користите MCP сервере у VS Code-у | [Водич](./03-GettingStarted/04-vscode/README.md) | Почетни | 45–90 мин |
| 3.5 | stdio сервер | Направите сервере који користе stdio транспорт | [Водич](./03-GettingStarted/05-stdio-server/README.md) | Почетни | 45–90 мин |
| 3.6 | HTTP стримовање | Имплементирајте HTTP стримовање у MCP-у | [Водич](./03-GettingStarted/06-http-streaming/README.md) | Почетни | 45–90 мин |
| 3.7 | Microsoft Foundry Toolkit | Користите Microsoft Foundry Toolkit са MCP-ом | [Водич](./03-GettingStarted/07-aitk/README.md) | Почетни | 45–90 мин |
| 3.8 | Тестирање | Тестирајте имплементацију MCP сервера | [Водич](./03-GettingStarted/08-testing/README.md) | Средњи | 45–90 мин |
| 3.9 | Примена | Примените MCP сервере у продукционо окружење | [Водич](./03-GettingStarted/09-deployment/README.md) | Средњи | 60–120 мин |
| 3.10 | Напредна употреба сервера | Користите напредне сервере за напредне функције и побољшану архитектуру | [Водич](./03-GettingStarted/10-advanced/README.md) | Напредни | 60–120 мин |
| 3.11 | Једноставна аутентификација | Поглавље које од почетка приказује аутентификацију и RBAC | [Водич](./03-GettingStarted/11-simple-auth/README.md) | Средњи | 60–120 мин |
| 3.12 | MCP хостови | Конфигуришите Claude Desktop, Cursor, Cline и друге MCP хостове | [Водич](./03-GettingStarted/12-mcp-hosts/README.md) | Почетни | 45–90 мин |
| 3.13 | MCP Inspector | Отклањајте грешке и тестирајте MCP сервере помоћу алата Inspector | [Водич](./03-GettingStarted/13-mcp-inspector/README.md) | Почетни | 30–45 мин |
| 3.14 | Питајте корисника или модел (премештено) | Задржано због старих обележивача: питајте корисника у 3.18, а модел у 5.6 или 3.3 | [Куда даље](./03-GettingStarted/14-sampling/README.md) | Референца | 5 мин |
| 3.15 | MCP Apps | Направите MCP Apps | [Водич](./03-GettingStarted/15-mcp-apps/README.md) | Напредни | 60–120 мин |
| 3.16 | Шта је Foundry Toolbox? | **Опционо – потребан је облак.** Наведите алате у Microsoft Foundry toolbox-у помоћу MCP Inspector-а и Python-а; потребан је Azure (плаћени ресурси) | [Водич](./03-GettingStarted/16-foundry-toolbox/README.md) | Средњи | 30–45 мин |
| 3.17 | Безстатусни захтеви и експлицитни дескриптори | Откривање, метаподаци, корпе везане за позиваоца и две реплике иза рутера са кружним усмеравањем; Python, TypeScript, C#, као и портови основне размене за Java и Rust | [Водич](./03-GettingStarted/17-stateless-core/README.md) | Средњи ниво | 45–60 мин |
| 3.18 | Кориснички унос у више размена | Елицитација, експлицитни пристанак, заштићено стање наставка и безбедна поновљена покретања; режим URL-а поставља питања у прегледачу без откривања акредитива; Python, TypeScript, C#, као и Java клијент са истоветним понашањем у режиму URL-а | [Водич](./03-GettingStarted/18-multi-round-trip/README.md) | Средњи ниво | 45–60 мин |
| 3.19 | Претплате и догађаји о променама | Слушајте промене, потврђујте пријем, филтрирајте, поново успоставите слушање након прекида тока и уклоните дупликате поновљених покушаја помоћу кључа операције; Python | [Водич](./03-GettingStarted/19-subscriptions/README.md) | Средњи ниво | 30–45 мин |
| 3.20 | Миграција новембарског равноправног система | Испитајте старе и нове равноправне системе, вратите се на стари само када је то дозвољено и никада код грешке овлашћења, па помоћу трага преноса докажите која је ревизија покренута; вежба у Python-у са картицама за миграцију за Python, TypeScript, C#, Java и Rust | [Водич](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Напредни ниво | 60–75 мин |
| 04 | Практична имплементација | SDK-ови, отклањање грешака, тестирање, поново употребљиви шаблони упита | [Сазнајте више](./04-PracticalImplementation/README.md) | Средњи ниво | 60–120 мин |
| 4.1 | Пагинација | Обрађујте велике скупове резултата помоћу пагинације засноване на курсору | [Водич](./04-PracticalImplementation/pagination/README.md) | Средњи ниво | 45–90 мин |
| 4.2 | Кеширање | Кеширајте каталог без дељења података закупца: `ttlMs`, `cacheScope`, приватни кешови за сваки контекст овлашћења и поништавање кеша при промени | [Водич](./04-PracticalImplementation/caching/README.md) | Средњи ниво | 30–45 мин |
| 05 | Напредне теме у MCP-у | Мултимодална вештачка интелигенција, скалирање, употреба у предузећима | [Сазнајте више](./05-AdvancedTopics/README.md) | Напредни ниво | Навигација |
| 5.1 | Интеграција са Azure-ом | Интеграција MCP-а са Azure-ом | [Водич](./05-AdvancedTopics/mcp-integration/README.md) | Напредни ниво | 60–120 мин |
| 5.2 | Мултимодалност | Рад са више модалитета | [Водич](./05-AdvancedTopics/mcp-multi-modality/README.md) | Напредни ниво | 60–120 мин |
| 5.3 | Демонстрација OAuth2 | Имплементација аутентификације OAuth2 | [Водич](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Средњи ниво | 60–120 мин |
| 5.4 | Експлицитан контекст | Користите аргументе, URI-је ресурса и дескрипторе које издаје сервер; застарели Roots је обустављен у MCP-у `2026-07-28` | [Водич](./05-AdvancedTopics/mcp-root-contexts/README.md) | Напредни ниво | 60–120 мин |
| 5.5 | Усмеравање | Стратегије усмеравања у MCP-у | [Водич](./05-AdvancedTopics/mcp-routing/README.md) | Напредни ниво | 60–120 мин |
| 5.6 | Позовите модел директно | Генеришите садржај директно помоћу добављача модела, уз ограничења трошкова и засебан пристанак; застарели Sampling је обустављен у MCP-у `2026-07-28` | [Водич](./05-AdvancedTopics/mcp-sampling/README.md) | Напредни ниво | 60–120 мин |
| 5.7 | Скалирање | Скалирајте имплементације MCP-а | [Водич](./05-AdvancedTopics/mcp-scaling/README.md) | Напредни ниво | 60–120 мин |
| 5.8 | Безбедност | Напредна безбедносна разматрања | [Водич](./05-AdvancedTopics/mcp-security/README.md) | Напредни ниво | 60–120 мин |
| 5.9 | Веб-претрага | Имплементирајте могућности веб-претраге | [Водич](./05-AdvancedTopics/web-search-mcp/README.md) | Напредни ниво | 60–120 мин |
| 5.10 | Стримовање у реалном времену | Направите функционалност за стримовање у реалном времену | [Водич](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Напредни ниво | 60–120 мин |
| 5.11 | Претрага у реалном времену | Имплементирајте претрагу у реалном времену | [Водич](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Напредни ниво | 60–120 мин |
| 5.12 | Аутентификација Entra ID | Аутентификација помоћу Microsoft Entra ID-а | [Водич](./05-AdvancedTopics/mcp-security-entra/README.md) | Средњи ниво | 60–120 мин |
| 5.13 | Интеграција са Foundry-јем | Интегришите са Microsoft Foundry-јем | [Водич](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Напредни ниво | 60–120 мин |
| 5.14 | Инжењеринг контекста | Технике за ефикасан инжењеринг контекста | [Водич](./05-AdvancedTopics/mcp-contextengineering/README.md) | Напредни ниво | 60–120 мин |
| 5.15 | Прилагођени транспорт MCP-а | Имплементације прилагођеног транспорта | [Водич](./05-AdvancedTopics/mcp-transport/README.md) | Напредни ниво | 60–120 мин |
| 5.16 | Функције протокола | Обавештења о напретку, отказивање, шаблони ресурса | [Водич](./05-AdvancedTopics/mcp-protocol-features/README.md) | Напредни ниво | 60–120 мин |
| 5.17 | Супарничко расуђивање више агената | Два агента заступају супротстављене ставове помоћу заједничких алатки MCP-а, а процењује их агент-судија | [Водич](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Напредни ниво | 60–120 мин |
| 5.18 | Агент у хостованом окружењу са Foundry Toolbox-ом | **Опционално – потребан је облак.** Хостовани агент у Python-у или .NET-у који користи Foundry Toolbox, са провером одобрења на страни позиваоца, фиксирањем верзије и претрагом алатки; потребан је Azure (ресурси који се плаћају) | [Водич](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Напредни ниво | 60–90 мин |
| 5.19 | Бета-проширења | **Изборни предмет.** Упоредите Skills, Server Cards и Events по фазама животног циклуса; покрените локални пример Events у режиму анкетирања | [Водич](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Напредни ниво | 45–60 мин |
| 5.20 | Проширење Tasks | Вратите задатак, а не обећање: укључите опцију, проверите статус, доставите унос, откажите и наставите након поновног покретања (Бета-проширење); Python, C# | [Водич](./05-AdvancedTopics/mcp-tasks/README.md) | Напредни ниво | 60–75 мин |
| 5.21 | Смернице мрежног пролаза | Овластите захтев који мрежни пролаз заправо прослеђује: проверите усмеравање и `Mcp-Param-*` заглавља у односу на тело, овлашћујте на основу токена, затражите додатне опсеге, проследите W3C контекст трага и безбедно поновите изгубљене уписе; Python, TypeScript; опционална смерница APIM-а | [Водич](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Напредни ниво | 75–90 мин |
| 5.22 | Аутентификација за предузећа (изборни предмет) | Ко је издао овај токен и коме је намењен? Упоредите делегирање корисника, акредитиве клијента (M2M) и размену Enterprise-Managed Authorization ID-JAG према издаваоцу и публици, само са локалним издаваоцима; Python, TypeScript | [Водич](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Напредни ниво | 60–90 мин |
| 06 | Доприноси заједнице | Како допринети екосистему MCP-а | [Водич](./06-CommunityContributions/README.md) | Средњи ниво | 20–40 мин |
| 6.1 | Откривање није исто што и поверење | Проверите ставку у регистру, фиксирајте дефиниције алатки и одвојите откривање од дозвола | [Водич](./06-CommunityContributions/discover-vs-trust/README.md) | Средњи ниво | 45–60 мин |
| 07 | Увиди из раног усвајања | Приче о имплементацијама из стварног света | [Водич](./07-LessonsfromEarlyAdoption/README.md) | Средњи ниво | 20–40 мин |
| 7.1 | Microsoft MCP сервери | Истражите примере Microsoft MCP сервера | [Водич](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Средњи ниво | 20–40 мин |
| 08 | Најбоље праксе за MCP | Перформансе, толеранција на грешке, отпорност | [Водич](./08-BestPractices/README.md) | Средњи ниво | 20–40 мин |
| 8.1 | Помоћни сервиси за поузданост | Истражите обрасце за поузданост | [Водич](./08-BestPractices/reliability-sidecars/README.md) | Средњи ниво | 60–120 мин |
| 8.2 | Дизајн алатки | Дизајнирајте алатке које модел може да изабере, а клијент да им верује: структурирани резултати, ограничења шеме, фиксиране дефиниције | [Водич](./08-BestPractices/tool-design/README.md) | Средњи ниво | 60–90 мин |
| 09 | Студије случаја MCP-а | Примери практичне имплементације | [Водич](./09-CaseStudy/README.md) | Средњи ниво | 20–40 мин |
| 9.1 | Студија случаја MCP-а за документацију | Истражите сценарио сервера документације | [Водич](./09-CaseStudy/docs-mcp/README.md) | Средњи ниво | 45–90 мин |
| 10 | Практична радионица | Израда MCP сервера помоћу Microsoft Foundry Toolkit-а | [Радионица](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Средњи ниво | Навигација |
| 10.1 | Модели и агенти | Истражите моделе и агенте | [Лабораторијска вежба 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Средњи ниво | 45–90 мин |
| 10.2 | Агент прегледача | Повежите агента прегледача | [Лабораторијска вежба 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Средњи ниво | 45–90 мин |
| 10.3 | Сервер за временску прогнозу | Направите сервер за временску прогнозу | [Лабораторијска вежба 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Средњи ниво | 45–90 мин |
| 10.4 | Ток рада за развој | Аутоматизујте ток рада са Git-ом и уређивачем | [Лабораторијска вежба 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Средњи ниво | 45–90 мин |
| 11 | Интеграција базе података са MCP сервером | Свеобухватан практични програм од 13 лабораторијских вежби за интеграцију са PostgreSQL-ом | [Лабораторијске вежбе](./11-MCPServerHandsOnLabs/README.md) | Напредни ниво | Навигација |
| 11.1 | Увод | Преглед MCP-а са интеграцијом базе података и случајем употребе аналитике малопродаје | [Лабораторијска вежба 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Напредни ниво | 45–90 мин свака |
| 11.2 | Основна архитектура | Разумевање архитектуре MCP сервера, слојева базе података и безбедносних образаца | [Лабораторијска вежба 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Напредни ниво | 45–90 мин свака |
| 11.3 | Безбедност и више закупаца | Безбедност на нивоу реда, аутентификација и приступ подацима за више закупаца | [Лабораторијска вежба 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Напредни ниво | 45–90 мин свака |
| 11.4 | Подешавање окружења | Подешавање развојног окружења, Docker-а и Azure ресурса | [Лабораторијска вежба 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Напредни ниво | 45–90 мин свака |
| 11.5 | Дизајн базе података | Подешавање PostgreSQL-а, дизајн шеме за малопродају и примери података | [Лабораторијска вежба 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Напредни ниво | 45–90 мин свака |
| 11.6 | Имплементација MCP сервера | Израда сервера са интеграцијом базе података | [Лабораторијска вежба 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Напредни ниво | 45–90 мин свака |
| 11.7 | Развој алатки | Израда алатки за упите базе података и интроспекцију шеме | [Лабораторијска вежба 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Напредни ниво | 45–90 мин свака |
| 11.8 | Семантичка претрага | Имплементација векторских уграђивања помоћу Azure OpenAI-ја и pgvector-а | [Лабораторијска вежба 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Напредни ниво | 45–90 мин свака |
| 11.9 | Тестирање и отклањање грешака | Стратегије тестирања, алатке за отклањање грешака и приступи валидацији | [Лабораторијска вежба 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Напредни ниво | 45–90 мин свака |
| 11.10 | Интеграција са VS Code-ом | Конфигурисање MCP интеграције у VS Code-у и употреба AI Chat-а | [Лабораторијска вежба 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Напредни ниво | 45–90 мин свака |
| 11.11 | Стратегије примене | Примена Docker-а, Azure Container Apps и разматрања скалирања | [Лабораторијска вежба 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Напредни ниво | 45–90 мин свака |
| 11.11a | Две стварне реплике | **Изборни предмет.** Покрените исти позив на два процеса реплика са заједничким складиштем, поново покрените један, безбедно поновите покушај и повежите трагове; опционални Azure шаблон са ограниченим буџетом | [Водич](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Напредни ниво | 45–60 мин |
| 11.12 | Надгледање | Application Insights, евидентирање, надгледање перформанси | [Лабораторијска вежба 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Напредни ниво | 45–90 мин свака |
| 11.13 | Најбоље праксе | Оптимизација перформанси, појачавање безбедности и савети за продукционо окружење | [Лабораторијска вежба 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Напредни ниво | 45–90 мин свака |
| 12 | Алати | Повежите MCP сервере са апликацијама домаћинима | [Водич](./12-tooling/README.md) | Средњи ниво | 20–40 мин |
| 12.1 | Апликација Copilot | Користите MCP сервере у апликацији Copilot | [Водич](./12-tooling/01-copilot-app/README.md) | Средњи ниво | 45–90 мин |

## Примерни пројекти кода

Изаберите пример калкулатора за почетак, а затим истражите практичне имплементације.

### Основни примери MCP калкулатора

| Језик | Опис | Веза |
|----------|-------------|------|
| C# | Пример MCP сервера | [Прикажи код](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP калкулатор | [Прикажи код](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP демонстрација | [Прикажи код](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP сервер | [Прикажи код](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP пример | [Прикажи код](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP пример | [Прикажи код](./03-GettingStarted/samples/rust/README.md) |

### Напредне MCP имплементације

| Језик | Опис | Веза |
|----------|-------------|------|
| C# | Напредни пример | [Прикажи код](./04-PracticalImplementation/samples/csharp/README.md) |
| Java са Spring-ом | Пример апликације у контејнеру | [Прикажи код](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Напредни пример | [Прикажи код](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Сложена имплементација | [Прикажи код](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Пример контејнера | [Прикажи код](./04-PracticalImplementation/samples/typescript/README.md) |

## Основне информације

MCP је протокол: заједнички скуп правила за размену информација. MCP **домаћин** је апликација која управља интеракцијама са моделом и креира MCP **клијента** за сваки MCP **сервер** на који се повезује. Сваки клијент комуницира са тачно једним сервером. Сервери излажу могућности као што су алатке, ресурси и упити. Сам модел није MCP клијент.

## Помоћ и ресурси

- Користите [водич за учење](./study_guide.md) за визуелни приказ и предложене путање учења, [речник](./00-Introduction/glossary.md) за непознате термине и [дневник промена](./changelog.md) за ажурирања наставног програма.
- Придружите се [Discord серверу Microsoft Foundry](https://discord.gg/nTYy5BXMWG) да бисте разговарали о MCP-у или посетите [форум за програмере Microsoft Foundry](https://aka.ms/foundry/forum) да бисте послали повратне информације о производу и пријавили грешке.
- Истражите [MCP документацију](https://modelcontextprotocol.io/) и [MCP заједницу](https://modelcontextprotocol.io/community/communication).

### Подршка за више језика

#### Преводе одржава [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арапски](../ar/README.md) | [Бенгалски](../bn/README.md) | [Бугарски](../bg/README.md) | [Бурмански (Мјанмар)](../my/README.md) | [Кинески (Поједностављени)](../zh-CN/README.md) | [Кинески (Традиционални, Хонг Конг)](../zh-HK/README.md) | [Кинески (Традиционални, Макао)](../zh-MO/README.md) | [Кинески (Традиционални, Тајван)](../zh-TW/README.md) | [Хрватски](../hr/README.md) | [Чешки](../cs/README.md) | [Дански](../da/README.md) | [Холандски](../nl/README.md) | [Естонски](../et/README.md) | [Фински](../fi/README.md) | [Француски](../fr/README.md) | [Немачки](../de/README.md) | [Грчки](../el/README.md) | [Хебрејски](../he/README.md) | [Хинди](../hi/README.md) | [Мађарски](../hu/README.md) | [Индонежански](../id/README.md) | [Италијански](../it/README.md) | [Јапански](../ja/README.md) | [Канада](../kn/README.md) | [Кмерски](../km/README.md) | [Корејски](../ko/README.md) | [Литвански](../lt/README.md) | [Малајски](../ms/README.md) | [Малајалам](../ml/README.md) | [Марати](../mr/README.md) | [Непалски](../ne/README.md) | [Нигеријски пиџин](../pcm/README.md) | [Норвешки](../no/README.md) | [Персијски (Фарси)](../fa/README.md) | [Пољски](../pl/README.md) | [Португалски (Бразил)](../pt-BR/README.md) | [Португалски (Португалија)](../pt-PT/README.md) | [Пенџапски (Гурмуки)](../pa/README.md) | [Румунски](../ro/README.md) | [Руски](../ru/README.md) | [Српски (Ћирилица)](./README.md) | [Словачки](../sk/README.md) | [Словеначки](../sl/README.md) | [Шпански](../es/README.md) | [Свахили](../sw/README.md) | [Шведски](../sv/README.md) | [Тагалог (Филипински)](../tl/README.md) | [Тамилски](../ta/README.md) | [Телугу](../te/README.md) | [Тајландски](../th/README.md) | [Турски](../tr/README.md) | [Украјински](../uk/README.md) | [Урду](../ur/README.md) | [Вијетнамски](../vi/README.md)

> **Преузмите само потребне датотеке?**
>
> Ово складиште садржи преводе на више од 50 језика, што знатно повећава величину преузимања. Да бисте га клонирали без превода, користите sparse checkout:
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
> Овако ћете добити све што вам је потребно за завршетак курса, уз знатно брже преузимање.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Допринос заједници која учи

Овај наставни програм постаје бољи захваљујући доприносима ученика попут вас! Било да исправљате штампарску грешку, предлажете јасније објашњење или додајете нови пример, вашим доприносима помажете другим почетницима да успеју.

Захваљујемо Microsoft Valued Professional-у [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) на доприносу са примерима кода.

Процес доприношења је осмишљен тако да буде приступачан и подржавајући. За већину доприноса потребан је Contributor License Agreement (CLA), али аутоматизовани алати ће вас без проблема водити кроз поступак.

## 📜 Учење отвореног кода

Цео овај наставни програм доступан је под лиценцом MIT [ЛИЦЕНЦА](../../LICENSE), што значи да можете слободно да га користите, мењате и делите. То подржава нашу мисију да знање о MCP-у учинимо доступним програмерима свуда.
## 🤝 Смернице за доприношење

Овај пројекат прихвата доприносе и предлоге. За већину доприноса морате прихватити
Уговор о лиценци за доприносиоце (CLA) којим изјављујете да имате право да нам уступите права и да то заиста чините
за коришћење вашег доприноса. Детаље потражите на <https://cla.opensource.microsoft.com>.

Када пошаљете захтев за повлачење измена, CLA бот ће аутоматски утврдити да ли треба да доставите
CLA и на одговарајући начин означити захтев за повлачење измена (нпр. провера статуса, коментар). Само пратите упутства
која је дао бот. Ово треба да урадите само једном за сва складишта која користе наш CLA.

Овај пројекат је усвојио [Microsoft Open Source кодекс понашања](https://opensource.microsoft.com/codeofconduct/).
Више информација потражите у [одговорима на честа питања о Кодексу понашања](https://opensource.microsoft.com/codeofconduct/faq/) или
контактирајте [opencode@microsoft.com](mailto:opencode@microsoft.com) ако имате додатних питања или коментара.

---

*Спремни сте да започнете своје MCP путовање? Почните са [Модулом 00 — Увод у MCP](./00-Introduction/README.md) и направите прве кораке у свету развоја за Model Context Protocol!*



## 🎒 Остали курсеви
Наш тим припрема и друге курсеве! Погледајте:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j за почетнике](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js за почетнике](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain за почетнике](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / агенти
[![AZD за почетнике](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI за почетнике](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP за почетнике](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI агенти за почетнике](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серија о генеративној вештачкој интелигенцији
[![Генеративна вештачка интелигенција за почетнике](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Генеративна вештачка интелигенција (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Генеративна вештачка интелигенција (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Генеративна вештачка интелигенција (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Основне области учења
[![Машинско учење за почетнике](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Наука о подацима за почетнике](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Вештачка интелигенција за почетнике](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Сајбер безбедност за почетнике](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Веб развој за почетнике](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Интернет ствари за почетнике](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Развој XR апликација за почетнике](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серија о Copilot-у
[![Copilot за програмирање у пару уз вештачку интелигенцију](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot за C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot авантура](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->