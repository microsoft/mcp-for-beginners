# Створіть розміщеного агента за допомогою Foundry Toolbox

**Необов’язково — потрібна хмара.** Цей урок не входить до безкоштовного курсу для початківців.

**Етап 5 · Просунутий рівень · Необов’язково.** **Орієнтовний час:** 60–90 хвилин,
без урахування розгортання хмарних ресурсів. **Попередні вимоги:**
[Що таке Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(урок 3.16) і
[Інтеграція MCP з агентами Foundry](../mcp-foundry-agent-integration/README.md)
(урок 5.13).

> [!WARNING]
> **Потрібні платні ресурси (Azure).** Вам знадобиться підписка Azure,
> [проєкт](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> Microsoft Foundry із toolbox і розгорнутою моделлю. Ці ресурси можуть коштувати грошей,
> поки вони існують. Пропустіть цей урок, якщо проходите безкоштовний курс для
> початківців; від нього не залежать жодні наступні уроки курсу. Після завершення виконайте
> [Очищення ресурсів після завершення](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> У цьому уроці використовується [специфікація MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Застереження щодо розміщеного кінцевого вузла:** Ця ціль стосується локального коду й
інструментів цього курсу, а не розміщеної служби Microsoft. У цьому уроці не підтверджується, яку версію MCP
використовує кінцевий вузол розміщеного Foundry Toolbox, і в межах курсу цей кінцевий вузол не
тестували на сумісність із `2026-07-28`. У наведених прикладах toolbox викликається
через бібліотеки агентів Microsoft, тож вони не виводять версію протоколу.
Перш ніж покладатися на будь-яку `2026-07-28` поведінку, перевірте
[документацію Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
і запустіть
[скрипт зі списком із уроку 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
який виводить версію, узгоджену вашим toolbox. Відстежуйте прогрес у розділі
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Чого ви навчитеся

Після цього уроку ви зможете:

- Запустити розміщеного агента на Python або .NET, який отримує інструменти з
  toolbox.
- Показати, що `require_approval=always` сам по собі не зупиняє виклик інструмента, і
  додати перевірку підтвердження на боці викликача, яка спершу запитує користувача.
- Закріпити агента за певною версією toolbox і пояснити, як працює просування версії.
- Пояснити, коли для великого toolbox слід увімкнути пошук інструментів.
- Описати, як toolbox автентифікується в інструменті нижчого рівня від імені користувача.

## Toolkit, Toolbox і міст — це різні речі

**Foundry Toolkit** — це розширення VS Code, яке може створювати стартовий код для
toolbox. **Foundry Toolbox** — це керований кінцевий вузол MCP, який використовується в цьому уроці. А
**міст MCP** з [уроку 5.13](../mcp-foundry-agent-integration/README.md) — це
шаблон курсу, за якого власний код передає інструменти MCP агенту. Див. таблицю
[порівняння](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
та глосарні статті про
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) і
[міст MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Як влаштований приклад

Кожен приклад складається з двох програм:

- А **розміщений агент** який надає протокол Responses за адресою
  `http://localhost:8088`. Він підключається до вашого toolbox через MCP за допомогою токена
  Microsoft Entra і дозволяє моделі вибирати інструменти.
- Невеликий **викликач** який надсилає агенту запитання. Коли агент хоче
  запустити інструмент, що потребує підтвердження, викликач показує назву інструмента й
  аргументи та запитує вас `y/N` перш ніж щось запустити.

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

*Текстовий опис:* ви ставите викликачу запитання, а викликач надсилає його
розміщеному агенту. Агент отримує список інструментів toolbox. Коли модель вибирає
інструмент, що потребує підтвердження, агент повертає запит на підтвердження замість
його виклику. Викликач показує вам назву інструмента й аргументи та запитує `y`.
Вашу відповідь надсилають назад у тому самому діалозі. Агент викликає інструмент
лише якщо ви підтвердили; інакше відповідає без нього.

| Мова | Розміщений агент | Викликач | Перевірка підтвердження |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Інструкції з налаштування та запуску наведено у файлі [README для Python](python/README.md) і
[README для .NET](dotnet/README.md).

## Підтвердження — це ваше завдання

У toolbox можна позначити інструмент як `require_approval=always`
([Налаштувати require_approval для інструмента](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Цей параметр є **метаданими**. Кінцевий вузол MCP у toolbox **не блокує**
`tools/call` виклик цього інструмента, тож агент усе одно може викликати його без підтвердження. Фраза
в системному запиті, як-от «завжди спершу запитуй», теж нічого не
забезпечує. Код, який запускає агента, має призупинити його, запитати
користувача й відновити роботу лише після відповіді «так». Див.
[Примусове підтвердження виклику інструмента](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Інфраструктури агентів допомагають, але самі по собі не виконують перевірку:

- У Python `FoundryToolbox` зчитує `require_approval` метадані
  інструмента, якщо ви не задаєте `approval_mode`, і перетворює виклик цього інструмента на
  `mcp_approval_request`.
- У .NET `AddFoundryToolboxes` обгортає `always` інструменти так, щоб вони створювали
  запит на підтвердження замість запуску.

Обидва варіанти лише **створюють** запит. Хтось усе ще має показати його людині
й надіслати відповідь. У цих прикладах це робить викликач, а рішення
ухвалює одна невелика функція, яку можна протестувати:

- Вона підтверджує виклик лише тоді, коли ви вводите `y` або `yes`.
- Вона **відхиляє** будь-який інший ввід, зокрема порожній рядок.
- Вона **відхиляє** виклик, коли нікого немає, щоб запитати (наприклад, якщо ввід передається через конвеєр або
  програма виконується в CI).
- Вона **відхиляє** запит, який вона не отримувала, або запит без назви інструмента чи з
  аргументами, які не є об’єктом JSON.
- Вона надсилає відповідь як `mcp_approval_response` із відповідним
  `approval_request_id`, у тому самому діалозі (`previous_response_id`).

Python (`approval.py`, скорочено; повна версія також виводить причину відхилення):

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

.NET (`ApprovalGate.cs`) дотримується тих самих правил у `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Не вимикайте збереження відповідей.** Розміщений агент зберігає кожен запит на
> підтвердження, щоб зіставити з ним вашу відповідь. Якщо викликач надсилає
> `"store": false`, хост Python не зберігає цей стан, і ваш
> `mcp_approval_response` неможливо зіставити із запитом. У прикладах ніколи не задається `store`.

У документації Learn рекомендується використовувати `require_approval: never` якщо лише середовище виконання не вміє призупинятися,
отримувати відповідь і відновлювати роботу. Ці приклади це вміють, тому в них зберігається
`always`. Порівняйте це з іншими матеріалами курсу про підтвердження:

- Рекомендації щодо підтвердження в розділі [Додайте LLM до клієнта](../../03-GettingStarted/03-llm-client/README.md).
- Типізоване підтвердження`yes` у [уроці 5.13](../mcp-foundry-agent-integration/README.md).
- [Підтвердження — завдання вашого агента](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  в уроці 3.16.
- Модуль [безпеки](../../02-Security/README.md).

## Закріплення версії toolbox

Кожна зміна в toolbox створює нову незмінну **версію**
([Керування версіями toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Перша версія стає `default_version`toolbox. Пізніші версії не
стають доступними агентам, доки ви не
[призначите одну з них версією за замовчуванням](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

У toolbox є два кінцеві вузли
([Отримання кінцевого вузла MCP toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Роль | Кінцевий вузол | Поведінка |
| --- | --- | --- |
| Споживач | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Завжди надає поточну `default_version` |
| Розробник | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Надає саме цю версію |

Виберіть відповідний варіант
([Виберіть кінцевий вузол toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Використовувати версію за замовчуванням** (кінцевий вузол споживача). Просування нової версії змінює
  інструменти вашого агента без повторного розгортання. За замовчуванням так працюють обидва приклади.
- **Закріпити версію** (кінцевий вузол розробника). Ваш агент зберігатиме той самий набір інструментів
  доки ви не зміните його конфігурацію. Використовуйте цей варіант, щоб протестувати версію, перш ніж
  просувати її, або щоб розгортати зміни поступово, для одного агента за раз.

У прикладі Python закріпіть версію, задавши `TOOLBOX_ENDPOINT` як
кінцевий вузол розробника; він має пріоритет над `TOOLBOX_NAME`. У прикладі .NET
використовується `AddFoundryToolboxes` з назвою toolbox, що підключається до кінцевого вузла
споживача й використовує версію за замовчуванням.

## Пошук інструментів у великому toolbox

Коли toolbox містить багато інструментів, передавання моделі описів усіх інструментів
марнує контекст і підвищує ймовірність неправильного вибору.
[Пошук інструментів](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
розв’язує цю проблему. Додайте `{"type": "toolbox_search"}` до toolbox або виберіть параметр **Пошук
інструментів** у Foundry Toolkit. Тоді `tools/list` приховує інструменти toolbox і
натомість повертає два допоміжні інструменти
([Як працює пошук інструментів](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` приймає природномовний `query` запит і необов’язковий параметр `limit`
  (за замовчуванням — 5, максимум — 10) та повертає визначення інструментів, які найкраще відповідають запиту,
  відсортовані за BM25.
- `call_tool` запускає знайдений інструмент за назвою.

У документації Learn пошук інструментів рекомендується, якщо toolbox містить понад 10–15 інструментів. Щоб
важливі інструменти було легше знаходити, задайте `pin` або `additional_search_text` для інструмента
([Налаштування пошуку інструментів](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Підтвердження все одно застосовується: перевірка викликача бачить **справжню** назву інструмента й
аргументи в запиті на підтвердження, тож уважно прочитайте їх, перш ніж підтверджувати
`call_tool` запит. Щоб скористатися пошуком інструментів, у прикладах не потрібно змінювати код.

## Автентифікація від імені користувача

Ваш агент завжди автентифікується в toolbox за допомогою власного посвідчення Entra (ваші
облікові дані розробника під час локального запуску). Деяким інструментам нижчого рівня також потрібно
знати, **який користувач** надсилає запит, наприклад, щоб читати лише пошту або
файли цього користувача. Це налаштовується в **підключенні проєкту**, інструмента,
а не в коді агента ([Налаштування делегування користувача Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Виберіть тип автентифікації для підключення
([Вибір типу автентифікації](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Тип автентифікації | Хто діє | Примітки |
| --- | --- | --- |
| `UserEntraToken` | Foundry або агент, від імені користувача | Використовує контекст користувача з вхідного запиту до агента |
| `AgentOnBehalfOfUser` (**Попередня версія**) | Агент, від імені користувача | Потрібна схема кінцевого вузла `AgentBlueprint` endpoint |
| `OAuth2` | Користувач входить в інструмент під час діалогу | Користувач окремо надає згоду OAuth |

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

*Текстовий опис:* користувач входить у клієнтську програму, яка надсилає
запит розміщеному агенту. Агент викликає toolbox із власним токеном і
ідентифікатором виклику запиту. Toolbox знаходить підключення інструмента, отримує
делегований токен цього користувача й викликає інструмент нижчого рівня. Інструмент повертає
лише дані, які цей користувач має право бачити.

Пам’ятайте про такі правила:

- Інтеграції з розміщеним агентом передають toolbox ідентифікатор виклику запиту, щоб
  він (передав його в `x-agent-foundry-call-id` заголовку). Ніколи не прописуйте його безпосередньо в коді й не використовуйте повторно
  для іншого запиту.
- [Інструменти OpenAPI не підтримують передавання посвідчення OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  навіть у toolbox. Для них використовуйте анонімну автентифікацію, автентифікацію за ключем або кероване посвідчення.
  Перевірте роботу з двома різними користувачами й переконайтеся, що кожен бачить лише власні дані.
- Не записуйте токени чи посилання для надання згоди.
  Щоб дізнатися про поняття, див.

Варіанти делегування користувача
[та](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
Підключення агента до toolbox
[Попередні версії функцій](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Функції toolbox, описані тут, мають статус

попередньої версії **. Вони можуть змінитися й бути**. недоступними в деяких регіонах:
Підтримка може відрізнятися залежно від регіону.

- **Навички** (**Попередня версія**):
  [Навички](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Керовані конектори** (**Попередня версія**): керовані сервери MCP на основі
  [просторів імен конекторів](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Тривалі завдання** (**Попередня версія**):
  [Тривалі операції](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Урок пов’язує цю функцію зі специфікацією MCP `2025-11-25`. У цьому курсі
  не перевіряли її на відповідність `2026-07-28`; див.
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** автентифікація (**Попередня версія**): див.
  [Увійдіть від імені користувача](#sign-in-on-the-users-behalf).

Приклади не залежать від функцій у попередній версії.

## Запуск прикладів

1. Створіть або повторно використайте тулбокс принаймні з одним інструментом. Щоб перевірити, чи працює перевірка підтвердження,
   позначте один інструмент `require_approval=always`. Дотримуйтеся вказівок
   [Отримайте кінцеву точку тулбокса](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   з уроку 3.16.
2. Дотримуйтеся вказівок із файлу [Python README](python/README.md) або з файлу
   [.NET README](dotnet/README.md) для налаштування `.env`, запустіть агента й виконайте
   клієнт.
3. Поставте запитання, для якого потрібен інструмент підтвердження. Спочатку дайте `n` відповідь і переконайтеся, що
   інструмент не запускається. Потім запитайте ще раз і дайте відповідь `y`.
4. Запустіть офлайн-тести. Вони перевіряють правила підтвердження без Azure.

## Інші мови

Microsoft підтримує інтеграції з тулбоксом лише для **Python і .NET** тому в цьому
уроці немає прикладів для TypeScript, Java чи Rust. Для іншої мови
знадобиться простий клієнт MCP Streamable HTTP, власний вхід Entra для
`https://ai.azure.com/.default`і власна реалізація
контракту середовища виконання розміщеного агента
([Використання тулбокса з розміщеним агентом](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Приклади для інших мов заплановано. Очікується їх перевірка на відповідність
специфікації MCP `2026-07-28`; стежте за перебігом у
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Очищення після завершення

Видаліть створені ресурси, щоб припинити платити за них. Скористайтеся
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` версії 1.25 або новішої з `microsoft.foundry` розширенням):

1. Зупиніть локального агента (Ctrl+C) і видаліть свій `.env`
   файл. Якщо ви запускали хост Python, можна також видалити його локальну папку стану
   (`~/.agentserver/state_stores`, або папку в `AGENTSERVER_STATE_ROOT`).
2. Видаліть тулбокс. Після цього його кінцева точка перестане працювати:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Якщо тулбокс оголошено у вашому `azure.yaml`, `azd deploy --all`
   створить його знову; видаліть його також із `azure.yaml` також.
3. Видаліть усі підключення, створені лише для цього уроку:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Якщо `azd` ви створили проєкт Foundry для цього уроку, виконайте `azd down` з
   цієї папки. Це назавжди видаляє групу ресурсів проєкту та
   все в ній, тому не виконуйте цю команду для спільного проєкту. Якщо ви вибрали
   наявний **проєкт,** залишає `azd down` проєкт і його групу ресурсів
   та будь-якого розгорнутого розміщеного агента; видаліть ті ресурси, які вам більше не потрібні
   окремо (наприклад, на порталі Foundry).
5. Якщо ви створили групу ресурсів лише для цього уроку, її можна видалити на
   порталі Azure.

Див. [Очищення ресурсів](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Усунення несправностей

| Ознака | Що перевірити |
| --- | --- |
| Агент завершує роботу з помилкою про відсутній параметр | Скопіюйте `.env.example` до `.env` й заповніть усі значення. |
| Помилка HTTP 401 або 403 від тулбокса | Увійдіть знову за допомогою `az login`і перевірте свою роль у проєкті. Див. [Автентифікація агента для доступу до тулбокса](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Агент запускається, але не має інструментів | Перевірте `TOOLBOX_NAME` і переконайтеся, що типова версія має інструменти. Див. [Усунення несправностей із підключенням](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Запит на підтвердження не з’являється | Інструмент не позначено `require_approval=always` у версії, яку використовує агент. Перевірте версію або закріпіть її. |
| Відповідь на запит підтвердження відхилено | Клієнт надіслав відповідь у новій розмові або сховище було вимкнено. Надішліть її за допомогою `previous_response_id` і не встановлюйте `store` на `false`. |
| Клієнт відмовляє без запиту | Введення не є інтерактивним (перенаправлено або виконується в CI). Запустіть клієнт у терміналі. |
| Інші проблеми | Див. [розділ усунення несправностей уроку 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) та [Усунення несправностей](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Ніколи не додавайте токени до запитів у службу підтримки. |

## Перевірте свої знання

1. Інструмент позначено `require_approval=always`. Що зупиняє несхвалений виклик?
   *Ваш код: клієнт запитує користувача, і лише явна відповідь «так» схвалює виклик.
   Кінцева точка тулбокса не блокує виклик.*
2. Ваш клієнт запускається в CI без термінала. Що має робити перевірка підтвердження?
   *Відхилити виклик.*
3. Ви створили версію 3 тулбокса, але агенти досі використовують версію 2. Чому?
   *Версію 3 не встановлено як типову. Зробіть її типовою або закріпіть агентів за
   кінцевою точкою розробника версії 3.*
4. Коли слід увімкнути пошук інструментів? *Коли тулбокс містить багато інструментів (Learn
   рекомендує понад 10–15).*

## Підсумок і наступний крок

Ви запустили розміщеного агента, який отримує інструменти з тулбокса Foundry, і
додали перевірку підтвердження у власному коді, оскільки тулбокс не забезпечує її
`require_approval`. Ви також дізналися, як закріплювати версії, шукати у великих тулбоксах,
і входити від імені користувача. Не забудьте [очистити ресурси](#clean-up-when-you-finish),
а потім повернутися до [огляду розділу «Додаткові теми»](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->