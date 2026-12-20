# Тестирање и отклањање грешака

Ова лекција се односи на [MCP спецификацију 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Средњи. **Процењено трајање:** 45–90 минута, не рачунајући подешавање.
**Предуслов:** [Inspector](../13-mcp-inspector/README.md) и безбедносну
фазу описану у [путањи учења](../README.md#your-learning-path).

**Путања:**
[Претходно: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Следеће: Примена](../09-deployment/README.md).

Пре него што почнете да тестирате свој MCP сервер, важно је да разумете доступне алате и најбоље праксе за отклањање грешака. Ефикасно тестирање осигурава да се сервер понаша како се очекује и помаже вам да брзо откријете и решите проблеме. У следећем одељку су наведени препоручени приступи за проверу ваше MCP имплементације.

## Преглед

У овој лекцији се обрађује како да изаберете одговарајући приступ тестирању и најефикаснији алат за тестирање.

Фиксни [узводни пролаз за проверу усаглашености](../../.github/conformance/README.md) сада тестира
обе улоге: 37 обавезних сценарија за сервер и 32 обавезна сценарија за Python SDK клијент
сценарија, уз негативне контроле и сачуване доказе о комуникацији на нивоу протокола. Успешан
посао сервера који узима у обзир основну линију и даље приказује познате грешке; то није чиста
провера усаглашености. Пролаз за клијент нема основну линију грешака, а његов документовани
изузетак за застарели mock није доказ о комуникацији на нивоу протокола из јула.

## Циљеви учења

На крају ове лекције моћи ћете да:

- Опишете различите приступе тестирању.
- Користите различите алате за ефикасно тестирање кода.


## Тестирање MCP сервера

MCP пружа алате који вам помажу да тестирате сервере и отклањате грешке у њима:

- **MCP Inspector**: Алат командне линије који може да се покреће и као CLI алат и као визуелни алат.
- **Ручно тестирање**: Можете да користите алат као што је curl за слање веб захтева, али ће послужити било који алат који може да шаље HTTP захтеве.
- **Јединично тестирање**: Можете да користите жељени оквир за тестирање да бисте тестирали функције и сервера и клијента.

### Коришћење MCP Inspector-а

Inspector је направљен помоћу Node.js-а. Команда `npx` може да преузме пакет
ако већ није доступан локално; npm може да кешира преузети пакет.

Алат [MCP Inspector](https://github.com/modelcontextprotocol/inspector) вам помаже да:

- **Откријете могућности сервера**: Аутоматски откријете доступне ресурсе, алате и упите
- **Тестирате извршавање алата**: Испробате различите параметре и видите одговоре у реалном времену
- **Прегледате метаподатке сервера**: Испитате информације о серверу, шеме и конфигурације

Направите [први TypeScript сервер](../01-first-server/solution/typescript/README.md)
и покренете следећу команду из његовог директоријума:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Команда покреће Inspector и изабрани локални сервер. Пратите
приказану везу до веб-интерфејса, изаберите савремено раздобље протокола и
повежите се да бисте прегледали алате, ресурсе и упите сервера.

На следећој слици је приказан Inspector 0.10.2 пре повезивања са локалним сервером;
тренутни интерфејс може да се разликује.

![Ранији Inspector који приказује неповезани Node stdio сервер.](../../../../translated_images/sr/connect.141db0b2bd05f096.webp)

Овај алат можете да покренете и у CLI режиму; у том случају додајете `--cli` атрибут. Ево примера покретања алата у режиму „CLI“, који приказује све алате на серверу:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Ако ваш npm регистар не може да пронађе Inspector 2.18.0, пратите
[упутства за изградњу из изворног кода](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
за алтернативу која користи само CLI.

### Ручно тестирање

Поред покретања алата Inspector ради тестирања могућности сервера, сличан приступ је покретање клијента који подржава HTTP, на пример curl-а.

Савремени HTTP захтеви су независни. Не постоје руковање за успостављање везе нити
ИД сесије протокола. Покрените [основни TypeScript сервер са аутентификацијом](../11-simple-auth/code/basic/typescript/README.md)
на `http://127.0.0.1:8000/mcp`подешавајући `MCP_TOKEN` на локално генерисану
тајну у обе љуске. Следећи пример за Bash користи curl; у PowerShell-у
користите `curl.exe` и одговарајућу синтаксу за променљиве окружења.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Успешни резултати на нивоу протокола садрже `resultType: "complete"`. Откривање и листе
такође садрже метаподатке кеша као што су `ttlMs` и `cacheScope`. Inspector и SDK
помоћне методе могу да нормализују и уклоне ова поља: прегледајте сирове одговоре
приликом провере уговора на нивоу протокола. Неподржане ревизије враћају грешку
`-32022`. Недостајући акредитиви доводе до HTTP 401; одбијени Host и Origin
доводе до HTTP 403. Пример не излаже самостални GET ток.

Користите [аутоматизовани JS/TS скуп тестова протокола](../tests/javascript/README.md) да бисте
поновљиво проверили ове уговоре без акредитива за облак.

### Јединично тестирање

Направите јединичне тестове за своје алате и ресурсе да бисте проверили да ли раде како се очекује. Ево примера кода за тестирање.
Инсталирајте [заједничке предуслове за Python тестирање](../tests/python/README.md),
сачувајте овај пример као `test_example.py`и покрените га у истом окружењу:

```sh
python -m pytest -q test_example.py
```

Успешно покретање приказује један тест.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

Претходни код ради следеће:

- Користи оквир pytest, који вам омогућава да правите тестове као функције и користите assert наредбе.
- Прави MCP сервер са `add` алатом.
- Користи `assert` наредбу за проверу да ли су испуњени одређени услови.

За још примера погледајте [тестове метода за листе у Python SDK-у](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

На основу наведене датотеке можете да тестирате сопствени сервер и проверите да ли су могућности правилно направљене.

Сви главни SDK-ови имају сличне одељке о тестирању, па их можете прилагодити изабраном окружењу за извршавање.

### Три алата, три питања

Успешан резултат једног алата не даје одговор на питање другог алата:

| Доказ | На које питање одговара | Шта не доказује |
| --- | --- | --- |
| Успешан позив у Inspector-у 2.18.0 | Може ли овај клијент да се повеже са овим сервером и једном добије резултат? | Која је ревизија протокола коришћена или како сервер обрађује неисправан унос |
| Враћање пакета | Да ли је инсталирана закачена верзија SDK-а? | Да ли код користи савремени API или обавља преговарање `2026-07-28` |
| Успешан сценарио узводне провере усаглашености | Да ли сервер испуњава један именовани захтев спецификације? | Да ли су ваши алати исправни или да ли пролазе сценарији које нисте покренули |

Ово спремиште покреће закачени узводни пролаз за проверу усаглашености у CI-ју. Водич за
[пролаз за проверу усаглашености](../../.github/conformance/README.md) наводи тачну верзију
пакета, комит и сценарије, као и намерно неисправан
сервер због ког посао мора да падне. Користите га као модел за сопствени CI: закачите
скуп тестова, забележите који су сценарији покренути и задржите један негативни фикстурни пример.

## Проверите своје разумевање

Зашто тестирати неважећи аргумент алата? Тиме се проверава да ли неисправан унос производи
грешку, уместо да се погрешно сматра успешним резултатом.

## Резиме

Користите Inspector за интерактивно истраживање, сирови HTTP за детаље на нивоу протокола, а
аутоматизоване тестове за поновљиве провере.

## Примери 

- [Java калкулатор](../samples/java/calculator/README.md)
- [.NET калкулатор](../samples/csharp/README.md)
- [JavaScript калкулатор](../samples/javascript/README.md)
- [TypeScript калкулатор](../samples/typescript/README.md)
- [Python калкулатор](../samples/python/README.md)

## Додатни ресурси

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Шта следи

- Следеће: [Примена](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->