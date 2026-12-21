# Что такое Foundry Toolbox?

**Необязательно — требуется облако.** Этот урок не входит в бесплатный курс для начинающих.

**Уровень:** Средний; необязательно. **Планируемое время:** 15 минут на
практические шаги, если у вас уже есть toolbox, и 30–45 минут с учётом
чтения. **Предварительные требования:** [Создание клиента](../02-client/README.md),
[Проверка и отладка сервера](../13-mcp-inspector/README.md), а также
[Toolkit, Toolbox и bridge: в чём разница](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Необязательный путь:** После прохождения урока [«Проверка и отладка сервера»](../13-mcp-inspector/README.md);
вернитесь к [учебному плану](../README.md#your-learning-path).

> [!WARNING]
> **Требуются платные ресурсы Azure (платные ресурсы).** Вам потребуется подписка Azure, проект
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> с toolbox и развёрнутой моделью. Использование этих ресурсов может быть платным
> пока они существуют. Пропустите этот урок, если вы проходите бесплатный
> курс для начинающих: от него не зависит ни один из последующих уроков.

<!-- Separate callouts. -->

> В этом уроке рассматривается [спецификация MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Оговорка о размещённой конечной точке:** Эта версия относится к локальному коду и
инструментам курса, а не к размещённой службе Microsoft. В этом уроке не
подтверждается, какую версию MCP использует размещённая конечная точка Foundry
Toolbox, и курс не проверял эту конечную точку на соответствие версии `2026-07-28`. Прежде чем полагаться на какое-либо `2026-07-28`
поведение, проверьте
[документацию Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
и версию протокола, которую фактически согласует ваш клиент;
[скрипт шага 3](#step-3-list-tools-with-python) выводит её. Отслеживайте прогресс в
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Очистка после завершения

В этом уроке выполняется только чтение данных из toolbox, поэтому ресурсы не создаются. Если вы
создали toolbox или проект специально для этого урока, удалите его по окончании, чтобы
перестать за него платить:

1. Удалите токен доступа из оболочки (см. [шаг 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` в PowerShell или `unset TOKEN` в bash.
2. Удалите toolbox с помощью
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` версии 1.25 или новее с `microsoft.foundry` расширением)или удалите его
   на вкладке Toolboxes в Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   После удаления toolbox его конечная точка перестанет работать.
3. Если вы создали группу ресурсов только для этого урока, удалите её на портале Azure или выполните команду
   из папки проекта, `azd down` которая
   создала её. `azd down` Эта команда безвозвратно удаляет всё в группе ресурсов,
   поэтому не выполняйте её для общего или существующего проекта. См.
   [Очистка ресурсов](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Чему вы научитесь

К концу этого урока вы сможете:

- Объяснить, что такое Foundry toolbox и какие типы инструментов он может объединять.
- Описать, как агенты подключаются к toolbox.
- Войти с помощью Microsoft Entra ID и получить список инструментов toolbox с помощью MCP Inspector
  и клиента MCP для Python.
- Объяснить, почему `require_approval=always` само по себе не останавливает вызов инструмента.

## Toolkit, Toolbox и bridge — это разные вещи

**Foundry Toolkit** — это расширение VS Code. **Foundry Toolbox** — это управляемая
конечная точка MCP в проекте Foundry; именно её мы рассматриваем в этом уроке. А
**мост MCP** из [урока 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
— это шаблон курса, в котором ваш собственный код передаёт инструменты MCP агенту. См.
также [таблицу сравнения](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) и
глоссарий [глоссарий](../../00-Introduction/glossary.md#foundry-toolbox).

## Что такое toolbox?

A [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
— это подобранный набор инструментов, который Foundry предоставляет через **одну совместимую с MCP
конечную точку**. Вы создаёте его один раз в проекте Foundry, после чего любой агент или клиент MCP
с соответствующим доступом может обнаруживать инструменты и использовать их. Учётные данные для каждого инструмента хранятся
в подключениях проекта, а не в коде агента.

Каждое изменение toolbox создаёт неизменяемую **версию**. Первая версия
становится `default_version`; последующие версии нужно продвигать, прежде чем агенты
смогут их увидеть.

### Типы инструментов, которые можно объединить в toolbox

Согласно списку [поддерживаемых инструментов](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
один toolbox может объединять:

- [Серверы MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  в том числе [управляемые серверы MCP на основе пространств имён коннекторов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Предварительная версия**)
- [Инструменты OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Инструменты взаимодействия агентов (A2A) Инструменты](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Веб-поиск](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), интерпретатор кода, поиск по файлам, браузер
  автоматизация, Fabric IQ, Work IQ и инструмент напоминаний
- [Поиск инструментов](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  который добавляет `tool_search` и `call_tool` вспомогательные инструменты для больших toolbox
- [Навыки](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Предварительная версия**)

Некоторые инструменты агента нельзя поместить в toolbox, в том числе
[вызов функций](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Не все типы инструментов доступны во всех регионах и для всех моделей.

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

*Текстовое описание:* агент или клиент MCP отправляет запросы MCP с токеном Entra к одной конечной точке toolbox. Toolbox перенаправляет каждый вызов соответствующему
серверу MCP, инструменту OpenAPI, агенту A2A или встроенному инструменту, используя учётные данные,
сохранённые в подключениях проекта.
Часто используемые способы подключения:

Распространённые способы подключения:

- **Размещённые агенты** с поддерживаемыми Microsoft
  [интеграциями для Python и .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (см. [размещённые агенты](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** с помощью [Использование Foundry Toolbox с LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Любой клиент MCP**, например MCP Inspector или клиент Python из этого
  урока, чтобы проверить, какие инструменты предоставляет toolbox.

У toolbox есть два [типа конечных точек](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Роль | Конечная точка | Назначение |
| --- | --- | --- |
| Пользователь | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Подключение агентов; всегда обслуживает `default_version` |
| Разработчик | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Проверка конкретной версии перед её продвижением |

`{project_endpoint}` выглядит так
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Согласование вызовов — задача вашего агента

Для инструмента в toolbox можно указать `require_approval=always`. Конечная точка **не
блокирует вызов** `tools/call` этого инструмента: агент всё равно может вызвать его, даже если никто
не подтвердил вызов. Собственный код агента должен показать пользователю название инструмента и
аргументы, дождаться подтверждения и только после этого выполнить вызов. Одного системного запроса
недостаточно для обеспечения этого правила. См.
[Обеспечение подтверждения вызова инструмента](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
рекомендации по подтверждению в [«Добавление LLM в клиент»](../03-llm-client/README.md),
и типизированное`yes` подтверждение в
[уроке 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Получение списка инструментов не запускает их. Примеры в этом уроке только получают список инструментов.

## Перед началом

Вам потребуется:

- Существующий проект Foundry с уже созданным toolbox. Чтобы создать его, следуйте инструкциям
  [«Создание и управление toolbox»](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  или [в кратком руководстве по toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Роль **Foundry User** в проекте
  ([предварительные требования](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  вошедшая в систему с учётной записью `az login` в клиенте, которому принадлежит проект.
- Node.js 26.14.0 LTS для MCP Inspector и Python 3.13 для клиента Python.

### Получение конечной точки toolbox

Используйте конечную точку **для пользователя** . Выберите один из способов:

- В VS Code выберите **Foundry Toolkit** на панели действий. В разделе
  **Мои ресурсы**, разверните проект, затем раздел **Инструменты**. На вкладке **Toolboxes**
  скопируйте значение в столбце **URL конечной точки** .
- Или выполните команду `azd ai toolbox show <toolbox-name>` и сформируйте URL на основе
  приведённого выше шаблона для пользователя.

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
> Считайте токен паролем. Не выводите его, не передавайте другим и не фиксируйте в системе контроля версий.
> Токены, введённые в командной строке, могут попасть в историю оболочки или список
> процессов, поэтому по завершении очистите переменную (см.
> [раздел «Очистка»](#clean-up-when-you-finish)).

## Шаг 2. Получите список инструментов с помощью MCP Inspector

Запустите закреплённую версию CLI Inspector для toolbox. Она отправляет `tools/list` запросы и
выводит результат.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

У каждого инструмента в результате есть `name`имя, `description`описание, `inputSchema`а также
у инструментов toolbox — `_meta.tool_configuration.require_approval` значение. При выводе Inspector скрывает конфиденциальные заголовки. Дополнительные параметры Inspector
см. в разделе
«Проверка и отладка сервера» [«Проверка и отладка сервера»](../13-mcp-inspector/README.md).

## Шаг 3. Получите список инструментов с помощью Python

Этот [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) скрипт выполняет вход с помощью
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
повторно использующего вашу `az login` сеанс. Он подключается к toolbox, получает список всех
инструментов и выводит название, настройку подтверждения и описание каждого из них. Скрипт никогда
не вызывает инструменты и не выводит токен.

Из папки `16-foundry-toolbox/python` выполните команду:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Скрипт читает значение `TOOLBOX_ENDPOINT` из переменной среды. Вместо этого можно скопировать
`.env.example` в файл `.env` и вставить туда конечную точку; переменная `.env` игнорируется системой контроля версий
. Если переменная отсутствует, скрипт завершится до входа в систему.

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

`mode="auto"` позволяет клиенту переключиться на более старое рукопожатие подключения, если
серверу это необходимо. Скрипт выводит фактически согласованную клиентом версию протокола,
чтобы вы могли узнать, какую версию использовал ваш toolbox.

Пример вывода (только для иллюстрации; названия инструментов, версия и описания
у вас будут другими):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Если бы агент использовал `send_email` , его код должен был бы запросить у
пользователя подтверждение перед вызовом.

## Другие языки

Microsoft поддерживает интеграции toolbox только для **Python и .NET** , поэтому в этом
уроке нет примеров для TypeScript, Java или Rust. Чтобы вызвать toolbox из
другого языка, потребуется обычный клиент MCP Streamable HTTP, собственный
токен Entra для `https://ai.azure.com/.default`и самостоятельная реализация контракта среды выполнения
размещённого агента
([Использование toolbox с размещённым агентом](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Примеры для других языков появятся, когда это можно будет показать без
пользовательского кода входа в систему.

## Устранение неполадок

| Симптом | Что проверить |
| --- | --- |
| HTTP 401 | Срок действия токена истёк или указана неверная область. Получите новый токен для `https://ai.azure.com/.default`. |
| HTTP 403 | Проверяются два вида доступа: вашей учётной записи к toolbox и toolbox к каждому нижестоящему инструменту. Сначала проверьте проект, версию и свою роль; см. [«Аутентификация Toolbox»](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Нет инструментов или их меньше, чем ожидалось | Проверьте имя toolbox и наличие инструментов в версии по умолчанию. Для инструментов MCP, A2A или OpenAPI проверьте подключения и разрешения. Встроенные инструменты ещё могут настраиваться; подождите несколько секунд и повторите попытку. |
| Инструменты новой версии не отображаются | Конечная точка для потребителей предоставляет только версию по умолчанию. [Опубликуйте версию](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), или протестируйте её с помощью конечной точки разработчика. |
| Что-нибудь ещё | Следуйте инструкциям раздела [Устранение неполадок](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) и раздела [Диагностика сбоев обнаружения](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Никогда не включайте токены в обращения в службу поддержки. |

## Проверьте, как вы усвоили материал

1. Какая конечная точка MCP является управляемой: Foundry Toolkit или Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit — это расширение для VS Code.*
2. Для средства задан признак `require_approval=always`. Будет ли toolbox отклонять вызов средства
   `tools/call` , которое никто не одобрил? *Нет. Код агента должен сначала запросить у пользователя
   разрешение.*
3. Зачем использовать в агентах конечную точку для потребителей? *Она всегда предоставляет версию по умолчанию
   , поэтому можно опубликовать новую версию, не меняя код агента.*

## Итоги и следующий шаг

Foundry toolbox объединяет множество типов средств за одной конечной точкой MCP; вход в систему выполняется
с помощью Microsoft Entra ID. Вы перечислили его средства с помощью Inspector и Python
и не запускали ни одно из них. Не забудьте [выполнить очистку](#clean-up-when-you-finish),
а затем вернуться к [пути обучения](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->