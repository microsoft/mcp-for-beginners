# Ко је издао овај токен и коме је намењен?

> Ова лекција прати [спецификацију MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Сваки приступни токен одговара на два питања: ко га је издао и коме је намењен. У
овој вежби ћете упоредо испробати три начина добијања токена за MCP сервер
користећи локалне фикстуре. Затим ћете прочитати издаваоца сваког токена (`iss`), субјект
(`sub`), публику (`aud`), и посматрати како сервери одбијају токене који
погрешно одговарају на било које од ових питања.

Замислите пословну зграду. **Посетилачку пропусницу** издаје рецепција:
штампа је за једног посетиоца, за један спрат, након што се посетилац пријави. **Пропусница за
доставно возило** представља акредитиве клијента: омогућава возилу да уђе, али иза њега не стоји особа,
тако да не може да отвори ничију канцеларију. **Пропусницу за запосленог** издаје централа:
ауторизација којом управља предузеће (EMA): централа гарантује за
запосленог, а локална рецепција то писмо мења за пропусницу за спрат. Нико
не користи писмо централе да би директно отворио врата.

Вежба обухвата два стабилна проширења за ауторизацију, једну измену начина на који клијенти
проналазе метаподатке и провере које спречавају злоупотребу токена:

- [ауторизација којом управља предузеће](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, стабилно)
- [OAuth акредитиви клијента](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, стабилно)
- [откривање сервера за ауторизацију](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  за издаваоце чији идентификатор садржи путању (SEP-2351)
- [токени за освежавање](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  које сервер за ауторизацију може да одбије да изда (SEP-2207)
- провере издаваоца у одговору за ауторизацију
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), као и акредитиви клијента
  који се чувају засебно за сваког издаваоца

> [!IMPORTANT]
> Све овде је наставна фикстура. Добављач идентитета, сервери за
> ауторизацију и MCP сервери су Python објекти који потписују токене привременим
> ES256 кључевима и користе фиксни сат. Захтеви никада не напуштају процес. Немојте копирати ове
> фикстуре у продукционо окружење. Уместо тога користите свог добављача идентитета и MCP SDK.

## Циљеви учења

- Нацртајте три тока: делегирање корисника уз authorization code и PKCE,
  комуникацију између система (M2M) уз проширење client credentials и
  размену тврдње о идентитету за приступни токен.
- Наведите издаваоца, субјект и публику сваког токена у сваком току и
  објасните зашто ID token, ID-JAG и приступни токен имају три
  различите публике.
- Упоредите идентитет услуге са корисником делегираним преко добављача
  идентитета предузећа (IdP).
- Откријте када сервер за ауторизацију не оглашава проширење и вратите се
  на основни ток или безбедно прекините рад.
- Саставите URL-ове метаподатака за издаваоца чији идентификатор садржи путању, редоследом који захтева MCP.
- Обрадите случај када сервер за ауторизацију одбије да изда токен за освежавање,
  без тражења ширег приступа.
- Разликујте три провере издаваоца: издаваоца метаподатака, издаваоца у одговору за ауторизацију
  и издаваоца приступног токена.
- Чувајте акредитиве клијента повезане са издаваоцем сервера за ауторизацију и региструјте их
  препорученим редоследом.

## Предуслови

Прочитајте одељке о OAuth-у у документу [MCP безбедност](../../02-Security/README.md). Лекција о
[Entra ID-у](../mcp-security-entra/README.md) и
[демо OAuth 2.0](../mcp-oauth2-demo/README.md) приказују стварни закуп и Spring
сервер за ауторизацију. Ова вежба не захтева ни једно ни друго.

| Језик | Окружење за извршавање | Фиксирани SDK | Упутства |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решење за Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Нема; TypeScript `6.0.3` за изградњу | [Решење за TypeScript](solution/typescript/README.md) |
| HTTP | Било који прегледач Markdown-а | Нема | [Транскрипти](#run-the-lab) |

Нису потребни ресурси у облаку, налози нити приступ мрежи. TypeScript
порт покреће основни уговор користећи исте локалне издаваоце. Не понавља
сваки Python тест; погледајте његов README.

Планирајте 60 до 90 минута.

## Упознајте учеснике

| Учесник | Идентификатор | Улога |
| --- | --- | --- |
| Корпоративни IdP | `https://idp.example.com` | Пријављује кориснике и издаје ID токене и ID-JAG-ове |
| MCP сервер за ауторизацију, закупац 1 | `https://auth.example.com/tenant1` | Издаје приступне токене за оба MCP сервера. Његов издавалац има путању. |
| MCP сервер за ауторизацију, закупац 2 | `https://auth.example.com/tenant2` | Користи се само када се сервер за белешке премести |
| MCP сервер A | `https://mcp.example.com/notes` | Алати за белешке: `list_my_notes`, `create_note`, `index_stats` |
| MCP сервер B | `https://mcp.example.com/reports` | Алат за извештаје: `nightly_summary` |
| Корисници | `00u-alice` (финансије), `00u-bob` (продаја) | Корпоративна политика дозвољава финансијама читање и писање, а продаји само читање |

Клијенти су `notes-desktop` (апликација за рачунар на коју се корисник пријављује),
`notes-agent` (AI агент за ког гарантује корпоративни IdP), и две услуге
без корисника: `notes-indexer` и `nightly-report-bot`.

## Три начина добијања приступног токена

### Делегирање корисника уз authorization code и PKCE

Ово је основни MCP ток. Алиса користи апликацију за рачунар. Апликација шаље њен прегледач
на MCP сервер за ауторизацију са PKCE изазовом
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) и параметром `resource`
параметра ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) који наводи
MCP сервер. Враћени приступни токен односи се на Алису и намењен је том једном
серверу.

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

Када `create_note` врати `403 insufficient_scope`, апликација покреће ток
[повишавања нивоа приступа](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
и тражи скуп свих дозвола које је претходно затражила и оних које изазов
наводи (SEP-2350). Погледајте [транскрипт 01](transcripts/01-user-delegation.md).

### Комуникација између система уз проширење client credentials

Ноћни посао нема корисника. Доказује сопствени идентитет потписаном тврдњом клијента
о идентитету ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) и користи
грант `client_credentials` . Нема прегледача ни екрана за пристанак.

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

Погледајте [транскрипт 02](transcripts/02-client-credentials.md). Приказује и
`notes-indexer`, другу услугу која се аутентификује помоћу тајне вредности клијента.

### Ауторизација којом управља предузеће

Алиса се већ пријавила на AI агента преко IdP-а своје компаније, тако да агент
има њен ID token. Агент тражи од IdP-а да размени тај ID token за
грант JWT-а за ауторизацију помоћу тврдње о идентитету (ID-JAG) користећи размену токена
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Затим представља
ID-JAG MCP серверу за ауторизацију помоћу JWT bearer гранта. Алиса не види
екран за пристанак, а политика IdP-а одређује шта агент сме да уради.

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

Погледајте [транскрипт 03](transcripts/03-enterprise-managed-authorization.md). Његов
последњи захтев шаље ID-JAG директно MCP серверу, који га одбија.

## Прочитајте издаваоца и публику сваког токена

### Издаваоци и публике у размени ID-JAG-а

Три токена, два издаваоца, три публике. Сваки токен важи само на
следећем кораку. Ознаке су стварне вредности тврдњи из фикстуре, а тест
их пореди са токенима послатим преко мреже.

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

- Тхе **ID token**'публика је SSO клијент (`notes-agent-sso`). Он доказује
  да се Алиса пријавила на агента. Нигде другде није употребљив.
- The **ID-JAG**'публика је издавалац MCP сервера за ауторизацију. Спецификација EMA
  наводи да размена токена `audience` "**MUST** буде идентификатор издаваоца
  Resource Authorization Server-а“, а `resource`, ако је постављена,
  "**MUST** буде идентификатор ресурса MCP сервера“
  ([одељак 4 EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- The **приступни токен**'публика је MCP сервер. Сервер за ауторизацију
  "**MUST**" ограничи га „на MCP сервер који је идентификован `resource` тврдњом
  у ID-JAG-у“ (одељак 5.1 EMA).

MCP сервер прихвата само `at+jwt` токене
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) свог
сервера за ауторизацију, чија је публика сам сервер. Зато никада не прихвата
ID-JAG, иако је Алиса субјект оба токена.

### Издаваоци и публике у уговору client credentials

У M2M случају, клијент издаје сопствену тврдњу и нигде нема корисника.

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

Тврдње клијента `iss` и `sub` су
ID клијента, а њен `aud` је идентификатор издаваоца сервера за ауторизацију „као
једина вредност“, а не URL крајње тачке токена
([OAuth акредитиви клијента](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Фикстура одбија тврдњу упућену крајњој тачки токена, а такође
одбија и поновљену тврдњу.

### Сви токени у вежби

| Токен | Издавалац (`iss`) | Субјект (`sub`) | Публика (`aud`) | Делује у име | Проверава |
| --- | --- | --- | --- | --- | --- |
| Приступни токен за делегирање корисника | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Алиса, преко `notes-desktop` | MCP сервера A |
| Тврдња клијента | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Нико. Доказује идентитет клијента. | MCP сервер за ауторизацију |
| Приступни токен за client credentials | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Сама услуга | MCP сервер B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Алиса, која се пријављује на агента | Агент |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Алиса, преко `notes-agent` | MCP сервер за ауторизацију |
| Приступни токен EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Алиса, преко `notes-agent` | MCP сервер A |

Токен за сервер B бива одбијен на серверу A, као и токен који у публици садржи оба
сервера, токен из закупца 2, токен који наводи основног издаваоца
`https://auth.example.com`, као и истекао токен. Сваки од њих добија
`401 invalid_token`.

## Идентитет услуге наспрам делегирања корисника

Оба проширења прескачу прегледач, па их је лако помешати. Разлика је у томе
на кога се токен односи. Овде, `notes-indexer` користи client credentials, а
`notes-agent` користи EMA за исти сервер за белешке.

| Питање | Client credentials (идентитет услуге) | Ауторизација којом управља предузеће (делегирање корисника) |
| --- | --- | --- |
| Проширење | `io.modelcontextprotocol/oauth-client-credentials` (Стабилно) | `io.modelcontextprotocol/enterprise-managed-authorization` (Стабилно) |
| Ко покреће ток | Планирани посао, без присутног корисника | Алиса, преко AI агента на који се пријавила |
| Ко гарантује за позиваоца | Сам клијент, помоћу тајне вредности или потписане тврдње | Корпоративни IdP, помоћу ID-JAG-а о Алиси |
| Грант на MCP серверу за ауторизацију | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Преусмеравање прегледача | Ништа | Ништа. Агент никада не посећује крајњу тачку за ауторизацију MCP сервера. |
| Приступни токен `sub` | `notes-indexer`, клијент | `00u-alice`, корисник |
| Приступни токен `client_id` | `notes-indexer` | `notes-agent` |
| Приступни токен `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Ко ограничава опсеге | Дозволе сервера за ауторизацију за тог клијента (`notes:read`) | Политика IdP-а за групу корисника, па затим сервер за ауторизацију |
| `list_my_notes` (делује у име корисника) | 403 `user_delegation_required` | 200, делује у име `00u-alice` |
| `index_stats` (service tool) | 200, без корисника: услуга делује као сама за себе | 200, делујући у име `00u-alice` |
| Токен за освежавање | Ништа. Затражите нови токен са истим акредитивима. | Ништа. Преузмите нови ID-JAG од IdP-а. |

Токен за акредитиве клијента има `sub` једнако `client_id`. Сервер за белешке
то третира као „нема корисника“ и одбија алате који делују у нечије име. То је серверска
смерница у овој лабораторијској вежби, а не правило из проширења. Ваш сервер одлучује које
алате услуга сме да позива. Никада не дозволите да ID клијента који се случајно поклапа са корисничким
субјектом делује као тај корисник; сервер за ауторизацију у овој лабораторијској вежби одбија да
региструје такав клијент.

Смерница функционише на исти начин и преко EMA. Боб је у продаји, па му IdP даје
`notes:read` само. Када `create_note` затражи `notes:write`, агент покуша да добије већа овлашћења, IdP и даље дозвољава само читање, па агент прекида рад са
уместо да покуша поново.
`403 insufficient_scope` уместо да покуша поново.

## Уговорите проширење и примените резервни начин рада ако недостаје

Проширења се укључују само уз сагласност: „Проширења се укључују само уз сагласност и никада нису подразумевано активна“
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Свака страна наводи шта подржава:

- Клијент наводи проширење у сваком захтеву у пољу
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. Транскрипти
  приказују га у сваком `tools/call`.
- За EMA, клијент проверава метаподатке MCP сервера за ауторизацију и тражи
  `urn:ietf:params:oauth:grant-profile:id-jag` у одељку
  `authorization_grant_profiles_supported` (6 EMA), а у метаподацима IdP-а тражи
  у одељку `urn:ietf:params:oauth:token-type:id-jag` .
  `identity_chaining_requested_token_types_supported`.
- За акредитиве клијента, сервер за ауторизацију наводи `client_credentials`
  у пољу `grant_types_supported`. MCP сервер такође може да огласи проширење у својим
  могућностима `server/discover` , што проширење сматра опционим, али
  препорученим.

Када једна страна не подржава проширење, „страна која га подржава мора
или да се врати на понашање основног протокола или да одбије захтев одговарајућом
грешком ако је проширење обавезно“
([Постепено умањивање функционалности](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Лабораторијска вежба испитује оба исхода:

| Ситуација | Понашање клијента | Одобрен приступ |
| --- | --- | --- |
| Сервер за ауторизацију не оглашава профил ID-JAG, а агент има резервни начин рада | Користи основни ток ауторизационог кода. Никада не позива IdP. | Исто `notes:read` што би тражио |
| Исто, али агент захтева EMA | Пријављује грешку `ExtensionUnavailable` пре слања било ког захтева за токен | Ништа |
| Сервер за ауторизацију не подржава `client_credentials` | Пријављује грешку `ExtensionUnavailable`. Не шаљу се акредитиви. | Ништа |
| MCP сервер не оглашава проширење за акредитиве клијента | И даље ради: меродавни су метаподаци сервера за ауторизацију | `reports:read` само |

Повратак на резервни начин рада никада не значи тражење већег приступа. Клијент у резервном режиму захтева
опсеге које је навео MCP сервер, а не било шта што би проширење могло да дозволи. Погледајте
[транскрипт 04](transcripts/04-extension-not-advertised.md).

## Пронађите метаподатке издаваоца са путањом

Издавалац закупца 1 има путању: `https://auth.example.com/tenant1`. Постоје два
начина да се у URL таквог облика уметне `/.well-known/` име:

- **Уметање путање** поставља познато име између хоста и путање.
- **Додавање путање** додаје познато име после путање.

За URL-ове издаваоца са компонентама путање, „клијенти **МОРАЈУ** да испробају крајње тачке следећим
редоследом приоритета“
([Откривање сервера за ауторизацију](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Метаподаци сервера за ауторизацију OAuth 2.0 са уметањем путање:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Откривање OpenID Connect-а са уметањем путање:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Откривање OpenID Connect-а са додавањем путање:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

За издаваоца без путање, као што је IdP, клијент испробава
`/.well-known/oauth-authorization-server` а затим
`/.well-known/openid-configuration` у корену.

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

Тестно окружење може да послужи метаподатке закупца 1 на било ком од три URL-а. Такође
послужује лажни документ у корену хоста који наводи издаваоца `https://auth.example.com`
и нуди опсег `notes:admin` . Клијент се зауставља на првом одговарајућем резултату `200`, никада не
захтева URL у корену и одбија сваки документ чији `issuer` није потпуно исти као
издавалац чије је метаподатке тражио. Спецификација каже да, ако се издаваоци разликују,
„клијент **НЕ СМЕ** да користи метаподатке“. MCP Python SDK прави исту
листу, а тест их упоређује. Погледајте
[транскрипт 05](transcripts/05-pathful-issuer-discovery.md), где прва два
URL-а враћају `404`.

## Не рачунајте на токен за освежавање

Правила за [токене за освежавање](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(у SEP-2207) клијентима дају дозволу, а не обећање. Клијент "**СМЕ** да дода
`offline_access` у параметар `scope` када сервер за ауторизацију то наводи
у `scopes_supported`, а "**НЕ СМЕ** да претпостави да ће токени за освежавање бити
издати; сервер за ауторизацију задржава право одлучивања“. MCP сервери "**НЕ БИ ТРЕБАЛО**" да наводе
`offline_access` у метаподацима заштићеног ресурса.

Закупац 1 наводи `offline_access` и грант `refresh_token` , али у овом
сценарију не издаје такав токен. Одобрава `notes:read` и одбацује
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

Клијент не покушава поново са додатним опсезима и не шаље захтев за освежавање
за који нема токен. Када приступни токен истекне, поново обавља ауторизацију
са тачно истим опсезима које је првобитно затражио. Погледајте
[транскрипт 06](transcripts/06-refresh-token-declined.md).

У целој лабораторијској вежби важе два сродна правила:

- Освежавање никада не проширује опсег. Захтев за освежавање који тражи више од
  првобитно одобреног добија грешку `invalid_scope`
  ([из одељка 6 стандарда RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  токен за освежавање не може да се користи за други ресурс, а сваки ротирани токен за освежавање важи само једном. За шири опсег увек треба поново затражити дозволу корисника.
  За шири опсег увек треба поново затражити дозволу корисника.
- Уз EMA приступне токене се не издаје токен за освежавање. Сервер за ауторизацију
  „НЕ БИ ТРЕБАЛО да враћа токен за освежавање“ за ID-JAG, а клијент добија нови
  ID-JAG када приступни токен истекне
  ([одељак 4.4.3 ID-JAG-а](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Проверите три различита издаваоца

„Издавалац“ се појављује у три одвојене провере, од којих свака зауставља другачији
напад:

| Провера | Шта се упоређује | Са чим | Правило | При неслагању |
| --- | --- | --- | --- | --- |
| Издавалац метаподатака | `issuer` у документу метаподатака | Издавалац од ког сте саставили URL | [одељак 3.3 стандарда RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Не користите метаподатке |
| Издавалац одговора за ауторизацију | `iss` у одговору за преусмеравање назад у вашу апликацију | Издавалац ком сте послали корисника | [одељак 2.4 стандарда RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Не искоришћавајте код и не приказујте грешку |
| Издавалац приступног токена | `iss` тврдња у токену | Сопствени сервер за ауторизацију MCP сервера | [одељак 4 стандарда RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Друга провера зауставља напад заменом, у ком злонамерни сервер за ауторизацију
наводи вашу апликацију да му пошаље код другог сервера. MCP клијенти "**МОРАЈУ**
да примене валидацију из одељка 2.4 стандарда RFC 9207 пре слања
кода за ауторизацију било којој крајњој тачки токена“, а упоређивање обављају једноставним поређењем стрингова
без изједначавања великих и малих слова или нормализације завршне косе црте
([Валидација одговора за ауторизацију](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` у одговору | Поступак клијента |
| --- | --- | --- |
| `true` | Присутан | Упоредите са забележеним издаваоцем |
| `true` | Одсутан | Одбаците одговор |
| `false` или одсутан | Присутан | Упоредите са забележеним издаваоцем |
| `false` или одсутан | Одсутан | Наставите |

Тестови лабораторијске вежбе проверавају сваки ред те табеле у односу на MCP Python SDK
`validate_authorization_response_iss`и потврђују да неслагање зауставља
клијента пре било ког захтева за токен. TypeScript пример у
[безбедносном водичу за MCP](../../02-Security/samples/cimd-dcr-auth/README.md) има исте
провере у
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
„неслагање издавалаца мора да заустави поступак пре размене токена“.

> [!WARNING]
> Субјект токена не показује ко га је издао. И ID-JAG и приступни токен односе се на
> истог субјекта `00u-alice`. Увек проверите `iss`, `aud`, као и `typ`
> заједно, и верујте само издаваоцима које сте конфигурисали.

## Региструјте се једном за сваки сервер за ауторизацију

Клијенти који подржавају све опције "**ТРЕБАЛО БИ ДА**" се региструју овим редоследом
([Регистрација клијента](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Унапред регистровани подаци о клијенту за тај сервер за ауторизацију.
2. Документ метаподатака клијента (CIMD), када сервер за ауторизацију омогућава
   `client_id_metadata_document_supported`.
3. Динамичку регистрацију клијента (DCR), која је застарела и задржана ради
   компатибилности са старијим верзијама.
4. Питајте корисника.

Акредитиви припадају серверу за ауторизацију који их је издао. Клијенти
"**МОРАЈУ** да повежу те акредитиве са конкретним сервером за ауторизацију
који их је издао, користећи као кључ његов `issuer` идентификатор“, и
"**НЕ СМЕЈУ** да поново користе акредитиве клијента са другог сервера за ауторизацију“
(иста страница, Повезивање са сервером за ауторизацију).

У [транскрипту 07](transcripts/07-client-registration.md), сервер за белешке
прелази са закупца 1 на закупца 2. Три десктоп клијента имају `notes-desktop`,
акредитиве које је издао закупац 1, па их ниједан не шаље закупцу 2:

- CIMD клијент користи свој HTTPS ID клијента, који ради на сваком серверу за ауторизацију
  који подржава CIMD. Никада не позива крајњу тачку за регистрацију.
- DCR клијент који изостави `application_type` бива одбијен, јер га OIDC
  сматра `web` а апликација не може да користи повратни URI за локалну петљу. DCR `web` клијенти
  МОРАЈУ "**да наведу одговарајући** URI за преусмеравање `application_type`".
- DCR клијент који пошаље `application_type: "native"` успева и чува
  нови ID клијента под издаваоцем закупца 2.

DCR не може ни да направи идентитет услуге. Сервер за ауторизацију у овој
лабораторијској вежби региструје само јавне клијенте са грантовима `authorization_code` и
`refresh_token` , а CIMD документ не може самом себи да додели такав идентитет
`client_credentials`.

## Пошаљите метаподатке захтева које сервер може да провери

Сваки MCP захтев у транскриптима садржи `Mcp-Method` и `Mcp-Name`
заглавља поред тела JSON-RPC поруке
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Тестни MCP сервер проверава токен, а затим одбија захтев чија се заглавља
не слажу са телом, враћајући HTTP статус `400` и грешку JSON-RPC-а `-32020`, пре него што
покрене било који алат. Клијент
такође шаље верзију протокола и податке о клијенту у `_meta` сваком
захтеву, јер их ниједна сесија не памти.

## Покрените лабораторијску вежбу

Пратите [Python решење](solution/python/README.md) за подешавање, а затим покрените
демонстрацију помоћу `solution/python`:

```powershell
python -W error demo.py
```

Демонстрација покреће осам сценарија и исписује један JSON извештај. У сачуваним HTTP
транскриптима приказани су исти захтеви на мрежи:

| Транскрипт | На шта обратити пажњу |
| --- | --- |
| [01 Делегирање корисника](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` у одговору за преусмеравање, повећање овлашћења на `notes:read notes:write` |
| [02 Акредитиви клијента](transcripts/02-client-credentials.md) | Тврдња клијента, `sub` једнако је `client_id`, `403 user_delegation_required` |
| [03 Ауторизација којом управља предузеће](transcripts/03-enterprise-managed-authorization.md) | Размена токена `audience`, JWT bearer грант, MCP сервер одбија ID-JAG |
| [04 Проширење није оглашено](transcripts/04-extension-not-advertised.md) | Нема захтева ка IdP-у, прелазак на ток ауторизационог кода |
| [05 Откривање издаваоца са путањом](transcripts/05-pathful-issuer-discovery.md) | Два `404` одговора, затим метаподаци на трећем URL-у |
| [06 Одбијен је токен за освежавање](transcripts/06-refresh-token-declined.md) | `offline_access` затражено, `notes:read` одобрено, поновна ауторизација |
| [07 Регистрација клијента](transcripts/07-client-registration.md) | CIMD, одбијен DCR захтев, па `application_type` `native` |

### Очекивани излаз

Извештај је овде скраћен: неки кључеви су изостављени, а свака приказана вредност
потпуно се поклапа са демо-приказом. Тест проверава овај блок у односу на `demo.py`.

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

## Проверите понашање

Из `solution/python`, покрените:

```powershell
python -W error -m pytest -q
```

Очекује се 33 успешно прошла теста. Сваки тест се завршава ревизијом која чита евиденцију
захтева, проверава сваки издати или прихваћени токен и упоређује га са
ограничењима преузетим из конфигурације: опсезима које дефинише сваки MCP сервер, ограничењем сваке
услуге и смерницама IdP-а за сваку групу. Освежавање се такође проверава
у односу на одобрење из ког је потекло. Зато ниједан тест не може проћи док неки ток неприметно
проширује приступ, а метатест доказује да ревизија открива сваку врсту проширења.

| Критеријум | Тест |
| --- | --- |
| Издаваоци и публике на дијаграму размене ID-JAG-а одговарају стварним токенима | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Издаваоци и публике на дијаграму уговора за акредитиве клијента одговарају стварним токенима | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Табела идентитета услуге наспрам делегирања корисника одговара фикстурама | `test_c2_service_identity_versus_user_delegation_table` |
| Само локални метаподаци, са онемогућеним сокетима | `test_c3_all_metadata_comes_from_local_fixtures` |
| Издавалац са путањом: уметање, па додавање, редоследом из SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Сервер за ауторизацију одбија токен за освежавање, а клијент се поново ауторизује са истим опсезима | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Делегирање корисника са PKCE-ом и `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Три различите публике, а MCP сервер никада не прихвата ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Токен са погрешном публиком се одбија | `test_wrong_audience_token_rejected` |
| Резервни поступак када EMA није оглашен | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Акредитиви клијента нису подржани | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` неподударање се одбија пре захтева за токен | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Три провере издаваоца су различите | `test_three_issuer_checks_are_distinct` |
| Освежавање никада не проширује опсег | `test_refresh_never_broadens_scope` |
| EMA обнавља помоћу новог ID-JAG-а, а не токена за освежавање | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Сервер за ауторизацију одбија неисправне ID-JAG-ове: погрешан `aud`, `resource`, `client_id`, `typ`, или кључ за потписивање, истекао, без субјекта или са опсегом који превазилази ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP примењује смернице за групе и правила за публику при размени токена | `test_idp_enforces_policy_on_token_exchange` |
| Акредитиви клијента остају унутар ограничења сваке услуге | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Обе крајње тачке токена одбијају више метода аутентификације клијента са HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` и `Mcp-Name` морају да одговарају телу захтева | `test_mcp_request_headers_must_match_body` |
| Акредитиви повезани са издаваоцем | `test_credentials_keyed_by_issuer_after_server_moves` |
| Редослед регистрације, CIMD и DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Провајдери MCP Python SDK-а раде са фикстурама | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Ревизија открива проширење | `test_audit_detects_each_kind_of_broadening` |
| Транскрипти и овај README одговарају фикстурама | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Порт [TypeScript](solution/typescript/README.md) покреће тестове са
истом ревизијом. Из `solution/typescript`, покрените `npm ci`, `npm run build`, а
`npm test`. Они покривају три публике, одбијање погрешне публике,
резервни поступак и његов уредан неуспех, неподударање RFC 9207 `iss` , одбијени
токен за освежавање, откривање са путањом и акредитиве повезане са издаваоцем.

## Испробајте са стварним закупцем

Да бисте поновили лабораторијску вежбу са стварним провајдером идентитета, најпре проверите његове објављене
метаподатке. Потражите `authorization_grant_profiles_supported` на MCP
серверу за ауторизацију и `identity_chaining_requested_token_types_supported`
на IdP-у. Ако нешто од тога недостаје, провајдер не подржава EMA и ваш
клијент треба да пређе на резервни поступак као у транскрипту 04. Затим упоредите декодиране токене
са табелом у [Сваки токен у лабораторијској вежби](#every-token-in-the-lab).

> [!NOTE]
> Ова лабораторијска вежба није испробана са Microsoft Entra ID-ом, Okta-ом нити било којим другим
> хостованим IdP-ом. Није
> **ПОТВРЂЕНО** да ли одређени провајдер издаје ID-JAG-ове и са којим тврдњама. Лекција [Entra ID](../mcp-security-entra/README.md)
> приказује функционално подешавање делегирања корисника са стварним закупцем.

## Шта ова лабораторијска вежба не потврђује

Ово је ван онога што су тестови покренули и свака ставка је означена као **ПОТВРЂЕНО**:

- Понашање стварних провајдера идентитета, укључујући Microsoft Entra ID и Okta.
- Стварно умрежавање и TLS. Сви захтеви су позиви функција унутар процеса.
- Делови Python лабораторијске вежбе који нису поновљени у TypeScript порту, као што су
  тестови провајдера SDK-а и регистрација CIMD-а и DCR-а. Наведени су у README-у.
- Провера Markdown-а и приказивање Mermaid дијаграма у овом README-у.
- Потпуна усаглашеност MCP сервера. Сервер-фикстура одговара `tools/call` само.
  Објекат његових могућности је онај који би носио резултат `server/discover` ;
  али не пружа метод `server/discover` .
- SAML тврдње или токени за освежавање IdP-а као субјект размене токена.
- Управљање кључевима у продукцији. Фикстуре генеришу привремене кључеве при покретању.

## Како се ово односи на друге лекције

- [Безбедност MCP-а](../../02-Security/README.md) уводи OAuth за MCP и садржи
  TypeScript пример за CIMD и DCR.
- [Entra ID](../mcp-security-entra/README.md) издаје генеричке Entra приступне
  токене за делегирање корисника. Не приказује размену ID-JAG-а.
- [Демо-приказ OAuth 2.0](../mcp-oauth2-demo/README.md) покреће Spring сервер за ауторизацију
  са `client_credentials`. Претходи уговору проширења за акредитиве клијента,
  као што је публика тврдње клијента.

## Порекло извора

Проверено 2026-12-03 у односу на објављене странице наведене испод. Оба проширења
ауторизације наведена су као **стабилна** у
[прегледу проширења](https://modelcontextprotocol.io/extensions/overview).

### Нормативни извори

| Тема | Извор | Статус |
| --- | --- | --- |
| EMA: размена токена `audience` и `resource` (MUST), публика приступног токена (MUST), откривање путем `authorization_grant_profiles_supported` | [Преглед EMA-е](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Спецификација EMA-е, 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) одељци 4, 5.1, 6 | SEP-990, стабилан |
| Формат ID-JAG-а, `typ` `oauth-id-jag+jwt`, без токена за освежавање (SHOULD NOT), метаподаци IdP-а | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) одељци 4.4.1, 4.4.3, 7 | Нацрт интернетског документа IETF-а |
| Акредитиви клијента: тврдња `iss`, `sub`, и `aud` (само издавалац), могућност клијента у `_meta`, опционално оглашавање сервера | [OAuth спецификација за акредитиве клијента](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [спецификација, 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, стабилан |
| Проширења се укључују по избору; пређите на резервни поступак или одбијте када нису подржана | [Преглед проширења](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Актуелно |
| Редослед откривања издаваоца са путањом (MUST), тачан издавалац у метаподацима (MUST) | [Откривање сервера за ауторизацију](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), не претпостављајте да постоји токен за освежавање (MUST NOT), није у метаподацима ресурса (SHOULD NOT) | [Токени за освежавање](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Захтев за поновну ауторизацију тражи унију опсега | [Ток за step-up ауторизацију](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Одговор на ауторизацију `iss` провера (MUST), без нормализације (MUST NOT) | [Провера одговора на ауторизацију](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Редослед регистрације (SHOULD), `application_type` (MUST), акредитиви повезани са издаваоцем (MUST) | [Регистрација клијента](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR је застарео |
| Освежавање не може проширити опсег | [RFC 6749, одељак 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL-ови метаподатака и издавалац се подударају | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) одељци 3.1 и 3.3 | RFC |
| Приступни токен `typ` `at+jwt` и `iss` и `aud` провере | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) одељак 4 | RFC |
| Размена токена, JWT bearer одобрење и тврдње клијента, PKCE, индикатори ресурса, метаподаци заштићеног ресурса | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Пракса лабораторијске вежбе, а не спецификација

- Грешка `user_delegation_required` и правило да токени услуге не могу
  да позивају алате корисника представљају смернице сервера ове лабораторијске вежбе.
- Смернице IdP-а за групе, дозвољени опсези за сваку услугу и избор сервера
  за ауторизацију да изостави `offline_access` представљају подешавања фикстура.
- Поновна ауторизација са истим опсезима након одбијања токена за освежавање је безбедна
  пракса која произлази из горенаведеног MUST NOT. Спецификација не
  прописује шта клијент даље ради.
- Одбијање ID-а клијента који се подудара са субјектом корисника, одбацивање поново употребљених
  тврдњи и ограничавање трајања тврдње на 300 секунди представљају изборе за ојачавање безбедности.
  су избори.
- `X-Fixture-User` замењује сесију прегледача. Стварни сервери за ауторизацију
  користе колачиће и страницу за пријављивање.

Повратак на [Напредне теме](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->