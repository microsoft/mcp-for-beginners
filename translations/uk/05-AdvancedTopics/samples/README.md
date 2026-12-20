# Приклади розширеного MCP, які можна запускати

Ці приклади призначені для [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Використовуйте Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, і
`azure-ai-ml` **1.35.2**, із повним переліком зафіксованих версій у
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Тести використовують `pytest` **9.2.0**.
Запити з кількома циклами обміну (MRTR) дають змогу серверу запросити введення, перш ніж клієнт
повторно виконає операцію з відповіддю.

Дотримуйтеся інструкцій із [налаштування модуля](../README.md#run-and-validate) для створення й активації
віртуального середовища. У `05-AdvancedTopics`, виконайте:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Джерело | Урок | Зовнішній сервіс |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) і [клієнт](../../../../05-AdvancedTopics/samples/advanced_client.py) | Дескриптори контексту, маршрутизація, медіа, перебіг виконання, ресурси, підказки, MRTR | Немає; загальнодоступні синтетичні тестові дані |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Безстанний Streamable HTTP, перевірки/Host/Origin | Немає; лише арифметика, локально й без автентифікації |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Обмежений потоковий адаптер і очищення | Немає; черги SDK у межах одного процесу |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Пряма заміна провайдера для Sampling | Налаштоване розгортання моделі Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Перевірене завдання Azure ML і інструмент зареєстрованої моделі | Налаштовані робоча область, завдання й модель |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Два агенти з протилежними поглядами та суддя, що використовують спільні докази MCP | Впроваджений клієнт провайдера |
| [Сервер пошуку](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Чотири інструменти SerpAPI | Ключ SerpAPI для виконання із зовнішнім доступом |
| [Міст Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Схвалені виклики функцій агента через сучасний MCP | Налаштований проєкт Foundry |

Тести імітують платних/хмарних провайдерів на їхній межі, а не як виробничий
резервний варіант. Локальні тести не перевіряють роботу з Azure/Foundry, SerpAPI чи
розподіленими брокерами; для цього потрібні підготовлені ресурси й облікові дані. Жоден
успішний локальний тест не підтверджує наявність авторизації чи достатньої місткості хмари.

Прив’язка ідентичності сервера контексту використовує обліковий запис користувача ОС, від імені якого його запущено, і підходить
лише для локального stdio. Не надавайте до нього спільний доступ як до HTTP-сервісу. Скористайтеся
[прикладом OAuth](../mcp-oauth2-demo/README.md) і
[рекомендаціями з безпеки](../mcp-security/README.md) для захищених віддалених ресурсів.

Документацію з відповідних API SDK дивіться в розділах
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[виклики функцій Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
і [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Поверніться до [індексу модуля](../README.md) щоб вибрати урок і відповідну вправу.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->