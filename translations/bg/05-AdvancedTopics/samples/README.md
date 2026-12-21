# Изпълними разширени примери за MCP

Тези примери са насочени към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Използвайте Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, и
`azure-ai-ml` **1.35.2**, с пълните фиксирани версии в
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Тестовете използват `pytest` **9.2.0**.
Заявките с множество обменни цикли (MRTR) позволяват на сървъра да поиска входни данни, преди клиентът
да повтори операция с отговора.

Следвайте [настройката на модула](../README.md#run-and-validate) за да създадете и активирате
От `05-AdvancedTopics`, изпълнете:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Източник | Урок | Външна услуга |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) и [клиент](../../../../05-AdvancedTopics/samples/advanced_client.py) | Обработчици на контекст, маршрутизиране, медии, напредък, ресурси, подкани, MRTR | Няма; публични синтетични тестови данни |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Безсъстоятелен Streamable HTTP, Host/Origin проверки | Няма; само аритметика, локално и без удостоверяване |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Адаптер за потоци с ограничен капацитет и почистване | Няма; опашки на SDK в рамките на процеса |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Директна замяна на доставчика за Sampling | Конфигурирано внедряване на модел във Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Прегледана задача в Azure ML и инструмент за регистриран модел | Конфигурирани работна област, задача и модел |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Двама противопоставени агенти и съдия, работещи със споделени MCP доказателства | Вмъкнат клиент на доставчик |
| [Сървър за търсене](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Четири инструмента на SerpAPI | Ключ за SerpAPI за изпълнение на живо |
| [Мост към Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Одобрени извиквания на функции от агенти чрез съвременния MCP | Конфигуриран проект във Foundry |

Тестовете симулират платените/облачни доставчици на границата им, никога като производствен
резервен вариант. Локалните тестове не проверяват реалните Azure/Foundry, SerpAPI или
разпределени брокери; за тях са нужни осигурени ресурси и идентификационни данни. Нито един
успешно преминал локален тест не е твърдение за разрешение за достъп до облака или за капацитет.

Обвързването на идентичността на контекстния сървър е с потребителя на операционната система, който го стартира, и е подходящо
само за локален stdio. Не го излагайте като споделена HTTP услуга. Използвайте
[примера с OAuth](../mcp-oauth2-demo/README.md) и
[указанията за сигурност](../mcp-security/README.md) за защитени отдалечени ресурси.

За основните API на SDK вижте
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[извикването на функции във Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
и [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Върнете се към [индекса на модулите](../README.md) за да изберете урок и упражнението към него.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->