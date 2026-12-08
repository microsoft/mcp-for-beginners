# Что такое Foundry Toolbox?

**Необязательно — требуется облако.** Этот урок не входит в бесплатный курс для начинающих.

**Уровень:** Средний; необязательно. **Расчётное время:** 15 минут на
практические шаги, если у вас уже есть toolbox; 30–45 минут вместе с
чтением. **Предварительные требования:** [Создать клиента](../02-client/README.md),
[Проверить и отладить сервер](../13-mcp-inspector/README.md), а также
[Toolkit, Toolbox и bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Необязательный путь:** После урока [Проверить и отладить сервер](../13-mcp-inspector/README.md);
затем вернитесь к [учебному плану](../README.md#your-learning-path).

> [!WARNING]
> **Требуется Azure (платные ресурсы).** Вам понадобятся подписка Azure,
> [проект Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> с toolbox и развёрнутая модель. Использование этих ресурсов может быть платным, пока они существуют. Пропустите этот урок, если проходите бесплатный курс
> для начинающих: дальнейшая часть курса от него не зависит.
> Ничего из последующего курса не зависит от этого урока.

<!-- Separate callouts. -->

> В этом уроке используется [спецификация MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Оговорка о размещённой конечной точке:** Эта версия применяется к локальному коду и
инструментам курса, но не к размещённой службе Microsoft. В этом уроке не утверждается, какую версию MCP поддерживает размещённая конечная точка Foundry Toolbox, и курс не
проверял эту конечную точку на совместимость с ней
тестировал эту конечную точку с `2026-07-28`. Прежде чем полагаться на какое-либо `2026-07-28`
поведение, проверьте
[документацию Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
и версию протокола, которую фактически согласует ваш клиент;
[скрипт шага 3](#step-3-list-tools-with-python) выводит её. Отслеживайте прогресс в
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Удалите ресурсы после завершения

В этом уроке выполняется только чтение из toolbox, поэтому ресурсы не создаются. Если вы
создали toolbox или проект специально для этого урока, удалите его после занятий, чтобы
не продолжать платить за него:

1. Удалите токен доступа из оболочки (см. [шаг 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` в PowerShell или `unset TOKEN` в bash.
2. Удалите toolbox с помощью
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` версии 1.25 или новее с `microsoft.foundry` расширением), либо удалите его
   на вкладке Toolboxes в Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   После удаления toolbox его конечная точка перестанет работать.
3. Если вы создали группу ресурсов только для этого урока, удалите эту группу ресурсов
   на портале Azure или выполните команду `azd down` из папки проекта, которая
   её создала. `azd down` безвозвратно удаляет всё в этой группе ресурсов,
   поэтому не запускайте её для общего или существующего проекта. См.
   [Удаление ресурсов](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Чему вы научитесь

К концу этого урока вы сможете:

- Объяснить, что такое toolbox Foundry и какие типы инструментов он может объединять.
- Описать, как агенты подключаются к toolbox.
- Войти с помощью Microsoft Entra ID и вывести список инструментов toolbox через MCP Inspector
  и клиент MCP для Python.
- Объяснить, почему `require_approval=always` само по себе не останавливает вызов инструмента.

## Toolkit, Toolbox и bridge — это разные вещи

**Foundry Toolkit** — это расширение для VS Code. **Foundry Toolbox** — это управляемая конечная точка
MCP в проекте Foundry; именно её мы рассмотрим в этом уроке.
**MCP bridge** из [урока 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
— это шаблон курса, в котором ваш код передаёт инструменты MCP агенту. См.
таблицу [сравнения](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) и
глоссарий [терминов](../../00-Introduction/glossary.md#foundry-toolbox).

## Что такое toolbox?

« [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
» — это тщательно подобранный набор инструментов, который Foundry предоставляет через **одну совместимую с MCP
конечную точку**. Вы создаёте её один раз в проекте Foundry, после чего любой агент или клиент MCP с доступом может обнаруживать инструменты и использовать их. Учётные данные для каждого инструмента хранятся
в подключениях проекта, а не в коде агента.
Учётные данные для каждого инструмента хранятся в подключениях проекта, а не в коде агента.

Каждое изменение toolbox создаёт неизменяемую **версию**. Первая версия
становится `default_version`; последующие версии необходимо активировать, прежде чем агенты
увидят их.

### Типы инструментов, которые можно объединить в toolbox

Согласно [списку поддерживаемых инструментов](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
один toolbox может объединять:

- [серверы MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  в том числе [управляемые серверы MCP на основе пространств имён коннекторов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Предварительная версия**)
- [инструменты OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [инструменты (A2A) для взаимодействия агентов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [поиск в Интернете](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), интерпретатор кода, поиск файлов, браузер
  и автоматизацию, Fabric IQ, Work IQ и инструмент напоминаний
- [поиск инструментов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  добавляющий `tool_search` и `call_tool` вспомогательные средства для больших toolbox
- [навыки](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Предварительная версия**)

Некоторые инструменты агентов нельзя добавить в toolbox, включая
[вызов функций](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Не все типы инструментов доступны в каждом регионе и с каждой моделью.

## Как toolbox подключается к агентам

Toolbox — это сервер MCP, доступный через Streamable HTTP. Вызывающие стороны отправляют
токен носителя Microsoft Entra для области `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Текстовое описание:* агент или клиент MCP отправляет запросы MCP с токеном Entra на одну конечную точку toolbox. Toolbox перенаправляет каждый вызов соответствующему
серверу MCP, инструменту OpenAPI, агенту A2A или встроенному инструменту, используя учётные данные,
хранящиеся в подключениях проекта.
хранящиеся в подключениях проекта.

Распространённые способы подключения:

- **Размещённые агенты** с поддерживаемыми Microsoft интеграциями для
  [Python и .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (см. [размещённые агенты](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** с помощью [Использование Foundry Toolbox с LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Любой клиент MCP**, например MCP Inspector или клиент Python из этого
  урока, чтобы проверить, какие инструменты предоставляет toolbox.

У toolbox есть два [шаблона конечных точек](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Роль | Конечная точка | Назначение |
| --- | --- | --- |
| Пользователь | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Подключение агентов; всегда предоставляет `default_version` |
| Разработчик | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Проверка конкретной версии перед её активацией |

`{project_endpoint}` выглядит так
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Согласование вызовов — задача вашего агента

Для инструмента в toolbox можно включить `require_approval=always`. Конечная точка **не
блокирует вызов** `tools/call` этого инструмента: агент всё равно может вызвать его, не запрашивая разрешения. Код самого агента должен показать пользователю название инструмента и аргументы, дождаться подтверждения и только после этого выполнить вызов. Один лишь системный запрос
не обеспечивает соблюдение этого правила. См.
раздел
Принудительное согласование вызовов инструментов
[инструкции по согласованию вызовов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
и [Добавление LLM в клиент](../03-llm-client/README.md),
а также типизированное согласование`yes` в
[уроке 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Получение списка инструментов не запускает их. Примеры в этом уроке только выводят список инструментов.

## Перед началом

Вам понадобятся:

- Существующий проект Foundry с уже созданным toolbox. Чтобы создать toolbox, следуйте инструкциям в разделе
  [Создание и управление toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  или в [кратком руководстве по toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Роль **Foundry User** в проекте
  ([предварительные требования](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Интерфейс командной строки [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  с выполненным входом `az login` в клиент, которому принадлежит проект.
- Node.js 26.14.0 LTS для MCP Inspector и Python 3.13 для клиента Python.

### Получение конечной точки toolbox

Используйте конечную точку **для пользователей** . Выберите один из способов:

- В VS Code выберите **Foundry Toolkit** на панели действий. В разделе
  **Мои ресурсы**, разверните проект, затем выберите **Инструменты**. На вкладке **Toolboxes**
  скопируйте значение из столбца **Endpoint URL** .
- Или выполните команду `azd ai toolbox show <toolbox-name>` и составьте URL по указанному выше
  шаблону для пользователей.

Сохраните его в переменной среды. В PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

В bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Шаг 1. Войдите в систему и получите токен

Для Inspector нужен токен носителя. Получите краткосрочный токен Entra для Foundry и
сохраните его в переменной среды. Никогда не помещайте токен в URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Считайте токен паролем. Не выводите его на экран, не передавайте другим и не фиксируйте в системе контроля версий.
> Токены, введённые в командной строке, могут сохраняться в истории оболочки или в списке процессов,
> поэтому после завершения очистите переменную (см.
> [раздел «Удаление ресурсов»](#clean-up-when-you-finish)).

## Шаг 2. Выведите список инструментов с помощью MCP Inspector

Запустите закреплённую версию CLI Inspector для toolbox. Она отправляет `tools/list` и
выводит результат.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Для каждого инструмента в результате указаны `name`, `description`, `inputSchema`и
а для инструментов toolbox — `_meta.tool_configuration.require_approval` . При выводе Inspector скрывает чувствительные заголовки. Дополнительные параметры Inspector см.
в документации
раздел «Проверка и отладка сервера» [Проверка и отладка сервера](../13-mcp-inspector/README.md).

## Шаг 3. Выведите список инструментов с помощью Python

Скрипт [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) выполняет вход с помощью
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
который повторно использует ваш `az login` сеанс. Он подключается к toolbox, выводит список всех инструментов и печатает название каждого инструмента, настройку согласования вызова и описание. Скрипт никогда не вызывает инструменты и не выводит токен.
инструментов и печатает название каждого инструмента, настройку согласования вызова и описание. Скрипт никогда не вызывает инструменты
и не выводит токен.

В папке `16-foundry-toolbox/python` выполните команду:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Скрипт считывает значение `TOOLBOX_ENDPOINT` из переменной среды. Вместо этого можно скопировать
`.env.example` в файл `.env` и вставить туда конечную точку; `.env` игнорируется
Git. Если переменная отсутствует, скрипт завершится до входа в систему.

Основная часть скрипта передаёт токен в заголовке и запрашивает список инструментов:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` позволяет клиенту использовать прежний вариант согласования подключения, если он требуется
серверу. Скрипт выводит версию протокола, которую фактически согласовал клиент,
чтобы вы могли увидеть, какая версия использовалась вашим toolbox.

Пример вывода (только для иллюстрации; названия инструментов, версия и описания
у вас будут другими):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Если инструмент `send_email` использовался бы агентом, код агента должен был бы запросить разрешение
у пользователя перед вызовом.

## Другие языки

Microsoft поддерживает интеграции toolbox только для **Python и .NET** , поэтому в этом
уроке нет примеров для TypeScript, Java или Rust. Чтобы вызвать toolbox из
другого языка, потребуется обычный клиент MCP Streamable HTTP, собственный
токен Entra для `https://ai.azure.com/.default`и самостоятельная реализация контракта среды выполнения размещённых агентов
.
([Использование toolbox с размещённым агентом](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Примеры для других языков планируется добавить, когда это можно будет показать без
пользовательского кода входа.

## Устранение неполадок

| Симптом | Что проверить |
| --- | --- |
| HTTP 401 | Срок действия токена истёк или указана неверная область. Получите новый токен для `https://ai.azure.com/.default`. |
| HTTP 403 | Проверяются два уровня доступа: доступ вашей учётной записи к toolbox и доступ toolbox к каждому нижележащему инструменту. Сначала проверьте проект, версию и свою роль; см. [раздел «Аутентификация в Toolbox»](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Инструментов нет или их меньше, чем ожидалось | Проверьте имя toolbox и убедитесь, что в версии по умолчанию есть нужные инструменты. Для инструментов MCP, A2A или OpenAPI проверьте подключения и разрешения. Встроенные инструменты ещё могут настраиваться; подождите несколько секунд и повторите попытку. |
| Инструменты новой версии не отображаются | Конечная точка для потребителей предоставляет только версию по умолчанию. [Повысите версию](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default) или протестируйте её с помощью конечной точки для разработчиков. |
| Что-то ещё | Следуйте инструкциям в разделах [Устранение неполадок](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) и [Диагностика сбоев обнаружения](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Никогда не включайте токены в запросы в службу поддержки. |

## Проверьте свои знания

1. Какая конечная точка MCP является управляемой: Foundry Toolkit или Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit — это расширение для VS Code.*
2. Инструмент помечен как `require_approval=always`. Откажет ли toolbox в
   `tools/call`, который никто не одобрил? *Нет. Код вашего агента должен сначала
   запросить разрешение пользователя.*
3. Зачем использовать в агентах конечную точку для потребителей? *Она всегда предоставляет версию по умолчанию,
   поэтому можно повысить новую версию, не меняя код агента.*

## Итоги и следующий шаг

Foundry toolbox объединяет множество типов инструментов за одной конечной точкой MCP, с авторизацией
через Microsoft Entra ID. Вы получили список его инструментов с помощью Inspector и Python,
не запуская ни один из них. Не забудьте [очистить ресурсы](#clean-up-when-you-finish),
а затем вернитесь к [пути обучения](../README.md#your-learning-path).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->