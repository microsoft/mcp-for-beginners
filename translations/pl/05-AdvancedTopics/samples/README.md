# Uruchamialne zaawansowane przykłady MCP

Te przykłady są przeznaczone dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj Pythona **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, oraz
`azure-ai-ml` **1.35.2**, z kompletnymi przypiętymi wersjami w
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testy używają `pytest` **9.2.0**.
Żądania wieloetapowej wymiany (MRTR) umożliwiają serwerowi zażądanie danych wejściowych, zanim klient
ponowi operację z odpowiedzią.

Postępuj zgodnie z [instrukcjami konfiguracji modułu](../README.md#run-and-validate) aby utworzyć i aktywować
środowisko wirtualne. W `05-AdvancedTopics`, uruchom:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Źródło | Lekcja | Usługa zewnętrzna |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) oraz [klient](../../../../05-AdvancedTopics/samples/advanced_client.py) | Obsługa kontekstu, routing, multimedia, postęp, zasoby, prompti, MRTR | Brak; publiczne syntetyczne dane testowe |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Bezstanowy Streamable HTTP, sprawdzanie/Host/Origin | Brak; wyłącznie działania arytmetyczne, lokalnie i bez uwierzytelniania |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adapter ograniczający strumień i sprzątanie po użyciu | Brak; kolejki SDK w obrębie procesu |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Bezpośredni zamiennik dostawcy dla Sampling | Skonfigurowane wdrożenie modelu Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Zweryfikowane zadanie Azure ML i narzędzie do zarejestrowanego modelu | Skonfigurowany obszar roboczy, zadanie i model |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dwaj agenci o przeciwnych stanowiskach oraz sędzia korzystający ze wspólnych dowodów MCP | Wstrzyknięty klient dostawcy |
| [Serwer wyszukiwania](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Cztery narzędzia SerpAPI | Klucz SerpAPI do działania na żywo |
| [Most Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Zatwierdzone wywołania funkcji agenta za pośrednictwem nowoczesnego MCP | Skonfigurowany projekt Foundry |

Testy mockują płatnych/dostawców chmurowych na ich granicy, nigdy jako produkcyjnego
zastępstwa. Testy lokalne nie obejmują działających usług Azure/Foundry, SerpAPI ani
rozproszonych brokerów; wymagają one przygotowanych zasobów i poświadczeń. Żaden
pomyślny test lokalny nie potwierdza autoryzacji ani dostępnej mocy obliczeniowej w chmurze.

Powiązanie tożsamości serwera kontekstu wskazuje użytkownika systemu operacyjnego, który go uruchomił; nadaje się
wyłącznie do lokalnego stdio. Nie udostępniaj go jako współdzielonej usługi HTTP. Użyj przykładu
[OAuth](../mcp-oauth2-demo/README.md) oraz
[wskazówek dotyczących bezpieczeństwa](../mcp-security/README.md) dla chronionych zasobów zdalnych.

Informacje o podstawowych interfejsach API SDK znajdziesz w
[SDK Pythona](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[wywoływaniu funkcji Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
oraz [SDK Azure ML](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Wróć do [indeksu modułów](../README.md) aby wybrać lekcję i jej ćwiczenie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->