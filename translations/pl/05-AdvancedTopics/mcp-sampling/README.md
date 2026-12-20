# Wywołuj model bezpośrednio

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj Pythona **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, i
`azure-identity` **1.27.1**, przypiętymi w pliku [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez czasu na konfigurację, pobieranie plików,
i aprowizację w chmurze. Ukończ [moduł 09](../../09-CaseStudy/README.md)
i przygotuj [lokalne środowisko testowe](../README.md#run-and-validate).
Dostawca modelu udostępnia usługę generującą odpowiedzi modelu.
Responses API to interfejs dostawcy używany tutaj do żądania generowania.

## Cele nauki

- Dobieraj parametry generowania do ekstrakcji, objaśnień i burzy mózgów.
- Ograniczaj rozmiar danych wejściowych i wyjściowych, opóźnienia oraz koszty.
- Integruj się bezpośrednio z dostawcą zamiast korzystać z przestarzałego MCP Sampling.
- Oddzielaj cele związane z odtwarzalnością od gwarancji, których usługa modelu nie zapewnia.
- Nie umieszczaj zatwierdzania przez człowieka ani danych uwierzytelniających dostawcy w niezaufanych danych wejściowych modelu.

## Architektura

Serwer [generowania](../../../../05-AdvancedTopics/samples/generation_server.py) udostępnia `generate`
narzędzie za pośrednictwem oficjalnego zestawu SDK MCP. Wywołuje skonfigurowane wdrożenie modelu Microsoft Foundry
za pośrednictwem zgodnego z OpenAI interfejsu Responses API. Transporty MCP
przenoszą żądanie narzędzia i wynik; nie wybierają ani nie uruchamiają modelu.

| Zadanie | Nakład pracy związany z rozumowaniem | Maksymalna liczba tokenów wyjściowych |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Są to ustawienia wstępne aplikacji, a nie pola MCP ani parametry modelu
obsługiwane uniwersalnie. Ten przykład wykorzystuje nakład pracy GPT-5 związany z rozumowaniem za pośrednictwem Responses API;
wybierz wdrożenie obsługujące oba te elementy. Większy nakład pracy może zwiększyć opóźnienia i
zużycie tokenów na rozumowanie. Limit `max_output_tokens` obejmuje tokeny na rozumowanie i
widoczny wynik, więc odpowiedź może być niekompletna, jeśli limit jest zbyt niski.
Nieobsługiwane parametry muszą powodować widoczny błąd; nie ponawiaj po cichu próby przy użyciu innego
modelu ani nie usuwaj ograniczeń.

Nakład pracy związany z rozumowaniem określa, ile model rozumuje; nie jest to parametr
kontrolujący losowość i **nie gwarantuje deterministycznego wyniku**. Zmiany wersji dostawcy,
infrastruktury i niedeterministyczne operacje mogą zmieniać odpowiedzi.
Przypnij wersję wdrożenia, jeśli jest to obsługiwane, zapisuj dane wejściowe ewaluacji i identyfikatory dostawcy
oraz porównuj metryki jakości zamiast obiecywać
identyczne odtworzenie wyników bajt po bajcie.

## Uruchamianie z własnym wdrożeniem

Wywołanie skonfigurowanego modelu może wiązać się z opłatami; używaj autoryzowanego wdrożenia
i pilnuj budżetu.

W `05-AdvancedTopics`, zainstaluj przypięte zależności, zaloguj się za pomocą
`az login`, a następnie ustaw punkt końcowy i **rzeczywistą nazwę wdrożenia**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Punkt końcowy musi używać HTTPS i kończyć się na `/openai/v1/`. `DefaultAzureCredential`
pobiera token dla usługi Foundry; żaden klucz API ani token dostępu użytkownika nie jest
przekazywany jako argument narzędzia. Przyznaj wyłącznie wymaganą rolę wywoływania modelu.
Uruchom ten proces stdio z poziomu hosta MCP lub skonfiguruj hosta tak, aby go uruchamiał.
Nie wysyłaj swobodnie sformułowanych promptów zawierających dane uwierzytelniające ani dane osobowe.

Serwer sprawdza długość danych wejściowych i wartość enum zadania, przekazuje jawne
wdrożenie i ograniczone ustawienie wstępne oraz odrzuca niekompletne lub puste odpowiedzi
dostawcy. Błędy dostawcy stają się błędami narzędzia MCP, a nie zmyśloną
odpowiedzią. Przed dodaniem automatycznych ponowień do
płatnej operacji sprawdź zasady obsługi błędów i ponawiania prób.

## Testowanie bez dostępu do chmury

```powershell
python -m pytest tests\test_providers.py -q
```

Testy wstrzykują atrapę dostawcy i sprawdzają rzeczywiste parametry żądania SDK,
obsługę niekompletnych odpowiedzi oraz propagację błędów. Nie sprawdzają na żywo
generowania w Foundry, które wymaga skonfigurowanego wdrożenia i danych uwierzytelniających.
Testy z atrapą nie potwierdzają dostępności w danym regionie, obsługi modelu ani
autoryzacji w działającym systemie.

## Nadzór człowieka

Ustawienia generowania nie oznaczają zgody, a wywołanie modelu nie jest bezpłatne. Rozdziel trzy
kwestie:

| Kwestia | Gdzie jest omawiana |
| --- | --- |
| **Koszt**: ogranicz liczbę tokenów, opóźnienia, współbieżność i wydatki u dostawcy | [Skalowanie: limity kosztów dostawcy](../mcp-scaling/README.md) oraz powyższe ustawienia wstępne |
| **Zgoda**: zatwierdź przed wysłaniem wiadomości przez narzędzie, wydaniem pieniędzy lub modyfikacją danych | [Praktyki bezpieczeństwa: oceń żądanie narzędzia](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Brakujące dane wejściowe**: serwer potrzebuje od użytkownika wartości, która nie jest poufna | [3.18 — żądania wymagające wielu rund](../../03-GettingStarted/18-multi-round-trip/README.md) |

Używaj 3.18 wyłącznie do zebrania brakujących danych wejściowych. Serwer zwraca
`resultType: "input_required"` z żądaniem elicitation, a klient
ponawia pierwotne wywołanie, przekazując odpowiedź użytkownika. Ta odpowiedź jest danymi wejściowymi, a nie
zgodą na wydanie pieniędzy; nie jest też MCP Sampling: w tej lekcji wywoływany jest
bezpośrednio dostawca modelu.
Do dzienników operacyjnych używaj stderr lub OpenTelemetry; jeśli obsługujesz
logowanie protokołu, uwzględniaj ustawienia wywołującego dla każdego żądania dotyczące poziomu logowania
`io.modelcontextprotocol/logLevel` i nie emituj żadnego dziennika protokołu, jeśli nie zostały ustawione.

## Ćwiczenie

Dodaj przetestowane ustawienie wstępne do streszczania z mniejszym limitem wyjściowym. Oceń
je na tych samych danych wejściowych co `explain`, zmierz opóźnienie i jakość odpowiedzi oraz
zapisz wersję wdrożenia. Wyjaśnij, dlaczego zmiana nakładu pracy związanego z rozumowaniem nie
gwarantuje poprawności ani determinizmu.

## Informacja o starszym rozwiązaniu

MCP Sampling jest przestarzałe w wersji `2026-07-28`; nowe implementacje powinny wywoływać
bezpośrednio interfejsy API dostawców. Podczas utrzymywania zgodności żądania samplingowe
powinny korzystać z MRTR zamiast z niezamówionych `sampling/createMessage` wywołań. Nie dodawaj możliwości
sampling do przykładu.

## Sprawdź i podsumuj

Czy ustawienie nakładu pracy związanego z rozumowaniem na `none` gwarantuje za każdym razem tę samą odpowiedź?
Nie. Wdrożenie i dostawca nadal mogą generować różne wyniki. MCP przenosi
żądanie narzędzia; skonfigurowany dostawca wykonuje generowanie i musi egzekwować
własne mechanizmy kontroli dostępu i kosztów.

## Materiały źródłowe

- [Przestarzałe funkcje](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Punkt końcowy Foundry zgodny z OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Co dalej

**Poprzednie:** [routing](../mcp-routing/README.md) ·
**Następne:** [skalowanie](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->