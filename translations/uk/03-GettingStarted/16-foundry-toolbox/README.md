# Що таке Foundry Toolbox?

**Необов’язково — потрібна хмара.** Цей урок не входить до безкоштовного початкового курсу.

**Рівень:** Середній; необов’язково. **Орієнтовний час:** 15 хвилин на
практичні завдання, якщо у вас уже є toolbox; 30–45 хвилин разом із
читанням. **Попередні умови:** [Створити клієнт](../02-client/README.md),
[Перевірити й налагодити сервер](../13-mcp-inspector/README.md), а також
[Toolkit, Toolbox і bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Необов’язковий шлях:** Після проходження уроку [Перевірити й налагодити сервер](../13-mcp-inspector/README.md);
поверніться до [навчального шляху](../README.md#your-learning-path).

> [!WARNING]
> **Потрібен Azure (платні ресурси).** Вам потрібні передплата Azure, проєкт
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> із toolbox і розгорнута модель. Ці ресурси можуть коштувати грошей, поки існують. Пропустіть цей урок, якщо проходите безкоштовний
> початковий курс; від цього уроку не залежать жодні наступні
> уроки курсу.

<!-- Separate callouts. -->

> У цьому уроці використовується [специфікація MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Застереження щодо розміщеної кінцевої точки:** Ця версія стосується локального коду й
інструментів цього курсу, а не розміщеної служби Microsoft. У цьому уроці не підтверджується, яку саме версію MCP використовує розміщена кінцева точка Foundry Toolbox; курс також не
перевіряв цю кінцеву точку на сумісність із
цією версією `2026-07-28`. Перш ніж покладатися на будь-яку `2026-07-28`
поведінку, перевірте
[документацію Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
і версію протоколу, яку фактично узгоджує ваш клієнт;
[скрипт кроку 3](#step-3-list-tools-with-python) виводить її. Відстежуйте прогрес у
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Очищення після завершення

У цьому уроці лише читаються дані з toolbox, тому ресурси не створюються. Якщо ви
створили toolbox або проєкт лише для цього уроку, видаліть його після завершення, щоб
припинити платити за нього:

1. Видаліть маркер доступу з оболонки (див. [крок 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` у PowerShell або `unset TOKEN` у bash.
2. Видаліть toolbox за допомогою
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` версії 1.25 або новішої з `microsoft.foundry` розширенням)або видаліть його
   на вкладці Toolboxes у Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Після видалення toolbox його кінцева точка перестане працювати.
3. Якщо ви створили групу ресурсів лише для цього уроку, видаліть її на
   порталі Azure або виконайте `azd down` з теки проєкту, у якій її
   створено. `azd down` ця команда остаточно видаляє все в цій групі ресурсів,
   тому не запускайте її для спільного чи наявного проєкту. Див.
   [Очищення ресурсів](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Чого ви навчитеся

Після завершення цього уроку ви зможете:

- Пояснити, що таке Foundry toolbox і які типи інструментів він може об’єднувати.
- Описати, як агенти під’єднуються до toolbox.
- Увійти за допомогою Microsoft Entra ID і переглянути інструменти toolbox за допомогою MCP Inspector
  і клієнта MCP для Python.
- Пояснити, чому `require_approval=always` сам по собі не зупиняє виклик інструмента.

## Toolkit, Toolbox і bridge — це різні речі

**Foundry Toolkit** — це розширення для VS Code. **Foundry Toolbox** — це керована
кінцева точка MCP у проєкті Foundry; саме її розглянуто в цьому уроці. А
**міст MCP** з [уроку 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
— це шаблон курсу, у якому ваш власний код передає інструменти MCP агенту. Див.
порівняльну [таблицю](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) та
глосарій [термінів](../../00-Introduction/glossary.md#foundry-toolbox).

## Що таке toolbox?

Це [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
— підібраний набір інструментів, які Foundry надає через **одну сумісну з MCP
кінцеву точку**. Ви створюєте його один раз у проєкті Foundry, і будь-який агент або клієнт MCP
з доступом може знаходити його інструменти й користуватися ними. Облікові дані для кожного інструмента зберігаються
в підключеннях проєкту, а не в коді агента.

Кожна зміна toolbox створює незмінну **версію**. Перша версія
стає `default_version`; перш ніж агенти
побачать наступні версії, їх потрібно підвищити.

### Типи інструментів, які може об’єднувати toolbox

Згідно зі [списком підтримуваних інструментів](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
один toolbox може об’єднувати:

- [сервери MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  зокрема [керовані сервери MCP на основі просторів імен конекторів](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Попередня версія**)
- [інструменти OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [інструменти (A2A) для взаємодії агентів](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [вебпошук](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), інтерпретатор коду, пошук файлів і браузер
  засоби автоматизації, Fabric IQ, Work IQ і інструмент нагадувань
- [пошук інструментів](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  який додає `tool_search` і `call_tool` допоміжні засоби для великих toolbox
- [навички](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Попередня версія**)

Деякі інструменти агентів не можна додати до toolbox, зокрема
[виклик функцій](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Не всі типи інструментів доступні в кожному регіоні чи з кожною моделлю.

## Як toolbox під’єднується до агентів

Toolbox — це сервер MCP, доступ до якого здійснюється через Streamable HTTP. Клієнти надсилають
токен носія Microsoft Entra для області `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Текстовий опис:* агент або клієнт MCP надсилає запити MCP із токеном Entra до однієї кінцевої точки toolbox. Toolbox передає кожен виклик відповідному серверу
MCP, інструменту OpenAPI, агенту A2A або вбудованому інструменту, використовуючи облікові дані,
збережені в підключеннях проєкту.
Способи підключення:

Поширені способи підключення:

- **Розміщені агенти** з інтеграціями для Python і .NET, які підтримує
  [Microsoft](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (див. [розміщені агенти](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** за допомогою [використання Foundry Toolbox із LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Будь-який клієнт MCP**, наприклад MCP Inspector або клієнт Python із цього
  уроку — щоб перевірити, які інструменти надає toolbox.

Toolbox має два [шаблони кінцевих точок](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Роль | Кінцева точка | Призначення |
| --- | --- | --- |
| Споживач | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Під’єднуйте агентів; завжди обслуговує `default_version` |
| Розробник | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Тестуйте конкретну версію перед її підвищенням |

`{project_endpoint}` має вигляд
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Погодження має забезпечити ваш агент

Для інструмента toolbox можна вказати `require_approval=always`. Кінцева точка **не
блокує виклик** `tools/call` цього інструмента: агент усе одно може викликати його, не запитуючи ні в кого
дозволу. Власний код агента має показати користувачеві назву інструмента й
аргументи, дочекатися підтвердження й лише тоді виконати виклик. Самого системного запиту
недостатньо для цього. Див.
[Забезпечення погодження на виклик інструмента](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
рекомендації щодо погодження в [додайте LLM до клієнта](../03-llm-client/README.md),
і типізоване погодження в`yes` уроці
[5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Перегляд списку інструментів не запускає їх. Приклади в цьому уроці лише переглядають список інструментів.

## Перш ніж почати

Вам знадобляться:

- Наявний проєкт Foundry із уже створеним toolbox. Щоб створити його, дотримуйтеся вказівок
  [зі створення й керування toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  або [короткого посібника з toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Роль **Foundry User** у проєкті
  ([попередні умови](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  здійснили вхід `az login` до клієнта, якому належить проєкт.
- Node.js 26.14.0 LTS для MCP Inspector і Python 3.13 для клієнта Python.

### Отримання кінцевої точки toolbox

Використовуйте кінцеву точку **для споживача** . Один зі способів:

- У VS Code виберіть **Foundry Toolkit** на панелі дій. У розділі
  **Мої ресурси**, розгорніть проєкт, а потім — **Інструменти**. На вкладці **Toolboxes**
  скопіюйте значення зі стовпця **URL-адреса кінцевої точки** .
- Або виконайте `azd ai toolbox show <toolbox-name>` й сформуйте URL-адресу за наведеним вище
  шаблоном для споживача.

Збережіть її в змінній середовища. У PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

У bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Крок 1. Увійдіть і отримайте токен

Для Inspector потрібен токен носія. Отримайте короткочасний токен Entra для Foundry і
збережіть його у змінній середовища. Не додавайте токен до URL-адреси.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Ставтеся до токена як до пароля. Не виводьте його, не передавайте й не додавайте до системи контролю версій.
> Токени, введені в командному рядку, можуть потрапити до історії оболонки або списків
> процесів, тому після завершення очистьте змінну (див.
> [Очищення](#clean-up-when-you-finish)).

## Крок 2. Перегляньте інструменти за допомогою MCP Inspector

Запустіть закріплену версію CLI Inspector для toolbox. Вона надсилає `tools/list` запит
і виводить результат.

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

Для кожного інструмента в результаті вказано `name`, `description`, `inputSchema`і
а для інструментів toolbox — `_meta.tool_configuration.require_approval` .
Inspector приховує конфіденційні заголовки під час виведення. Докладніше про
параметри Inspector див. [у розділі «Перевірка й налагодження сервера»](../13-mcp-inspector/README.md).

## Крок 3. Перегляньте інструменти за допомогою Python

Скрипт [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) виконує вхід за допомогою
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
, повторно використовуючи ваш сеанс. Він під’єднується до toolbox, перелічує всі інструменти й виводить назву, параметр погодження та опис кожного з них. Він ніколи `az login` не
викликає інструмент і не виводить токен.
З теки

проєкту `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Скрипт читає значення `TOOLBOX_ENDPOINT` зі змінної середовища. Замість цього можна скопіювати
`.env.example` до `.env` й вставити туди кінцеву точку; файл `.env` ігнорується системою
Git. Якщо змінна відсутня, скрипт зупиняється до входу.

Основна частина скрипту надсилає токен у заголовку й запитує список інструментів:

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

`mode="auto"` дає клієнту змогу перейти до старішого способу рукостискання під час підключення, якщо
цього потребує сервер. Скрипт виводить фактично узгоджену клієнтом версію протоколу,
тож ви можете побачити, яку версію використав ваш toolbox.

Приклад виводу (лише для прикладу; назви інструментів, версія й описи у вас
будуть іншими):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Якби агент використовував `send_email` , його код мав би запитувати
дозвіл користувача перед викликом.

## Інші мови

Microsoft підтримує інтеграції toolbox лише для **Python і .NET** , тому в цьому
уроці немає прикладів для TypeScript, Java чи Rust. Щоб викликати toolbox з
іншої мови, знадобиться звичайний клієнт MCP Streamable HTTP, власний
токен Entra для `https://ai.azure.com/.default`і самостійно реалізований контракт середовища виконання
розміщеного агента
([Використання toolbox із розміщеним агентом](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Приклади для інших мов заплановано на той час, коли це можна буде показати без
спеціального коду входу.

## Усунення несправностей

| Ознака | Що перевірити |
| --- | --- |
| HTTP 401 | Термін дії токена минув або для нього використано неправильну область. Отримайте новий токен для `https://ai.azure.com/.default`. |
| HTTP 403 | Є дві перевірки доступу: ваша особа, що викликає toolbox, і toolbox, що викликає кожен нижчий інструмент. Спершу перевірте проєкт, версію та свою роль; див. [Автентифікація Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Інструментів немає або їх менше, ніж очікувалося | Перевірте назву toolbox і наявність інструментів у версії за замовчуванням. Для інструментів MCP, A2A або OpenAPI перевірте підключення й дозволи. Вбудовані інструменти ще можуть налаштовуватися; зачекайте кілька секунд і повторіть спробу. |
| Інструменти нової версії не відображаються | Кінцева точка для споживачів надає лише версію за замовчуванням. [Переведіть версію](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), або протестуйте її за допомогою кінцевої точки розробника. |
| Щось іще | Перейдіть до [Усунення несправностей](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) та [Діагностика помилок виявлення](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Ніколи не додавайте токени до запитів у службу підтримки. |

## Перевірте, що ви засвоїли

1. Яка кінцева точка MCP є керованою: Foundry Toolkit чи Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit — це розширення для VS Code.*
2. Інструмент позначено як `require_approval=always`. Чи відмовиться набір інструментів від
   `tools/call` якого ніхто не схвалив? *Ні. Код вашого агента має спочатку запитати користувача
   дозвіл.*
3. Навіщо використовувати в агентах кінцеву точку для споживачів? *Вона завжди надає версію за замовчуванням
   тому можна перевести нову версію в основну, не змінюючи код агента.*

## Підсумок і наступний крок

Набір інструментів Foundry об’єднує багато типів інструментів за однією кінцевою точкою MCP, виконуючи вхід
за допомогою Microsoft Entra ID. Ви переглянули його інструменти за допомогою Inspector і Python
не запускаючи жодного з них. Не забудьте [очистити ресурси](#clean-up-when-you-finish),
а потім повернутися до [навчального шляху](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->