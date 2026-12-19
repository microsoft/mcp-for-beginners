# Политика шлюза: авторизуйте запрос, который шлюз действительно пересылает

> В этом уроке рассматривается [спецификация MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Во многих развертываниях MCP перед сервером находится шлюз. Шлюз маршрутизирует
трафик, ограничивает частоту запросов и выполняет авторизацию, часто не разбирая JSON. Начиная с
2026-07-28 HTTP-клиенты копируют метод JSON-RPC, имя инструмента или ресурса
и выбранные аргументы инструмента в HTTP-заголовки, чтобы шлюзы могли выполнять эти проверки
с минимальными затратами. Эти заголовки — утверждения клиента, а не факты. В этой лабораторной работе
вы создадите шлюз, который проверяет соответствие заголовков телу запроса, проверяет подлинность
токена, а затем выполняет авторизацию на основе токена и пересылаемого им тела запроса, а не
только заголовка.

Представьте стойку регистрации в офисном здании. На вашем пропуске написано: «3-й этаж,
встреча с Сэмом». Охранник проверяет, что данные на пропуске совпадают с записью о встрече
в журнале посетителей, проверяет ваше удостоверение личности и принимает решение на основе записи и удостоверения.
Если данные на пропуске не совпадают с записью, вас отправят обратно на стойку регистрации,
а один лишь пропуск никогда не откроет дверь.

## Цели обучения

- Проверять `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, а также `Mcp-Param-*`
  в теле JSON-RPC и отклонять несоответствия с HTTP 400 и `-32020`.
- Добавлять аннотацию к несекретному аргументу инструмента с помощью `x-mcp-header`, а также распознавать
  аннотации, запрещённые спецификацией.
- Отделять аутентификацию (подпись, издателя, аудиторию, срок действия) от
  авторизации (областей действия)и доказывать, что спроецированные заголовки никогда не предоставляют доступ.
- Возвращать `403 insufficient_scope` вызов для повышения привилегий, а затем выполнять ограниченный процесс повышения уровня доступа, который
  запрашивает объединение областей действия и обрабатывает отказ пользователя.
- Передавать `traceparent`, `tracestate`и `baggage` через переход MCP к
  внешнему поставщику и удалять конфиденциальные данные по пути.
- Повторять запись, ответ на которую был потерян, с новым идентификатором запроса и тем же
  ключом операции, чтобы запись выполнялась один раз.

## Необходимые условия

Пройдите урок [Приветствие MCP с защитой OAuth](../mcp-oauth2-demo/README.md),
[Маршрутизация запросов инструментов MCP](../mcp-routing/README.md), а также
[Запросы без состояния и явные дескрипторы](../../03-GettingStarted/17-stateless-core/README.md).
В примере [авторизации CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
рассматриваются проверки заголовков и RFC 9207, на которых основана эта лабораторная работа.

| Язык | Среда выполнения | Зафиксированная версия SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` и `@modelcontextprotocol/client` 2.4.0 | [Решение на TypeScript](solution/typescript/README.md) |

Вам не нужны облачная подписка, настоящий поставщик удостоверений или рабочие
учётные данные. Всё запускается на `127.0.0.1` с локальным издателем, чей ключ подписи намеренно общедоступен, поэтому никогда не используйте его повторно. Политика Azure API Management
в конце урока — дополнительное задание, которое не проверялось.
в конце урока — дополнительное задание, которое не проверялось.

## Путь запроса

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

В каждом решении есть четыре одинаковые части:

| Часть | Python | TypeScript | Назначение |
| --- | --- | --- | --- |
| Шлюз | `gateway.py` | `src/gateway.ts` | Проверяет данные, аутентифицирует и авторизует, записывает трассировку и пересылает именно те байты, которые проверил. |
| Сервер MCP | `server.py` | `src/server.ts` | Предоставляет `get_forecast(region)` и `book_slot(operation_key, region, slot)`, повторно проверяет области действия и обращается к поставщику. |
| Клиент-хост | `client.py` | `src/client.ts` | Формирует соответствующие заголовки, повышает уровень доступа, передаёт контекст трассировки и безопасно повторяет запросы при потере ответов. |
| Издатель лабораторной работы | `tokens.py` | `src/tokens.ts` | Создаёт и проверяет токены HS256, а также выполняет имитацию согласия и обмена кодом. |

## Запуск лабораторной работы

В каталоге [`solution/python`](solution/python/README.md), установите зафиксированную версию SDK и
запустите клиент-хост. Он запускает поставщика, сервер MCP и шлюз
на свободных локальных портах.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Ожидаемый результат:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Результат | Что он показывает |
| --- | --- |
| `tools/list` | Ни один инструмент не исключён, поэтому обе `x-mcp-header` аннотации допустимы. |
| `same_trace` | Трассировка сервера использует тот же идентификатор трассировки, что и трассировка хоста. |
| `provider hop` | Хост отправил `tenant=contoso,user.email=alice@example.com`. Только разрешённый списоком `tenant` элемент дошёл до поставщика. |
| `step-up consent` | У токена была область действия `forecast:read`. Вызов `book_slot` запросил `slots:book`, а клиент запросил их объединение. |
| `book_slot` | Шлюз отбросил первый ответ после подтверждения бронирования. При повторной попытке использовались новый идентификатор запроса и тот же ключ операции, поэтому хранилище воспроизвело результат бронирования, а не создало второе. |

В решении на TypeScript есть только тесты. В каталоге
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Сверка заголовков маршрутизации с телом запроса

Клиент Streamable HTTP отправляет эти заголовки при каждом POST-запросе. Шлюз может
читать их, не разбирая JSON, поэтому сначала он должен убедиться, что они верны.

| Заголовок | Источник в теле запроса | Когда требуется |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Каждый запрос |
| `Mcp-Method` | `method` | Каждый запрос |
| `Mcp-Name` | `params.name` | `tools/call` и `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Метод, который ничего не указывает, например `tools/list` или `server/discover`, не имеет
`Mcp-Name`, и шлюз принимает его:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Начните с корректного запроса и измените одну деталь: шлюз отклонит его
до пересылки. Это те же негативные сценарии, которые
[пример безопасности версии 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
отправляет на сервер:

| Изменение корректного запроса | Результат | Тест Python |
| --- | --- | --- |
| Удалить `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Отправить `Mcp-Method: tools/list` с `tools/call` телом запроса | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Отправить `tools/call` без `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Отправить `resources/read` с `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Удалить `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Отправить `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` с `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Корректный запрос `tools/list` выше, без `Mcp-Name`, принимается
`test_tools_list_without_mcp_name_passes`.

Для `resources/read`, `Mcp-Name` передаёт URI, например
`Mcp-Name: forecast://regions`. Значение, которое нельзя передать в виде обычного ASCII, использует
маркер `=?base64?...?=` , и шлюз декодирует его перед сравнением.

Шлюз выполняет проверки в фиксированном порядке, и при любой ошибке обработка запроса
останавливается до пересылки чего-либо:

1. Отклонить запрос браузера `Origin` (403), тело не в формате JSON (415), либо тело размером более
   64 КБ (413).
2. Проверить подлинность токена Bearer (401).
3. Разобрать один запрос JSON-RPC (`-32700` или `-32600`).
4. Отклонить повторяющийся заголовок маршрутизации, отсутствие `MCP-Protocol-Version`
   (`-32020`), либо версию, которую шлюз не поддерживает (`-32022`).
5. Проверить `Mcp-Method` и `Mcp-Name` по телу запроса (`-32020`).
6. Найти инструмент или метод в политике шлюза. Всё, что не перечислено, будет
   403 `access_denied`.
7. Проверить каждый `Mcp-Param-*` заголовок по аргументам инструмента (`-32020`).
8. Проверить области действия (403 `insufficient_scope`).
9. Записать трассировку шлюза и переслать проверенные байты.

Если заголовок не совпадает с телом запроса, возвращается HTTP 400 и ошибка JSON-RPC,
например:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Передача несекретного аргумента с помощью `Mcp-Param-Region`

Сервер может попросить клиентов скопировать аргумент инструмента в `Mcp-Param-{Name}`
заголовок. Регион для прогноза погоды не является секретом, поэтому сервер Python добавляет к нему аннотацию:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` затем возвращает эту схему свойства, а клиент отправляет
`Mcp-Param-Region: north` при каждом вызове:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Спецификация считает аннотацию недопустимой, если её значение пустое, не является
токеном RFC 9110 или дублирует другую аннотацию без учёта регистра. Она также
недопустима для `number`, `object`либо `array` параметра или свойства,
доступного через `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
либо `$ref`. Клиенты должны исключить инструмент с недопустимой аннотацией из
списка инструментов. SDK Python идёт дальше и отказывается регистрировать такой инструмент.

> [!IMPORTANT]
> Прокси-серверы, балансировщики нагрузки и журналы могут видеть значения заголовков. Никогда не добавляйте аннотации к
> паролю, ключу API, токену или персональным данным. Спецификация говорит, что серверы
> **НЕ ДОЛЖНЫ** этого делать.

Шлюз также пересылает `Mcp-Param-*` заголовок, который ему неизвестен, как того требует
спецификация, но этот заголовок никогда не влияет на решение, принимаемое согласно политике.

## Сначала аутентификация, затем авторизация по телу запроса

Шлюз выполняет две отдельные проверки, и для каждой ошибки предусмотрен отдельный
тест.

**Аутентификация** отвечает на вопрос «Кто обращается?». Шлюз проверяет
подпись, `iss`, `aud`и `exp`. Токен от другого издателя не пройдёт проверку, даже
если в нём указаны все области действия; токен, выпущенный для другого ресурса, тоже не пройдёт проверку,
поскольку аудиторией должен быть URL этого шлюза. В обоих случаях возвращается 401 `invalid_token`.
Запрос без токена получает ответ 401 без кода ошибки, а также `scope` и
`resource_metadata` , чтобы клиент знал, с чего начать:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Авторизация** отвечает на вопрос «Разрешено ли этому клиенту выполнить запрошенное в теле действие?». Шлюз
читает имя инструмента из тела запроса (после проверки соответствия ему заголовков) и
находит требуемую область действия. `slots:admin` включает в себя `slots:book`, поскольку
серверы должны учитывать иерархии областей действия. Если область действия отсутствует, отправляется один
вызов, в котором перечислены все области действия, необходимые для операции:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Спроецированные заголовки никогда не дают права на выполнение операции. Запрос, в заголовках которого указано
`get_forecast` , а в теле вызывается `book_slot` , отклоняется при проверке заголовков до выполнения
каких-либо проверок областей действия. Личность клиента определяется только по `sub`
утверждению токена. Шлюз игнорирует `clientInfo` и пересылает только разрешённый список
заголовков, поэтому такой заголовок, как `X-User: admin` , никогда не попадает на сервер.

Сервер MCP повторно проверяет тот же токен и области действия, поэтому запрос,
обходящий шлюз, всё равно не сможет выполнить больше, чем разрешает токен. Когда
сервер обращается к поставщику, он использует собственные учётные данные, а не токен пользователя.

## Повышение уровня доступа при отсутствии области действия

Получив `403 insufficient_scope`, хост выполняет следующие действия:

1. Читает `scope` из вызова.
2. Запрашивает объединение областей действия, запрошенных ранее, и областей действия из вызова.
   В Python это выполняет `union_scopes()` из `mcp.client.auth.utils` .
3. Запускает процедуру согласия. Издатель лабораторной работы вызывает функцию обратного вызова для согласия, которую тест может настроить так, чтобы она одобрила запрос, отклонила его или предоставила только некоторые области действия.
   Запускает процедуру согласия. Издатель лабораторной работы вызывает функцию обратного вызова для согласия, которую тест может настроить так, чтобы она одобрила запрос, отклонила его или предоставила только некоторые области действия.
4. Проверяет `iss` в ответе авторизации на соответствие зарегистрированному издателю
   прежде чем обменять код (RFC 9207).
5. Повторяет исходный запрос один раз с новым токеном и новым идентификатором запроса.

Клиент допускает одно повышение уровня авторизации для каждого сервера и операции. Если пользователь
отказывается, клиент выдаёт ошибку `StepUpDeclined`, сохраняет существующий токен и
больше не запрашивает подтверждение для этой операции. Вызовы, уже разрешённые старым токеном,
продолжают работать. Если издатель предоставляет лишь часть запрошенных областей доступа, повторный запрос
снова завершается ошибкой, и клиент останавливается, не зацикливаясь.

> [!NOTE]
> Тестовый издатель не поддерживает перенаправление браузера, PKCE, обнаружение или регистрацию
> клиента. Он демонстрирует только логику согласия, объединения областей доступа, `iss`и повтора. Используйте
> пример авторизации [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> или настоящего поставщика идентификационных данных для полного потока с кодом авторизации.

## Передача трассировки через переход MCP

Хост помещает контекст трассировки W3C в запрос `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Каждый переход создаёт дочерний спан с тем же идентификатором трассировки и новым идентификатором спана:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Спаны шлюза и сервера являются соседними, поскольку шлюз пересылает
тело без изменений, поэтому `_meta.traceparent` по-прежнему указывает на спан хоста. Чтобы сделать
шлюз родительским спаном сервера, ему пришлось бы изменить только что
проверенное тело.

При переходе к поставщику сервер передаёт трассировку в стандартных HTTP-заголовках. Он
пересылает `tracestate` только если значение `traceparent` разобрано, и оставляет только
ключи baggage из списка разрешённых. Он удаляет разделённые точкой с запятой свойства элементов
поскольку список разрешённых ключей не разрешает эти свойства. Это удаляет
`user.email` как отдельный элемент и как свойство у `tenant`. Некорректный
`traceparent` не приводит к сбою вызова. Сервер начинает новую трассировку и удаляет
`tracestate`, как того требует W3C Trace Context.

## Повтор запроса после потери ответа без повторного побочного эффекта

2026-07-28 неисправный поток ответа теряет выполняющийся запрос. У клиента нет
повторного воспроизведения `Last-Event-ID` . Клиент должен отправить запрос ещё раз с новым
идентификатором запроса, поэтому приложение должно обеспечивать безопасность повтора.

Тестовый шлюз пересылает вызов `book_slot` , позволяет завершить бронирование и
затем возвращает пустой поток событий. Клиент не получает ответа и выдаёт ошибку
`ResponseLost`. Затем он отправляет те же аргументы, в том числе тот же
`operation_key`, но с новым идентификатором JSON-RPC. Хранилище бронирований использует в качестве ключа вызывающего абонента
и ключ операции, поэтому возвращает первое бронирование с `replayed: true`
вместо создания бронирования повторно. Соответствующий тест показывает, что с новым ключом бронирование создаётся
дважды, а другой тест — что повторное использование ключа с другими аргументами приводит к ошибке.

> [!TIP]
> Создавайте ключ операции один раз для каждого намерения пользователя до первой
> попытки и используйте его при каждом повторе этого намерения.

## Нормативные требования и практика лабораторной работы

| Правило | Уровень | Источник | Подтверждение в лабораторной работе |
| --- | --- | --- | --- |
| Отправлять `Mcp-Method` в каждом запросе и `Mcp-Name` в `tools/call`, `resources/read`и `prompts/get` | ОБЯЗАТЕЛЬНО | [Стандартные заголовки запросов](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Тесты маршрутизации |
| Отклонять отсутствующий или несовпадающий заголовок маршрутизации с кодом 400 и `-32020` | ОБЯЗАНЫ | [Проверка на сервере](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Тесты маршрутизации |
| Промежуточный узел, полагающийся на дублируемые заголовки, отклоняет отсутствующую или устаревшую версию | СЛЕДУЕТ | [Проверка на сервере](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Тесты версии |
| Серверы могут аннотировать параметры; клиенты дублируют аннотации и отбрасывают инструменты с некорректными аннотациями | МОГУТ / ОБЯЗАНЫ | [Пользовательские заголовки из параметров инструмента](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` тесты |
| Не аннотировать параметры, содержащие конфиденциальные данные | НЕ СЛЕДУЕТ | [Инструменты: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` — единственное значение с аннотацией |
| Проверять значения заголовков по телу; пересылать нераспознанные `Mcp-Param-*` заголовки | ОБЯЗАНЫ | [Поведение сервера с пользовательскими заголовками](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` тесты |
| Проверять заголовок `Origin` и отклонять некорректное значение с кодом 403 | ОБЯЗАНЫ | [Безопасность и конечная точка](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Тест Origin |
| Проверять аудиторию токена; возвращать 401 для недействительного или просроченного токена | ОБЯЗАНЫ | [Обработка токенов](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Тесты аутентификации |
| Не передавать токен клиента вышестоящему API | НЕ ДОЛЖНЫ | [Соображения безопасности](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Тест учётных данных поставщика |
| Возвращать 403 с `insufficient_scope`, `scope`и `resource_metadata`с перечислением всех необходимых областей доступа в одном запросе на авторизацию | СЛЕДУЕТ | [Ошибки выполнения из-за недостаточных областей доступа](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Тесты областей доступа |
| Учитывать иерархии областей доступа | ОБЯЗАНЫ | [Поток повышения уровня авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` тест |
| Запрашивать объединение областей доступа, ограничивать число повторов и отслеживать попытки | СЛЕДУЕТ | [Поток повышения уровня авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Тесты повышения уровня авторизации |
| Проверять присутствующий `iss` до обмена кода | ОБЯЗАНЫ | [Проверка ответа авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Тесты RFC 9207 |
| Если присутствует, `traceparent`, `tracestate`и `baggage` соответствовать форматам W3C | ОБЯЗАНЫ | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Тесты трассировки |
| Повторно отправлять запрос из оборванного потока с новым идентификатором запроса | ОБЯЗАНЫ | [Пункт 9 журнала изменений](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Тесты потерянных ответов |
| Запрещать неизвестные инструменты, разрешать пересылаемые заголовки только по списку, фильтровать baggage, использовать ключ операции | Практика | Эта лабораторная работа | Все группы тестов |

## Сопоставление проверок с Azure API Management (необязательно)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) показывает те же проверки в виде политики Azure API
Management, следуя рекомендациям
[Настройка границы APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Она использует `validate-jwt` для аутентификации, разбирает тело с помощью
`preserveContent: true`, сравнивает `Mcp-Method`, `Mcp-Name`и
`Mcp-Param-Region` с телом, проверяет области доступа в проверенном токене и
пересылает запрос с помощью `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` — необязательный вариант, который не тестировался. Он не развёртывался и не запускался. Проверьте
> его в непроизводственном экземпляре API Management, прежде чем полагаться на него. Тесты
> на Python и TypeScript служат эталоном поведения.

## Различия SDK, которые стоит учитывать

- **Некорректные аннотации:** Python выдаёт ошибку `InvalidSignature` при регистрации
  инструмента. TypeScript 2.4.0 записывает предупреждение и всё равно регистрирует его, поэтому
  тест TypeScript проверяет собственный сканер аннотаций шлюза.
- **Проверки маршрутизации:** Метод `classify_inbound_request()` в Python проверяет `Mcp-Name`.
  SDK TypeScript выполняет внутренние проверки наличия и имени, поэтому
  `src/gateway.ts` выполняет их самостоятельно.
- **Запрос авторизации при отсутствии токена:** Оба тестовых шлюза не передают код ошибки, если
  токен отсутствует, как рекомендуется в разделе 3.1 RFC 6750. Собственный
  механизм `requireBearerAuth` SDK TypeScript добавляет `invalid_token`.
- **Топология:** Python запускает шлюз, сервер и поставщика как три
  прослушивающих сокета loopback. TypeScript запускает на loopback только шлюз и вызывает
  сервер и поставщика в том же процессе.

## Проверка поведения

В Python 44 теста в `test_gateway.py`, а в TypeScript — 27 тестов в
`test/gateway.test.ts`. Они работают автономно и используют временные порты loopback.

| Критерий | Тест Python | Тест TypeScript |
| --- | --- | --- |
| Корректный запрос без `Mcp-Name` проходит | `test_tools_list_without_mcp_name_passes` | «tools/list без Mcp-Name проходит» |
| `Mcp-Name` — это URI на `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Не перенесено |
| Отсутствующий или несовпадающий `Mcp-Method` возвращает 400, а `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | «отсутствующий Mcp-Method отклоняется с кодом 400 и -32020», «Mcp-Method, не совпадающий с телом, отклоняется» |
| Отсутствующий или несовпадающий `Mcp-Name` отклоняется и не пересылается | `test_missing_mcp_name_on_tools_call_rejected` | «Mcp-Name, не совпадающий с телом, отклоняется и не пересылается», «вызов tools/без Mcp-Name отклоняется и не пересылается» |
| Проверяется версия протокола | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | «отсутствующая версия протокола приводит к -32020, а устаревшая — к -32022» |
| Повторяющиеся заголовки, `Origin`и GET отклоняются | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | «повторяющийся заголовок маршрутизации отклоняется» |
| Корректная аннотация `Mcp-Param-Region` дублируется и проверяется | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | «схема из списка содержит x-mcp-header, а клиент SDK дублирует его» |
| Некорректная аннотация отклоняется | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | «корректные и некорректные аннотации x-mcp-header» |
| Заголовок/не совпадает с телом или отсутствует `Mcp-Param` — запрос отклоняется | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | «заголовок Region, не совпадающий с телом, отклоняется и не пересылается», «отсутствующий заголовок Region отклоняется» |
| Нераспознанный `Mcp-Param` заголовок пересылается и не предоставляет никаких прав | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Не перенесено |
| Аутентификация: отсутствующий токен, издатель, аудитория, срок действия, подпись | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | «при отсутствии токена возвращается 401 с метаданными ресурса и без кода ошибки», «токен от другого издателя приводит к 401 даже при наличии всех областей доступа», «токен для другого ресурса приводит к 401», «просроченный токен приводит к 401» |
| Авторизация: области доступа, проверяемые отдельно от издателя | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | «отсутствующая область доступа приводит к 403 insufficient_scope с указанием области доступа, которую следует запросить» |
| Проецируемые заголовки и `clientInfo` не предоставляют права | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | «проецируемые заголовки не предоставляют права: заголовки указывают разрешённый инструмент, а тело — другой», «идентичность определяется токеном, а не clientInfo или заголовком» |
| Сервер повторно проверяет области доступа | `test_server_rechecks_scope_when_gateway_bypassed` | «сервер повторно проверяет области доступа, если шлюз обходят» |
| Повышение уровня авторизации: запрос, согласие, объединение, один повтор | `test_step_up_challenge_consent_union_and_single_retry` | «запрос, согласие, объединение областей доступа и один повтор» |
| Отказ при повышении уровня авторизации сохраняет доступ и не приводит к зацикливанию | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | «отказ сохраняет существующий доступ и не приводит к зацикливанию» |
| Число повторов при повышении уровня авторизации ограничено | `test_step_up_bounded_when_issuer_grants_subset` | «число повторов ограничено, если издатель предоставляет только часть запрошенных областей» |
| RFC 9207 `iss` проверяется до обмена кода | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | «RFC 9207: неверный или отсутствующий iss останавливает процесс до обмена токена» |
| Одинаковый идентификатор трассировки и корректные родительские связи до поставщика | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | «одинаковый идентификатор трассировки, новые идентификаторы спанов, tracestate сохраняется, конфиденциальные данные baggage удаляются» |
| `tracestate` сохраняется, конфиденциальные данные baggage удаляются, пользовательский токен не пересылается | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | «одинаковый идентификатор трассировки, новые идентификаторы спанов, tracestate сохраняется, конфиденциальные данные baggage удаляются» |
| Некорректный `traceparent` начинает новую трассировку | `test_malformed_traceparent_starts_new_trace_not_rejected` | «некорректный traceparent начинает новую трассировку, а не приводит к сбою вызова» |
| Потерянный ответ: новый идентификатор, тот же ключ, один побочный эффект, без `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | «новый идентификатор запроса, тот же ключ операции, одно бронирование» |
| Потерянный ответ, когда попыток повтора не осталось, приводит к `ResponseLost` | `test_fresh_key_retry_would_double_book` | «потерянный ответ приводит к ResponseLost, когда попытки повтора исчерпаны» |
| Новый ключ выполняет бронирование дважды, а повторное использование ключа с новыми аргументами завершается ошибкой | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Не перенесено |
| Задокументированный вывод демонстрации совпадает | `test_documented_demo_output` | Не применимо |

## Что не входит в эту лабораторную работу

- Реальный поставщик удостоверений, перенаправления в браузере, PKCE, сервер авторизации
  обнаружение конфигурации, регистрация клиента и токены обновления.
- SDK и экспортер OpenTelemetry. Лабораторная работа сохраняет спаны в памяти, чтобы тесты
  могли проверять их.
- Кэширование ответов на шлюзе. Проверяйте `cacheScope` у каждого результата, прежде чем
  общий промежуточный кэш сохранит его.
- Расширение Tasks, ограничение частоты запросов и управление ключами в промышленной среде.

## Происхождение источников

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, и
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (отклоняет недопустимый `x-mcp-header` при регистрации) и
  `src/mcp/client/auth/utils.py` (`union_scopes` и
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) и
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Шаблоны лабораторной работы соответствуют `02-Security/samples/cimd-dcr-auth` в этом
  репозитории, не изменяя его.
- [Потоковый HTTP-транспорт](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Авторизация](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  и [журнал изменений от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Контекст трассировки W3C](https://www.w3.org/TR/trace-context/),
  [Багаж W3C](https://www.w3.org/TR/baggage/), и
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Вернуться к [урокам по углублённым темам](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->