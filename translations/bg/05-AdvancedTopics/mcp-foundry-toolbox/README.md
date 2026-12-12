# Създайте хостван агент с Foundry Toolbox

**По избор – необходим е облак.** Този урок е извън безплатната пътека за начинаещи.

**Етап 5 · Напреднало ниво · По избор.** **Оценка за планиране:** 60–90 минути,
без времето за предоставяне на облачни ресурси. **Предварителни знания:**
[Какво представлява Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(урок 3.16) и
[Интегриране на MCP с агенти на Foundry](../mcp-foundry-agent-integration/README.md)
(урок 5.13).

> [!WARNING]
> **Изискват се Azure (платени ресурси).** Необходим ви е абонамент за Azure,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> проект с toolbox и внедрен модел. Използването на тези ресурси може да струва пари
> докато са активни. Пропуснете този урок, ако следвате безплатната пътека за начинаещи;
> нищо по-нататък в курса не зависи от него. Когато приключите, следвайте инструкциите за
> [почистване след приключване](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Този урок е предназначен за [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уточнение за хостваната крайна точка:** Тази целева версия се отнася за локалния код и
инструментите в този курс, а не за хостваната услуга на Microsoft. В този урок не се удостоверява коя версия на MCP
използва хостваната крайна точка на Foundry Toolbox и курсът не е
тествал тази крайна точка спрямо `2026-07-28`. Примерите тук извикват toolbox
чрез библиотеките на Microsoft за агенти, затова не извеждат версията на протокола.
Преди да разчитате на дадено `2026-07-28` поведение, проверете
[документацията на Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
и изпълнете
[скрипта за изброяване от урок 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
който извежда версията, за която се договаря вашият toolbox. Проследявайте напредъка си в
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Какво ще научите

До края на този урок ще можете да:

- Стартирате хостван агент на Python или .NET, който получава инструментите си от
  toolbox на Foundry.
- Покажете, че `require_approval=always` само по себе си не спира извикване на инструмент, и
  добавете проверка за одобрение от страна на извикващия, която първо пита потребителя.
- Закрепите агент към конкретна версия на toolbox и обясните как става промотирането.
- Обясните кога да включите търсене на инструменти за голям toolbox.
- Опишете как toolbox се удостоверява пред последващ инструмент от името на потребител.

## Toolkit, Toolbox и bridge са различни неща

**Foundry Toolkit** е разширение за VS Code, което може да генерира начален код за
toolbox. **Foundry Toolbox** е управляваната крайна точка на MCP, използвана в този урок.
**MCP bridge** в [урок 5.13](../mcp-foundry-agent-integration/README.md) е
модел на курса, при който собственият ви код предава инструментите на MCP на агент. Вижте
[сравнителната таблица](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
и записите в речника за
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) и
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## Как работи примерът

Всеки пример съдържа две програми:

- Един **хостван агент** който обслужва протокола Responses на
  `http://localhost:8088`. Той се свързва с вашия toolbox чрез MCP с
  токен на Microsoft Entra и позволява на модела да избира инструменти.
- Един малък **клиент** който изпраща въпрос към агента. Когато агентът поиска
  да изпълни инструмент, изискващ одобрение, клиентът показва името на инструмента и
  аргументите и пита за одобрение `y/N` преди изпълнението на каквото и да било.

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

*Текстово описание:* задавате въпрос на клиента и той го изпраща до
хоствания агент. Агентът изброява инструментите на toolbox. Когато моделът избере
инструмент, изискващ одобрение, агентът връща заявка за одобрение вместо да
го извика. Клиентът ви показва името на инструмента и аргументите и иска `y`.
одобрението ви. Отговорът ви се изпраща обратно в същия разговор. Агентът извиква инструмента
само ако сте одобрили; в противен случай отговаря без инструмента.

| Език | Хостван агент | Клиент | Проверка за одобрение |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Инструкциите за настройване и изпълнение са в [README за Python](python/README.md) и
[README за .NET](dotnet/README.md).

## Одобрението е ваша отговорност в кода

В toolbox можете да маркирате инструмент като `require_approval=always`
([Конфигурирай require_approval върху инструмент](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Тази настройка е **метаданни**. Крайната точка на MCP в toolbox **не блокира**
`tools/call` изпълнението на този инструмент, така че агентът пак може да го извика, без никой да бъде
попитан. Изречение в системната подкана, например „винаги питай първо“, също не
налага това. Кодът, който изпълнява агента, трябва да направи пауза, да попита
потребителя и да продължи само след положителен отговор. Вижте
[Налагане на одобрение за инструмент](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Средите за агенти помагат, но те не извършват проверката:

- В Python `FoundryToolbox` чете `require_approval` метаданните
  на инструмента, когато не зададете `approval_mode`, и превръща извикване на този инструмент в
  `mcp_approval_request`.
- В .NET `AddFoundryToolboxes` обгръща `always` инструментите, така че да генерират заявка за
  одобрение, вместо да се изпълняват.

И двете само **създават** заявката. Някой все пак трябва да я покаже на човек
и да изпрати обратно отговор. В тези примери това е клиентът, а решението
се взема от една малка функция, която можете да тествате:

- Тя одобрява само ако въведете `y` или `yes`.
- Тя **отказва** всичко останало, включително празен ред.
- Тя **отказва** когато няма кого да попита (например, когато входът е пренасочен или
  програмата се изпълнява в CI).
- Тя **отказва** заявка, която не е получила, или заявка с липсващо име на инструмент или
  аргументи, които не са JSON обект.
- Тя изпраща отговора като `mcp_approval_response` със съответстващия
  `approval_request_id`в същия разговор (`previous_response_id`).

Python (`approval.py`, съкратена версия; пълната версия също извежда причината за отказа):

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

.NET (`ApprovalGate.cs`) следва същите правила в `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Не изключвайте съхранението на отговорите.** Хостваният агент запазва всяка чакаща
> заявка за одобрение, за да може да свърже отговора ви с нея. Ако клиентът изпрати
> `"store": false`, хостът на Python не запазва това състояние и вашето
> `mcp_approval_response` не може да бъде съпоставено. Примерите никога не задават `store`.

Learn препоръчва да използвате `require_approval: never` освен ако средата ви за изпълнение не може да направи пауза,
получи отговор и продължи. Тези примери могат, затова запазват
`always`. Сравнете това с другите материали в курса за одобрение:

- Насоките за одобрение в [Добавяне на LLM към клиента](../../03-GettingStarted/03-llm-client/README.md).
- Типизираното одобрение в`yes` от урок 5.13 [урок 5.13](../mcp-foundry-agent-integration/README.md).
- [Одобрението е отговорност на вашия агент](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  в урок 3.16.
- Модулът за [сигурност](../../02-Security/README.md).

## Закрепване към версия на toolbox

Всяка промяна в toolbox създава нова, неизменяема **версия**
([Управление на версиите на toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Първата версия става версията на toolbox по `default_version`. По-новите версии не
достигат до агентите, докато не
[промотирате някоя до версия по подразбиране](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Toolbox има две крайни точки
([Получаване на крайната точка на MCP за toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Роля | Крайна точка | Поведение |
| --- | --- | --- |
| Потребител | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Винаги предоставя текущата `default_version` |
| Разработчик | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Предоставя точно тази версия |

Изберете подходящата
([Избор на крайната точка на toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Следване на версията по подразбиране** (крайна точка за потребители). Промотирането на нова версия променя
  инструментите на агента ви, без повторно внедряване. По подразбиране и двата примера работят така.
- **Закрепване към версия** (крайна точка за разработчици). Агентът ви запазва същите инструменти,
  докато не промените конфигурацията му. Използвайте този вариант, за да тествате версия, преди да я
  промотирате, или да внедрявате промените постепенно, по един агент наведнъж.

В примера на Python закрепете версия, като зададете `TOOLBOX_ENDPOINT` на
крайната точка за разработчици; тя има предимство пред `TOOLBOX_NAME`. Примерът на .NET
използва `AddFoundryToolboxes` с име на toolbox, което се свързва с крайната точка за потребители
и следва версията по подразбиране.

## Намиране на инструменти в голям toolbox

Когато toolbox съдържа много инструменти, изпращането на всички описания до модела
разхищава контекст и увеличава вероятността за грешен избор.
[Търсене на инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
решава този проблем. Добавете `{"type": "toolbox_search"}` към toolbox или изберете **Търсене
на инструменти** в Foundry Toolkit. След това `tools/list` скрива инструментите на toolbox и
вместо тях предоставя два помощни инструмента
([Как работи търсенето на инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` приема текст на естествен език `query` и незадължителен `limit`
  (по подразбиране 5, максимум 10) и връща най-подходящите дефиниции на инструменти,
  подредени по BM25.
- `call_tool` изпълнява открит инструмент по име.

Learn препоръчва търсене на инструменти, когато toolbox съдържа над 10–15 инструмента. За да улесните намирането на
важни инструменти, задайте `pin` или `additional_search_text` на инструмент
([Настройка за откриване на инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Одобрението продължава да важи: проверката на клиента вижда името на **действителния** инструмент и
аргументите в заявката за одобрение, затова ги прочетете внимателно, преди да одобрите
`call_tool` заявка. Примерите не изискват промени в кода, за да използвате търсенето на инструменти.

## Удостоверяване от името на потребителя

Вашият агент винаги се удостоверява пред toolbox със собствената си самоличност в Entra (вашите
идентификационни данни на разработчик при локално изпълнение). Някои последващи инструменти също трябва да
знаят **кой потребител** изпраща заявката, например за да четат само пощата или
файловете на този потребител. Настройте това в **връзката към проекта**, на инструмента, а не в
кода на агента ([Конфигуриране на делегиране на потребител в Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Изберете тип удостоверяване за връзката
([Избор на тип удостоверяване](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Тип удостоверяване | Кой действа | Забележки |
| --- | --- | --- |
| `UserEntraToken` | Foundry или самоличността на агента от името на потребителя | Използва контекста на потребителя от входящата заявка към агента |
| `AgentOnBehalfOfUser` (**Предварителна версия**) | Самоличността на агента от името на потребителя | Изисква схемата на `AgentBlueprint` крайната точка |
| `OAuth2` | Потребителят се удостоверява пред инструмента по време на разговора | Потребителят извършва отделно OAuth съгласие |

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

*Текстово описание:* потребителят се удостоверява в клиентското приложение, което изпраща
заявката към хоствания агент. Агентът извиква toolbox със собствения си токен и
идентификатора на извикване от заявката. Toolbox намира връзката на инструмента, получава
делегиран токен за този потребител и извиква последващия инструмент. Инструментът връща
само данните, които този потребител има право да вижда.

Имайте предвид следните правила:

- Интеграциите с хостван агент предават идентификатора на извикване от заявката на toolbox за
  вас (заглавката `x-agent-foundry-call-id` заглавката). Никога не го задавайте твърдо в кода и не го използвайте повторно
  от друга заявка.
- [Инструментите OpenAPI не поддържат пренасяне на самоличността OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  дори в toolbox. За тях използвайте анонимно удостоверяване, удостоверяване чрез ключ или управлявана самоличност.
  Удостоверяване
- Тествайте с двама различни потребители и проверете дали всеки вижда само собствените си данни.
  Не записвайте в логове токени или връзки за съгласие.

За концепциите вижте
[Опции за делегиране на потребител](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
и
[Свързване на агента с toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Функции за предварителен преглед

Тези функции на toolbox са в **предварителен преглед**. Те могат да се променят и може да не са
налични във всички региони:

- **Умения** (**Предварителен преглед**):
  [Умения](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Управлявани конектори** (**Предварителен преглед**): управлявани MCP сървъри, задвижвани от
  [пространства от имена на конектори](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Дълготрайни задачи** (**Предварителен преглед**):
  [Дълготрайни операции](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Научете повече свързва тази функция със спецификацията на MCP `2025-11-25`. Този курс
  не го е тествал спрямо `2026-07-28`; вижте
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** автентикация (**Предварителен преглед**): вижте
  [Влезте от името на потребителя](#sign-in-on-the-users-behalf).

Примерите не зависят от функции в предварителен преглед.

## Стартиране на примерите

1. Създайте или използвайте повторно toolbox с поне един инструмент. За да видите проверката за одобрение
   в действие, маркирайте един инструмент `require_approval=always`. Следвайте
   [Получаване на крайната точка на toolbox](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   в урок 3.16.
2. Следвайте [README за Python](python/README.md) или
   [README за .NET](dotnet/README.md) за настройка на `.env`, стартирайте агента и изпълнете
   кода на извикващия.
3. Задайте въпрос, за който е необходим инструментът за одобрение. Отговорете `n` първо и потвърдете, че
   инструментът не се изпълнява. След това попитайте отново и отговорете `y`.
4. Изпълнете офлайн тестовете. Те проверяват правилата за одобрение без Azure.

## Други езици

Microsoft поддържа интеграции за toolbox за **Python и .NET** само, затова този
урок не включва примери за TypeScript, Java или Rust. За друг език
ще са необходими обикновен MCP клиент за Streamable HTTP, собствено влизане в Entra за
`https://ai.azure.com/.default`, както и собствена реализация на договора за изпълнение на
хостван агент
([Използване на toolbox с хостван агент](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Планират се примери за други езици. Те очакват тестване спрямо
спецификацията на MCP `2026-07-28`; следете напредъка в
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Почистване след приключване

Изтрийте създаденото, за да спрете начисляването на такси. Използвайте
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 или по-нова версия с `microsoft.foundry` разширението):

1. Спрете локалния агент (Ctrl+C) и изтрийте файла `.env`
   . Ако сте изпълнили хоста на Python, можете да изтриете и папката с локалното му състояние
   (`~/.agentserver/state_stores`, или папката в `AGENTSERVER_STATE_ROOT`).
2. Изтрийте toolbox. След това крайната му точка ще спре да работи:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Ако toolbox е деклариран във вашия `azure.yaml`, `azd deploy --all`
   ще го създаде отново; премахнете го и от `azure.yaml` също.
3. Изтрийте всички връзки, създадени само за този урок:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Ако `azd` сте създали проекта във Foundry за този урок, изпълнете `azd down` от
   тази папка. Това окончателно изтрива групата ресурси на проекта и
   всичко в нея, затова не го изпълнявайте за споделен проект. Ако сте избрали
   съществуващ **проект,** оставя `azd down` проекта, групата му ресурси
   и всички разположени хоствани агенти; изтрийте отделно онези, които вече не са ви нужни
   поотделно (например в портала на Foundry).
5. Ако сте създали група ресурси само за този урок, можете вместо това да я изтриете в
   портала на Azure.

Вижте [Почистване на ресурсите](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Отстраняване на неизправности

| Симптом | Какво да проверите |
| --- | --- |
| Агентът излиза с грешка за липсваща настройка | Копирайте `.env.example` в `.env` и попълнете всяка стойност. |
| HTTP 401 или 403 от toolbox | Влезте отново с `az login`, и проверете ролята си в проекта. Вижте [Удостоверяване на агента в toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Агентът се стартира, но няма инструменти | Проверете `TOOLBOX_NAME` и дали версията по подразбиране съдържа инструменти. Вижте [Отстраняване на неизправности във връзката](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Не се появява подкана за одобрение | Инструментът не е маркиран като `require_approval=always` във версията, която използва агентът ви. Проверете версията или я фиксирайте. |
| Отговорът за одобрение е отхвърлен | Извикващият е изпратил отговора в нов разговор или съхранението е било изключено. Изпратете го с `previous_response_id` и не задавайте `store` на `false`. |
| Извикващият отказва без запитване | Въвеждането не е интерактивно (пренасочено или изпълнено в CI). Стартирайте кода на извикващия в терминал. |
| Всичко останало | Вижте [отстраняването на неизправности в урок 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) и [Отстраняване на неизправности](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Никога не включвайте токени в заявките за поддръжка. |

## Проверете знанията си

1. Инструментът е маркиран като `require_approval=always`. Какво предотвратява извикване без одобрение?
   *Вашият код: извикващият пита потребителя и одобрява само при изрично съгласие.
   Крайната точка на toolbox не блокира извикването.*
2. Вашият извикващ код работи в CI без терминал. Какво трябва да направи проверката за одобрение?
   *Да откаже извикването.*
3. Създали сте версия 3 на toolbox, но агентите все още използват версия 2. Защо?
   *Версия 3 не е зададена като версия по подразбиране. Задайте я така или фиксирайте агентите към
   крайната точка за разработчици на версия 3.*
4. Кога трябва да включите търсенето на инструменти? *Когато toolbox съдържа много инструменти (Научете
   препоръчва повече от 10–15).*

## Обобщение и следваща стъпка

Изпълнихте хостван агент, който получава инструментите си от toolbox във Foundry, и
добавихте проверка за одобрение в собствения си код, тъй като toolbox не прилага
`require_approval`. Освен това видяхте как да фиксирате версии, да търсите в големи toolbox-и
и да влизате от името на потребителя. Не забравяйте да [почистите ресурсите](#clean-up-when-you-finish),
след това се върнете към [общия преглед на разширените теми](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->