# Порівняння навичок, карток серверів і подій

> Цей урок відповідає [Специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Навички, картки серверів і події — офіційні розширення MCP. Усі три перебувають
у **бета-версії**: "Реальне використання вітається. Про критичні зміни буде повідомлено.» Кожне
з них легко сплутати з чимось іншим, і жодне не дає дозволу
на виконання будь-яких дій. На цій сторінці описано, що стандартизує кожне з них, як
працює відповідний потік і чого він не підтверджує.

Уявіть готель. Навичка — це роздрукована інструкція, яку вам дає
працівник стійки реєстрації, із позначкою стійки, що її видала. Картка сервера — це вивіска
зовні. Подія — це дзвінок із рецепції до вашого номера, коли прибуває посилка. Ви б
прочитали інструкцію, перш ніж діяти за нею, звірили вивіску з людиною за
стійкою, а потім самі вирішили, чи спускатися по посилку.

За замовчуванням розширення вимкнені. Сервер повідомляє про розширення в
`server/discover`, і клієнт використовує його лише після того, як явно його вмикає та бачить це
У Python SDK, зафіксованому в цій лабораторній роботі, `mcp==2.3.0`, немає вбудованої
підтримки жодного з трьох: пошук у його вихідному коді не знаходить ані `skills/list`,
`skills/get`, `events/list`, `events/poll`, ані `server-card`. Саме тому
єдина частина цієї сторінки, яку можна запустити, — додатковий варіант із карткою сервера, реалізований у лабораторній роботі
вручну.

## Коротко

| | Навички | Картки серверів | Події |
| --- | --- | --- | --- |
| **Розширення** | `io.modelcontextprotocol/skills` | Картка сервера MCP, тип медіаданих `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Стадія** | Бета-версія, цільова стадія ще не визначена | Бета-версія, цільова стадія ще не визначена | Бета-версія, цільова стадія ще не визначена |
| **Позначка бета-версії на сторінці огляду розширень від** | 2026-10-29 (специфікація також перейшла до цієї стадії `specification/beta/` того дня) | 2026-10-29 | 2026-11-20 (специфікацію додано зі стадією бета-версії 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), остаточний. Створено 2026-04-23, об’єднано 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), остаточний. Створено 2026-01-21, об’єднано 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), остаточний. Створено 2026-10-05, об’єднано 2026-11-19. |
| **Що стандартизує** | Надання навичок агента через MCP: `skills/list`, `skills/get`, необов’язкове `resources/directory/read`, а також запис навички з метаданими на початку та маніфестом контрольних сум файлів. Файли читають за допомогою `resources/read`. | Документ JSON, який описує ідентифікаційні дані й параметри підключення одного сервера до встановлення з’єднання; його знаходять через каталог ШІ за адресою `/.well-known/ai-catalog.json` | Підписка на події в upstream-системі з аргументами: `events/list`, а потім опитування (`events/poll`), надсилання (`events/stream`), або доставка через вебхук (`events/subscribe`) із курсором, який можна використовувати для відновлення |
| **Хто надає** | Підключений сервер MCP через ваше з’єднання MCP | Оператор сервера за HTTP-адресою. Каталог може містити посилання на картки в інших доменах. | Підключений сервер MCP, який з’єднується із зовнішньою системою, наприклад поштою чи системою обробки інцидентів |
| **Коли ви це читаєте** | Після того, як `server/discover` оголосить про розширення, коли хост формує список навичок або модель чи користувач вибирає навичку | Перед підключенням до віддаленого HTTP-сервера, наприклад для налаштування з’єднання | Після того, як `server/discover` оголосить про розширення: під час підписки та щоразу, коли надходить подія |
| **Чого це не підтверджує** | Що навичка безпечна або написана тим, за кого ви її маєте. Контрольні суми підтверджують, що файл відповідає запису, а не те, що можна довіряти файлу чи запису. Ім’я навички не підтверджує авторство чи схвалення. | Нічого авторитетного. Клієнти НЕ МАЮТЬ вважати вміст картки авторитетним джерелом для рішень щодо безпеки чи контролю доступу. Підтримка розширення може відрізнятися для різних користувачів. У картці не перелічено інструменти. | Що дані корисного навантаження правдиві чи безпечні. Дані корисного навантаження не можна вважати довіреними, як і результати інструментів. Отримання події ніколи не дає агенту дозволу діяти. |
| **Не те саме, що** | Навички постачальника, наприклад [навички в агентах Microsoft Foundry (попередня версія)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), які ви створюєте й версіонуєте в межах цього продукту. Локальні навички файлової системи, яким хости НЕ МАЮТЬ дозволяти імітувати навички, надані через MCP. Інструмент, який виконується на сервері, а не дає вказівки моделі. | Реєстр `server.json`, до якого видавець надсилає дані в MCP Registry у межах автентифікованого простору імен. `server/discover`, який є динамічним і діє для кожного з’єднання. Каталог інструментів, якими вам дозволено користуватися, для конкретного користувача. | `notifications/tools/list_changed` та решта `list_changed` сімейства, що лише повідомляють про зміну списку й не містять аргументів, даних корисного навантаження чи курсора. `notifications/resources/updated`. Завдання, які відстежують операцію, самостійно ініційовану клієнтом. |
| **Підтримка в `mcp==2.3.0`** | Немає | Немає. У цій лабораторній роботі картки завантажуються й перевіряються власним кодом. | Немає |
| **У цій лабораторній роботі** | Порівнюється, але не запускається | Додатковий варіант із [бета-версією](README.md#elective-check-a-server-card-against-serverdiscover) | Порівнюється, але не запускається |

Поруч наведено записи реєстру, картку сервера, `server/discover`і `tools/list`
для порівняння дивіться
[Чотири способи дізнатися про сервер](README.md#four-ways-to-learn-about-a-server).

## Виявлення навичок, прив’язане до джерела

Ідентифікатор навички — це пара, що складається з мітки, яку хост надає серверу, який її передав,
та URI навички. Два сервери можуть надавати обидва
`skill://refunds/SKILL.md`, і це будуть дві не пов’язані між собою навички.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Сервер оголошує `resources` і `io.modelcontextprotocol/skills` у
   `server/discover`Клієнти викликають `skills/list` і `skills/get` лише після того, як
   побачать це оголошення.
2. `skills/list` повертає метадані на початку кожної навички та повний маніфест
   її файлів із дайджестами SHA-256 і розмірами. Якщо хост має лише URI,
   `skills/get` повертає лише цей запис. Для невідомого URI повертається `-32602`.
3. Коли хост читає файл зі списку, він МАЄ перевірити розмір і дайджест та
   НЕ МАЄ використовувати вміст, що не відповідає їм. Він також МАЄ порівняти
   `SKILL.md` метадані на початку із записом.
4. Хости МАЮТЬ позначати вміст навички вихідним сервером у момент, коли він
   потрапляє в контекст моделі, і МАЮТЬ ідентифікувати сервери за міткою, призначеною хостом,
   а не за `serverInfo.name`.
5. Якщо хост зберігає схвалення, він МАЄ прив’язати його до кожного `uri` і
   `digest` у записі. Якщо набір відрізняється, схвалення відкликається, і
   хост МАЄ знову запитати дозвіл перед завантаженням або виконанням.

Виявлення — це не дозвіл. Хости МАЮТЬ вважати вміст навичок недовіреним вхідним
даними й НЕ МАЮТЬ надавати йому вищий рівень авторитетності, ніж іншому контексту. Виконання коду на боці хоста
та поле `allowed-tools` потребують явного схвалення для кожної навички. Специфікація
дозволяє хостам вимагати схвалення перед самим завантаженням; у цій лабораторній роботі рекомендується
так робити й повторно запитувати дозвіл щоразу, коли змінюється маніфест.

Додатковий варіант із [навичками](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
перевіряє кожен пронумерований крок за збереженими знімками в
`SkillsElectiveTests` у
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
У цій лабораторній роботі немає активного `skills/list` сервера.

## Отримання загальнодоступної картки сервера

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Клієнтам, які виконують виявлення на рівні домену, СЛІД спробувати
   `/.well-known/ai-catalog.json`.
2. Запис картки сервера містить `identifier`, поле `type` з
   `application/mcp-server-card+json`і рівно одне з полів `url` або `data`.
3. Клієнту СЛІД надсилати `Accept: application/mcp-server-card+json` під час отримання
   картки. Сервер МОЖЕ розмістити свою картку за адресою
   `<streamable-http-url>/server-card`.
4. У виробничому середовищі картки мають бути доступні через HTTPS. HTTP призначений лише для локальної розробки,
   саме тому в додатковому варіанті використовується `127.0.0.1`.
5. Клієнтам СЛІД звіряти твердження картки з активним з’єднанням і
   надавати перевагу значенням під час виконання, якщо вони відрізняються. Клієнти НЕ МАЮТЬ вважати вміст картки
   авторитетним джерелом для рішень щодо безпеки чи контролю доступу.

Виявлення — це не дозвіл. Картка є загальнодоступним попереднім описом. Вона
не перелічує інструменти, не прив’язана до користувача, а підтримка розширення
узгоджується в `server/discover`.

## Доставка подій із зовнішніх систем

У цій послідовності показано доставку через опитування. Надсилання та доставка через вебхук використовують ту саму
форму запису події.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Клієнт НЕ МАЄ надсилати запити `events/*` до сервера, який не
   оголосив про розширення.
2. `events/list` описує кожен тип події. Клієнт підписується, указуючи ім’я
   й аргументи, а `null` курсор означає «почати відтепер».
3. Кожна подія має форму `{eventId, name, timestamp, data, cursor}`. Клієнт
   зберігає курсор і відновлює роботу з нього.
4. `truncated: true` означає, що деякі події могли бути пропущені. Клієнтам СЛІД вважати
   це прогалиною та зберігати новий курсор.
5. До даних корисного навантаження МАЮТЬ ставитися з такою ж обережністю, як до результатів інструментів, а
   клієнтам СЛІД очищати їх або ізолювати перед передаванням моделі.

Виявлення — це не дозвіл. Отримання події не дає агенту дозволу
діяти. Його подальші виклики інструментів проходять звичайну авторизацію MCP, а в
хості на кшталт цього з лабораторної роботи — через той самий шлюз схвалення інструментів.

> [!NOTE]
> Ці три потоки перебувають у бета-версії й є необов’язковими. Вони не потрібні, щоб завершити
> лабораторну роботу. Перевірте [огляд розширень](https://modelcontextprotocol.io/extensions/overview)
> щоб дізнатися про їхню поточну стадію, перш ніж покладатися на будь-яке з них.

## Походження джерел

Стадії та дати стадій:

- [Огляд розширень](https://modelcontextprotocol.io/extensions/overview),
  джерело кожної позначки стадії та опис бета-версії. В історії цього документа
  `modelcontextprotocol/modelcontextprotocol` зафіксовано позначки:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29 — навички та картки серверів
  ;) і `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20 — події).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  «Перевести специфікацію навичок на стадію специфікації/бета-версії/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  «Додати специфікацію розширення подій у бета-версії», 2026-11-19.
- Дати запитів на злиття SEP взято з GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  і [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Потоки та правила:

- Навички:
  [огляд](https://modelcontextprotocol.io/extensions/skills/overview) і
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (узгодження можливостей, рядки 35–67; URI навичок, рядки 196–205; цілісність, рядки 476–512;
  міркування щодо безпеки, рядки 921–958).
- Картки серверів:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) і
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI well-known, рядки 20–31; записи каталогу, рядки 33–43; потік клієнта, рядки 102–126;
  узгодженість, рядки 146–179; розміщення, рядки 181–200; безпека транспортного рівня,
  рядки 287–290).
- Події:
  [огляд](https://modelcontextprotocol.io/extensions/events/overview) і
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (вступ, рядки 11–17; резервний варіант, рядок 78; курсор опитування, рядок 281; прогалини, рядок 689;
  недовірені дані корисного навантаження, рядки 823–831; авторизація, рядки 837–843).
- Навички постачальника:
  [Використання навичок з агентами Microsoft Foundry (попередня версія)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Можливість цієї функції використовувати навички, надані через MCP, НЕ ПЕРЕВІРЕНО.
- Підтримка SDK: пошук у встановленому `mcp==2.3.0` пакеті за назвами методів
  і наведеними вище ідентифікаторами розширень не дав результатів.

Повернутися до [лабораторної роботи](README.md) або до [внесків спільноти](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->