# Integracja MCP z usługami AI dla przedsiębiorstw

Ta lekcja jest przeznaczona dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj języka Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, oraz
`azure-ai-ml` **1.35.2**, przypięte w pliku [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez uwzględnienia konfiguracji, pobierania
i aprowizacji chmury. Ukończ [Moduł 09](../../09-CaseStudy/README.md)
przed powrotem do tej lekcji. W lokalnym środowisku testowym postępuj zgodnie z instrukcjami
[konfiguracji modułu](../README.md#run-and-validate).
Kontrola dostępu oparta na rolach (RBAC) przyznaje uprawnienia za pośrednictwem przypisanych ról.
Microsoft Foundry oferuje usługi do tworzenia aplikacji AI. Azure
Machine Learning (Azure ML) oferuje usługi do zarządzania zadaniami ML i modelami.

## Cele nauki

- Wywołaj skonfigurowany model Azure OpenAI/Foundry z narzędzia MCP.
- Połącz agenta Microsoft Foundry z narzędziami za pośrednictwem oficjalnego klienta MCP.
- Prześlij skonfigurowany przez operatora potok Azure ML i udostępnij metadane modelu.
- Nie umieszczaj poświadczeń chmurowych ani wyboru zasobów w danych wejściowych kontrolowanych przez model.

## Wybierz przykład

Te pliki źródłowe korzystają z aktualnych pakietów SDK. Ich testy używają symulowanych dostawców i
oficjalnych klientów MCP:

| Integracja | Źródło | Granica |
| --- | --- | --- |
| Bezpośrednie generowanie modelu | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Narzędzie MCP wywołuje skonfigurowane wdrożenie Responses API |
| Orkiestracja agenta Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Host mapuje zatwierdzone wywołania funkcji na nowoczesne MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Lokalny serwer udostępnia sprawdzone zadanie i dokładną wersję zarejestrowanego modelu |

MCP przesyła żądania, schematy i wyniki. Wnioskowanie modelu, stan
konwersacji agenta i moc obliczeniowa ML pozostają usługami spoza protokołu.
Ani wykrywanie, ani adnotacja narzędzia nie przyznają uprawnień do korzystania z nich.

## Bezpośrednia konfiguracja modelu i agenta

Postępuj zgodnie z instrukcjami dotyczącymi [bezpośredniego generowania przez dostawcę](../mcp-sampling/README.md) dla
punktu końcowego zgodnego z OpenAI i [integracji z Foundry](../mcp-foundry-agent-integration/README.md)
dla punktu końcowego projektu. Użyj rzeczywistej nazwy wdrożenia z zasobu,
a nie nazwy modelu skopiowanej z samouczka. Typy punktów końcowych nie są zamienne.

`DefaultAzureCredential` korzysta z autoryzowanej tożsamości deweloperskiej lub tożsamości zarządzanej wdrożenia.
Przyznaj tylko role wymagane przez poszczególne usługi.
Token okaziciela usługi modelu nie jest tokenem dostępu MCP; nie przekazuj go
do innego zasobu.

## Konfiguracja Azure ML

Przykład ML nie przyjmuje jako argumentów narzędzia dowolnej subskrypcji, modelu, ścieżki systemu plików
ani wykonywalnego zadania. Operator ustawia:

| Zmienna | Wartość |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Subskrypcja zawierająca obszar roboczy |
| `AZURE_RESOURCE_GROUP` | Grupa zasobów obszaru roboczego |
| `AZURE_ML_WORKSPACE` | Istniejący obszar roboczy |
| `AZURE_ML_JOB_FILE` | Bezwzględna ścieżka do sprawdzonego pliku zadania/YAML potoku |
| `AZURE_ML_MODEL_NAME` | Istniejąca nazwa zarejestrowanego modelu |
| `AZURE_ML_MODEL_VERSION` | Dokładna wersja zarejestrowanego modelu |

Z `05-AdvancedTopics`, przy zainstalowanych przypiętych zależnościach i
autoryzowanej tożsamości:

```powershell
python samples\ml_server.py
```

Skonfiguruj hosta MCP tak, aby uruchamiał to polecenie stdio. `model_metadata` odczytuje
tożsamość i wersję skonfigurowanego modelu. `submit_pipeline` wywołuje
`MLClient.jobs.create_or_update` z zadaniem wczytanym przez `load_job`; narzędzie
zwraca nazwę, identyfikator i stan przesłanego zadania, zamiast twierdzić, że zostało ukończone.
Sprawdzony plik YAML musi odwoływać się do autoryzowanych zasobów obliczeniowych, środowisk i danych wejściowych.

**Przesłanie potoku jest skutkiem ubocznym i może wiązać się z opłatami.** Wymagaj zatwierdzenia przez hosta
i uprawnień RBAC platformy Azure przed wykonaniem. Adnotacje dotyczące działań destrukcyjnych/nieidempotentne
to wskazówki, a nie mechanizm egzekwowania. Nie udostępniaj tego lokalnego
procesu jako zdalnej usługi bez uwierzytelniania ani nie ponawiaj automatycznie
niepewnego przesłania. Wdrożenie nowego punktu końcowego modelu online jest celowo
zadaniem operatora, a nie skutkiem ubocznym ukrytym w wykrywaniu modeli.

## Weryfikacja i ćwiczenie

```powershell
python -m pytest tests\test_providers.py -q
```

Testy korzystają z aktualnych typów modeli SDK i symulacji płatnych/operacji w chmurze.
Nie testują generowania na żywo w Foundry, tworzenia agentów, przesyłania zadań Azure ML,
dostępu do modeli ani wdrażania. Przetestuj je przy użyciu poświadczeń i
skonfigurowanych zasobów; działanie symulacji nie dowodzi, że uprawnienia na żywo są poprawne ani że model jest
dostępny.

Wybierz jedną integrację i określ jej granice dotyczące tożsamości, zgody, przechowywania danych i
kosztów. Przed ćwiczeniem na żywo przetestuj awarię dostawcy i odmowę wykonania operacji.
Zachowaj zwrócone identyfikatory zadań, aby operator mógł sprawdzić lub
anulować zadanie bez ponownego przesyłania.

## Sprawdzenie i podsumowanie

Jeśli `submit_pipeline` zwraca identyfikator zadania, czy trening został ukończony? Nie. Identyfikator
potwierdza przesłanie, a nie ukończenie; osobno sprawdź stan zadania. Host
musi zatwierdzić skutek uboczny, a poświadczenia chmurowe pozostają oddzielone od
autoryzacji MCP.

## Materiały referencyjne

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Wywoływanie funkcji w Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Obsługa SDK Azure OpenAI](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Co dalej

**Poprzedni:** [Studium przypadku modułu 09](../../09-CaseStudy/README.md) ·
**Następny:** [treści multimodalne](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->