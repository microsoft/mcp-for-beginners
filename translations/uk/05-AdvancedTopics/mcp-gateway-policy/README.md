# Політика шлюзу: авторизуйте запит, який шлюз фактично пересилає

> Цей урок відповідає [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

У багатьох розгортаннях MCP перед сервером розміщують шлюз. Шлюз маршрутизує
запити, обмежує їхню частоту й авторизує трафік, часто не аналізуючи JSON. Починаючи з
2026-07-28, HTTP-клієнти копіюють метод JSON-RPC, назву інструмента або ресурсу
та вибрані аргументи інструмента в HTTP-заголовки, щоб шлюзи могли виконувати ці перевірки
дешево. Ці заголовки — твердження клієнта, а не факти. У цій лабораторній роботі
ви створите шлюз, який перевіряє, чи заголовки збігаються з тілом, автентифікує
токен, а потім авторизує на основі токена й тіла, яке він пересилає, а не лише
на основі заголовка.

Уявіть стійку реєстрації в офісній будівлі. На вашій перепустці написано: «3-й поверх,
зустріч із Семом». Охоронець перевіряє, чи збігається перепустка з бронюванням у
журналі відвідувачів, перевіряє ваше посвідчення особи й ухвалює рішення на основі бронювання та
посвідчення. Якщо перепустка не відповідає бронюванню, вас відправлять назад до рецепції,
а сама по собі перепустка не відчинить жодних дверей.

## Навчальні цілі

- Перевіряти `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`і `Mcp-Param-*`
  за тілом JSON-RPC та відхиляти невідповідність із HTTP 400 і `-32020`.
- Анотувати несекретний аргумент інструмента за допомогою `x-mcp-header`і розпізнавати
  анотації, які забороняє специфікація.
- Відокремлювати автентифікацію (підпис, видавця, аудиторію, строк дії) від
  авторизації (області дії)і доводити, що проєктовані заголовки ніколи не надають доступу.
- Повертати `403 insufficient_scope` виклик автентифікації, а потім виконувати обмежене підвищення рівня доступу, яке
  запитує об’єднання областей дії та обробляє відмову користувача.
- Передавати W3C `traceparent`, `tracestate`і `baggage` через перехід MCP до
  провайдера, видаляючи дорогою конфіденційні дані.
- Повторювати запис, відповідь на який було втрачено, з новим ідентифікатором запиту та тим самим
  ключем операції, щоб запис виконувався лише один раз.

## Попередні вимоги

Виконайте [Привітання MCP, захищене OAuth](../mcp-oauth2-demo/README.md),
[Маршрутизація запитів до інструментів MCP](../mcp-routing/README.md)і
[Запити без стану та явні дескриптори](../../03-GettingStarted/17-stateless-core/README.md).
У [прикладі авторизації CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
розглянуто заголовок і перевірки RFC 9207, на яких ґрунтується ця лабораторна робота.

| Мова | Середовище виконання | Закріплена версія SDK | Інструкції |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Рішення для Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` і `@modelcontextprotocol/client` 2.4.0 | [Рішення для TypeScript](solution/typescript/README.md) |

Вам не потрібні хмарна підписка, справжній постачальник ідентифікації чи робочі
облікові дані. Усе працює локально на `127.0.0.1` із локальним видавцем, ключ підпису якого навмисно є загальнодоступним, тож ніколи не використовуйте його повторно. Політика Azure API Management
наприкінці цього уроку — необов’язкова, неперевірена додаткова вправа.
наприкінці цього уроку — необов’язкова, неперевірена додаткова вправа.

## Як проходить запит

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

У кожному рішенні є ті самі чотири частини:

| Частина | Python | TypeScript | Призначення |
| --- | --- | --- | --- |
| Шлюз | `gateway.py` | `src/gateway.ts` | Перевіряє, автентифікує, авторизує, записує трасу й пересилає точні перевірені байти. |
| Сервер MCP | `server.py` | `src/server.ts` | Надає `get_forecast(region)` і `book_slot(operation_key, region, slot)`, повторно перевіряє області дії та викликає провайдера. |
| Клієнт-хост | `client.py` | `src/client.ts` | Відтворює заголовки, запитує підвищення рівня доступу, передає контекст трасування та безпечно повторює запити після втрати відповідей. |
| Видавець лабораторної роботи | `tokens.py` | `src/tokens.ts` | Видає та перевіряє токени HS256, а також імітує згоду й обмін кодів. |

## Запустіть лабораторну роботу

У [`solution/python`](solution/python/README.md), встановіть закріплену версію SDK і
запустіть клієнт-хост. Він запускає провайдера, сервер MCP і шлюз
на вільних портах loopback.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Очікуваний результат:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Вивід | Що демонструє |
| --- | --- |
| `tools/list` | Жоден інструмент не виключено, тож обидві `x-mcp-header` анотації дійсні. |
| `same_trace` | Траса сервера має той самий ідентифікатор траси, що й траса хоста. |
| `provider hop` | Хост надіслав `tenant=contoso,user.email=alice@example.com`. До провайдера потрапив лише дозволений списоком `tenant` учасник. |
| `step-up consent` | Токен мав `forecast:read`. У `book_slot` запиті автентифікації було вказано `slots:book`, і клієнт запросив об’єднання обох областей дії. |
| `book_slot` | Шлюз відкинув першу відповідь після фіксації бронювання. Повторний запит мав новий ідентифікатор запиту й той самий ключ операції, тож сховище відтворило бронювання, а не створило друге. |

Рішення для TypeScript містить лише тести. Перейдіть до
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Зіставте заголовки маршрутизації з тілом

Клієнт Streamable HTTP надсилає ці заголовки з кожним POST-запитом. Шлюз може
читати їх, не аналізуючи JSON, тому спочатку він має переконатися, що вони відповідають дійсності.

| Заголовок | Джерело в тілі | Обов’язковий для |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Кожного запиту |
| `Mcp-Method` | `method` | Кожного запиту |
| `Mcp-Name` | `params.name` | `tools/call` і `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Метод, який нічого не називає, наприклад `tools/list` або `server/discover`, не має
`Mcp-Name`, і шлюз приймає його:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Змініть щось у дійсному запиті — і шлюз відхилить його
до пересилання будь-чого. Це ті самі негативні випадки, які
[приклад безпеки 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
надсилає своєму серверу:

| Зміна дійсного запиту | Результат | Тест Python |
| --- | --- | --- |
| Видалити `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Надіслати `Mcp-Method: tools/list` з `tools/call` тілом | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Надіслати `tools/call` без `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Надіслати `resources/read` з `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Видалити `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Надіслати `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` з `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Дійсний `tools/list` запит вище, без `Mcp-Name`, є
`test_tools_list_without_mcp_name_passes`.

Для `resources/read`, `Mcp-Name` містить URI, наприклад
`Mcp-Name: forecast://regions`. Значення, яке не можна передати звичайним ASCII, використовує
маркер `=?base64?...?=` , і шлюз декодує його перед порівнянням.

Шлюз виконує перевірки в заданому порядку, і кожна помилка зупиняє
запит до пересилання будь-чого:

1. Відхилити браузерний `Origin` (403), тіло не у форматі JSON (415), або тіло розміром понад
   64 КБ (413).
2. Автентифікувати токен bearer (401).
3. Розібрати один запит JSON-RPC (`-32700` або `-32600`).
4. Відхилити повторюваний заголовок маршрутизації, відсутній `MCP-Protocol-Version`
   (`-32020`), або версію, яку шлюз не підтримує (`-32022`).
5. Перевірити `Mcp-Method` і `Mcp-Name` за тілом (`-32020`).
6. Знайти інструмент або метод у політиці шлюзу. Усе, чого немає у списку, буде
   403 `access_denied`.
7. Перевірити кожен `Mcp-Param-*` заголовок за аргументами інструмента (`-32020`).
8. Перевірити області дії (403 `insufficient_scope`).
9. Записати трасу шлюзу й переслати перевірені байти.

Якщо заголовок не відповідає тілу, повертається HTTP 400 і помилка JSON-RPC,
наприклад:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Віддзеркальте несекретний аргумент за допомогою `Mcp-Param-Region`

Сервер може попросити клієнтів скопіювати аргумент інструмента в `Mcp-Param-{Name}`
заголовок. Регіон прогнозу не є секретним, тож сервер Python анотує його:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` а потім повертає цю схему властивості, і клієнт надсилає
`Mcp-Param-Region: north` з кожним викликом:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Специфікація вважає анотацію недійсною, якщо її значення порожнє, не є
токеном RFC 9110 або повторює інший випадок анотації без урахування регістру. Анотація також недійсна для
параметра `number`, `object`чи `array` властивості, або для властивості
вкладеної через `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
або `$ref`. Клієнти мають вилучати інструмент із недійсною анотацією зі свого
списку інструментів. SDK Python іде далі й відмовляється реєструвати такий інструмент.

> [!IMPORTANT]
> Проксі, балансувальники навантаження та журнали можуть бачити значення заголовків. Ніколи не анотуйте
> пароль, ключ API, токен або персональні дані. У специфікації зазначено, що сервери
> **НЕ МАЮТЬ** цього робити.

Шлюз також пересилає `Mcp-Param-*` заголовок, якого він не розпізнає, як того вимагає
специфікація, але цей заголовок ніколи не впливає на рішення політики.

## Спочатку автентифікуйте, потім авторизуйте на основі тіла

Шлюз виконує дві окремі перевірки, і для кожної помилки є окремий
тест.

**Автентифікація** відповідає на запитання «Хто викликає?». Шлюз перевіряє
підпис, `iss`, `aud`і `exp`. Токен від іншого видавця відхиляється, навіть
якщо містить усі області дії, а токен, виданий для іншого ресурсу, відхиляється
тому, що аудиторією має бути URL цього шлюзу. В обох випадках повертається 401 `invalid_token`.
Запит без токена отримує 401 без коду помилки, а також `scope` і
`resource_metadata` , щоб клієнт знав, із чого почати:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Авторизація** відповідає на запитання «Чи може цей викликач виконати те, що запитує тіло?». Шлюз
читає назву інструмента з тіла (після підтвердження, що заголовки їй відповідають) і
шукає потрібну область дії. `slots:admin` означає `slots:book`, оскільки
сервери мають враховувати ієрархії областей дії. Якщо область дії відсутня, надсилається один
виклик автентифікації з переліком усіх потрібних для операції областей дії:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Проєктовані заголовки ніколи не надають права на авторизацію. Запит, у заголовках якого вказано
`get_forecast` , тоді як тіло викликає `book_slot` , не проходить перевірку заголовків, перш ніж
почнеться будь-яка перевірка областей дії. Ідентичність викликача визначається лише за `sub`
твердженням токена. Шлюз ігнорує `clientInfo` і пересилає лише дозволений список
заголовків, тож такий заголовок, як `X-User: admin` , ніколи не потрапляє на сервер.

Сервер MCP повторно перевіряє той самий токен і області дії, тож запит,
який оминув шлюз, однаково не зможе виконати більше, ніж дозволяє його токен. Коли
сервер викликає провайдера, він використовує власні облікові дані, а не токен користувача.

## Підвищіть рівень доступу, якщо бракує області дії

Коли хост отримує `403 insufficient_scope`, він:

1. Читає `scope` з виклику автентифікації.
2. Запитує об’єднання областей дії, запитаних раніше, та областей дії з виклику автентифікації.
   У Python `union_scopes()` із `mcp.client.auth.utils` виконує це.
3. Запускає надання згоди. У лабораторній роботі видавець викликає зворотний виклик згоди, який тест може налаштувати
   на схвалення, відмову або надання лише деяких областей дії.
4. Перевіряє `iss` у відповіді авторизації на відповідність записаному видавцю
   перед обміном коду (RFC 9207).
5. Повторює початковий запит один раз із новим токеном і новим ідентифікатором запиту.

Клієнт дозволяє одне підвищення рівня доступу для кожного сервера й операції. Якщо користувач
відмовляється, клієнт генерує помилку `StepUpDeclined`, зберігає наявний токен і
більше не запитує дозволу для цієї операції. Виклики, які вже дозволяв старий токен,
продовжують працювати. Якщо видавець надає лише частину запитаних областей доступу, повторний запит
знову завершується помилкою, і клієнт зупиняється, а не зациклюється.

> [!NOTE]
> Тестовий видавець не підтримує браузерне переспрямування, PKCE, виявлення чи реєстрацію
> клієнта. Він лише демонструє логіку згоди, об’єднання областей доступу `iss`та повторного запиту. Скористайтеся
> прикладом авторизації [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> або справжнім постачальником ідентифікації для повного потоку коду авторизації.

## Передавання трасування через перехід MCP

Хост додає контекст трасування W3C до запиту в `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Кожен перехід починає дочірній спан із тим самим ідентифікатором трасування та новим ідентифікатором спана:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Спани шлюзу й сервера є сусідніми, оскільки шлюз пересилає
тіло без змін, тож `_meta.traceparent` і далі вказує на спан хоста. Щоб зробити
шлюз батьківським спаном сервера, йому довелося б переписати щойно
перевірене тіло.

Під час переходу до постачальника сервер надсилає трасування у стандартних HTTP-заголовках. Він
пересилає `tracestate` лише якщо `traceparent` розібрано, і залишає лише
дозволені ключі baggage. Він видаляє властивості елементів, відокремлені крапкою з комою,
оскільки список дозволених ключів не дозволяє ці властивості. Це видаляє
`user.email` і як окремий елемент, і як властивість у `tenant`. Некоректний
`traceparent` не призводить до помилки виклику. Сервер починає нове трасування та відкидає
`tracestate`, як того вимагає W3C Trace Context.

## Повторне надсилання запиту після втрати відповіді без повторного побічного ефекту

28.07.2026 зламаний потік відповіді втрачає запит, що перебував у процесі виконання. Немає
повторного відтворення `Last-Event-ID` . Клієнт має надіслати запит знову з новим
ідентифікатором запиту, тому ваша програма має зробити повтор безпечним.

Тестовий шлюз пересилає виклик `book_slot` бронювання, дозволяє зафіксувати його, а
потім повертає порожній потік подій. Клієнт не отримує відповіді й генерує помилку
`ResponseLost`. Потім він надсилає ті самі аргументи, зокрема той самий
`operation_key`, але з новим ідентифікатором JSON-RPC. Сховище бронювань використовує ключ із викликувача
й ключа операції, тому повертає перше бронювання з `replayed: true`
замість створення нового. Відповідний тест показує, що з новим ключем було б створено
два бронювання, а інший тест показує, що повторне використання ключа з іншими аргументами завершується помилкою.

> [!TIP]
> Створюйте ключ операції один раз для кожного наміру користувача, до першої
> спроби, і повторно використовуйте його для кожного повтору цього наміру.

## Нормативні вимоги та практика лабораторної роботи

| Правило | Рівень | Джерело | Підтвердження в лабораторній роботі |
| --- | --- | --- | --- |
| Надсилайте `Mcp-Method` у кожному запиті та `Mcp-Name` у `tools/call`, `resources/read`, а також `prompts/get` | ОБОВ’ЯЗКОВО | [Стандартні заголовки запиту](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Тести маршрутизації |
| Відхиляйте відсутній або невідповідний заголовок маршрутизації з кодом 400 і `-32020` | ОБОВ’ЯЗКОВО | [Перевірка сервером](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Тести маршрутизації |
| Посередник, який покладається на дзеркальні заголовки, відхиляє відсутню або застарілу версію | РЕКОМЕНДОВАНО | [Перевірка сервером](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Тести версій |
| Сервери можуть анотувати параметри; клієнти віддзеркалюють ці анотації та відкидають інструменти з некоректними анотаціями | МОЖНА / ОБОВ’ЯЗКОВО | [Власні заголовки з параметрів інструмента](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` тести |
| Не анотуйте конфіденційні параметри | НЕ РЕКОМЕНДОВАНО | [Інструменти: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` це єдине анотоване значення |
| Перевіряйте значення заголовків за тілом; пересилайте нерозпізнані `Mcp-Param-*` заголовки | ОБОВ’ЯЗКОВО | [Поведінка сервера для власних заголовків](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` тести |
| Перевіряйте заголовок `Origin` і відхиляйте некоректне значення з кодом 403 | ОБОВ’ЯЗКОВО | [Безпека та кінцева точка](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Тест Origin |
| Перевіряйте аудиторію токена; для некоректного або простроченого токена повертайте 401 | ОБОВ’ЯЗКОВО | [Обробка токена](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Тести автентифікації |
| Не передавайте токен клієнта до висхідного API | ЗАБОРОНЕНО | [Міркування щодо безпеки](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Тест облікових даних постачальника |
| Повертайте 403 із `insufficient_scope`, `scope`та `resource_metadata`, зазначаючи всі потрібні області доступу в одному запиті | РЕКОМЕНДОВАНО | [Помилки середовища виконання через недостатні дозволи](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Тести областей доступу |
| Враховуйте ієрархії областей доступу | ОБОВ’ЯЗКОВО | [Потік підвищення рівня авторизації](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` тест |
| Запитуйте об’єднання областей доступу, повторюйте запит лише кілька разів і відстежуйте спроби | РЕКОМЕНДОВАНО | [Потік підвищення рівня авторизації](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Тести підвищення рівня авторизації |
| Перевіряйте наявний `iss` перед обміном коду | ОБОВ’ЯЗКОВО | [Перевірка відповіді авторизації](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Тести RFC 9207 |
| Якщо наявний, `traceparent`, `tracestate`та `baggage` відповідайте форматам W3C | ОБОВ’ЯЗКОВО | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Тести трасування |
| Повторно надсилайте запит із пошкодженого потоку з новим ідентифікатором запиту | ОБОВ’ЯЗКОВО | [Пункт 9 журналу змін](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Тести втраченої відповіді |
| Забороняйте невідомі інструменти, використовуйте список дозволених заголовків для пересилання, фільтруйте baggage, застосовуйте ключ операції | Практика | Ця лабораторна робота | Усі групи тестів |

## Зіставлення перевірок з Azure API Management (необов’язково)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) показує ті самі перевірки у вигляді політики Azure API
Management, відповідно до
[Налаштування межі APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Вона використовує `validate-jwt` для автентифікації, розбирає тіло за допомогою
`preserveContent: true`, порівнює `Mcp-Method`, `Mcp-Name`та
`Mcp-Param-Region` з тілом, перевіряє області доступу за перевіреним токеном і
пересилає запит за допомогою `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` це необов’язкова вправа, яку не тестували. Її не розгортали й не запускали. Перевірте
> її в непроизводственному екземплярі API Management, перш ніж покладатися на неї. Тести
> Python і TypeScript є еталонною поведінкою.

## Відмінності між SDK, які ви помітите

- **Некоректні анотації:** Python генерує помилку `InvalidSignature` під час реєстрації
  інструмента. TypeScript 2.4.0 записує попередження й усе одно реєструє його, тому
  тест TypeScript перевіряє власний сканер анотацій шлюзу.
- **Перевірки маршрутизації:** У Python `classify_inbound_request()` перевіряє `Mcp-Name`.
  TypeScript SDK виконує перевірки наявності та імені внутрішньо, тож
  `src/gateway.ts` виконує їх самостійно.
- **Запит без токена:** Обидва тестові шлюзи не надсилають код помилки, якщо
  токен відсутній, як рекомендує розділ 3.1 RFC 6750. Власний
  код TypeScript SDK `requireBearerAuth` додає `invalid_token`.
- **Топологія:** Python запускає шлюз, сервер і постачальника як три
  слухачі loopback. TypeScript запускає лише шлюз на loopback, а до сервера
  й постачальника звертається в межах процесу.

## Перевірка поведінки

У Python є 44 тести у `test_gateway.py`, а в TypeScript — 27 тестів у
`test/gateway.test.ts`. Вони працюють офлайн і використовують тимчасові loopback-порти.

| Критерій | Тест Python | Тест TypeScript |
| --- | --- | --- |
| Коректний запит без `Mcp-Name` проходить | `test_tools_list_without_mcp_name_passes` | «tools/list без Mcp-Name проходить» |
| `Mcp-Name` — це URI на `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Не перенесено |
| Відсутній або невідповідний `Mcp-Method` повертає 400, а `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | «відсутній Mcp-Method відхиляється з кодом 400 і -32020», «Mcp-Method, що не відповідає тілу, відхиляється» |
| Відсутній або невідповідний `Mcp-Name` відхиляється й не пересилається | `test_missing_mcp_name_on_tools_call_rejected` | «Mcp-Name, що не відповідає тілу, відхиляється й не пересилається», «виклик tools/без Mcp-Name відхиляється й не пересилається» |
| Версію протоколу перевірено | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | «відсутня версія протоколу дає -32020, а застаріла — -32022» |
| Повторювані заголовки, `Origin`і GET відхиляються | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | «повторюваний заголовок маршрутизації відхиляється» |
| Коректна `Mcp-Param-Region` анотація віддзеркалюється та перевіряється | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | «схема зі списку містить x-mcp-header, а клієнт SDK віддзеркалює його» |
| Некоректна анотація відхиляється | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | «коректні й некоректні анотації x-mcp-header» |
| Невідповідність між заголовком/і тілом або відсутній `Mcp-Param` заголовок відхиляється | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | «заголовок Region, що не відповідає тілу, відхиляється й не пересилається», «відсутній заголовок Region відхиляється» |
| Нерозпізнаний `Mcp-Param` заголовок пересилається, але нічого не надає | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Не перенесено |
| Автентифікація: відсутній токен, видавець, аудиторія, строк дії, підпис | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | «відсутній токен дає 401 із метаданими ресурсу та без коду помилки», «токен від неправильного видавця дає 401 навіть за наявності всіх областей доступу», «токен для іншого ресурсу дає 401», «прострочений токен дає 401» |
| Авторизація: області доступу, окремі від видавця | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | «відсутня область доступу дає 403 insufficient_scope із зазначенням області доступу, яку потрібно запитати» |
| Спроєктовані заголовки та `clientInfo` не надають дозволу | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | «спроєктовані заголовки не надають дозволу: заголовки вказують на дозволений інструмент, а тіло — на інший», «ідентичність визначається за токеном, а не за clientInfo чи заголовком» |
| Сервер повторно перевіряє області доступу | `test_server_rechecks_scope_when_gateway_bypassed` | «сервер повторно перевіряє області доступу, коли обхід шлюзу можливий» |
| Підвищення рівня доступу: виклик, згода, об’єднання, одна повторна спроба | `test_step_up_challenge_consent_union_and_single_retry` | «виклик, згода, об’єднання областей доступу та одна повторна спроба» |
| Відмова від підвищення рівня доступу зберігає наявний доступ і не спричиняє циклу | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | «відмова зберігає наявний доступ і не спричиняє циклу» |
| Кількість повторних спроб підвищення рівня доступу обмежена | `test_step_up_bounded_when_issuer_grants_subset` | «кількість повторних спроб обмежена, якщо видавець надає лише частину областей доступу» |
| RFC 9207 `iss` перевіряється перед обміном коду | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | «RFC 9207: неправильний або відсутній iss зупиняє процес до обміну токена» |
| Однаковий ідентифікатор трасування та правильні батьківські зв’язки до постачальника | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | «той самий ідентифікатор трасування, нові ідентифікатори спанів, tracestate збережено, конфіденційні baggage відкинуто» |
| `tracestate` збережено, конфіденційні baggage відкинуто, токен користувача не пересилається | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | «той самий ідентифікатор трасування, нові ідентифікатори спанів, tracestate збережено, конфіденційні baggage відкинуто» |
| Некоректний `traceparent` починає нове трасування | `test_malformed_traceparent_starts_new_trace_not_rejected` | «некоректний traceparent починає нове трасування замість того, щоб зірвати виклик» |
| Втрачена відповідь: новий ідентифікатор, той самий ключ, один побічний ефект, без `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | «новий ідентифікатор запиту, той самий ключ операції, одне бронювання» |
| Втрата відповіді за відсутності повторних спроб спричиняє `ResponseLost` | `test_fresh_key_retry_would_double_book` | «втрата відповіді призводить до ResponseLost, коли повторні спроби вичерпано» |
| Новий ключ двічі створює бронювання, а повторне використання ключа з новими аргументами завершується помилкою | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Не перенесено |
| Задокументований результат демонстрації збігається | `test_documented_demo_output` | Не застосовується |

## Що не охоплює ця практична робота

- Реальний провайдер ідентифікації, перенаправлення браузера, PKCE, сервер авторизації
  виявлення, реєстрацію клієнта та токени оновлення.
- Пакет SDK та експортер OpenTelemetry. У практичній роботі спани записуються в пам’ять, щоб тести
  могли їх перевіряти.
- Кешування відповідей на шлюзі. Перевіряйте в кожному результаті `cacheScope` перед тим, як
  спільний проміжний кеш збереже його.
- Розширення Tasks, обмеження частоти запитів і керування ключами для промислового середовища.

## Походження джерел

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, а також
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (відхиляє недійсний `x-mcp-header` під час реєстрації) і
  `src/mcp/client/auth/utils.py` (`union_scopes` та
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) і
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Шаблони практичної роботи відповідають `02-Security/samples/cimd-dcr-auth` у цьому
  репозиторії, не змінюючи його.
- [Потік Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Авторизація](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  і [журналу змін від 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), а також
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Повернутися до [уроків «Advanced Topics»](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->