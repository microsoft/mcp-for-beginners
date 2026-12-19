# Создание размещенного агента с Foundry Toolbox

**Необязательно — требуется облако.** Этот урок не входит в бесплатный вводный курс.

**Этап 5 · Продвинутый уровень · Необязательно.** **Примерное время:** 60–90 минут,
без учета подготовки облачных ресурсов. **Предварительное условие:**
[Что такое Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(урок 3.16) и
[Интеграция MCP с агентами Foundry](../mcp-foundry-agent-integration/README.md)
(урок 5.13).

> [!WARNING]
> **Требуются платные ресурсы Azure (платные ресурсы).** Вам потребуются подписка Azure, проект
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> с toolbox и развернутая модель. Эти ресурсы могут быть платными, пока
> они существуют. Если вы проходите бесплатный вводный курс, пропустите этот
> урок: дальнейшие материалы курса от него не зависят. По завершении выполните
> [Очистка ресурсов по завершении](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> В этом уроке используется [спецификация MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Оговорка о размещенном endpoint:** Эта цель применима к локальному коду и
инструментам курса, а не к размещенной службе Microsoft. В уроке не указано, какую
версию MCP поддерживает размещенный endpoint Foundry Toolbox; курс не
проверял этот endpoint на соответствие `2026-07-28`.
через библиотеки агентов Microsoft, поэтому они не выводят версию протокола.
Прежде чем полагаться на какое-либо `2026-07-28` поведение, ознакомьтесь с
[документацией Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
и запустите
[скрипт списка из урока 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
— он выводит версию, которую согласует ваш toolbox. Отслеживайте прогресс в разделе
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Чему вы научитесь

К концу урока вы сможете:

- Запустить размещенного агента на Python или .NET, который получает инструменты из
  toolbox.
- Показать, что `require_approval=always` само по себе не блокирует вызов инструмента, и
  добавить проверку согласия на стороне вызывающего кода, которая сначала спрашивает пользователя.
- Закрепить за агентом одну версию toolbox и объяснить, как работает продвижение версии.
- Объяснить, когда для большого toolbox следует включить поиск инструментов.
- Описать, как toolbox выполняет вход в последующий инструмент от имени пользователя.

## Toolkit, Toolbox и мост — разные вещи

**Foundry Toolkit** — это расширение VS Code, которое может создавать стартовый код для
toolbox. **Foundry Toolbox** — это управляемый endpoint MCP, используемый в этом уроке.
**Мост MCP** из [урока 5.13](../mcp-foundry-agent-integration/README.md) — это
шаблон курса, в котором ваш собственный код передает инструменты MCP агенту. См. раздел
[сравнительная таблица](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
и статьи глоссария о
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) и
[мосте MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Как устроен пример

В каждом примере есть две программы:

- А **размещенный агент** который предоставляет протокол Responses на
  `http://localhost:8088`. Он подключается к вашему toolbox по MCP с помощью токена
  Microsoft Entra и позволяет модели выбирать инструменты.
- Небольшой **вызывающий клиент** который отправляет агенту вопрос. Когда агент хочет
  запустить инструмент, требующий согласия, клиент показывает название инструмента и
  аргументы и спрашивает вас `y/N` до запуска.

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

*Текстовое описание:* вы задаете клиенту вопрос, а клиент отправляет его
размещенному агенту. Агент перечисляет инструменты toolbox. Когда модель выбирает
инструмент, требующий согласия, агент возвращает запрос на согласие вместо того, чтобы
вызвать его. Клиент показывает название инструмента и аргументы и спрашивает `y`.
Ваш ответ отправляется обратно в рамках того же диалога. Агент вызывает инструмент
только если вы дали согласие; в противном случае он отвечает без инструмента.

| Язык | Размещенный агент | Вызывающий клиент | Проверка согласия |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Инструкции по настройке и запуску находятся в файле [README для Python](python/README.md) и в файле
[README для .NET](dotnet/README.md).

## Согласие — задача вашего кода

В toolbox инструменту можно задать `require_approval=always`
([Настроить require_approval для инструмента](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Этот параметр — **метаданные**. Endpoint MCP toolbox **не блокирует**
`tools/call` вызов этого инструмента, поэтому агент все равно может вызвать его, не
спрашивая разрешения. Фраза в системном запросе вроде «всегда сначала спрашивай» также
ничего не гарантирует. Код, запускающий агента, должен приостановить выполнение, спросить
пользователя и продолжить только после утвердительного ответа. См. раздел
[Обеспечение согласия на вызов инструментов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Платформы агентов помогают, но сами по себе не выполняют проверку:

- В Python `FoundryToolbox` считывает метаданные инструмента, если вы не задаете `require_approval` метаданные
  вручную, и превращает вызов этого инструмента в `approval_mode`, если вы не задали
  `mcp_approval_request`.
- В .NET `AddFoundryToolboxes` оборачивает `always` инструменты так, чтобы они формировали
  запрос на согласие, а не запускались.

Обе платформы только **создают** запрос. Кто-то все равно должен показать его человеку
и отправить ответ обратно. В этих примерах это делает вызывающий клиент, а решение
принимает одна небольшая функция, которую можно протестировать:

- Она одобряет запрос, только если вы вводите `y` или `yes`.
- Она **отклоняет** любой другой ввод, включая пустую строку.
- Она **отклоняет** запрос, если спросить некого (например, если ввод передан через конвейер или
  программа выполняется в CI).
- Она **отклоняет** запрос, который не получала, а также запрос без названия инструмента или
  с аргументами, не являющимися объектом JSON.
- Она отправляет ответ как `mcp_approval_response` с соответствующим
  `approval_request_id`, в рамках того же диалога (`previous_response_id`).

Python (`approval.py`, сокращенный вариант; полная версия также выводит причину отказа):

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

.NET (`ApprovalGate.cs`) следует тем же правилам в `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Не отключайте хранение ответов.** Размещенный агент сохраняет каждый ожидающий запрос
> на согласие, чтобы связать с ним ваш ответ. Если вызывающий клиент отправляет
> `"store": false`, хост Python не сохраняет это состояние, и ваш
> `mcp_approval_response` не удастся сопоставить. В примерах параметр `store`.

В рекомендациях Learn предлагается использовать `require_approval: never` если среда выполнения не умеет приостанавливать выполнение,
получать ответ и возобновлять работу. Эти примеры это умеют, поэтому в них сохраняется
`always`. Сравните это с другими материалами курса о согласии:

- Рекомендации по согласию в уроке [Добавление LLM в клиент](../../03-GettingStarted/03-llm-client/README.md).
- Типизированное согласие на`yes` вызов инструмента в [уроке 5.13](../mcp-foundry-agent-integration/README.md).
- [Согласие — задача вашего агента](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  в уроке 3.16.
- Модуль [по безопасности](../../02-Security/README.md).

## Закрепление версии toolbox

Каждое изменение toolbox создает новую неизменяемую **версию**
([Управление версиями toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Первая версия становится для toolbox `default_version`. Более поздние версии не
становятся доступны агентам, пока вы не
[назначите одну из них версией по умолчанию](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

У toolbox есть два endpoint
([Получение endpoint MCP toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Роль | Endpoint | Поведение |
| --- | --- | --- |
| Потребитель | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Всегда предоставляет текущую `default_version` |
| Разработчик | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Предоставляет именно эту версию |

Выберите подходящий вариант
([Выбор endpoint toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Следовать версии по умолчанию** (endpoint потребителя). Продвижение новой версии изменяет
  инструменты вашего агента без повторного развертывания. По умолчанию оба примера работают так.
- **Закрепить версию** (endpoint разработчика). У вашего агента остается тот же набор инструментов,
  пока вы не измените его конфигурацию. Используйте этот вариант, чтобы проверить версию до ее
  продвижения или развертывать изменения по одному агенту за раз.

В примере на Python закрепите версию, задав `TOOLBOX_ENDPOINT` для
endpoint разработчика; он имеет приоритет над `TOOLBOX_NAME`. В примере на .NET
используется `AddFoundryToolboxes` с именем toolbox; этот вариант подключается к endpoint потребителя
и следует версии по умолчанию.

## Поиск инструментов в большом toolbox

Если в toolbox много инструментов, отправка модели описаний всех этих инструментов
расходует контекст и повышает вероятность неверного выбора.
[Поиск инструментов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
решает эту проблему. Добавьте `{"type": "toolbox_search"}` в toolbox или выберите параметр **Поиск
инструментов** в Foundry Toolkit. Тогда `tools/list` скрывает инструменты toolbox и
вместо них возвращает два вспомогательных инструмента
([Как работает поиск инструментов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` принимает запрос на естественном языке `query` и необязательный параметр `limit`
  (по умолчанию 5, максимум 10) и возвращает определения наиболее подходящих инструментов,
  ранжированные с помощью BM25.
- `call_tool` запускает найденный инструмент по имени.

В Learn рекомендуется использовать поиск инструментов, если в toolbox больше 10–15 инструментов. Чтобы важные
инструменты было легко найти, задайте `pin` или `additional_search_text` для инструмента
([Точная настройка поиска инструментов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Согласие по-прежнему требуется: проверка вызывающего клиента видит **реальное** название инструмента и
аргументы в запросе на согласие, поэтому внимательно прочитайте их, прежде чем одобрить
`call_tool` запрос. Для использования поиска инструментов в примерах не нужно менять код.

## Вход от имени пользователя

Ваш агент всегда входит в toolbox с собственной идентификацией Entra (вашими
учетными данными разработчика при локальном запуске). Некоторым последующим инструментам также нужно
знать, **какой пользователь** отправляет запрос, например чтобы читать только почту или
файлы этого пользователя. Настройте это в разделе **подключения проекта**, инструмента,
а не в коде агента ([Настройка делегирования Microsoft Entra пользователю](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Выбор типа аутентификации для подключения
([Выбор типа аутентификации](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Тип аутентификации | От чьего имени выполняется действие | Примечания |
| --- | --- | --- |
| `UserEntraToken` | Foundry или агент от имени пользователя | Используется контекст пользователя из входящего запроса агенту |
| `AgentOnBehalfOfUser` (**Предварительная версия**) | Идентификация агента от имени пользователя | Требуется схема `AgentBlueprint` endpoint |
| `OAuth2` | Пользователь входит в инструмент во время диалога | Пользователь отдельно дает согласие OAuth |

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

*Текстовое описание:* пользователь входит в клиентское приложение, которое отправляет
запрос размещенному агенту. Агент вызывает toolbox с собственным токеном и
идентификатором вызова запроса. Toolbox находит подключение инструмента, получает
делегированный токен этого пользователя и вызывает последующий инструмент. Инструмент возвращает
только данные, которые разрешено видеть этому пользователю.

Помните о следующих правилах:

- Интеграции с размещенным агентом передают toolbox идентификатор вызова из запроса
  за (заголовок `x-agent-foundry-call-id` запроса). Никогда не задавайте его жестко и не используйте повторно
  из другого запроса.
- [Инструменты OpenAPI не поддерживают передачу удостоверения OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  даже в toolbox. Используйте для них анонимную аутентификацию, аутентификацию по ключу или управляемую идентификацию.
  Проверьте работу с двумя разными пользователями и убедитесь, что каждый видит только собственные данные.
- Не записывайте в журналы токены и ссылки для предоставления согласия.
  Не журналируйте токены и ссылки для предоставления согласия.

Описание понятий см. в разделах
[Варианты делегирования пользователю](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
и
[Подключение агента к toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Функции предварительной версии

Эти функции toolbox находятся в статусе **предварительной версии**. Они могут измениться и могут быть недоступны
во всех регионах:

- **Навыки** (**Предварительная версия**):
  [Навыки](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Управляемые коннекторы** (**Предварительная версия**): управляемые серверы MCP на базе
  [пространств имён коннекторов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Длительные задачи** (**Предварительная версия**):
  [Длительные операции](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  В Learn эта функция связывается со спецификацией MCP `2025-11-25`. В этом курсе
  не проверялась совместимость со `2026-07-28`; см.
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** аутентификация (**Предварительная версия**): см.
  [Войти от имени пользователя](#sign-in-on-the-users-behalf).

Примеры не зависят от функций в предварительной версии.

## Запуск примеров

1. Создайте набор инструментов или используйте существующий, содержащий хотя бы один инструмент. Чтобы проверить, как работает проверка подтверждения,
   отметьте один инструмент `require_approval=always`. Следуйте инструкциям
   [Получение конечной точки набора инструментов](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   из урока 3.16.
2. Следуйте инструкциям из [README для Python](python/README.md) или
   [README для .NET](dotnet/README.md) для настройки `.env`, запуска агента и выполнения
   вызывающего кода.
3. Задайте вопрос, для ответа на который нужен инструмент подтверждения. Сначала ответьте `n` и убедитесь, что
   инструмент не запускается. Затем задайте вопрос ещё раз и ответьте `y`.
4. Запустите автономные тесты. Они проверяют правила подтверждения без Azure.

## Другие языки

Microsoft поддерживает интеграции набора инструментов только для **Python и .NET** , поэтому в этом
уроке нет примеров на TypeScript, Java или Rust. Для другого языка
понадобится обычный клиент MCP Streamable HTTP, собственный вход в Entra для
`https://ai.azure.com/.default`и собственная реализация контракта среды выполнения
размещённого агента
([Использование набора инструментов с размещённым агентом](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Примеры для других языков появятся позже. Для этого нужно дождаться проверки на соответствие
спецификации MCP `2026-07-28`; следите за ходом работы в
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Очистка после завершения

Удалите созданные ресурсы, чтобы прекратить оплату за них. Используйте
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` версии 1.25 или более поздней и `microsoft.foundry` расширение):

1. Остановите локальный агент (Ctrl+C) и удалите свой `.env`
   файл. Если вы запускали хост Python, можно также удалить его папку локального состояния
   (`~/.agentserver/state_stores`, или папку в `AGENTSERVER_STATE_ROOT`).
2. Удалите набор инструментов. После этого его конечная точка перестанет работать:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Если набор инструментов объявлен в вашем `azure.yaml`, `azd deploy --all`
   создаст его снова; удалите его также из `azure.yaml` .
3. Удалите все подключения, созданные только для этого урока:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Если `azd` вы создали проект Foundry для этого урока, выполните команду `azd down` из
   этой папки. Она безвозвратно удалит группу ресурсов проекта и
   всё её содержимое, поэтому не запускайте её для общего проекта. Если вы выбрали
   уже **существующий** проект, `azd down` оставит проект, его группу ресурсов
   и любого развёрнутого вами размещённого агента на месте; удалите всё, что вам больше не нужно
   отдельно (например, на портале Foundry).
5. Если вы создали группу ресурсов специально для этого урока, вместо этого можно удалить её на
   портале Azure.

См. [Очистка ресурсов](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Устранение неполадок

| Симптом | Что проверить |
| --- | --- |
| Агент завершает работу с ошибкой об отсутствующей настройке | Скопируйте `.env.example` в `.env` и заполните все значения. |
| Ответ HTTP 401 или 403 от набора инструментов | Войдите снова с помощью `az login`, а также проверьте свою роль в проекте. См. [Аутентификация агента для работы с набором инструментов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Агент запускается, но у него нет инструментов | Проверьте `TOOLBOX_NAME` и убедитесь, что версия по умолчанию содержит инструменты. См. [Устранение неполадок подключения](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Подтверждение не запрашивается | Для инструмента не установлен флаг `require_approval=always` в версии, используемой агентом. Проверьте версию или закрепите её. |
| Ответ на запрос подтверждения отклоняется | Вызывающий код отправил ответ в новом разговоре или хранилище было отключено. Отправьте ответ с помощью `previous_response_id` и не задавайте `store` равным `false`. |
| Вызывающий код отклоняет запрос, не задавая вопрос | Ввод не интерактивный (например, перенаправленный ввод или CI). Запустите вызывающий код в терминале. |
| Другая проблема | См. [устранение неполадок в уроке 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) и [Устранение неполадок](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Не включайте токены в запросы в службу поддержки. |

## Проверьте свои знания

1. Для инструмента установлен флаг `require_approval=always`. Что предотвращает неподтверждённый вызов?
   *Ваш код: вызывающий код спрашивает пользователя, и только явное подтверждение разрешает вызов.
   Конечная точка набора инструментов не блокирует вызов.*
2. Вызывающий код работает в CI без терминала. Что должна делать проверка подтверждения?
   *Отклонить вызов.*
3. Вы создали версию 3 набора инструментов, но агенты по-прежнему используют версию 2. Почему?
   *Версия 3 не назначена версией по умолчанию. Назначьте её или закрепите за агентами
   конечную точку разработчика версии 3.*
4. Когда следует включать поиск инструментов? *Когда в наборе инструментов много инструментов (В материалах
   рекомендуется включать его, если инструментов больше 10–15).*

## Итоги и следующий шаг

Вы запустили размещённого агента, который получает инструменты из набора инструментов Foundry, и
добавили проверку подтверждения в собственный код, поскольку набор инструментов не обеспечивает её выполнение
`require_approval`. Вы также узнали, как закреплять версии, искать инструменты в больших наборах и
входить от имени пользователя. Не забудьте [очистить ресурсы](#clean-up-when-you-finish),
а затем вернитесь к [обзору расширенных тем](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->