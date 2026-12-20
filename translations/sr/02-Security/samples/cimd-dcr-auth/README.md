# Пример ауторизације CIMD протокола

Ова лекција се односи на [MCP спецификацију 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Опциона напредна лабораторијска вежба. Процењено време:** 60–120 минута, без времена за подешавање,
преузимање, конфигурисање провајдера и обезбеђивање ресурса у облаку. Најпре завршите
[лекцију о безбедности](../../README.md), [лекцију о једноставној аутентификацији](../../../03-GettingStarted/11-simple-auth/README.md),
и [лекцију о OAuth-у](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) прво.
За ову вежбу су потребни компатибилан спољни провајдер ауторизације и јавна
HTTPS крајња тачка; локални тестови то не захтевају.
Ови [напредни термини](../../README.md#terms-for-the-advanced-references)
дефинишу JWT, PKCE и сродне концепте ауторизације.

Овај TypeScript пример пореди два начина на која OAuth клијент може добити идентитет
пре приступа заштићеном MCP серверу:

- **Client ID Metadata Documents (CIMD)** користе стабилан HTTPS URL као
  `client_id`. Ово је препоручени механизам за клијенте и ауторизационе
  сервере који немају претходни однос.
- **Dynamic Client Registration (DCR)** тражи од ауторизационог сервера да генерише
  нејасан client ID у време извршавања. MCP `2026-07-28` задржава DCR само ради
  назадне компатибилности.

Пример користи стабилни MCP TypeScript SDK v2 и бездржавни
MCP `2026-07-28` модел захтева. Дизајниран је за спољни OAuth 2.1/OpenID
Connect сервер за ауторизацију, као што је Auth0. MCP сервер је ресурсни
сервер: он проверава приступне токене, али не аутентификује кориснике нити издаје
токене.

**Циљ:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript сервер/клијент/језгро **2.4.0**, Node адаптер **2.1.2**, и Express
адаптер **2.0.2**. Сервер одбија саобраћај из старих верзија; тестни клијенти фиксирају
ревизију уместо да омогуће аутоматски повратак на старе верзије. Пратите
[захтеве за ауторизацију](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
и [најбоље безбедносне праксе](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Циљеви учења

Завршетком овог примера моћи ћете да:

- Објасните зашто је CIMD препоручен у односу на DCR за нове MCP клијенте.
- Објавите важећи CIMD документ за јавног нативног клијента.
- Конфигуришете MCP сервер ресурса за OAuth откривање и JWT валидацију.
- Вежбате CIMD и DCR са истим MCP сервером и ауторизационим сервером.
- Примeните OAuth опсег унутар MCP алата.
- Идентификујете која одговорност припада клијенту, серверу ресурса и
  ауторизационом серверу.

## Архитектура

```mermaid
flowchart LR
    Client[MCP инспектор или клијент]
    CIMD[HTTPS метаподаци клијента документ]
    AS[OAuth сервер за ауторизацију]
    MCP[MCP сервер ресурса]

    Client -->|CIMD: URL client_id| AS
    AS -->|дохвати и валидуј| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|приступни токен| Client
    Client -->|Беарер токен и MCP захтев| MCP
    MCP -->|пронађи кључеве и валидуј токен| AS
```

Ауторизациони сервер бира и потврђује механизам регистрације.
MCP сервер види само коначну проверену `client_id` тврдњу. HTTPS URL
са путањом има облик CIMD идентификатора; то не доказује да је провајдер
потврдио документ метаподатака. Непрозирни ID није довољан да докаже DCR јер и
унапред регистровани клијент може да користи непрозирни ID; опционално
`DCR_CLIENT_ID_PREFIX` подешавање пружа наговештај за демо специфичан за провајдера.

## Приоритет регистрације

MCP клијенти који подржавају сваки механизам треба да користе овај редослед:

1. Користите претходно регистроване клијент информације када су већ доступне.
2. Користите CIMD када ауторизациони сервер оглашава
   `client_id_metadata_document_supported: true`.
3. Користите DCR само као резерву када сервер оглашава
   `registration_endpoint`.
4. Питајте корисника за претходно регистроване клијент информације ако ништа од наведеног није
   доступно.

## Структура пројекта

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Захтеви

- Node.js **26.14.0 LTS** или новији. Скрипте користе `--env-file` и `--import`.
- OAuth 2.1/OpenID Connect сервер за ауторизацију који подржава:
  - Ток ауторизационог кода са S256 PKCE.
  - Метаподаци заштићеног ресурса OAuth-а и индикатори ресурса.
  - JWT приступни токени и JWKS крајња тачка.
  - CIMD, као и DCR ако желите да упоредите застарели резервни механизам.
- MCP Inspector **2.18.0** или други изричито савремени MCP `2026-07-28` клијент.
- Јавни HTTPS URL за CIMD документ. Развојни тунел је погодан
  за лабораторијске вежбе; у продукцији користите стабилан домен.

## Инсталација и тестирање

Из корена репозиторијума пређите у директоријум са примером:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

У PowerShell-у користите `cd 02-Security\samples\cimd-dcr-auth` уместо тога. Затим покрените:

```bash
npm ci
npm run build
npm test
```

Тестови користе привремене локалне кључеве за потписивање, тестног издаваоца на повратној петљи и
исту HTTP апликацију и JWT верификатор који користи `npm start`. Није им потребан налог на
серверу за ауторизацију. Успешно покретање се завршава без неуспешних тестова.
Тестови обухватају:

- Облик CIMD документа и ограничења URL-ова.
- Исправна класификација URL-ова и непрозирних ID-јева клијената.
- Обрада DCR захтева и одговора.
- Одбијање небезбедних DCR крајњих тачака које нису loopback.
- Провера потписа JWT-а, издаваоца, публике, истека, ID-ја клијента и опсега.
- Откривање и оба алата путем стварног HTTP-а, без протоколског руковања нити заглавља сесије.
- `resultType`, приватни наговештаји за кеширање, обавезна HTTP заглавља и `-32022` грешке.
- Host/провере Origin-а, рашчлањивање Bearer токена, одбијање токена и HTTP `403` повећање опсега.
- S256 размена кода за ауторизацију са RFC 8707 `resource` и кључем издаваоца повезаним
  акредитиви помоћу званичног SDK клијента. Фикстура симулира корисничку сагласност;
  ово није тест интерактивне пријаве преко прегледача или код стварног добављача.
- RFC 9207 провере пре размене кода, укључујући присутан `iss` без
  оглашавања и недостајући `iss` када је подршка оглашена.
- Нова регистрација након избора другог сервера за ауторизацију.

Ова тестна фикстура не преузима јавни CIMD URL нити имплементира продукциони
сервер за ауторизацију. Јавно хостовање HTTPS докумената и сагласност вашег провајдера,
CIMD валидација, политика токена за освежавање и конфигурација контролне табле и даље захтевају
ручну проверу.

### Интеграција инспектора

Подесите `INSPECTOR_CLI` на апсолутну путању до инсталиране или из изворног кода изграђене улазне тачке програма Inspector верзије
2.18.0 CLI, а затим покрените:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Ово покреће изоловане сервисе повратне петље, покреће прави Inspector са
`--transport http --protocol-era modern --connect-timeout 15000`, приказује листу
алата, позива оба алата помоћу провереног тестног JWT-а и гаси све.
Не користи ваше сачувано OAuth стање.

## Конфигуришите ауторизациони сервер

Тачна имена контроле варирају код провајдера. Конфигуришите ове могућности:

1. Направите API или сервер ресурса чији се идентификатор тачно подудара са вашим MCP
   URL-ом, укључујући `/mcp`, на пример `http://127.0.0.1:3001/mcp`.
2. Користите приступне токене RS256 и укључите `client_id` или `azp` тврдњу.
3. Додајте `tool:greet` дозволу или опсег.
4. Омогућите ток ауторизационог кода са S256 PKCE за јавне клијенте у изворним апликацијама.
5. Омогућите документе метаподатака ID-ја клијента.
6. Само ради поређења, омогућите динамичку регистрацију клијената.
7. Уверите се да метаподаци сервера за ауторизацију објављују:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` када је омогућен DCR
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` када одговори
     укључују RFC 9207 `iss`

### Пример за Auth0

За Auth0, омогућите Client ID Metadata Document Registration, OIDC Dynamic
Application Registration, и компатибилност Resource Parameter. Креирајте API
чији је идентификатор тачан MCP URL и додајте дозволу `tool:greet`.
Омогућите тест кориснику и клијентима трећих страна да затраже ту дозволу.

Контролне табле провајдера и доступност функција се временом мењају. Проверите
документацију провајдера пре коришћења ових подешавања ван ове лабораторије.

## Конфигурација примера

Креирајте `.env` из примера:

```powershell
Copy-Item .env.example .env
```

У баш компатибилним љуштурама:

```bash
cp .env.example .env
```

Поставите ове вредности:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Важни детаљи:

- `AUTHORIZATION_SERVER_ISSUER` мора тачно одговарати `issuer` у откривеним
  метаподацима ауторизационог сервера, укључујући било који завршни коси црту.
- `MCP_SERVER_URL` мора одговарати публици приступног токена.
- `CLIENT_METADATA_URL` мора користити HTTPS, садржати непразан пут и бити
  јавни URL који служи метаподатке руту. Квери низови и фрагменти се
  одбијају тако да рута и `client_id` остану идентични.
- `OAUTH_REDIRECT_URIS` је листа одобрених, одвојена зарезом. Подразумевано је MCP
  Inspector loopback callback.
- `DCR_CLIENT_ID_PREFIX` је опциони и специфичан за провајдера. Оставите га празним ако
  ваш провајдер нема поуздан префикс за DCR.

## Објавите CIMD документ

Покрените тунел који прослеђује свој јавни HTTPS извор на `127.0.0.1:3001`.
Поставите `CLIENT_METADATA_URL` на тај извор плус `/client-metadata.json`, затим покрените:

```bash
npm run build
npm start
```

Проверите оба документа за откривање:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Ендпоинт за проверу исправности враћа `{"status":"ok"}`; ендпоинти метаподатака враћају
JSON. Проверите `client_id` у метаподацима клијента и идентификатор ресурса
у метаподацима заштићеног ресурса у односу на конфигурисане URL адресе.

`client_id` који враћа јавни HTTPS метаподаци URL мора бити бајт-по-бајт
идентичан том URL-у. Ауторизациони сервер мора верификовати документ и
његов redirect URI пре издавања токена.

> [!NOTE]
> Пример хостује client документ и MCP сервер ресурса у једном процесу
> да би лабораторија била мала. У продукцији, MCP клијент поседује и хостује свој CIMD
> документ независно од сервера ресурса.

## Поређење CIMD и DCR

Покрените MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Користите Streamable HTTP и повежите се са `http://127.0.0.1:3001/mcp`.
Користите Inspector 2.18.0 у **савременом** режиму протокола; немојте изабрати аутоматско
враћање на застарелу верзију. Ако регистар није објавио 2.18.0, користите
[званични извор издања](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
уместо да користите старију верзију Inspector-а.

### CIMD (Препоручено)

1. Унесите јавни `CLIENT_METADATA_URL` као OAuth ID клијента.
2. Затражите `tool:greet` као и све опсеге идентитета које захтева ваш добављач.
3. Завршите пријављивање и давање сагласности.
4. Позовите `registration-info`. Пријављује `mechanism: "cimd"`.
5. Позовите `greet` са `{"name":"Ada"}`. Са `tool:greet`, његов текстуални резултат је
   `Hello, Ada.` Без тог опсега, сервер уместо тога упућује изазов за тај захтев.

### DCR (Резервна компатибилност)

1. Очистите сачувано OAuth стање у Inspector-у.
2. Оставите празно OAuth Client ID да би Inspector могао користити оглашену
   `registration_endpoint`.
3. Завршите пријаву и давање сагласности.
4. Позовите `registration-info`.
5. Ако `DCR_CLIENT_ID_PREFIX` одговара провајдерским генерисаним ID-јевима, алат
   пријављује `mechanism: "dcr"`; у супротном исправно пријављује
   `opaque-client-id`.

Можете такође директно демонстрирати захтев за регистрацију:

```bash
npm run build
npm run register:dcr
```

Помоћни програм исписује враћени client ID али никада не исписује client secret.
Са било којим враћеним тајним подацима поступајте као са осетљивим и чувате их у одговарајућем складишту тајних података.

## Решавање проблема

- **Nedostaje promenljiva okruženja:** Proverite `.env` u odnosu na `.env.example` i
  ponovo pokrenite server. Nemojte deliti tokene ili tajne prilikom traženja pomoći.
- **Nepodudaranje izdavaoca ili publike:** Tačno uporedite podešenog izdavaoca,
  uključujući završnu kosu crtu, sa metapodacima provajdera. Publika tokena
  mora da se podudara `MCP_SERVER_URL`, uključujući `/mcp`.
- **Nedovoljan opseg:** Zatražite `tool:greet` od provajdera i pribavite
  novi token pre pozivanja `greet`.
- **CIMD se ne preuzima:** Proverite da li je javni HTTPS URL metapodataka
  dostupan provajderu i potpuno odgovara vrednosti koju on vraća `client_id`.
  Podrška provajdera i podešavanja saglasnosti se razlikuju.
- **Paket Inspector nije dostupan:** Koristite zvanično izdanje izvornog koda na koje upućuje veza
  iznad; za lokalni skup testova nije potreban Inspector.

Када завршите, зауставите сервер помоћу Ctrl+C и зауставите развојни тунел.

## Алатке

| Алатка | Захтевани опсег | Сврха |
| --- | --- | --- |
| `registration-info` | Верификовани клијент | Прикажи тип client ID |
| `greet` | `tool:greet` | Демонстрирај ауторизацију по алатци |

## Безбедносне напомене

- Потврдите потписе JWT токена преко JWKS крајње тачке сервера за ауторизацију.
- Захтевајте потпуно подударање издаваоца и циљне публике.
- Захтевајте тврдње о истеку важења и ID-у клијента.
- Никада не прихватајте токен издат за други ресурс.
- Никада не прослеђујте MCP токен даљем API-ју.
- Акредитиве DCR-а држите везаним за издаваоца који их је креирао.
- Кључеве токена и регистрације одређујте према издаваоцу; поново их региструјте при промени
  сервера за ауторизацију. Пре размене кода упоредите сваку присутну
  `iss` тачно са издаваоцем забележеним пре преусмеравања, чак и ако није био
  наведен. Одбаците ако недостаје `iss` када метаподаци показују да је подржан.
- Потврдите URI-је за преусмеравање CIMD-а строгим подударањем.
- Примените мере за контролу SSRF-а када сервер за ауторизацију преузима CIMD URL-ове.
- Примените смернице за разрешене адресе и преусмеравања за OAuth/CIMD преузимања, уз ограничене
  величине одговора/временска ограничења и ограничен излазни мрежни саобраћај. Ова локална лабораторија проверава
  конфигурисане шеме крајњих тачака и идентитет издаваоца, а не SSRF смернице опште намене
  за произвољне јавне метаподатке.
- Користите HTTPS за крајње тачке ауторизације и метаподатака ван loopback
  развојног окружења.
- Не закључујте да се користи DCR на основу непрозирног ID-а клијента, осим ако добављач документује
  поуздану конвенцију за идентификаторе.

## Тренутно понашање жичане везе

Сваки захтев садржи резервисану верзију протокола, информације о клијенту и могућности
у `_meta`. HTTP такође захтева `MCP-Protocol-Version`, `Mcp-Method`,
и `Mcp-Name` за `tools/call`. SDK обезбеђује и проверава ова поља.
Користите `server/discover`, а не `initialize`; GET и DELETE враћају `405`.
Сервер проверава `Host` и присутан `Origin`, проверава сваки JWT и
упућује изазов `greet` помоћу `403 insufficient_scope` пре позивања када је то потребно.
`registration-info` и даље функционише са провереним токеном ком недостаје `tool:greet`.

SDK емитује `resultType: "complete"` и подразумевано подешава кеширање откривања/листе
резултата на `ttlMs: 0`, `cacheScope: "private"`. Овај пример оглашава алате
само: нису имплементирани ресурси, промптови, претплате ни MRTR интеракције.
За MRTR, смернице о експлицитним објектима за управљање стањем, изолацији система датотека и евидентирању по захтеву
потражите у [контролном списку модула](../../README.md#secure-the-current-request-model).

### Застареле белешке

[Roots, Sampling, Logging и DCR су застарели, али нису уклоњени](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Опциони помоћни алат DCR упоређује механизме регистрације; он не омогућава
опслуживање преко застарелог MCP протокола. За нове клијенте предност дајте опцији CIMD или предрегистрацији.

## Референце

- [MCP authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 authorization guide](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document draft](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Захвалност

Паралелни приступ учењу инспирисан је
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Овај
пример је оригинална, провајдер-неутрална имплементација израђена са званичним
MCP TypeScript SDK v2 за овај курс.

## Шта сте научили

Локални сервер проверава токене при сваком захтеву и захтева `tool:greet`
за `greet`.
не замењује проверу токена нити ауторизацију од стране сервера ресурса.

## Наставите своје путовање

**Претходно:** [Лекција о безбедности](../../README.md) и
[Лекција о OAuth-у](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Следеће:** [Безбедност Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->