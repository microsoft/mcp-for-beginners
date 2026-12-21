# Сравнение Skills, карточек серверов и событий

> В этом уроке рассматривается [спецификация MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, карточки серверов и события — официальные расширения MCP. Все три находятся
в **бета-версии**: "Использование в реальных условиях приветствуется. Изменения, нарушающие совместимость, документируются.» Каждое
из них легко принять за нечто другое, и ни одно не даёт разрешения
что-либо делать. На этой странице рассказывается, что стандартизирует каждое расширение, как работает его поток
и чего оно не подтверждает.

Представьте себе отель. Skill — это распечатанная инструкция, которую вам вручает
администратор и на которой стоит печать стойки. Карточка сервера — это вывеска снаружи.
Событие — это звонок администратора в ваш номер, когда прибывает посылка. Вы бы
прочитали инструкцию, прежде чем ей следовать, сверили вывеску с человеком за
стойкой и всё равно сами решили бы, стоит ли спускаться за посылкой.

По умолчанию расширения отключены. Сервер объявляет о расширении в
`server/discover`, а клиент использует его, только если явно включает его и видит это
В SDK Python, закреплённом в этой лабораторной работе, `mcp==2.3.0`, встроенная
поддержка ни одного из трёх расширений отсутствует: поиск по исходному коду не находит ни `skills/list`,
`skills/get`, `events/list`, `events/poll`ни `server-card`. Поэтому
единственная запускаемая часть этой страницы — необязательное упражнение с карточками серверов, которое лабораторная работа
реализует вручную.

## Краткий обзор

| | Skills | Карточки серверов | События |
| --- | --- | --- | --- |
| **Расширение** | `io.modelcontextprotocol/skills` | карточка сервера MCP, тип медиа `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Стадия** | Бета-версия, целевой этап пока не указан | Бета-версия, целевой этап пока не указан | Бета-версия, целевой этап пока не указан |
| **Метка «Бета-версия» на странице обзора расширений начиная с** | 2026-10-29 (спецификации также перешла `specification/beta/` в этот день) | 2026-10-29 | 2026-11-20 (спецификация была добавлена в бета-версию 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), финальный. Открыт 2026-04-23, объединён 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), финальный. Открыт 2026-01-21, объединён 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), финальный. Открыт 2026-10-05, объединён 2026-11-19. |
| **Что стандартизирует** | Передачу Agent Skills через MCP: `skills/list`, `skills/get`, необязательное `resources/directory/read`, а также запись skill с frontmatter и манифестом хешей файлов. Файлы считываются с помощью `resources/read`. | Документ JSON, описывающий идентификатор и сведения о подключении одного сервера до подключения; находится через каталог ИИ по адресу `/.well-known/ai-catalog.json` | Подписку на события вышестоящей системы с аргументами: `events/list`, затем опрос (`events/poll`), push (`events/stream`)или доставка через webhook (`events/subscribe`) с возобновляемым курсором |
| **Кто предоставляет** | Подключённый сервер MCP через соединение MCP | Оператор сервера по HTTP-источнику. Каталог может указывать на карточки в других доменах. | Подключённый сервер MCP, который связывает MCP с вышестоящей системой, например почтой или системой обработки инцидентов |
| **Когда вы её читаете** | После того, как `server/discover` сервер объявит о расширении: когда хост формирует список skills или модель либо пользователь выбирает skill | До подключения к удалённому HTTP-серверу, например для настройки подключения | После того, как `server/discover` сервер объявит о расширении: при подписке и при каждом поступлении события |
| **Чего это не подтверждает** | Что skill безопасен или создан тем, за кого себя выдаёт автор. Хеши подтверждают соответствие файла записи, но не надёжность файла или записи. Имя skill не подтверждает авторство или одобрение. | Ничего авторитетного. Клиенты НЕ ДОЛЖНЫ считать содержимое карточки авторитетным источником для решений о безопасности или управлении доступом. Поддержка расширения может различаться для разных пользователей. Карточка не содержит списка инструментов. | Что полезная нагрузка достоверна или безопасна. Полезные нагрузки недоверенные, как и результаты инструментов. Получение события никогда не разрешает агенту действовать. |
| **Не то же самое, что** | Skills поставщика, например [skills в агентах Microsoft Foundry (предварительная версия)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), которые вы создаёте и версионируете в этом продукте. Skills в локальной файловой системе, которые хосты НЕ ДОЛЖНЫ позволять имитировать skill, предоставляемому через MCP. Инструмент, который выполняется на сервере, а не инструктирует модель. | Реестр `server.json`, в который издатель отправляет данные в MCP Registry под аутентифицированным пространством имён. `server/discover`, который обновляется в реальном времени и для каждого подключения. Персональный каталог инструментов, которые вам разрешено вызывать. | `notifications/tools/list_changed` и остальные элементы `list_changed` семейства, сообщающие лишь об изменении списка и не содержащие аргументов, полезной нагрузки или курсора. `notifications/resources/updated`. Задачи, отслеживающие операцию, запущенную самим клиентом. |
| **Поддержка в `mcp==2.3.0`** | Нет | Нет. В этой лабораторной работе карточки загружаются и проверяются собственным кодом. | Нет |
| **В этой лабораторной работе** | Сравнивается, но не запускается | Необязательное упражнение с [бета-версией](README.md#elective-check-a-server-card-against-serverdiscover) | Сравнивается, но не запускается |

Сопоставление записи реестра, карточки сервера, `server/discover`и `tools/list`
в одном месте см. в разделе
[Четыре способа узнать о сервере](README.md#four-ways-to-learn-about-a-server).

## Обнаружение Skills с привязкой к источнику

Идентификатор skill — это пара, состоящая из метки сервера, присвоенной хостом, который его предоставил,
и URI skill. Два сервера могут предоставлять оба
`skill://refunds/SKILL.md`, и это будут два не связанных друг с другом skills.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Сервер объявляет `resources` и `io.modelcontextprotocol/skills` в
   `server/discover`. Клиенты вызывают `skills/list` и `skills/get` только после того, как
   увидят это объявление.
2. `skills/list` возвращает frontmatter каждого skill и полный манифест
   его файлов с хешами SHA-256 и размерами. Если хост располагает только URI,
   `skills/get` возвращает эту единственную запись. Для неизвестного URI возвращается `-32602`.
3. Когда хост считывает файл из списка, он ДОЛЖЕН проверить его размер и хеш, а
   НЕ ДОЛЖЕН использовать содержимое, которое им не соответствует. Он также ДОЛЖЕН сравнить
   `SKILL.md` frontmatter с записью.
4. Хосты ДОЛЖНЫ помечать содержимое skill сведениями о сервере-источнике в момент, когда оно
   попадает в контекст модели, и ДОЛЖНЫ идентифицировать серверы по назначенной хостом метке,
   а не по `serverInfo.name`.
5. Если хост сохраняет одобрение, он ДОЛЖЕН привязать его ко всем `uri` и
   `digest` в записи. Если они изменились, одобрение отзывается, и
   хост ДОЛЖЕН снова запросить разрешение перед загрузкой или выполнением.

Обнаружение не означает разрешения. Хосты ДОЛЖНЫ считать содержимое skill недоверенным вводом
и НЕ ДОЛЖНЫ придавать ему больший авторитет, чем другому контексту. Выполнение кода
на стороне хоста и поле `allowed-tools` требуют явного одобрения для каждого skill. Спецификация
разрешает хостам блокировать саму загрузку до получения одобрения; в этой лабораторной работе принято
так и делать, а также запрашивать одобрение повторно при любом изменении манифеста.

Упражнение [со Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
проверяет каждый пронумерованный шаг по записанным снимкам в
`SkillsElectiveTests` в
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
В этой лабораторной работе нет работающего `skills/list` сервера.

## Получение общедоступной карточки сервера

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Клиентам, выполняющим обнаружение на уровне домена, СЛЕДУЕТ попробовать
   `/.well-known/ai-catalog.json`.
2. Запись карточки сервера содержит `identifier`, поле `type` со значением
   `application/mcp-server-card+json`и ровно одно из полей `url` или `data`.
3. Клиенту СЛЕДУЕТ отправлять `Accept: application/mcp-server-card+json` при
   получении карточки. Сервер МОЖЕТ разместить карточку по адресу
   `<streamable-http-url>/server-card`.
4. В рабочей среде размещённые карточки ДОЛЖНЫ использовать HTTPS. HTTP предназначен только для локальной разработки,
   поэтому упражнение ограничено `127.0.0.1`.
5. Клиентам СЛЕДУЕТ сверять утверждения карточки с активным подключением и
   при расхождениях отдавать предпочтение текущим значениям. Клиенты НЕ ДОЛЖНЫ считать содержимое карточки
   авторитетным источником для решений о безопасности или управлении доступом.

Обнаружение не означает разрешения. Карточка — это общедоступное описание, предоставляемое заранее. Она
не перечисляет инструменты, не привязана к пользователю, а поддержка расширения
согласовывается в `server/discover`.

## Доставка событий вышестоящей системы

В этой последовательности показана доставка с опросом. Push и webhook передают события в той же
форме.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Клиент НЕ ДОЛЖЕН отправлять запросы `events/*` на сервер, который не
   объявил о расширении.
2. `events/list` описывает каждый тип события. Клиент подписывается, указывая имя
   и аргументы, а курсор `null` означает «начать с этого момента».
3. Каждое событие имеет формат `{eventId, name, timestamp, data, cursor}`. Клиент
   сохраняет курсор и возобновляет получение с его позиции.
4. `truncated: true` означает, что события могли быть пропущены. Клиентам СЛЕДУЕТ считать
   это пропуском и сохранить новый курсор.
5. К полезным нагрузкам ДОЛЖНО относиться с той же осторожностью, что и к результатам инструментов;
   клиентам СЛЕДУЕТ очищать их или изолировать в песочнице до передачи модели.

Обнаружение не означает разрешения. Получение события не разрешает агенту
действовать. Последующие вызовы инструментов проходят обычную авторизацию MCP, а в
хосте вроде используемого в этой лабораторной работе — через ту же процедуру одобрения вызовов инструментов.

> [!NOTE]
> Все три потока относятся к бета-версии и являются необязательными. Они не нужны, чтобы завершить
> лабораторную работу. Проверьте [обзор расширений](https://modelcontextprotocol.io/extensions/overview)
> и актуальную стадию, прежде чем строить что-либо на их основе.

## Источники и происхождение

Стадии и даты перехода на них:

- [Обзор расширений](https://modelcontextprotocol.io/extensions/overview),
  — источник сведений о каждой стадии и описания бета-версии. В истории страницы
  `modelcontextprotocol/modelcontextprotocol` указаны даты присвоения меток:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29 — Skills и карточки
  серверов) и `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20 — события).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  «Перевод спецификации Skills в/бета-версию/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  «Добавление спецификации расширения Events в бета-версию», 2026-11-19.
- Даты запросов на включение SEP взяты с GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  и [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Потоки и правила:

- Skills:
  [обзор](https://modelcontextprotocol.io/extensions/skills/overview) и
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (согласование возможностей L35-67, URI skills L196-205, целостность L476-512,
  соображения безопасности L921-958).
- Карточки серверов:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) и
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI well-known L20-31, записи каталога L33-43, поток клиента L102-126,
  согласованность L146-179, размещение L181-200, безопасность транспорта
  L287-290).
- События:
  [обзор](https://modelcontextprotocol.io/extensions/events/overview) и
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (введение L11-17, резервный вариант L78, курсор опроса L281, пропуски L689,
  недоверенные полезные нагрузки L823-831, авторизация L837-843).
- Skills поставщика:
  [Использование skills с агентами Microsoft Foundry (предварительная версия)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Возможность использовать эту функцию с skills, предоставляемыми через MCP, НЕ ПРОВЕРЕНА.
- Поддержка SDK: поиск в установленном `mcp==2.3.0` пакете по именам методов
  и указанным выше идентификаторам расширений не дал результатов.

Вернуться к [лабораторной работе](README.md) или к разделу [Вклад сообщества](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->