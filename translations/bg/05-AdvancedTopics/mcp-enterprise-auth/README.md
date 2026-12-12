# Кой е издал този токен и за кого е предназначен?

> Този урок е насочен към [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Всеки токен за достъп отговаря на два въпроса: кой го е издал и за кого е предназначен. В
тази лабораторна работа ще разгледате три начина за получаване на токен за MCP сървър, един до друг,
срещу локални фиктивни данни. След това ще прочетете издателя (`iss`), субекта
(`sub`)и аудиторията (`aud`)на всеки токен и ще видите как сървърите отхвърлят токени, които
дават грешен отговор на който и да е от двата въпроса.

Представете си офис сграда. Една **карта за посетител** е делегиране от потребител: рецепцията я
издава на един гост за един етаж, след като гостът влезе в системата. Една **карта за
доставно превозно средство** представлява клиентски идентификационни данни: тя позволява на превозно средство да влезе, но зад нея няма човек
, затова не може да отвори ничий офис. Една **служебна карта** от централния
офис е Enterprise-Managed Authorization (EMA): централният офис потвърждава самоличността на
служителя, а местната рецепция заменя това писмо с карта за етаж. Никой
не използва писмото от централния офис, за да отвори врата директно.

Лабораторната работа разглежда две стабилни разширения за оторизация, една промяна в начина, по който клиентите
откриват метаданни, и проверките, които предотвратяват злоупотреба с токени:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, стабилно)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, стабилно)
- [Откриване на сървър за оторизация](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  за издатели с път (SEP-2351)
- [Токени за обновяване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  които сървърът за оторизация може да откаже да издаде (SEP-2207)
- Проверки на издателя в отговора за оторизация
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), и клиентски
  идентификационни данни, съхранявани за всеки издател

> [!IMPORTANT]
> Всичко тук представлява учебни фиктивни примери. Доставчикът на идентичност, сървърите за оторизация
> и MCP сървърите са обекти на Python, които подписват токени с временни
> ES256 ключове и фиксиран часовник. Заявките никога не напускат процеса. Не копирайте тези
> фиктивни примери в продукционна среда. Вместо това използвайте своя доставчик на идентичност и MCP SDK.

## Цели на обучението

- Начертайте трите потока: делегиране от потребител с код за оторизация и PKCE,
  комуникация между машини (M2M) с разширението client credentials и
  обмен на твърдение за идентичност срещу токен за достъп.
- Посочете издателя, субекта и аудиторията на всеки токен във всеки поток и
  обяснете защо ID токенът, ID-JAG и токенът за достъп имат три
  различни аудитории.
- Разграничете идентичността на услуга от потребител, делегиран чрез корпоративния
  доставчик на идентичност (IdP).
- Открийте кога сървърът за оторизация не обявява дадено разширение и преминете
  към основния поток или прекратете изпълнението коректно.
- Съставете URL адресите за метаданни за издател с път, в реда, изискван от MCP.
- Обработете отказ на сървър за оторизация да издаде токен за обновяване,
  без да искате по-широк достъп.
- Различавайте трите проверки на издателя: издател в метаданните, издател в отговора
  за оторизация и издател на токена за достъп.
- Свързвайте клиентските идентификационни данни с издателя на сървъра за оторизация и ги регистрирайте в
  препоръчания ред.

## Предварителни изисквания

Прочетете разделите за OAuth в [сигурността на MCP](../../02-Security/README.md). Урокът за
[Entra ID](../mcp-security-entra/README.md) и
[демонстрацията на OAuth 2.0](../mcp-oauth2-demo/README.md) показват реален клиент и Spring
сървър за оторизация. Тази лабораторна работа не изисква нито едното.

| Език | Среда за изпълнение | Фиксирана версия на SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Няма; TypeScript `6.0.3` за компилацията | [Решение на TypeScript](solution/typescript/README.md) |
| HTTP | Всеки Markdown-прегледник | Няма | [Транскрипти](#run-the-lab) |

Не са нужни облачни ресурси, акаунти или мрежов достъп. Портът на TypeScript
изпълнява основния договор със същите локални издатели. Той не повтаря
всеки тест на Python; вижте README.

Предвидете от 60 до 90 минути.

## Запознайте се с участниците

| Участник | Идентификатор | Роля |
| --- | --- | --- |
| Корпоративен IdP | `https://idp.example.com` | Вписва потребители и издава ID токени и ID-JAG |
| MCP сървър за оторизация, клиент 1 | `https://auth.example.com/tenant1` | Издава токени за достъп и за двата MCP сървъра. Издателят му съдържа път. |
| MCP сървър за оторизация, клиент 2 | `https://auth.example.com/tenant2` | Използва се само когато сървърът за бележки се премести |
| MCP сървър A | `https://mcp.example.com/notes` | Инструменти за бележки: `list_my_notes`, `create_note`, `index_stats` |
| MCP сървър B | `https://mcp.example.com/reports` | Инструмент за отчети: `nightly_summary` |
| Потребители | `00u-alice` (финанси), `00u-bob` (продажби) | Корпоративната политика дава на finance права за четене и запис, а на sales — само за четене |

Клиентите са `notes-desktop` (настолно приложение, в което потребителят се вписва),
`notes-agent` (AI агент, за когото гарантира корпоративният IdP), и две услуги
без потребител: `notes-indexer` и `nightly-report-bot`.

## Три начина за получаване на токен за достъп

### Делегиране от потребител с код за оторизация и PKCE

Това е основният поток на MCP. Алиса използва настолно приложение. Приложението изпраща браузъра ѝ
към MCP сървъра за оторизация с предизвикателство PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) и параметър `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) за посочване на
MCP сървъра. Полученият токен за достъп се отнася за Алиса и е предназначен за този конкретен
сървър.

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

Когато `create_note` се върне `403 insufficient_scope`, приложението изпълнява
[потока за допълнително удостоверяване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
и иска обединението на разрешенията, поискани преди това, и тези, които посочва
предизвикателството (SEP-2350). Вижте [транскрипт 01](transcripts/01-user-delegation.md).

### Взаимодействие между машини с разширението client credentials

Нощна задача няма потребител. Тя доказва собствената си идентичност с подписано клиентско
твърдение ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) и използва
гранта `client_credentials` . Няма браузър и екран за съгласие.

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

Вижте [транскрипт 02](transcripts/02-client-credentials.md). Той показва и
`notes-indexer`, втора услуга, която се удостоверява със споделена тайна на клиента.

### Корпоративно управлявана оторизация

Алиса вече се е вписала в AI агент чрез IdP на компанията си, затова агентът
разполага с нейния ID токен. Агентът моли IdP да обмени този ID токен за
Identity Assertion JWT Authorization Grant (ID-JAG) чрез обмен на токени
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). След това той представя
ID-JAG на MCP сървъра за оторизация с JWT bearer grant. Алиса не вижда
екран за съгласие, а политиката на IdP определя какво може да прави агентът.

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

Вижте [транскрипт 03](transcripts/03-enterprise-managed-authorization.md). Последната му
заявка изпраща ID-JAG директно до MCP сървъра, който го отхвърля.

## Прочетете издателя и аудиторията на всеки токен

### Издатели и аудитории при обмена на ID-JAG

Три токена, два издателя, три аудитории. Всеки токен е валиден само за
следващата стъпка. Етикетите са действителните стойности на твърденията от фиктивните данни, а тест
ги сравнява с токените, предадени по мрежата.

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

- Аудиторията на **ID токена**'е SSO клиентът (`notes-agent-sso`). Той доказва, че
  Алиса се е вписала в агента. Не е валиден никъде другаде.
- Аудиторията на **ID-JAG**'е издателят на MCP сървъра за оторизация. Спецификацията EMA гласи, че обменът на токени
  според спецификацията `audience` "**ТРЯБВА** да бъде идентификаторът на издателя на
  Resource Authorization Server", а `resource`, ако е зададено,
  "**ТРЯБВА** да бъде идентификаторът на ресурса на MCP сървъра"
  ([раздел 4 на EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Аудиторията на **токена за достъп**'е MCP сървърът. Сървърът за оторизация
  "**ТРЯБВА**" да го ограничи „до MCP сървъра, идентифициран чрез твърдението `resource` claim
  в ID-JAG“ (раздел 5.1 на EMA).

MCP сървърът приема само `at+jwt` токени
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) от собствения си
сървър за оторизация, като той самият е аудиторията. Затова никога не приема
ID-JAG, въпреки че Алиса е субектът и на двата токена.

### Издатели и аудитории в договора за client credentials

При M2M клиентът издава собственото си твърдение и никъде няма потребител.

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

Разширението client credentials гласи, че стойността на твърдението за `iss` и `sub` е
идентификаторът на клиента, а стойността на `aud` е идентификаторът на издателя на сървъра за оторизация „като
единствена стойност“, а не URL адресът на крайната точка за токени
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Фиктивната реализация отхвърля твърдение, адресирано до крайната точка за токени, и
отхвърля повторно използвано твърдение.

### Всеки токен в лабораторната работа

| Токен | Издател (`iss`) | Субект (`sub`) | Аудитория (`aud`) | Действа от името на | Проверява се от |
| --- | --- | --- | --- | --- | --- |
| Токен за достъп при делегиране от потребител | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Алиса, чрез `notes-desktop` | MCP сървър A |
| Клиентско твърдение | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Никой. То доказва идентичността на клиента. | MCP сървър за оторизация |
| Токен за достъп с client credentials | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Самата услуга | MCP сървър B |
| ID токен | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Алиса, която се вписва в агента | Агентът |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Алиса, чрез `notes-agent` | MCP сървър за оторизация |
| Токен за достъп EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Алиса, чрез `notes-agent` | MCP сървър A |

Токен за сървър B се отхвърля от сървър A, както и токен с двата
сървъра в аудиторията си, токен от клиент 2, токен, в който е посочен кореновият издател
`https://auth.example.com`и токен с изтекъл срок. Всеки от тях получава
`401 invalid_token`.

## Идентичност на услуга срещу делегиране от потребител

И двете разширения пропускат браузъра, затова лесно могат да се объркат. Разликата е
за кого е токенът. Тук `notes-indexer` използва client credentials, а
`notes-agent` използва EMA за същия сървър за бележки.

| Въпрос | Client credentials (идентичност на услуга) | Корпоративно управлявана оторизация (делегиране от потребител) |
| --- | --- | --- |
| Разширение | `io.modelcontextprotocol/oauth-client-credentials` (Стабилно) | `io.modelcontextprotocol/enterprise-managed-authorization` (Стабилно) |
| Кой го стартира | Планирана задача, без присъстващ потребител | Алиса чрез AI агент, в който се е вписала |
| Кой гарантира самоличността на заявителя | Самият клиент — чрез тайна или подписано твърдение | Корпоративният IdP — чрез ID-JAG за Алиса |
| Grant на MCP сървъра за оторизация | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Пренасочване на браузъра | Няма | Няма. Агентът никога не посещава крайната точка за оторизация на MCP сървъра за оторизация. |
| Токен за достъп `sub` | `notes-indexer`, клиентът | `00u-alice`, потребителят |
| Токен за достъп `client_id` | `notes-indexer` | `notes-agent` |
| Токен за достъп `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Кой ограничава обхватите | Разрешенията на сървъра за оторизация за този клиент (`notes:read`) | Политиката на IdP за групата на потребителя, а след това сървърът за оторизация |
| `list_my_notes` (действа от името на потребител) | 403 `user_delegation_required` | 200, действайки от името на `00u-alice` |
| `index_stats` (инструмент за услуга) | 200, без потребител: услугата действа от свое име | 200, действайки от името на `00u-alice` |
| Токен за обновяване | Няма. Заявете нов токен със същите идентификационни данни. | Няма. Вземете нов ID-JAG от IdP. |

Токенът с идентификационни данни на клиента има `sub` равно на `client_id`. Сървърът за бележки
третира това като „няма потребител“ и отказва инструменти, които действат от нечие име. Това е политика на сървъра
в тази лабораторна среда, а не правило на разширението. Вашият сървър решава кои
инструменти може да извиква дадена услуга. Никога не позволявайте на клиентски идентификатор, който случайно съвпада с идентификатора на потребител
да действа като този потребител; сървърът за оторизация в тази лабораторна среда отказва да
регистрира такъв клиент.

Политиката работи по същия начин и чрез EMA. Боб е в отдела по продажби, затова IdP му дава
`notes:read` само достъп за четене. Когато `create_note` поиска `notes:write`, агентът повишава
нивото, но IdP все още разрешава само четене и агентът спира с
`403 insufficient_scope` вместо да опита отново.

## Договаряне на разширението и резервен вариант, когато то липсва

Разширенията са незадължителни: „Разширенията са незадължителни и никога не са активни по подразбиране“
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Всяка страна посочва какво поддържа:

- Клиентът включва разширението във всяка заявка в
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. Транскриптите
  показват това във всяка `tools/call`.
- За EMA клиентът проверява метаданните на сървъра за оторизация на MCP за
  `urn:ietf:params:oauth:grant-profile:id-jag` в
  `authorization_grant_profiles_supported` (раздел 6 на EMA), а метаданните на IdP за
  в `urn:ietf:params:oauth:token-type:id-jag` в
  `identity_chaining_requested_token_types_supported`.
- За идентификационните данни на клиента сървърът за оторизация посочва `client_credentials`
  в `grant_types_supported`. Сървърът на MCP може също да обяви разширението в
  своите `server/discover` възможности, което според разширението е незадължително, но
  препоръчително.

Когато някоя от страните не поддържа разширение, „поддържащата страна трябва
или да се върне към поведението на основния протокол, или да отхвърли заявката с
подходяща грешка, ако разширението е задължително“
([Плавно деградиране](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Лабораторната среда проверява и двата резултата:

| Ситуация | Действие на клиента | Достъпът е предоставен |
| --- | --- | --- |
| Сървърът за оторизация не обявява профила ID-JAG, а агентът има резервен вариант | Използва основния поток с код за оторизация. Не извиква IdP. | Същото `notes:read` което би поискал |
| Същото, но агентът изисква EMA | Генерира `ExtensionUnavailable` преди да изпрати каквато и да е заявка за токен | Нищо |
| Сървърът за оторизация не поддържа `client_credentials` | Генерира `ExtensionUnavailable`. Не се изпращат идентификационни данни. | Нищо |
| Сървърът на MCP не обявява разширението за идентификационни данни на клиента | Все още работи: метаданните на сървъра за оторизация определят | `reports:read` само |

Връщането към резервния вариант никога не означава да се поиска повече. Клиентът, който използва резервния вариант, заявява
обхватите, посочени от сървъра на MCP, а не нещо, което разширението може да е разрешило. Вижте
[транскрипт 04](transcripts/04-extension-not-advertised.md).

## Откриване на метаданни за издател с път

Издателят на наемател 1 има път: `https://auth.example.com/tenant1`. Има два
начина да се постави `/.well-known/` име в URL адрес като този:

- **Вмъкване в пътя** поставя добре познатото име между хоста и пътя.
- **Добавяне към пътя** добавя добре познатото име след пътя.

За URL адреси на издатели с компоненти на пътя „клиентите **ТРЯБВА** да изпробват крайните точки в следния
ред на приоритет“
([Откриване на сървър за оторизация](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Метаданни на сървъра за оторизация OAuth 2.0 с вмъкване в пътя:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Откриване на OpenID Connect с вмъкване в пътя:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Откриване на OpenID Connect с добавяне към пътя:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

За издател без път, например IdP, клиентът изпробва
`/.well-known/oauth-authorization-server` и след това
`/.well-known/openid-configuration` в корена.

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

Тестовата среда може да предостави метаданните на наемател 1 на всеки от трите URL адреса. Тя също
предоставя примамка в корена на хоста, която посочва издател `https://auth.example.com`
и предлага обхват `notes:admin` . Клиентът спира при първия `200`, никога не
заявява URL адреса в корена и отказва всеки документ, чийто `issuer` не съвпада точно с
издателя, който е потърсил. Спецификацията гласи, че ако издателите се различават,
„клиентът **НЕ ТРЯБВА** да използва метаданните“. MCP Python SDK съставя същия
списък, а тест сравнява двата. Вижте
[транскрипт 05](transcripts/05-pathful-issuer-discovery.md), където първите два
URL адреса връщат `404`.

## Не разчитайте на токен за обновяване

Правилата за [токените за обновяване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) дават на клиентите разрешение, а не обещание. Клиентът "**МОЖЕ** да добави
`offline_access` към параметъра `scope` „когато сървърът за оторизация го посочва в
своя `scopes_supported`“, но той "**НЕ ТРЯБВА** да приема, че токените за обновяване ще бъдат
издавани; AS запазва правото си на преценка“. Сървърите на MCP "**НЕ БИВА**" да посочват
`offline_access` в метаданните си за защитения ресурс.

Наемател 1 посочва `offline_access` и разрешението `refresh_token` , но в този
сценарий отказва да издаде такъв. Той предоставя `notes:read` и пропуска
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

Клиентът не опитва отново с допълнителни обхвати и не изпраща заявка за обновяване
без да разполага с токен за нея. Когато токенът за достъп изтече, той оторизира отново
със същите обхвати, които е заявил първия път. Вижте
[транскрипт 06](transcripts/06-refresh-token-declined.md).

Навсякъде в лабораторната среда важат две свързани правила:

- Обновяването никога не разширява обхвата. Заявка за обновяване, която иска повече от
  първоначално предоставеното, получава `invalid_scope`
  ([раздел 6 на RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  токенът за обновяване не може да се използва за друг ресурс, а всеки ротираn токен за обновяване
  може да се използва веднъж. За по-голям обхват винаги трябва отново да се пита потребителят.
- Токените за достъп EMA не се придружават от токен за обновяване. Сървърът за оторизация
  „НЕ БИВА да връща токен за обновяване“ за ID-JAG, а клиентът получава нов
  ID-JAG, когато токенът за достъп изтече
  ([раздел 4.4.3 на ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Проверка на три различни издателя

„Издател“ се появява в три отделни проверки и всяка от тях спира различна
атака:

| Проверка | Сравнение | Спрямо | Правило | При несъответствие |
| --- | --- | --- | --- | --- |
| Издател в метаданните | `issuer` в документа с метаданни | Издателя, от който сте съставили URL адреса | [раздел 3.3 на RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Не използвайте метаданните |
| Издател в отговора за оторизация | `iss` при пренасочването обратно към приложението ви | Издателя, към когото сте изпратили потребителя | [раздел 2.4 на RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Не използвайте кода и не показвайте грешката |
| Издател на токена за достъп | `iss` заявката в токена | Собствения сървър за оторизация на сървъра на MCP | [раздел 4 на RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Втората проверка спира атаката със смесване, при която злонамерен сървър за оторизация
подмамва приложението ви да му изпрати кода на друг сървър. Клиентите на MCP "**ТРЯБВА**
да приложат проверката в раздел 2.4 на RFC 9207, преди да предадат
кода за оторизация на която и да е крайна точка за токени“ и да сравнят с обикновено сравнение на низове
без преобразуване на регистъра и нормализиране на наклонената черта в края
([Проверка на отговора за оторизация](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` в отговора | Действие на клиента |
| --- | --- | --- |
| `true` | Налице | Сравнява се със записания издател |
| `true` | Липсва | Отхвърляне на отговора |
| `false` или липсва | Налице | Сравнява се със записания издател |
| `false` или липсва | Липсва | Продължаване |

Тестовете в лабораторната среда проверяват всеки ред от тази таблица спрямо
`validate_authorization_response_iss`на MCP Python SDK и проверяват, че несъответствието спира
клиента, преди да бъде изпратена каквато и да е заявка за токен. Примерът на TypeScript в
[Сигурност на MCP](../../02-Security/samples/cimd-dcr-auth/README.md) съдържа същите
проверки в
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
„несъответствието на издателя трябва да спре процеса преди размяната на токени“.

> [!WARNING]
> Тема на токена не ви казва кой го е издал. ID-JAG и токенът за достъп са и двата за
> един и същ субект `00u-alice`. Винаги проверявайте `iss`, `aud`, както и `typ`
> и се доверявайте само на издателите, които сте конфигурирали.

## Регистрирайте се веднъж за всеки сървър за оторизация

Клиентите, които поддържат всички опции, "**ТРЯБВА ДА**" се регистрират в този ред
([Регистрация на клиента](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Предварително регистрирана информация за клиента за този сървър за оторизация.
2. Документ с метаданни на клиент (CIMD), когато сървърът за оторизация задава
   `client_id_metadata_document_supported`.
3. Динамична регистрация на клиент (DCR), която е отхвърлена и се запазва за
   обратна съвместимост.
4. Попитайте потребителя.

Идентификационните данни принадлежат на сървъра за оторизация, който ги е издал. Клиентите
"**ТРЯБВА** да свързват тези идентификационни данни с конкретния сървър за оторизация,
който ги е издал, като ключ използват неговия `issuer` идентификатор“, и
"**НЕ ТРЯБВА** „да използват повторно идентификационни данни на клиент от друг сървър за оторизация“
(същата страница, Привързване към сървъра за оторизация).

В [транскрипт 07](transcripts/07-client-registration.md), сървърът за бележки
преминава от наемател 1 към наемател 2. Три настолни клиента разполагат с `notes-desktop`,
идентификационни данни, издадени от наемател 1, затова никой от тях не ги изпраща на наемател 2:

- Клиентът CIMD използва HTTPS идентификатора си на клиент, който работи на всеки сървър за оторизация,
  поддържащ CIMD. Той никога не извиква крайната точка за регистрация.
- Клиентът DCR, който пропуска `application_type` , бива отхвърлен, защото OIDC
  го третира като `web` а приложение с `web` не може да използва URI за пренасочване към loopback адрес. Клиентите DCR
  клиенти "**ТРЯБВА** да посочат подходящ `application_type`".
- Клиент DCR, който изпраща `application_type: "native"` успява и съхранява
  новия идентификатор на клиента при издателя на наемател 2.

DCR също не може да създаде идентичност на услуга. Сървърът за оторизация в тази
лабораторна среда регистрира само публични клиенти с разрешенията `authorization_code` и
`refresh_token` а документ CIMD не може сам да си предостави
`client_credentials`.

## Изпращайте метаданни в заявката, които сървърът може да проверява

Всяка заявка на MCP в транскриптите съдържа `Mcp-Method` и `Mcp-Name`
заглавки заедно с тялото JSON-RPC
([HTTP с потоково предаване](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Тестовият сървър на MCP проверява токена, след което отхвърля заявка, чиито заглавки
не съответстват на тялото, с HTTP `400` и грешка JSON-RPC `-32020`, преди да
изпълни който и да е инструмент. Клиентът
също изпраща версията на протокола и информацията за клиента в `_meta` при всяка
заявка, защото няма сесия, която да ги запомни.

## Изпълнение на лабораторната среда

Следвайте [решението на Python](solution/python/README.md) за настройка, след което стартирайте
демонстрацията от `solution/python`:

```powershell
python -W error demo.py
```

Демонстрацията изпълнява осем сценария и отпечатва един JSON отчет. Записаните HTTP
транскрипти показват същите заявки по мрежата:

| Транскрипт | Какво да търсите |
| --- | --- |
| [01 Делегиране от потребител](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` в пренасочването, повишаване на нивото до `notes:read notes:write` |
| [02 Идентификационни данни на клиента](transcripts/02-client-credentials.md) | Заявка на клиента, `sub` е равно на `client_id`, `403 user_delegation_required` |
| [03 Оторизация, управлявана от предприятието](transcripts/03-enterprise-managed-authorization.md) | Обмен на токени `audience`, предоставяне на JWT bearer, ID-JAG отхвърлен от сървъра на MCP |
| [04 Разширението не е обявено](transcripts/04-extension-not-advertised.md) | Без заявка към IdP, резервен вариант — поток с код за оторизация |
| [05 Откриване на издател с път](transcripts/05-pathful-issuer-discovery.md) | Два `404` отговора, а след това метаданни на третия URL адрес |
| [06 Отказан токен за обновяване](transcripts/06-refresh-token-declined.md) | `offline_access` заявен, `notes:read` предоставен, повторно упълномощаване |
| [07 Регистрация на клиент](transcripts/07-client-registration.md) | CIMD, отхвърлена заявка за DCR, след това `application_type` `native` |

### Очакван резултат

Тук отчетът е съкратен: някои ключове са пропуснати, а всяка показана стойност
съвпада точно с демонстрацията. Тест проверява този блок спрямо `demo.py`.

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

## Проверка на поведението

От `solution/python`изпълнете:

```powershell
python -W error -m pytest -q
```

Очакват се 33 успешно преминали теста. Всеки тест завършва с одит, който чете журнала
на заявките, проверява всеки издаден или приет токен и го сравнява с
ограниченията от конфигурацията: обхватите, зададени от всеки MCP сървър, разрешените обхвати за всяка
услуга и политиката на IdP за всяка група. Токенът за обновяване също се проверява
спрямо разрешението, от което произхожда. Така нито един тест не може да премине, ако някой поток незабелязано
разшири достъпа, а метатест доказва, че одитът засича всеки вид разширяване.

| Критерий | Тест |
| --- | --- |
| Издателите и аудиториите в диаграмата за обмен ID-JAG съвпадат с реалните токени | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Издателите и аудиториите в диаграмата на договора за клиентски идентификационни данни съвпадат с реалните токени | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Таблицата за идентичност на услугата спрямо делегиране на потребител съвпада с тестовите набори | `test_c2_service_identity_versus_user_delegation_table` |
| Само локални метаданни, без активирани сокети | `test_c3_all_metadata_comes_from_local_fixtures` |
| Издател с път: вмъкване, а след това добавяне, в реда на SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Сървърът за упълномощаване отказва токен за обновяване и клиентът се упълномощава повторно със същите обхвати | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Делегиране на потребител с PKCE и `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Три отделни аудитории, а MCP сървърът никога не приема ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Токен с грешна аудитория се отхвърля | `test_wrong_audience_token_rejected` |
| Резервен вариант, когато EMA не е обявена | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Клиентски идентификационни данни не се поддържат | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` несъответствието се отхвърля преди заявката за токен | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Три проверки на издателя са отделни | `test_three_issuer_checks_are_distinct` |
| Обхватът никога не се разширява при обновяване | `test_refresh_never_broadens_scope` |
| EMA се подновява с нов ID-JAG, а не с токен за обновяване | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Сървърът за упълномощаване отхвърля невалидни ID-JAG: грешен `aud`, `resource`, `client_id`, `typ`, или ключ за подписване, изтекъл срок на валидност, липсващ субект или обхват извън ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP прилага политиката за групата и правилата за аудитория при обмена на токени | `test_idp_enforces_policy_on_token_exchange` |
| Клиентските идентификационни данни остават в рамките на разрешените обхвати за всяка услуга | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| И двете крайни точки за токени отхвърлят множество методи за удостоверяване на клиента с HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` и `Mcp-Name` трябва да съответстват на тялото на заявката | `test_mcp_request_headers_must_match_body` |
| Идентификационни данни, индексирани по издател | `test_credentials_keyed_by_issuer_after_server_moves` |
| Ред на регистрация, CIMD и DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Доставчиците на MCP Python SDK работят с тестовите набори | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Одитът засича разширяването | `test_audit_detects_each_kind_of_broadening` |
| Транскриптите и този README съвпадат с тестовите набори | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Портът на [TypeScript](solution/typescript/README.md) изпълнява тестове със
същия одит. От `solution/typescript`изпълнете `npm ci`, `npm run build`и
`npm test`. Те обхващат трите аудитории, отхвърлянето на грешна аудитория,
резервния вариант и коректния отказ при него, несъответствието по RFC 9207 `iss` и отказания
токен за обновяване, откриването на издател с път и идентификационните данни, индексирани по издател.

## Изпробвайте с реален клиент

За да повторите лабораторното упражнение с реален доставчик на идентичност, първо проверете публикуваните му
метаданни. Потърсете `authorization_grant_profiles_supported` на MCP
сървъра за упълномощаване и `identity_chaining_requested_token_types_supported`
при IdP. Ако липсва някой от тях, доставчикът не поддържа EMA и вашият
клиент трябва да използва резервния вариант, както в транскрипт 04. След това сравнете декодираните токени
с таблицата в [Всеки токен в лабораторното упражнение](#every-token-in-the-lab).

> [!NOTE]
> Това лабораторно упражнение не е изпълнявано с Microsoft Entra ID, Okta или друг
> хостван IdP. Не е потвърдено дали даден доставчик издава ID-JAG и с какви твърдения.
> **НЕПОТВЪРДЕНО** в това упражнение. Урокът за [Entra ID](../mcp-security-entra/README.md)
> показва работеща настройка за делегиране на потребител с реален клиент.

## Какво не потвърждава това лабораторно упражнение

Тези аспекти са извън обхвата на изпълнените тестове и всеки от тях е обозначен като **НЕПОТВЪРДЕНО**:

- Поведение на реални доставчици на идентичност, включително Microsoft Entra ID и Okta.
- Реална мрежова комуникация и TLS. Всички заявки са извиквания на функции в рамките на процеса.
- Части от лабораторното упражнение за Python, които портът на TypeScript не повтаря, например
  тестовете на доставчика от SDK и регистрацията чрез CIMD и DCR. Те са изброени в README.
- Проверка на Markdown и изобразяване на Mermaid в този README.
- Пълно съответствие на MCP сървъра. Тестовият сървър отговаря `tools/call` само.
  Обектът capabilities е този, който би съдържал резултат `server/discover` на
  но сървърът не обслужва метода `server/discover` .
- Твърденията SAML или токените за обновяване на IdP като субект на обмена на токени.
- Управление на ключове в продукционна среда. Тестовите набори генерират временни ключове при стартиране.

## Връзка с другите уроци

- [Сигурност на MCP](../../02-Security/README.md) представя OAuth за MCP и съдържа
  пример на TypeScript за CIMD и DCR.
- [Entra ID](../mcp-security-entra/README.md) издава общи токени за достъп на Entra
  за делегиране на потребител. В него не е показан обменът ID-JAG.
- [Демонстрацията на OAuth 2.0](../mcp-oauth2-demo/README.md) изпълнява сървър за упълномощаване на Spring
  с `client_credentials`. Тя предхожда договора за разширението за
  клиентски идентификационни данни, например аудиторията на клиентското твърдение.

## Произход на източниците

Проверено на 2026-12-03 спрямо публикуваните по-долу страници. И двете разширения за упълномощаване
са обозначени като **Стабилни** в
[прегледа на разширенията](https://modelcontextprotocol.io/extensions/overview).

### Нормативни източници

| Тема | Източник | Състояние |
| --- | --- | --- |
| EMA: обмен на токени `audience` и `resource` (ТРЯБВА), аудитория на токена за достъп (ТРЯБВА), откриване чрез `authorization_grant_profiles_supported` | [Преглед на EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Спецификация EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) раздели 4, 5.1, 6 | SEP-990, стабилно |
| Формат ID-JAG, `typ` `oauth-id-jag+jwt`, без токен за обновяване (НЕ СЛЕДВА), метаданни на IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) раздели 4.4.1, 4.4.3, 7 | Интернет-чернова на IETF |
| Клиентски идентификационни данни: клиентско твърдение `iss`, `sub`, и `aud` (само издател), възможност на клиента в `_meta`, незадължително обявяване от сървъра | [Клиентски идентификационни данни на OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [Спецификация 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, стабилно |
| Разширенията са по избор; използвайте резервен вариант или отказвайте, когато не се поддържат | [Преглед на разширенията](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Текущо |
| Ред на откриване на издател с път (ТРЯБВА), точен издател в метаданните (ТРЯБВА) | [Откриване на сървъра за упълномощаване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (МОЖЕ), токен за обновяване не се подразбира (НЕ ТРЯБВА), не е в метаданните на ресурса (НЕ СЛЕДВА) | [Токени за обновяване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Заявката за повишаване на нивото на достъп иска обединението на обхватите | [Поток за упълномощаване с повишаване на нивото на достъп](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Отговорът за упълномощаване `iss` проверка (ТРЯБВА), без нормализиране (НЕ ТРЯБВА) | [Проверка на отговора за упълномощаване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Ред на регистрация (СЛЕДВА), `application_type` (ТРЯБВА), идентификационни данни, индексирани по издател (ТРЯБВА) | [Регистрация на клиент](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR е оттеглен |
| Обновяването не може да разшири обхвата | [RFC 6749, раздел 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL адресите на метаданните и издателят съвпадат | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) раздели 3.1 и 3.3 | RFC |
| Токен за достъп `typ` `at+jwt` и `iss` и `aud` проверки | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) раздел 4 | RFC |
| Обмен на токени, предоставяне на JWT bearer и клиентски твърдения, PKCE, индикатори за ресурси, метаданни на защитени ресурси | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Практика в лабораторното упражнение, не спецификация

- Грешката `user_delegation_required` и правилото, според което токените за услуги не могат да
  извикват инструменти за потребители, са политика на сървъра в това лабораторно упражнение.
- Политиката на IdP за групи, разрешените обхвати за всяка услуга и
  решението на сървъра за упълномощаване да изключи `offline_access` са настройки на тестовите набори.
- Повторното упълномощаване със същите обхвати след отказан токен за обновяване е безопасна
  практика, която следва от посоченото по-горе „НЕ ТРЯБВА“. Спецификацията не
  предписва какво да прави клиентът след това.
- Отказът на клиентски идентификатор, съвпадащ със субект на потребител, отхвърлянето на повторно използвани
  твърдения и ограничаването на срока на валидност на твърдение до 300 секунди са мерки за укрепване
  на сигурността.
- `X-Fixture-User` замества браузърна сесия. Реалните сървъри за упълномощаване
  използват бисквитки и страница за вход.

Назад към [Разширени теми](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->