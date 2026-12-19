# Кто выдал этот токен и для кого он предназначен?

> Этот урок посвящен [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Каждый токен доступа отвечает на два вопроса: кто его выдал и для кого он предназначен. В
этой лабораторной работе вы сравните три способа получения токена для MCP-сервера
на локальных тестовых данных. Затем вы изучите issuer (`iss`), subject
(`sub`)и audience (`aud`)каждого токена и увидите, как серверы отклоняют токены, которые
неверно отвечают хотя бы на один из этих вопросов.

Представьте офисное здание. A **пропуск посетителя** — это делегирование полномочий пользователя: служба приема
выдает его одному гостю для одного этажа после того, как гость проходит аутентификацию. A **пропуск для
фургона доставки** — это учетные данные клиента: они позволяют автомобилю въехать, но за ним не стоит человек,
поэтому с их помощью нельзя открыть чей-либо офис. An **пропуск сотрудника** , выданный головным
офисом, — это Enterprise-Managed Authorization (EMA): головной офис ручается за
сотрудника, а местная служба приема заменяет это письмо пропуском на этаж. Никто
не использует письмо головного офиса, чтобы напрямую открыть дверь.

В лабораторной работе рассматриваются два стабильных расширения авторизации, одно изменение способа, которым клиенты
получают метаданные, и проверки, предотвращающие ненадлежащее использование токенов:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, стабильное)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, стабильное)
- [Обнаружение сервера авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  для издателей с путем (SEP-2351)
- [Токены обновления](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  которые сервер авторизации может отказаться выдавать (SEP-2207)
- Проверки issuer в ответе авторизации
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), а также учетные данные клиента
  для каждого издателя

> [!IMPORTANT]
> Все описанное здесь — учебные тестовые данные. Поставщик удостоверений, серверы
> авторизации и MCP-серверы представлены объектами Python, которые подписывают токены одноразовыми
> ключами ES256 и с фиксированным временем. Запросы не покидают процесс. Не копируйте эти
> тестовые данные в рабочую среду. Вместо этого используйте своего поставщика удостоверений и MCP SDK.

## Цели обучения

- Построить схемы трех потоков: делегирование пользователю с кодом авторизации и PKCE,
  взаимодействие между системами (M2M) с расширением учетных данных клиента и
  обмен утверждения удостоверения на токен доступа.
- Назвать issuer, subject и audience каждого токена в каждом потоке и
  объяснить, почему у ID-токена, ID-JAG и токена доступа три
  разные audience.
- Сравнить удостоверение службы с делегированием полномочий пользователя через корпоративного
  поставщика удостоверений (IdP).
- Определить, когда сервер авторизации не объявляет о поддержке расширения, и перейти
  к базовому потоку или корректно завершить работу.
- Сформировать URL метаданных для издателя с путем в порядке, требуемом MCP.
- Обработать отказ сервера авторизации выдать токен обновления,
  не запрашивая дополнительных прав доступа.
- Различать три проверки issuer: issuer в метаданных, issuer в ответе авторизации
  и issuer токена доступа.
- Хранить учетные данные клиента отдельно для каждого issuer сервера авторизации и регистрировать в
  рекомендуемом порядке.

## Предварительные требования

Прочитайте разделы об OAuth в [документации по безопасности MCP](../../02-Security/README.md). В
[уроке по Entra ID](../mcp-security-entra/README.md) и
[демонстрации OAuth 2.0](../mcp-oauth2-demo/README.md) показаны реальный клиент и сервер авторизации Spring.
Для этой лабораторной работы ни то ни другое не требуется.

| Язык | Среда выполнения | Зафиксированная версия SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Нет; TypeScript `6.0.3` для сборки | [Решение на TypeScript](solution/typescript/README.md) |
| HTTP | Любая программа для просмотра Markdown | Нет | [Транскрипты](#run-the-lab) |

Облачные ресурсы, учетные записи и доступ к сети не требуются. Версия на TypeScript
реализует основной контракт с теми же локальными издателями. Она не повторяет
все тесты Python; подробности см. в ее README.

Рассчитайте на 60–90 минут.

## Участники

| Участник | Идентификатор | Роль |
| --- | --- | --- |
| Корпоративный IdP | `https://idp.example.com` | Аутентифицирует пользователей и выдает ID-токены и ID-JAG |
| Сервер авторизации MCP, клиент 1 | `https://auth.example.com/tenant1` | Выдает токены доступа для обоих MCP-серверов. В его issuer есть путь. |
| Сервер авторизации MCP, клиент 2 | `https://auth.example.com/tenant2` | Используется только при переносе сервера заметок |
| MCP-сервер A | `https://mcp.example.com/notes` | Инструменты для заметок: `list_my_notes`, `create_note`, `index_stats` |
| MCP-сервер B | `https://mcp.example.com/reports` | Инструмент для отчетов: `nightly_summary` |
| Пользователи | `00u-alice` (финансы), `00u-bob` (продажи) | Корпоративная политика разрешает отделу финансов чтение и запись, а отделу продаж — только чтение |

Клиенты — это `notes-desktop` (настольное приложение, в которое входит пользователь),
`notes-agent` (ИИ-агент, за который ручается корпоративный IdP), и две службы
без пользователя: `notes-indexer` и `nightly-report-bot`.

## Три способа получить токен доступа

### Делегирование пользователю с кодом авторизации и PKCE

Это основной поток MCP. Алиса использует настольное приложение. Приложение перенаправляет ее браузер
на сервер авторизации MCP с PKCE challenge
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) и параметром `resource`
параметр ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) с указанием
MCP-сервера. Полученный токен доступа относится к Алисе и предназначен именно для этого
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

Когда `create_note` возвращает `403 insufficient_scope`, приложение запускает
[поток повышения уровня доступа](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
и запрашивает объединение ранее запрошенных прав и прав, которые указывает
challenge (SEP-2350). См. [транскрипт 01](transcripts/01-user-delegation.md).

### Взаимодействие между системами с расширением учетных данных клиента

У ночного задания нет пользователя. Оно подтверждает собственную идентичность с помощью подписанного утверждения
клиента ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) и использует
grant `client_credentials` . Браузера и экрана согласия нет.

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

См. [транскрипт 02](transcripts/02-client-credentials.md). Здесь также показан
`notes-indexer`, второй сервис, аутентифицирующийся с помощью секрета клиента.

### Авторизация под управлением предприятия

Алиса уже вошла в ИИ-агент через IdP своей компании, поэтому у агента есть ее ID-токен. Агент
просит IdP обменять этот ID-токен на
грант авторизации JWT с утверждением удостоверения (ID-JAG) посредством обмена токенов
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Затем он предъявляет
ID-JAG серверу авторизации MCP с помощью гранта JWT bearer. Алиса не видит
экран согласия, а политика IdP определяет, что агенту разрешено делать.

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
последнем запросе ID-JAG отправляется напрямую MCP-серверу, который его отклоняет.

## Изучите issuer и audience каждого токена

### Issuer и audience при обмене ID-JAG

Три токена, два issuer, три audience. Каждый токен действителен только для
следующего перехода. Здесь приведены реальные значения утверждений из тестовых данных, а тест
сравнивает их со значениями в переданных токенах.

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

- У **ID-токена**'audience — клиент SSO. Он подтверждает, что (`notes-agent-sso`)Алиса вошла в агент. Больше нигде этот токен не годится.
  Алиса вошла в агент. Больше нигде этот токен не годится.
- У **ID-JAG**'audience — issuer сервера авторизации MCP. Спецификация EMA указывает, что обмен токенов
  должен `audience` "**MUST** быть выполнен с идентификатором issuer Resource Authorization Server», а
  параметр `resource`, если он задан,
  "**MUST** быть Resource Identifier MCP Server»
  ([раздел 4 EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- У **токена доступа**'audience — MCP-сервер. Сервер авторизации
  "**MUST**" ограничить его «только MCP-сервером, указанным в утверждении `resource` aud
  ID-JAG» (раздел 5.1 EMA).

MCP-сервер принимает только `at+jwt` токены
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) от собственного
сервера авторизации, где сам сервер является audience. Поэтому он никогда не принимает
ID-JAG, хотя субъектом обоих токенов является Алиса.

### Issuer и audience в контракте учетных данных клиента

В M2M клиент формирует собственное утверждение, и пользователя здесь нет.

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

В расширении учетных данных клиента указано, что утверждения должны содержать `iss` и `sub` , а также
идентификатор клиента, а его `aud` должен быть идентификатором issuer сервера авторизации, «используемым
как единственное значение», а не URL конечной точки токена
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Тестовые данные отклоняют утверждение, адресованное конечной точке токена, а также
повторно предъявленное утверждение.

### Все токены в лабораторной работе

| Токен | Issuer (`iss`) | Subject (`sub`) | Audience (`aud`) | Действует от имени | Проверяет |
| --- | --- | --- | --- | --- | --- |
| Токен доступа при делегировании пользователю | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Алиса, через `notes-desktop` | MCP-сервер A |
| Утверждение клиента | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Никого. Оно подтверждает идентичность клиента. | Сервер авторизации MCP |
| Токен доступа по учетным данным клиента | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Сама служба | MCP-сервер B |
| ID-токен | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Алиса, входящая в агент | Агент |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Алиса, через `notes-agent` | сервер авторизации MCP |
| Токен доступа EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Алиса, через `notes-agent` | MCP-сервер A |

Токен для сервера B отклоняется сервером A. То же происходит с токеном, у которого в audience указаны оба
сервера, токеном от клиента 2, токеном с корневым issuer
`https://auth.example.com`и просроченным токеном. Каждый из них получает
`401 invalid_token`.

## Удостоверение службы и делегирование пользователю

Оба расширения пропускают браузер, поэтому их легко перепутать. Разница в том,
к кому относится токен. Здесь `notes-indexer` использует учетные данные клиента, а
`notes-agent` использует EMA для того же сервера заметок.

| Вопрос | Учетные данные клиента (удостоверение службы) | Авторизация под управлением предприятия (делегирование пользователю) |
| --- | --- | --- |
| Расширение | `io.modelcontextprotocol/oauth-client-credentials` (Стабильное) | `io.modelcontextprotocol/enterprise-managed-authorization` (Стабильное) |
| Кто инициирует | Запланированное задание, без пользователя | Алиса через ИИ-агент, в который она вошла |
| Кто ручается за вызывающую сторону | Сам клиент — с помощью секрета или подписанного утверждения | Корпоративный IdP — с помощью ID-JAG, относящегося к Алисе |
| Grant на сервере авторизации MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Перенаправление в браузере | Нет | Нет. Агент не обращается к конечной точке авторизации сервера авторизации MCP. |
| Токен доступа `sub` | `notes-indexer`, клиент | `00u-alice`, пользователь |
| Токен доступа `client_id` | `notes-indexer` | `notes-agent` |
| Токен доступа `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Кто ограничивает области действия | Разрешения, предоставленные сервером авторизации этому клиенту (`notes:read`) | Политика IdP для группы пользователя, а затем сервер авторизации |
| `list_my_notes` (действует от имени пользователя) | 403 `user_delegation_required` | 200, действуя от имени `00u-alice` |
| `index_stats` (служебный инструмент) | 200, без пользователя: служба действует от своего имени | 200, действующий от имени `00u-alice` |
| Токен обновления | Нет. Запросите новый токен с теми же учетными данными. | Нет. Получите новый ID-JAG от IdP. |

Токен с учетными данными клиента имеет `sub` равный `client_id`. Сервер заметок
расценивает это как «отсутствие пользователя» и запрещает инструменты, действующие от чьего-либо имени. Это политика сервера
в этой лабораторной работе, а не правило расширения. Ваш сервер решает, какие
инструменты может вызывать служба. Никогда не позволяйте идентификатору клиента, случайно совпавшему с
субъектом пользователя, действовать от его имени; сервер авторизации в этой лабораторной работе отказывается
регистрировать такого клиента.

Политика действует и при использовании EMA. Боб работает в отделе продаж, поэтому IdP выдает ему
`notes:read` только для чтения. Когда `create_note` запрашивает `notes:write`, агент повышает уровень доступа,
IdP по-прежнему предоставляет доступ только для чтения, и агент прекращает работу с ошибкой
`403 insufficient_scope` вместо повторной попытки.

## Согласуйте расширение и используйте запасной вариант, если оно отсутствует

Расширения подключаются по желанию: «Расширения подключаются по желанию и по умолчанию никогда не активны»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Каждая сторона указывает, что она поддерживает:

- Клиент указывает расширение в каждом запросе в
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. В
  трассировках оно присутствует в каждом `tools/call`.
- Для EMA клиент проверяет метаданные сервера авторизации MCP на наличие
  `urn:ietf:params:oauth:grant-profile:id-jag` в
  `authorization_grant_profiles_supported` (разделе 6 EMA), а метаданные IdP — на наличие
  в `urn:ietf:params:oauth:token-type:id-jag` метаданных
  `identity_chaining_requested_token_types_supported`.
- Для учетных данных клиента сервер авторизации указывает `client_credentials`
  в `grant_types_supported`. Сервер MCP также может объявить расширение в
  своих `server/discover` возможностях; расширение считает это необязательным, но
  рекомендуемым.

Если одна из сторон не поддерживает расширение, «поддерживающая сторона должна
либо вернуться к поведению базового протокола, либо отклонить запрос с
соответствующей ошибкой, если расширение обязательно»
([Корректная деградация](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
В лабораторной работе проверяются оба варианта:

| Ситуация | Действие клиента | Предоставление доступа |
| --- | --- | --- |
| Сервер авторизации не объявляет профиль ID-JAG, а у агента предусмотрен запасной вариант | Используется базовый поток кода авторизации. Вызовов IdP нет. | То же `notes:read` что он запросил бы для |
| То же, но агенту требуется EMA | Выдает ошибку `ExtensionUnavailable` до отправки любого запроса токена | Ничего |
| Сервер авторизации не поддерживает `client_credentials` | Выдает ошибку `ExtensionUnavailable`. Учетные данные не отправляются. | Ничего |
| Сервер MCP не объявляет расширение для учетных данных клиента | Все равно работает: решение принимает метадокумент сервера авторизации | `reports:read` только для чтения |

Переход к запасному варианту никогда не означает запрос большего объема доступа. Клиент с запасным вариантом запрашивает
области, указанные сервером MCP, а не все, которые могло бы разрешить расширение. См.
[трассировку 04](transcripts/04-extension-not-advertised.md).

## Найдите метаданные издателя с путем

У издателя арендатора 1 есть путь: `https://auth.example.com/tenant1`. Есть два
способа поместить `/.well-known/` имя в такой URL:

- **Вставка пути** помещает известное имя между хостом и путем.
- **Добавление пути** добавляет известное имя после пути.

Для URL издателей с компонентами пути «клиенты **ДОЛЖНЫ** пробовать конечные точки в следующем
порядке приоритета»
([Обнаружение сервера авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Метаданные сервера авторизации OAuth 2.0 со вставкой пути:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Обнаружение OpenID Connect со вставкой пути:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Обнаружение OpenID Connect с добавлением пути:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Для издателя без пути, например IdP, клиент сначала пробует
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

Фикстура может предоставлять метаданные арендатора 1 по любому из трех URL. Кроме того, она
размещает в корне хоста поддельный документ, указывающий издателя `https://auth.example.com`
и предлагающий область `notes:admin` . Клиент останавливается на первом `200`, никогда не
запрашивает URL корня и отказывается от любого документа, чей `issuer` не в точности совпадает с
искомым издателем. В спецификации сказано, что при несовпадении издателей
«клиент **НЕ ДОЛЖЕН** использовать метаданные». MCP Python SDK формирует такой же
список, и тест сравнивает их. См.
[трассировку 05](transcripts/05-pathful-issuer-discovery.md), где первые два
URL возвращают `404`.

## Не рассчитывайте на токен обновления

Правила [использования токена обновления](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) предоставляют клиентам разрешение, а не гарантию. Клиент "**МОЖЕТ** добавить
`offline_access` в параметр `scope` «параметр», когда сервер авторизации указывает
его в `scopes_supported`, и он "**НЕ ДОЛЖЕН** предполагать, что токены обновления будут
выданы; решение остается на усмотрение AS». Серверы MCP "**НЕ СЛЕДУЕТ**" указывать
`offline_access` в метаданных защищенного ресурса.

Арендатор 1 указывает `offline_access` и `refresh_token` поток предоставления, но в этом
сценарии токен не выдается. Выдается `notes:read` и отбрасывается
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

Клиент не повторяет запрос с дополнительными областями и не отправляет запрос
на обновление, для которого у него нет токена. Когда срок действия токена доступа истекает, он снова проходит авторизацию
ровно с теми областями, которые запрашивал в первый раз. См.
[трассировку 06](transcripts/06-refresh-token-declined.md).

В лабораторной работе повсюду действуют два связанных правила:

- Токен обновления никогда не расширяет область доступа. Если запрос на обновление запрашивает больше, чем
  изначально было предоставлено, он отклоняется `invalid_scope`
  ([разделом 6 RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  токен обновления нельзя перенести на другой ресурс, а каждый замененный токен обновления
  можно использовать только один раз. Для расширения области доступа всегда нужно снова запросить согласие пользователя.
- Токены доступа EMA не сопровождаются токеном обновления. Серверу авторизации
  «НЕ СЛЕДУЕТ возвращать токен обновления» для ID-JAG, а клиент получает новый
  ID-JAG после истечения срока действия токена доступа
  ([раздел 4.4.3 ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Проверьте три разных издателя

«Издатель» проверяется в трех отдельных случаях, и каждая проверка останавливает отдельную
атаку:

| Проверка | Сравнение | С чем сравнивать | Правило | Действие при несовпадении |
| --- | --- | --- | --- | --- |
| Издатель метаданных | `issuer` в документе метаданных | Издатель, из которого сформирован URL | [раздел 3.3 RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Не использовать метаданные |
| Издатель ответа авторизации | `iss` в перенаправлении обратно в приложение | Издатель, на который был направлен пользователь | [раздел 2.4 RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Не обменивать код и не показывать ошибку |
| Издатель токена доступа | `iss` утверждение в токене | собственный сервер авторизации сервера MCP | [раздел 4 RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Вторая проверка останавливает атаку с подменой, при которой вредоносный сервер авторизации
обманом заставляет приложение отправить ему код другого сервера. Клиенты MCP "**ДОЛЖНЫ**
выполнять проверку, указанную в разделе 2.4 RFC 9207, прежде чем передавать
код авторизации любой конечной точке токена»; сравнение выполняется простым сравнением строк
без приведения регистра и нормализации завершающего слэша
([Проверка ответа авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` в ответе | Действие клиента |
| --- | --- | --- |
| `true` | Присутствует | Сравнить с сохраненным издателем |
| `true` | Отсутствует | Отклонить ответ |
| `false` или отсутствует | Присутствует | Сравнить с сохраненным издателем |
| `false` или отсутствует | Отсутствует | Продолжить |

В тестах лабораторной работы проверяется каждая строка этой таблицы для MCP Python SDK:
`validate_authorization_response_iss`, а также проверяется, что при несовпадении клиент останавливается
до отправки любого запроса токена. В примере TypeScript в разделе
[«Безопасность MCP»](../../02-Security/samples/cimd-dcr-auth/README.md) выполняются те же
проверки в
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
«несовпадение издателя должно останавливать выполнение до обмена токена».

> [!WARNING]
> Тема токена не указывает, кто его выдал. И ID-JAG, и токен доступа относятся к
> одному и тому же `00u-alice`. Всегда проверяйте `iss`, `aud`и `typ`
> и доверяйте только настроенным вами издателям.

## Регистрируйтесь один раз для каждого сервера авторизации

Клиенты, поддерживающие все варианты, "**ДОЛЖНЫ**" выполнять регистрацию в следующем порядке
([Регистрация клиента](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Предварительно зарегистрированные сведения о клиенте для данного сервера авторизации.
2. Документ метаданных клиента (CIMD), если сервер авторизации настроил
   `client_id_metadata_document_supported`.
3. Динамическую регистрацию клиента (DCR), которая объявлена устаревшей и сохраняется для
   обратной совместимости.
4. Обратиться к пользователю.

Учетные данные принадлежат серверу авторизации, который их выдал. Клиенты
"**ДОЛЖНЫ** связывать эти учетные данные с конкретным сервером авторизации,
который их выдал, используя в качестве ключа его `issuer` идентификатор», и
"**НЕ ДОЛЖНЫ** повторно использовать учетные данные клиента от другого сервера авторизации»
(та же страница, привязка к серверу авторизации).

В [трассировке 07](transcripts/07-client-registration.md)сервер заметок
переключается с арендатора 1 на арендатора 2. Три настольных клиента хранят учетные данные, `notes-desktop`,
выданные арендатором 1, поэтому ни один из них не отправляет их арендатору 2:

- Клиент CIMD использует свой HTTPS-идентификатор клиента, работающий на любом сервере авторизации,
  поддерживающем CIMD. Он никогда не обращается к конечной точке регистрации.
- Клиент DCR, не указывающий `application_type` , отклоняется, поскольку OIDC
  считает это `web` а приложение с `web` не может использовать URI перенаправления через loopback. Клиенты DCR
  клиенты "**ДОЛЖНЫ** указывать подходящий `application_type`".
- Клиент DCR, отправляющий `application_type: "native"` , проходит регистрацию и сохраняет
  новый идентификатор клиента для издателя арендатора 2.

С помощью DCR нельзя создать и удостоверение службы. Сервер авторизации в этой
лабораторной работе регистрирует только общедоступных клиентов с потоками `authorization_code` и
`refresh_token` , а документ CIMD не может самостоятельно присвоить себе
`client_credentials`.

## Передавайте метаданные запроса, которые сервер может проверить

Каждый запрос MCP в трассировках содержит `Mcp-Method` и `Mcp-Name`
заголовки наряду с телом JSON-RPC
([Потоковый HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Сервер MCP из фикстуры проверяет токен, а затем отклоняет запрос, если его заголовки
не совпадают с телом: возвращает HTTP `400` и ошибку JSON-RPC `-32020`, прежде чем
запускать какие-либо инструменты. Клиент
также отправляет версию протокола и сведения о клиенте в `_meta` каждом
запросе, поскольку сеанс не сохраняет эти данные.

## Запустите лабораторную работу

Следуйте инструкциям в [решении на Python](solution/python/README.md) для настройки, затем запустите
демонстрацию из `solution/python`:

```powershell
python -W error demo.py
```

Демонстрация выполняет восемь сценариев и выводит один отчет JSON. Сохраненные HTTP
трассировки показывают те же запросы в передаче по сети:

| Трассировка | На что обратить внимание |
| --- | --- |
| [01 Делегирование пользователя](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` в перенаправлении, повышение уровня доступа до `notes:read notes:write` |
| [02 Учетные данные клиента](transcripts/02-client-credentials.md) | Утверждение клиента, `sub` равно `client_id`, `403 user_delegation_required` |
| [03 Авторизация под управлением предприятия](transcripts/03-enterprise-managed-authorization.md) | Обмен токенов `audience`, выдача JWT по bearer-токену, отклонение ID-JAG сервером MCP |
| [04 Расширение не объявлено](transcripts/04-extension-not-advertised.md) | Запрос к IdP отсутствует, переход к потоку кода авторизации |
| [05 Обнаружение издателя с путем](transcripts/05-pathful-issuer-discovery.md) | Два `404` варианта ответа, затем метаданные по третьему URL |
| [06 Отказ в выдаче токена обновления](transcripts/06-refresh-token-declined.md) | `offline_access` запрошен, `notes:read` выдан, повторная авторизация |
| [07 Регистрация клиента](transcripts/07-client-registration.md) | CIMD, отклонённый запрос DCR, затем `application_type` `native` |

### Ожидаемый результат

Здесь отчёт приведён в сокращённом виде: некоторые ключи опущены, а каждое показанное значение
точно совпадает с демонстрацией. Тест проверяет этот блок по `demo.py`.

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

Из `solution/python`, выполните:

```powershell
python -W error -m pytest -q
```

Ожидается 33 успешно пройденных теста. Каждый тест завершается аудитом, который считывает журнал запросов
проверяет каждый выданный или принятый токен и сверяет его с
ограничениями из конфигурации: областями действия, определёнными каждым MCP-сервером, разрешениями каждого
сервиса и политикой IdP каждой группы. Обновление также проверяется
на соответствие исходному разрешению. Поэтому ни один тест не пройдёт, если какой-либо поток незаметно
расширит доступ, а метатест доказывает, что аудит выявляет каждый вид такого расширения.

| Критерий | Тест |
| --- | --- |
| Издатели и аудитории на диаграмме обмена ID-JAG совпадают с реальными токенами | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Издатели и аудитории на диаграмме контракта client credentials совпадают с реальными токенами | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Таблица идентичности сервиса и делегирования пользователя совпадает с тестовыми данными | `test_c2_service_identity_versus_user_delegation_table` |
| Только локальные метаданные, сокеты отключены | `test_c3_all_metadata_comes_from_local_fixtures` |
| Издатель с путём: сначала вставка, затем добавление в порядке SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Сервер авторизации отклоняет токен обновления, а клиент повторно авторизуется с теми же областями действия | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Делегирование пользователя с PKCE и `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Три разные аудитории, и MCP-сервер никогда не принимает ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Токен с неверной аудиторией отклоняется | `test_wrong_audience_token_rejected` |
| Резервный вариант, если EMA не объявлен | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Client credentials не поддерживается | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` несовпадение отклоняется до запроса токена | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Три проверки издателя различаются | `test_three_issuer_checks_are_distinct` |
| Обновление никогда не расширяет область действия | `test_refresh_never_broadens_scope` |
| EMA обновляет токен с новым ID-JAG, а не с токеном обновления | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Сервер авторизации отклоняет некорректные ID-JAG: неверный `aud`, `resource`, `client_id`, `typ`, или ключ подписи, истёкший срок действия, отсутствие субъекта либо область действия, выходящая за рамки ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP применяет политику групп и правила аудиторий при обмене токенов | `test_idp_enforces_policy_on_token_exchange` |
| Client credentials остаются в пределах разрешений каждого сервиса | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Обе конечные точки токенов отклоняют несколько методов аутентификации клиента с HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` и `Mcp-Name` должны совпадать с телом запроса | `test_mcp_request_headers_must_match_body` |
| Учётные данные привязаны к издателю | `test_credentials_keyed_by_issuer_after_server_moves` |
| Порядок регистрации, CIMD и DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Провайдеры MCP Python SDK работают с тестовыми данными | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Аудит выявляет расширение доступа | `test_audit_detects_each_kind_of_broadening` |
| Транскрипты и этот README совпадают с тестовыми данными | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Порт [TypeScript](solution/typescript/README.md) запускает тесты с
тем же аудитом. Из `solution/typescript`, выполните `npm ci`, `npm run build`, а также
`npm test`. Они охватывают три аудитории, отклонение токена с неверной аудиторией,
резервный вариант и корректную обработку его сбоя, `iss` несовпадение RFC 9207, отклонённый
токен обновления, обнаружение издателя с путём и учётные данные, привязанные к издателю.

## Попробуйте на реальном арендаторе

Чтобы повторить лабораторную работу с реальным поставщиком удостоверений, сначала проверьте его опубликованные
метаданные. Найдите `authorization_grant_profiles_supported` на сервере авторизации MCP и
на IdP. Если чего-то не хватает, поставщик не поддерживает EMA, и ваш `identity_chaining_requested_token_types_supported`
клиент должен перейти к резервному варианту, как в транскрипте 04. Затем сравните декодированные токены
с таблицей в разделе
Каждый токен в лабораторной работе [Каждый токен в лабораторной работе](#every-token-in-the-lab).

> [!NOTE]
> Эта лабораторная работа не проверялась с Microsoft Entra ID, Okta или каким-либо другим
> облачным IdP. Не проверено, выдаёт ли конкретный поставщик ID-JAG и какие утверждения они содержат.
> **НЕ ПРОВЕРЕНО** в этой работе. В [уроке Entra ID](../mcp-security-entra/README.md)
> показана работающая настройка делегирования пользователя с реальным арендатором.

## Что не проверяется в этой лабораторной работе

Эти случаи выходят за рамки выполненных тестов; каждый из них помечен как **НЕ ПРОВЕРЕНО**:

- Поведение реальных поставщиков удостоверений, включая Microsoft Entra ID и Okta.
- Реальная сеть и TLS. Все запросы выполняются как вызовы функций внутри процесса.
- Части лабораторной работы на Python, не повторённые в порте TypeScript, например
  тесты провайдеров SDK и регистрация CIMD и DCR. Они перечислены в README.
- Проверка Markdown и визуализация Mermaid в этом README.
- Полное соответствие MCP-сервера спецификации. Тестовый сервер отвечает `tools/call` только.
  Его объект capabilities — это тот, который содержал бы результат `server/discover` запроса
  но он не предоставляет метод `server/discover` .
- Утверждения SAML или токены обновления IdP в качестве субъекта обмена токенов.
- Управление ключами в рабочей среде. При запуске тестовые данные создают временные ключи.

## Связь с другими уроками

- [Безопасность MCP](../../02-Security/README.md) рассказывает об OAuth для MCP и содержит
  пример CIMD и DCR на TypeScript.
- [Entra ID](../mcp-security-entra/README.md) выдаёт обычные токены доступа Entra
  для делегирования пользователя. Обмен ID-JAG там не рассматривается.
- [Демонстрация OAuth 2.0](../mcp-oauth2-demo/README.md) запускает сервер авторизации Spring
  с `client_credentials`. Она появилась до контракта расширения client credentials,
  например, до требований к аудитории клиентского утверждения.

## Источники

Проверено 2026-12-03 по опубликованным ниже страницам. Оба расширения
в обзоре расширений помечены как **Стабильные** в
[обзоре расширений](https://modelcontextprotocol.io/extensions/overview).

### Нормативные источники

| Тема | Источник | Статус |
| --- | --- | --- |
| EMA: обмен токена `audience` и `resource` (MUST), аудитория токена доступа (MUST), обнаружение через `authorization_grant_profiles_supported` | [Обзор EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Спецификация EMA от 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) разделы 4, 5.1, 6 | SEP-990, стабильный |
| Формат ID-JAG, `typ` `oauth-id-jag+jwt`, токен обновления отсутствует (SHOULD NOT), метаданные IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) разделы 4.4.1, 4.4.3, 7 | Интернет-черновик IETF |
| Client credentials: утверждение `iss`, `sub`, и `aud` (только издатель), возможность клиента в `_meta`, необязательное объявление сервера | [Client Credentials в OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [спецификация от 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, стабильный |
| Расширения включаются по желанию; при неподдерживаемой функции следует перейти к резервному варианту или отклонить запрос | [Обзор расширений](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Текущая версия |
| Порядок обнаружения издателя с путём (MUST), издатель в точности соответствует метаданным (MUST) | [Обнаружение сервера авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), токен обновления не предполагается (MUST NOT), не в метаданных ресурса (SHOULD NOT) | [Токены обновления](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Step-up запрашивает объединение областей действия | [Поток авторизации Step-up](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Ответ авторизации `iss` проверка (MUST), без нормализации (MUST NOT) | [Проверка ответа авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Порядок регистрации (SHOULD), `application_type` (MUST), учётные данные привязаны к издателю (MUST) | [Регистрация клиента](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR устарел |
| Обновление не может расширить область действия | [RFC 6749, раздел 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL метаданных и издатель совпадают | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) разделы 3.1 и 3.3 | RFC |
| Токен доступа `typ` `at+jwt` и `iss` и `aud` проверки | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) раздел 4 | RFC |
| Обмен токенов, grant JWT bearer и клиентские утверждения, PKCE, индикаторы ресурса, метаданные защищённых ресурсов | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Практика лабораторной работы, а не спецификация

- Ошибка `user_delegation_required` и правило, запрещающее токенам сервиса
  вызывать пользовательские инструменты, — это политика сервера в данной лабораторной работе.
- Политика групп IdP, разрешённые области действия для каждого сервиса и
  решение сервера авторизации удалить `offline_access` — настройки тестовых данных.
- Повторная авторизация с теми же областями действия после отклонения токена обновления — безопасная
  практика, следующая из приведённого выше требования MUST NOT. Спецификация не
  предписывает, что клиенту делать дальше.
- Отклонение client ID, совпадающего с субъектом пользователя, отклонение повторно использованных
  утверждений и ограничение срока их действия 300 секундами — меры
  повышения безопасности.
- `X-Fixture-User` заменяет сеанс браузера. Реальные серверы авторизации
  используют файлы cookie и страницу входа.

Вернуться к разделу [Дополнительные темы](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->