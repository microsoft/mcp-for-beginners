# Хто видав цей токен і для кого він призначений?

> Цей урок присвячено [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Кожен токен доступу відповідає на два запитання: хто його видав і для кого він призначений. У
цій лабораторній роботі ви паралельно випробуєте три способи отримання токена для сервера MCP
на локальних тестових даних. Потім ви перевірите видавця (`iss`), суб’єкта
(`sub`)та аудиторію (`aud`)кожного токена й побачите, як сервери відхиляють токени, які
неправильно відповідають на одне з цих запитань.

Уявіть офісну будівлю. **перепустка відвідувача** — це делегування користувачеві: на рецепції
її **перепустка для
фургона доставки** — це облікові дані клієнта: вони дають змогу автомобілю в’їхати, але за ним
нікого немає, тож він не може відчинити двері до чийогось кабінету. А **перепустка працівника** видана головним
офісом — це Enterprise-Managed Authorization (EMA): головний офіс поручається за
працівника, а місцева рецепція обмінює цей лист на перепустку на потрібний поверх. Ніхто
не використовує листа головного офісу, щоб безпосередньо відчинити двері.

Лабораторна робота охоплює два стабільні розширення авторизації, одну зміну способу, яким клієнти
знаходять метадані, і перевірки, що запобігають неправильному використанню токенів:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, стабільне)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, стабільне)
- [Виявлення сервера авторизації](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  для видавців із шляхом (SEP-2351)
- [Токени оновлення](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  які сервер авторизації може відмовитися видавати (SEP-2207)
- Перевірки видавця у відповіді авторизації
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), а також облікові дані клієнта
  для кожного видавця окремо

> [!IMPORTANT]
> Усе тут — навчальні тестові дані. Постачальник ідентифікаційних даних, сервери
> авторизації та сервери MCP — це об’єкти Python, які підписують токени одноразовими
> ключами ES256 і використовують фіксований годинник. Запити не виходять за межі процесу. Не копіюйте ці
> тестові дані у виробниче середовище. Натомість використовуйте свого постачальника ідентифікаційних даних і SDK MCP.

## Навчальні цілі

- Зобразити три потоки: делегування користувачеві за допомогою коду авторизації та PKCE,
  взаємодію між машинами (M2M) за допомогою розширення облікових даних клієнта та
  обмін твердження про ідентичність на токен доступу в EMA.
- Назвати видавця, суб’єкта й аудиторію кожного токена в кожному потоці та
  пояснити, чому токен ID, ID-JAG і токен доступу мають три
  різні аудиторії.
- Порівняти ідентичність служби з користувачем, делегованим через корпоративного
  постачальника ідентифікаційних даних (IdP).
- Виявити, коли сервер авторизації не оголошує розширення, і перейти
  до базового потоку або коректно завершити роботу.
- Сформувати URL-адреси метаданих для видавця зі шляхом у порядку, якого вимагає MCP.
- Обробити відмову сервера авторизації видати токен оновлення,
  не запитуючи ширшого доступу.
- Розрізняти три перевірки видавця: видавця в метаданих, видавця у відповіді авторизації
  та видавця токена доступу.
- Зберігати облікові дані клієнта окремо для кожного видавця сервера авторизації та реєструвати їх
  у рекомендованому порядку.

## Попередні вимоги

Прочитайте розділи OAuth у [розділі безпеки MCP](../../02-Security/README.md). Урок про
[Entra ID](../mcp-security-entra/README.md) та
[демонстрація OAuth 2.0](../mcp-oauth2-demo/README.md) показують справжнього клієнта й сервер авторизації Spring.
Для цієї лабораторної роботи вони не потрібні.

| Мова | Середовище виконання | Зафіксований SDK | Інструкції |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Рішення на Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Немає; TypeScript `6.0.3` для збирання | [Рішення на TypeScript](solution/typescript/README.md) |
| HTTP | Будь-який переглядач Markdown | Немає | [Транскрипти](#run-the-lab) |

Хмарні ресурси, облікові записи чи доступ до мережі не потрібні. Реалізація TypeScript
виконує основні перевірки контракту з тими самими локальними видавцями. Вона не повторює
всі тести Python; див. файл README.

Заплануйте від 60 до 90 хвилин.

## Учасники

| Учасник | Ідентифікатор | Роль |
| --- | --- | --- |
| Корпоративний IdP | `https://idp.example.com` | Автентифікує користувачів і видає токени ID та ID-JAG |
| Сервер авторизації MCP, орендар 1 | `https://auth.example.com/tenant1` | Видає токени доступу для обох серверів MCP. Його видавець має шлях. |
| Сервер авторизації MCP, орендар 2 | `https://auth.example.com/tenant2` | Використовується лише під час перенесення сервера нотаток |
| Сервер MCP A | `https://mcp.example.com/notes` | Інструменти для нотаток: `list_my_notes`, `create_note`, `index_stats` |
| Сервер MCP B | `https://mcp.example.com/reports` | Інструмент для звітів: `nightly_summary` |
| Користувачі | `00u-alice` (фінанси), `00u-bob` (продажі) | Корпоративна політика надає відділу фінансів права читання й запису, а відділу продажів — лише читання |

Клієнти — це `notes-desktop` (настільний застосунок, у який користувач входить),
`notes-agent` (агент ШІ, за якого поручається корпоративний IdP), і дві служби
без користувача: `notes-indexer` та `nightly-report-bot`.

## Три способи отримати токен доступу

### Делегування користувачеві за допомогою коду авторизації та PKCE

Це базовий потік MCP. Аліса користується настільним застосунком. Застосунок перенаправляє її браузер
на сервер авторизації MCP із викликом PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) і `resource`
параметром ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) із назвою
сервера MCP. Отриманий токен доступу стосується Аліси й призначений саме для цього
сервера.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

Коли `create_note` повертає результат `403 insufficient_scope`, застосунок виконує
[потік підвищення рівня доступу](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
і запитує об’єднання раніше запитаних дозволів із дозволами, які називає
виклик (SEP-2350). Див. [транскрипт 01](transcripts/01-user-delegation.md).

### Взаємодія між машинами з розширенням облікових даних клієнта

Нічне завдання не має користувача. Воно підтверджує власну ідентичність за допомогою підписаного твердження клієнта
— ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) — і використовує
цей `client_credentials` тип надання. Тут немає ні браузера, ні екрана згоди.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

Див. [транскрипт 02](transcripts/02-client-credentials.md). Тут також показано
`notes-indexer`, другу службу, яка автентифікується секретом клієнта.

### Керована підприємством авторизація

Аліса вже ввійшла в агент ШІ через IdP своєї компанії, тож агент
має її токен ID. Агент просить IdP обміняти цей токен ID на
грант авторизації JWT із твердженням про ідентичність (ID-JAG) за допомогою обміну токенів
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Потім він пред’являє
ID-JAG серверу авторизації MCP за допомогою гранту JWT пред’явника. Аліса не бачить
екрана згоди; політика IdP визначає, що агент може робити.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

Див. [транскрипт 03](transcripts/03-enterprise-managed-authorization.md). Останній
запит надсилає ID-JAG безпосередньо серверу MCP, який його відхиляє.

## Перегляньте видавця й аудиторію кожного токена

### Видавці й аудиторії під час обміну ID-JAG

Три токени, два видавці, три аудиторії. Кожен токен дійсний лише для
наступного переходу. Позначення — це справжні значення атрибутів із тестових даних, і тест
порівнює їх із токенами, переданими мережею.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- Аудиторія **токена ID**'— це клієнт єдиного входу (`notes-agent-sso`). Він підтверджує, що
  Аліса ввійшла в агент. Більше ніде він не придатний.
- Аудиторія **ID-JAG**'— це видавець сервера авторизації MCP. Специфікація EMA
  вимагає, щоб обмін токенів `audience` "**ОБОВ’ЯЗКОВО** використовував як видавця
  ідентифікатор сервера авторизації ресурсу», а `resource`, якщо він заданий,
  "**ОБОВ’ЯЗКОВО** має бути ідентифікатором ресурсу сервера MCP»
  ([розділ 4 EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Аудиторія **токена доступу**'— це сервер MCP. Сервер авторизації
  "**ОБОВ’ЯЗКОВО**" має обмежити його «сервером MCP, визначеним `resource` атрибутом
  у ID-JAG» (розділ 5.1 EMA).

Сервер MCP приймає лише `at+jwt` токени
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) від власного
сервера авторизації, де він сам є аудиторією. Саме тому він ніколи не приймає
ID-JAG, навіть попри те, що в обох токенах суб’єктом є Аліса.

### Видавці й аудиторії в контракті облікових даних клієнта

У M2M клієнт видає власне твердження, а користувачів немає взагалі.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

Розширення облікових даних клієнта вимагає, щоб `iss` і `sub` твердження були
ідентифікатором клієнта, а його `aud` значенням був ідентифікатор видавця сервера авторизації «як
єдине значення», а не URL кінцевої точки токенів
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Тестові дані відхиляють твердження, адресоване кінцевій точці токенів, а також
повторно використане твердження.

### Усі токени в лабораторній роботі

| Токен | Видавець (`iss`) | Суб’єкт (`sub`) | Аудиторія (`aud`) | Діє від імені | Перевіряє |
| --- | --- | --- | --- | --- | --- |
| Токен доступу для делегування користувачеві | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Аліса через `notes-desktop` | сервер MCP A |
| Твердження клієнта | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Нікого. Воно підтверджує ідентичність клієнта. | Сервер авторизації MCP |
| Токен доступу для облікових даних клієнта | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Сама служба | сервер MCP B |
| Токен ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Аліса входить в агент | Агент |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Аліса через `notes-agent` | сервер авторизації MCP |
| Токен доступу EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Аліса через `notes-agent` | сервер MCP A |

Токен для сервера B відхиляється сервером A, як і токен, в аудиторії якого вказано обидва
сервери, токен від орендаря 2, токен із кореневим видавцем
`https://auth.example.com`і прострочений токен. Кожен із них отримує
`401 invalid_token`.

## Ідентичність служби та делегування користувачеві

Обидва розширення дають змогу обійтися без браузера, тому їх легко сплутати. Різниця полягає в тому,
кого стосується токен. Тут `notes-indexer` використовує облікові дані клієнта, а
`notes-agent` використовує EMA для того самого сервера нотаток.

| Запитання | Облікові дані клієнта (ідентичність служби) | Керована підприємством авторизація (делегування користувачеві) |
| --- | --- | --- |
| Розширення | `io.modelcontextprotocol/oauth-client-credentials` (Стабільне) | `io.modelcontextprotocol/enterprise-managed-authorization` (Стабільне) |
| Хто запускає потік | Заплановане завдання без присутності користувача | Аліса через агента ШІ, у який вона ввійшла |
| Хто поручається за викликачем | Сам клієнт — за допомогою секрету або підписаного твердження | Корпоративний IdP — за допомогою ID-JAG про Алісу |
| Тип надання на сервері авторизації MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Перенаправлення браузера | Немає | Немає. Агент не відвідує кінцеву точку авторизації сервера MCP. |
| Токен доступу `sub` | `notes-indexer`, клієнт | `00u-alice`, користувач |
| Токен доступу `client_id` | `notes-indexer` | `notes-agent` |
| Токен доступу `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Хто обмежує області дії | Дозволи сервера авторизації для цього клієнта (`notes:read`) | Політика IdP щодо групи користувача, а потім сервер авторизації |
| `list_my_notes` (діє від імені користувача) | 403 `user_delegation_required` | 200, діючи від імені `00u-alice` |
| `index_stats` (інструмент служби) | 200, користувача немає: служба діє від власного імені | 200, діючи від імені `00u-alice` |
| Токен оновлення | Нічого. Запросіть новий токен із тими самими обліковими даними. | Нічого. Отримайте новий ID-JAG від IdP. |

Токен client credentials має значення `sub` рівне `client_id`. Сервер нотаток
сприймає це як «немає користувача» й відмовляє інструментам, які діють від його імені. Це політика сервера
в цій лабораторній роботі, а не правило розширення. Сервер сам вирішує, які
інструменти може викликати служба. Не дозволяйте клієнту з ID, що випадково збігається з ідентифікатором користувача, діяти як цей користувач; сервер авторизації в цій лабораторній роботі відмовляється
реєструвати такого клієнта.
реєструвати такого клієнта.

Політика так само діє через EMA. Боб працює у відділі продажів, тому IdP надає йому
`notes:read` лише читання. Коли `create_note` запитує `notes:write`, агент підвищує рівень доступу
але IdP усе ще дозволяє лише читання, і агент зупиняється з помилкою
`403 insufficient_scope` замість повторної спроби.

## Узгоджуйте розширення й переходьте до запасного варіанта, якщо його немає

Розширення використовуються лише за згодою: «Розширення використовуються лише за згодою й ніколи не активні за замовчуванням»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Кожна сторона вказує, що вона підтримує:

- Клієнт указує розширення в кожному запиті в
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. У
  транскриптах воно присутнє в кожному `tools/call`.
- Для EMA клієнт перевіряє метадані сервера авторизації MCP на наявність
  `urn:ietf:params:oauth:grant-profile:id-jag` у
  `authorization_grant_profiles_supported` (розділі 6 EMA), а метадані IdP — на наявність
  у `urn:ietf:params:oauth:token-type:id-jag` у
  `identity_chaining_requested_token_types_supported`.
- Для client credentials сервер авторизації вказує `client_credentials`
  у `grant_types_supported`. Сервер MCP також може оголосити розширення в
  своїх `server/discover` можливостях; розширення називає це необов’язковим, але
  рекомендованим.

Якщо одна зі сторін не підтримує розширення, «сторона, яка його підтримує, має
або повернутися до поведінки базового протоколу, або відхилити запит із
відповідною помилкою, якщо розширення є обов’язковим»
([Коректне погіршення функціональності](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
У лабораторній роботі перевіряються обидва варіанти:

| Ситуація | Дії клієнта | Доступ надано |
| --- | --- | --- |
| Сервер авторизації не оголошує профіль ID-JAG, а агент має запасний варіант | Використовує базовий потік коду авторизації. IdP не викликається. | Те саме `notes:read` що він запросив би |
| Те саме, але агент вимагає EMA | Видає помилку `ExtensionUnavailable` до надсилання будь-якого запиту на отримання токена | Нічого |
| Сервер авторизації не підтримує `client_credentials` | Видає помилку `ExtensionUnavailable`. Облікові дані не надсилаються. | Нічого |
| Сервер MCP не оголошує розширення client credentials | Усе одно працює: рішення ухвалюється на підставі метаданих сервера авторизації | `reports:read` лише |

Перехід до запасного варіанта ніколи не означає запит більшого обсягу доступу. Клієнт у запасному режимі запитує
області доступу, зазначені сервером MCP, а не будь-які області, які могло б дозволити розширення. Див.
[транскрипт 04](transcripts/04-extension-not-advertised.md).

## Знайдіть метадані видавця з шляхом

Видавець орендаря 1 має шлях: `https://auth.example.com/tenant1`. Є два
способи вставити `/.well-known/` назву в URL такого формату:

- **Вставлення в шлях** розміщує відому назву між хостом і шляхом.
- **Додавання до шляху** додає відому назву після шляху.

Для URL видавців із компонентами шляху «клієнти **ПОВИННІ** перевіряти кінцеві точки в такому
порядку пріоритетності»
([Виявлення сервера авторизації](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Метадані сервера авторизації OAuth 2.0 зі вставленням у шлях:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Виявлення OpenID Connect зі вставленням у шлях:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Виявлення OpenID Connect із додаванням до шляху:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Для видавця без шляху, як-от IdP, клієнт перевіряє
`/.well-known/oauth-authorization-server` а потім
`/.well-known/openid-configuration` у корені.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

Фікстура може надавати метадані орендаря 1 за будь-якою з трьох URL-адрес. Також вона
надає фальшиві дані в корені хоста, де вказано видавця `https://auth.example.com`
і пропонується область доступу `notes:admin` . Клієнт зупиняється на першій `200`, ніколи не
запитує URL кореня й відхиляє будь-який документ, у якого `issuer` не збігається точно з
видавцем, який він шукав. У специфікації сказано, що якщо видавці різняться,
«клієнт **НЕ ПОВИНЕН** використовувати метадані». MCP Python SDK формує такий самий
список, і тест порівнює їх. Див.
[транскрипт 05](transcripts/05-pathful-issuer-discovery.md), де перші дві
URL-адреси повертають `404`.

## Не покладайтеся на токен оновлення

Правила щодо [токенів оновлення](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) надають клієнтам дозвіл, але не гарантію. Клієнт "**МОЖЕ** додати
`offline_access` до параметра `scope` коли сервер авторизації вказує
його в `scopes_supported`, і він "**НЕ ПОВИНЕН** вважати, що токени оновлення буде
видано; сервер авторизації зберігає за собою право вирішувати». Сервери MCP "**НЕ ПОВИННІ**" вказувати
`offline_access` у своїх метаданих захищеного ресурсу.

Орендар 1 указує `offline_access` і грант `refresh_token` , але в цьому
сценарії він вирішує не видавати його. Він надає `notes:read` і не видає
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

Клієнт не повторює запит із додатковими областями доступу й не надсилає запит
на оновлення, для якого в нього немає токена. Коли термін дії токена доступу спливає, він знову проходить авторизацію
із точним набором областей доступу, який запитав спочатку. Див.
[транскрипт 06](transcripts/06-refresh-token-declined.md).

У всій лабораторній роботі діють два пов’язані правила:

- Оновлення ніколи не розширює область доступу. Запит на оновлення, у якому запитано більше, ніж було надано
  спочатку, відхиляється `invalid_scope`
  ([розділом 6 RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  токен оновлення не можна використовувати для іншого ресурсу, а кожен ротаційний токен оновлення діє лише один раз. Щоб отримати більший обсяг доступу, потрібно знову запитати дозвіл користувача.
  Щоб отримати більший обсяг доступу, потрібно знову запитати дозвіл користувача.
- Токени доступу EMA не супроводжуються токеном оновлення. Сервер авторизації
  «НЕ ПОВИНЕН повертати токен оновлення» для ID-JAG, а клієнт отримує новий
  ID-JAG після завершення терміну дії токена доступу
  ([розділ 4.4.3 ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Перевірте три різні видавці

«Видавець» фігурує в трьох окремих перевірках, кожна з яких зупиняє іншу
атаку:

| Перевірка | Порівняння | З чим порівнюється | Правило | Дії в разі невідповідності |
| --- | --- | --- | --- | --- |
| Видавець у метаданих | `issuer` у документі метаданих | Видавець, на основі якого сформовано URL | [розділ 3 RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Не використовувати метадані |
| Видавець у відповіді авторизації | `iss` у відповіді перенаправлення до вашого застосунку | Видавець, до якого ви перенаправили користувача | [розділ 2.4 RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Не обмінювати код і не показувати помилку |
| Видавець токена доступу | `iss` твердження в токені | власний сервер авторизації сервера MCP | [розділ 4 RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Друга перевірка зупиняє атаку зі змішуванням, коли зловмисний сервер авторизації
обманом змушує ваш застосунок надіслати йому код іншого сервера. Клієнти MCP "**ПОВИННІ**
застосовувати перевірку з розділу 2.4 RFC 9207 перед передаванням
коду авторизації будь-якій кінцевій точці токена» та порівнювати прості рядки
без переведення регістру чи нормалізації кінцевої скісної риски
([Перевірка відповіді авторизації](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` у відповіді | Дія клієнта |
| --- | --- | --- |
| `true` | Присутній | Порівняти із збереженим видавцем |
| `true` | Відсутній | Відхилити відповідь |
| `false` або відсутній | Присутній | Порівняти із збереженим видавцем |
| `false` або відсутній | Відсутній | Продовжити |

Тести лабораторної роботи перевіряють кожен рядок цієї таблиці на MCP Python SDK
`validate_authorization_response_iss`, а також перевіряють, що невідповідність зупиняє
клієнт до будь-якого запиту токена. У прикладі TypeScript у розділі
[Безпека MCP](../../02-Security/samples/cimd-dcr-auth/README.md) виконується така сама
перевірка в
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
«невідповідність видавця має зупинити процес до обміну токенами».

> [!WARNING]
> Твердження subject у токені не показує, хто його видав. І ID-JAG, і токен доступу
> стосуються `00u-alice`. Завжди перевіряйте `iss`, `aud`, а також `typ`
> і довіряйте лише налаштованим видавцям.

## Реєструйтеся один раз для кожного сервера авторизації

Клієнти, що підтримують усі варіанти, "**ПОВИННІ**" виконувати реєстрацію в такому порядку
([Реєстрація клієнта](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Попередньо зареєстровані дані клієнта для цього сервера авторизації.
2. Документ метаданих клієнта (CIMD), якщо сервер авторизації налаштував
   `client_id_metadata_document_supported`.
3. Динамічну реєстрацію клієнта (DCR), яка застаріла й збережена для
   зворотної сумісності.
4. Запитайте користувача.

Облікові дані належать серверу авторизації, який їх видав. Клієнти
"**ПОВИННІ** пов’язувати ці облікові дані з конкретним сервером авторизації,
який їх видав, використовуючи як ключ `issuer` ідентифікатор сервера авторизації», і
"**НЕ ПОВИННІ** повторно використовувати облікові дані клієнта, видані іншим сервером авторизації»
(та сама сторінка, прив’язування до сервера авторизації).

У [транскрипті 07](transcripts/07-client-registration.md), сервер нотаток
переходить від орендаря 1 до орендаря 2. Три настільні клієнти мають облікові дані, `notes-desktop`,
видані орендарем 1, тому жоден не надсилає їх орендарю 2:

- Клієнт CIMD використовує свій HTTPS client ID, який працює на будь-якому сервері
  авторизації з підтримкою CIMD. Він ніколи не викликає кінцеву точку реєстрації.
- Клієнту DCR, який не вказує `application_type` , відмовляють, оскільки OIDC
  трактує це як `web` а застосунок із `web` не може використовувати URI перенаправлення loopback. Клієнти DCR
  клієнти "**ПОВИННІ** указувати відповідний `application_type`".
- Клієнт DCR, який надсилає `application_type: "native"` успішно проходить реєстрацію та зберігає
  новий client ID під видавцем орендаря 2.

За допомогою DCR також не можна створити ідентифікаційні дані служби. Сервер авторизації в цій
лабораторній роботі реєструє лише публічні клієнти з грантами `authorization_code` і
`refresh_token` , а документ CIMD не може самостійно надати собі
`client_credentials`.

## Надсилайте метадані запиту, які сервер може перевірити

Кожен запит MCP у транскриптах містить `Mcp-Method` і `Mcp-Name`
заголовки поряд із тілом JSON-RPC
([Потоковий HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Фікстурний сервер MCP перевіряє токен, а потім відхиляє запит, якщо його заголовки
не узгоджуються з тілом, із HTTP-помилкою `400` і помилкою JSON-RPC `-32020`, перш ніж
виконувати будь-який інструмент. Клієнт
також надсилає версію протоколу й інформацію про клієнта в `_meta` кожному
запиті, оскільки жоден сеанс їх не зберігає.

## Запустіть лабораторну роботу

Скористайтеся [рішенням на Python](solution/python/README.md) для налаштування, а потім запустіть
демонстрацію з `solution/python`:

```powershell
python -W error demo.py
```

Демонстрація запускає вісім сценаріїв і виводить один звіт JSON. Збережені HTTP-транскрипти показують ті самі запити на дроті:
Збережені HTTP-транскрипти показують ті самі запити на дроті:

| Транскрипт | На що звернути увагу |
| --- | --- |
| [01 Делегування користувачем](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` у перенаправленні, підвищення рівня доступу до `notes:read notes:write` |
| [02 Облікові дані клієнта](transcripts/02-client-credentials.md) | Твердження клієнта, `sub` дорівнює `client_id`, `403 user_delegation_required` |
| [03 Авторизація під керуванням підприємства](transcripts/03-enterprise-managed-authorization.md) | Обмін токенів `audience`, грант JWT bearer, відхилення ID-JAG сервером MCP |
| [04 Розширення не оголошено](transcripts/04-extension-not-advertised.md) | Запит до IdP відсутній, перехід до потоку коду авторизації |
| [05 Виявлення видавця з шляхом](transcripts/05-pathful-issuer-discovery.md) | Дві `404` відповіді, а потім метадані за третьою URL-адресою |
| [06 Відхилення токена оновлення](transcripts/06-refresh-token-declined.md) | `offline_access` запитано, `notes:read` надано, повторна авторизація |
| [07 Реєстрація клієнта](transcripts/07-client-registration.md) | CIMD, відхилений запит DCR, а потім `application_type` `native` |

### Очікуваний результат

Тут звіт скорочено: деякі ключі пропущено, а кожне показане значення
точно відповідає демо. Тест перевіряє цей блок на відповідність `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## Перевірка поведінки

Виконайте з `solution/python`:

```powershell
python -W error -m pytest -q
```

Очікується 33 успішно пройдені тести. Кожен тест завершується аудитом, який читає журнал
запитів, перевіряє кожен виданий або прийнятий токен і звіряє його з
обмеженнями з конфігурації: областями дії, визначеними кожним MCP-сервером, дозволами
кожної служби та політикою IdP для кожної групи. Токен оновлення також перевіряється
на відповідність вихідному дозволу. Тож жоден тест не може пройти, якщо якийсь потік непомітно
розширює доступ, а метатест доводить, що аудит виявляє кожен тип такого розширення.

| Критерій | Тест |
| --- | --- |
| Емітенти й аудиторії на діаграмі обміну ID-JAG відповідають реальним токенам | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Емітенти й аудиторії на діаграмі контракту облікових даних клієнта відповідають реальним токенам | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Таблиця ідентифікації служби й делегування користувача відповідає тестовим даним | `test_c2_service_identity_versus_user_delegation_table` |
| Лише локальні метадані, сокети вимкнено | `test_c3_all_metadata_comes_from_local_fixtures` |
| Емітент із шляхом: вставлення, а потім додавання в порядку SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Сервер авторизації відхиляє токен оновлення, а клієнт повторно авторизується з тими самими областями дії | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Делегування користувача з PKCE та `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Три окремі аудиторії, і MCP-сервер ніколи не приймає ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Токен із неправильною аудиторією відхиляється | `test_wrong_audience_token_rejected` |
| Резервний перехід, якщо EMA не оголошено | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Облікові дані клієнта не підтримуються | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` невідповідність відхиляється до запиту токена | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Три перевірки емітента є окремими | `test_three_issuer_checks_are_distinct` |
| Оновлення ніколи не розширює область дії | `test_refresh_never_broadens_scope` |
| EMA оновлює токен за допомогою нового ID-JAG, а не токена оновлення | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Сервер авторизації відхиляє некоректні ID-JAG: неправильний `aud`, `resource`, `client_id`, `typ`, або ключ підпису, прострочений, без суб’єкта чи з областю дії, ширшою за ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP застосовує політику груп і правила аудиторій під час обміну токенів | `test_idp_enforces_policy_on_token_exchange` |
| Облікові дані клієнта залишаються в межах дозволів кожної служби | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Обидві кінцеві точки токенів відхиляють кілька методів автентифікації клієнта з HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` і `Mcp-Name` мають відповідати тілу запиту | `test_mcp_request_headers_must_match_body` |
| Облікові дані прив’язані до емітента | `test_credentials_keyed_by_issuer_after_server_moves` |
| Порядок реєстрації, CIMD і DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Провайдери MCP Python SDK працюють із тестовими даними | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Аудит виявляє розширення області дії | `test_audit_detects_each_kind_of_broadening` |
| Транскрипти й цей README відповідають тестовим даним | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Версія [TypeScript](solution/typescript/README.md) запускає тести з
тим самим аудитом. Виконайте з `solution/typescript`: запустіть `npm ci`, `npm run build`, а також
`npm test`. Вони охоплюють три аудиторії, відхилення неправильної аудиторії,
резервний перехід і його коректну відмову, невідповідність RFC 9207 `iss` і відхилений
токен оновлення, виявлення емітента зі шляхом і облікові дані, прив’язані до емітента.

## Спробуйте з реальним орендарем

Щоб повторити лабораторну роботу з реальним постачальником ідентифікаційних даних, спершу перевірте його опубліковані
метадані. Знайдіть `authorization_grant_profiles_supported` на сервері авторизації MCP і
на IdP. Якщо чогось бракує, постачальник не підтримує EMA, і ваш `identity_chaining_requested_token_types_supported`
клієнт має перейти до резервного варіанта, як у транскрипті 04. Потім порівняйте декодовані токени
з таблицею в
Кожен токен у лабораторній роботі [Кожен токен у лабораторній роботі](#every-token-in-the-lab).

> [!NOTE]
> Цю лабораторну роботу не перевіряли з Microsoft Entra ID, Okta чи будь-яким іншим
> хмарним IdP. Чи видає конкретний постачальник ID-JAG і з якими твердженнями —
> **НЕ ПЕРЕВІРЕНО** у цій роботі. Урок [Entra ID](../mcp-security-entra/README.md)
> показує робоче налаштування делегування користувача з реальним орендарем.

## Що ця лабораторна робота не перевіряє

Це виходить за межі виконаних тестів, і кожен пункт позначено як **НЕ ПЕРЕВІРЕНО**:

- Поведінка реальних постачальників ідентифікаційних даних, зокрема Microsoft Entra ID і Okta.
- Реальна мережа й TLS. Усі запити — це виклики функцій у межах одного процесу.
- Частини лабораторної роботи Python, які не повторює версія TypeScript, як-от
  тести провайдера SDK та реєстрація CIMD і DCR. Вони перелічені в README.
- Перевірка Markdown і рендеринг Mermaid у цьому README.
- Повна відповідність MCP-сервера. Тестовий сервер відповідає `tools/call` лише.
  Його об’єкт capabilities відповідає тому, який містив би результат `server/discover` ,
  але сервер не надає метод `server/discover` .
- Твердження SAML або токени оновлення IdP як суб’єкт обміну токенів.
- Керування ключами у виробничому середовищі. Тестові дані генерують тимчасові ключі під час запуску.

## Як це пов’язано з іншими уроками

- [Безпека MCP](../../02-Security/README.md) розглядає OAuth для MCP і містить
  приклад CIMD і DCR на TypeScript.
- [Entra ID](../mcp-security-entra/README.md) видає загальні токени доступу Entra
  для делегування користувача. Обмін ID-JAG там не показано.
- [Демо OAuth 2.0](../mcp-oauth2-demo/README.md) запускає сервер авторизації Spring
  з `client_credentials`. Воно передує контракту розширення
  облікових даних клієнта, наприклад аудиторії твердження клієнта.

## Походження джерел

Перевірено 2026-12-03 за наведеними нижче опублікованими сторінками. Обидва розширення
авторизації позначені як **Стабільні** в
[огляді розширень](https://modelcontextprotocol.io/extensions/overview).

### Нормативні джерела

| Тема | Джерело | Статус |
| --- | --- | --- |
| EMA: обмін токенів `audience` і `resource` (MUST), аудиторія токена доступу (MUST), виявлення через `authorization_grant_profiles_supported` | [Огляд EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Специфікація EMA від 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) розділи 4, 5.1, 6 | SEP-990, стабільна |
| Формат ID-JAG, `typ` `oauth-id-jag+jwt`, токен оновлення відсутній (SHOULD NOT), метадані IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) розділи 4.4.1, 4.4.3, 7 | Інтернет-чернетка IETF |
| Облікові дані клієнта: твердження `iss`, `sub`і `aud` (лише емітент), можливості клієнта в `_meta`, необов’язкове оголошення сервером | [Облікові дані клієнта OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [Специфікація від 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, стабільна |
| Розширення використовуються за вибором; переходьте до резервного варіанта або відхиляйте запит, якщо підтримки немає | [Огляд розширень](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Поточне |
| Порядок виявлення емітента зі шляхом (MUST), точний емітент метаданих (MUST) | [Виявлення сервера авторизації](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), токен оновлення не передбачається (MUST NOT), не в метаданих ресурсу (SHOULD NOT) | [Токени оновлення](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Підвищення рівня запитує об’єднання областей дії | [Потік авторизації з підвищенням рівня](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Перевірка `iss` відповіді авторизації (MUST), без нормалізації (MUST NOT) | [Перевірка відповіді авторизації](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Порядок реєстрації (SHOULD), `application_type` (MUST), облікові дані прив’язані до емітента (MUST) | [Реєстрація клієнта](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR застарілий |
| Оновлення не може розширювати область дії | [RFC 6749, розділ 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL-адреси метаданих і емітент збігаються | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) розділи 3.1 і 3.3 | RFC |
| Токен доступу `typ` `at+jwt` і `iss` і `aud` перевірки | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) розділ 4 | RFC |
| Обмін токенів, грант JWT bearer і твердження клієнта, PKCE, індикатори ресурсу, метадані захищеного ресурсу | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Практика лабораторної роботи, а не специфікація

- Помилка `user_delegation_required` і правило, за яким токени служб не можуть
  викликати інструменти користувача, — це політика сервера цієї лабораторної роботи.
- Політика груп IdP, дозволи областей дії для кожної служби та
  вибір сервера авторизації відхилити `offline_access` — це налаштування тестових даних.
- Повторна авторизація з тими самими областями дії після відхилення токена оновлення — безпечна
  практика, що випливає з наведеного вище MUST NOT. Специфікація не
  вказує, що клієнт має робити далі.
- Відмова від client ID, що збігається із суб’єктом користувача, відхилення повторно використаних
  тверджень і обмеження строку дії твердження до 300 секунд — це заходи
  посилення безпеки.
- `X-Fixture-User` виконує роль сеансу браузера. Реальні сервери авторизації
  використовують файли cookie та сторінку входу.

Повернутися до [Розширені теми](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->