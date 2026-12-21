# Политика гејтвеја: овластите захтев који гејтвеј заиста прослеђује

> Ова лекција је намењена спецификацији [MCP спецификације 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Многе MCP примене постављају гејтвеј испред сервера. Гејтвеј усмерава саобраћај,
ограничава број захтева и овлашћује саобраћај, често без рашчлањивања JSON-а. Од
2026-07-28, HTTP клијенти копирају JSON-RPC метод, назив алатке или ресурса,
и изабране аргументе алатке у HTTP заглавља, како би гејтвеји то могли да обаве
једноставно. Та заглавља су тврдње клијента, а не чињенице. У овој лабораторијској вежби
правите гејтвеј који доказује да се заглавља подударају са телом, потврђује аутентичност
токена, а затим овлашћује на основу токена и тела које прослеђује, никада само на основу
заглавља.

Замислите рецепцију пословне зграде. На налепници за посетиоце пише „3. спрат,
састанак са Семом.“ Чувар проверава да ли се налепница подудара са резервацијом у
евиденцији посетилаца, проверава вашу личну карту и одлучује на основу резервације и личне карте. Ако
се налепница не слаже са резервацијом, враћа вас на рецепцију, а сама налепница никада не отвара врата.
сама по себи.

## Циљеви учења

- Проверите `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, као и `Mcp-Param-*`
  у односу на тело JSON-RPC захтева и одбаците неподударање са HTTP 400 и `-32020`.
- Означите аргумент алатке који не садржи тајне помоћу `x-mcp-header`, и препознајте
  ознаке које спецификација забрањује.
- Држите аутентификацију (потпис, издаваоца, публику, рок важења) одвојено од
  овлашћивања (опсега), и докажите да пројектована заглавља никада не додељују приступ.
- Вратите `403 insufficient_scope` изазов, а затим обавите ограничено повишење привилегија које
  захтева обједињени скуп опсега и обрађује случај када корисник одбије.
- Пренесите W3C `traceparent`, `tracestate`, као и `baggage` кроз MCP скок до
  низводног добављача, и успут уклоните осетљиве податке.
- Поновите упис чији је одговор изгубљен, са новим ID-ом захтева и истим
  кључем операције, тако да се упис изврши једном.

## Предуслови

Завршите [MCP поздрав заштићен протоколом OAuth](../mcp-oauth2-demo/README.md),
[Усмеравање захтева за MCP алатке](../mcp-routing/README.md), као и
[Захтеви без стања и експлицитни идентификатори](../../03-GettingStarted/17-stateless-core/README.md).
Пример овлашћивања [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
уводи заглавље и провере RFC 9207 на којима се заснива ова лабораторијска вежба.

| Језик | Извршно окружење | Закачена верзија SDK-а | Упутства |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решење у Python-у](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` и `@modelcontextprotocol/client` 2.4.0 | [Решење у TypeScript-у](solution/typescript/README.md) |

Није вам потребна претплата на облак, стварни добављач идентитета нити продукциони
акредитиви. Све се извршава на `127.0.0.1` уз локалног издаваоца чији је потписни
кључ намерно јаван, зато га никада немојте поново користити. Azure API Management политика
на крају ове лекције је изборна, непроверена додатна вежба.

## Ток захтева

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Свако решење има иста четири дела:

| Део | Python | TypeScript | Шта ради |
| --- | --- | --- | --- |
| Гејтвеј | `gateway.py` | `src/gateway.ts` | Проверава ваљаност, потврђује аутентичност, овлашћује, бележи распон и прослеђује тачне бајтове које је проверио. |
| MCP сервер | `server.py` | `src/server.ts` | Излаже `get_forecast(region)` и `book_slot(operation_key, region, slot)`, поново проверава опсеге и позива добављача. |
| Клијент домаћин | `client.py` | `src/client.ts` | Усклађује заглавља, повишава опсеге, прослеђује контекст трага и безбедно понавља захтеве са изгубљеним одговорима. |
| Издавалац лабораторијске вежбе | `tokens.py` | `src/tokens.ts` | Издаје и проверава HS256 токене и спроводи лажну сагласност и размену кода. |

## Покрените лабораторијску вежбу

Из [`solution/python`](solution/python/README.md), инсталирајте закачену верзију SDK-а и
покрените клијента домаћина. Он покреће добављача, MCP сервер и гејтвеј
на слободним повратним портовима.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Очекивани излаз:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Излаз | Шта показује |
| --- | --- |
| `tools/list` | Ниједна алатка није изузета, па су обе `x-mcp-header` ознаке важеће. |
| `same_trace` | Распон сервера дели ID трага са домаћином. |
| `provider hop` | Домаћин је послао `tenant=contoso,user.email=alice@example.com`. Само члан са листе дозвољених `tenant` стигао је до добављача. |
| `step-up consent` | Токен је имао `forecast:read`. Изазов `book_slot` је тражио `slots:book`, а клијент је затражио обједињени скуп оба опсега. |
| `book_slot` | Гејтвеј је одбацио први одговор након што је резервација потврђена. При поновном покушају коришћен је нови ID захтева и исти кључ операције, па је складиште поново послужило резервацију уместо да креира другу. |

Решење у TypeScript-у садржи само тестове. Из
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Проверите заглавља за усмеравање у односу на тело

Клијент који користи Streamable HTTP шаље ова заглавља уз сваки POST захтев. Гејтвеј може
да их прочита без рашчлањивања JSON-а, па прво мора да утврди да ли су тачна.

| Заглавље | Извор у телу | Обавезно за |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Сваки захтев |
| `Mcp-Method` | `method` | Сваки захтев |
| `Mcp-Name` | `params.name` | `tools/call` и `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Метод који не именује ништа, као што је `tools/list` или `server/discover`, нема
`Mcp-Name`, па га гејтвеј прихвата:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Почните са ваљаним захтевом и промените једну ствар; гејтвеј ће га одбити
пре него што било шта проследи. Ово су исти негативни случајеви које
[безбедносни пример 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
шаље свом серверу:

| Измена ваљаног захтева | Резултат | Python тест |
| --- | --- | --- |
| Уклоните `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Пошаљите `Mcp-Method: tools/list` са `tools/call` телом | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Пошаљите `tools/call` без `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Пошаљите `resources/read` са `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Уклоните `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Пошаљите `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` са `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Горњи ваљани захтев `tools/list` без `Mcp-Name`, јесте
`test_tools_list_without_mcp_name_passes`.

За `resources/read`, `Mcp-Name` преноси URI, на пример
`Mcp-Name: forecast://regions`. Вредност која не може да се пренесе као обичан ASCII користи
ознаку `=?base64?...?=` , а гејтвеј је декодира пре поређења.

Гејтвеј обавља провере фиксним редоследом, а свака грешка зауставља
захтев пре него што се било шта проследи:

1. Одбаците захтев из прегледача `Origin` (403), тело које није JSON (415), или тело веће од
   64 KB (413).
2. Потврдите аутентичност токена носиоца (401).
3. Рашчланите један JSON-RPC захтев (`-32700` или `-32600`).
4. Одбаците поновљено заглавље за усмеравање, заглавље које недостаје `MCP-Protocol-Version`
   (`-32020`), или верзију коју гејтвеј не подржава (`-32022`).
5. Проверите `Mcp-Method` и `Mcp-Name` у односу на тело (`-32020`).
6. Потражите алатку или метод у политици гејтвеја. Све што није наведено биће одбијено
   403 `access_denied`.
7. Проверите свако заглавље `Mcp-Param-*` у односу на аргументе алатке (`-32020`).
8. Проверите опсеге (403 `insufficient_scope`).
9. Забележите распон гејтвеја и проследите проверене бајтове.

Ако се заглавље не слаже са телом, вратите HTTP 400 и JSON-RPC грешку,
на пример:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Пресликајте аргумент који не садржи тајне помоћу `Mcp-Param-Region`

Сервер може да затражи од клијената да копирају аргумент алатке у `Mcp-Param-{Name}`
заглавље. Регион временске прогнозе није тајна, па га Python сервер означава:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` затим враћа ову шему својства, а клијент шаље
`Mcp-Param-Region: north` уз сваки позив:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Спецификација дефинише ознаку као неважећу ако је њена вредност празна, није
RFC 9110 токен или се, без обзира на велика и мала слова, понавља у другом случају. Такође је неважећа на
параметру `number`, `object`, нити на `array` својству
до ког се долази преко `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
или `$ref`. Клијенти морају да изоставе алатку са неважећом ознаком са своје
листе алатки. Python SDK иде и даље и одбија да региструје такву алатку.

> [!IMPORTANT]
> Проксији, балансери оптерећења и евиденције могу да виде вредности заглавља. Никада немојте означавати
> лозинку, API кључ, токен или личне податке. Спецификација каже да сервери
> **НЕ БИ ТРЕБАЛО** да то раде.

Гејтвеј такође прослеђује `Mcp-Param-*` заглавље које не препознаје, како
спецификација захтева, али то заглавље никада не мења одлуку о политици.

## Прво потврдите аутентичност, а затим овластите на основу тела

Гејтвеј обавља две одвојене провере, а тест покрива неуспех сваке од њих
засебно.

**Аутентификација** одговара на питање „Ко позива?“ Гејтвеј проверава
потпис, `iss`, `aud`, и `exp`. Токен другог издаваоца не пролази проверу чак
и ако садржи све опсеге, а токен издат за други ресурс не пролази проверу
јер публика мора да буде URL овог гејтвеја. Оба добијају 401 `invalid_token`.
Захтев без токена добија 401 без кода грешке, као и `scope` и
`resource_metadata` како би клијент знао одакле да почне:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Овлашћивање** одговара на питање „Да ли овај позивалац сме да уради оно што тело захтева?“ Гејтвеј
чита назив алатке из тела (након што потврди да се заглавља подударају са њим) и
проналази обавезни опсег. `slots:admin` подразумева `slots:book`, јер
сервери морају да узму у обзир хијерархије опсега. Ако опсег недостаје, враћа се један
изазов који наводи сваки опсег потребан за операцију:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Пројектована заглавља никада не дају овлашћење. Захтев чија заглавља именују
`get_forecast` док тело позива `book_slot` не пролази проверу заглавља, пре него што се
изврши било каква провера опсега. Идентитет позиваоца потиче искључиво из `sub`
тврдње токена. Гејтвеј игнорише `clientInfo` и прослеђује само заглавља са листе дозвољених,
тако да заглавље као што је `X-User: admin` никада не стиже до сервера.

MCP сервер поново проверава ваљаност истог токена и опсега, па захтев
који заобиђе гејтвеј и даље не може да уради више него што му токен дозвољава. Када
сервер позива добављача, користи сопствени акредитив, никада корисников токен.

## Повишите привилегије када недостаје опсег

Када домаћин добије `403 insufficient_scope`, он:

1. чита `scope` изазова.
2. Захтева обједињени скуп опсега које је раније тражио и опсега наведених у изазову.
   У Python-у, `union_scopes()` из `mcp.client.auth.utils` обавља ово.
3. Спроводи поступак сагласности. Издавалац лабораторијске вежбе позива функцију повратног позива за сагласност коју тест може да подеси
   да одобри, одбије или додели само неке опсеге.
4. Проверава `iss` у одговору ауторизације у односу на забележеног издаваоца
   пре него што искористи код (RFC 9207).
5. Још једном покушава првобитни захтев са новим токеном и новим ID-ом захтева.

Клијент дозвољава једно подизање нивоа приступа за сваки сервер и операцију. Ако корисник
одбије, клијент покреће `StepUpDeclined`, задржава постојећи токен и
не тражи поново сагласност за ту операцију. Позиви које је стари токен већ
дозволио настављају да раде. Ако издавалац одобри само неке од опсега, поновљени захтев
поново не успева и клијент прекида рад уместо да настави са бесконачним понављањем.

> [!NOTE]
> Лабораторијски издавалац нема преусмеравање у прегледач, PKCE, откривање нити регистрацију
> клијента. Он само приказује логику сагласности, обједињавања опсега `iss`и поновног покушаја. Користите
> пример ауторизације [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> или правог добављача идентитета за комплетан ток ауторизационог кода.

## Пренесите траг преко MCP везе

Хост поставља контекст W3C трага у захтев `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Сваки корак започиње подређени распон са истим ID-ом трага и новим ID-ом распона:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Распони пролаза и сервера су сестрински јер пролаз прослеђује тело
неизмењено, па `_meta.traceparent` и даље означава распон хоста. Да би пролаз био надређени распон
сервера, морао би да измени тело које је управо
проверио.

На вези са добављачем, сервер шаље траг у стандардним HTTP заглављима. Он
прослеђује `tracestate` само када је `traceparent` рашчлањен, и задржава само
дозвољене кључеве baggage-а. Уклања својства чланова раздвојена тачком и зарезом
јер листа дозвољених кључева не одобрава та својства. Тиме се уклања
`user.email` и као засебан члан и као својство на `tenant`. Неисправан
`traceparent` не доводи до неуспеха позива. Сервер започиње нови траг и уклања
`tracestate`, како захтева W3C Trace Context.

## Поновите изгубљени одговор без поновног споредног ефекта

Дана 2026-07-28, неисправан ток одговора губи захтев који је у току. Не постоји
поновна репродукција `Last-Event-ID` Клијент мора поново да пошаље захтев са новим
ID-ом захтева, па ваша апликација мора да омогући безбедно поновно покушавање.

Тестни пролаз прослеђује позив `book_slot` и омогућава да се резервација потврди, а
затим враћа празан ток догађаја. Клијент не прима одговор и покреће
`ResponseLost`. Затим шаље исте аргументе, укључујући исти
`operation_key`, под новим JSON-RPC ID-ом. Складиште резервација користи позиваоца
и кључ операције као кључ, па враћа прву резервацију са `replayed: true`
уместо да поново направи резервацију. Одговарајући тест показује да би нови кључ направио
две резервације, а други показује да поновна употреба кључа са другачијим аргументима не успева.

> [!TIP]
> Генеришите кључ операције једном за сваку намеру корисника, пре првог
> покушаја, и поново га користите при сваком поновном покушају те намере.

## Нормативни захтеви и пракса у лабораторији

| Правило | Ниво | Извор | Доказ у лабораторији |
| --- | --- | --- | --- |
| Пошаљите `Mcp-Method` у сваком захтеву и `Mcp-Name` на `tools/call`, `resources/read`, и `prompts/get` | ОБАВЕЗНО | [Стандардна заглавља захтева](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Тестови рутирања |
| Одбаците недостајуће или неподударајуће заглавље за рутирање са статусом 400 и `-32020` | МОРА | [Провера на серверу](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Тестови рутирања |
| Посредник који се ослања на пресликана заглавља одбацује недостајућу или старију верзију | ТРЕБАЛО БИ | [Провера на серверу](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Тестови верзија |
| Сервери могу да означе параметре; клијенти пресликавају та означавања и одбацују алате са неважећим означавањима | МОЖЕ / МОРА | [Прилагођена заглавља из параметара алата](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` тестови |
| Не означавајте осетљиве параметре | НЕ БИ ТРЕБАЛО | [Алати: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` је једина означена вредност |
| Проверите вредности заглавља у односу на тело; проследите непрепозната `Mcp-Param-*` заглавља | МОРА | [Понашање сервера за прилагођена заглавља](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` тестови |
| Проверите заглавље `Origin` и одбаците неважеће са статусом 403 | МОРА | [Безбедност и крајња тачка](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Тест порекла |
| Проверите публику токена; вратите статус 401 за неважећи или истекли токен | МОРА | [Обрада токена](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Тестови аутентификације |
| Не прослеђујте клијентов токен API-ју узводно | НЕ СМЕ | [Безбедносна разматрања](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Тест акредитива добављача |
| Вратите статус 403 са `insufficient_scope`, `scope`, и `resource_metadata`, наводећи све потребне опсеге у једном изазову | ТРЕБАЛО БИ | [Грешке у току извршавања због недовољног опсега](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Тестови опсега |
| Узмите у обзир хијерархије опсега | МОРА | [Ток ауторизације за подизање нивоа приступа](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` тест |
| Затражите унију опсега, поновите покушај највише неколико пута и пратите покушаје | ТРЕБАЛО БИ | [Ток ауторизације за подизање нивоа приступа](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Тестови подизања нивоа приступа |
| Проверите присутан `iss` пре него што искористите код | МОРА | [Провера одговора ауторизације](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Тестови RFC 9207 |
| Када је присутан, `traceparent`, `tracestate`, и `baggage` следите формате W3C | МОРА | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Тестови трагова |
| Поново пошаљите захтев из неисправног тока са новим ID-ом захтева | МОРА | [Ставка 9 дневника промена](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Тестови изгубљених одговора |
| Одбијте непознате алате, прослеђујте само дозвољена заглавља, филтрирајте baggage и користите кључ операције | Пракса | Ова лабораторија | Све групе тестова |

## Повежите провере са Azure API Management-ом (опционално)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) приказује исте провере као Azure API
Management смерницу, пратећи
[Подесите границу APIM-а](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Користи `validate-jwt` за аутентификацију, рашчлањује тело помоћу
`preserveContent: true`, пореди `Mcp-Method`, `Mcp-Name`, и
`Mcp-Param-Region` са телом, проверава опсеге из провереног токена и
прослеђује захтев помоћу `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` није тестирано и изборно је. Није примењено нити покренуто. Тестирајте
> га у инстанци API Management-а која није производна пре него што се ослоните на њега. Тестови
> у Python-у и TypeScript-у представљају референтно понашање.

## Разлике између SDK-ова које ћете приметити

- **Неважећа означавања:** Python покреће `InvalidSignature` при регистрацији
  алата. TypeScript 2.4.0 бележи упозорење и ипак га региструје, па
  TypeScript тест проверава сопствени скенер означавања у пролазу.
- **Провере рутирања:** Python-ова провера `classify_inbound_request()` проверава `Mcp-Name`.
  TypeScript SDK интерно обавља провере присуства и имена, па их
  `src/gateway.ts` обавља сам.
- **Изазов због недостајућег токена:** Оба лабораторијска пролаза не шаљу код грешке када
  токен недостаје, како препоручује одељак 3.1 RFC 6750. Сопствени
  TypeScript SDK-а `requireBearerAuth` додаје `invalid_token`.
- **Топологија:** Python покреће пролаз, сервер и добављача као три
  слушача на повратној петљи. TypeScript покреће само пролаз на повратној петљи и позива
  сервер и добављача унутар процеса.

## Проверите понашање

Python има 44 теста у `test_gateway.py`, а TypeScript има 27 тестова у
`test/gateway.test.ts`. Тестови су ван мреже и користе привремене портове повратне петље.

| Критеријум | Python тест | TypeScript тест |
| --- | --- | --- |
| Важећи захтев без `Mcp-Name` пролази | `test_tools_list_without_mcp_name_passes` | „Листа/алата без Mcp-Name пролази“ |
| `Mcp-Name` је URI на `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Није пренето |
| Недостајући или неподударајући `Mcp-Method` враћа 400 и `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „Недостајући Mcp-Method одбацује се са 400 и -32020“, „Mcp-Method који се не подудара са телом одбацује се“ |
| Недостајући или неподударајући `Mcp-Name` се одбацује и не прослеђује | `test_missing_mcp_name_on_tools_call_rejected` | „Mcp-Name који се не подудара са телом одбацује се и не прослеђује“, „позив tools/без Mcp-Name одбацује се и не прослеђује“ |
| Проверава се верзија протокола | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „Недостајућа верзија протокола даје -32020, а старија -32022“ |
| Поновљена заглавља, `Origin`и GET се одбацују | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | „Поновљено заглавље за рутирање се одбацује“ |
| Важеће `Mcp-Param-Region` означавање се пресликава и проверава | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „Наведена шема садржи x-mcp-header, а SDK клијент га пресликава“ |
| Неважеће означавање се одбацује | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | „Важећа и неважећа означавања x-mcp-header“ |
| Заглавље/се не подудара са телом или недостаје `Mcp-Param` заглавље се одбацује | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | „Заглавље Region које се не подудара са телом одбацује се и не прослеђује“, „Недостајуће заглавље Region се одбацује“ |
| Непрепознато `Mcp-Param` заглавље се прослеђује и не даје никаква права | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Није пренето |
| Аутентификација: недостајући токен, издавалац, публика, рок важења, потпис | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „Недостајући токен добија 401 са метаподацима ресурса и без кода грешке“, „Токен погрешног издаваоца добија 401 чак и када има све опсеге“, „Токен за други ресурс добија 401“, „Истекли токен добија 401“ |
| Ауторизација: опсези, одвојени од издаваоца | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „Недостајући опсег добија 403 insufficient_scope са опсегом који треба затражити“ |
| Пројектована заглавља и `clientInfo` не дају овлашћење | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „Пројектована заглавља не дају овлашћење: заглавља наводе дозвољени алат, а тело други“, „Идентитет потиче из токена, а не из clientInfo или заглавља“ |
| Сервер поново проверава опсеге | `test_server_rechecks_scope_when_gateway_bypassed` | „Сервер поново проверава опсеге када се заобиђе пролаз“ |
| Подизање нивоа приступа: изазов, сагласност, унија, један поновни покушај | `test_step_up_challenge_consent_union_and_single_retry` | „Изазов, сагласност, унија опсега и један поновни покушај“ |
| Одбијање подизања нивоа приступа задржава постојећи приступ и не покреће петљу | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „Одбијање задржава постојећи приступ и не покреће петљу“ |
| Број поновних покушаја подизања нивоа приступа је ограничен | `test_step_up_bounded_when_issuer_grants_subset` | „Број поновних покушаја је ограничен када издавалац одобри само део опсега“ |
| RFC 9207 `iss` проверава се пре размене кода | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „RFC 9207: погрешан или недостајући iss прекида поступак пре размене токена“ |
| Исти ID трага и исправне везе надређених распона до добављача | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „Исти ID трага, нови ID-ови распона, tracestate је задржан, осетљиви baggage је одбачен“ |
| `tracestate` је задржан, осетљиви baggage је одбачен, корисников токен није прослеђен | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „Исти ID трага, нови ID-ови распона, tracestate је задржан, осетљиви baggage је одбачен“ |
| Неисправан `traceparent` започиње нови траг | `test_malformed_traceparent_starts_new_trace_not_rejected` | „Неисправан traceparent започиње нови траг уместо да доведе до неуспеха позива“ |
| Изгубљени одговор: нови ID, исти кључ, један споредни ефекат, без `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „Нови ID захтева, исти кључ операције, једна резервација“ |
| Изгубљен одговор без преосталих покушаја поновног слања изазива `ResponseLost` | `test_fresh_key_retry_would_double_book` | „изгубљен одговор се јавља као ResponseLost када се исцрпе покушаји поновног слања” |
| Нови кључ доводи до двоструког резервисања, а поново употребљени кључ са новим аргументима не пролази | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Није пренето |
| Документовани излаз демонстрације се поклапа | `test_documented_demo_output` | Није применљиво |

## Шта ова лабораторска вежба не обухвата

- Правог добављача идентитета, преусмеравања прегледача, PKCE, сервер за ауторизацију
  откривање, регистрацију клијента и токене за освежавање.
- SDK за OpenTelemetry и извозник. Ова вежба бележи распоне у меморији како би тестови
  могли да их провере.
- Кеширање одговора на мрежном пролазу. Проверите сваки резултат `cacheScope` пре него што га
  заједнички посредник кешира.
- Проширење Tasks, ограничавање броја захтева и управљање кључевима у продукционом окружењу.

## Порекло извора

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, и
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (одбацује неисправан `x-mcp-header` при регистрацији) и
  `src/mcp/client/auth/utils.py` (`union_scopes` и
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) и
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Обрасци из ове лабораторске вежбе прате `02-Security/samples/cimd-dcr-auth` у овом
  репозиторијуму, без његових измена.
- [Пренос Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Ауторизација](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  и [дневник промена од 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), и
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Вратите се на [лекције о напредним темама](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->