# Правила на шлюза: разрешавайте заявката, която шлюзът действително препраща

> Този урок е съобразен със [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Много внедрявания на MCP поставят шлюз пред сървъра. Шлюзът маршрутизира,
ограничава честотата и разрешава трафика, често без да анализира JSON. От
2026-07-28 HTTP клиентите копират метода JSON-RPC, името на инструмента или ресурса,
както и избрани аргументи на инструмента в HTTP заглавки, за да могат шлюзовете да правят това
ефективно. Тези заглавки съдържат твърдения на клиента, а не факти. В тази лабораторна работа
изграждате шлюз, който доказва, че заглавките съответстват на тялото, удостоверява
токена и след това разрешава достъпа въз основа на токена и тялото, което препраща, никога само
въз основа на заглавка.

Представете си рецепцията на офис сграда. Стикерът за посетител гласи „Етаж 3,
среща със Сам“. Охранителят проверява дали стикерът съответства на резервацията в
регистъра на посетителите, проверява личната ви карта и взема решение въз основа на резервацията и
личната карта. Ако стикерът не съответства на резервацията, ще ви върнат на рецепцията,
а само стикерът никога не отваря врата.

## Цели на обучението

- Проверявайте `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`и `Mcp-Param-*`
  спрямо тялото на JSON-RPC и отхвърляйте несъответствие с HTTP 400 и `-32020`.
- Анотирайте нечувствителен аргумент на инструмент с `x-mcp-header`и разпознавайте
  анотациите, забранени от спецификацията.
- Поддържайте удостоверяването (подпис, издател, аудитория, срок на валидност) отделно от
  упълномощаването (обхвати)и докажете, че проектираните заглавки никога не предоставят достъп.
- Върнете `403 insufficient_scope` предизвикателство, а след това изпълнете ограничена стъпка за повишаване на достъпа, която
  заявява обединението на обхватите и обработва отказа на потребителя.
- Пренесете W3C `traceparent`, `tracestate`и `baggage` през скока към MCP до
  доставчик надолу по веригата и премахнете чувствителните данни по пътя.
- Повторете операция по запис, чийто отговор е изгубен, с нов идентификатор на заявка и същия
  ключ на операцията, така че записът да се извърши веднъж.

## Предварителни изисквания

Преминете през [поздрав MCP, защитен с OAuth](../mcp-oauth2-demo/README.md),
[Маршрутизиране на заявките към инструменти на MCP](../mcp-routing/README.md), и
[Заявки без състояние и изрични манипулатори](../../03-GettingStarted/17-stateless-core/README.md).
Примерът за упълномощаване [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
въвежда проверките за заглавки и RFC 9207, на които се основава тази лабораторна работа.

| Език | Среда за изпълнение | Версия на SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` и `@modelcontextprotocol/client` 2.4.0 | [Решение на TypeScript](solution/typescript/README.md) |

Не са ви нужни абонамент за облачна услуга, реален доставчик на идентичност или производствени
идентификационни данни. Всичко се изпълнява `127.0.0.1` с локален издател, чийто подписващ
ключ е умишлено публичен, така че никога не го използвайте повторно. Правилото за Azure API Management
в края на този урок е избираемо упражнение, което не е тествано.

## Как протича заявката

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

Всяко решение съдържа едни и същи четири части:

| Част | Python | TypeScript | Какво прави |
| --- | --- | --- | --- |
| Шлюз | `gateway.py` | `src/gateway.ts` | Проверява, удостоверява, разрешава, записва span и препраща точните байтове, които е проверил. |
| MCP сървър | `server.py` | `src/server.ts` | Предоставя `get_forecast(region)` и `book_slot(operation_key, region, slot)`, проверява отново обхватите и извиква доставчика. |
| Клиентски хост | `client.py` | `src/client.ts` | Копира заглавките, повишава обхватите, предава контекста на проследяването и безопасно повтаря заявки при изгубени отговори. |
| Издател на лабораторната работа | `tokens.py` | `src/tokens.ts` | Издава и проверява HS256 токени и изпълнява симулиран обмен на съгласие и код. |

## Изпълнение на лабораторната работа

От [`solution/python`](solution/python/README.md), инсталирайте фиксираната версия на SDK и
стартирайте хост клиента. Той стартира доставчика, MCP сървъра и шлюза
на свободни loopback портове.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Очакван изход:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Изход | Какво показва |
| --- | --- |
| `tools/list` | Нито един от двата инструмента не е изключен, затова и двата `x-mcp-header` анотации са валидни. |
| `same_trace` | Span на сървъра споделя идентификатора на проследяване на хоста. |
| `provider hop` | Хостът изпрати `tenant=contoso,user.email=alice@example.com`. Само разрешеният `tenant` член достигна до доставчика. |
| `step-up consent` | Токенът имаше `forecast:read`. `book_slot` Предизвикателството поиска `slots:book`, а клиентът заяви обединението на двата обхвата. |
| `book_slot` | Шлюзът отхвърли първия отговор, след като резервацията беше потвърдена. При повторния опит беше използван нов идентификатор на заявка и същият ключ на операцията, така че хранилището върна съществуващата резервация, вместо да създаде втора. |

Решението на TypeScript съдържа само тестове. От
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Съпоставяне на заглавките за маршрутизиране с тялото

Клиент Streamable HTTP изпраща тези заглавки при всяка POST заявка. Шлюзът може
да ги прочете, без да анализира JSON, затова първо трябва да провери дали отговарят на истината.

| Заглавка | Източник в тялото | Задължителна при |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Всяка заявка |
| `Mcp-Method` | `method` | Всяка заявка |
| `Mcp-Name` | `params.name` | `tools/call` и `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Метод, който не указва нищо, например `tools/list` или `server/discover`, няма
`Mcp-Name`, и шлюзът го приема:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Започнете с валидна заявка и променете едно нещо — шлюзът ще я откаже
преди да препрати каквото и да било. Това са същите отрицателни случаи, които
[изпраща примерът за сигурност на версия 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
към своя сървър:

| Промяна във валидна заявка | Резултат | Тест на Python |
| --- | --- | --- |
| Премахнете `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Изпратете `Mcp-Method: tools/list` с `tools/call` тяло | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Изпратете `tools/call` без `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Изпратете `resources/read` с `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Премахнете `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Изпратете `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` с `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Валидната `tools/list` заявка по-горе, без `Mcp-Name`, е
`test_tools_list_without_mcp_name_passes`.

За `resources/read`, `Mcp-Name` съдържа URI, например
`Mcp-Name: forecast://regions`. Стойност, която не може да бъде предадена като обикновен ASCII текст, използва
маркер `=?base64?...?=` , а шлюзът я декодира преди сравняването.

Шлюзът изпълнява проверките във фиксиран ред и всяка грешка спира
заявката, преди да бъде препратено каквото и да било:

1. Отхвърлете браузър `Origin` (403), тяло, което не е JSON (415), или тяло с размер над
   64 KB (413).
2. Удостоверете bearer токена (401).
3. Анализирайте една заявка JSON-RPC (`-32700` или `-32600`).
4. Отхвърлете повтаряща се заглавка за маршрутизиране, липсваща `MCP-Protocol-Version`
   (`-32020`)или неподдържана от шлюза версия (`-32022`).
5. Проверете `Mcp-Method` и `Mcp-Name` спрямо тялото (`-32020`).
6. Потърсете инструмента или метода в правилата на шлюза. Всичко, което не е изброено, се отхвърля
   403 `access_denied`.
7. Проверете всяка заглавка `Mcp-Param-*` спрямо аргументите на инструмента (`-32020`).
8. Проверете обхватите (403 `insufficient_scope`).
9. Запишете span на шлюза и препратете проверените байтове.

Ако заглавка не съответства на тялото, се връща HTTP 400 и грешка JSON-RPC,
например:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Копиране на нечувствителен аргумент с `Mcp-Param-Region`

Сървърът може да поиска от клиентите да копират аргумент на инструмент в `Mcp-Param-{Name}`
заглавка. Регионът за прогнозата не е секретен, затова Python сървърът го анотира:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` след което връща тази схема на свойството, а клиентът изпраща
`Mcp-Param-Region: north` при всяко извикване:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Според спецификацията анотацията е невалидна, ако стойността ѝ е празна, не е
токен на RFC 9110 или дублира друга анотация без разлика между главни и малки букви. Тя е
невалидна и за `number`, `object`, или `array` параметър, както и за свойство
до което се достига чрез `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
или `$ref`. Клиентите трябва да изключат инструмент с невалидна анотация от
списъка си с инструменти. Python SDK отива още по-далеч и отказва да регистрира инструмента.

> [!IMPORTANT]
> Проксита, балансьори на натоварването и журнали могат да виждат стойностите на заглавките. Никога не анотирайте
> парола, API ключ, токен или лични данни. Според спецификацията сървърите
> **НЕ ТРЯБВА** да правят това.

Шлюзът препраща и `Mcp-Param-*` заглавка, която не разпознава, както изисква
спецификацията, но тази заглавка никога не променя решение на правилата.

## Първо удостоверяване, после упълномощаване въз основа на тялото

Шлюзът изпълнява две отделни проверки и за всяка от тях има отделен тест
за неуспешен случай.

**Удостоверяването** отговаря на въпроса „Кой се обажда?“. Шлюзът проверява
подписа, `iss`, `aud`и `exp`. Токен от друг издател не преминава проверката, дори
когато съдържа всички обхвати; токен, издаден за друг ресурс, също не преминава,
защото аудиторията трябва да е URL адресът на този шлюз. И в двата случая се връща 401 `invalid_token`.
Заявка без токен получава 401 без код на грешка, както и `scope` и
`resource_metadata` за да знае клиентът откъде да започне:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Упълномощаването** отговаря на въпроса „Може ли този извикващ да направи това, което иска тялото?“. Шлюзът
чете името на инструмента от тялото (след като потвърди, че заглавките съвпадат с него) и
търси необходимия обхват. `slots:admin` означава `slots:book`, защото
сървърите трябва да отчитат йерархиите на обхватите. При липсващ обхват се връща едно
предизвикателство, в което са изброени всички обхвати, необходими за операцията:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Проектираните заглавки никога не разрешават достъп. Заявка, чиито заглавки указват
`get_forecast` докато тялото извиква `book_slot` не преминава проверката на заглавките, преди да се изпълни
каквато и да е логика за обхватите. Идентичността на извикващия се взема единствено от `sub`
твърдението в токена. Шлюзът игнорира `clientInfo` и препраща само разрешен списък от
заглавки, затова заглавка като `X-User: admin` никога не достига до сървъра.

MCP сървърът отново проверява същия токен и повторно проверява обхватите, така че заявка,
която заобикаля шлюза, пак не може да направи повече, отколкото позволява токенът ѝ. Когато
сървърът извика доставчика, той използва собствените си идентификационни данни, никога токена на потребителя.

## Повишаване на достъпа при липсващ обхват

Когато хостът получи `403 insufficient_scope`, той:

1. Прочита `scope` от предизвикателството.
2. Заявява обединението на обхватите, които е поискал по-рано, и оспорените
   обхвати. В Python `union_scopes()` от `mcp.client.auth.utils` извършва това.
3. Изпълнява съгласие. Издателят на лабораторната работа извиква функция за обратно извикване за съгласие, която тестът може да настрои
   да одобрява, отказва или предоставя само някои обхвати.
4. Проверява `iss` в отговора за оторизация спрямо записания издател
   преди да обмени кода (RFC 9207).
5. Повтаря първоначалната заявка веднъж с новия токен и нов идентификатор на заявката.

Клиентът позволява едно повишаване на нивото на достъп за всеки сървър и операция. Ако потребителят
откаже, клиентът генерира `StepUpDeclined`, запазва съществуващия си токен и
не подканва повторно за тази операция. Заявките, които старият токен вече
е разрешавал, продължават да работят. Ако издателят предостави само част от обхватите, повторният опит
отново е неуспешен и клиентът спира, вместо да влиза в цикъл.

> [!NOTE]
> Лабораторният издател няма пренасочване на браузъра, PKCE, откриване или регистрация на клиент.
> Показва само логиката за съгласие, обединяване на обхватите, `iss`и повторен опит. Използвайте
> примерната реализация за оторизация на [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> или реален доставчик на идентичност за пълния поток с код за оторизация.

## Проследяване през прехода към MCP

Хостът добавя контекст за проследяване по W3C към заявката `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Всеки преход започва дъщерен спан със същия идентификатор на проследяването и нов идентификатор на спана:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Спановете на шлюза и сървъра са братски, защото шлюзът препраща
тялото без промяна, така че `_meta.traceparent` все още указва спана на хоста. За да направи
шлюза родител на сървъра, той би трябвало да пренапише тялото, което току-що
е валидирал.

При прехода към доставчика сървърът изпраща проследяването в стандартните HTTP заглавки. Той
препраща `tracestate` само когато е `traceparent` анализиран и запазва само
ключовете за багаж, включени в списъка с разрешени. Той премахва разделените с точка и запетая свойства на членове,
защото списъкът с разрешени ключове не разрешава тези свойства. Така се премахва
`user.email` както като отделен член, така и като свойство на `tenant`. Невалиден
`traceparent` не води до неуспешно извикване. Сървърът започва ново проследяване и премахва
`tracestate`, както изисква W3C Trace Context.

## Повторете заявка при загубен отговор, без да предизвиквате вторичен ефект

На 2026-07-28 прекъснат поток отговор губи заявката в процес на изпълнение. Няма
повторно възпроизвеждане `Last-Event-ID` . Клиентът трябва да изпрати заявката отново с нов
идентификатор на заявката, затова приложението ви трябва да гарантира безопасност при повторен опит.

Тестовият шлюз препраща извикване `book_slot` на
, позволява извършването на резервацията и след това връща празен поток от събития. Клиентът не получава отговор и генерира
`ResponseLost`. След това изпраща същите аргументи, включително същия
`operation_key`, но с нов JSON-RPC идентификатор. Хранилището за резервации използва като ключ подателя
и ключа на операцията, затова връща първата резервация с `replayed: true`
вместо да прави нова резервация. Съответстващ тест показва, че нов ключ води до две резервации, а друг показва, че повторното използване на ключ с различни аргументи е неуспешно.
Генерирайте ключа на операцията веднъж за всяко намерение на потребителя, преди първия

> [!TIP]
> опит, и го използвайте повторно при всеки повторен опит за това намерение.
> Генерирайте ключа на операцията веднъж за всяко намерение на потребителя, преди първия

## Нормативни изисквания и практика в лабораторната среда

| Правило | Ниво | Източник | Доказателства от лабораторната среда |
| --- | --- | --- | --- |
| Изпращайте `Mcp-Method` при всяка заявка и `Mcp-Name` при `tools/call`, `resources/read`, и `prompts/get` | ЗАДЪЛЖИТЕЛНО | [Стандартни заглавки на заявката](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Тестове за маршрутизиране |
| Отхвърляйте липсваща или несъответстваща заглавка за маршрутизиране с 400 и `-32020` | ТРЯБВА | [Валидиране от сървъра](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Тестове за маршрутизиране |
| Междинен компонент, който разчита на огледални заглавки, отхвърля липсваща или остаряла версия | СЛЕДВА | [Валидиране от сървъра](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Тестове за версията |
| Сървърите могат да поясняват параметри; клиентите отразяват поясненията и отхвърлят инструменти с невалидни пояснения | МОЖЕ / ТРЯБВА | [Персонализирани заглавки от параметрите на инструмента](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` тестове |
| Не пояснявайте чувствителни параметри | НЕ СЛЕДВА | [Инструменти: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` е единствената пояснена стойност |
| Валидирайте стойностите на заглавките спрямо тялото; препращайте неразпознатите `Mcp-Param-*` заглавки | ТРЯБВА | [Поведение на сървъра за персонализирани заглавки](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` тестове |
| Валидирайте заглавката `Origin` и отхвърляйте невалидна стойност с 403 | ТРЯБВА | [Сигурност и крайна точка](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Тест за Origin |
| Валидирайте аудиторията на токена; връщайте 401 при невалиден или изтекъл токен | ТРЯБВА | [Обработка на токени](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Тестове за удостоверяване |
| Не препращайте токена на клиента към API нагоре по веригата | НЕ ТРЯБВА | [Съображения за сигурността](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Тест за удостоверенията на доставчика |
| Връщайте 403 с `insufficient_scope`, `scope`, и `resource_metadata`, като в едно предизвикателство посочвате всички необходими обхвати | СЛЕДВА | [Грешки по време на изпълнение за недостатъчни обхвати](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Тестове за обхватите |
| Отчитайте йерархиите на обхватите | ТРЯБВА | [Поток за повишаване на нивото на оторизация](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` тест |
| Заявявайте обединението на обхватите, повтаряйте най-много няколко пъти и проследявайте опитите | СЛЕДВА | [Поток за повишаване на нивото на оторизация](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Тестове за повишаване на нивото |
| Валидирайте наличен `iss` преди да обмените кода | ТРЯБВА | [Валидиране на отговора за оторизация](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Тестове за RFC 9207 |
| Когато присъстват, `traceparent`, `tracestate`, а `baggage` трябва да съответстват на форматите на W3C | ТРЯБВА | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Тестове за проследяване |
| Изпращайте отново заявка от прекъснат поток с нов идентификатор на заявката | ТРЯБВА | [Елемент 9 в журнала на промените](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Тестове за загубен отговор |
| Отхвърляйте непознати инструменти, разрешавайте само заглавки от списъка, филтрирайте багаж и използвайте ключ на операцията | Практика | Тази лабораторна среда | Всички групи тестове |

## Съпоставяне на проверките с Azure API Management (по избор)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) представя същите проверки като политика на Azure API
Management, следвайки
[Конфигуриране на границата на APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Тя използва `validate-jwt` за удостоверяване, анализира тялото с
`preserveContent: true`, сравнява `Mcp-Method`, `Mcp-Name`, и
`Mcp-Param-Region` с тялото, проверява обхватите от валидирания токен и
препраща заявката с `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` е незадължителен пример, който не е тестван. Той не е бил внедрен или изпълнен. Тествайте
> го в екземпляр на API Management, който не е производствен, преди да разчитате на него. Тестовете на
> Python и TypeScript са еталонното поведение.

## Разлики между SDK, които ще забележите

- **Невалидни пояснения:** Python генерира `InvalidSignature` при регистриране на
  инструмента. TypeScript 2.4.0 записва предупреждение и въпреки това го регистрира, затова
  тестът на TypeScript проверява собствения скенер за пояснения на шлюза.
- **Проверки за маршрутизиране:** Методът на Python `classify_inbound_request()` проверява `Mcp-Name`.
  SDK на TypeScript извършва вътрешно проверките за наличие и име, затова
  `src/gateway.ts` ги изпълнява самостоятелно.
- **Предизвикателство при липсващ токен:** И двата лабораторни шлюза не изпращат код за грешка, когато
  токенът липсва, както препоръчва раздел 3.1 на RFC 6750. Собственото
  на SDK на TypeScript `requireBearerAuth` добавя `invalid_token`.
- **Топология:** Python изпълнява шлюза, сървъра и доставчика като три
  слушателя на loopback адреси. TypeScript изпълнява само шлюза на loopback адрес и извиква
  сървъра и доставчика в процеса.

## Проверка на поведението

Python има 44 теста в `test_gateway.py`, а TypeScript има 27 теста в
`test/gateway.test.ts`. Тестовете са офлайн и използват временни loopback портове.

| Критерий | Тест на Python | Тест на TypeScript |
| --- | --- | --- |
| Валидна заявка без `Mcp-Name` успешно преминава | `test_tools_list_without_mcp_name_passes` | „tools/заявка за списък без Mcp-Name преминава“ |
| `Mcp-Name` е URI в `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Не е пренесено |
| Липсващ или несъответстващ `Mcp-Method` връща 400, а `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „Липсващият Mcp-Method се отхвърля с 400 и -32020“, „Mcp-Method, който не съответства на тялото, се отхвърля“ |
| Липсващ или несъответстващ `Mcp-Name` се отхвърля и не се препраща | `test_missing_mcp_name_on_tools_call_rejected` | „Mcp-Name, който не съответства на тялото, се отхвърля и не се препраща“, „извикване на tools/без Mcp-Name се отхвърля и не се препраща“ |
| Проверява се версията на протокола | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „Липсваща версия на протокола дава -32020, а по-стара версия — -32022“ |
| Повтарящи се заглавки, `Origin`, и GET се отхвърлят | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | „Повтаряща се заглавка за маршрутизиране се отхвърля“ |
| Валидно `Mcp-Param-Region` пояснение се отразява и валидира | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „Схемата в списъка съдържа x-mcp-header и клиентът на SDK го отразява“ |
| Невалидно пояснение се отхвърля | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | „Валидни и невалидни пояснения за x-mcp-header“ |
| Несъответствие между заглавка/и тялото или липсваща `Mcp-Param` заглавка се отхвърля | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | „Заглавка Region, която не съответства на тялото, се отхвърля и не се препраща“, „Липсваща заглавка Region се отхвърля“ |
| Неразпозната `Mcp-Param` заглавка се препраща и не предоставя никакви разрешения | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Не е пренесено |
| Удостоверяване: липсващ токен, издател, аудитория, срок на валидност, подпис | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „Липсващ токен води до 401 с метаданни за ресурса и без код за грешка“, „Токен от грешен издател води до 401 дори с всички обхвати“, „Токен за друг ресурс води до 401“, „Изтекъл токен води до 401“ |
| Оторизация: обхвати, разграничени от издателя | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „Липсващ обхват води до 403 insufficient_scope с обхвата, който трябва да бъде заявен“ |
| Проектирани заглавки и `clientInfo` не предоставят разрешения | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „Проектираните заглавки не предоставят разрешения: заглавките указват разрешен инструмент, а тялото — друг“, „Идентичността се извлича от токена, а не от clientInfo или заглавка“ |
| Сървърът проверява повторно обхватите | `test_server_rechecks_scope_when_gateway_bypassed` | „Сървърът проверява повторно обхватите, когато се заобиколи шлюзът“ |
| Повишаване на нивото: предизвикателство, съгласие, обединение, един повторен опит | `test_step_up_challenge_consent_union_and_single_retry` | „Предизвикателство, съгласие, обединение на обхватите и един повторен опит“ |
| Отказът при повишаване на нивото запазва съществуващия достъп и не води до цикъл | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „Отказът запазва съществуващия достъп и не води до цикъл“ |
| Повторните опити при повишаване на нивото са ограничени | `test_step_up_bounded_when_issuer_grants_subset` | „Броят на повторните опити е ограничен, когато издателят предостави само подмножество“ |
| RFC 9207 `iss` се проверява преди размяната на кода | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „RFC 9207: неправилен или липсващ iss спира процеса преди размяната на токена“ |
| Един и същ идентификатор на проследяването и правилни родителски връзки към доставчика | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „Един и същ идентификатор на проследяването, нови идентификатори на спановете, tracestate се запазва, чувствителният багаж се премахва“ |
| `tracestate` се запазва, чувствителният багаж се премахва, потребителският токен не се препраща | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „Един и същ идентификатор на проследяването, нови идентификатори на спановете, tracestate се запазва, чувствителният багаж се премахва“ |
| Невалиден `traceparent` започва ново проследяване | `test_malformed_traceparent_starts_new_trace_not_rejected` | „Невалиден traceparent започва ново проследяване, вместо да прекратява извикването с грешка“ |
| Загубен отговор: нов идентификатор, същият ключ, един вторичен ефект, без `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „Нов идентификатор на заявката, същият ключ на операцията, една резервация“ |
| Изгубен отговор, когато не остават опити за повторение, води до `ResponseLost` | `test_fresh_key_retry_would_double_book` | „изгубен отговор се проявява като ResponseLost, когато опитите за повторение се изчерпят“ |
| Нов ключ създава две резервации, а повторно използван ключ с нови аргументи води до грешка | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Не е пренесено |
| Демонстрационният изход, описан в документацията, съвпада | `test_documented_demo_output` | Неприложимо |

## Какво не обхваща тази лабораторна работа

- Истински доставчик на идентичност, пренасочвания в браузъра, PKCE, откриване на сървър за оторизация
  клиентска регистрация и токени за обновяване.
- SDK и експортьор на OpenTelemetry. Лабораторната работа записва спанове в паметта, така че тестовете
  да могат да правят проверки по тях.
- Кеширане на отговори в шлюза. Проверете резултата на всеки `cacheScope` преди даден
  споделен междинен кеш да го кешира.
- Разширението Tasks, ограничаването на честотата на заявките и управлението на ключове в продукционна среда.

## Произход на изходния код

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, и
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (отхвърля невалиден `x-mcp-header` при регистрацията) и
  `src/mcp/client/auth/utils.py` (`union_scopes` и
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) и
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Моделите в лабораторната работа следват `02-Security/samples/cimd-dcr-auth` в това
  хранилище, без да го променят.
- [Транспортиране чрез Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Оторизация](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  и [списъка с промените от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Контекст за проследяване на W3C](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), и
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Върнете се към уроците по [Разширени теми](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->