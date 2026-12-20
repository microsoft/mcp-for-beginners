# Тестване и отстраняване на грешки

Този урок е съобразен със спецификацията [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Средно. **Планирано време:** 45–90 минути, без времето за настройка.
**Предварително условие:** [Inspector](../13-mcp-inspector/README.md) и етапа по сигурността,
описан в [учебния път](../README.md#your-learning-path).

**Път:**
[Предишна: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Следваща: Разгръщане](../09-deployment/README.md).

Преди да започнете да тествате MCP сървъра си, е важно да разберете какви инструменти и най-добри практики за отстраняване на грешки са налични. Ефективното тестване гарантира, че сървърът ви се държи според очакванията, и ви помага бързо да откривате и отстранявате проблеми. В следващия раздел са описани препоръчителни подходи за проверка на вашата MCP имплементация.

## Общ преглед

В този урок ще научите как да изберете подходящия метод за тестване и най-ефективния инструмент за тестване.

Фиксираният [upstream gate](../../.github/conformance/README.md) вече проверява
и двете роли: 37 задължителни сценария за сървъра и 32 задължителни сценария за клиента на Python SDK,
включително отрицателни контроли и запазени данни от обмена. Успешна
задача на сървъра, отчитаща базовата линия, все пак посочва известните му грешки; това не е чисто
преминаване на проверката за съответствие. Клиентската проверка няма базова линия за грешки и документираното ѝ
изключение за остарял mock не представлява данни от обмена за юли.

## Цели на обучението

В края на този урок ще можете да:

- Описвате различни подходи за тестване.
- Използвате различни инструменти за ефективно тестване на кода си.


## Тестване на MCP сървъри

MCP предоставя инструменти, с които можете да тествате сървърите си и да отстранявате грешки в тях:

- **MCP Inspector**: Инструмент за командния ред, който може да се използва както като CLI инструмент, така и като визуален инструмент.
- **Ръчно тестване**: Можете да използвате инструмент като curl за изпращане на уеб заявки, но всеки инструмент, който може да изпраща HTTP заявки, ще свърши работа.
- **Модулно тестване**: Можете да използвате предпочитаната от вас рамка за тестване на функциите както на сървъра, така и на клиента.

### Използване на MCP Inspector

Inspector е създаден с Node.js. Командата `npx` може да изтегли пакет
ако той все още не е наличен локално; npm може да кешира изтегления пакет.

Инструментът [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ви помага да:

- **Откривате възможностите на сървъра**: Откривате автоматично наличните ресурси, инструменти и подкани
- **Тествате изпълнението на инструменти**: Пробвате различни параметри и виждате отговорите в реално време
- **Преглеждате метаданните на сървъра**: Разглеждате информацията за сървъра, схемите и конфигурациите

Създайте [TypeScript сървър от нулата](../01-first-server/solution/typescript/README.md)
и изпълнете следната команда от неговата директория:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Командата стартира Inspector и избрания локален сървър. Отворете
показаната връзка към уеб интерфейса, изберете модерната ера на протокола и
се свържете, за да проверите инструментите, ресурсите и подкaните на сървъра.

Следващото изображение показва Inspector 0.10.2 преди свързването към локален сървър;
текущият интерфейс може да изглежда различно.

![По-ранна версия на Inspector, показваща изключен Node stdio сървър.](../../../../translated_images/bg/connect.141db0b2bd05f096.webp)

Можете също да стартирате този инструмент в CLI режим; в такъв случай добавете `--cli` атрибута. Ето пример за стартиране на инструмента в режим „CLI“, който изброява всички инструменти на сървъра:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Ако npm registry не може да намери Inspector 2.18.0, използвайте
[инструкциите за изграждане от изходния код](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
като алтернатива само за CLI.

### Ръчно тестване

Освен да стартирате инструмента Inspector за тестване на възможностите на сървъра, можете да използвате подобен подход и да стартирате клиент, който поддържа HTTP, например curl.

Съвременните HTTP заявки са независими. Няма handshake за инициализация или
идентификатор на протоколна сесия. Стартирайте [основния TypeScript сървър с удостоверяване](../11-simple-auth/code/basic/typescript/README.md)
на `http://127.0.0.1:8000/mcp`, като зададете `MCP_TOKEN` секрет, генериран локално,
и в двете обвивки. Следващият пример за Bash използва curl; в PowerShell
използвайте `curl.exe` и съответния синтаксис за променливи на средата.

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

Успешните резултати от обмена съдържат `resultType: "complete"`. Резултатите от откриването и списъците
също включват метаданни за кеша, като например `ttlMs` и `cacheScope`. Inspector и помощните методи на SDK
могат да премахнат тези полета при нормализирането: проверявайте суровите отговори,
когато валидирате договора за обмен. Неподдържаните версии връщат грешка
`-32022`. При липса на удостоверителни данни се връща HTTP 401; отхвърлените Host и Origin
връщат 403. Примерът не предоставя самостоятелен GET поток.

Използвайте [автоматизирания JS/TS набор от тестове на протокола](../tests/javascript/README.md) за да
проверявате тези договори възпроизводимо, без удостоверителни данни за облака.

### Модулно тестване

Създайте модулни тестове за инструментите и ресурсите си, за да сте сигурни, че работят според очакванията. Ето примерен код за тестване.
Инсталирайте [споделените изисквания за тестване на Python](../tests/python/README.md),
запазете този пример като `test_example.py`, и го изпълнете в същата среда:

```sh
python -m pytest -q test_example.py
```

При успешно изпълнение се отчита един тест.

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

Предходният код прави следното:

- Използва рамката pytest, която ви позволява да създавате тестове като функции и да използвате инструкции assert.
- Създава MCP сървър с `add` инструмент.
- Използва `assert` инструкция, за да провери дали са изпълнени определени условия.

За още примери вижте [тестовете на методите за списъци в Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

С помощта на горния файл можете да тествате собствения си сървър, за да се уверите, че възможностите се създават както трябва.

Всички основни SDK имат подобни раздели за тестване, така че можете да ги адаптирате към избраната от вас среда за изпълнение.

### Три инструмента, три въпроса

Успешният резултат от един инструмент не отговаря на въпроса на друг инструмент:

| Доказателство | На какъв въпрос отговаря | Какво не доказва |
| --- | --- | --- |
| Успешно извикване в Inspector 2.18.0 | Може ли този клиент да се свърже с този сървър и да получи резултат веднъж? | Коя версия на протокола е използвана или как сървърът обработва невалидни входни данни |
| Възстановяване на пакетите | Инсталирана ли е фиксираната версия на SDK? | Че кодът използва модерния API или договаря `2026-07-28` |
| Успешно преминат сценарий от upstream проверка за съответствие | Изпълнява ли сървърът едно конкретно изискване на спецификацията? | Че инструментите ви са правилни или че сценарии, които не сте изпълнили, ще преминат |

Това хранилище изпълнява в CI фиксиран upstream набор от проверки за съответствие. В
[ръководството за набора от проверки за съответствие](../../.github/conformance/README.md) са посочени точното
версия на пакета, commit и сценарии; включено е и умишлено повредено
сървърно приложение, което трябва да доведе до неуспешна задача. Използвайте го като модел за своя CI: фиксирайте
набора, записвайте кои сценарии са изпълнени и включете една отрицателна тестова фикстура.

## Проверете разбирането си

Защо да тествате невалиден аргумент на инструмент? Така проверявате дали невалидните входни данни водят до
грешка, вместо да бъдат приети погрешно за успешен резултат.

## Обобщение

Използвайте Inspector за интерактивно проучване, сурови HTTP заявки за подробности по обмена, а
автоматизираните тестове — за повторяеми проверки.

## Примери 

- [Калкулатор на Java](../samples/java/calculator/README.md)
- [Калкулатор на .NET](../samples/csharp/README.md)
- [Калкулатор на JavaScript](../samples/javascript/README.md)
- [Калкулатор на TypeScript](../samples/typescript/README.md)
- [Калкулатор на Python](../samples/python/README.md)

## Допълнителни ресурси

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Какво следва

- Следващо: [Разгръщане](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->