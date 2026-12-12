# Тестване и отстраняване на грешки

Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Средно. **Ориентировъчно време:** 45–90 минути, без времето за настройка.
**Предварително условие:** [Inspector](../13-mcp-inspector/README.md) и сигурността
етап, описан в [учебния план](../README.md#your-learning-path).

**Път:**
[Предишен: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Следващ: Разгръщане](../09-deployment/README.md).

Преди да започнете да тествате своя MCP сървър, е важно да разберете наличните инструменти и най-добрите практики за отстраняване на грешки. Ефективното тестване гарантира, че сървърът ви се държи според очакванията, и ви помага бързо да откривате и отстранявате проблеми. В следващия раздел са описани препоръчителните подходи за проверка на вашата MCP реализация.

## Общ преглед

В този урок ще научите как да изберете подходящия метод за тестване и най-ефективния инструмент за него.

Фиксираният [шлюз на upstream проекта](../../.github/conformance/README.md) вече тества
и двете роли: 37 задължителни сценария за сървъра и 32 задължителни сценария за клиентите на Python SDK
с отрицателни контроли и запазени доказателства на ниво протокол. Успешна
задача за сървъра, отчитаща базовите резултати, продължава да показва известните си неуспехи; тя не е успешно преминала
проверка за съответствие. Шлюзът за клиента няма базови данни за неуспехи, а описаното
изключение за наследени mock обекти не е доказателство на ниво протокол от юли.

## Цели на обучението

В края на този урок ще можете да:

- Описвате различни подходи за тестване.
- Използвате различни инструменти за ефективно тестване на кода си.


## Тестване на MCP сървъри

MCP предоставя инструменти за тестване и отстраняване на грешки в сървърите ви:

- **MCP Inspector**: Инструмент за командния ред, който може да се изпълнява както като CLI инструмент, така и с графичен интерфейс.
- **Ръчно тестване**: Можете да използвате инструмент като curl за изпращане на уеб заявки, но ще свърши работа всеки инструмент, който може да изпраща HTTP заявки.
- **Модулно тестване**: Можете да използвате предпочитаната от вас платформа за тестване, за да проверите функционалността както на сървъра, така и на клиента.

### Използване на MCP Inspector

Inspector е създаден с Node.js. Командата `npx` може да изтегли пакет
ако той все още не е наличен локално; npm може да кешира изтегления пакет.

Инструментът [MCP Inspector](https://github.com/modelcontextprotocol/inspector) помага ви да:

- **Откривате възможностите на сървъра**: Автоматично откривате наличните ресурси, инструменти и подкани
- **Тествате изпълнението на инструменти**: Пробвате различни параметри и виждате отговорите в реално време
- **Преглеждате метаданните на сървъра**: Проверявате информацията за сървъра, схемите и конфигурациите

Компилирайте [първия TypeScript сървър](../01-first-server/solution/typescript/README.md)
и изпълнете следната команда от неговата директория:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Командата стартира Inspector и избрания локален сървър. Отворете
показаната връзка към уеб интерфейса, изберете съвременната ера на протокола и
се свържете, за да разгледате инструментите, ресурсите и подкани на сървъра.

На следващото изображение е показан Inspector 0.10.2 преди свързване с локален сървър;
текущият интерфейс може да се различава.

![По-стара версия на Inspector с изключен Node stdio сървър.](../../../../translated_images/bg/connect.141db0b2bd05f096.webp)

Можете също да изпълните този инструмент в CLI режим, като добавите атрибута `--cli` . Ето пример за изпълнение на инструмента в режим „CLI“, който извежда списък с всички инструменти на сървъра:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Ако вашият npm регистър не намира Inspector 2.18.0, използвайте
[инструкциите за компилиране от изходния код](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
като алтернатива само за CLI.

### Ръчно тестване

Освен че можете да използвате инструмента Inspector за тестване на възможностите на сървъра, можете да приложите подобен подход и да изпълните клиент, който поддържа HTTP, например curl.

Съвременните HTTP заявки са независими. Няма ръкостискане при инициализация или
идентификатор на протоколна сесия. Стартирайте [основния удостоверен TypeScript сървър](../11-simple-auth/code/basic/typescript/README.md)
на `http://127.0.0.1:8000/mcp`, като зададете `MCP_TOKEN` тайна, генерирана локално,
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

Успешните резултати на ниво протокол съдържат `resultType: "complete"`. Откриването и списъците
също включват метаданни за кеша, например `ttlMs` и `cacheScope`. Удобните методи на Inspector и SDK
могат да нормализират тези полета и да ги премахнат: при проверка на договора на ниво протокол
проверявайте необработените отговори. Неподдържаните ревизии връщат грешка
`-32022`. При липса на идентификационни данни се връща HTTP 401; отхвърлени Host и Origin
връщат 403. Примерът не предоставя самостоятелен GET поток.

Използвайте [автоматизирания набор от протоколни тестове за JS/и TS](../tests/javascript/README.md) за да
проверявате тези договори по възпроизводим начин, без идентификационни данни за облака.

### Модулно тестване

Създайте модулни тестове за инструментите и ресурсите си, за да се уверите, че работят според очакванията. Ето примерен код за тестване.
Инсталирайте [общите изисквания за тестване на Python](../tests/python/README.md),
запишете този пример като `test_example.py`, а след това го изпълнете в същата среда:

```sh
python -m pytest -q test_example.py
```

Успешното изпълнение отчита един тест.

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

Предходният код изпълнява следното:

- Използва рамката pytest, която ви позволява да създавате тестове като функции и да използвате оператори assert.
- Създава MCP сървър с `add` инструмент.
- Използва оператор `assert` за проверка дали са изпълнени определени условия.

За още примери вижте [тестовете на Python SDK за методите на списъците](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

С помощта на горния файл можете да тествате собствения си сървър, за да се уверите, че възможностите се създават както трябва.

Всички основни SDK имат подобни раздели за тестване, така че можете да ги адаптирате към избраната от вас среда за изпълнение.

### Три инструмента, три въпроса

Успешният резултат от един инструмент не дава отговор на въпроса на друг инструмент:

| Доказателство | На кой въпрос отговаря | Какво не доказва |
| --- | --- | --- |
| Успешно извикване в Inspector 2.18.0 | Може ли този клиент да се свърже с този сървър и да получи резултат веднъж? | Коя ревизия на протокола е била използвана или как сървърът обработва невалидни данни |
| Възстановяване на пакетите | Инсталирана ли е закачената версия на SDK? | Че кодът използва съвременния API или договаря `2026-07-28` |
| Успешно преминал upstream сценарий за съответствие | Отговаря ли сървърът на едно конкретно изискване на спецификацията? | Че инструментите ви са правилни или че ще преминат неизпълнените сценарии |

Това хранилище изпълнява в CI закачен upstream шлюз за проверка на съответствието. В
[ръководството за шлюза за проверка на съответствието](../../.github/conformance/README.md) са посочени точните
версия на пакета, комит и сценарии, както и умишлено повреден
сървър, който трябва да доведе до неуспех на задачата. Използвайте го като модел за собствения си CI: закачете
набора, запишете кои сценарии са изпълнени и запазете един отрицателен тестов случай.

## Проверете знанията си

Защо да тествате невалиден аргумент на инструмент? Така проверявате дали невалидният вход води до
грешка, а не се приема погрешно за успешен резултат.

## Обобщение

Използвайте Inspector за интерактивно проучване, необработени HTTP заявки за подробности на ниво протокол и
автоматизирани тестове за повторяеми проверки.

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