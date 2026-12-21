# Шта је Foundry Toolbox?

**Опционално – потребан је облак.** Ова лекција није део бесплатне почетничке путање.

**Ниво:** Средњи; опционо. **Процењено време:** 15 минута за
практичне кораке ако већ имате алатницу, 30–45 минута ако укључите и
читање. **Предуслов:** [Креирајте клијента](../02-client/README.md),
[Прегледајте сервер и отклањајте грешке](../13-mcp-inspector/README.md), и
[Toolkit, Toolbox и bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Опционална путања:** Након лекције [Прегледајте сервер и отклањајте грешке](../13-mcp-inspector/README.md);
затим се вратите на [путању учења](../README.md#your-learning-path).

> [!WARNING]
> **Потребни су Azure (ресурси који се плаћају).** Потребна вам је Azure претплата,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> пројекат са алатницом и примењеним моделом. Ови ресурси могу да стварају трошкове
> док постоје. Прескочите ову лекцију ако пратите бесплатну почетничку
> путању; ништа касније у курсу не зависи од ње.

<!-- Separate callouts. -->

> Ова лекција је намењена [MCP спецификацији 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Напомена о хостованој крајњој тачки:** Овај циљ се односи на локални код и
алате овог курса, а не на Microsoft-ову хостовану услугу. Ова лекција не потврђује коју верзију MCP-а користи хостована крајња тачка Foundry Toolbox-а, нити је курс
тестирао ту крајњу тачку у односу на
ту верзију. Пре него што се ослоните на било које `2026-07-28`понашање, проверите `2026-07-28`
документацију Foundry Toolbox-а
[и верзију протокола око које се ваш клијент заиста договори;](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
скрипта из 3. корака
[приказује је. Пратите напредак у](#step-3-list-tools-with-python) лекцији
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Чишћење по завршетку

Ова лекција само чита податке из алатнице, па не креира ресурсе. Ако сте
креирали алатницу или пројекат само за ову лекцију, избришите их након тога да бисте
престали да их плаћате:

1. Обришите приступни токен из љуске (погледајте [1. корак](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` у PowerShell-у или `unset TOKEN` у bash-у.
2. Избришите алатницу помоћу
   [Azure Developer CLI-ја](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` верзије 1.25 или новије са `microsoft.foundry` додатком), или је избришите
   на картици Toolboxes у Foundry Toolkit-у:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Када избришете алатницу, њена крајња тачка престаје да ради.
3. Ако сте креирали групу ресурса само за ову лекцију, избришите је
   на Azure порталу или покрените `azd down` из фасцикле пројекта која ју је
   креирала. `azd down` Ово трајно брише све у тој групи ресурса,
   зато немојте то покретати за дељени или постојећи пројекат. Погледајте
   [Чишћење ресурса](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Шта ћете научити

До краја ове лекције моћи ћете да:

- Објасните шта је Foundry алатница и које врсте алата може да обједини.
- Опишете како се агенти повезују са алатницом.
- Пријавите се помоћу Microsoft Entra ID-а и наведете алате алатнице помоћу MCP Inspector-а
  и Python MCP клијента.
- Објасните зашто `require_approval=always` само по себи не зауставља позив алата.

## Toolkit, Toolbox и bridge су различите ствари

**Foundry Toolkit** је проширење за VS Code. **Foundry Toolbox** је управљана
MCP крајња тачка у Foundry пројекту; о њој је реч у овој лекцији.
**MCP bridge** из [лекције 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
је образац курса у ком ваш код прослеђује MCP алате агенту. Погледајте
и [табелу поређења](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) и
речник [термина](../../00-Introduction/glossary.md#foundry-toolbox).

## Шта је алатница?

А [алатница](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
је одабрани скуп алата које Foundry излаже преко **једне крајње тачке компатибилне са MCP-ом
крајње тачке**. Креирате је једном у Foundry пројекту, а сваки агент или MCP клијент
са приступом може да открива и користи њене алате. Подаци за потврду идентитета сваког алата налазе се
у везама пројекта, а не у коду вашег агента.

Свака измена алатнице креира непроменљиву **верзију**. Прва верзија
постаје подразумевана; касније верзије морају бити унапређене да би их `default_version`агенти
видели.

### Врсте алата које алатница може да обједини

Према [листи подржаних алата](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
једна алатница може да комбинује:

- [MCP сервере](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  укључујући [управљане MCP сервере које покрећу простори имена конектора](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Преглед**)
- [OpenAPI алате](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [агент-агент (A2A) алате](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Веб претрагу](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), интерпретатор кода, претрагу датотека, прегледач
  аутоматизацију, Fabric IQ, Work IQ и алатку за подсетнике
- [Претрагу алата](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  која додаје `tool_search` и `call_tool` помоћне алате за велике алатнице
- [Вештине](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Преглед**)

Неки агентски алати не могу да се додају у алатницу, укључујући
[позивање функција](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Није свака врста алата доступна у сваком региону нити са сваким моделом.

## Како се алатница повезује са агентима

Алатница је MCP сервер коме се приступа преко Streamable HTTP-а. Позиваоци шаљу
Microsoft Entra bearer токен за опсег `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Текстуални опис:* агент или MCP клијент шаље MCP захтеве са Entra
токеном једној крајњој тачки алатнице. Алатница прослеђује сваки позив одговарајућем
MCP серверу, OpenAPI алату, A2A агенту или уграђеном алату, користећи податке за потврду идентитета
ускладиштене у везама пројекта.

Уобичајени начини повезивања:

- **Хостовани агенти** са интеграцијама које одржава Microsoft за
  [Python и .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (погледајте [хостоване агенте](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** са [Коришћење Foundry Toolbox-а са LangChain-ом](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Било који MCP клијент**, као што су MCP Inspector или Python клијент из ове
  лекције, ради провере које алате алатница излаже.

Алатница има два [обрасца крајњих тачака](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Улога | Крајња тачка | Намена |
| --- | --- | --- |
| Потрошач | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Повезивање агената; увек опслужује подразумевану верзију `default_version` |
| Програмер | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Тестирање одређене верзије пре унапређивања |

`{project_endpoint}` изгледа овако
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### За одобравање је одговоран ваш агент

Алатница може да означи алат као `require_approval=always`. Крајња тачка **не
блокира позив** `tools/call` за тај алат: агент и даље може да га позове без ичијег одобрења. Код вашег агента мора да прикаже кориснику назив алата и
аргументе, сачека потврду, па тек онда обави позив. Сам системски упит
не спроводи ово обавезно. Погледајте
Спровођење одобравања алата
[смернице за одобравање у](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
Додавање LLM-а клијенту [и типизовано](../03-llm-client/README.md),
одобравање у`yes` лекцији 5.13
[Навођење алата их не покреће. Примери у овој лекцији само наводе алате.](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Навођење алата их не покреће. Примери у овој лекцији само наводе алате.

## Пре него што почнете

Потребно вам је:

- Постојећи Foundry пројекат који већ има алатницу. Да бисте је креирали, пратите
  [Креирање алатнице и управљање њоме](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  или [брзи почетак за алатницу](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Улога **Foundry User** у пројекту
  ([предуслови](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [пријављен](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  у закупца коме припада пројекат. `az login` Node.js 26.14.0 LTS за MCP Inspector и Python 3.13 за Python клијента.
- Node.js 26.14.0 LTS за MCP Inspector и Python 3.13 за Python клијента.

### Преузимање крајње тачке алатнице

Користите **потрошачку** крајњу тачку. Једна од могућности је:

- У VS Code-у изаберите **Foundry Toolkit** на траци активности. У одељку
  **Моји ресурси**, проширите пројекат, а затим **Алати**. На картици **Toolboxes**
  копирајте вредност у колони **Endpoint URL** .
- Или покрените `azd ai toolbox show <toolbox-name>` и направите URL према горњем
  обрасцу за потрошаче.

Сачувајте га у променљиву окружења. У PowerShell-у:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

У bash-у:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 1. корак: Пријављивање и преузимање токена

Inspector-у је потребан bearer токен. Преузмите краткотрајни Entra токен за Foundry и
сачувајте га у променљиву окружења. Никада не стављајте токен у URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Чувајте токен као лозинку. Немојте га исписивати, делити нити предавати у Git.
> Токени унети у командну линију могу да заврше у историји љуске или на списковима
> процеса, па обришите променљиву када завршите (погледајте
> [Чишћење](#clean-up-when-you-finish)).

## 2. корак: Навођење алата помоћу MCP Inspector-а

Покрените закачену верзију Inspector CLI-ја над алатницом. Она шаље `tools/list` и
приказује резултат.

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

Сваки алат у резултату има `name`, `description`, `inputSchema`и
за алате алатнице, вредност `_meta.tool_configuration.require_approval` .
Inspector прикрива осетљива заглавља приликом њиховог исписивања. За више опција Inspector-а
погледајте [Преглед сервера и отклањање грешака](../13-mcp-inspector/README.md).

## 3. корак: Навођење алата помоћу Python-а

Ова [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) скрипта се пријављује помоћу
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
који поново користи вашу `az login` сесију. Повезује се са алатницом, наводи сваки
алат и исписује назив алата, поставку одобравања и опис. Никада не
позива алат нити исписује токен.

Из фасцикле `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Скрипта чита `TOOLBOX_ENDPOINT` из окружења. Уместо тога можете да копирате
`.env.example` у `.env` и тамо налепите крајњу тачку; `.env` игнорише
Git. Ако променљива недостаје, скрипта се зауставља пре пријављивања.

Основни део скрипте шаље токен као заглавље и тражи алате:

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

`mode="auto"` омогућава клијенту да се врати на старије успостављање везе када
је то потребно серверу. Скрипта исписује верзију протокола око које се клијент заиста
договорио, па можете да видите шта је ваша алатница користила.

Пример излаза (служи само као илустрација; називи, верзије и описи ваших алата
биће другачији):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Ако би агент користио `send_email` , његов код би морао да затражи од
корисника одобрење пре позивања.

## Други језици

Microsoft одржава интеграције алатнице само за **Python и .NET** , па ова
лекција не садржи примере за TypeScript, Java или Rust. Да бисте позвали алатницу из
другог језика, користили бисте обичан MCP Streamable HTTP клијент, прибавили сопствени
Entra токен за `https://ai.azure.com/.default`и сами имплементирали уговор о извршавању за хостованог агента
сами
([Коришћење алатнице са хостованим агентом](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Примери за друге језике су планирани када то буде могуће приказати без
прилагођеног кода за пријављивање.

## Решавање проблема

| Симптом | Шта проверити |
| --- | --- |
| HTTP 401 | Токен је истекао или је коришћен погрешан опсег. Преузмите нови токен за `https://ai.azure.com/.default`. |
| HTTP 403 | Постоје две провере приступа: вашег идентитета који позива алатницу и алатнице која позива сваки алат у позадини. Најпре проверите пројекат, верзију и своју улогу; погледајте [Провера идентитета за Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Нема алата или их има мање него што се очекивало | Проверите назив алатнице и да ли подразумевана верзија садржи алате. За MCP, A2A или OpenAPI алате проверите њихове везе и дозволе. Можда је још у току успостављање уграђених алата; сачекајте неколико секунди и покушајте поново. |
| Алатке нове верзије се не појављују | Корисничка крајња тачка опслужује само подразумевану верзију. [Промовишите верзију](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), или је тестирајте помоћу развојне крајње тачке. |
| Још нешто | Пратите [Решавање проблема](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) и [дијагностиковање грешака у откривању](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Никада не укључујте токене у захтеве за подршку. |

## Проверите своје разумевање

1. Која је управљана MCP крајња тачка: Foundry Toolkit или Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit је проширење за VS Code.*
2. Алатка је означена као `require_approval=always`. Да ли ће Foundry Toolbox одбити
   `tools/call` који нико није одобрио? *Не. Код вашег агента мора да пита корисника
   прво.*
3. Зашто у агентима користити корисничку крајњу тачку? *Она увек опслужује подразумевану
   верзију, па можете да промовишете нову верзију без измене кода агента.*

## Резиме и следећи корак

Foundry Toolbox обједињује многе врсте алатки иза једне MCP крајње тачке, уз пријаву
помоћу Microsoft Entra ID-а. Њене алатке сте пописали помоћу Inspector-а и Python-а
а да ниједну нисте покренули. Не заборавите да [очистите](#clean-up-when-you-finish),
а затим се вратите на [путању учења](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->