# Сравнение на Skills, Server Cards и Events

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards и Events са официални разширения на MCP. И трите са
в **бета**: "Добре дошли са реални приложения. Промените с нарушена съвместимост се документират.“ Всяко от тях
лесно може да бъде сбъркано с нещо, което не е, и никое не дава разрешение
да се прави каквото и да било. Тази страница обяснява какво стандартизира всяко от тях, как
работи потокът му и какво не доказва.

Представете си хотел. Skill е отпечатана процедура, която рецепцията ви подава,
с печат, указващ коя рецепция ви я е дала. Server Card е табелата отпред.
Event е обаждане от рецепцията до стаята ви, когато пристигне пратка. Бихте
прочели процедурата, преди да я следвате, проверили табелата спрямо човека на
рецепцията и все пак сами решили дали да слезете за пратката.

Разширенията са изключени по подразбиране. Сървърът обявява дадено разширение в
`server/discover`, а клиентът го използва само след като се включи и види това
обявяване. Python SDK, фиксираната версия на който се използва в тази лабораторна работа, `mcp==2.3.0`, няма вградена
поддръжка за нито едно от трите: при търсене в изходния му код не се откриват `skills/list`,
`skills/get`, `events/list`, `events/poll`нито `server-card`. Затова
единствената изпълнима част на тази страница е избираемата част за Server Card, която лабораторната работа
реализира ръчно.

## Накратко

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Разширение** | `io.modelcontextprotocol/skills` | MCP Server Card, тип медия `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Етап** | Бета, целевият етап все още не е посочен | Бета, целевият етап все още не е посочен | Бета, целевият етап все още не е посочен |
| **Етикетът „Бета“ е на страницата с общ преглед на разширенията от** | 2026-10-29 (спецификацията също премина към `specification/beta/` тази дата) | 2026-10-29 | 2026-11-20 (спецификацията е добавена с етап „Бета“ на 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), финализиран. Отворен на 2026-04-23, обединен на 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), финализиран. Отворен на 2026-01-21, обединен на 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), финализиран. Отворен на 2026-10-05, обединен на 2026-11-19. |
| **Какво стандартизира** | Предоставяне на Agent Skills чрез MCP: `skills/list`, `skills/get`, незадължителен `resources/directory/read`, и запис за умение с frontmatter плюс манифест с дайджести на файловете. Файловете се четат с `resources/read`. | JSON документ, описващ идентичността и подробностите за връзката с един сървър преди свързване, откриваем чрез AI Catalog на `/.well-known/ai-catalog.json` | Абониране за събития от upstream с аргументи: `events/list`, след което се изпълнява polling чрез (`events/poll`), push (`events/stream`)или доставка чрез webhook (`events/subscribe`) с възобновяем курсор |
| **Кой го предоставя** | Свързан MCP сървър чрез MCP връзката ви | Операторът на сървъра от HTTP origin. Каталогът може да сочи към карти в други домейни. | Свързан MCP сървър, който свързва upstream система, например поща или инциденти |
| **Кога го четете** | След като `server/discover` обяви разширението — когато хостът съставя списъка си с умения или моделът или потребителят избира умение | Преди да се свържете с отдалечен HTTP сървър, например за конфигуриране на връзката | След като `server/discover` обяви разширението — когато се абонирате и при всяко пристигнало събитие |
| **Какво не доказва** | Че умението е безопасно или написано от онзи, за когото го смятате. Дайджестите доказват, че файлът съвпада със записа, но не и че някой от двата е надежден. Името на умението не удостоверява авторство или одобрение. | Нищо авторитетно. Клиентите НЕ ТРЯБВА да третират съдържанието на картата като авторитетно за решения по сигурността или контрола на достъпа. Поддръжката на разширенията може да е различна за всеки потребител. В картата няма списък с инструменти. | Че полезният товар е верен или безопасен. Полезните товари са ненадеждни, както и резултатите от инструментите. Получаването на събитие никога не упълномощава агента да действа. |
| **Не е същото като** | Уменията на доставчик, например [уменията в агентите на Microsoft Foundry (предварителен преглед)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), които създавате и версионирате в рамките на този продукт. Уменията от локалната файловата система, които хостовете НЕ ТРЯБВА да позволяват на умение, предоставено чрез MCP, да имитира. Инструмент, който се изпълнява на сървъра, вместо да дава инструкции на модела. | Регистър `server.json`, към който издателят изпраща данни в MCP Registry под удостоверено пространство от имена. `server/discover`, което е активно и за всяка връзка. Каталог за всеки потребител с инструментите, които му е позволено да извиква. | `notifications/tools/list_changed` и останалата част от семейството `list_changed` , които указват само, че даден списък се е променил, и не съдържат аргументи, полезен товар или курсор. `notifications/resources/updated`. Tasks, които проследяват операция, започната от самия клиент. |
| **Поддръжка в тази лабораторна работа `mcp==2.3.0`** | Няма | Няма. Тази лабораторна работа извлича и проверява картите със собствен код. | Няма |
| **В тази лабораторна работа** | Сравнено тук, но не се изпълнява | Избираемата част за [Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Сравнено тук, но не се изпълнява |

За сравнение на записите в регистъра, Server Card, `server/discover`и `tools/list`
едно до друго вижте
[Четири начина да научите за даден сървър](README.md#four-ways-to-learn-about-a-server).

## Откриване на Skills, обвързано с origin

Идентичността на умението е двойка, съставена от обозначението на сървъра, зададено от хоста, който го е предоставил,
и URI адреса на умението. Два сървъра могат и двата да предоставят
`skill://refunds/SKILL.md`, но това са две несвързани умения.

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

1. Сървърът декларира `resources` и `io.modelcontextprotocol/skills` в
   `server/discover`. Клиентите извикват `skills/list` и `skills/get` само след като
   видят тази декларация.
2. `skills/list` връща frontmatter за всяко умение и пълен манифест на
   файловете му с SHA-256 дайджести и размери. Когато хостът разполага само с URI адрес,
   `skills/get` връща този единствен запис. Непознат URI адрес връща `-32602`.
3. Когато хостът чете файл от списъка, той ТРЯБВА да провери размера и дайджеста и
   НЕ ТРЯБВА да използва съдържание, което не съвпада. Той ТРЯБВА също да сравни
   `SKILL.md` frontmatter със записа.
4. Хостовете ТРЯБВА да маркират съдържанието на умението с произхождащия от него сървър в момента, когато то
   попада в контекста на модела, и ТРЯБВА да идентифицират сървърите чрез обозначение, зададено от хоста,
   а не чрез `serverInfo.name`.
5. Ако хостът запазва одобрение, той ТРЯБВА да го обвърже с всеки `uri` и
   `digest` в записа. Различен набор означава, че одобрението е оттеглено, а
   хостът ТРЯБВА отново да попита, преди да зареди или изпълни.

Откриването не е разрешение. Хостовете ТРЯБВА да третират съдържанието на уменията като ненадежден вход
и НЕ ТРЯБВА да му придават по-висок авторитет от друг контекст. Изпълнението на код от страна на хоста
и полето `allowed-tools` изискват изрично одобрение за всяко умение. Спецификацията
позволява на хостовете да изискват одобрение още за самото зареждане; в тази лабораторна работа практиката е
да се прави така и да се пита отново при всяка промяна на манифеста.

Избираемата част за [Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
проверява всяка номерирана стъпка спрямо записани моментни снимки в
`SkillsElectiveTests` в
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
В тази лабораторна работа няма активен `skills/list` сървър.

## Извличане на публични Server Cards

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

1. Клиентите, които извършват откриване на ниво домейн, ТРЯБВА ДА ОПИТАТ
   `/.well-known/ai-catalog.json`.
2. Записът в Server Card съдържа `identifier`, един `type` от
   `application/mcp-server-card+json`и точно едно от `url` или `data`.
3. Клиентът ТРЯБВА ДА изпрати `Accept: application/mcp-server-card+json` когато
   получава картата. Сървърът МОЖЕ да хоства картата си на
   `<streamable-http-url>/server-card`.
4. В продукционна среда хостваните карти ТРЯБВА да използват HTTPS. HTTP е само за локална разработка,
   поради което избираемата част остава на `127.0.0.1`.
5. Клиентите ТРЯБВА ДА проверяват твърденията в картата спрямо активната връзка и
   да предпочитат стойностите от средата по време на изпълнение, когато се различават. Клиентите НЕ ТРЯБВА да третират съдържанието на картата
   като авторитетно за решения по сигурността или контрола на достъпа.

Откриването не е разрешение. Картата е публично описание, предоставено предварително. Тя
не изброява инструментите, не е специфична за потребител и поддръжката на разширенията
се договаря в `server/discover`.

## Доставка на upstream Events

Тази последователност показва доставка чрез polling. Push и webhook доставят същата
форма на събитие.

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

1. Клиентът НЕ ТРЯБВА да изпраща заявки `events/*` към сървър, който не е
   обявил разширението.
2. `events/list` описва всеки тип събитие. Клиентът се абонира с име
   и аргументи, а `null` курсорът означава „започни от сега“.
3. Всяко събитие е `{eventId, name, timestamp, data, cursor}`. Клиентът
   съхранява курсора и продължава от него.
4. `truncated: true` означава, че е възможно някои събития да са пропуснати. Клиентите ТРЯБВА ДА третират
   това като пропуск и да запазят новия курсор.
5. Полезните товари ТРЯБВА да се третират със същото внимание като резултатите от инструментите, а
   клиентите ТРЯБВА ДА ги проверяват или изолират в sandbox, преди да достигнат до модел.

Откриването не е разрешение. Получаването на събитие не упълномощава агента да
действа. Последващите извиквания на инструменти преминават през обичайното оторизиране на MCP, а в
хост като този в лабораторната работа — и през същата стъпка за одобрение на инструментите.

> [!NOTE]
> Тези три потока са в бета и са избираеми. Не са ви нужни, за да завършите
> лабораторната работа. Проверете [общия преглед на разширенията](https://modelcontextprotocol.io/extensions/overview)
> за актуалния етап, преди да надграждате върху което и да е от тях.

## Произход на източниците

Етапи и дати на етапите:

- [Общ преглед на разширенията](https://modelcontextprotocol.io/extensions/overview),
  източникът на етикета за всеки етап и описанието на бета версията. Историята му в
  `modelcontextprotocol/modelcontextprotocol` показва датите на етикетите:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29 — Skills и Server
  Cards) и `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20 — Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Преместване на спецификацията на Skills към спецификация/бета/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Добавяне на спецификацията за разширението Events в бета версия“, 2026-11-19.
- Датите на заявките за сливане на SEP са взети от GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  и [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Потоци и правила:

- Skills:
  [общ преглед](https://modelcontextprotocol.io/extensions/skills/overview) и
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (договаряне на възможностите L35-67, URI адреси на уменията L196-205, цялостност L476-512,
  съображения за сигурността L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) и
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, записи в каталога L33-43, поток на клиента L102-126,
  съгласуваност L146-179, хоствано местоположение L181-200, сигурност на транспорта
  L287-290).
- Events:
  [общ преглед](https://modelcontextprotocol.io/extensions/events/overview) и
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (въведение L11-17, резервен вариант L78, курсор за polling L281, пропуски L689,
  ненадеждни полезни товари L823-831, оторизация L837-843).
- Умения на доставчик:
  [Използване на умения с агентите на Microsoft Foundry (предварителен преглед)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  НЕ Е ПОТВЪРДЕНО дали тази функция може да използва умения, предоставени чрез MCP.
- Поддръжка в SDK: при търсене в инсталирания `mcp==2.3.0` пакет за имената на методите
  и идентификаторите на разширенията по-горе не бяха открити съвпадения.

Върнете се към [лабораторната работа](README.md) или към [приноса на общността](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->