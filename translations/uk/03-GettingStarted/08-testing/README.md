# Тестування та налагодження

У цьому уроці розглядається [специфікація MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Рівень:** Середній. **Орієнтовний час:** 45–90 хвилин, без урахування налаштування.
**Попередня умова:** [Inspector](../13-mcp-inspector/README.md) і етап безпеки
описаний у [навчальному маршруті](../README.md#your-learning-path).

**Маршрут:**
[Попередній: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Далі: Розгортання](../09-deployment/README.md).

Перш ніж почати тестувати сервер MCP, важливо ознайомитися з доступними інструментами та найкращими практиками налагодження. Ефективне тестування гарантує, що сервер працює як очікується, і допомагає швидко виявляти та усувати проблеми. У наступному розділі наведено рекомендовані способи перевірки реалізації MCP.

## Огляд

У цьому уроці розглянуто, як вибрати належний підхід до тестування та найефективніший інструмент для нього.

Тепер [зафіксований upstream-гейт](../../.github/conformance/README.md) перевіряє
обидві ролі: 37 обов’язкових сценаріїв сервера та 32 обов’язкові сценарії клієнта Python SDK
із негативними контрольними тестами та збереженими доказами на рівні протоколу. Успішне
з урахуванням базового рівня завдання для сервера все одно звітує про відомі збої; це не означає успішного проходження перевірки
на відповідність. Для клієнтського гейту базового рівня збоїв немає, а задокументований виняток для застарілої імітації
не є доказом роботи протоколу в липні.

## Навчальні цілі

Після завершення цього уроку ви зможете:

- Описувати різні підходи до тестування.
- Ефективно тестувати код за допомогою різних інструментів.


## Тестування серверів MCP

У MCP є інструменти для тестування та налагодження серверів:

- **MCP Inspector**: Інструмент командного рядка, який можна запускати як утиліту CLI або використовувати у візуальному режимі.
- **Ручне тестування**: Для виконання вебзапитів можна використовувати, наприклад, curl, але підійде будь-який інструмент, здатний працювати з HTTP.
- **Модульне тестування**: Ви можете використовувати улюблений фреймворк тестування, щоб перевірити функції як сервера, так і клієнта.

### Використання MCP Inspector

Inspector створено на Node.js. Команда `npx` може завантажити пакет
якщо його ще немає локально; npm може кешувати завантажений пакет.

Інструмент [MCP Inspector](https://github.com/modelcontextprotocol/inspector) допомагає:

- **Виявляти можливості сервера**: Автоматично виявляти доступні ресурси, інструменти та підказки
- **Тестувати виконання інструментів**: Перевіряти різні параметри та бачити відповіді в реальному часі
- **Переглядати метадані сервера**: Перевіряти відомості про сервер, схеми та конфігурації

Створіть [перший сервер TypeScript](../01-first-server/solution/typescript/README.md)
і виконайте в його каталозі таку команду:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Команда запускає Inspector і вибраний локальний сервер. Перейдіть за
відображеним посиланням до вебінтерфейсу, виберіть сучасну версію протоколу та
підключіться, щоб перевірити інструменти, ресурси й підказки сервера.

На наступному зображенні показано Inspector 0.10.2 до підключення локального сервера;
поточний інтерфейс може відрізнятися.

![Попередня версія Inspector із відключеним сервером Node stdio.](../../../../translated_images/uk/connect.141db0b2bd05f096.webp)

Також цей інструмент можна запустити в режимі CLI; у такому разі додайте `--cli` атрибут. Ось приклад запуску інструмента в режимі «CLI», який виводить список усіх інструментів сервера:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Якщо у вашому реєстрі npm не знайдеться Inspector 2.18.0, скористайтеся
[інструкціями зі збирання з вихідного коду](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
для варіанта лише з CLI.

### Ручне тестування

Окрім перевірки можливостей сервера за допомогою Inspector, можна скористатися клієнтом, який працює з HTTP, наприклад curl.

Сучасні HTTP-запити незалежні. Немає ані рукостискання ініціалізації, ані
ідентифікатора сеансу протоколу. Запустіть [базовий сервер TypeScript із автентифікацією](../11-simple-auth/code/basic/typescript/README.md)
на `http://127.0.0.1:8000/mcp`і вкажіть `MCP_TOKEN` секрет, створений локально,
в обох оболонках. У наведеному прикладі Bash використовується curl; у PowerShell
використовуйте `curl.exe` і відповідний синтаксис змінних середовища.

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

Успішні результати на рівні протоколу містять `resultType: "complete"`. Відповіді на запити виявлення та списків
також містять метадані кешу, як-от `ttlMs` і `cacheScope`. Зручні методи Inspector і SDK
можуть нормалізувати ці поля та прибрати їх: під час перевірки відповідності протоколу
перевіряйте сирі відповіді. Для непідтримуваних ревізій повертається помилка
`-32022`. За відсутності облікових даних повертається HTTP 401; за відхилених Host і Origin
повертається 403. У прикладі немає окремого потоку GET.

Використовуйте [автоматизований набір тестів протоколу JS/TS](../tests/javascript/README.md) щоб
відтворювано перевіряти ці контракти без облікових даних хмарних сервісів.

### Модульне тестування

Створюйте модульні тести для інструментів і ресурсів, щоб переконатися, що вони працюють як очікується. Ось приклад коду для тестування.
Установіть [спільні вимоги для тестування Python](../tests/python/README.md),
збережіть цей приклад як файл `test_example.py`і запустіть його в тому самому середовищі:

```sh
python -m pytest -q test_example.py
```

У разі успішного виконання буде повідомлено про один тест.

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

У наведеному вище коді виконуються такі дії:

- Використовується фреймворк pytest, який дає змогу створювати тести у вигляді функцій і застосовувати інструкції assert.
- Створюється сервер MCP з `add` інструментом.
- Використовується інструкція `assert` для перевірки виконання певних умов.

Більше прикладів див. у [тестах методів списків Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

За допомогою наведеного вище файла можна перевірити власний сервер і переконатися, що можливості створюються належним чином.

У всіх основних SDK є подібні розділи про тестування, тож ви можете адаптувати приклади до вибраного середовища виконання.

### Три інструменти — три запитання

Успішний результат одного інструмента не відповідає на запитання, призначене для іншого:

| Доказ | На яке запитання він відповідає | Чого він не доводить |
| --- | --- | --- |
| Успішний виклик в Inspector 2.18.0 | Чи може цей клієнт підключитися до цього сервера й один раз отримати результат? | Яку ревізію протоколу було використано або як сервер обробляє некоректні дані |
| Відновлення пакета | Чи встановлено зафіксовану версію SDK? | Що код використовує сучасний API або узгоджує версію протоколу `2026-07-28` |
| Успішний сценарій upstream-перевірки на відповідність | Чи відповідає сервер одній конкретній вимозі специфікації? | Що ваші інструменти працюють правильно або що успішно пройдуть сценарії, які ви не запускали |

Цей репозиторій запускає в CI зафіксований upstream-гейт перевірки на відповідність. У
[посібнику з гейта перевірки на відповідність](../../.github/conformance/README.md) наведено точні
версію пакета, коміт і сценарії, а також сервер із навмисно внесеною помилкою,
через яку завдання має завершитися невдало. Використовуйте його як зразок для власного CI: зафіксуйте версію
набору тестів, записуйте, які сценарії запускалися, і залиште одну негативну тестову заготовку.

## Перевірте засвоєне

Навіщо тестувати некоректний аргумент інструмента? Це перевіряє, що некоректні дані призводять до
помилки, а не помилково сприймаються як успішний результат.

## Підсумок

Використовуйте Inspector для інтерактивного дослідження, сирі HTTP-запити для перегляду деталей протоколу, а
автоматизовані тести — для відтворюваних перевірок.

## Приклади 

- [Калькулятор Java](../samples/java/calculator/README.md)
- [Калькулятор .NET](../samples/csharp/README.md)
- [Калькулятор JavaScript](../samples/javascript/README.md)
- [Калькулятор TypeScript](../samples/typescript/README.md)
- [Калькулятор Python](../samples/python/README.md)

## Додаткові ресурси

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Що далі

- Далі: [Розгортання](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->