# Протокол контекста модели (MCP) для начинающих

![MCP для начинающих](../../translated_images/ru/mcp-beginners.2ce2b317996369ff.webp) 

[![Участники GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Проблемы GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Пул-реквесты GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Добро пожаловать в PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Топ-лист MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Наблюдатели GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Форки GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Звёзды GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Эта учебная программа с открытым исходным кодом знакомит с основами протокола контекста модели (MCP) на практических примерах для разных языков программирования: .NET, (C#), Java, TypeScript, JavaScript, Rust и Python. Она предназначена для разработчиков и посвящена практическим методам создания модульных, масштабируемых и безопасных рабочих процессов ИИ: от первого сервера на основе запросов до обнаружения, авторизации, тестирования, развёртывания, маршрутизации и масштабирования.

## Чему вы научитесь

- Объяснять, что такое хосты, клиенты и серверы MCP, а также их возможности.
- Объяснять, как работает модель MCP без состояния и на основе запросов: сессию настраивать не нужно, серверы описывают себя с помощью `server/discover`, а каждый запрос содержит собственные метаданные.
- Создавать и тестировать сервер MCP, а также подключать к нему клиент.
- Применять методы обеспечения безопасности в приложениях MCP.
- Использовать MCP в практических проектах и изучать продвинутые шаблоны.

## Быстрый старт

Вам понадобятся базовые знания программирования, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)и [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), в который входит npm.

1. Клонируйте репозиторий и откройте его в VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Чтобы скачать материалы без переводов, воспользуйтесь инструкциями по sparse-checkout в разделе [Поддержка нескольких языков](#multi-language-support).
2. Установите и соберите [пример первого сервера на TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Запустите `npm run inspector` в соответствии с инструкциями в примере. Используйте исправленную версию Inspector 2.18.0, выберите современный протокол, подключитесь и вызовите `add` с помощью `1` и `2`; результатом должно быть `3`. В [руководстве по Inspector](./03-GettingStarted/13-mcp-inspector/README.md) описаны этот инструмент и рекомендация по безопасности для версии 2.17.0.

   Если пакет Inspector недоступен в вашем реестре, следуйте [инструкциям по сборке из исходного кода](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), а затем выполните эту команду из каталога примера, заменив `<inspector-cli-path>` путём к собранному CLI:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Продолжите с [уроком о первом сервере](./03-GettingStarted/01-first-server/README.md) и [путём обучения](#your-learning-journey). Чтобы использовать другой язык, выберите [пример калькулятора](#basic-mcp-calculator-samples), например [калькулятор на Python](./03-GettingStarted/samples/python/README.md).

## Версия MCP

Эта учебная программа рассчитана на [спецификацию MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). Версии протокола MCP обозначаются датами; см. [сведения о версиях спецификации](https://modelcontextprotocol.io/specification/versioning) и раздел [Что изменилось в MCP](./01-CoreConcepts/mcp-2026-07-28.md) .

Версия `2026-07-28` не использует `initialize` рукопожатие и `Mcp-Session-Id` сессию протокола. Перед вызовом инструмента не нужно открывать сессию: каждый запрос содержит версию протокола и возможности клиента, а клиент может сначала вызвать `server/discover` , чтобы узнать, что поддерживает сервер. При этом приложения могут сохранять собственное состояние; MCP просто не требует передавать его через протокол. В уроках, где намеренно используется прежнее поведение, оно помечено как устаревшее.

## Текущий статус

По состоянию на 4 декабря 2026 года уроки и примеры от разработчиков в модулях 00–12 рассчитаны на MCP `2026-07-28`. Внешние серверы, хосты и поставщики, упоминаемые в уроках, могут поддерживать другие версии.

- **Автоматизированные проверки:** Рабочий процесс [проверки примеров](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([конфигурации](../../.github/workflows/samples-ci.yml)) успешно прошёл 60 заданий на `main` в коммите `7977ad14`; одно условное задание было пропущено. Проверки охватывают Rust, Java, JavaScript и TypeScript, .NET и Python. Некоторые задания представляют собой общие наборы тестов для нескольких примеров. Последующие изменения проверяются в соответствующих пул-реквестах.
- **Что не доказывают эти проверки:** Они запускают автономные сборки и тесты. Они не выполняют каждый фрагмент кода из уроков и не проверяют работу с действующими поставщиками моделей или облачных услуг, процессы входа в систему и графические инструменты. Ознакомьтесь с предварительными требованиями каждого урока: для некоторых шагов понадобятся собственные учётные записи или ресурсы.
- **Подробности и история:** В [журнале изменений](./changelog.md) перечислены изменения учебной программы с указанием дат. В [отчёте об устранении проблем](./REMEDIATION_REPORT.md) зафиксированы область проверки и оставшиеся пробелы, а [отчёт аудита](./AUDIT_REPORT.md) содержит исторические исходные данные на 2 декабря.
- **Переводы:** Вручную обновляются только файлы на английском языке. Переведённые копии создаются автоматически и могут отставать от последних изменений английской версии.

## Ваш путь обучения

Проходите этапы по порядку или выберите тему в таблице учебной программы.

1. **Разберитесь в основах:** Начните с разделов [введение](./00-Introduction/README.md) и [основные понятия](./01-CoreConcepts/README.md).
2. **Создавайте:** Создайте [первый сервер](./03-GettingStarted/01-first-server/README.md), [клиент](./03-GettingStarted/02-client/README.md)и [клиент для LLM](./03-GettingStarted/03-llm-client/README.md). Затем изучите [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [потоковую передачу данных по HTTP](./03-GettingStarted/06-http-streaming/README.md)и [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). При желании попробуйте [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) и другие [хосты MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Обеспечьте безопасность:** Изучите [безопасность](./02-Security/README.md), [простую аутентификацию](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)и [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Применяйте на практике:** Изучите [тестирование](./03-GettingStarted/08-testing/README.md), [развёртывание](./03-GettingStarted/09-deployment/README.md), [практическую реализацию](./04-PracticalImplementation/README.md), [рекомендации](./08-BestPractices/README.md)и [примеры использования](./09-CaseStudy/README.md).
5. **Продолжайте обучение:** Выберите из оставшихся тем [продвинутые темы](./05-AdvancedTopics/README.md), [вклад сообщества](./06-CommunityContributions/README.md), [уроки по раннему внедрению](./07-LessonsfromEarlyAdoption/README.md), [практикум](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [лабораторные работы с базами данных](./11-MCPServerHandsOnLabs/README.md)и [инструменты](./12-tooling/README.md). При желании изучите [расширенные возможности серверов](./03-GettingStarted/10-advanced/README.md), [элицитацию MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)и [приложения MCP](./03-GettingStarted/15-mcp-apps/README.md).

## Полная учебная программа

Указано приблизительное плановое время, а не фактическая продолжительность; время на настройку, загрузки и подготовку облачных ресурсов не учитывается. Индексы нужны для навигации, а не обозначают дополнительные уроки с отдельной продолжительностью. **Начальный уровень** предполагает отсутствие опыта работы с MCP; **средний уровень** предполагает умение создавать локальные инструменты; **продвинутый уровень** предполагает умение защищать и тестировать такие инструменты. Для каждого урока по ссылке указаны собственные предварительные требования.

| Модуль | Тема | Описание | Ссылка | Уровень | Примерное время |
|--------|-------|-------------|------|-------|----------------|
| 00 | Введение в MCP | Обзор протокола контекста модели и его значения для конвейеров ИИ | [Подробнее](./00-Introduction/README.md) | Начальный | 20–40 мин |
| 0.1 | Глоссарий MCP | Определения простым языком: хосты, клиенты, серверы, обнаружение, авторизация и другие основные термины | [Глоссарий](./00-Introduction/glossary.md) | Начальный | Справочник |
| 01 | Объяснение основных понятий | Подробное изучение основных понятий MCP | [Подробнее](./01-CoreConcepts/README.md) | Начальный | 20–40 мин |
| 1.1 | Что изменилось в MCP (2026-07-28) | Протокол без состояния, платформа расширений и устаревшие функции в текущей спецификации | [Руководство](./01-CoreConcepts/mcp-2026-07-28.md) | Начальный | 20–40 мин |
| 02 | Безопасность в MCP | Угрозы безопасности и рекомендации; контрольные списки для предприятий необязательны | [Подробнее](./02-Security/README.md) | Начальный | 20–40 мин |
| 2.1 | Авторизация CIMD и DCR | Сравнение предпочтительной регистрации CIMD с устаревшим резервным вариантом DCR на защищённом сервере MCP | [Пример](./02-Security/samples/cimd-dcr-auth/README.md) | Продвинутый | 60–120 мин |
| 03 | Начало работы с MCP | Настройка среды, базовые серверы/клиенты и интеграция | [Подробнее](./03-GettingStarted/README.md) | Начальный | Навигация |
| 3.1 | Первый сервер | Создайте свой первый сервер MCP | [Руководство](./03-GettingStarted/01-first-server/README.md) | Начальный | 45–90 мин |
| 3.2 | Первый клиент | Разработайте базовый клиент MCP | [Руководство](./03-GettingStarted/02-client/README.md) | Начальный | 45–90 мин |
| 3.3 | Клиент с LLM | Интегрируйте большие языковые модели | [Руководство](./03-GettingStarted/03-llm-client/README.md) | Начальный | 45–90 мин |
| 3.4 | Интеграция с VS Code | Используйте серверы MCP в VS Code | [Руководство](./03-GettingStarted/04-vscode/README.md) | Начальный | 45–90 мин |
| 3.5 | Сервер stdio | Создавайте серверы с транспортом stdio | [Руководство](./03-GettingStarted/05-stdio-server/README.md) | Начальный | 45–90 мин |
| 3.6 | Потоковая передача по HTTP | Реализуйте потоковую передачу по HTTP в MCP | [Руководство](./03-GettingStarted/06-http-streaming/README.md) | Начальный | 45–90 мин |
| 3.7 | Microsoft Foundry Toolkit | Используйте Microsoft Foundry Toolkit с MCP | [Руководство](./03-GettingStarted/07-aitk/README.md) | Начальный | 45–90 мин |
| 3.8 | Тестирование | Протестируйте реализацию сервера MCP | [Руководство](./03-GettingStarted/08-testing/README.md) | Средний | 45–90 мин |
| 3.9 | Развёртывание | Разверните серверы MCP в производственной среде | [Руководство](./03-GettingStarted/09-deployment/README.md) | Средний | 60–120 мин |
| 3.10 | Расширенное использование серверов | Используйте расширенные серверы для работы с продвинутыми функциями и улучшения архитектуры | [Руководство](./03-GettingStarted/10-advanced/README.md) | Продвинутый | 60–120 мин |
| 3.11 | Простая аутентификация | Глава, в которой с самого начала рассматриваются аутентификация и RBAC | [Руководство](./03-GettingStarted/11-simple-auth/README.md) | Средний | 60–120 мин |
| 3.12 | Хосты MCP | Настройте Claude Desktop, Cursor, Cline и другие хосты MCP | [Руководство](./03-GettingStarted/12-mcp-hosts/README.md) | Начальный | 45–90 мин |
| 3.13 | MCP Inspector | Отлаживайте и тестируйте серверы MCP с помощью Inspector | [Руководство](./03-GettingStarted/13-mcp-inspector/README.md) | Начальный | 30–45 мин |
| 3.14 | Спросите пользователя или модель (перемещено) | Для старых закладок: вопрос пользователю — в 3.18, вопрос модели — в 5.6 или 3.3 | [Куда двигаться дальше](./03-GettingStarted/14-sampling/README.md) | Справочник | 5 мин |
| 3.15 | Приложения MCP | Создавайте приложения MCP | [Руководство](./03-GettingStarted/15-mcp-apps/README.md) | Продвинутый | 60–120 мин |
| 3.16 | Что такое Foundry Toolbox? | **Необязательно — требуется облако.** Просмотрите список инструментов в наборе Microsoft Foundry с помощью MCP Inspector и Python; требуется Azure (платные ресурсы) | [Руководство](./03-GettingStarted/16-foundry-toolbox/README.md) | Средний | 30–45 мин |
| 3.17 | Запросы без состояния и явные дескрипторы | Обнаружение, метаданные, корзины, привязанные к вызывающему, и две реплики за балансировкой round-robin; Python, TypeScript, C#, а также порты основного обмена для Java и Rust | [Руководство](./03-GettingStarted/17-stateless-core/README.md) | Средний | 45–60 мин |
| 3.18 | Многоэтапный ввод пользователя | Запросы дополнительной информации, явное согласие, защищённое состояние продолжения и безопасные повторы; режим URL отправляет запрос в браузере, не раскрывая учётные данные; Python, TypeScript, C#; также клиент Java с поддержкой режима URL | [Руководство](./03-GettingStarted/18-multi-round-trip/README.md) | Средний | 45–60 мин |
| 3.19 | Подписки и события изменений | Отслеживание изменений, подтверждение, фильтрация, повторная подписка после обрыва потока и устранение дубликатов повторов с помощью ключа операции; Python | [Руководство](./03-GettingStarted/19-subscriptions/README.md) | Средний | 30–45 мин |
| 3.20 | Миграция однорангового узла November | Проверка старых и новых узлов, переход к запасному варианту только при допустимости и никогда при ошибке авторизации, подтверждение выполненной ревизии с помощью трассировки обмена; лабораторная работа на Python с карточками миграции для Python, TypeScript, C#, Java и Rust | [Руководство](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Продвинутый | 60–75 мин |
| 04 | Практическая реализация | SDK, отладка, тестирование, повторно используемые шаблоны запросов | [Подробнее](./04-PracticalImplementation/README.md) | Средний | 60–120 мин |
| 4.1 | Пагинация | Работа с большими наборами результатов с помощью пагинации на основе курсора | [Руководство](./04-PracticalImplementation/pagination/README.md) | Средний | 45–90 мин |
| 4.2 | Кэширование | Кэширование каталога без совместного использования данных арендаторов: `ttlMs`, `cacheScope`, отдельные частные кэши для каждого контекста авторизации и инвалидация при изменении | [Руководство](./04-PracticalImplementation/caching/README.md) | Средний | 30–45 мин |
| 05 | Продвинутые темы MCP | Мультимодальный ИИ, масштабирование, корпоративное применение | [Подробнее](./05-AdvancedTopics/README.md) | Продвинутый | Навигация |
| 5.1 | Интеграция с Azure | Интеграция MCP с Azure | [Руководство](./05-AdvancedTopics/mcp-integration/README.md) | Продвинутый | 60–120 мин |
| 5.2 | Мультимодальность | Работа с несколькими модальностями | [Руководство](./05-AdvancedTopics/mcp-multi-modality/README.md) | Продвинутый | 60–120 мин |
| 5.3 | Демонстрация OAuth2 | Реализация аутентификации OAuth2 | [Руководство](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Средний | 60–120 мин |
| 5.4 | Явный контекст | Использование аргументов, URI ресурсов и дескрипторов, созданных сервером; устаревший механизм Roots объявлен устаревшим в MCP `2026-07-28` | [Руководство](./05-AdvancedTopics/mcp-root-contexts/README.md) | Продвинутый | 60–120 мин |
| 5.5 | Маршрутизация | Стратегии маршрутизации MCP | [Руководство](./05-AdvancedTopics/mcp-routing/README.md) | Продвинутый | 60–120 мин |
| 5.6 | Прямой вызов модели | Генерация с помощью провайдера модели напрямую, с ограничениями расходов и отдельным согласием; устаревший механизм Sampling объявлен устаревшим в MCP `2026-07-28` | [Руководство](./05-AdvancedTopics/mcp-sampling/README.md) | Продвинутый | 60–120 мин |
| 5.7 | Масштабирование | Масштабирование реализаций MCP | [Руководство](./05-AdvancedTopics/mcp-scaling/README.md) | Продвинутый | 60–120 мин |
| 5.8 | Безопасность | Продвинутые аспекты безопасности | [Руководство](./05-AdvancedTopics/mcp-security/README.md) | Продвинутый | 60–120 мин |
| 5.9 | Веб-поиск | Реализация возможностей веб-поиска | [Руководство](./05-AdvancedTopics/web-search-mcp/README.md) | Продвинутый | 60–120 мин |
| 5.10 | Потоковая передача в реальном времени | Создание функциональности потоковой передачи в реальном времени | [Руководство](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Продвинутый | 60–120 мин |
| 5.11 | Поиск в реальном времени | Реализация поиска в реальном времени | [Руководство](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Продвинутый | 60–120 мин |
| 5.12 | Аутентификация Entra ID | Аутентификация с помощью Microsoft Entra ID | [Руководство](./05-AdvancedTopics/mcp-security-entra/README.md) | Средний | 60–120 мин |
| 5.13 | Интеграция с Foundry | Интеграция с Microsoft Foundry | [Руководство](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Продвинутый | 60–120 мин |
| 5.14 | Проектирование контекста | Методы эффективного проектирования контекста | [Руководство](./05-AdvancedTopics/mcp-contextengineering/README.md) | Продвинутый | 60–120 мин |
| 5.15 | Пользовательский транспорт MCP | Реализации пользовательского транспорта | [Руководство](./05-AdvancedTopics/mcp-transport/README.md) | Продвинутый | 60–120 мин |
| 5.16 | Возможности протокола | Уведомления о ходе выполнения, отмена, шаблоны ресурсов | [Руководство](./05-AdvancedTopics/mcp-protocol-features/README.md) | Продвинутый | 60–120 мин |
| 5.17 | Состязательное рассуждение мультиагентов | Два агента отстаивают противоположные позиции с помощью общих инструментов MCP; оценку проводит агент-судья | [Руководство](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Продвинутый | 60–120 мин |
| 5.18 | Размещённый агент с Foundry Toolbox | **Необязательно — требуется облако.** Размещённый агент на Python или .NET, использующий Foundry toolbox, с проверкой одобрения на стороне вызывающего, фиксацией версии и поиском инструментов; требуется Azure (платные ресурсы) | [Руководство](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Продвинутый | 60–90 мин |
| 5.19 | Бета-расширения | **По выбору.** Сравнение Skills, Server Cards и Events по этапам жизненного цикла; запуск локального тестового примера Events в режиме опроса | [Руководство](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Продвинутый | 45–60 мин |
| 5.20 | Расширение Tasks | Возвращайте задачу, а не обещание: включите её, опрашивайте, передавайте входные данные, отменяйте и возобновляйте после перезапуска (Бета-расширение); Python, C# | [Руководство](./05-AdvancedTopics/mcp-tasks/README.md) | Продвинутый | 60–75 мин |
| 5.21 | Политика шлюза | Авторизуйте запрос, который фактически перенаправляет шлюз: проверьте маршрутизацию и `Mcp-Param-*` заголовки относительно тела запроса, авторизуйте по токену, повышайте требуемые области доступа, передавайте контекст трассировки W3C и безопасно повторяйте потерянные операции записи; Python, TypeScript; политика APIM — по желанию | [Руководство](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Продвинутый | 75–90 мин |
| 5.22 | Корпоративная аутентификация (по выбору) | Кто выпустил этот токен и для кого? Сравнение делегирования пользователя и учётных данных клиента (M2M) и обмена Enterprise-Managed Authorization ID-JAG по издателю и аудитории; только локальные издатели; Python, TypeScript | [Руководство](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Продвинутый | 60–90 мин |
| 06 | Вклад сообщества | Как внести вклад в экосистему MCP | [Руководство](./06-CommunityContributions/README.md) | Средний | 20–40 мин |
| 6.1 | Обнаружение — не то же самое, что доверие | Проверка записи в реестре, фиксация определений инструментов и отделение обнаружения от разрешений | [Руководство](./06-CommunityContributions/discover-vs-trust/README.md) | Средний | 45–60 мин |
| 07 | Опыт раннего внедрения | Истории реальных внедрений | [Руководство](./07-LessonsfromEarlyAdoption/README.md) | Средний | 20–40 мин |
| 7.1 | Серверы Microsoft MCP | Примеры серверов Microsoft MCP | [Руководство](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Средний | 20–40 мин |
| 08 | Рекомендации по MCP | Производительность, отказоустойчивость, устойчивость к сбоям | [Руководство](./08-BestPractices/README.md) | Средний | 20–40 мин |
| 8.1 | Сайдкары для обеспечения надёжности | Изучение шаблонов обеспечения надёжности | [Руководство](./08-BestPractices/reliability-sidecars/README.md) | Средний | 60–120 мин |
| 8.2 | Проектирование инструментов | Проектируйте инструменты, которые модель может выбирать, а клиент — считать надёжными: структурированные результаты, ограничения схемы, зафиксированные определения | [Руководство](./08-BestPractices/tool-design/README.md) | Средний | 60–90 мин |
| 09 | Примеры использования MCP | Примеры практической реализации | [Руководство](./09-CaseStudy/README.md) | Средний | 20–40 мин |
| 9.1 | Пример использования MCP для документации | Изучение сценария сервера документации | [Руководство](./09-CaseStudy/docs-mcp/README.md) | Средний | 45–90 мин |
| 10 | Практический семинар | Создание сервера MCP с помощью Microsoft Foundry Toolkit | [Практикум](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Средний | Навигация |
| 10.1 | Модели и агенты | Изучение моделей и агентов | [Лабораторная работа 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Средний | 45–90 мин |
| 10.2 | Агент браузера | Подключение агента браузера | [Лабораторная работа 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Средний | 45–90 мин |
| 10.3 | Сервер погоды | Создание сервера погоды | [Лабораторная работа 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Средний | 45–90 мин |
| 10.4 | Рабочий процесс разработки | Автоматизация рабочего процесса с Git и редактором | [Лабораторная работа 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Средний | 45–90 мин |
| 11 | Интеграция сервера MCP с базой данных | Полный учебный курс из 13 лабораторных работ по интеграции с PostgreSQL | [Лабораторные работы](./11-MCPServerHandsOnLabs/README.md) | Продвинутый | Навигация |
| 11.1 | Введение | Обзор MCP с интеграцией базы данных и примером аналитики розничной торговли | [Лабораторная работа 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Продвинутый | По 45–90 мин |
| 11.2 | Основная архитектура | Понимание архитектуры сервера MCP, уровней базы данных и шаблонов безопасности | [Лабораторная работа 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Продвинутый | По 45–90 мин |
| 11.3 | Безопасность и мультитенантность | Безопасность на уровне строк, аутентификация и доступ к данным для нескольких арендаторов | [Лабораторная работа 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Продвинутый | По 45–90 мин |
| 11.4 | Настройка среды | Настройка среды разработки, Docker и ресурсов Azure | [Лабораторная работа 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Продвинутый | По 45–90 мин |
| 11.5 | Проектирование базы данных | Настройка PostgreSQL, проектирование схемы розничной торговли и примеры данных | [Лабораторная работа 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Продвинутый | По 45–90 мин |
| 11.6 | Реализация сервера MCP | Создание сервера с интеграцией базы данных | [Лабораторная работа 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Продвинутый | По 45–90 мин |
| 11.7 | Разработка инструментов | Создание инструментов для запросов к базе данных и интроспекции схемы | [Лабораторная работа 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Продвинутый | По 45–90 мин |
| 11.8 | Семантический поиск | Реализация векторных эмбеддингов с помощью Azure OpenAI и pgvector | [Лабораторная работа 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Продвинутый | По 45–90 мин |
| 11.9 | Тестирование и отладка | Стратегии тестирования, инструменты отладки и методы проверки | [Лабораторная работа 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Продвинутый | По 45–90 мин |
| 11.10 | Интеграция с VS Code | Настройка интеграции MCP с VS Code и использование AI Chat | [Лабораторная работа 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Продвинутый | По 45–90 мин |
| 11.11 | Стратегии развёртывания | Развёртывание с Docker, Azure Container Apps и вопросы масштабирования | [Лабораторная работа 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Продвинутый | По 45–90 мин |
| 11.11a | Две реальные реплики | **По выбору.** Выполнение одного и того же вызова на двух процессах-репликах с общим хранилищем, перезапуск одного из них, безопасный повтор и сопоставление трассировок; шаблон Azure с ограничением бюджета — по желанию | [Руководство](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Продвинутый | 45–60 мин |
| 11.12 | Мониторинг | Application Insights, ведение журналов, мониторинг производительности | [Лабораторная работа 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Продвинутый | По 45–90 мин |
| 11.13 | Рекомендации | Оптимизация производительности, усиление безопасности и советы для промышленной эксплуатации | [Лабораторная работа 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Продвинутый | По 45–90 мин |
| 12 | Инструменты | Подключение серверов MCP к хост-приложениям | [Руководство](./12-tooling/README.md) | Средний | 20–40 мин |
| 12.1 | Приложение Copilot | Использование серверов MCP в приложении Copilot | [Руководство](./12-tooling/01-copilot-app/README.md) | Средний | 45–90 мин |

## Примеры кода

Выберите пример калькулятора, чтобы начать, а затем изучите практические реализации.

### Базовые примеры калькулятора MCP

| Язык | Описание | Ссылка |
|----------|-------------|------|
| C# | Пример сервера MCP | [Просмотреть код](./03-GettingStarted/samples/csharp/README.md) |
| Java | Калькулятор MCP | [Просмотреть код](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Демо MCP | [Просмотреть код](./03-GettingStarted/samples/javascript/README.md) |
| Python | Сервер MCP | [Просмотреть код](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Пример MCP | [Просмотреть код](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Пример MCP | [Просмотреть код](./03-GettingStarted/samples/rust/README.md) |

### Продвинутые реализации MCP

| Язык | Описание | Ссылка |
|----------|-------------|------|
| C# | Расширенный пример | [Просмотреть код](./04-PracticalImplementation/samples/csharp/README.md) |
| Java со Spring | Пример приложения-контейнера | [Просмотреть код](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Расширенный пример | [Просмотреть код](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Сложная реализация | [Просмотреть код](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Пример контейнера | [Просмотреть код](./04-PracticalImplementation/samples/typescript/README.md) |

## Необходимые базовые знания

MCP — это протокол: общий набор правил обмена информацией. Узел MCP- **хост** — это приложение, которое управляет взаимодействием с моделью и создаёт MCP- **клиент** для каждого MCP- **сервера** , к которому он подключается. Каждый клиент взаимодействует ровно с одним сервером. Серверы предоставляют такие возможности, как инструменты, ресурсы и промпты. Сама модель не является клиентом MCP.

## Помощь и ресурсы

- Используйте [руководство по изучению](./study_guide.md) для наглядной схемы и рекомендуемых траекторий обучения, [глоссарий](./00-Introduction/glossary.md) для незнакомых терминов и [список изменений](./changelog.md) с обновлениями учебной программы.
- Присоединяйтесь к [Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) для обсуждения MCP или посетите [форум разработчиков Microsoft Foundry](https://aka.ms/foundry/forum) чтобы оставить отзыв о продукте или сообщить об ошибках.
- Изучите [документацию MCP](https://modelcontextprotocol.io/) и [сообщество MCP](https://modelcontextprotocol.io/community/communication).

### Поддержка нескольких языков

#### Переводы поддерживаются с помощью [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабский](../ar/README.md) | [Бенгальский](../bn/README.md) | [Болгарский](../bg/README.md) | [Бирманский (Мьянма)](../my/README.md) | [Китайский (Упрощённый)](../zh-CN/README.md) | [Китайский (Традиционный, Гонконг)](../zh-HK/README.md) | [Китайский (Традиционный, Макао)](../zh-MO/README.md) | [Китайский (Традиционный, Тайвань)](../zh-TW/README.md) | [Хорватский](../hr/README.md) | [Чешский](../cs/README.md) | [Датский](../da/README.md) | [Нидерландский](../nl/README.md) | [Эстонский](../et/README.md) | [Финский](../fi/README.md) | [Французский](../fr/README.md) | [Немецкий](../de/README.md) | [Греческий](../el/README.md) | [Иврит](../he/README.md) | [Хинди](../hi/README.md) | [Венгерский](../hu/README.md) | [Индонезийский](../id/README.md) | [Итальянский](../it/README.md) | [Японский](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерский](../km/README.md) | [Корейский](../ko/README.md) | [Литовский](../lt/README.md) | [Малайский](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхи](../mr/README.md) | [Непальский](../ne/README.md) | [Нигерийский пиджин](../pcm/README.md) | [Норвежский](../no/README.md) | [Персидский (Фарси)](../fa/README.md) | [Польский](../pl/README.md) | [Португальский (Бразилия)](../pt-BR/README.md) | [Португальский (Португалия)](../pt-PT/README.md) | [Панджаби (Гурмукхи)](../pa/README.md) | [Румынский](../ro/README.md) | [Русский](./README.md) | [Сербский (Кириллица)](../sr/README.md) | [Словацкий](../sk/README.md) | [Словенский](../sl/README.md) | [Испанский](../es/README.md) | [Суахили](../sw/README.md) | [Шведский](../sv/README.md) | [Тагальский (Филиппинский)](../tl/README.md) | [Тамильский](../ta/README.md) | [Телугу](../te/README.md) | [Тайский](../th/README.md) | [Турецкий](../tr/README.md) | [Украинский](../uk/README.md) | [Урду](../ur/README.md) | [Вьетнамский](../vi/README.md)

> **Предпочитаете клонировать репозиторий локально??**
>
> В этом репозитории есть переводы более чем на 50 языков, что значительно увеличивает размер загрузки. Чтобы клонировать репозиторий без переводов, используйте частичное извлечение:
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
> Так вы получите всё необходимое для прохождения курса, значительно сократив время загрузки.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Вклад в сообщество учащихся

Эта учебная программа становится лучше благодаря участию таких учащихся, как вы! Исправляете ли вы опечатку, предлагаете более понятное объяснение или добавляете новый пример — ваш вклад помогает другим новичкам добиться успеха.

Благодарим Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) за предоставленные примеры кода.

Процесс внесения вклада создан так, чтобы быть дружелюбным и поддерживающим. Для большинства вкладов требуется Лицензионное соглашение участника (CLA), но автоматизированные инструменты помогут вам легко пройти все этапы.

## 📜 Обучение с открытым исходным кодом

Вся эта учебная программа доступна по лицензии MIT [LICENSE](../../LICENSE), то есть вы можете свободно использовать, изменять и распространять её. Это помогает нам сделать знания о MCP доступными для разработчиков по всему миру.
## 🤝 Правила участия в проекте

Мы приветствуем участие в проекте и ваши предложения. Для большинства вкладов необходимо согласиться с
Лицензионным соглашением участника (CLA) и подтвердить, что вы имеете право предоставить нам и действительно предоставляете нам
право использовать ваш вклад. Подробности см. на странице <https://cla.opensource.microsoft.com>.

Когда вы отправите запрос на включение изменений, бот CLA автоматически определит, нужно ли вам предоставить
CLA, и добавит соответствующую информацию в запрос (например, проверку статуса или комментарий). Просто следуйте инструкциям
, которые предоставит бот. Это потребуется сделать только один раз для всех репозиториев, использующих нашу CLA.

Этот проект принял [Кодекс поведения Microsoft для проектов с открытым исходным кодом](https://opensource.microsoft.com/codeofconduct/).
Дополнительную информацию см. в разделе [Часто задаваемые вопросы о Кодексе поведения](https://opensource.microsoft.com/codeofconduct/faq/) или
свяжитесь с нами по адресу [opencode@microsoft.com](mailto:opencode@microsoft.com) если у вас есть дополнительные вопросы или замечания.

---

*Готовы начать свой путь в мире MCP? Начните с [Модуля 00 — Введение в MCP](./00-Introduction/README.md) и сделайте первые шаги в разработке с использованием протокола Model Context Protocol!*



## 🎒 Другие курсы
Наша команда создаёт и другие курсы! Загляните:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j для начинающих](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js для начинающих](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain для начинающих](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Агенты
[![AZD для начинающих](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Периферийный ИИ для начинающих](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP для начинающих](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ИИ-агенты для начинающих](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серия курсов по генеративному ИИ
[![Генеративный ИИ для начинающих](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Генеративный ИИ (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Генеративный ИИ (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Генеративный ИИ (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Основы обучения
[![Машинное обучение для начинающих](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Наука о данных для начинающих](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![ИИ для начинающих](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Кибербезопасность для начинающих](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Веб-разработка для начинающих](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Интернет вещей для начинающих](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Разработка XR для начинающих](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серия курсов о Copilot
[![Copilot для программирования в паре с ИИ](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot для C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Приключение с Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->