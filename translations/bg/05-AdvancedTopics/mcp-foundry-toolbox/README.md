# Създайте хостван агент с Foundry Toolbox

**Незадължително – изисква облак.** Този урок е извън безплатната начална пътека.

**Етап 5 · Напреднало · Незадължително.** **Ориентировъчно време:** 60–90 минути,
без времето за осигуряване на облачните ресурси. **Предварително условие:**
[Какво е Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(урок 3.16) и
[Интегриране на MCP с агенти на Foundry](../mcp-foundry-agent-integration/README.md)
(урок 5.13).

> [!WARNING]
> **Изискват се платени ресурси (в Azure).** Нужни са ви абонамент за Azure, проект в
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> с toolbox и разгърнат модел. Тези ресурси може да струват пари
> докато съществуват. Пропуснете този урок, ако следвате безплатната начална
> пътека; нищо по-нататък в курса не зависи от него. Когато приключите, следвайте указанията за
> [почистване след приключване](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уточнение за хостваната крайна точка:** Тази цел се отнася за локалния код и
инструментите на курса, а не за хостваната услуга на Microsoft. В този урок не се удостоверява коя
версия на MCP поддържа хостваната крайна точка на Foundry Toolbox, а курсът не е
тествал тази крайна точка спрямо `2026-07-28`. Примерите тук извикват toolbox
чрез агентските библиотеки на Microsoft, затова не отпечатват версията на протокола.
Преди да разчитате на каквото и да е `2026-07-28` поведение, проверете
[документацията на Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
и изпълнете
[скрипта за изброяване от урок 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
който отпечатва версията, договорена от вашия toolbox. Следете напредъка си в
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Какво ще научите

В края на този урок ще можете да:

- изпълнявате хостван агент на Python или .NET, който получава инструментите си от
  toolbox на Foundry.
- Показвате, че `require_approval=always` само по себе си не спира извикването на инструмент, и
  добавяте проверка за одобрение от страна на извикващия, която първо пита потребителя.
- Закачате агент към конкретна версия на toolbox и обяснявате как работи преминаването към нова версия.
- Обяснявате кога да включите търсенето на инструменти за голям toolbox.
- Описвате как toolbox се удостоверява пред последващ инструмент от името на потребител.

## Toolkit, Toolbox и bridge са различни неща

**Foundry Toolkit** е разширение за VS Code, което може да генерира начален код за
toolbox. **Foundry Toolbox** е управляваната крайна точка на MCP, използвана в този урок.
**MCP bridge** в [урок 5.13](../mcp-foundry-agent-integration/README.md) е
модел от курса, при който вашият собствен код предава MCP инструментите на агент. Вижте
[сравнителната таблица](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
и записите в речника за
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) и
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## Как работи примерът

Всеки пример се състои от две програми:

- A **хостван агент** който предоставя протокола Responses на
  `http://localhost:8088`. Той се свързва с вашия toolbox през MCP чрез токен на
  Microsoft Entra и позволява на модела да избира инструменти.
- Малък **извикващ** който изпраща въпрос към агента. Когато агентът иска
  да изпълни инструмент, който изисква одобрение, извикващият показва името на инструмента и
  аргументите и ви пита `y/N` преди да бъде изпълнено каквото и да било.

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

*Текстово описание:* задавате на извикващия въпрос, а той го изпраща до
хоствания агент. Агентът изброява инструментите на toolbox. Когато моделът избере инструмент,
който изисква одобрение, агентът връща заявка за одобрение, вместо да
го извика. Извикващият показва името на инструмента и аргументите и ви пита за `y`.
Той изпраща отговора ви обратно в същия разговор. Агентът извиква инструмента
само ако сте го одобрили; в противен случай отговаря без инструмента.

| Език | Хостван агент | Извикващ | Проверка за одобрение |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Стъпките за настройка и изпълнение са в [README файла за Python](python/README.md) и в
[README файла за .NET](dotnet/README.md).

## Одобрението е ваша отговорност в кода

В toolbox можете да маркирате инструмент с настройката `require_approval=always`
([Конфигуриране на require_approval инструмент](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Тази настройка представлява **метаданни**. Крайната точка на MCP в toolbox **не блокира**
`tools/call` извикването на този инструмент, така че агентът пак може да го извика, без никой да бъде
попитан. Изречение в системната подкана, като „винаги питай първо“, също не
налага това. Кодът, който изпълнява агента, трябва да спре, да попита
потребителя и да продължи само след отговор „да“. Вижте
[Прилагане на одобрението на инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Рамките за агенти помагат, но те не извършват проверката:

- В Python, `FoundryToolbox` чете `require_approval` метаданните
  на инструмента, когато не зададете `approval_mode`, и превръща извикването на този инструмент в
  `mcp_approval_request`.
- В .NET, `AddFoundryToolboxes` обвива `always` инструментите така, че да генерират
  заявка за одобрение, вместо да се изпълняват.

И двата подхода само **създават** заявката. Някой все пак трябва да я покаже на човек
и да изпрати отговор. В тези примери това е извикващият, а решението
се взема от една малка функция, която можете да тествате:

- Тя одобрява само когато въведете `y` или `yes`.
- Тя **отказва** всичко останало, включително празен ред.
- Тя **отказва** когато няма кого да попита (например, когато входът се подава по канал или
  програмата се изпълнява в CI).
- Тя **отказва** заявка, която не е получила, или заявка с липсващо име на инструмент или
  аргументи, които не са JSON обект.
- Тя изпраща отговора като `mcp_approval_response` съответстващия
  `approval_request_id`, в същия разговор (`previous_response_id`).

Python (`approval.py`, съкратен вариант; пълната версия също отпечатва причината за отказа):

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
> **Не изключвайте съхранението на отговорите.** Хостваният агент запазва всяка чакаща заявка за одобрение,
> за да може да съпостави отговора ви с нея. Ако извикващият изпрати
> `"store": false`, хостът на Python не запазва това състояние и вашето
> `mcp_approval_response` не може да бъде съпоставено. Примерите никога не задават `store`.

Learn препоръчва да използвате `require_approval: never` освен ако средата ви за изпълнение не може да спре,
получи отговор и продължи. Тези примери могат, затова запазват
`always`. Сравнете това с другите материали на курса за одобрение:

- Указанията за одобрение в [Добавяне на LLM към вашия клиент](../../03-GettingStarted/03-llm-client/README.md).
- Типизираното одобрение в`yes` урок [5.13](../mcp-foundry-agent-integration/README.md).
- [Одобрението е отговорност на вашия агент](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  в урок 3.16.
- Модулът за [сигурност](../../02-Security/README.md).

## Закачане към версия на toolbox

Всяка промяна в toolbox създава нова, неизменяема **версия**
([Управление на версиите на toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Първата версия става `default_version`на toolbox. По-новите версии не
достигат до агентите, докато не
[зададете една от тях като версия по подразбиране](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Toolbox има две крайни точки
([Получаване на крайната точка на MCP за toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Роля | Крайна точка | Поведение |
| --- | --- | --- |
| Потребител | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Винаги предоставя текущата `default_version` |
| Разработчик | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Предоставя точно тази версия |

Изберете подходящата
([Изберете крайната точка на toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Следване на версията по подразбиране** (крайна точка за потребители). Промяната на версията по подразбиране променя
  инструментите на агента ви без повторно разгръщане. И двата примера правят това по подразбиране.
- **Закачане към версия** (крайна точка за разработчици). Агентът ви запазва същите инструменти
  докато не промените конфигурацията му. Използвайте това, за да изпробвате версия, преди да
  я зададете по подразбиране, или да въвеждате промените постепенно за отделните агенти.

В примера на Python закачете версия, като зададете `TOOLBOX_ENDPOINT` на
крайната точка за разработчици; тя има приоритет пред `TOOLBOX_NAME`. Примерът на .NET
използва `AddFoundryToolboxes` с име на toolbox, което се свързва с крайната точка за потребители
и следва версията по подразбиране.

## Намиране на инструменти в голям toolbox

Когато toolbox съдържа много инструменти, изпращането на всички техни описания до модела
хаби контекст и увеличава вероятността от грешен избор.
[Търсенето на инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
решава този проблем. Добавете `{"type": "toolbox_search"}` към toolbox или изберете **Търсене
на инструменти** в Foundry Toolkit. След това `tools/list` скрива инструментите на toolbox и
вместо тях предоставя два помощни инструмента
([Как работи търсенето на инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` получава естественоезикова `query` заявка и незадължителен `limit`
  (брой (по подразбиране 5, максимум 10)) и връща най-подходящите дефиниции на инструменти,
  подредени по BM25.
- `call_tool` изпълнява намерен инструмент по име.

Learn препоръчва търсене на инструменти, когато toolbox съдържа над 10–15 инструмента. За да направите
важните инструменти лесни за намиране, задайте `pin` или `additional_search_text` за инструмент
([Прецизно настройване на откриването на инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Одобрението важи и тук: проверката на извикващия показва **истинското** име на инструмента и
аргументите в заявката за одобрение, затова ги прочетете внимателно, преди да одобрите
`call_tool` заявка. За използване на търсенето на инструменти в примерите не са нужни промени в кода.

## Удостоверяване от името на потребителя

Вашият агент винаги се удостоверява пред toolbox със собствената си идентичност в Entra (с вашите
учетни данни на разработчик при локално изпълнение). Някои последващи инструменти също трябва да
знаят **кой потребител** прави заявката, например за да четат само пощата или
файловете на този потребител. Настройвате това в **връзката на проекта**, за инструмента,
а не в кода на агента ([Конфигуриране на делегиране на потребител в Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Изберете тип удостоверяване за връзката
([Избор на тип удостоверяване](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Тип удостоверяване | Кой действа | Бележки |
| --- | --- | --- |
| `UserEntraToken` | Foundry или идентичността на агента от името на потребителя | Използва контекста на потребителя от входящата заявка към агента |
| `AgentOnBehalfOfUser` (**Предварителна версия**) | Идентичността на агента от името на потребителя | Изисква схемата на крайната точка `AgentBlueprint` endpoint |
| `OAuth2` | Потребителят се удостоверява пред инструмента по време на разговора | Потребителят изпълнява отделно съгласие за OAuth |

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
заявката до хоствания агент. Агентът извиква toolbox със собствения си токен и
идентификатора на извикването от заявката. Toolbox търси връзката на инструмента, получава
делегиран токен за този потребител и извиква последващия инструмент. Инструментът връща
само данните, които този потребител има право да вижда.

Имайте предвид следните правила:

- Интеграциите с хостван агент предават идентификатора на извикването от заявката към toolbox вместо
  вас (в `x-agent-foundry-call-id` заглавката). Никога не задавайте този идентификатор с твърдо кодирана стойност и не го използвайте повторно
  от друга заявка.
- [Инструментите на OpenAPI не поддържат прехвърляне на OAuth идентичност](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  дори в toolbox. За тях използвайте анонимно удостоверяване, удостоверяване с ключ или управлявана идентичност
  .
- Тествайте с двама различни потребители и потвърдете, че всеки вижда само собствените си данни.
  Не записвайте токени или връзки за съгласие в регистрационните файлове.

За понятията вижте
[Опции за делегиране на потребител](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
и
[Свързване на агента с toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Функции в предварителна версия

Тези функции на toolbox са в **предварителна версия**. . Те може да се променят и да не са
налични във всички региони:

- **Умения** (**Предварителен преглед**):
  [Умения](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Управлявани конектори** (**Предварителен преглед**): управлявани MCP сървъри, задвижвани от
  [пространства от имена на конектори](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Продължителни задачи** (**Предварителен преглед**):
  [Продължителни операции](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn свързва тази функция със спецификацията на MCP `2025-11-25`. Този курс
  не го е тествал спрямо `2026-07-28`; вижте
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** удостоверяване (**Предварителен преглед**): вижте
  [Влезте от името на потребителя](#sign-in-on-the-users-behalf).

Примерите не зависят от функции в състояние на предварителен преглед.

## Изпълнение на примерите

1. Създайте или използвайте повторно набор от инструменти с поне един инструмент. За да видите как работи проверката за одобрение,
   маркирайте един инструмент като `require_approval=always`. Следвайте инструкциите в
   [Получаване на крайна точка на набора от инструменти](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   в урок 3.16.
2. Следвайте инструкциите в [README за Python](python/README.md) или
   [README за .NET](dotnet/README.md) за настройка на `.env`, стартирайте агента и изпълнете
   извикващия код.
3. Задайте въпрос, за който е необходим инструментът за одобрение. Отговорете `n` първо и потвърдете, че
   инструментът не се изпълнява. След това попитайте отново и отговорете `y`.
4. Изпълнете офлайн тестовете. Те проверяват правилата за одобрение без Azure.

## Други езици

Microsoft поддържа интеграции с набори от инструменти само за **Python и .NET** , така че този
урок не включва примери за TypeScript, Java или Rust. За друг език
би бил необходим обикновен MCP Streamable HTTP клиент, собствено влизане в Entra за
`https://ai.azure.com/.default`, както и собствена реализация на договора за изпълнение на
хоствания агент
([Използване на набор от инструменти с хостван агент](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Планират се примери за други езици. Те очакват тестване спрямо
спецификацията на MCP `2026-07-28`; следете напредъка в
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Почистване след приключване

Изтрийте създаденото, за да спрете да плащате за него. Използвайте
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` версия 1.25 или по-нова с разширението `microsoft.foundry` разширение):

1. Спрете локалния агент (Ctrl+C) и изтрийте своя `.env`
   файл. Ако сте стартирали хоста за Python, можете също да изтриете локалната му папка със състоянието
   (`~/.agentserver/state_stores`, или папката в `AGENTSERVER_STATE_ROOT`).
2. Изтрийте набора от инструменти. След това крайната му точка ще спре да работи:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Ако наборът от инструменти е деклариран във вашия `azure.yaml`, `azd deploy --all`
   го създава отново; премахнете го и от `azure.yaml` .
3. Изтрийте всички връзки, създадени само за този урок:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Ако `azd` сте създали проекта Foundry за този урок, изпълнете `azd down` от
   тази папка. Това окончателно изтрива групата ресурси на проекта и
   всичко в нея, затова не го изпълнявайте за споделен проект. Ако сте избрали
   съществуващ **проект** , `azd down` оставя проекта, неговата група ресурси
   и всички разположени от вас хоствани агенти на място; изтрийте отделно онези, които вече не са ви нужни
   поотделно (например в портала Foundry).
5. Ако сте създали група ресурси само за този урок, можете вместо това да я изтриете в
   портала на Azure.

Вижте [Почистване на ресурси](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Отстраняване на неизправности

| Симптом | Какво да проверите |
| --- | --- |
| Агентът излиза с грешка за липсваща настройка | Копирайте `.env.example` в `.env` и попълнете всяка стойност. |
| HTTP 401 или 403 от набора от инструменти | Влезте отново с `az login`и проверете ролята си в проекта. Вижте [Удостоверяване на агента към набора от инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Агентът се стартира, но няма инструменти | Проверете `TOOLBOX_NAME` и се уверете, че версията по подразбиране съдържа инструменти. Вижте [Отстраняване на неизправности във връзката](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Не се появява подкана за одобрение | Инструментът не е маркиран като `require_approval=always` във версията, която използва агентът ви. Проверете версията или я задайте изрично. |
| Отговорът за одобрение е отхвърлен | Извикващият код е изпратил отговора в нов разговор или съхранението е било изключено. Изпратете го с `previous_response_id` и не задавайте `store` на `false`. |
| Извикващият код отказва, без да попита | Входът не е интерактивен (пренасочен вход или CI). Стартирайте извикващия код в терминал. |
| Всичко останало | Вижте [отстраняване на неизправности в урок 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) и [Отстраняване на неизправности](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Никога не включвайте токени в заявките за поддръжка. |

## Проверка на разбирането

1. Инструментът е маркиран като `require_approval=always`. Какво предотвратява извикване без одобрение?
   *Вашият код: извикващият код пита потребителя и одобрява само при изрично съгласие.
   Крайната точка на набора от инструменти не блокира извикването.*
2. Извикващият ви код се изпълнява в CI без терминал. Какво трябва да направи проверката за одобрение?
   *Да откаже извикването.*
3. Създали сте версия 3 на набор от инструменти, но агентите продължават да използват версия 2. Защо?
   *Версия 3 не е зададена като версия по подразбиране. Задайте я по подразбиране или фиксирайте агентите към
   крайната точка за разработчици на версия 3.*
4. Кога трябва да включите търсенето на инструменти? *Когато наборът от инструменти съдържа много инструменти (Научете повече
   препоръчва над 10–15 инструмента).*

## Обобщение и следваща стъпка

Стартирахте хостван агент, който получава инструментите си от набор от инструменти във Foundry, и
добавихте проверка за одобрение в собствения си код, тъй като наборът от инструменти не я налага
`require_approval`. Освен това научихте как да фиксирате версии, да търсите в големи набори от инструменти,
и да влизате от името на потребител. Не забравяйте да [почистите ресурсите](#clean-up-when-you-finish),
и след това да се върнете към [общия преглед на разширените теми](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->