# Какво представлява Foundry Toolbox?

**Незадължително – изисква се облак.** Този урок е извън безплатната пътека за начинаещи.

**Ниво:** Средно; незадължително. **Ориентировъчно време:** 15 минути за
практическите стъпки, ако вече имате toolbox, или 30–45 минути, включително
четенето. **Предварителни изисквания:** [Създаване на клиент](../02-client/README.md),
[Проверка и отстраняване на грешки в сървър](../13-mcp-inspector/README.md), и
[Toolkit срещу Toolbox срещу bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Незадължителна пътека:** След [Проверка и отстраняване на грешки в сървър](../13-mcp-inspector/README.md);
след това се върнете към [учебната пътека](../README.md#your-learning-path).

> [!WARNING]
> **Изисква Azure (платени ресурси).** Необходим ви е абонамент за Azure,
> [проект в Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> с toolbox и внедрен модел. Използването на тези ресурси може да струва пари
> докато съществуват. Пропуснете този урок, ако следвате безплатната пътека
> за начинаещи; нищо по-нататък в курса не зависи от него.

<!-- Separate callouts. -->

> Този урок е насочен към [спецификацията MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уточнение за хоствания endpoint:** Тази цел се отнася за локалния код и
инструментите на този курс, а не за хостваната услуга на Microsoft. В този урок не се потвърждава коя версия на MCP използва хостваният endpoint на Foundry Toolbox и курсът не е
тествал този endpoint спрямо
. Преди да разчитате на някое `2026-07-28`поведение, проверете `2026-07-28`
документацията на Foundry Toolbox
[и версията на протокола, за която действително се договаря клиентът ви;](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
скриптът от стъпка 3
[я отпечатва. Следете напредъка си в](#step-3-list-tools-with-python) Почистване след приключване
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Този урок само чете данни от toolbox и не създава ресурси. Ако сте

създали toolbox или проект само за този урок, изтрийте го след това, за да
спрете да плащате за него:
Изчистете маркера за достъп от обвивката си

1. вижте (Стъпка 1 [в PowerShell или](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` в bash. `unset TOKEN` Изтрийте toolbox с
2. Azure Developer CLI
   [версия 1.25 или по-нова с разширението](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 или по-нова с разширението `microsoft.foundry` разширението)или го изтрийте
   от раздела Toolboxes в Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   След като изтриете toolbox, неговият endpoint спира да работи.
3. Ако сте създали група ресурси само за този урок, изтрийте групата
   ресурси в портала на Azure или изпълнете `azd down` от папката на проекта, която
   я е създала. `azd down` изтрива окончателно всичко в тази група
   ресурси, затова не я изпълнявайте за споделен или съществуващ проект. Вижте
   [Почистване на ресурсите](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Какво ще научите

До края на този урок ще можете да:

- Обясните какво е Foundry toolbox и какви типове инструменти може да групира.
- Опишете как агентите се свързват с toolbox.
- Влезете с Microsoft Entra ID и изведете списъка с инструментите на toolbox с MCP Inspector
  и с Python MCP клиент.
- Обясните защо `require_approval=always` само по себе си не спира извикване на инструмент.

## Toolkit, Toolbox и bridge са различни неща

**Foundry Toolkit** е разширение за VS Code. **Foundry Toolbox** е управляван
MCP endpoint в проект на Foundry; именно него разглежда този урок. А
**MCP bridge** в [урок 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
е шаблон за курса, при който вашият код предава MCP инструментите на агент. Вижте
таблицата за [сравнение](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) и
речника [Какво е toolbox?](../../00-Introduction/glossary.md#foundry-toolbox).

## Един

toolbox [е подбран набор от инструменти, които Foundry предоставя чрез](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
един съвместим с MCP **endpoint
Създавате го веднъж в проект на Foundry и всеки агент или MCP клиент**. с достъп може да открива и използва инструментите му. Идентификационните данни за всеки инструмент се съхраняват
във връзките на проекта, а не в кода на агента ви.
Всяка промяна в toolbox създава неизменяема

версия **Първата версия**. става
; следващите версии трябва да бъдат повишени, преди агентите `default_version`да ги виждат.
Типове инструменти, които toolbox може да групира

### Според

списъка с поддържани инструменти [един toolbox може да комбинира:](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
MCP сървъри

- [включително](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  управлявани MCP сървъри, задвижвани от пространства от имена на конектори [Предварителна версия](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Инструменти OpenAPI**)
- [От агент към агент](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [A2A (инструменти) Търсене в уеб](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Foundry IQ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Azure AI Search (, интерпретатор на код, търсене във файлове, браузър)автоматизация, Fabric IQ, Work IQ и инструмент за напомняния
  Търсене на инструменти
- [което добавя](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  и `tool_search` помощни средства за големи toolbox-и `call_tool` Умения
- [Предварителна версия](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Някои агентски инструменти не могат да бъдат включени в toolbox, включително**)

извикване на функции
[Не всеки тип инструмент е наличен във всеки регион или с всеки модел.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Как toolbox се свързва с агентите

## Toolbox е MCP сървър, до който се достига чрез Streamable HTTP. Извикващите изпращат

bearer токен на Microsoft Entra за обхвата
Текстово описание `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*агент или MCP клиент изпраща MCP заявки с Entra:* токен към един endpoint на toolbox. Toolbox препраща всяко извикване към съответния
MCP сървър, инструмент OpenAPI, A2A агент или вграден инструмент, като използва идентификационните данни
съхранени във връзките на проекта.
Често срещани начини за свързване:

Хоствани агенти

- **с поддържаните от Microsoft** интеграции за Python и .NET
  [вижте](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (хоствани агенти [LangChain](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **с** Използване на Foundry Toolbox с LangChain [Всеки MCP клиент](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **например MCP Inspector или Python клиентът в този**, урок, за проверка на инструментите, предоставяни от toolbox.
  Toolbox има два шаблона за

endpoint [Роля](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Endpoint | Използвайте го за | Потребител |
| --- | --- | --- |
| Свързване на агенти; винаги предоставя | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Разработчик `default_version` |
| Тестване на конкретна версия преди повишаването ѝ | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | изглежда така |

`{project_endpoint}` Одобрението е отговорност на агента ви
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Toolbox може да зададе на инструмент

. Endpoint-ът `require_approval=always`не **блокира
извикването на този инструмент: агентът пак може да го извика, без никой** `tools/call` да бъде попитан. Собственият код на агента ви трябва да покаже на потребителя името и
аргументите на инструмента, да изчака съгласие и чак тогава да извърши извикването. Само системната подкана
не налага това. Вижте
Налагане на одобрение за инструменти
[насоките за одобрение в](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
Добавяне на LLM към клиента ви [и типизираното](../03-llm-client/README.md),
одобрение в`yes` урок 5.13
[Извеждането на списъка с инструменти не ги изпълнява. Примерите в този урок само ги изброяват.](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Преди да започнете

## Необходими са ви:

Съществуващ проект на Foundry, в който вече има toolbox. За да създадете такъв, следвайте

- Създаване и управление на toolbox
  [или](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  краткото ръководство за toolbox [Ролята](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Foundry User **в проекта** предварителните изисквания
  ([Azure CLI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- с влязъл потребител [в наемателя, който притежава проекта.](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  Node.js 26.14.0 LTS за MCP Inspector и Python 3.13 за Python клиента. `az login` Получаване на endpoint на toolbox
- Използвайте

### endpoint-а за потребители

. Изберете един от следните начини: **Във VS Code изберете** Foundry Toolkit

- от лентата за дейности. Под **Моите ресурси** разгънете проекта си, след това
  **Инструменти**, В раздела **Toolboxes**. копирайте стойността от колоната **URL на endpoint**
  Или изпълнете **и съставете URL адреса според** шаблона за потребители по-горе.
- Запазете го в променлива на средата. В PowerShell: `azd ai toolbox show <toolbox-name>` В bash:
  Стъпка 1: Влизане и получаване на токен

Inspector се нуждае от bearer токен. Вземете краткосрочен Entra токен за Foundry и

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

го запазете в променлива на средата. Никога не поставяйте токен в URL адреса.

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## PowerShell:

bash:
Отнасяйте се към токена като към парола. Не го отпечатвайте, не го споделяйте и не го комитвайте.

Токените, въведени в командния ред, могат да попаднат в хронологията на обвивката или в списъците

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

с процеси, затова изчистете променливата, когато приключите

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> вижте
> Почистване
> Стъпка 2: Извеждане на списъка с инструменти с MCP Inspector (Изпълнете фиксираната версия на Inspector CLI спрямо toolbox. Тя изпраща
> [и](#clean-up-when-you-finish)).

## отпечатва резултата.

PowerShell: `tools/list` bash:
Всеки инструмент в резултата има

,

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

,

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

и `name`, а `description`за инструментите в toolbox — `inputSchema`стойност. Inspector
редактира чувствителните заглавки при отпечатването им. За допълнителни опции на Inspector `_meta.tool_configuration.require_approval` вижте
Проверка и отстраняване на грешки в сървър
Стъпка 3: Извеждане на списъка с инструменти с Python [Скриптът](../13-mcp-inspector/README.md).

## се удостоверява с

който използва повторно вашата [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) сесия. Той се свързва с toolbox, извежда списъка с всички
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
инструменти и отпечатва името, настройката за одобрение и описанието на всеки инструмент. Никога не `az login` извиква инструмент и не отпечатва токена.
От папката
:

Скриптът чете `16-foundry-toolbox/python` от средата. Вместо това можете да копирате

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

в `TOOLBOX_ENDPOINT` и да поставите endpoint-а там;
`.env.example` се игнорира от `.env` Git. Ако променливата липсва, скриптът спира, преди да влезе. `.env` Основната част на скрипта изпраща токена като заглавка и иска списъка с инструментите:
позволява на клиента да се върне към по-старото ръкостискане за връзка, когато

сървърът се нуждае от него. Скриптът отпечатва действително договорената от клиента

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

`mode="auto"` версия на протокола, за да видите коя версия е използвал toolbox.
Примерен изход
само за илюстрация; имената на инструментите, версията и описанията

ще бъдат различни (Ако
се използваше от агент, кодът на агента трябваше да попита):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

потребителя, преди да го извика. `send_email` Други езици
Microsoft поддържа интеграции за toolbox само за

## Python и .NET

, затова този **урок не включва примери за TypeScript, Java или Rust. За да извикате toolbox от** друг език, бихте използвали обикновен MCP Streamable HTTP клиент, получили собствен
Entra токен за
и сами реализирали договора за изпълнение на хостван агент
Използване на toolbox с хостван агент `https://ai.azure.com/.default`Примерите за други езици са планирани за момент, когато това може да бъде показано без
собствен код за влизане.
([Отстраняване на проблеми](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Симптом
Какво да проверите

## HTTP 401

| Токенът е изтекъл или е използвал грешен обхват. Вземете нов токен за | HTTP 403 |
| --- | --- |
| Има две проверки на достъпа: вашата самоличност при извикване на toolbox и toolbox при извикване на всеки последващ инструмент. Първо проверете проекта, версията и ролята си; вижте | Удостоверяване в Toolbox `https://ai.azure.com/.default`. |
| Няма инструменти или са по-малко от очакваното | Проверете името на toolbox и дали версията по подразбиране съдържа инструментите. За MCP, A2A или OpenAPI инструменти проверете връзките и разрешенията им. Вградените инструменти може все още да се подготвят; изчакайте няколко секунди и опитайте отново. [Проверете името на toolbox и дали версията по подразбиране съдържа инструментите. За MCP, A2A или OpenAPI инструменти проверете връзките и разрешенията им. Вградените инструменти може все още да се подготвят; изчакайте няколко секунди и опитайте отново.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Няма инструменти или са по-малко от очакваното | Проверете името на toolbox и дали версията по подразбиране съдържа инструментите. За MCP, A2A или OpenAPI инструменти проверете връзките и разрешенията им. Вградените инструменти може все още да се подготвят; изчакайте няколко секунди и опитайте отново. |
| Инструментите на новата версия не се показват | Крайната точка за потребители предоставя само версията по подразбиране. [Популяризирайте версията](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), или я тествайте чрез крайната точка за разработчици. |
| Нещо друго | Следвайте [Отстраняване на неизправности](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) и [Диагностициране на проблеми при откриването](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Никога не включвайте токени в заявките за поддръжка. |

## Проверете знанията си

1. Коя е управляваната крайна точка на MCP: Foundry Toolkit или Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit е разширението за VS Code.*
2. Инструментът е маркиран като `require_approval=always`. Ще откаже ли toolbox един
   `tools/call` който никой не е одобрил? *Не. Кодът на вашия агент трябва първо да попита потребителя
   първо.*
3. Защо да използвате крайната точка за потребители в агенти? *Тя винаги предоставя версията по подразбиране
   така че можете да популяризирате нова версия, без да променяте кода на агента.*

## Обобщение и следваща стъпка

Foundry Toolbox предоставя достъп до много видове инструменти чрез една крайна точка на MCP, като сте влезли
с Microsoft Entra ID. Изведохте списък с инструментите му с Inspector и Python
без да изпълнявате нито един от тях. Не забравяйте да [почистите](#clean-up-when-you-finish),
след това се върнете към [учебния план](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->