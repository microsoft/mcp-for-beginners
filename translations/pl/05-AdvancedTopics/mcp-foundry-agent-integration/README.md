# Łączenie agentów Microsoft Foundry z aktualnym MCP

Ta lekcja jest przeznaczona dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj Pythona **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, i `openai` **3.44.0**, przypiętych w pliku
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji, pobierania
i udostępniania zasobów w chmurze. Ukończ [Moduł 09](../../09-CaseStudy/README.md)
oraz [lekcję Entra z etapu 3](../mcp-security-entra/README.md). Testy offline
nie wymagają projektu Foundry; mostek działający na żywo już tak.
Kontrola dostępu oparta na rolach (RBAC) przyznaje uprawnienia za pośrednictwem przypisanych ról.

## Cele nauki

- Odkryj prawdziwy serwer MCP i udostępnij jego narzędzia agentowi Foundry.
- Skonfiguruj punkt końcowy projektu i istniejące wdrożenie modelu.
- Kieruj wywołania funkcji agenta przez oficjalnego klienta MCP o przypiętej wersji.
- Wymagaj zatwierdzenia, zachowuj dane źródłowe i ujawniaj błędy narzędzi.
- Czyść konwersacje i wersje agenta utworzone przez aplikację.

## Dlaczego warto używać mostka działającego po stronie hosta

Ten przykład wykorzystuje **narzędzia funkcji Foundry oraz oficjalnego klienta MCP**
do orkiestracji narzędzi, żądania zatwierdzenia i obsługi odpowiedzi. Nie
zakłada, że hostowane natywne złącze MCP obsługuje docelową wersję specyfikacji.

Mostek [mostek](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) tworzy `PromptAgentDefinition` z
`FunctionTool` definicjami schematów wykrytymi na serwerze MCP. Lokalny host wykonuje
zatwierdzone wywołania funkcji za pomocą `Client(..., mode="2026-07-28")`, a następnie przesyła
`function_call_output` elementy z powrotem przez interfejs API Foundry Responses. Lista
dozwolonych narzędzi obejmuje wyłącznie narzędzie `route_query` tylko do odczytu.

Microsoft Foundry to nazwa produktu; pakiet Python nadal nazywa się
`azure-ai-projects`. Zainstalowany SDK korzysta z `agents.create_version` oraz
`get_openai_client()`, a nie z wątków/i przebiegów ze starszego interfejsu API Persistent Agents.
Każde żądanie Responses zawiera `AgentReference` przypiętą do utworzonej
wersji. Mostek nie korzysta z dostępnego wyłącznie w wersji zapoznawczej punktu końcowego agenta ani po cichu
nie przełącza się na najnowszą wersję utworzoną przez inny proces.

## Mostek a Toolkit i Toolbox

Mostek z tej lekcji to wzorzec kursu, a nie produkt Microsoft: kod hosta
udostępnia agentowi Foundry narzędzia MCP jako narzędzia funkcji i zatwierdza każde
wywołanie. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
to coś innego: zarządzany punkt końcowy MCP w projekcie Foundry. Narzędzie Toolbox
oznaczone jako `require_approval=always` nie blokuje `tools/call`, dlatego kod agenta
nadal musi najpierw zapytać użytkownika, tak jak robi to ten mostek. Zgodność Toolbox z
MCP 2026-07-28 **nie została przetestowana**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) to
rozszerzenie VS Code. Porównanie wszystkich trzech rozwiązań znajdziesz w
[Toolkit a Toolbox i mostek](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Uruchamianie mostka

Utworzenie agenta i wywołanie modelu może wiązać się z opłatami; użyj autoryzowanego
projektu z określonym budżetem.

W `05-AdvancedTopics`, zainstaluj wymagania o przypiętych wersjach, zaloguj się za pomocą
`az login`i użyj punktu końcowego podanego w **swoim** projekcie Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Przyznaj swojej tożsamości wymagane uprawnienia do projektu i modelu. Dostępność modeli,
narzędzi i regionów jest różna; sprawdź ją w projekcie, zamiast
polegać na stałej liście regionów lub nazwie modelu wpisanej na sztywno.

Mostek uruchamia [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) jako lokalny podproces
stdio. Dla każdego żądanego narzędzia sprawdź dokładne argumenty
i wpisz `yes` aby zatwierdzić. Każda inna odpowiedź odrzuca operację. Agent
nie może rozszerzyć listy dozwolonych narzędzi. Pętla kończy się po maksymalnie sześciu odpowiedziach.

Wyniki narzędzi zachowują pole `source` na potrzeby śledzenia pochodzenia. Etykieta źródła nie jest
zewnętrznym cytowaniem; jeśli zamiast tego korzystasz z wyszukiwania w sieci, zachowuj adresy URL i daty
oraz niezależnie weryfikuj twierdzenia. Dane wyjściowe narzędzia nie są zaufaną instrukcją.

## Notatniki

Użyj [notatnika Python](./mcp_support_python.ipynb) aby uruchomić ten sam mostek.
Notatnik [offline](./mcp_support_local.ipynb) obejmuje ćwiczenia z odkrywania, narzędzi,
zasobów, monitów i MRTR, bez poświadczeń Azure.

Lokalny notatnik objaśnia połączenie i granicę orkiestracji narzędzi
zanim wywołasz Foundry.

## Testowanie granic

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testy tworzą instancje aktualnych typów modeli SDK Foundry, pozorują klienta chmurowego
i łączą rzeczywistego, nowoczesnego klienta MCP z serwerem z lekcji. Obejmują
zatwierdzanie i odrzucanie, przesyłanie wyników, odrzucanie nieznanych narzędzi oraz czyszczenie.
Program usuwa wyłącznie konwersację i wersję agenta, które sam utworzył.
Błędy pozostają widoczne, w tym błędy podczas czyszczenia.

Testy offline nie obejmują tworzenia agentów Foundry na żywo, wywoływania modeli,
naliczania opłat ani autoryzacji Entra; wymagają one skonfigurowanych zasobów i
poświadczeń. Testy nie potwierdzają również zgodności natywnych, hostowanych adapterów MCP.
Nie zastępuj mostka
hostowanym narzędziem MCP, dopóki nie zweryfikujesz jego mechanizmu wykrywania, negocjowania wersji,
kierowania żądań HTTP, [żądań z wieloma obiegami](../mcp-protocol-features/README.md#mrtr)
(MRTR), ani zachowania mechanizmu autoryzacji. MRTR pozwala serwerowi zażądać danych wejściowych
zanim klient ponowi operację z odpowiedzią.

## Bezpieczeństwo wdrożenia

W przypadku stdio pobieraj poświadczenia dostawcy ze środowiska lub tożsamości zarządzanej.
Nigdy nie wysyłaj tokenu Foundry jako tokenu MCP. Zdalny zasób MCP
wymaga własnych poświadczeń powiązanych z odbiorcą, metadanych chronionego zasobu i
kontroli autoryzacji; zobacz [Entra ID](../mcp-security-entra/README.md).
Nie stosuj nieograniczonych, niestandardowych nagłówków Authorization ani automatycznego zatwierdzania jako
drogi na skróty.

## Ćwiczenie

Zastąp dozwolone narzędzie testowe jednym z przetestowanych
[narzędzi wyszukiwania](../web-search-mcp/README.md). Zachowaj jego schemat i źródłowe
adresy URL, wymagaj zatwierdzenia i dodaj testy odrzuconych wywołań oraz błędów
ograniczenia liczby żądań. Wykonuj ćwiczenie w chmurze tylko w autoryzowanym projekcie z określonym budżetem.

## Sprawdź i podsumuj

Czy żądanie użycia narzędzia przez model automatycznie je uruchamia? Nie. Mostek sprawdza
listę dozwolonych narzędzi i prosi użytkownika o zatwierdzenie dokładnych argumentów. Wysyła
osobny wynik z powrotem do Foundry i czyści utworzone przez siebie zasoby.

## Materiały źródłowe

- [Wywoływanie funkcji w Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agenci promptów Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Co dalej

**Poprzednia lekcja:** [wyszukiwanie w sieci w czasie rzeczywistym](../mcp-realtimesearch/README.md) ·
**Następna lekcja:** [inżynieria kontekstu](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->