# Протокол контексту моделі (MCP) для початківців

![MCP-for-beginners](../../translated_images/uk/mcp-beginners.2ce2b317996369ff.webp) 

[![Учасники GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Проблеми GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Запити на злиття GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Ми вітаємо запити на злиття](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Топлист MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Спостерігачі GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Форки GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Зірки GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ця навчальна програма з відкритим кодом знайомить з основами протоколу контексту моделі (MCP) на практичних прикладах різними мовами: .NET (C#), Java, TypeScript, JavaScript, Rust і Python. Вона розрахована на розробників і зосереджена на практичних методах побудови модульних, масштабованих і безпечних робочих процесів ШІ — від першого сервера, що обробляє запити, до виявлення, авторизації, тестування, розгортання, маршрутизації та масштабування.

## Чого ви навчитеся

- Пояснювати призначення MCP-хостів, клієнтів, серверів та їхні можливості.
- Пояснювати, як працює модель MCP без стану, заснована на запитах: сеанс налаштовувати не потрібно, сервери описують себе за допомогою `server/discover`, а кожен запит містить власні метадані.
- Створювати й тестувати MCP-сервер та підключати клієнт.
- Застосовувати практики безпеки в програмах MCP.
- Використовувати MCP у практичних проєктах і досліджувати просунуті шаблони.

## Швидкий старт

Знадобляться базові знання програмування, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), а також [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), до складу якого входить npm.

1. Клонуйте репозиторій і відкрийте його у VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Щоб завантажити версію без перекладів, скористайтеся інструкціями sparse-checkout у розділі [Підтримка кількох мов](#multi-language-support).
2. Установіть і зберіть [приклад TypeScript first-server](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Запустіть `npm run inspector` згідно з інструкціями до прикладу. Скористайтеся виправленим випуском Inspector 2.18.0, виберіть сучасний протокол, підключіться та викличте `add` за допомогою `1` і `2`; результат має бути `3`. У [посібнику з Inspector](./03-GettingStarted/13-mcp-inspector/README.md) описано цей інструмент і рекомендацію з безпеки версії 2.17.0.

   Якщо пакет Inspector недоступний у вашому реєстрі, дотримуйтеся [інструкцій зі збирання з джерельного коду](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), а потім виконайте цю команду з каталогу прикладу, замінивши `<inspector-cli-path>` на шлях до зібраного CLI:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Продовжте з [уроку про перший сервер](./03-GettingStarted/01-first-server/README.md) та [навчального маршруту](#your-learning-journey). Щоб скористатися іншою мовою, виберіть [приклад калькулятора](#basic-mcp-calculator-samples), наприклад [калькулятор на Python](./03-GettingStarted/samples/python/README.md).

## Версія MCP

Ця навчальна програма відповідає [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). У MCP використовуються версії протоколу, позначені датою; див. розділи [версіювання специфікації](https://modelcontextprotocol.io/specification/versioning) та [Що змінилося в MCP](./01-CoreConcepts/mcp-2026-07-28.md) для докладнішої інформації.

Версія `2026-07-28` прибирає `initialize` рукостискання та `Mcp-Session-Id` сеанс протоколу. Перш ніж викликати інструмент, відкривати сеанс не потрібно: кожен запит містить версію протоколу й можливості клієнта, а клієнт може спочатку викликати `server/discover` щоб дізнатися, що підтримує сервер. Програми й надалі можуть зберігати власний стан; просто протокол MCP не вимагає передавати його. Уроки, де навмисно зберігається старіша поведінка, позначено як застарілі.

## Поточний стан

Станом на 4 грудня 2026 року уроки та офіційні приклади в модулях 00–12 орієнтовані на MCP `2026-07-28`. Зовнішні сервери, хости й постачальники, згадані в уроках, можуть підтримувати інші редакції.

- **Автоматизовані перевірки:** Робочий процес [перевірки прикладів](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([опис](../../.github/workflows/samples-ci.yml)) успішно пройшов 60 завдань на `main` у коміті `7977ad14`; одне умовне завдання було пропущено. Перевірки охоплюють Rust, Java, JavaScript і TypeScript, .NET та Python. Деякі завдання — це спільні набори тестів, що охоплюють кілька прикладів. Подальші зміни перевіряються у відповідних запитах на злиття.
- **Чого не підтверджують перевірки:** Вони запускають офлайнове збирання й тести. Вони не виконують кожен фрагмент коду з уроків і не перевіряють роботу з реальними постачальниками моделей чи хмарних послуг, процеси входу або графічні інструменти. Перевірте вимоги кожного уроку, щоб дізнатися, для яких кроків потрібні власні облікові записи чи ресурси.
- **Докладно й історія:** У [журналі змін](./changelog.md) перелічено зміни навчальної програми за датами. У [звіті про виправлення](./REMEDIATION_REPORT.md) зафіксовано обсяг перевірки та наявні прогалини, а [звіт про аудит](./AUDIT_REPORT.md) містить історичні базові дані станом на 2 грудня.
- **Переклади:** Вручну оновлюються лише англомовні файли. Перекладені копії генеруються автоматично й можуть відставати від останніх змін англійської версії.

## Ваш навчальний маршрут

Проходьте ці етапи послідовно або скористайтеся таблицею навчальної програми, щоб вибрати тему.

1. **Зрозумійте:** Почніть із розділів [вступ](./00-Introduction/README.md) і [основні поняття](./01-CoreConcepts/README.md).
2. **Створіть:** Створіть [перший сервер](./03-GettingStarted/01-first-server/README.md), [клієнт](./03-GettingStarted/02-client/README.md), а також [клієнт LLM](./03-GettingStarted/03-llm-client/README.md). Потім дослідіть [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [потоковий HTTP](./03-GettingStarted/06-http-streaming/README.md), а також [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). За бажанням спробуйте [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) та інші [MCP-хости](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Захистіть:** Вивчіть [безпеку](./02-Security/README.md), [просту автентифікацію](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)і [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Застосуйте:** Дослідіть [тестування](./03-GettingStarted/08-testing/README.md), [розгортання](./03-GettingStarted/09-deployment/README.md), [практичну реалізацію](./04-PracticalImplementation/README.md), [найкращі практики](./08-BestPractices/README.md)та [практичні приклади](./09-CaseStudy/README.md).
5. **Поглибте знання:** Виберіть із решти [просунутих тем](./05-AdvancedTopics/README.md), [внесків спільноти](./06-CommunityContributions/README.md), [уроків з раннього впровадження](./07-LessonsfromEarlyAdoption/README.md), [практикуму](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [лабораторних робіт із базами даних](./11-MCPServerHandsOnLabs/README.md)і [інструментів](./12-tooling/README.md). За бажанням дослідіть [розширене використання сервера](./03-GettingStarted/10-advanced/README.md), [елісітацію MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)та [програми MCP](./03-GettingStarted/15-mcp-apps/README.md).

## Повна навчальна програма

Час наведено приблизно для планування; це не виміряна тривалість, і він не враховує налаштування, завантаження та підготовку хмарних ресурсів. Індекси призначені для навігації, а не позначають додаткові уроки з визначеною тривалістю. **Початковий рівень** передбачає відсутність досвіду роботи з MCP; **середній рівень** передбачає вміння створити локальний інструмент; **просунутий рівень** передбачає вміння захистити й протестувати його. Для кожного уроку наведено власні попередні вимоги.

| Модуль | Тема | Опис | Посилання | Рівень | Орієнтовний час |
|--------|-------|-------------|------|-------|----------------|
| 00 | Вступ до MCP | Огляд протоколу контексту моделі та його значення для конвеєрів ШІ | [Докладніше](./00-Introduction/README.md) | Початковий | 20–40 хв |
| 0.1 | Глосарій MCP | Прості визначення хостів, клієнтів, серверів, виявлення, авторизації та інших основних термінів | [Глосарій](./00-Introduction/glossary.md) | Початковий | Довідник |
| 01 | Пояснення основних понять | Докладне вивчення основних понять MCP | [Докладніше](./01-CoreConcepts/README.md) | Початковий | 20–40 хв |
| 1.1 | Що змінилося в MCP (2026-07-28) | Протокол без стану, платформа Extensions і вилучення функцій у поточній специфікації | [Посібник](./01-CoreConcepts/mcp-2026-07-28.md) | Початковий | 20–40 хв |
| 02 | Безпека в MCP | Загрози безпеці та найкращі практики; контрольні списки для підприємств необов’язкові | [Докладніше](./02-Security/README.md) | Початковий | 20–40 хв |
| 2.1 | Авторизація CIMD і DCR | Порівняння бажаної реєстрації CIMD із застарілим резервним варіантом DCR на захищеному MCP-сервері | [Приклад](./02-Security/samples/cimd-dcr-auth/README.md) | Просунутий | 60–120 хв |
| 03 | Початок роботи з MCP | Налаштування середовища, базові сервери/клієнти, інтеграція | [Докладніше](./03-GettingStarted/README.md) | Початковий | Навігація |
| 3.1 | Перший сервер | Створіть свій перший MCP-сервер | [Посібник](./03-GettingStarted/01-first-server/README.md) | Початковий | 45–90 хв |
| 3.2 | Перший клієнт | Розробіть базовий MCP-клієнт | [Посібник](./03-GettingStarted/02-client/README.md) | Початковий | 45–90 хв |
| 3.3 | Клієнт із LLM | Інтегруйте великі мовні моделі | [Посібник](./03-GettingStarted/03-llm-client/README.md) | Початковий | 45–90 хв |
| 3.4 | Інтеграція з VS Code | Використовуйте MCP-сервери у VS Code | [Посібник](./03-GettingStarted/04-vscode/README.md) | Початковий | 45–90 хв |
| 3.5 | Сервер stdio | Створюйте сервери з транспортом stdio | [Посібник](./03-GettingStarted/05-stdio-server/README.md) | Початковий | 45–90 хв |
| 3.6 | Потокова передача через HTTP | Реалізуйте потокову передачу HTTP у MCP | [Посібник](./03-GettingStarted/06-http-streaming/README.md) | Початковий | 45–90 хв |
| 3.7 | Microsoft Foundry Toolkit | Використовуйте Microsoft Foundry Toolkit із MCP | [Посібник](./03-GettingStarted/07-aitk/README.md) | Початковий | 45–90 хв |
| 3.8 | Тестування | Протестуйте реалізацію свого MCP-сервера | [Посібник](./03-GettingStarted/08-testing/README.md) | Середній | 45–90 хв |
| 3.9 | Розгортання | Розгорніть MCP-сервери у виробничому середовищі | [Посібник](./03-GettingStarted/09-deployment/README.md) | Середній | 60–120 хв |
| 3.10 | Розширене використання сервера | Використовуйте розширені сервери для роботи з додатковими функціями та вдосконалення архітектури | [Посібник](./03-GettingStarted/10-advanced/README.md) | Просунутий | 60–120 хв |
| 3.11 | Проста автентифікація | Розділ про автентифікацію з самого початку та RBAC | [Посібник](./03-GettingStarted/11-simple-auth/README.md) | Середній | 60–120 хв |
| 3.12 | MCP-хости | Налаштуйте Claude Desktop, Cursor, Cline та інші MCP-хости | [Посібник](./03-GettingStarted/12-mcp-hosts/README.md) | Початковий | 45–90 хв |
| 3.13 | MCP Inspector | Налагоджуйте й тестуйте MCP-сервери за допомогою інструмента Inspector | [Посібник](./03-GettingStarted/13-mcp-inspector/README.md) | Початковий | 30–45 хв |
| 3.14 | Запитайте користувача або модель (перенесено) | Залишено для старих закладок: запитайте користувача в розділі 3.18, модель — у 5.6 або 3.3 | [Що далі](./03-GettingStarted/14-sampling/README.md) | Довідник | 5 хв |
| 3.15 | Програми MCP | Створюйте програми MCP | [Посібник](./03-GettingStarted/15-mcp-apps/README.md) | Просунутий | 60–120 хв |
| 3.16 | Що таке Foundry Toolbox? | **Необов’язково — потрібна хмара.** Перелічіть інструменти в наборі інструментів Microsoft Foundry за допомогою MCP Inspector і Python; потрібен Azure (платні ресурси) | [Посібник](./03-GettingStarted/16-foundry-toolbox/README.md) | Середній | 30–45 хв |
| 3.17 | Запити без збереження стану та явні дескриптори | Виявлення, метадані, кошики, прив’язані до виклику, та дві репліки за маршрутизації за принципом round-robin; Python, TypeScript, C#, а також порти основного обміну для Java і Rust | [Посібник](./03-GettingStarted/17-stateless-core/README.md) | Середній | 45–60 хв |
| 3.18 | Багатоетапне введення користувача | Запит додаткової інформації, явна згода, захищений стан продовження та безпечні повторні спроби; режим URL надсилає запит у браузері, не розкриваючи облікових даних; Python, TypeScript, C#, а також клієнт Java з підтримкою режиму URL | [Посібник](./03-GettingStarted/18-multi-round-trip/README.md) | Середній | 45–60 хв |
| 3.19 | Підписки та події змін | Відстежуйте зміни, підтверджуйте їх, застосовуйте фільтри, повторно підписуйтеся після розриву потоку та усувайте дублікати повторних спроб за допомогою ключа операції; Python | [Посібник](./03-GettingStarted/19-subscriptions/README.md) | Середній | 30–45 хв |
| 3.20 | Перехід із версії листопадового вузла | Перевіряйте старі й нові вузли, використовуйте резервний варіант лише за дозволу й ніколи — у разі помилки авторизації, а також підтверджуйте виконану ревізію за допомогою трасування обміну; лабораторна робота з Python і картками міграції для Python, TypeScript, C#, Java і Rust | [Посібник](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Просунутий | 60–75 хв |
| 04 | Практична реалізація | SDK, налагодження, тестування, повторно використовувані шаблони запитів | [Докладніше](./04-PracticalImplementation/README.md) | Середній | 60–120 хв |
| 4.1 | Розбиття на сторінки | Обробляйте великі набори результатів за допомогою розбиття на сторінки на основі курсора | [Посібник](./04-PracticalImplementation/pagination/README.md) | Середній | 45–90 хв |
| 4.2 | Кешування | Кешуйте каталог, не надаючи спільний доступ до даних клієнтів: `ttlMs`, `cacheScope`, приватні кеші для кожного контексту авторизації та інвалідація після змін | [Посібник](./04-PracticalImplementation/caching/README.md) | Середній | 30–45 хв |
| 05 | Розширені теми MCP | Мультимодальний ШІ, масштабування, використання на підприємствах | [Докладніше](./05-AdvancedTopics/README.md) | Просунутий | Навігація |
| 5.1 | Інтеграція з Azure | Інтеграція MCP з Azure | [Посібник](./05-AdvancedTopics/mcp-integration/README.md) | Просунутий | 60–120 хв |
| 5.2 | Мультимодальність | Робота з кількома модальностями | [Посібник](./05-AdvancedTopics/mcp-multi-modality/README.md) | Просунутий | 60–120 хв |
| 5.3 | Демонстрація OAuth2 | Реалізуйте автентифікацію OAuth2 | [Посібник](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Середній | 60–120 хв |
| 5.4 | Явний контекст | Використовуйте аргументи, URI ресурсів і дескриптори, створені сервером; застарілий механізм Roots в MCP не рекомендовано використовувати `2026-07-28` | [Посібник](./05-AdvancedTopics/mcp-root-contexts/README.md) | Просунутий | 60–120 хв |
| 5.5 | Маршрутизація | Стратегії маршрутизації MCP | [Посібник](./05-AdvancedTopics/mcp-routing/README.md) | Просунутий | 60–120 хв |
| 5.6 | Виклик моделі безпосередньо | Генеруйте відповіді безпосередньо за допомогою постачальника моделей, установлюючи обмеження витрат і окремо отримуючи згоду; застарілий механізм Sampling в MCP не рекомендовано використовувати `2026-07-28` | [Посібник](./05-AdvancedTopics/mcp-sampling/README.md) | Просунутий | 60–120 хв |
| 5.7 | Масштабування | Масштабуйте реалізації MCP | [Посібник](./05-AdvancedTopics/mcp-scaling/README.md) | Просунутий | 60–120 хв |
| 5.8 | Безпека | Розширені аспекти безпеки | [Посібник](./05-AdvancedTopics/mcp-security/README.md) | Просунутий | 60–120 хв |
| 5.9 | Вебпошук | Реалізуйте можливості вебпошуку | [Посібник](./05-AdvancedTopics/web-search-mcp/README.md) | Просунутий | 60–120 хв |
| 5.10 | Потокове передавання даних у реальному часі | Створюйте функції потокового передавання даних у реальному часі | [Посібник](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Просунутий | 60–120 хв |
| 5.11 | Пошук у реальному часі | Реалізуйте пошук у реальному часі | [Посібник](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Просунутий | 60–120 хв |
| 5.12 | Автентифікація Entra ID | Автентифікація за допомогою Microsoft Entra ID | [Посібник](./05-AdvancedTopics/mcp-security-entra/README.md) | Середній | 60–120 хв |
| 5.13 | Інтеграція з Foundry | Інтеграція з Microsoft Foundry | [Посібник](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Просунутий | 60–120 хв |
| 5.14 | Інженерія контексту | Методи ефективної інженерії контексту | [Посібник](./05-AdvancedTopics/mcp-contextengineering/README.md) | Просунутий | 60–120 хв |
| 5.15 | Спеціальний транспорт MCP | Реалізації спеціального транспорту | [Посібник](./05-AdvancedTopics/mcp-transport/README.md) | Просунутий | 60–120 хв |
| 5.16 | Функції протоколу | Сповіщення про перебіг виконання, скасування, шаблони ресурсів | [Посібник](./05-AdvancedTopics/mcp-protocol-features/README.md) | Просунутий | 60–120 хв |
| 5.17 | Змагальне міркування мультиагентних систем | Два агенти відстоюють протилежні позиції, використовуючи спільні інструменти MCP; оцінювання виконує агент-суддя | [Посібник](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Просунутий | 60–120 хв |
| 5.18 | Розміщений агент із набором інструментів Foundry | **Необов’язково — потрібна хмара.** Розміщений агент на Python або .NET, що використовує набір інструментів Foundry, із перевіркою схвалення на стороні виклику, фіксацією версії та пошуком інструментів; потрібен Azure (платні ресурси) | [Посібник](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Просунутий | 60–90 хв |
| 5.19 | Бета-розширення | **За вибором.** Порівняйте Skills, Server Cards і Events за етапами життєвого циклу; запустіть локальний приклад Events у режимі опитування | [Посібник](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Просунутий | 45–60 хв |
| 5.20 | Розширення Tasks | Поверніть завдання, а не обіцянку: увімкніть функцію, опитуйте стан, надайте вхідні дані, скасуйте та відновіть роботу після перезапуску (Бета-розширення); Python, C# | [Посібник](./05-AdvancedTopics/mcp-tasks/README.md) | Просунутий | 60–75 хв |
| 5.21 | Політика шлюзу | Авторизуйте запит, який фактично пересилає шлюз: перевіряйте маршрутизацію та `Mcp-Param-*` заголовки відповідно до тіла запиту, авторизуйте за токеном, запитуйте додаткові дозволи, передавайте контекст трасування W3C і безпечно повторюйте спроби втрачених операцій запису; Python, TypeScript; політика APIM — необов’язково | [Посібник](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Просунутий | 75–90 хв |
| 5.22 | Автентифікація для підприємств (за вибором) | Хто видав цей токен і для кого? Порівняйте делегування користувача, облікові дані клієнта (M2M) та обмін Enterprise-Managed Authorization ID-JAG за видавцем і аудиторією; лише з локальними видавцями; Python, TypeScript | [Посібник](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Просунутий | 60–90 хв |
| 06 | Внески спільноти | Як долучитися до екосистеми MCP | [Посібник](./06-CommunityContributions/README.md) | Середній | 20–40 хв |
| 6.1 | Виявлення — це не те саме, що довіра | Перевіряйте записи в реєстрі, фіксуйте визначення інструментів і відокремлюйте виявлення від надання дозволів | [Посібник](./06-CommunityContributions/discover-vs-trust/README.md) | Середній | 45–60 хв |
| 07 | Висновки з раннього впровадження | Історії практичної реалізації | [Посібник](./07-LessonsfromEarlyAdoption/README.md) | Середній | 20–40 хв |
| 7.1 | Сервери Microsoft MCP | Ознайомтеся з прикладами серверів Microsoft MCP | [Посібник](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Середній | 20–40 хв |
| 08 | Рекомендації з MCP | Продуктивність, стійкість до збоїв, відмовостійкість | [Посібник](./08-BestPractices/README.md) | Середній | 20–40 хв |
| 8.1 | Допоміжні компоненти для надійності | Ознайомтеся зі схемами забезпечення надійності | [Посібник](./08-BestPractices/reliability-sidecars/README.md) | Середній | 60–120 хв |
| 8.2 | Проєктування інструментів | Проєктуйте інструменти, які модель може вибрати, а клієнт — використовувати з довірою: структуровані результати, обмеження схем і зафіксовані визначення | [Посібник](./08-BestPractices/tool-design/README.md) | Середній | 60–90 хв |
| 09 | Практичні приклади MCP | Приклади практичної реалізації | [Посібник](./09-CaseStudy/README.md) | Середній | 20–40 хв |
| 9.1 | Практичний приклад MCP для документації | Ознайомтеся зі сценарієм сервера документації | [Посібник](./09-CaseStudy/docs-mcp/README.md) | Середній | 45–90 хв |
| 10 | Практичний семінар | Створення сервера MCP за допомогою набору інструментів Microsoft Foundry | [Практичний семінар](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Середній | Навігація |
| 10.1 | Моделі й агенти | Ознайомтеся з моделями й агентами | [Лабораторна робота 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Середній | 45–90 хв |
| 10.2 | Агент браузера | Підключення агента браузера | [Лабораторна робота 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Середній | 45–90 хв |
| 10.3 | Сервер погоди | Створення сервера погоди | [Лабораторна робота 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Середній | 45–90 хв |
| 10.4 | Робочий процес розробки | Автоматизація робочого процесу Git і редактора | [Лабораторна робота 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Середній | 45–90 хв |
| 11 | Інтеграція сервера MCP з базою даних | Комплексний практичний навчальний курс із 13 лабораторних робіт з інтеграції PostgreSQL | [Лабораторні роботи](./11-MCPServerHandsOnLabs/README.md) | Просунутий | Навігація |
| 11.1 | Вступ | Огляд MCP з інтеграцією баз даних і сценарієм роздрібної аналітики | [Лабораторна робота 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Просунутий | по 45–90 хв |
| 11.2 | Базова архітектура | Розуміння архітектури сервера MCP, рівнів бази даних і схем безпеки | [Лабораторна робота 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Просунутий | по 45–90 хв |
| 11.3 | Безпека та багатокористувацька архітектура | Безпека на рівні рядків, автентифікація та доступ до даних із кількома клієнтами | [Лабораторна робота 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Просунутий | по 45–90 хв |
| 11.4 | Налаштування середовища | Налаштування середовища розробки, Docker і ресурсів Azure | [Лабораторна робота 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Просунутий | по 45–90 хв |
| 11.5 | Проєктування бази даних | Налаштування PostgreSQL, проєктування схеми роздрібної торгівлі та приклади даних | [Лабораторна робота 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Просунутий | по 45–90 хв |
| 11.6 | Реалізація сервера MCP | Створення сервера з інтеграцією бази даних | [Лабораторна робота 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Просунутий | по 45–90 хв |
| 11.7 | Розробка інструментів | Створення інструментів запитів до бази даних та інтроспекції схеми | [Лабораторна робота 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Просунутий | по 45–90 хв |
| 11.8 | Семантичний пошук | Реалізація векторних вбудовувань за допомогою Azure OpenAI і pgvector | [Лабораторна робота 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Просунутий | по 45–90 хв |
| 11.9 | Тестування та налагодження | Стратегії тестування, інструменти налагодження та методи перевірки | [Лабораторна робота 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Просунутий | по 45–90 хв |
| 11.10 | Інтеграція з VS Code | Налаштування інтеграції MCP у VS Code та використання чату ШІ | [Лабораторна робота 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Просунутий | по 45–90 хв |
| 11.11 | Стратегії розгортання | Розгортання Docker, Azure Container Apps і міркування щодо масштабування | [Лабораторна робота 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Просунутий | по 45–90 хв |
| 11.11a | Дві реальні репліки | **За вибором.** Виконайте той самий виклик у двох процесах-репліках зі спільним сховищем, перезапустіть один із них, безпечно повторіть спробу й зіставте трасування; шаблон Azure з обмеженням бюджету — необов’язково | [Посібник](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Просунутий | 45–60 хв |
| 11.12 | Моніторинг | Application Insights, ведення журналу, моніторинг продуктивності | [Лабораторна робота 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Просунутий | по 45–90 хв |
| 11.13 | Рекомендації | Оптимізація продуктивності, посилення безпеки та поради для робочого середовища | [Лабораторна робота 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Просунутий | по 45–90 хв |
| 12 | Інструментарій | Підключення серверів MCP до застосунків-хостів | [Посібник](./12-tooling/README.md) | Середній | 20–40 хв |
| 12.1 | Застосунок Copilot | Використовуйте сервери MCP у застосунку Copilot | [Посібник](./12-tooling/01-copilot-app/README.md) | Середній | 45–90 хв |

## Проєкти з прикладами коду

Щоб почати, виберіть приклад калькулятора, а потім ознайомтеся з практичними реалізаціями.

### Базові приклади калькулятора MCP

| Мова | Опис | Посилання |
|----------|-------------|------|
| C# | Приклад сервера MCP | [Переглянути код](./03-GettingStarted/samples/csharp/README.md) |
| Java | Калькулятор MCP | [Переглянути код](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Демо MCP | [Переглянути код](./03-GettingStarted/samples/javascript/README.md) |
| Python | Сервер MCP | [Переглянути код](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Приклад MCP | [Переглянути код](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Приклад MCP | [Переглянути код](./03-GettingStarted/samples/rust/README.md) |

### Розширені реалізації MCP

| Мова | Опис | Посилання |
|----------|-------------|------|
| C# | Розширений приклад | [Переглянути код](./04-PracticalImplementation/samples/csharp/README.md) |
| Java із Spring | Приклад контейнерного застосунку | [Переглянути код](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Розширений приклад | [Переглянути код](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Складна реалізація | [Переглянути код](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Приклад контейнера | [Переглянути код](./04-PracticalImplementation/samples/typescript/README.md) |

## Необхідні базові знання

MCP — це протокол: спільний набір правил для обміну інформацією. MCP- **хост** — це застосунок, який керує взаємодією з моделлю та створює MCP- **клієнта** для кожного MCP- **сервера** до якого він підключається. Кожен клієнт взаємодіє рівно з одним сервером. Сервери надають такі можливості, як інструменти, ресурси та підказки. Сама модель не є MCP-клієнтом.

## Допомога та ресурси

- Скористайтеся [навчальним посібником](./study_guide.md) для візуальної схеми та рекомендованих навчальних маршрутів, [глосарієм](./00-Introduction/glossary.md) для незнайомих термінів і [журналом змін](./changelog.md) для ознайомлення з оновленнями навчальної програми.
- Приєднуйтеся до [Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) для обговорення MCP або відвідайте [форум розробників Microsoft Foundry](https://aka.ms/foundry/forum) щоб залишити відгук про продукт і повідомити про помилки.
- Ознайомтеся з [документацією MCP](https://modelcontextprotocol.io/) та [спільнотою MCP](https://modelcontextprotocol.io/community/communication).

### Підтримка багатьох мов

#### Переклади, які підтримуються за допомогою [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабська](../ar/README.md) | [Бенгальська](../bn/README.md) | [Болгарська](../bg/README.md) | [Бірманська (М'янма)](../my/README.md) | [Китайська (Спрощена)](../zh-CN/README.md) | [Китайська (Традиційна, Гонконг)](../zh-HK/README.md) | [Китайська (Традиційна, Макао)](../zh-MO/README.md) | [Китайська (Традиційна, Тайвань)](../zh-TW/README.md) | [Хорватська](../hr/README.md) | [Чеська](../cs/README.md) | [Данська](../da/README.md) | [Нідерландська](../nl/README.md) | [Естонська](../et/README.md) | [Фінська](../fi/README.md) | [Французька](../fr/README.md) | [Німецька](../de/README.md) | [Грецька](../el/README.md) | [Іврит](../he/README.md) | [Гінді](../hi/README.md) | [Угорська](../hu/README.md) | [Індонезійська](../id/README.md) | [Італійська](../it/README.md) | [Японська](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерська](../km/README.md) | [Корейська](../ko/README.md) | [Литовська](../lt/README.md) | [Малайська](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхі](../mr/README.md) | [Непальська](../ne/README.md) | [Нігерійський піджин](../pcm/README.md) | [Норвезька](../no/README.md) | [Перська (Фарсі)](../fa/README.md) | [Польська](../pl/README.md) | [Португальська (Бразилія)](../pt-BR/README.md) | [Португальська (Португалія)](../pt-PT/README.md) | [Панджабі (Гурмукхі)](../pa/README.md) | [Румунська](../ro/README.md) | [Російська](../ru/README.md) | [Сербська (Кирилиця)](../sr/README.md) | [Словацька](../sk/README.md) | [Словенська](../sl/README.md) | [Іспанська](../es/README.md) | [Суахілі](../sw/README.md) | [Шведська](../sv/README.md) | [Тагальська (Філіппінська)](../tl/README.md) | [Тамільська](../ta/README.md) | [Телугу](../te/README.md) | [Тайська](../th/README.md) | [Турецька](../tr/README.md) | [Українська](./README.md) | [Урду](../ur/README.md) | [В'єтнамська](../vi/README.md)

> **Клонувати локально?**
>
> У цьому репозиторії є переклади понад 50 мовами, що значно збільшує розмір завантаження. Щоб клонувати репозиторій без перекладів, скористайтеся вибірковим отриманням:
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
> Так ви отримаєте все необхідне для проходження курсу, значно швидше завантаживши файли.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Внесок у навчальну спільноту

Завдяки внескам таких учнів, як ви, ця навчальна програма стає кращою! Ваші внески допомагають іншим початківцям досягти успіху — чи то виправлення друкарської помилки, пропозиція зрозумілішого пояснення або додавання нового прикладу.

Дякуємо Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) за внесок у вигляді прикладів коду.

Ми прагнемо зробити процес внесення змін привітним і зручним. Для більшості внесків потрібна Ліцензійна угода учасника (CLA), але автоматизовані інструменти допоможуть вам легко пройти цей процес.

## 📜 Відкрите навчання

Уся ця навчальна програма доступна за ліцензією MIT [ЛІЦЕНЗІЯ](../../LICENSE), а отже, ви можете вільно використовувати, змінювати та поширювати її. Це сприяє нашій місії зробити знання про MCP доступними для розробників у всьому світі.
## 🤝 Правила участі

Цей проєкт вітає внески та пропозиції. Для більшості внесків необхідно погодитися з
Ліцензійною угодою учасника (CLA) , у якій ви заявляєте, що маєте право надати нам і справді надаєте
права на використання вашого внеску. Докладніше дивіться тут <https://cla.opensource.microsoft.com>.

Коли ви надсилаєте запит на злиття, бот CLA автоматично визначить, чи потрібно вам надати
CLA, і належним чином позначить запит на злиття (наприклад, перевіркою статусу чи коментарем). Просто дотримуйтеся інструкцій
бота. Це потрібно зробити лише один раз для всіх репозиторіїв, у яких використовується наша CLA.

У цьому проєкті діє [Кодекс поведінки Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Докладнішу інформацію дивіться в розділі [Поширені запитання про Кодекс поведінки](https://opensource.microsoft.com/codeofconduct/faq/) або
напишіть [opencode@microsoft.com](mailto:opencode@microsoft.com) якщо у вас є додаткові запитання чи коментарі.

---

*Готові розпочати свою подорож у світ MCP? Почніть із [Модуля 00 — Вступ до MCP](./00-Introduction/README.md) і зробіть перші кроки у світі розробки з Model Context Protocol!*



## 🎒 Інші курси
Наша команда створює й інші курси! Перегляньте:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j для початківців](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js для початківців](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain для початківців](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Агенти
[![AZD для початківців](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ШІ на периферії для початківців](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP для початківців](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ШІ-агенти для початківців](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серія про генеративний ШІ
[![Генеративний ШІ для початківців](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Генеративний ШІ (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Генеративний ШІ (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Генеративний ШІ (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Основи навчання
[![Машинне навчання для початківців](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Наука про дані для початківців](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![ШІ для початківців](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Кібербезпека для початківців](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Веброзробка для початківців](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Інтернет речей для початківців](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Розробка XR для початківців](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Серія про Copilot
[![Copilot для парного програмування з ШІ](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot для C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Пригоди з Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->