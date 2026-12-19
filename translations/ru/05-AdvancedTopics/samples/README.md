# Рабочие расширенные примеры MCP

Эти примеры рассчитаны на [спецификацию MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Используйте Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, и
`azure-ai-ml` **1.35.2**, с полными зафиксированными версиями в
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Тесты используют `pytest` **9.2.0**.
Запросы с несколькими обменами (MRTR) позволяют серверу запросить входные данные, прежде чем клиент
повторит операцию с этим ответом.

Следуйте инструкциям по [настройке модуля](../README.md#run-and-validate) чтобы создать и активировать
виртуальное окружение. Из `05-AdvancedTopics`, выполните:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Источник | Урок | Внешняя служба |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) и [клиент](../../../../05-AdvancedTopics/samples/advanced_client.py) | Обработчики контекста, маршрутизация, медиа, отслеживание выполнения, ресурсы, подсказки, MRTR | Нет; общедоступные синтетические тестовые данные |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP с потоковой передачей без сохранения состояния, проверки Host/проверки Origin | Нет; только арифметические операции, локально и без аутентификации |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Ограниченный адаптер потока и очистка | Нет; очереди SDK в том же процессе |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Прямая замена поставщика для Sampling | Настроенное развёртывание модели Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Проверенное задание Azure ML и инструмент для зарегистрированной модели | Настроенная рабочая область, задание и модель |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Два противостоящих агента и судья, использующие общие данные MCP | Подставляемый клиент поставщика |
| [Сервер поиска](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Четыре инструмента SerpAPI | Ключ SerpAPI для выполнения с реальными данными |
| [Мост Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Одобренные вызовы функций агента через современный MCP | Настроенный проект Foundry |

Тесты имитируют работу платных/облачных провайдеров на границе их интерфейсов, но не используют их в качестве производственного
резервного варианта. Локальные тесты не проверяют работу с реальными Azure/Foundry, SerpAPI или
распределёнными брокерами; для этого нужны выделенные ресурсы и учётные данные. Ни один
успешно пройденный локальный тест не подтверждает наличие облачных разрешений или ресурсов.

Привязка идентификатора сервера контекста основана на пользователе ОС, запустившем его, поэтому сервер подходит
только для локального stdio. Не предоставляйте к нему общий доступ через HTTP. Используйте
[пример OAuth](../mcp-oauth2-demo/README.md) и
[рекомендации по безопасности](../mcp-security/README.md) для защищённых удалённых ресурсов.

Описание базовых API SDK см. в документации:
[SDK для Python](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[вызов функций Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
и [SDK Azure ML](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Вернитесь к [указателю модулей](../README.md) и выберите урок и упражнение к нему.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->