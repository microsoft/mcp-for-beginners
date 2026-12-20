# Сравнение на Skills, Server Cards и Events

> Този урок е насочен към [спецификацията на MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards и Events са официални разширения на MCP. И трите са
в **Beta**: "Добре дошли са реалните употреби. Промените, които нарушават съвместимостта, са документирани.
Всяко от тях лесно може да бъде сбъркано с нещо, което не е, и никое от тях не е разрешение
да се прави каквото и да било. Тази страница обяснява какво стандартизира всяко от тях, как работи потокът му
и какво то не доказва.

Представете си хотел. Skill е отпечатана процедура, която рецепцията ви подава,
подпечатана от рецепцията, която ви я е дала. Server Card е табелата отвън.
Event е обаждане от рецепцията до стаята ви, когато пристигне пратка. Бихте
прочели процедурата, преди да я следвате, проверили табелата спрямо човека на
рецепцията и все пак сами решили дали да слезете за пратката.

Разширенията са деактивирани по подразбиране. Сървърът обявява разширение в
`server/discover`, а клиентът го използва само след като се съгласи да го използва и види това
Python SDK, към който тази лабораторна работа фиксира версията, `mcp==2.3.0`, няма вградена
поддръжка за нито едно от трите: търсене в изходния му код не открива `skills/list`,
`skills/get`, `events/list`, `events/poll`или `server-card`. Ето защо
единствената изпълнима част на тази страница е избираемата част за Server Card, която лабораторната работа
реализира ръчно.

## Накратко

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Разширение** | `io.modelcontextprotocol/skills` | MCP Server Card, медиен тип `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Етап** | Beta, целевият етап все още не е посочен | Beta, целевият етап все още не е посочен | Beta, целевият етап все още не е посочен |
| **Етикетът Beta присъства в прегледа на разширенията от** | 2026-10-29 (спецификацията също премина към `specification/beta/` този ден) | 2026-10-29 | 2026-11-20 (спецификацията е добавена с етап Beta на 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), окончателен. Отворен на 2026-04-23, обединен на 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), окончателен. Отворен на 2026-01-21, обединен на 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), окончателен. Отворен на 2026-10-05, обединен на 2026-11-19. |
| **Какво стандартизира** | Предоставяне на Agent Skills през MCP: `skills/list`, `skills/get`, незадължителен `resources/directory/read`и запис за умение с frontmatter плюс манифест с дайджести на файловете. Файловете се четат с `resources/read`. | JSON документ, който описва идентичността и подробностите за връзка на един сървър, преди да се свържете с него; намира се чрез AI Catalog на `/.well-known/ai-catalog.json` | Абониране за събития от upstream със следните аргументи: `events/list`, след което се извършва polling (`events/poll`), push (`events/stream`)или доставка чрез webhook (`events/subscribe`) с възобновяем курсор |
| **Кой го предоставя** | Свързан MCP сървър през MCP връзката ви | Операторът на сървъра, от HTTP origin. Каталогът може да насочва към карти на други домейни. | Свързан MCP сървър, който действа като мост към upstream система, например за поща или инциденти |
| **Кога го четете** | След като `server/discover` обяви разширението, когато хостът създава списъка си с умения или моделът, или потребителят избира умение | Преди да се свържете с отдалечен HTTP сървър, например за конфигуриране на връзката | След като `server/discover` обяви разширението, когато се абонирате и при всяко пристигане на събитие |
| **Какво не доказва** | Че умението е безопасно или е написано от този, за когото го смятате. Дайджестите доказват, че файлът съответства на записа, а не че някой от двата е надежден. Името на умението не удостоверява авторство и не означава одобрение. | Нищо авторитетно. Клиентите НЕ ТРЯБВА да третират съдържанието на картата като авторитетно при вземането на решения за сигурност или контрол на достъпа. Поддръжката на разширението може да варира според потребителя. Картата не съдържа инструменти. | Че полезният товар е истинен или безопасен. Полезните товари са ненадеждни, както и резултатите от инструменти. Получаването на събитие никога не дава право на агента да действа. |
| **Не е същото като** | Уменията на доставчик, като например [уменията в агентите на Microsoft Foundry (предварителна версия)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), които създавате и версионирате в рамките на този продукт. Уменията от локалната файлова система, които хостовете НЕ ТРЯБВА да позволяват на умение, предоставено чрез MCP, да имитира. Инструмент, който се изпълнява на сървъра, вместо да дава инструкции на модела. | Регистър `server.json`, в който издателят подава запис в MCP Registry под удостоверено пространство от имена. `server/discover`, което е динамично и за всяка връзка. Каталог за всеки потребител с инструментите, които му е разрешено да извиква. | `notifications/tools/list_changed` и останалата част от семейството `list_changed` , които само съобщават, че списъкът се е променил, и не съдържат аргументи, полезен товар или курсор. `notifications/resources/updated`. Tasks, които проследяват операция, стартирана от самия клиент. |
| **Поддръжка в `mcp==2.3.0`** | Няма | Няма. Тази лабораторна работа извлича и проверява картите със собствен код. | Няма |
| **В тази лабораторна работа** | Сравнени тук, но не изпълнявани | Избираемата [Beta част](README.md#elective-check-a-server-card-against-serverdiscover) | Сравнени тук, но не изпълнявани |

За съпоставка на записа в регистъра, Server Card, `server/discover`и `tools/list`
един до друг вижте
[Четири начина да научите за сървър](README.md#four-ways-to-learn-about-a-server).

## Откриване на Skills, обвързано с origin

Идентичността на дадено умение е двойката от означението, което хостът е дал на сървъра, предоставил
умението, и URI на умението. Два сървъра могат и двата да предоставят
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
   `server/discover`Клиентите извикват `skills/list` и `skills/get` само след като
   видят тази декларация.
2. `skills/list` връща frontmatter за всяко умение и пълен манифест на
   файловете му с SHA-256 дайджести и размери. Когато хостът разполага само с URI,
   `skills/get` връща този един запис. При неизвестен URI се връща `-32602`.
3. Когато хостът прочете файл от списъка, той ТРЯБВА да провери размера и дайджеста и
   НЕ ТРЯБВА да използва съдържание, което не съвпада. Той ТРЯБВА също да сравни
   `SKILL.md` frontmatter със записа.
4. Хостовете ТРЯБВА да маркират съдържанието на умението с произхождащия от него сървър в момента, когато то
   попада в контекста на модела, и ТРЯБВА да идентифицират сървърите чрез означение, зададено от хоста,
   а не чрез `serverInfo.name`.
5. Ако хостът запазва одобрение, той ТРЯБВА да го обвърже с всеки `uri` и
   `digest` в записа. Различен набор означава, че одобрението е отменено, и
   хостът ТРЯБВА отново да поиска одобрение, преди да зареди или изпълни.

Откриването не означава разрешение. Хостовете ТРЯБВА да третират съдържанието на уменията като ненадежден вход
и НЕ ТРЯБВА да му придават по-висок авторитет от този на друг контекст. Изпълнението на код от страна на хоста
и полето `allowed-tools` изискват изрично одобрение за всяко умение. Спецификацията
позволява на хостовете да изискват одобрение още при самото зареждане; практиката в тази лабораторна работа е
да го прави и да иска одобрение отново при всяка промяна на манифеста.

Избираемата част за [Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
проверява всяка номерирана стъпка спрямо записани моментни снимки в
`SkillsElectiveTests` в
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
В тази лабораторна работа няма активен `skills/list` сървър.

## Извличане на публични Server Card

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

1. Клиентите, които извършват откриване на ниво домейн, БИ ТРЯБВАЛО да опитат
   `/.well-known/ai-catalog.json`.
2. Записът на Server Card съдържа `identifier`, един `type` от
   `application/mcp-server-card+json`и точно един от `url` или `data`.
3. Клиентът БИ ТРЯБВАЛО да изпрати `Accept: application/mcp-server-card+json` когато
   получи картата. Сървърът МОЖЕ да хоства картата си на
   `<streamable-http-url>/server-card`.
4. В производствена среда хостваните карти ТРЯБВА да използват HTTPS. HTTP е само за локална разработка,
   поради което тази избираема част остава на `127.0.0.1`.
5. Клиентите БИ ТРЯБВАЛО да проверяват твърденията в картата спрямо активната връзка и
   да предпочитат стойностите по време на изпълнение, когато има несъответствие. Клиентите НЕ ТРЯБВА да третират съдържанието на картата
   като авторитетно при вземането на решения за сигурност или контрол на достъпа.

Откриването не означава разрешение. Картата е публично описание, предоставено предварително. Тя
не изброява инструментите, не е специфична за даден потребител и поддръжката на разширението се
договаря в `server/discover`.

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
   и аргументи, а `null` курсор означава „започни от сега“.
3. Всяко събитие е `{eventId, name, timestamp, data, cursor}`. Клиентът
   съхранява курсора и продължава от него.
4. `truncated: true` означава, че е възможно някои събития да са пропуснати. Клиентите БИ ТРЯБВАЛО да третират
   това като прекъсване и да запазят актуалния курсор.
5. Полезните товари ТРЯБВА да се третират със същата предпазливост като резултатите от инструменти, а
   клиентите БИ ТРЯБВАЛО да ги пречистват или изолират в пясъчник, преди да достигнат до модел.

Откриването не означава разрешение. Получаването на събитие не дава право на агента да
действа. Последващите извиквания на инструменти преминават през обичайното разрешаване от MCP, а в
хост като този в лабораторната работа — през същия шлюз за одобрение на инструменти.

> [!NOTE]
> Тези три потока са в Beta и са избираеми. Не са ви нужни, за да завършите
> лабораторната работа. Проверете [прегледа на разширенията](https://modelcontextprotocol.io/extensions/overview)
> за актуалния етап, преди да надграждате върху което и да е от тях.

## Произход на източниците

Етапи и дати на етапите:

- [Преглед на разширенията](https://modelcontextprotocol.io/extensions/overview),
  източникът на всеки етикет за етап и описанието на Beta. Историята му в
  `modelcontextprotocol/modelcontextprotocol` показва етикетите:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills и Server
  Cards) и `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Преместване на спецификацията на Skills в спецификацията/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Добавяне на спецификацията на разширението Events на етап Beta“, 2026-11-19.
- Датите на заявките за сливане на SEP са взети от GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  и [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Потоци и правила:

- Skills:
  [преглед](https://modelcontextprotocol.io/extensions/skills/overview) и
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (договаряне на възможностите L35-67, URI на уменията L196-205, цялостност L476-512,
  съображения за сигурността L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) и
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, записи в каталога L33-43, поток на клиента L102-126,
  съгласуваност L146-179, хоствано местоположение L181-200, сигурност на транспорта
  L287-290).
- Events:
  [преглед](https://modelcontextprotocol.io/extensions/events/overview) и
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (въведение L11-17, резервен вариант L78, курсор за polling L281, пропуски L689,
  ненадеждни полезни товари L823-831, разрешаване L837-843).
- Умения на доставчика:
  [Използване на умения с агентите на Microsoft Foundry (предварителна версия)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Дали тази функция може да използва умения, предоставени чрез MCP, НЕ Е ПОТВЪРДЕНО.
- Поддръжка в SDK: при търсене в инсталирания `mcp==2.3.0` пакет за имената на методите
  и идентификаторите на разширенията по-горе не бяха открити съвпадения.

Върнете се към [лабораторната работа](README.md) или към [приносите на общността](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->