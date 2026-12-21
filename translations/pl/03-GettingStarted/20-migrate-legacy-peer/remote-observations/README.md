# Obserwacja hostowanego punktu końcowego bez zakładania jego wersji

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lokalne laboratorium migracji potwierdza lipcowe zachowanie kursu. Usługa hostowana stanowi
osobną obserwację, a nie gwarancję. Te datowane zrzuty pokazują publiczny
[punkt końcowy Microsoft Learn MCP](https://github.com/MicrosoftDocs/mcp) odpowiadający
klientowi SDK. Nie wywołano żadnego narzędzia, nie podano danych uwierzytelniających ani nie użyto płatnego
zasobu.

## Zaobserwowano 5 grudnia 2026 r.

Klient: Python 3.13.14, `mcp==2.3.0`Windows. Punkt końcowy:
`https://learn.microsoft.com/api/mcp`.

| Czas rozpoczęcia UTC | Tryb i dowody | Wynik | Co to potwierdza |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Wymagany nowoczesny](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), jedno `server/discover` żądanie z lipcowym `_meta` | HTTP 200 z treścią JSON-RPC `-32601`: `Method 'server/discover' is not available.` Klient kończy działanie z kodem 1 i nie wysyła żadnego `initialize`. | Ta próba nie potwierdziła obsługi lipcowej wersji. Sam sukces HTTP nie oznacza sukcesu RPC. Sam błąd nie pozwala stwierdzić, że używana jest starsza wersja. |
| 01:47:56.823829 | [Jawny tryb legacy](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), osobne połączenie z `initialize`, `notifications/initialized`oraz `tools/list` | Uzgadnianie zażądało wersji 2025-11-25, a serwer wybrał **2025-06-18**. Jedyna strona katalogu wymieniła `microsoft_docs_search`, `microsoft_code_sample_search`oraz `microsoft_docs_fetch`bez następnego kursora. | Zarejestrowane połączenie używało wersji 2025-06-18. Samo wyświetlenie narzędzi nie potwierdza ich działania, obsługi lipcowej wersji, dostarczania subskrypcji ani obsługi rozszerzeń. |

Niepowodzenie nowoczesnego trybu jest oczekiwanym wynikiem w przypadku tej datowanej obserwacji,
a nie zezwoleniem na ciche przejście na starszą wersję. Drugie polecenie poniżej stanowi osobny,
jawny wybór zgodności. Błąd HTTP 401 lub 403 oznacza problem z autoryzacją,
a nie dowód używania starszego protokołu; obserwator zgłasza błąd zamiast zapisywać
udane działanie w starszym trybie.

Są to zdekodowane ramki JSON-RPC i obserwacje statusów HTTP, a nie przechwycenie pakietów.
zrzutu. `event` Wpisy to notatki rejestratora. Starszy SDK podjął również próbę wykonania swoich
czynności porządkowych w warstwie transportu; dwa wpisy ze statusem HTTP 405 nie zawierają metody RPC i
nie wskazują wersji protokołu. Żaden z tych śladów nie rejestruje danych uwierzytelniających HTTP,
plików cookie ani uchwytów sesji.
Instrukcje serwera i opisy narzędzi w zrzucie to niezaufane dane,
a nie instrukcje dla czytelnika ani zezwolenie na wywoływanie narzędzi.

## Odtwórz to świadomie

Zwykłe laboratorium i CI działają w trybie offline. Po wykonaniu
[konfiguracji Pythona](../solution/python/README.md#prerequisites-and-setup), uruchom z
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

W przypadku powyższej obserwacji oczekiwany jest kod wyjścia **1**, `Wire evidence: unproven`,
oraz błąd wykrywania. Nie ponawiaj automatycznie próby w trybie legacy. Aby celowo wykonać
niezależną obserwację w trybie legacy:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Oczekuj kodu wyjścia **0** oraz
`Wire evidence: legacy (initialize negotiated 2025-06-18)` dla zarejestrowanej
wersji usługi. Przyszłe odpowiedzi mogą się różnić. Oba polecenia mają limit 45 sekund
łącznie i zapisują znaczniki czasu UTC, wersje klienta oraz ramki. Obserwator
ma stały publiczny punkt końcowy, nie przyjmuje danych uwierzytelniających ani `tools/call` ścieżki.
Bez `--live`obserwator kończy działanie przed nawiązaniem połączenia lub zapisaniem obserwacji.

Przy ponownym sprawdzaniu zachowaj nowy plik z datą; nie nadpisuj historycznych zrzutów, by test zakończył się powodzeniem.
Klasyfikuj zmieniony wynik na podstawie dowodów z transmisji.

## Weryfikacja offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` wykorzystuje klientów komunikujących się przez loopback do sprawdzenia odmowy, jawnego trybu legacy,
wyświetlania listy, błędów autoryzacji i włączenia trybu na żywo. Odczytuje też zatwierdzone
zrzuty i dowodzi, że **żaden z nich** nie spełnia `require_modern`. Testy te działają
w przykładowym CI bez wysyłania żądań do Microsoft Learn. Chronią interpretację
datowanych dowodów, a nie dalszą dostępność usługi działającej na żywo.

## Ograniczenia

- Dwa przykłady Foundry Toolbox działające na hostowanych usługach pozostają **NIEZWERYFIKOWANE**: nie użyto projektu,
  punktu końcowego ani rzeczywistych danych uwierzytelniających. Zobacz [lekcję 3.16](../../16-foundry-toolbox/README.md)
  oraz [zaawansowaną lekcję Foundry.](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- To klient Python łączący się z jednym publicznym serwerem zdalnym, a nie Inspector,
  VS Code, przeglądarka, uwierzytelniony tenant ani certyfikacja między hostami.
- Ogłaszanie `listChanged` nie dowodzi, że powiadomienie zostało dostarczone.
  Nie testowano zdalnie zadań, aplikacji, autoryzacji ani wykonywania narzędzi.
- Obserwacja z [3 grudnia](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  zostaje zachowana jako zapis historyczny; te zrzuty dodają odtwarzalne dowody, nie
  zmieniając lipcowego celu kursu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->