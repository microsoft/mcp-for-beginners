# Напредни MCP примери који се могу покренути

Ови примери су намењени за [спецификацију MCP-а од 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Користите Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, и
`azure-ai-ml` **1.35.2**, са свим прецизно наведеним верзијама у
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Тестови користе `pytest` **9.2.0**.
Захтеви са више размена (MRTR) омогућавају серверу да затражи унос пре него што клијент
поново покуша операцију са одговором.

Пратите [подешавање модула](../README.md#run-and-validate) да бисте направили и активирали
виртуелно окружење. Из `05-AdvancedTopics`, покрените:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Извор | Лекција | Спољна услуга |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) и [клијент](../../../../05-AdvancedTopics/samples/advanced_client.py) | Руковање контекстом, рутирање, медији, напредак, ресурси, упити, MRTR | Ништа; јавни синтетички скупови података |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Безстањни Streamable HTTP, провере/Host/Origin | Ништа; само аритметика, локално и без аутентификације |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Ограничени адаптер тока и чишћење | Ништа; редови порука SDK-а унутар процеса |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Директна замена добављача за Sampling | Конфигурисана примена Foundry модела |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Проверени задатак Azure ML-а и алат за регистроване моделе | Конфигурисани радни простор, задатак и модел |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Два супротстављена агента и судија који користе заједничке MCP доказе | Уметнути клијент добављача |
| [Сервер за претрагу](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Четири алата SerpAPI | Кључ SerpAPI за извршавање уживо |
| [Foundry мост](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Одобрени позиви агентских функција преко модерног MCP-а | Конфигурисани пројекат Foundry |

Тестови симулирају плаћене/услуге у облаку на њиховој граници, никада као резервну опцију за продукцију
Резервна опција. Локални тестови не проверавају Azure/Foundry, SerpAPI ни
дистрибуиране брокере; за њих су потребни припремљени ресурси и акредитиви. Ниједан
успешно положен локални тест не потврђује овлашћења за облак нити његов капацитет.

Повезивање идентитета на контекстном серверу заснива се на кориснику ОС-а који га покреће, што је прикладно
само за локални stdio. Немојте га излагати као заједничку HTTP услугу. Користите
[пример за OAuth](../mcp-oauth2-demo/README.md) и
[безбедносне смернице](../mcp-security/README.md) за заштићене удаљене ресурсе.

За основне API-је SDK-а погледајте
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[позивање функција Foundry-ја](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
и [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Вратите се на [индекс модула](../README.md) да бисте изабрали лекцију и њену вежбу.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->