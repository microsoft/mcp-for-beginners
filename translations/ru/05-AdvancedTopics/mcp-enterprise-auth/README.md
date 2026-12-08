# Кто выдал этот токен и для кого он предназначен?

> Этот урок посвящён [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Каждый токен доступа отвечает на два вопроса: кто его выдал и для кого он
предназначен. В этой лабораторной работе вы параллельно рассмотрите три способа
получения токена для сервера MCP на локальных тестовых примерах. Затем вы изучите издателя каждого токена (`iss`), субъекта
(`sub`) и аудиторию (`aud`), а также увидите, как серверы отклоняют токены с
неверным ответом на любой из этих вопросов.

Представьте офисное здание. **Пропуск посетителя** — это делегирование прав пользователя: стойка регистрации
выдаёт его одному гостю для одного этажа после того, как гость войдёт в систему. **Пропуск для
фургона доставки** — это учётные данные клиента: они позволяют въехать автомобилю, но за рулём
нет человека, поэтому он не может открыть чей-либо офис. **Пропуск сотрудника**, выданный
головным офисом, — это авторизация под управлением предприятия (EMA): головной офис подтверждает личность
сотрудника, а местная стойка регистрации обменивает это письмо на пропуск на этаж. Никто
не использует письмо головного офиса, чтобы напрямую открыть дверь.

В лабораторной работе рассматриваются два стабильных расширения авторизации, одно изменение способа, которым клиенты
находят метаданные, и проверки, защищающие от неправомерного использования токенов:

- [Авторизация под управлением предприятия](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, стабильное)
- [Учётные данные клиента OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, стабильное)
- [Обнаружение сервера авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  для издателей с путём (SEP-2351)
- [Токены обновления](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  которые сервер авторизации может отказаться выдавать (SEP-2207)
- Проверки издателя в ответе авторизации
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), а также учётные данные клиента,
  хранящиеся отдельно для каждого издателя

> [!IMPORTANT]
> Всё приведённое здесь — учебные тестовые примеры. Поставщик удостоверений, серверы
> авторизации и серверы MCP — объекты Python, которые подписывают токены одноразовыми
> ключами ES256 и используют фиксированные часы. Запросы не покидают процесс. Не копируйте
> тестовые примеры в рабочую среду. Вместо этого используйте своего поставщика удостоверений и SDK MCP.

## Цели обучения

- Изобразить три потока: делегирование прав пользователя с кодом авторизации и PKCE,
  взаимодействие между машинами (M2M) с расширением учётных данных клиента и
  обмен удостоверения личности на токен доступа в EMA.
- Назвать издателя, субъекта и аудиторию каждого токена в каждом потоке и
  объяснить, почему у токена ID, ID-JAG и токена доступа три
  разные аудитории.
- Сравнить удостоверение службы с пользователем, чьи права делегированы через корпоративного
  поставщика удостоверений (IdP).
- Определить, когда сервер авторизации не объявляет расширение, и перейти
  к базовому потоку или корректно завершить работу.
- Составить URL метаданных для издателя с путём в порядке, требуемом MCP.
- Обработать отказ сервера авторизации выдать токен обновления,
  не запрашивая дополнительных прав доступа.
- Различать три проверки издателя: издатель метаданных, издатель в ответе авторизации
  и издатель токена доступа.
- Хранить учётные данные клиента с привязкой к издателю сервера авторизации и регистрировать их в
  рекомендуемом порядке.

## Предварительные требования

Прочитайте разделы OAuth в документе [Безопасность MCP](../../02-Security/README.md). Урок
[Entra ID](../mcp-security-entra/README.md) и
[демонстрация OAuth 2.0](../mcp-oauth2-demo/README.md) посвящены реальному клиенту и серверу авторизации Spring.
Для этой лабораторной работы ни то ни другое не требуется.

| Язык | Среда выполнения | Зафиксированная версия SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Нет; TypeScript `6.0.3` для сборки | [Решение на TypeScript](solution/typescript/README.md) |
| HTTP | Любая программа для просмотра Markdown | Нет | [Транскрипты](#run-the-lab) |

Облачные ресурсы, учётные записи и доступ к сети не нужны. Порт на TypeScript
реализует основной контракт с теми же локальными издателями. В нём не повторяются
все тесты Python; см. файл README.

Рассчитывайте на 60–90 минут.

## Знакомство с участниками

| Участник | Идентификатор | Роль |
| --- | --- | --- |
| Корпоративный IdP | `https://idp.example.com` | Выполняет вход пользователей и выдаёт токены ID и ID-JAG |
| Сервер авторизации MCP, клиент 1 | `https://auth.example.com/tenant1` | Выдаёт токены доступа для обоих серверов MCP. Его издатель содержит путь. |
| Сервер авторизации MCP, клиент 2 | `https://auth.example.com/tenant2` | Используется только при переносе сервера заметок |
| Сервер MCP A | `https://mcp.example.com/notes` | Инструменты для заметок: `list_my_notes`, `create_note`, `index_stats` |
| Сервер MCP B | `https://mcp.example.com/reports` | Инструмент для отчётов: `nightly_summary` |
| Пользователи | `00u-alice` (финансы), `00u-bob` (продажи) | Корпоративная политика разрешает финансовому отделу чтение и запись, а отделу продаж — только чтение |

Клиенты: `notes-desktop` (настольное приложение, в которое входит пользователь),
`notes-agent` (ИИ-агент, за которого ручается корпоративный IdP) и две службы
без пользователя: `notes-indexer` и `nightly-report-bot`.

## Три способа получить токен доступа

### Делегирование прав пользователя с кодом авторизации и PKCE

Это основной поток MCP. Алиса использует настольное приложение. Приложение перенаправляет её браузер
на сервер авторизации MCP, передавая проверочный код PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) и параметр `resource`
([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)), указывающий
сервер MCP. Полученный токен доступа относится к Алисе и предназначен только для этого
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

Когда `create_note` возвращает `403 insufficient_scope`, приложение выполняет
[поток повышения уровня доступа](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
и запрашивает объединение ранее запрошенных прав и прав, указанных в запросе
(SEP-2350). См. [транскрипт 01](transcripts/01-user-delegation.md).

### Взаимодействие между машинами с расширением учётных данных клиента

У ночного задания нет пользователя. Оно подтверждает собственную личность подписанным утверждением клиента
([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) и использует
грант `client_credentials`. Браузера и экрана согласия нет.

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

См. [транскрипт 02](transcripts/02-client-credentials.md). В нём также показан
`notes-indexer` — вторая служба, которая проходит аутентификацию с помощью секрета клиента.

### Авторизация под управлением предприятия

Алиса уже вошла в ИИ-агент через IdP своей компании, поэтому агент
хранит её токен ID. Агент просит IdP обменять этот токен ID на
грант авторизации JWT с утверждением удостоверения личности (ID-JAG), используя обмен токенов
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Затем он передаёт
ID-JAG серверу авторизации MCP с помощью гранта JWT bearer. Алиса не видит
экрана согласия, а политика IdP определяет, что может делать агент.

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

См. [транскрипт 03](transcripts/03-enterprise-managed-authorization.md). В его
последнем запросе ID-JAG отправляется прямо на сервер MCP, который его отклоняет.

## Читаем издателя и аудиторию каждого токена

### Издатели и аудитории при обмене ID-JAG

Три токена, два издателя, три аудитории. Каждый токен действителен только для
следующего перехода. Подписи — это реальные значения утверждений из тестового примера, а тест
сравнивает их со значениями в передаваемых токенах.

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

- Аудитория **ID-токена** — SSO-клиент (`notes-agent-sso`). Он доказывает,
  что Alice вошла в агент. Больше он нигде не пригодится.
- Аудитория **ID-JAG** — издатель сервера авторизации MCP. В спецификации EMA
  сказано, что для токена обмена `audience` «**ДОЛЖЕН** быть указан идентификатор
  издателя Resource Authorization Server», а `resource`, если он задан,
  «**ДОЛЖЕН** быть Resource Identifier сервера MCP»
  ([раздел 4 EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Аудитория **токена доступа** — сервер MCP. Сервер авторизации
  «**ДОЛЖЕН**» ограничить его «сервером MCP, указанным в утверждении `resource`
  в ID-JAG» (раздел 5.1 EMA).

Сервер MCP принимает только токены `at+jwt`
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) от собственного
сервера авторизации, с самим собой в качестве аудитории. Поэтому он никогда не принимает
ID-JAG, хотя Alice является субъектом обоих токенов.

### Издатели и аудитории в контракте client credentials

В M2M клиент выпускает собственное утверждение, и пользователя здесь нет.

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

Расширение client credentials указывает, что значения `iss` и `sub` в утверждении —
ID клиента, а значение `aud` — идентификатор издателя сервера авторизации, «
как единственное значение», а не URL конечной точки токена
([Client Credentials OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Тестовая конфигурация отклоняет утверждение, адресованное конечной точке токена, а также
отклоняет повторно использованное утверждение.

### Все токены в лабораторной работе

| Токен | Издатель (`iss`) | Субъект (`sub`) | Аудитория (`aud`) | Действует от имени | Проверяет |
| --- | --- | --- | --- | --- | --- |
| Токен доступа с делегированием пользователя | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, через `notes-desktop` | Сервер MCP A |
| Утверждение клиента | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Никого. Оно подтверждает личность клиента. | Сервер авторизации MCP |
| Токен доступа client credentials | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Сам сервис | Сервер MCP B |
| ID-токен | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, входит в агент | Агент |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, через `notes-agent` | Сервер авторизации MCP |
| Токен доступа EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, через `notes-agent` | Сервер MCP A |

Токен для сервера B отклоняется сервером A. То же происходит с токеном, в аудиторию
которого входят оба сервера, с токеном из арендатора 2, с токеном, где указан корневой издатель
`https://auth.example.com`, и с просроченным токеном. Для каждого возвращается
`401 invalid_token`.

## Идентификация сервиса и делегирование пользователя

Оба расширения обходятся без браузера, поэтому их легко перепутать. Различие в том,
к кому относится токен. Здесь `notes-indexer` использует client credentials, а
`notes-agent` — EMA для доступа к тому же серверу заметок.

| Вопрос | Client credentials (идентификация сервиса) | Авторизация под управлением предприятия (делегирование пользователя) |
| --- | --- | --- |
| Расширение | `io.modelcontextprotocol/oauth-client-credentials` (стабильное) | `io.modelcontextprotocol/enterprise-managed-authorization` (стабильное) |
| Кто инициирует | Запланированное задание, без участия пользователя | Alice через ИИ-агент, в который она вошла |
| Кто подтверждает подлинность вызывающего | Сам клиент — с помощью секрета или подписанного утверждения | Корпоративный IdP — с помощью ID-JAG, относящегося к Alice |
| Грант на сервере авторизации MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Перенаправление в браузере | Нет | Нет. Агент никогда не обращается к конечной точке авторизации сервера авторизации MCP. |
| Токен доступа `sub` | `notes-indexer`, клиент | `00u-alice`, пользователь |
| Токен доступа `client_id` | `notes-indexer` | `notes-agent` |
| Токен доступа `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Кто ограничивает области действия | Разрешения сервера авторизации для этого клиента (`notes:read`) | Политика IdP для группы пользователя, а затем сервер авторизации |
| `list_my_notes` (действует от имени пользователя) | 403 `user_delegation_required` | 200, действует от имени `00u-alice` |
| `index_stats` (инструмент сервиса) | 200, без пользователя: сервис действует от собственного имени | 200, действует от имени `00u-alice` |
| Токен обновления | Нет. Запросите новый токен с теми же учетными данными. | Нет. Получите новый ID-JAG от IdP. |

В токене client credentials значение `sub` равно `client_id`. Сервер заметок
воспринимает это как «нет пользователя» и отказывает в вызове инструментов, действующих от его имени. Это
политика сервера в этой лабораторной работе, а не правило расширения. Ваш сервер определяет,
какие инструменты может вызывать сервис. Не позволяйте ID клиента, который случайно совпадает с
субъектом пользователя, действовать от имени этого пользователя; сервер авторизации в этой лабораторной работе отказывается
регистрировать такого клиента.

Через EMA политика работает так же. Bob работает в отделе продаж, поэтому IdP выдает ему
только `notes:read`. Когда `create_note` запрашивает `notes:write`, агент запрашивает
повышение прав, IdP по-прежнему разрешает только чтение, и агент прекращает работу с ошибкой
`403 insufficient_scope`, вместо того чтобы повторять запрос.

## Согласование расширения и переход на резервный вариант, если оно отсутствует

Расширения включаются по желанию: «Расширения включаются по желанию и никогда не активны по умолчанию»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Каждая сторона сообщает, что она поддерживает:

- Клиент указывает расширение в каждом запросе в
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. В
  протоколах оно присутствует в каждом `tools/call`.
- Для EMA клиент проверяет метаданные сервера авторизации MCP на наличие
  `urn:ietf:params:oauth:grant-profile:id-jag` в
  `authorization_grant_profiles_supported` (раздел 6 EMA), а метаданные IdP — на наличие
  `urn:ietf:params:oauth:token-type:id-jag` в
  `identity_chaining_requested_token_types_supported`.
- Для client credentials сервер авторизации указывает `client_credentials`
  в `grant_types_supported`. Сервер MCP также может объявить расширение в
  возможностях `server/discover`; расширение называет это необязательным, но
  рекомендуемым.

Если одна из сторон не поддерживает расширение, «поддерживающая сторона должна
либо перейти к поведению основного протокола, либо отклонить запрос с
соответствующей ошибкой, если расширение обязательно»
([Плавная деградация](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
В лабораторной работе проверяются оба варианта:

| Ситуация | Действие клиента | Предоставленный доступ |
| --- | --- | --- |
| Сервер авторизации не объявляет профиль ID-JAG, и у агента есть резервный вариант | Использует основной поток кода авторизации. Не обращается к IdP. | Те же `notes:read`, которые он запросил бы |
| То же самое, но агенту требуется EMA | Выдает `ExtensionUnavailable` до отправки любого запроса токена | Ничего |
| Сервер авторизации не поддерживает `client_credentials` | Выдает `ExtensionUnavailable`. Учетные данные не отправляются. | Ничего |
| Сервер MCP не объявляет расширение client credentials | Все равно работает: решение принимается на основе метаданных сервера авторизации | Только `reports:read` |

Переход на резервный вариант никогда не означает запросить больше. Клиент, использующий резервный вариант, запрашивает
ограничивает область действия указанным MCP-сервером, а не всем, что могло разрешить расширение. См.
[транскрипт 04](transcripts/04-extension-not-advertised.md).

## Найдите метаданные издателя с путём

У издателя тенанта 1 есть путь: `https://auth.example.com/tenant1`. Есть два
способа поместить `/.well-known/` имя в URL такого вида:

- **Вставка в путь** помещает well-known имя между хостом и путём.
- **Добавление в конец пути** добавляет well-known имя после пути.

Для URL издателей с компонентами пути «клиенты **ДОЛЖНЫ** пробовать конечные точки в следующем порядке приоритета»
следующем порядке приоритета»
([Обнаружение сервера авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Метаданные сервера авторизации OAuth 2.0 со вставкой в путь:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Обнаружение OpenID Connect со вставкой в путь:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Обнаружение OpenID Connect с добавлением в конец пути:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Для издателя без пути, например IdP, клиент пробует
`/.well-known/oauth-authorization-server` а затем
`/.well-known/openid-configuration` в корне.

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

Тестовый стенд может предоставить метаданные тенанта 1 по любому из трёх URL. Он также
предоставляет приманку в корне хоста, где в качестве издателя указаны `https://auth.example.com`
и предлагается `notes:admin` область действия. Клиент останавливается на первом `200`, никогда не
запрашивает URL корня и отклоняет любой документ, чей `issuer` не в точности совпадает с
издателем, который он искал. В спецификации сказано, что если издатели различаются,
«клиент **НЕ ДОЛЖЕН** использовать метаданные». MCP Python SDK формирует такой же
список, и тест сравнивает их. См.
[транскрипт 05](transcripts/05-pathful-issuer-discovery.md), где первые два
URL возвращают `404`.

## Не рассчитывайте на токен обновления

Правила [обновления токена](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) дают клиентам разрешение, а не обещание. Клиент "**МОЖЕТ** добавить
`offline_access` в `scope` параметр», если сервер авторизации указывает
его в `scopes_supported`, и он "**НЕ ДОЛЖЕН** предполагать, что токены обновления будут
выданы; сервер авторизации сохраняет за собой право решать». MCP-серверам "**НЕ СЛЕДУЕТ**" указывать
`offline_access` в метаданных защищённого ресурса.

Тенант 1 указывает `offline_access` и грант `refresh_token` , но в этом
сценарии отказывается выдавать токен обновления. Он выдаёт `notes:read` и отбрасывает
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

Клиент не повторяет запрос с дополнительными областями действия и не отправляет запрос на обновление, для которого у него нет токена. Когда срок действия токена доступа истекает, он снова проходит авторизацию
с теми же областями действия, которые запрашивал в первый раз. См.
транскрипт 06
[транскрипт 06](transcripts/06-refresh-token-declined.md).

В лаборатории повсюду действуют два связанных правила:

- Токен обновления никогда не расширяет область действия. Запрос на обновление, который запрашивает больше, чем
  выданный изначально грант, получает `invalid_scope`
  ([раздел 6 RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  токен обновления нельзя перенести на другой ресурс, а каждый обновлённый токен обновления работает один раз. Для расширения области действия всегда нужно снова спрашивать пользователя.
  Для расширения области действия всегда нужно снова спрашивать пользователя.
- Токены доступа EMA выдаются без токена обновления. Сервер авторизации
  «НЕ СЛЕДУЕТ возвращать токен обновления» для ID-JAG, и клиент получает новый
  ID-JAG, когда срок действия токена доступа истекает
  ([раздел 4.4.3 ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Проверьте три разных издателя

«Издатель» фигурирует в трёх отдельных проверках, и каждая из них останавливает отдельную
атаку:

| Проверка | Сравнение | С чем сравнивать | Правило | При несовпадении |
| --- | --- | --- | --- | --- |
| Издатель метаданных | `issuer` в документе метаданных | Издатель, из которого сформирован URL | [раздел 3.3 RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Не использовать метаданные |
| Издатель ответа авторизации | `iss` в перенаправлении обратно в приложение | Издатель, на который был отправлен пользователь | [раздел 2.4 RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Не обмениваться кодом и не показывать ошибку |
| Издатель токена доступа | `iss` утверждение в токене | Собственный сервер авторизации MCP-сервера | [раздел 4 RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Вторая проверка останавливает атаку с подменой, при которой вредоносный сервер авторизации
обманом заставляет приложение отправить ему код другого сервера. Клиенты MCP "**ДОЛЖНЫ**
выполнить проверку из раздела 2.4 RFC 9207, прежде чем передавать
код авторизации любой конечной точке токена», и они сравнивают строки простым
сравнением, без приведения регистра и нормализации завершающего слеша
([Проверка ответа авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` в ответе | Действие клиента |
| --- | --- | --- |
| `true` | Присутствует | Сравнить с сохранённым издателем |
| `true` | Отсутствует | Отклонить ответ |
| `false` или отсутствует | Присутствует | Сравнить с сохранённым издателем |
| `false` или отсутствует | Отсутствует | Продолжить |

Тесты лаборатории проверяют каждую строку этой таблицы на MCP Python SDK
`validate_authorization_response_iss`, а также проверяют, что несовпадение останавливает
клиент до любого запроса токена. Пример на TypeScript в
[безопасности MCP](../../02-Security/samples/cimd-dcr-auth/README.md) содержит такие же
проверки в
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
«несовпадение издателя должно остановить процесс до обмена токена».

> [!WARNING]
> Субъект токена не указывает, кто его выдал. И ID-JAG, и токен доступа относятся к
> одному и тому же субъекту. Всегда проверяйте `00u-alice`издателя `iss`, `aud`и аудиторию `typ`
> вместе и доверяйте только тем издателям, которых вы настроили.

## Зарегистрируйтесь один раз для каждого сервера авторизации

Клиенты, поддерживающие все варианты, "**СЛЕДУЕТ**" регистрировать в таком порядке
([Регистрация клиента](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Предварительно зарегистрированные сведения о клиенте для этого сервера авторизации.
2. Документ метаданных клиента (CIMD), если сервер авторизации настроил
   `client_id_metadata_document_supported`.
3. Динамическую регистрацию клиента (DCR), которая устарела и сохранена для
   обратной совместимости.
4. Спросить пользователя.

Учётные данные принадлежат серверу авторизации, который их выдал. Клиенты
"**ДОЛЖНЫ** связывать эти учётные данные с конкретным сервером авторизации,
который их выдал, используя в качестве ключа `issuer` его идентификатор», и
"**НЕ ДОЛЖНЫ** повторно использовать учётные данные клиента от другого сервера авторизации»
(та же страница, раздел «Привязка к серверу авторизации»).

В [транскрипте 07](transcripts/07-client-registration.md), сервер заметок
переходит с тенанта 1 на тенант 2. Три настольных клиента хранят `notes-desktop`,
учётные данные, выданные тенантом 1, поэтому ни один не отправляет их тенанту 2:

- Клиент CIMD использует свой HTTPS client ID, который подходит для любого сервера авторизации,
  поддерживающего CIMD. Он никогда не вызывает конечную точку регистрации.
- Клиент DCR, который не указывает `application_type` отклоняется, поскольку OIDC
  считает это `web` и приложение `web` не может использовать URI перенаправления loopback. Клиенты DCR
  клиенты "**ДОЛЖНЫ** указывать подходящий `application_type`".
- Клиент DCR, который отправляет `application_type: "native"` успешно проходит регистрацию и сохраняет
  новый client ID под издателем тенанта 2.

DCR также не может создать идентификатор службы. Сервер авторизации в этом
лаборатория регистрирует только публичных клиентов с грантами `authorization_code` и
`refresh_token`, а документ CIMD не может сам выдать себе
`client_credentials`.

## Отправка метаданных запроса, которые сервер может проверить

Каждый запрос MCP в расшифровках содержит заголовки `Mcp-Method` и `Mcp-Name`
вместе с телом JSON-RPC
([потоковый HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Тестовый сервер MCP проверяет токен, затем отклоняет запрос, заголовки которого
не соответствуют телу, с HTTP `400` и ошибкой JSON-RPC `-32020`, прежде чем
запустить какой-либо инструмент. Клиент
также отправляет версию протокола и сведения о клиенте в `_meta` в каждом
запросе, поскольку никакая сессия их не запоминает.

## Запуск лабораторной работы

Выполните инструкции из [решения на Python](solution/python/README.md), чтобы настроить среду, а затем запустите
демонстрацию из `solution/python`:

```powershell
python -W error demo.py
```

Демонстрация выполняет восемь сценариев и выводит один JSON-отчёт. Зафиксированные HTTP-
расшифровки показывают те же запросы в сети:

| Расшифровка | На что обратить внимание |
| --- | --- |
| [01 Делегирование пользователя](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` при перенаправлении, повышение уровня аутентификации до `notes:read notes:write` |
| [02 Учётные данные клиента](transcripts/02-client-credentials.md) | Утверждение клиента, `sub` равно `client_id`, `403 user_delegation_required` |
| [03 Авторизация под управлением предприятия](transcripts/03-enterprise-managed-authorization.md) | Обмен токенов `audience`, грант JWT bearer, ID-JAG отклоняется сервером MCP |
| [04 Расширение не объявлено](transcripts/04-extension-not-advertised.md) | Нет запроса к IdP, переход к потоку кода авторизации |
| [05 Обнаружение издателя с путём](transcripts/05-pathful-issuer-discovery.md) | Два ответа `404`, затем метаданные по третьему URL |
| [06 В токене обновления отказано](transcripts/06-refresh-token-declined.md) | Запрошен `offline_access`, выдан `notes:read`, повторная авторизация |
| [07 Регистрация клиента](transcripts/07-client-registration.md) | CIMD, отклонённый запрос DCR, затем `application_type` `native` |

### Ожидаемый вывод

Здесь приведён сокращённый отчёт: некоторые ключи опущены, а все показанные значения
точно соответствуют демонстрации. Тест сверяет этот блок с `demo.py`.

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

## Проверка поведения

В `solution/python` выполните:

```powershell
python -W error -m pytest -q
```

Ожидается 33 успешных теста. Каждый тест завершается аудитом, который считывает журнал
запросов, проверяет каждый выданный или принятый токен и сверяет его с
ограничениями из конфигурации: областями действия, заданными каждым сервером MCP, разрешениями каждой
службы и политикой IdP для каждой группы. Токен обновления также сверяется
с грантом, из которого он был получен. Поэтому ни один тест не может пройти, если какой-либо поток незаметно
расширяет доступ, а метатест доказывает, что аудит выявляет каждый вид такого расширения.

| Критерий | Тест |
| --- | --- |
| Издатели и аудитории на диаграмме обмена ID-JAG соответствуют реальным токенам | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Издатели и аудитории на диаграмме контракта учётных данных клиента соответствуют реальным токенам | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Таблица сравнения идентификатора службы и делегирования пользователя соответствует тестовым данным | `test_c2_service_identity_versus_user_delegation_table` |
| Только локальные метаданные, сокеты отключены | `test_c3_all_metadata_comes_from_local_fixtures` |
| Издатель с путём: вставка, затем добавление, в порядке SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Сервер авторизации отклоняет токен обновления, и клиент повторно авторизуется с теми же областями действия | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Делегирование пользователя с PKCE и `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Три разные аудитории, сервер MCP никогда не принимает ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Токен с неверной аудиторией отклоняется | `test_wrong_audience_token_rejected` |
| Резервный вариант, если EMA не объявлено | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Учётные данные клиента не поддерживаются | `test_client_credentials_not_supported_fails_cleanly` |
| Несовпадение `iss` RFC 9207 отклоняется до запроса токена | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Три проверки издателя различаются | `test_three_issuer_checks_are_distinct` |
| Токен обновления никогда не расширяет область действия | `test_refresh_never_broadens_scope` |
| EMA выполняет обновление с новым ID-JAG, а не с токеном обновления | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Сервер авторизации отклоняет некорректные ID-JAG: неверный `aud`, `resource`, `client_id`, `typ` или ключ подписи, истёкший срок действия, отсутствие субъекта или область действия за пределами ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP применяет политику групп и правила аудитории при обмене токенов | `test_idp_enforces_policy_on_token_exchange` |
| Учётные данные клиента остаются в пределах разрешений каждой службы | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Обе конечные точки токена отклоняют несколько методов аутентификации клиента с HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` и `Mcp-Name` должны соответствовать телу | `test_mcp_request_headers_must_match_body` |
| Учётные данные, привязанные к издателю | `test_credentials_keyed_by_issuer_after_server_moves` |
| Порядок регистрации, CIMD и DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Поставщики MCP Python SDK работают с тестовыми данными | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Аудит выявляет расширение доступа | `test_audit_detects_each_kind_of_broadening` |
| Расшифровки и этот README соответствуют тестовым данным | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Тесты [версии на TypeScript](solution/typescript/README.md) используют тот же
аудит. В `solution/typescript` выполните `npm ci`, `npm run build` и
`npm test`. Они охватывают три аудитории, отклонение неверной аудитории,
резервный вариант и его корректное завершение с ошибкой, несовпадение `iss` RFC 9207, отклонённый
токен обновления, обнаружение издателя с путём и учётные данные, привязанные к издателю.

## Проверка с реальным клиентским пространством

Чтобы повторить лабораторную работу с реальным поставщиком удостоверений, сначала проверьте его опубликованные
метаданные. Найдите `authorization_grant_profiles_supported` на сервере авторизации MCP
и `identity_chaining_requested_token_types_supported`
у IdP. Если хотя бы одного из них нет, поставщик не поддерживает EMA, и ваш
клиент должен перейти к резервному варианту, как в расшифровке 04. Затем сравните декодированные токены
с таблицей в разделе [Все токены лабораторной работы](#every-token-in-the-lab).

> [!NOTE]
> Эта лабораторная работа не проверялась с Microsoft Entra ID, Okta или любым другим
> размещённым IdP. Выдаёт ли конкретный поставщик ID-JAG и с какими утверждениями — здесь
> **НЕ ПРОВЕРЕНО**. В [уроке по Entra ID](../mcp-security-entra/README.md)
> показана работающая настройка делегирования пользователя с реальным клиентским пространством.

## Что эта лабораторная работа не проверяет

Следующие аспекты выходят за рамки выполненных тестов, и каждый помечен как **НЕ ПРОВЕРЕНО**:

- Поведение реальных поставщиков удостоверений, включая Microsoft Entra ID и Okta.
- Реальная сеть и TLS. Все запросы выполняются как вызовы функций внутри процесса.
- Части лабораторной работы на Python, которые не повторяются в версии на TypeScript, например
  тесты поставщиков SDK и регистрация CIMD и DCR. Они перечислены в её README.
- Проверка Markdown и отображение Mermaid в этом README.
- Полное соответствие сервера MCP спецификации. Тестовый сервер отвечает только на `tools/call`.
  Его объект capabilities — это тот, который содержал бы результат `server/discover`,
  но сервер не предоставляет метод `server/discover`.
- Утверждения SAML или токены обновления IdP в качестве субъекта обмена токенов.
- Управление ключами в production. Фикстуры генерируют одноразовые ключи при запуске.

## Как это связано с другими уроками

- [Безопасность MCP](../../02-Security/README.md) знакомит с OAuth для MCP и включает
  пример TypeScript CIMD и DCR.
- [Entra ID](../mcp-security-entra/README.md) выдает стандартные токены доступа Entra
  для делегирования пользователю. В нем не показан обмен ID-JAG.
- [Демонстрация OAuth 2.0](../mcp-oauth2-demo/README.md) запускает сервер авторизации
  Spring с `client_credentials`. Она появилась до определения контракта расширения
  client credentials, например аудитории утверждения клиента.

## Происхождение источников

Проверено 2026-12-03 по опубликованным ниже страницам. Оба расширения
авторизации указаны как **стабильные** в
[обзоре расширений](https://modelcontextprotocol.io/extensions/overview).

### Нормативные источники

| Тема | Источник | Статус |
| --- | --- | --- |
| EMA: обмен токенов `audience` и `resource` (MUST), аудитория токена доступа (MUST), обнаружение через `authorization_grant_profiles_supported` | [Обзор EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Спецификация EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx), разделы 4, 5.1, 6 | SEP-990, стабильный |
| Формат ID-JAG, `typ` `oauth-id-jag+jwt`, отсутствие токена обновления (SHOULD NOT), метаданные IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html), разделы 4.4.1, 4.4.3, 7 | Черновик интернет-стандарта IETF |
| Client credentials: утверждение `iss`, `sub` и `aud` (только издатель), возможность клиента в `_meta`, необязательное объявление сервера | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [спецификация 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, стабильный |
| Расширения подключаются по желанию; при отсутствии поддержки использовать запасной вариант или отклонить | [Обзор расширений](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Текущий |
| Порядок обнаружения издателя с путем (MUST), точное совпадение издателя в метаданных (MUST) | [Обнаружение сервера авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), не предполагать наличие токена обновления (MUST NOT), не включать в метаданные ресурса (SHOULD NOT) | [Токены обновления](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Запрос повышенного уровня авторизации охватывает объединение областей действия | [Поток авторизации с повышением уровня](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Проверка `iss` в ответе авторизации (MUST), без нормализации (MUST NOT) | [Проверка ответа авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Порядок регистрации (SHOULD), `application_type` (MUST), учетные данные привязаны к издателю (MUST) | [Регистрация клиента](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR устарел |
| Обновление не может расширить область действия | [RFC 6749, раздел 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL метаданных и издатель должны совпадать | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414), разделы 3.1 и 3.3 | RFC |
| Проверки `typ` `at+jwt` и `iss`, а также `aud` токена доступа | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068), раздел 4 | RFC |
| Обмен токенов, грант JWT bearer и утверждения клиента, PKCE, индикаторы ресурсов, метаданные защищенных ресурсов | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Практика лабораторной работы, а не спецификация

- Ошибка `user_delegation_required` и правило о том, что токены службы не могут
  вызывать инструменты пользователя, — это политика сервера данной лабораторной работы.
- Политика групп IdP, разрешенные области действия для каждой службы и
  решение сервера авторизации не включать `offline_access` — это настройки фикстур.
- Повторная авторизация с теми же областями действия после отклонения токена обновления — безопасная
  практика, вытекающая из приведенного выше MUST NOT. Спецификация не
  предписывает, что клиенту делать дальше.
- Отказ принимать ID клиента, совпадающий с субъектом пользователя, отклонение повторно использованных
  утверждений и ограничение срока их действия до 300 секунд — это меры
  усиления защиты.
- `X-Fixture-User` заменяет сеанс браузера. В реальных серверах авторизации
  используются файлы cookie и страница входа.

Вернуться к [Дополнительным темам](../README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->