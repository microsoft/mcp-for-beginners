# Изградите хостованог агента помоћу Foundry Toolbox-а

**Опционално – потребан је облак.** Ова лекција није део бесплатног почетничког програма.

**Фаза 5 · Напредно · Опционално.** **Процењено време:** 60–90 минута,
не рачунајући припрему ресурса у облаку. **Предуслов:**
[Шта је Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(лекција 3.16) и
[Интегришите MCP са Foundry агентима](../mcp-foundry-agent-integration/README.md)
(лекција 5.13).

> [!WARNING]
> **Потребан је Azure (плаћени ресурси).** Потребна вам је Azure претплата,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> пројекат са алатницом и примењени модел. Ови ресурси могу да коштају
> док постоје. Прескочите ову лекцију ако пратите бесплатни почетнички
> програм; ништа касније у курсу не зависи од ње. Када завршите, пратите упутства
> [Очистите ресурсе када завршите](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Ова лекција прати [MCP спецификацију 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Напомена о хостованој крајњој тачки:** Тај циљ се односи на локални код и алате у овом курсу,
а не на Microsoft-ову хостовану услугу. Ова лекција не потврђује коју ревизију MCP-а подржава хостована крајња тачка Foundry Toolbox-а, а курс није
тестирао ту крајњу тачку у односу на
верзију. `2026-07-28`. Примери овде позивају алатницу
преко Microsoft-ових агентских библиотека, па не исписују верзију протокола.
Пре него што се ослоните на било које `2026-07-28` понашање, проверите
[документацију за Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
и покрените
[скрипту за листање из лекције 3.16,](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
која исписује верзију коју ваша алатница договори. Пратите напредак у овој лекцији
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Шта ћете научити

На крају ове лекције моћи ћете да:

- Покренете хостованог агента у Python-у или .NET-у који алате добија из Foundry
  алатнице.
- Покажете да `require_approval=always` само по себи не зауставља позив алата и
  додате проверу одобрења на страни позиваоца која прво пита корисника.
- Вежете агента за једну верзију алатнице и објасните како функционише унапређивање.
- Објасните када треба да укључите претрагу алата за велику алатницу.
- Опишете како се алатница пријављује у низводни алат у име корисника.

## Toolkit, Toolbox и мост су различите ствари

**Foundry Toolkit** је VS Code проширење које може да генерише почетни код за
алатницу. **Foundry Toolbox** је управљана MCP крајња тачка која се користи у овој лекцији. Опција
**MCP мост** из [лекције 5.13](../mcp-foundry-agent-integration/README.md) је
образац курса у коме ваш код прослеђује MCP алате агенту. Погледајте
[табелу поређења](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
и одреднице у речнику за
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) и
[MCP мост](../../00-Introduction/glossary.md#mcp-bridge).

## Како се пример уклапа у целину

Сваки пример има два програма:

- А **хостовани агент** који опслужује Responses протокол на
  `http://localhost:8088`. Повезује се са вашом алатницом преко MCP-а помоћу
  Microsoft Entra токена и препушта моделу избор алата.
- Малог **позиваоца** који шаље питање агенту. Када агент пожели
  да покрене алат за који је потребно одобрење, позивалац приказује назив алата и
  аргументе и тражи од вас `y/N` одобрење пре покретања било чега.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Текстуални опис:* постављате питање позиваоцу, а позивалац га шаље
хостованом агенту. Агент наводи алате алатнице. Када модел одабере алат
за који је потребно одобрење, агент уместо његовог позивања враћа захтев за
одобрење. Позивалац вам приказује назив алата и аргументе и тражи `y`.
одговор. Он шаље ваш одговор назад у истом разговору. Агент позива алат
само ако сте га одобрили; у супротном одговара без алата.

| Језик | Хостовани агент | Позивалац | Провера одобрења |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Упутства за подешавање и покретање налазе се у датотеци [README за Python](python/README.md) и у датотеци
[README за .NET](dotnet/README.md).

## Одобравање је ваш задатак

У алатници можете да означите алат као `require_approval=always`
([Configure require_approval за алат](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
То подешавање је **метаподатак**. Крајња тачка MCP-а алатнице **не блокира позив**
`tools/call` тог алата, па агент и даље може да га позове без питања било кога.
Реченица у системском упиту, попут „увек прво питај“, такође
ништа не намеће. Код који покреће агента мора да паузира, пита
корисника и настави тек после потврдног одговора. Погледајте
[Наметните одобравање алата](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Агентски оквири помажу, али они не обављају проверу:

- У Python-у, `FoundryToolbox` чита `require_approval` метаподатке
  алата када не подесите `approval_mode`, па позив тог алата претвара у
  `mcp_approval_request`.
- У .NET-у, `AddFoundryToolboxes` обмотава `always` алате тако да генеришу захтев за
  одобрење уместо да их покрећу.

Оба оквира само **креирају** захтев. Неко ипак мора да га прикаже особи
и пошаље одговор. У овим примерима то ради позивалац, а одлуку доноси
једна мала функција коју можете да тестирате:

- Одобрава само ако унесете `y` или `yes`.
- Одбија **све остало, укључујући празан ред.** Одбија
- ако нема никога кога би могао да пита **на пример, када се улаз преусмерава из цевовода или** када програм ради у CI-ју (Одбија
  захтев који није примио или захтев у ком недостају назив алата или).
- аргументи који нису JSON објекат. **Шаље одговор као** са одговарајућим
  , у истом разговору
- Python `mcp_approval_response` , скраћена верзија; пуна верзија такође исписује разлог одбијања
  `approval_request_id`.NET (`previous_response_id`).

прати иста правила у (`approval.py`Не искључујте чување одговора):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

Хостовани агент чува сваки захтев за одобрење на чекању да би могао да повеже ваш одговор са њим. Ако позивалац пошаље (`ApprovalGate.cs`) , Python хост не чува то стање, па ваш `ApprovalGate.Decide`.

> [!IMPORTANT]
> **одговор не може да се повеже са захтевом. Примери никада не подешавају.** Learn препоручује да користите
> осим ако ваше окружење не може да паузира,
> `"store": false`прикупи одговор и настави. Ови примери то могу, па зато задржавају
> `mcp_approval_response` . Упоредите ово са осталим материјалима курса о одобравању: `store`.

Упутства за одобравање у `require_approval: never` Додајте LLM у свој клијент
Одобравање са типизованим подацима у
`always`лекцији 5.13

- Одобравање је задатак вашег агента [у лекцији 3.16.](../../03-GettingStarted/03-llm-client/README.md).
- Модул`yes` безбедности [Вежите верзију алатнице](../mcp-foundry-agent-integration/README.md).
- [Свака промена алатнице креира нову, непроменљиву](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  верзију
- Управљање верзијама алатнице [Прва верзија постаје подразумевана верзија алатнице](../../02-Security/README.md).

## . Касније верзије не

стигну до агената док не **унапредите једну у подразумевану**
([Алатница има две крајње тачке](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Преузмите MCP крајњу тачку алатнице `default_version`Улога
Крајња тачка
[Понашање](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Потрошач
([Увек испоручује тренутну](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Програмер | Испоручује тачно ту верзију | Изаберите ону која вам одговара |
| --- | --- | --- |
| Изаберите крајњу тачку алатнице | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Пратите подразумевану верзију `default_version` |
| крајња тачка потрошача | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | . Унапређивањем нове верзије мењају се |

алати вашег агента без поновног постављања. Оба примера то подразумевано раде.
([Вежите одређену верзију](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **крајња тачка програмера** (. Агент задржава исте алате)док не промените његову конфигурацију. Користите ово да тестирате верзију пре него што је
  унапредите или да постепено уводите промене агент по агент.
- **У Python примеру вежите верзију тако што ћете подесити** (на)крајњу тачку програмера; ова поставка има предност над
  . Пример за .NET
  користи

са именом алатнице, чиме се повезује са крајњом тачком потрошача `TOOLBOX_ENDPOINT` и прати подразумевану верзију.
Проналажење алата у великој алатници `TOOLBOX_NAME`Када алатница садржи много алата, слање свих њихових описа моделу
троши контекст и повећава вероватноћу погрешног избора. `AddFoundryToolboxes` Претрага алата
решава овај проблем. Додајте

## у алатницу или изаберите

Алат
претрага
[у Foundry Toolkit-у. Тада](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
алати алатнице се сакривају и `{"type": "toolbox_search"}` уместо њих се приказују два помоћна алата **Како функционише претрага алата
прихвата упит на природном језику** и опционални `tools/list` подразумевано 5, највише 10
и враћа дефиниције алата које се најбоље подударају,
([рангиране помоћу BM25.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` покреће пронађени алат по називу. `query` Learn препоручује претрагу алата када алатница има више од 10–15 алата. Да би важне `limit`
  (алате било лако пронаћи, подесите) или
  на алату
- `call_tool` Детаљно подесите откривање алата

Одобравање је и даље потребно: провера позиваоца види
прави `pin` назив алата и `additional_search_text` аргументе у захтеву за одобрење, па их пажљиво прочитајте пре него што одобрите
([захтев. За коришћење претраге алата у примерима нису потребне измене кода.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Пријављивање у име корисника **Ваш агент се увек пријављује у алатницу користећи сопствени Entra идентитет** (ваше
програмерске акредитиве када га покрећете локално
`call_tool` ). Неки низводни алати морају и да

## знају

који корисник (поставља захтев, на пример, да би читао само пошту или
датотеке тог корисника. То подешавате у)вези са пројектом
алата, а не у коду **агента** Подесите делегирање корисника Microsoft Entra
Изаберите тип потврде идентитета за везу **Изаберите тип потврде идентитета**, Тип потврде идентитета
Ко делује ([Напомене](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Foundry или идентитет агента, у име корисника
([Користи контекст корисника из долазног захтева агента](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Преглед | Идентитет агента, у име корисника | Потребна је шема крајње тачке |
| --- | --- | --- |
| `UserEntraToken` | Корисник се пријављује у алат током разговора | Корисник засебно прихвата OAuth сагласност |
| `AgentOnBehalfOfUser` (**Текстуални опис**) | корисник се пријављује у клијентску апликацију, која шаље | захтев хостованом агенту. Агент позива алатницу сопственим токеном и `AgentBlueprint` ID-ом позива из захтева. Алатница проналази везу за алат, добија |
| `OAuth2` | делегирани токен за тог корисника и позива низводни алат. Алат враћа | само податке које тај корисник сме да види. |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Имајте на уму следећа правила::* Интеграције са хостованим агентом прослеђују ID позива из захтева алатници уместо
вас
у заглављу
. Никада га немојте хардкодирати нити поново користити
из другог захтева.

OpenAPI алати не подржавају прослеђивање OAuth идентитета

- чак ни у алатници. За њих користите анонимну потврду идентитета, потврду помоћу кључа или управљани идентитет.
  Тестирајте са два различита корисника и проверите да сваки види само своје податке. (Не бележите токене нити везе за давање сагласности. `x-agent-foundry-call-id` За објашњење појмова погледајте)Опције делегирања корисника
  и
- [Повежите агента са алатницом](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  Функције у прегледу
  Ове функције алатнице су у фази
- прегледа
  . Могу да се промене и можда неће

бити доступне у свим регионима:
[у заглављу захтева](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
OpenAPI алати не подржавају OAuth прослеђивање идентитета
[чак ни у алатници. Користите анонимну потврду идентитета, кључ или управљани идентитет.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Тестирајте са два различита корисника и проверите да свако види само своје податке.

Не бележите токене нити везе за давање сагласности. **За објашњење појмова погледајте**. Опције делегирања корисника
и

- **Вештине** (**Преглед**):
  [Вештине](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Управљани конектори** (**Преглед**): управљани MCP сервери које покрећу
  [простори имена конектора](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Дуготрајни задаци** (**Преглед**):
  [Дуготрајне операције](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn повезује ову функцију са спецификацијом MCP-а `2025-11-25`. Овај курс
  није је тестирао у односу на `2026-07-28`; погледајте
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** аутентификација (**Преглед**): погледајте
  [Пријављивање у име корисника](#sign-in-on-the-users-behalf).

Примери не зависе ни од једне функције у верзији Preview.

## Покретање примера

1. Направите или поново употребите toolbox са бар једним алатом. Да бисте видели да ли провера одобрења
   ради, означите један алат `require_approval=always`. Пратите
   [Преузимање крајње тачке toolbox-а](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   у лекцији 3.16.
2. Пратите [Python README](python/README.md) или
   [.NET README](dotnet/README.md) да бисте подесили `.env`, покрените агента и покрените
   позиваоца.
3. Поставите питање за које је потребан алат за одобрење. Одговорите `n` прво и потврдите да се
   алат не покреће. Затим питајте поново и одговорите `y`.
4. Покрените офлајн тестове. Они проверавају правила одобравања без Azure-а.

## Други језици

Microsoft одржава интеграције за toolbox за **Python и .NET** само, па ова
лекција не садржи примере за TypeScript, Java или Rust. За други језик
би био потребан обичан MCP Streamable HTTP клијент, сопствено Entra пријављивање за
`https://ai.azure.com/.default`, као и сопствена имплементација уговора за време извршавања
хостованог агента
([Користите toolbox са хостованим агентом](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Планирани су примери за друге језике. Чекају тестирање у складу са
спецификацијом MCP-а `2026-07-28`; пратите напредак у
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Чишћење по завршетку

Избришите оно што сте направили да не бисте даље плаћали. Користите
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 или новију верзију са `microsoft.foundry` проширењем):

1. Зауставите локалног агента (Ctrl+C) и избришите своју `.env`
   датотеку. Ако сте покренули Python хост, можете да избришете и његову локалну фасциклу са стањем
   (`~/.agentserver/state_stores`, или фасциклу у `AGENTSERVER_STATE_ROOT`).
2. Избришите toolbox. Његова крајња тачка након тога престаје да ради:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Ако је toolbox декларисан у `azure.yaml`, `azd deploy --all`
   поново га креира; уклоните га и из `azure.yaml` такође.
3. Избришите све везе које сте направили само за ову лекцију:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Ако је `azd` направио Foundry пројекат за ову лекцију, покрените `azd down` из
   те фасцикле. Тиме се трајно бришу група ресурса пројекта и
   све што се у њој налази, зато немојте то покретати над дељеним пројектом. Ако сте изабрали
   постојећи **постојећи** пројекат, `azd down` оставља пројекат, његову групу ресурса
   и све хостоване агенте које сте применили на месту; оне који вам више нису потребни избришите
   засебно (на пример, на порталу Foundry).
5. Ако сте направили групу ресурса само за ову лекцију, можете да је избришете на
   порталу Azure.

Погледајте [Чишћење ресурса](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Решавање проблема

| Симптом | Шта треба проверити |
| --- | --- |
| Агент се затвара уз грешку о подешавању које недостаје | Копирајте `.env.example` у `.env` и попуните сваку вредност. |
| HTTP 401 или 403 од toolbox-а | Поново се пријавите помоћу `az login`, и проверите своју улогу у пројекту. Погледајте [Аутентификација агента за toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Агент се покреће, али нема алате | Проверите `TOOLBOX_NAME` и да подразумевана верзија садржи алате. Погледајте [Решавање проблема са везом](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Не приказује се упит за одобрење | Алат није означен `require_approval=always` у верзији коју агент користи. Проверите верзију или је фиксирајте. |
| Одговор на захтев за одобрење је одбијен | Позивалац је послао одговор у новом разговору или је складиштење било искључено. Пошаљите га помоћу `previous_response_id` и немојте постављати `store` на `false`. |
| Позивалац одбија без питања | Унос није интерактиван ((преусмерени улаз или CI)). Покрените позиваоца у терминалу. |
| Било шта друго | Погледајте [решавање проблема у лекцији 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) и [Решавање проблема](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Никада не укључујте токене у захтеве за подршку. |

## Проверите своје разумевање

1. као `require_approval=always`. Шта спречава неодобрени позив?
   *Ваш код: позивалац пита корисника и одобрава позив само ако корисник изричито потврди.
   Крајња тачка toolbox-а не блокира позив.*
2. Позивалац се покреће у CI-ју без терминала. Шта провера одобрења треба да уради?
   *Одбије позив.*
3. Направили сте верзију 3 toolbox-а, али агенти и даље користе верзију 2. Зашто?
   *Верзија 3 није постављена као подразумевана. Поставите је као подразумевану или усмерите агенте на
   развојну крајњу тачку верзије 3.*
4. Када треба да укључите претрагу алата? *Када toolbox садржи много алата (Learn
   предлаже више од 10–15).*

## Резиме и следећи корак

Покренули сте хостованог агента који преузима алате из Foundry toolbox-а и
додали сте проверу одобрења у сопствени код јер toolbox не спроводи
`require_approval`. Видели сте и како да фиксирате верзије, претражујете велике toolbox-е,
и пријављујете се у име корисника. Не заборавите да [очистите ресурсе](#clean-up-when-you-finish),
а затим се вратите на [преглед напредних тема](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->