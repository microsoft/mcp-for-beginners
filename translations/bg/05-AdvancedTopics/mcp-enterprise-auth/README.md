# Кой е издал този токен и за кого е предназначен?

> Този урок е съобразен с [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Всеки токен за достъп отговаря на два въпроса: кой го е издал и за кого е предназначен. В
тази лабораторна работа изпълнявате три начина за получаване на токен за MCP сървър, един до друг,
срещу локални тестови данни. След това проверявате издателя на всеки токен (`iss`), субекта
(`sub`)и аудиторията (`aud`), а също така наблюдавате как сървърите отхвърлят токени, които
отговарят неправилно на който и да е от двата въпроса.

Представете си офис сграда. Една **пропуск за посетител** е делегиране от потребител: рецепцията
го отпечатва за един гост, за един етаж, след като гостът влезе в системата. Един **пропуск за
доставен ван** е удостоверяване с идентификационни данни на клиент: той позволява на превозно средство да влезе, но зад него не стои човек,
затова не може да отвори ничий офис. Един **служебен пропуск** е издаден от централния
офис — това е Enterprise-Managed Authorization (EMA): централният офис гарантира за
служителя, а местната рецепция заменя писмото с пропуск за етаж. Никой
не използва писмото от централния офис, за да отвори директно врата.

Лабораторната работа обхваща две стабилни разширения за оторизация, една промяна в начина, по който клиентите
откриват метаданни, и проверките, които не позволяват злоупотреба с токени:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, стабилно)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, стабилно)
- [откриване на сървър за оторизация](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  за издатели с път (SEP-2351)
- [токени за обновяване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  които сървърът за оторизация може да откаже да издаде (SEP-2207)
- проверки на издателя в отговора за оторизация
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), както и клиентски
  идентификационни данни, съхранявани за всеки издател

> [!IMPORTANT]
> Всичко тук е учебна тестова постановка. Доставчикът на идентичност, сървърите за оторизация
> и MCP сървърите са Python обекти, които подписват токени с временни
> ключове ES256 и фиксиран часовник. Заявките никога не напускат процеса. Не копирайте
> тестовата постановка в продукционна среда. Вместо това използвайте своя доставчик на идентичност и MCP SDK.

## Цели на обучението

- Начертайте трите потока: делегиране от потребител с authorization code и PKCE,
  комуникация между машини (M2M) с разширението client credentials и
  обмена на удостоверение за идентичност срещу токен за достъп.
- Посочете издателя, субекта и аудиторията на всеки токен във всеки поток и
  обяснете защо ID токенът, ID-JAG и токенът за достъп имат три
  различни аудитории.
- Сравнете самоличността на услуга с потребител, делегиран чрез корпоративния
  доставчик на идентичност (IdP).
- Установете кога сървърът за оторизация не обявява дадено разширение и преминете
  към основния поток или прекратете изпълнението коректно.
- Съставете URL адресите за метаданни за издател с път в изисквания от MCP ред.
- Обработете отказ на сървър за оторизация да издаде токен за обновяване,
  без да искате повече достъп.
- Разграничете трите проверки на издателя: издател в метаданните, издател в отговора за оторизация
  и издател на токена за достъп.
- Съхранявайте идентификационните данни на клиента по издател на сървъра за оторизация и ги регистрирайте в
  препоръчителния ред.

## Предварителни изисквания

Прочетете разделите за OAuth в [сигурността на MCP](../../02-Security/README.md). Урокът за
[Entra ID](../mcp-security-entra/README.md) и
[демонстрацията на OAuth 2.0](../mcp-oauth2-demo/README.md) показват реален клиент и Spring
сървър за оторизация. Тази лабораторна работа не изисква нито едно от двете.

| Език | Среда за изпълнение | Фиксирана версия на SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Няма; TypeScript `6.0.3` за компилацията | [Решение на TypeScript](solution/typescript/README.md) |
| HTTP | Всеки Markdown визуализатор | Няма | [Транскрипции](#run-the-lab) |

Не са необходими облачни ресурси, акаунти или мрежов достъп. Портът на TypeScript
изпълнява основния договор с помощта на същите локални издатели. Той не повтаря
всеки тест на Python; вижте README.

Предвидете от 60 до 90 минути.

## Запознайте се с участниците

| Участник | Идентификатор | Роля |
| --- | --- | --- |
| Корпоративен IdP | `https://idp.example.com` | Вписва потребителите и издава ID токени и ID-JAG |
| MCP сървър за оторизация, клиент 1 | `https://auth.example.com/tenant1` | Издава токени за достъп и за двата MCP сървъра. Неговият издател има път. |
| MCP сървър за оторизация, клиент 2 | `https://auth.example.com/tenant2` | Използва се само когато сървърът за бележки бъде преместен |
| MCP сървър A | `https://mcp.example.com/notes` | Инструменти за бележки: `list_my_notes`, `create_note`, `index_stats` |
| MCP сървър B | `https://mcp.example.com/reports` | Инструмент за отчети: `nightly_summary` |
| Потребители | `00u-alice` (финанси), `00u-bob` (продажби) | Корпоративните правила разрешават на финансите четене и запис, а на продажбите — само четене |

Клиентите са `notes-desktop` (настолно приложение, в което потребителят влиза),
`notes-agent` (AI агент, за когото гарантира корпоративният IdP), както и две услуги
без потребител: `notes-indexer` и `nightly-report-bot`.

## Три начина за получаване на токен за достъп

### Делегиране от потребител с authorization code и PKCE

Това е основният поток на MCP. Алис използва настолно приложение. Приложението изпраща браузъра ѝ
към MCP сървъра за оторизация с PKCE предизвикателство
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) и параметър `resource`
параметър ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) , указващ
MCP сървъра. Полученият токен за достъп се отнася до Алис и е предназначен за този единствен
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

Когато `create_note` върне отговор `403 insufficient_scope`, приложението изпълнява
[потока за допълнително удостоверяване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
и иска обединението на поисканото преди това и на онова, което предизвикателството
посочва (SEP-2350). Вижте [транскрипция 01](transcripts/01-user-delegation.md).

### Комуникация между машини с разширението client credentials

Нощно задание няма потребител. То доказва собствената си самоличност с подписано клиентско
удостоверение ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) и използва
разрешението `client_credentials` . Няма браузър и екран за съгласие.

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

Вижте [транскрипция 02](transcripts/02-client-credentials.md). Показан е и
`notes-indexer`, втора услуга, която се удостоверява с клиентска тайна.

### Управлявана от предприятието оторизация

Алис вече е влязла в AI агент през IdP на компанията си, така че агентът
разполага с нейния ID токен. Агентът иска от IdP да размени този ID токен за
Identity Assertion JWT Authorization Grant (ID-JAG) чрез размяна на токени
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). След това изпраща
ID-JAG към MCP сървъра за оторизация с разрешението JWT bearer. Алис не вижда
екран за съгласие, а правилата на IdP определят какво може да прави агентът.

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

Вижте [транскрипция 03](transcripts/03-enterprise-managed-authorization.md). Последната
заявка изпраща ID-JAG директно към MCP сървъра, който го отхвърля.

## Проверете издателя и аудиторията на всеки токен

### Издатели и аудитории при размяната на ID-JAG

Три токена, два издателя, три аудитории. Всеки токен е валиден само за
следващия етап. Етикетите са действителните стойности на claim от тестовата постановка, а тест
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

- Аудиторията на **ID токена**'е клиентът на SSO. Той доказва, че (`notes-agent-sso`)Алис е влязла в агента. Не е валиден никъде другаде.
  Той доказва, че
- Аудиторията на ID-JAG е издателят на MCP сървъра за оторизация. Спецификацията EMA **на ID-JAG**'посочва, че размяната на токени
  трябва `audience` "**да е идентификаторът на издателя** на Resource Authorization Server, а
  трябва `resource`, ако е зададено,
  "**да е идентификаторът на ресурса** на MCP Server"
  ([раздел 4 на EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Аудиторията на **токена за достъп**'е MCP сървърът. Сървърът за оторизация
  "**трябва**" да го ограничи „до MCP сървъра, посочен от `resource` claim
  в ID-JAG“ (раздел 5.1 на EMA).

MCP сървърът приема само `at+jwt` токени
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) от собствения си
сървър за оторизация, с него самия като аудитория. Ето защо той никога не приема
ID-JAG, макар Алис да е субект и на двата токена.

### Издатели и аудитории в договора client credentials

При M2M клиентът издава собственото си удостоверение и изобщо няма потребител.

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

Разширението client credentials гласи, че `iss` и `sub` на удостоверението трябва да е
идентификаторът на клиента, а `aud` трябва да е идентификаторът на издателя на сървъра за оторизация „като
единствена стойност“, а не URL адресът на крайната точка за токени
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Тестовата постановка отхвърля удостоверение, предназначено за крайната точка за токени, и
отхвърля повторно изпратено удостоверение.

### Всеки токен в лабораторната работа

| Токен | Издател (`iss`) | Субект (`sub`) | Аудитория (`aud`) | Действа от името на | Проверява се от |
| --- | --- | --- | --- | --- | --- |
| Токен за достъп при делегиране от потребител | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Алис, чрез `notes-desktop` | MCP сървър A |
| Клиентско удостоверение | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Никой. То доказва самоличността на клиента. | MCP сървър за оторизация |
| Токен за достъп client credentials | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Самата услуга | MCP сървър B |
| ID токен | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Алис, която влиза в агента | Агентът |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Алис, чрез `notes-agent` | MCP сървър за оторизация |
| Токен за достъп EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Алис, чрез `notes-agent` | MCP сървър A |

Токен за сървър B се отхвърля от сървър A; отхвърля се и токен с двата
сървъра в аудиторията, токен от клиент 2, токен с посочен коренен издател
`https://auth.example.com`и изтекъл токен. Всеки от тях получава
`401 invalid_token`.

## Самоличност на услуга срещу делегиране от потребител

И двете разширения пропускат браузъра, затова лесно могат да се объркат. Разликата е
за кого се отнася токенът. Тук `notes-indexer` използва client credentials, а
`notes-agent` използва EMA за същия сървър за бележки.

| Въпрос | Client credentials (самоличност на услуга) | Управлявана от предприятието оторизация (делегиране от потребител) |
| --- | --- | --- |
| Разширение | `io.modelcontextprotocol/oauth-client-credentials` (Стабилно) | `io.modelcontextprotocol/enterprise-managed-authorization` (Стабилно) |
| Кой го стартира | Планирано задание без присъстващ потребител | Алис чрез AI агент, в който е влязла |
| Кой гарантира за заявителя | Самият клиент — с тайна или подписано удостоверение | Корпоративният IdP — с ID-JAG за Алис |
| Разрешение при MCP сървъра за оторизация | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Пренасочване на браузъра | Няма | Няма. Агентът никога не посещава крайната точка за оторизация на MCP сървъра за оторизация. |
| Токен за достъп `sub` | `notes-indexer`, клиентът | `00u-alice`, потребителят |
| Токен за достъп `client_id` | `notes-indexer` | `notes-agent` |
| Токен за достъп `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Кой ограничава обхватите | Разрешеното от сървъра за оторизация за този клиент (`notes:read`) | Правилата на IdP за потребителската група, а след това — сървърът за оторизация |
| `list_my_notes` (действа от името на потребител) | 403 `user_delegation_required` | 200, действащ от името на `00u-alice` |
| `index_stats` (инструмент за услуга) | 200, без потребител: услугата действа от свое име | 200, действайки от името на `00u-alice` |
| Токен за обновяване | Няма. Заявете нов токен със същите идентификационни данни. | Няма. Вземете нов ID-JAG от IdP. |

Токенът за идентификационни данни на клиента има `sub` равно на `client_id`. Сървърът за бележки
го приема като „няма потребител“ и отказва инструменти, които действат от нечие име. Това е
политика на сървъра в тази лаборатория, а не правило на разширението. Вашият сървър решава кои
инструменти може да извиква дадена услуга. Никога не позволявайте на клиентски идентификатор, който случайно съвпада с идентификатора на потребител,
да действа като този потребител; сървърът за упълномощаване в тази лаборатория отказва да
регистрира такъв клиент.

Политиката действа по същия начин и чрез EMA. Боб е в отдела по продажби, затова IdP му предоставя
`notes:read` само. Когато `create_note` поиска `notes:write`, агентът ескалира
нагоре, IdP продължава да разрешава само четене и агентът спира с
`403 insufficient_scope` вместо да опитва отново.

## Договорете разширението и преминете към резервния вариант, ако липсва

Разширенията са по избор: „Разширенията са по избор и никога не са активни по подразбиране“
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Всяка страна посочва какво поддържа:

- Клиентът включва разширението във всяка заявка в
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. Транскриптите
  го показват във всяка `tools/call`.
- За EMA клиентът проверява метаданните на сървъра за упълномощаване на MCP за
  `urn:ietf:params:oauth:grant-profile:id-jag` в
  `authorization_grant_profiles_supported` (раздел 6 на EMA), а метаданните на IdP за
  в `urn:ietf:params:oauth:token-type:id-jag` в
  `identity_chaining_requested_token_types_supported`.
- За идентификационните данни на клиента сървърът за упълномощаване посочва `client_credentials`
  в `grant_types_supported`. Сървърът на MCP може също да обяви разширението в
  своите `server/discover` възможности, което разширението определя като незадължително, но
  препоръчително.

Когато дадена страна не поддържа разширение, „поддържащата страна трябва или
да премине към поведението на основния протокол, или да отхвърли заявката с
подходяща грешка, ако разширението е задължително“
([Плавно влошаване на функционалността](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Лабораторният тест проверява и двата резултата:

| Ситуация | Действие на клиента | Предоставен достъп |
| --- | --- | --- |
| Сървърът за упълномощаване не обявява профила ID-JAG и агентът има резервен вариант | Използва основния поток с код за упълномощаване. Никога не извиква IdP. | Същите `notes:read` които би поискал |
| Същото, но агентът изисква EMA | Извежда `ExtensionUnavailable` преди да изпрати заявка за токен | Нищо |
| Сървърът за упълномощаване не поддържа `client_credentials` | Извежда `ExtensionUnavailable`. Не се изпращат идентификационни данни. | Нищо |
| Сървърът на MCP не обявява разширението за идентификационни данни на клиента | Все още работи: метаданните на сървъра за упълномощаване определят | `reports:read` само |

Преминаването към резервен вариант никога не означава да поискате повече. Клиентът в резервен режим заявява
обхватите, посочени от сървъра на MCP, а не нещо, което разширението би могло да разреши. Вижте
[транскрипт 04](transcripts/04-extension-not-advertised.md).

## Открийте метаданните на издател с път

Издателят на tenant 1 има път: `https://auth.example.com/tenant1`. Има два
начина да поставите `/.well-known/` име в такъв URL адрес:

- **Вмъкване в пътя** поставя добре познатото име между хоста и пътя.
- **Добавяне към пътя** добавя добре познатото име след пътя.

За URL адреси на издатели с компоненти на пътя „клиентите **ТРЯБВА** да изпробват крайните точки в следния
ред на приоритет“
([Откриване на сървър за упълномощаване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Метаданни на сървъра за упълномощаване OAuth 2.0 с вмъкване в пътя:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Откриване на OpenID Connect с вмъкване в пътя:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Откриване на OpenID Connect с добавяне към пътя:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

За издател без път, като IdP, клиентът опитва
`/.well-known/oauth-authorization-server` и след това
`/.well-known/openid-configuration` в основната директория.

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

Тестовият набор може да предостави метаданните на tenant 1 на всеки от трите URL адреса. Той също така
предоставя примамка в основната директория на хоста, която посочва издател `https://auth.example.com`
и предлага обхват `notes:admin` . Клиентът спира при първия `200`, никога не
заявява URL адреса на основната директория и отказва всеки документ, чийто `issuer` не съвпада точно с
издателя, когото е потърсил. Спецификацията гласи, че ако издателите се различават,
„клиентът **НЕ ТРЯБВА** да използва метаданните“. MCP Python SDK изгражда същия
списък и тест ги сравнява. Вижте
[транскрипт 05](transcripts/05-pathful-issuer-discovery.md), където първите два
URL адреса връщат `404`.

## Не разчитайте на токен за обновяване

Правилата за [токените за обновяване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(в SEP-2207) дават на клиентите разрешение, а не обещание. Клиентът "**МОЖЕ** да добави
`offline_access` към параметъра `scope` “, когато сървърът за упълномощаване посочва
го в `scopes_supported`, и той "**НЕ ТРЯБВА** да приема, че ще бъдат издадени токени за обновяване“; AS запазва правото си на преценка. MCP сървърите
СЛЕДВА ДА НЕ "**посочват**" в метаданните си за защитения ресурс.
`offline_access` в метаданните си за защитения ресурс.

Tenant 1 посочва `offline_access` и разрешението `refresh_token` , но в този
сценарий не издава такъв. Той предоставя `notes:read` и пропуска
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

Клиентът не опитва отново с допълнителни обхвати и не изпраща заявка за обновяване,
за която няма токен. Когато токенът за достъп изтече, той се упълномощава отново
с точно същите обхвати, които е поискал първия път. Вижте
[транскрипт 06](transcripts/06-refresh-token-declined.md).

Навсякъде в лабораторията важат две свързани правила:

- Обновяването никога не разширява обхвата. Заявка за обновяване, която иска повече от
  първоначалното разрешение, получава `invalid_scope`
  ([раздел 6 на RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  токенът за обновяване не може да се прехвърля към друг ресурс, а всеки ротиран токен за обновяване
  може да се използва само веднъж. За по-голям обхват винаги трябва отново да поискате съгласието на потребителя.
- Токените за достъп EMA не включват токен за обновяване. Сървърът за упълномощаване
  „СЛЕДВА ДА НЕ връща токен за обновяване“ за ID-JAG, а клиентът получава нов
  ID-JAG, когато токенът за достъп изтече
  ([раздел 4.4.3 на ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Проверете три различни издателя

„Издател“ се появява при три отделни проверки и всяка спира различна
атака:

| Проверка | Сравнение | Спрямо | Правило | При несъответствие |
| --- | --- | --- | --- | --- |
| Издател в метаданните | `issuer` в документа с метаданни | Издателят, от който сте съставили URL адреса | [раздел 3.3 на RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Не използвайте метаданните |
| Издател в отговора за упълномощаване | `iss` в пренасочването обратно към приложението ви | Издателят, към когото сте изпратили потребителя | [раздел 2.4 на RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Не осребрявайте кода и не показвайте грешката |
| Издател на токена за достъп | `iss` твърдение в токена | Собственият сървър за упълномощаване на MCP сървъра | [раздел 4 на RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Втората проверка спира атака със смесване, при която злонамерен сървър за упълномощаване
подмамва приложението ви да му изпрати код от друг сървър. Клиентите на MCP "**ТРЯБВА**
да приложат проверката от раздел 2.4 на RFC9207, преди да предадат
кода за упълномощаване на която и да е крайна точка за токени“ и да сравняват чрез обикновено сравнение на низове,
без преобразуване на регистъра и без нормализиране на наклонената черта в края
([Проверка на отговора за упълномощаване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` в отговора | Действие на клиента |
| --- | --- | --- |
| `true` | Налице | Сравни с регистрирания издател |
| `true` | Липсва | Отхвърли отговора |
| `false` или липсва | Налице | Сравни с регистрирания издател |
| `false` или липсва | Липсва | Продължи |

Тестовете в лабораторията проверяват всеки ред от тази таблица спрямо
`validate_authorization_response_iss`на MCP Python SDK и проверяват дали несъответствието спира
клиента преди всяка заявка за токен. Примерът на TypeScript в
[Сигурност на MCP](../../02-Security/samples/cimd-dcr-auth/README.md) има същите
проверки в
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
„несъответствието на издателя трябва да спира процеса преди обмена на токени“.

> [!WARNING]
> Темата на токена не ви казва кой го е издал. ID-JAG и токенът за достъп
> се отнасят и двата за `00u-alice`. Винаги проверявайте `iss`, `aud`, както и `typ`
> заедно, и се доверявайте само на издателите, които сте конфигурирали.

## Регистрирайте се веднъж за всеки сървър за упълномощаване

Клиентите, които поддържат всички опции, "**СЛЕДВА**" да се регистрират в този ред
([Регистрация на клиент](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Предварително регистрирана информация за клиента за този сървър за упълномощаване.
2. Документ с метаданни за клиент (CIMD), когато сървърът за упълномощаване задава
   `client_id_metadata_document_supported`.
3. Динамична регистрация на клиент (DCR), която е остаряла и се запазва за
   обратна съвместимост.
4. Попитайте потребителя.

Идентификационните данни принадлежат на сървъра за упълномощаване, който ги е издал. Клиентите
"**ТРЯБВА** да свържат тези идентификационни данни с конкретния сървър за упълномощаване,
който ги е издал, като използват идентификатора на сървъра за упълномощаване, `issuer` и
"**НЕ ТРЯБВА** да използват повторно идентификационни данни на клиент от друг сървър за упълномощаване“
(същата страница, „Свързване със сървъра за упълномощаване“).

В [транскрипт 07](transcripts/07-client-registration.md), сървърът за бележки
преминава от tenant 1 към tenant 2. Три настолни клиента имат `notes-desktop`,
които е издал tenant 1, затова никой от тях не ги изпраща на tenant 2:

- Клиентът CIMD използва HTTPS идентификатора си на клиент, който работи при всеки сървър за упълномощаване,
  поддържащ CIMD. Той никога не извиква крайната точка за регистрация.
- Клиент DCR, който пропуска `application_type` се отхвърля, защото OIDC
  го третира като `web` и приложение с `web` не може да използва URI за пренасочване с loopback. Клиентите DCR
  клиентите "**ТРЯБВА** да посочат подходящ `application_type`".
- Клиент DCR, който изпраща `application_type: "native"` успява и съхранява
  новия идентификатор на клиента под издателя на tenant 2.

DCR също не може да създаде идентичност на услуга. Сървърът за упълномощаване в тази
лаборатория регистрира само публични клиенти с разрешенията `authorization_code` и
`refresh_token` а документ CIMD не може сам да си зададе
`client_credentials`.

## Изпращайте метаданни на заявката, които сървърът може да проверява

Всяка заявка на MCP в транскриптите съдържа `Mcp-Method` и `Mcp-Name`
заглавки наред с тялото JSON-RPC
([Потоков HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Тестовият MCP сървър проверява токена, след което отхвърля заявка, чиито заглавки
не съответстват на тялото, с HTTP `400` и грешка JSON-RPC `-32020`, преди да
изпълни какъвто и да е инструмент. Клиентът
също изпраща версията на протокола и информацията за клиента в `_meta` при всяка
заявка, защото никоя сесия не ги запомня.

## Изпълнете лабораторното упражнение

Следвайте [решението на Python](solution/python/README.md) за настройка, а след това изпълнете
демонстрацията от `solution/python`:

```powershell
python -W error demo.py
```

Демонстрацията изпълнява осем сценария и извежда един JSON отчет. Записаните HTTP
транскрипти показват същите заявки в предаването по мрежата:

| Транскрипт | Какво да потърсите |
| --- | --- |
| [01 Делегиране от потребител](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` в пренасочването, ескалация до `notes:read notes:write` |
| [02 Идентификационни данни на клиента](transcripts/02-client-credentials.md) | Твърдение на клиента, `sub` е равно на `client_id`, `403 user_delegation_required` |
| [03 Упълномощаване, управлявано от предприятието](transcripts/03-enterprise-managed-authorization.md) | Обмен на токени `audience`, предоставяне JWT bearer, ID-JAG е отхвърлен от MCP сървъра |
| [04 Разширението не е обявено](transcripts/04-extension-not-advertised.md) | Няма заявка към IdP, преминаване към потока с код за упълномощаване |
| [05 Откриване на издател с път](transcripts/05-pathful-issuer-discovery.md) | Два `404` отговора, а след това метаданни на третия URL адрес |
| [06 Отказан токен за обновяване](transcripts/06-refresh-token-declined.md) | `offline_access` заявен, `notes:read` предоставен, повторно упълномощаване |
| [07 Регистрация на клиент](transcripts/07-client-registration.md) | CIMD, отхвърлена DCR заявка, след това `application_type` `native` |

### Очакван резултат

Докладът е съкратен тук: някои ключове са пропуснати, а всяка показана стойност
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

Изпълнете от `solution/python`:

```powershell
python -W error -m pytest -q
```

Очакват се 33 успешно преминали теста. Всеки тест завършва с одит, който чете журнала
на заявките, проверява всеки издаден или приет токен и го сверява с
ограниченията от конфигурацията: обхватите, зададени от всеки MCP сървър, квотата на всяка
услуга и правилата на IdP за всяка група. Токенът за обновяване също се проверява
спрямо първоначалното предоставяне. Така нито един тест не може да премине, ако някой поток тихомълком
разшири достъпа, а метатест доказва, че одитът улавя всеки вид разширяване.

| Критерий | Тест |
| --- | --- |
| Издателите и аудиториите в диаграмата за обмен ID-JAG съответстват на реалните токени | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Издателите и аудиториите в диаграмата на договора за client credentials съответстват на реалните токени | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Таблицата за идентичността на услугата спрямо делегирането на потребител съответства на тестовите данни | `test_c2_service_identity_versus_user_delegation_table` |
| Само локални метаданни, без сокети | `test_c3_all_metadata_comes_from_local_fixtures` |
| Издател с път: добавяне, след това дописване, в реда по SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Сървърът за упълномощаване отказва токен за обновяване, а клиентът се упълномощава повторно със същите обхвати | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Делегиране на потребител с PKCE и `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Три отделни аудитории, а MCP сървърът никога не приема ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Токен с грешна аудитория се отхвърля | `test_wrong_audience_token_rejected` |
| Резервен вариант, когато EMA не е обявен | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Client credentials не се поддържа | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` несъответствието се отхвърля преди заявката за токен | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Трите проверки на издателя са отделни | `test_three_issuer_checks_are_distinct` |
| Обхватът никога не се разширява при обновяване | `test_refresh_never_broadens_scope` |
| EMA се подновява с нов ID-JAG, а не с токен за обновяване | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Сървърът за упълномощаване отхвърля невалидни ID-JAG: грешен `aud`, `resource`, `client_id`, `typ`, неподходящ ключ за подписване, изтекъл срок, липсващ субект или обхват извън ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP прилага правилата за групи и правилата за аудитория при обмена на токени | `test_idp_enforces_policy_on_token_exchange` |
| Client credentials остават в рамките на квотата за всяка услуга | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Двата крайни адреса за токени отхвърлят множество методи за удостоверяване на клиента с HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` и `Mcp-Name` трябва да съответстват на тялото на заявката | `test_mcp_request_headers_must_match_body` |
| Данни за достъп, обвързани с издателя | `test_credentials_keyed_by_issuer_after_server_moves` |
| Ред на регистрация, CIMD и DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Доставчиците от Python SDK за MCP работят с тестовите данни | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Одитът улавя разширяването | `test_audit_detects_each_kind_of_broadening` |
| Транскриптите и този README съответстват на тестовите данни | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Портът за [TypeScript](solution/typescript/README.md) изпълнява тестовете със същия
одит. Изпълнете от `solution/typescript`, командата `npm ci`, `npm run build`, както и
`npm test`. Те обхващат трите аудитории, отхвърлянето на грешна аудитория,
резервния вариант и коректния му отказ, несъответствието по RFC 9207 `iss` и отказания
токен за обновяване, откриването с път и данните за достъп, обвързани с издателя.

## Изпробвайте го с реален клиент

За да повторите лабораторното упражнение с реален доставчик на идентичност, първо проверете публикуваните му
метаданни. Потърсете `authorization_grant_profiles_supported` на MCP
сървъра за упълномощаване и `identity_chaining_requested_token_types_supported`
на IdP. Ако липсва някое от тях, доставчикът не поддържа EMA и клиентът ви
трябва да използва резервния вариант, както в транскрипт 04. След това сравнете декодираните токени
с таблицата в [Всеки токен в упражнението](#every-token-in-the-lab).

> [!NOTE]
> Това лабораторно упражнение не е изпълнявано с Microsoft Entra ID, Okta или друг
> хостван IdP. Не е проверено дали даден доставчик издава ID-JAG и с какви твърдения.
> **НЕПРОВЕРЕНО** тук. Урокът за [Entra ID](../mcp-security-entra/README.md)
> показва работеща настройка за делегиране на потребител с реален клиент.

## Какво не проверява това упражнение

Тези случаи са извън обхвата на изпълнените тестове и всеки е отбелязан като **НЕПРОВЕРЕНО**:

- Поведението на реалните доставчици на идентичност, включително Microsoft Entra ID и Okta.
- Реална мрежова комуникация и TLS. Всички заявки са вътрешнопроцесни извиквания на функции.
- Части от упражнението на Python, които портът за TypeScript не повтаря, например
  тестовете на доставчиците от SDK и регистрацията чрез CIMD и DCR. Те са посочени в README.
- Проверка на Markdown и визуализиране на Mermaid в този README.
- Пълно съответствие със спецификацията за MCP сървър. Тестовият сървър отговаря `tools/call` само.
  Обектът му с възможности е този, който би върнал резултат от `server/discover` ,
  но той не обслужва метода `server/discover` .
- SAML твърдения или токени за обновяване от IdP като субект на обмена на токени.
- Управление на ключове в продукционна среда. Тестовите данни генерират временни ключове при стартиране.

## Връзка с други уроци

- [Сигурност на MCP](../../02-Security/README.md) представя OAuth за MCP и съдържа
  пример за CIMD и DCR на TypeScript.
- [Entra ID](../mcp-security-entra/README.md) издава общи токени за достъп на Entra
  за делегиране на потребител. Не показва обмена с ID-JAG.
- [Демонстрацията на OAuth 2.0](../mcp-oauth2-demo/README.md) изпълнява сървър за упълномощаване на Spring
  с `client_credentials`. Тя е създадена преди договора за
  разширението client credentials, например аудиторията на клиентското твърдение.

## Произход на източниците

Проверено на 2026-12-03 спрямо публикуваните по-долу страници. И двете разширения за
упълномощаване са посочени като **стабилни** в
[общия преглед на разширенията](https://modelcontextprotocol.io/extensions/overview).

### Нормативни източници

| Тема | Източник | Статус |
| --- | --- | --- |
| EMA: обмен на токени `audience` и `resource` (ЗАДЪЛЖИТЕЛНО), аудитория на токена за достъп (ЗАДЪЛЖИТЕЛНО), откриване чрез `authorization_grant_profiles_supported` | [Общ преглед на EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Спецификация на EMA от 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) раздели 4, 5.1, 6 | SEP-990, стабилен |
| Формат ID-JAG, `typ` `oauth-id-jag+jwt`, без токен за обновяване (НЕ СЛЕДВА), метаданни на IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) раздели 4.4.1, 4.4.3, 7 | Интернет-чернова на IETF |
| Client credentials: твърдение `iss`, `sub`, както и `aud` (само издател), възможност на клиента в `_meta`, незадължително обявяване от сървъра | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [спецификация от 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, стабилен |
| Разширенията се включват по избор; използвайте резервен вариант или откажете при липса на поддръжка | [Общ преглед на разширенията](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Актуално |
| Ред на откриване на издател с път (ЗАДЪЛЖИТЕЛНО), точно съвпадение на издателя в метаданните (ЗАДЪЛЖИТЕЛНО) | [Откриване на сървър за упълномощаване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (МОЖЕ), не се приема, че има токен за обновяване (НЕ ТРЯБВА), не е в метаданните на ресурса (НЕ СЛЕДВА) | [Токени за обновяване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Повишаването на нивото на достъп изисква обединението на обхватите | [Поток за упълномощаване при повишаване на нивото на достъп](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Отговор за упълномощаване `iss` проверка (ЗАДЪЛЖИТЕЛНО), без нормализиране (НЕ ТРЯБВА) | [Проверка на отговора за упълномощаване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Ред на регистрация (СЛЕДВА), `application_type` (ЗАДЪЛЖИТЕЛНО), данни за достъп, обвързани с издателя (ЗАДЪЛЖИТЕЛНО) | [Регистрация на клиент](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR е оттеглен |
| Обновяването не може да разширява обхвата | [RFC 6749, раздел 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL адресите на метаданните и издателят съвпадат | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) раздели 3.1 и 3.3 | RFC |
| Токен за достъп `typ` `at+jwt` и `iss` и `aud` проверки | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) раздел 4 | RFC |
| Обмен на токени, JWT bearer grant и клиентски твърдения, PKCE, индикатори на ресурса, метаданни за защитен ресурс | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Практика в лабораторното упражнение, не в спецификацията

- Грешката `user_delegation_required` и правилото, че токените на услугата не могат да
  извикват потребителски инструменти, са правила на сървъра за това упражнение.
- Правилата на IdP за групи, разрешените обхвати за всяка услуга и
  решението на сървъра за упълномощаване да премахне `offline_access` са настройки на тестовите данни.
- Повторното упълномощаване със същите обхвати след отказан токен за обновяване е безопасна
  практика, която следва от горното изискване НЕ ТРЯБВА. Спецификацията не
  предписва какво следва да направи клиентът.
- Отказът на клиентски идентификатор, съвпадащ със субект на потребител, отхвърлянето на повторно използвани
  твърдения и ограничаването на срока им на валидност до 300 секунди са мерки за укрепване
  на сигурността.
- `X-Fixture-User` служи като заместител на сесия в браузър. Реалните сървъри за упълномощаване
  използват бисквитки и страница за влизане.

Обратно към [Разширени теми](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->