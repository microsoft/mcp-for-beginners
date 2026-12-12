# Какво представлява Foundry Toolbox?

**По избор – необходим е облак.** Този урок не е част от безплатната начална пътека.

**Ниво:** Средно; по избор. **Ориентировъчно време:** 15 минути за
практическите стъпки, ако вече имате кутия с инструменти; 30–45 минути с
времето за четене. **Предварително условие:** [Създаване на клиент](../02-client/README.md),
[Проверка и отстраняване на грешки в сървър](../13-mcp-inspector/README.md), и
[Toolkit срещу Toolbox срещу bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Пътека по избор:** След като [проверите и отстраните грешки в сървър](../13-mcp-inspector/README.md);
се върнете към [учебната пътека](../README.md#your-learning-path).

> [!WARNING]
> **Изисква Azure (платени ресурси).** Необходим ви е абонамент за Azure, проект
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> с кутия с инструменти и внедрен модел. Тези ресурси може да струват пари,
> докато съществуват. Пропуснете този урок, ако следвате безплатната начална
> пътека; нищо по-нататък в курса не зависи от него.

<!-- Separate callouts. -->

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уточнение за хоствания краен адрес:** Тази цел се отнася за локалния код и
инструментите в този курс, а не за хостваната услуга на Microsoft. Този урок не удостоверява коя версия на MCP
използва хостваният краен адрес на Foundry Toolbox, а курсът не е
тествал този краен адрес спрямо `2026-07-28`. Преди да разчитате на дадено `2026-07-28`
поведение, проверете
[документацията на Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
и версията на протокола, за която действително се договаря вашият клиент;
[скриптът от стъпка 3](#step-3-list-tools-with-python) я извежда. Проследявайте напредъка в
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Почистване след приключване

Този урок само чете от кутия с инструменти и затова не създава ресурси. Ако
сте създали кутия с инструменти или проект само за този урок, изтрийте го след това, за да
спрете да плащате за него:

1. Изчистете токена за достъп от обвивката си (вижте [стъпка 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` в PowerShell или `unset TOKEN` в bash.
2. Изтрийте кутията с инструменти чрез
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 или по-нова версия с разширението `microsoft.foundry` extension), или я изтрийте
   от раздела Toolboxes във Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   След изтриването на кутия с инструменти крайният ѝ адрес спира да работи.
3. Ако сте създали група ресурси само за този урок, изтрийте групата ресурси
   в портала на Azure или изпълнете `azd down` от папката на проекта, който
   я е създал. `azd down` изтрива окончателно всичко в тази група
   ресурси, затова не го изпълнявайте за споделен или съществуващ проект. Вижте
   [Почистване на ресурсите](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Какво ще научите

В края на този урок ще можете да:

- Обясните какво представлява кутията с инструменти на Foundry и какви типове инструменти може да групира.
- Опишете как агентите се свързват с кутия с инструменти.
- Влезете с Microsoft Entra ID и изведете инструментите на кутия с инструменти чрез MCP Inspector
  и Python MCP клиент.
- Обясните защо `require_approval=always` само по себе си не спира извикването на инструмент.

## Toolkit, Toolbox и bridge са различни неща

**Foundry Toolkit** е разширение за VS Code. **Foundry Toolbox** е управляван
MCP краен адрес в проект на Foundry; именно това разглежда този урок. А
**MCP bridge** в [урок 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
е шаблон от курса, при който собствен код подава MCP инструментите на агент. Вижте
и [сравнителната таблица](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) и
речника [на термините](../../00-Introduction/glossary.md#foundry-toolbox).

## Какво представлява кутията с инструменти?

Една [кутия с инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
е подбран набор от инструменти, който Foundry предоставя чрез **един съвместим с MCP
краен адрес**. Създавате я веднъж в проект на Foundry и всеки агент или MCP клиент
с необходимия достъп може да открива и използва инструментите ѝ. Данните за удостоверяване на всеки инструмент се съхраняват
във връзките на проекта, а не в кода на агента.

Всяка промяна в кутия с инструменти създава неизменяема **версия**. Първата версия
става `default_version`; по-нататъшните версии трябва да бъдат повишени, преди агентите
да ги видят.

### Типове инструменти, които може да групира кутия с инструменти

Според [списъка с поддържаните инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
една кутия с инструменти може да комбинира:

- [MCP сървъри](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  включително [управлявани MCP сървъри, задвижвани от пространства от имена на конектори](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Предварителен преглед**)
- [OpenAPI инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Агент-към-агент (A2A) инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Уеб търсене](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), интерпретатор на код, търсене във файлове, браузър
  автоматизация, Fabric IQ, Work IQ и инструмент за напомняния
- [Търсене на инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  което добавя `tool_search` и `call_tool` помощни инструменти за големи кутии с инструменти
- [Умения](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Предварителен преглед**)

Някои агентски инструменти не могат да бъдат включени в кутия с инструменти, включително
[извикване на функции](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Не всеки тип инструмент е наличен във всеки регион или с всеки модел.

## Как кутия с инструменти се свързва с агенти

Кутията с инструменти е MCP сървър, до който се осъществява достъп чрез Streamable HTTP. Извикващите изпращат
bearer токен на Microsoft Entra за обхвата `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Текстово описание:* агент или MCP клиент изпраща MCP заявки с Entra
токен до един краен адрес на кутия с инструменти. Кутията препраща всяко извикване към съответния
MCP сървър, OpenAPI инструмент, A2A агент или вграден инструмент, като използва данните за удостоверяване,
съхранени във връзките на проекта.

Често срещани начини за свързване:

- **Хоствани агенти** с поддържаните от Microsoft
  [интеграции за Python и .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (вижте [хостваните агенти](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** чрез [Използване на Foundry Toolbox с LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Всеки MCP клиент**, като MCP Inspector или Python клиентът в този
  урок, за да проверите кои инструменти предоставя дадена кутия с инструменти.

Кутията с инструменти има два [шаблона за краен адрес](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Роля | Краен адрес | Предназначение |
| --- | --- | --- |
| Потребител | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Свързване на агенти; винаги предоставя `default_version` |
| Разработчик | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Тестване на конкретна версия преди повишаването ѝ |

`{project_endpoint}` изглежда така
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Одобряването е задача на вашия агент

Кутия с инструменти може да маркира инструмент като `require_approval=always`. Крайният адрес **не
блокира** `tools/call` за този инструмент: агентът пак може да го извика, без никой
да бъде попитан. Собственият код на агента трябва да покаже на потребителя името на инструмента и
аргументите му, да изчака потвърждение и едва тогава да извърши извикването. Само системна подкана
не налага това правило. Вижте
[Налагане на одобрение за инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
насоките за одобрение в [Добавяне на LLM към клиента](../03-llm-client/README.md),
и типизираното`yes` одобрение в
[урок 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Извеждането на списъка с инструменти не ги изпълнява. Примерите в този урок само извеждат списъка с инструменти.

## Преди да започнете

Необходими са ви:

- Съществуващ проект на Foundry, който вече има кутия с инструменти. За да създадете такава, следвайте указанията в
  [Създаване и управление на кутия с инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  или в [краткото ръководство за кутии с инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Роля **Потребител на Foundry** за проекта
  ([предварителни изисквания](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI, [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  с влязъл в акаунта си `az login` за наемателя, който притежава проекта.
- Node.js 26.14.0 LTS за MCP Inspector и Python 3.13 за Python клиента.

### Получаване на крайния адрес на кутията с инструменти

Използвайте **потребителския** краен адрес. Можете:

- Във VS Code изберете **Foundry Toolkit** в лентата за действия. Под
  **Моите ресурси**, разгънете проекта си, след което **Инструменти**. В раздела **Toolboxes**
  копирайте стойността в колоната **URL на крайния адрес** .
- Или изпълнете `azd ai toolbox show <toolbox-name>` и съставете URL адреса според
  горния потребителски шаблон.

Запишете го в променлива на средата. В PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

В bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Стъпка 1: Влизане и получаване на токен

За Inspector е необходим bearer токен. Вземете краткотраен Entra токен за Foundry и
го съхранявайте в променлива на средата. Никога не включвайте токен в URL адреса.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Пазете токена като парола. Не го извеждайте, не го споделяйте и не го предавайте към система за контрол на версиите.
> Токени, въведени в команден ред, може да попаднат в историята на обвивката или в списъците с
> процеси, затова изчистете променливата, когато приключите (вижте
> [Почистване](#clean-up-when-you-finish)).

## Стъпка 2: Извеждане на инструментите чрез MCP Inspector

Изпълнете фиксираната версия на Inspector CLI спрямо кутията с инструменти. Тя изпраща `tools/list` и
извежда резултата.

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

Всеки инструмент в резултата има `name`, `description`, `inputSchema`и
за инструментите в кутията с инструменти — `_meta.tool_configuration.require_approval` стойност. Когато извежда чувствителни заглавки,
Inspector ги маскира. За още опции на Inspector вижте
Проверка и отстраняване на грешки в сървър [Проверка и отстраняване на грешки в сървър](../13-mcp-inspector/README.md).

## Стъпка 3: Извеждане на инструментите чрез Python

Скриптът [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) се удостоверява чрез
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
, който използва повторно вашата `az login` сесия. Свързва се с кутията с инструменти, извежда списък на всички
инструменти и извежда името, настройката за одобрение и описанието на всеки от тях. Никога не
извиква инструмент и не извежда токена.

От папката `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Скриптът чете `TOOLBOX_ENDPOINT` от средата. Вместо това можете да копирате
`.env.example` в `.env` и да поставите там крайния адрес; `.env` се игнорира от
Git. Ако променливата липсва, скриптът спира, преди да извърши удостоверяване.

Основната част на скрипта изпраща токена като заглавка и заявява списъка с инструменти:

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

`mode="auto"` позволява на клиента да премине към по-старо ръкостискане за връзка, когато
сървърът го изисква. Скриптът извежда версията на протокола, за която клиентът действително
се е договорил, така че да видите коя версия е използвала кутията ви с инструменти.

Примерен изход (само с илюстративна цел; имената на инструментите, версията и описанията ви
ще бъдат различни):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Ако `send_email` беше използван от агент, кодът на агента трябваше да поиска от
потребителя разрешение, преди да го извика.

## Други езици

Microsoft поддържа интеграции за кутии с инструменти само за **Python и .NET** и затова този
урок не включва примери за TypeScript, Java или Rust. За да извикате кутия с инструменти от
друг език, ще трябва да използвате обикновен MCP клиент с Streamable HTTP, да получите собствен
Entra токен за `https://ai.azure.com/.default`и сами да реализирате договора за изпълнение на хостван агент
.
([Използване на кутия с инструменти с хостван агент](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Примери за други езици са планирани, след като това може да се демонстрира без
потребителски код за влизане.

## Отстраняване на проблеми

| Симптом | Какво да проверите |
| --- | --- |
| HTTP 401 | Токенът е изтекъл или използва неправилен обхват. Вземете нов токен за `https://ai.azure.com/.default`. |
| HTTP 403 | Има две проверки за достъп: вашата самоличност при извикване на кутията с инструменти и кутията с инструменти при извикване на всеки последващ инструмент. Първо проверете проекта, версията и ролята си; вижте [Удостоверяване на кутия с инструменти](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Няма инструменти или са налични по-малко от очакваното | Проверете името на кутията с инструменти и дали версията по подразбиране съдържа инструментите. За MCP, A2A или OpenAPI инструменти проверете връзките и разрешенията им. Вградените инструменти може още да се подготвят; изчакайте няколко секунди и опитайте отново. |
| Инструментите от новата версия не се показват | Крайната точка за потребители обслужва само версията по подразбиране. [Повишете версията](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), или я тествайте с крайната точка за разработчици. |
| Нещо друго | Следвайте [Отстраняване на проблеми](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) и [диагностициране на неуспешно откриване](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Никога не включвайте токени в заявки за поддръжка. |

## Проверете разбирането си

1. Коя е управляваната MCP крайна точка: Foundry Toolkit или Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit е разширението за VS Code.*
2. Инструментът е маркиран като `require_approval=always`. Ще откаже ли toolbox-ът да изпълни заявка за
   `tools/call` която никой не е одобрил? *Не. Кодът на вашия агент трябва първо да попита потребителя
   предварително.*
3. Защо да използвате крайната точка за потребители в агентите? *Тя винаги обслужва версията по подразбиране
   така че можете да повишите версията, без да променяте кода на агента.*

## Обобщение и следваща стъпка

Foundry toolbox предоставя достъп до много видове инструменти чрез една MCP крайна точка, след като влезете
с Microsoft Entra ID. Изброихте инструментите му с Inspector и Python
без да изпълните нито един от тях. Не забравяйте да [почистите](#clean-up-when-you-finish),
след това се върнете към [учебния път](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->