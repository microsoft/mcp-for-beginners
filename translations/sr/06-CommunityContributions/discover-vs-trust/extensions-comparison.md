# Поређење вештина, картица сервера и догађаја

> Ова лекција се заснива на [MCP спецификацији 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Вештине, картице сервера и догађаји су званична проширења MCP-а. Сва три су
у **бета-фази**: "Добро дошла је употреба у пракси. Измене које могу да наруше компатибилност биће документоване.“ За свако
од њих лако је помислити да је нешто што није, а ниједно од њих не даје дозволу
да се било шта уради. Ова страница објашњава шта свако проширење стандардизује, како функционише његов ток
и шта њиме није доказано.

Замислите хотел. Вештина је штампано упутство које вам даје рецепција,
са печатом рецепције која вам га је дала. Картица сервера је табла испред хотела.
Догађај је позив рецепције у вашу собу када стигне пакет. Прочитали бисте
упутство пре него што поступите по њему, проверили таблу у односу на особу за
рецепцијом, а затим сами одлучили да ли ћете сићи по пакет.

Проширења су подразумевано искључена. Сервер оглашава проширење у
`server/discover`, а клијент га користи тек пошто се за то определи и види то
Оглашавање. Python SDK који је фиксиран у овој лабораторијској вежби, `mcp==2.3.0`, нема уграђену
подршку ни за једно од ова три проширења: претрага његовог изворног кода не налази `skills/list`,
`skills/get`, `events/list`, `events/poll`нити `server-card`. Зато је
једини део ове странице који може да се покрене изборна вежба за картице сервера, коју лабораторијска вежба
имплементира ручно.

## На први поглед

| | Вештине | Картице сервера | Догађаји |
| --- | --- | --- | --- |
| **Проширење** | `io.modelcontextprotocol/skills` | MCP картица сервера, тип медија `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Фаза** | Бета, циљна фаза још није наведена | Бета, циљна фаза још није наведена | Бета, циљна фаза још није наведена |
| **Ознака бета-фазе на страници прегледа проширења од** | 2026-10-29 (када је спецификација такође прешла у `specification/beta/` тог дана) | 2026-10-29 | 2026-11-20 (спецификација је додата у бета-фази 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), коначан. Отворен 2026-04-23, спојен 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), коначан. Отворен 2026-01-21, спојен 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), коначан. Отворен 2026-10-05, спојен 2026-11-19. |
| **Шта стандардизује** | Послуживање вештина агента преко MCP-а: `skills/list`, `skills/get`, опционо `resources/directory/read`, и унос вештине са предњим метаподацима и манифестом сажетака датотека. Датотеке се читају помоћу `resources/read`. | JSON документ који описује идентитет и детаље везе једног сервера пре повезивања; проналази се преко AI каталога на `/.well-known/ai-catalog.json` | Претплата на догађаје из узводног система са аргументима: `events/list`, затим се преузимањем (`events/poll`), слањем (`events/stream`)или веб-куком (`events/subscribe`) са настављивим курсором |
| **Ко га пружа** | Повезани MCP сервер, преко ваше MCP везе | Оператер сервера, на HTTP пореклу. Каталог може да упућује на картице на другим доменима. | Повезани MCP сервер који повезује узводни систем, попут поште или система за инциденте |
| **Када га читате** | Након што `server/discover` огласи проширење, када домаћин прави списак вештина или када модел или корисник изабере вештину | Пре повезивања са удаљеним HTTP сервером, на пример ради подешавања везе | Након што `server/discover` огласи проширење, када се претплатите и сваки пут када стигне догађај |
| **Шта њиме није доказано** | Да је вештина безбедна или да ју је написала особа за коју мислите да јесте. Сажетци доказују да се датотека подудара са уносом, али не и да је иједно од тога поуздано. Име вештине не потврђује ауторство нити препоруку. | Ништа ауторитативно. Клијенти НЕ СМЕЈУ да сматрају садржај картице ауторитативним за одлуке о безбедности или контроли приступа. Подршка за проширење може да се разликује од корисника до корисника. Картица не наводи алате. | Да је садржај истинит или безбедан. Садржаји порука су непоуздани, као и резултати алата. Примање догађаја никада не даје агенту овлашћење да нешто предузме. |
| **Није исто што и** | Вештине добављача, као што су [вештине у Microsoft Foundry агентима (прегледна верзија)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), чији аутор и верзије одређујете у оквиру тог производа. Вештине локалног система датотека, које домаћини НЕ СМЕЈУ да дозволе да опонаша вештина послужена преко MCP-а. Алат, који се извршава на серверу, уместо да даје упутства моделу. | Регистар `server.json`, у који издавач шаље унос у MCP регистар под аутентификованим именским простором. `server/discover`, који је активан и специфичан за везу. Каталог алата по кориснику које смете да позивате. | `notifications/tools/list_changed` и остатак породице `list_changed` , који само наводе да је дошло до промене на списку и не носе аргументе, садржај поруке нити курсор. `notifications/resources/updated`. Задаци, који прате операцију коју је клијент сам покренуо. |
| **Подршка у `mcp==2.3.0`** | Нема је | Нема је. Ова лабораторијска вежба преузима и проверава картице сопственим кодом. | Нема је |
| **У овој лабораторијској вежби** | Овде се пореди, али се не покреће | Изборна вежба у [бета-фази](README.md#elective-check-a-server-card-against-serverdiscover) | Овде се пореди, али се не покреће |

Поређење уноса у регистру, картице сервера, `server/discover`и `tools/list`
једно поред другог потражите у одељку
[Четири начина да сазнате више о серверу](README.md#four-ways-to-learn-about-a-server).

## Откривање вештина ограничено на порекло

Идентитет вештине чини пар: ознака коју је домаћин доделио серверу који ју је послужио
и URI вештине. Два сервера могу да послуже исти
`skill://refunds/SKILL.md`, али то су две неповезане вештине.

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

1. Сервер објављује `resources` и `io.modelcontextprotocol/skills` у
   `server/discover`. Клијенти позивају `skills/list` и `skills/get` тек након што
   виде ту декларацију.
2. `skills/list` враћа предње метаподатке сваке вештине и потпун манифест
   њених датотека са SHA-256 сажетцима и величинама. Када домаћин има само URI,
   `skills/get` враћа тај један унос. Непознати URI враћа `-32602`.
3. Када домаћин прочита наведену датотеку, МОРА да провери величину и сажетак и
   НЕ СМЕ да користи садржај који се не подудара. Такође МОРА да упореди
   `SKILL.md` предње метаподатке са уносом.
4. Домаћини МОРАЈУ да означе садржај вештине информацијом о серверу из ког потиче у тренутку када
   улази у контекст модела и МОРАЈУ да идентификују сервере помоћу ознаке коју је доделио домаћин,
   а не преко `serverInfo.name`.
5. Ако домаћин чува одобрење, МОРА да га повеже са свим `uri` и
   `digest` уноса. Другачији скуп значи да је одобрење опозвано, па
   домаћин МОРА поново да затражи одобрење пре учитавања или извршавања.

Откривање није дозвола. Домаћини МОРАЈУ да третирају садржај вештине као непоуздан улаз
и НЕ СМЕЈУ да га третирају као ауторитативнијег од другог контекста. Извршавање кода на страни домаћина
и поље `allowed-tools` захтевају изричито одобрење за сваку вештину. Спецификација
дозвољава домаћинима да одобрење траже пре самог учитавања; у овој лабораторијској вежби се
то ради, а одобрење се поново тражи сваки пут када се манифест промени.

Изборна вежба за [вештине](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
проверава сваки нумерисани корак у односу на снимке стања забележене у
`SkillsElectiveTests` у
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
У овој лабораторијској вежби нема активног `skills/list` сервера.

## Преузимање јавних картица сервера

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

1. Клијенти који откривају сервере на нивоу домена ТРЕБА да покушају
   `/.well-known/ai-catalog.json`.
2. Унос картице сервера има `identifier`, један `type` од
   `application/mcp-server-card+json`, и тачно једно од поља `url` или `data`.
3. Клијент ТРЕБА да пошаље `Accept: application/mcp-server-card+json` када
   преузме картицу. Сервер МОЖЕ да угости своју картицу на
   `<streamable-http-url>/server-card`.
4. Картице на хостингу у продукционом окружењу МОРАЈУ да користе HTTPS. HTTP је намењен само локалном развоју,
   зато изборна вежба користи `127.0.0.1`.
5. Клијенти ТРЕБА да провере тврдње из картице у односу на активну везу и
   да дају предност вредностима добијеним у току рада ако се оне разликују. Клијенти НЕ СМЕЈУ да сматрају садржај картице
   ауторитативним за одлуке о безбедности или контроли приступа.

Откривање није дозвола. Картица је јавни опис унапред.
Она не набраја алате, није прилагођена појединачном кориснику и подршка за проширење се
договара у `server/discover`.

## Испорука догађаја из узводног система

Овај низ приказује испоруку преузимањем. Слање и веб-кука испоручују исти
облик појаве.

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

1. Клијент НЕ СМЕ да шаље захтеве `events/*` серверу који није
   огласио проширење.
2. `events/list` описује сваки тип догађаја. Клијент се претплаћује помоћу имена
   и аргумената, а `null` курсор значи „почни од сада“.
3. Свака појава је `{eventId, name, timestamp, data, cursor}`. Клијент
   чува курсор и наставља од њега.
4. `truncated: true` значи да су неки догађаји можда прескочени. Клијенти ТРЕБА да то третирају
   као празнину и да сачувају нови курсор.
5. Садржаји порука МОРАЈУ да се третирају једнако опрезно као резултати алата, а
   клијенти ТРЕБА да их очисте или изолују у окружење пре него што стигну до модела.

Откривање није дозвола. Примање догађаја не даје агенту овлашћење да
делује. Његови накнадни позиви алата пролазе кроз уобичајену MCP ауторизацију, а код
домаћина попут оног у овој лабораторијској вежби и кроз исти механизам за одобравање алата.

> [!NOTE]
> Ова три тока су у бета-фази и изборна. Нису вам потребна да бисте завршили
> лабораторијску вежбу. Погледајте [преглед проширења](https://modelcontextprotocol.io/extensions/overview)
> да бисте проверили тренутну фазу пре него што почнете да користите било које од њих.

## Порекло извора

Фазе и датуми фаза:

- [Преглед проширења](https://modelcontextprotocol.io/extensions/overview),
  извор сваке ознаке фазе и описа бета-фазе. Историја у
  `modelcontextprotocol/modelcontextprotocol` показује датуме ознака:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, вештине и картице
  сервера) и `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, догађаји).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Премештање спецификације вештина у спецификацију/бета-фазе/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Додавање спецификације проширења догађаја у бета-фази“, 2026-11-19.
- Датуми SEP захтева за повлачење преузети су са GitHub-а:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  и [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Токови и правила:

- Вештине:
  [преглед](https://modelcontextprotocol.io/extensions/skills/overview) и
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (преговарање о могућностима L35-67, URI-ји вештина L196-205, интегритет L476-512,
  безбедносна разматрања L921-958).
- Картице сервера:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) и
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI познате локације L20-31, уноси каталога L33-43, ток клијента L102-126,
  доследност L146-179, локација хостинга L181-200, безбедност преноса
  L287-290).
- Догађаји:
  [преглед](https://modelcontextprotocol.io/extensions/events/overview) и
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (увод L11-17, резервна могућност L78, курсор преузимања L281, празнине L689,
  непоуздани садржаји порука L823-831, ауторизација L837-843).
- Вештине добављача:
  [Коришћење вештина у Microsoft Foundry агентима (прегледна верзија)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  НИЈЕ ПОТВРЂЕНО да ли та функција може да користи вештине послужене преко MCP-а.
- Подршка SDK-а: претрага инсталираног `mcp==2.3.0` пакета за називе метода
  и идентификаторе проширења наведене изнад није дала резултате.

Вратите се у [лабораторијску вежбу](README.md) или на [доприносе заједнице](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->