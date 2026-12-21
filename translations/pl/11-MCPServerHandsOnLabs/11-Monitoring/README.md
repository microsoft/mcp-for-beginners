# Monitorowanie i obserwowalność

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPython **3.13.17**, **mcp 2.3.0**, oraz opcjonalnego Inspector **2.18.0**.
Zacznij od telemetrii już emitowanej przez
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) i [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Przeznacz 45–90 minut, nie licząc konfiguracji i przygotowania zasobów. Ukończ
[testowanie](../08-Testing/README.md); opcjonalne ćwiczenie w chmurze wymaga również
zatwierdzonego zasobu Azure Monitor i osobno skonfigurowanego eksportera.

## Cele nauki

- Zaplanować integrację z Application Insights.
- Projektować ustrukturyzowane logi z uwzględnieniem prywatności.
- Zbierać istotne metryki wydajności.
- Konfigurować alerty umożliwiające podjęcie działań.
- Tworzyć pulpity operacyjne.
- Opracować procedury rozwiązywania incydentów.

## Obserwuj zaimplementowaną lokalną ścieżkę

Opakowanie operacji narzędzia mierzy czas trwania za pomocą zegara monotonicznego i
zapisuje na stderr stabilną nazwę narzędzia oraz czas trwania. Oczekiwane błędy są rejestrowane z
typem/błędu; adaptery dostawców baz danych redagują prywatne szczegóły odpowiedzi w
błędzie przekazywanym narzędziu. Proces nigdy nie wypisuje diagnostyki na kanał
stdout MCP.

`tool_finished` oznacza, że operacja się zakończyła, **a nie** że się powiodła. Skoreluj
z `tool_failed` wynikiem narzędzia; nie używaj liczby zakończonych zdarzeń
jako metryki sukcesu. Eksporter produkcyjny powinien rejestrować jawnie ograniczoną
etykietę wyniku i korelację żądania w jednym zdarzeniu/span.

Narzędzie raportujące zapisuje również zanonimizowaną liczbę wierszy (`sales_summary row_count=N`)
na stderr za pośrednictwem tego samego loggera operatora. Nie wysyła powiadomień protokołu o logach,
ponieważ możliwość logowania MCP jest przestarzała w wersji 2026-07-28.
Żądanie zawierające klucz `io.modelcontextprotocol/logLevel` metadata
nadal nie otrzymuje żadnych powiadomień, a logowanie operatora nie ulega zmianie ani nie zostaje ustanowiony
trwały stan logowania.

Uruchom test protokołu, aby zaobserwować to zachowanie. Przechwytuje on stderr serwera
i sprawdza, czy stdout zawiera wyłącznie JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

To sygnały operacyjne, a nie trwały magazyn zdarzeń o jakości audytowej ani
niezależny dowód autoryzacji. Nigdy nie umieszczaj w telemetrii wartości SQL, surowych promptów,
wektorów, tokenów, ciągów DSN, danych klientów ani wrażliwych wyników narzędzi.

## Dodaj Application Insights jako osobne ćwiczenie

Eksporter **eksporter** wysyła telemetrię z aplikacji do usługi obserwowalności.
Application Insights to usługa Azure używana w tym opcjonalnym ćwiczeniu.
Histogram **histogram** grupuje pomiary w przedziały, ułatwiając przedstawienie ich rozkładu.

W zatwierdzonym środowisku Azure skorzystaj z aktualnych
[wskazówek Azure Monitor dotyczących OpenTelemetry dla Pythona](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Wybierz i przypnij zgodną dystrybucję Azure Monitor w osobnej, sprawdzonej
zmianie zależności, a następnie skonfiguruj ją raz podczas uruchamiania procesu. Ta lokalna aplikacja
nie instaluje eksportera chmurowego ani nie udaje, że wysłała telemetrię.

1. Ustal zatwierdzony zasób Application Insights i zasady/dostępu
   do przechowywania danych. Przekaż konfigurację eksportera za pomocą chronionych ustawień procesu.
1. Instrumentuj początek/i koniec wywołania narzędzia, pobieranie połączenia z puli, wykonywanie SQL oraz wywołania dostawcy,
   używając nadrzędnych/i podrzędnych spanów. Nie rejestruj instrukcji bazy danych ani treści żądań
   zawierających wrażliwe wartości.
1. Przekształć lokalne zdarzenia dotyczące/wyniku i czasu trwania w liczniki i histogramy z ograniczonymi
   etykietami/narzędzia/i/statusu. Nie umieszczaj identyfikatorów magazynów, klientów ani produktów w etykietach metryk.
1. Sprawdź propagację kontekstu przy równoczesnych żądaniach i anulowaniu; żaden kontekst użytkownika
   ani dzierżawcy nie powinien pozostać przypisany do ponownie użytego połączenia/zadania.
1. Wygeneruj syntetyczny przypadek sukcesu, odmowy dostępu do magazynu, przekroczenia limitu czasu i awarii dostawcy.
   Sprawdź odbiór, redagowanie danych, próbkowanie i zachowanie podczas/zamykania po opróżnieniu bufora.

To ćwiczenie wymaga zainstalowania i skonfigurowania eksportera oraz potwierdzenia,
że Application Insights otrzymuje zdarzenia. Korzystaj z aktualnych interfejsów API zainstalowanego
zestawu SDK/eksportera, zamiast kopiować niezweryfikowaną instrumentację.

## Dobieraj metryki, które odpowiadają na pytania operacyjne

| Pytanie | Sygnał | Co sprawdzić przed ustawieniem alertu |
| --- | --- | --- |
| Czy użytkownicy otrzymują raporty? | Wywołania według narzędzia/wyniku i współczynnika błędów | Minimalna liczba żądań i brak telemetrii |
| Czy baza danych jest przeciążona? | Czas oczekiwania na połączenie z puli i czas wykonania polecenia | Liczba replik, maksymalny rozmiar puli i limit połączeń z bazą danych |
| Czy wyszukiwanie działa wolniej? | Opóźnienie dostawcy/Błędy 429 i czas zapytania | Limit, rozmiar korpusu wektorowego i plan indeksu |
| Czy ktoś sonduje granicę zabezpieczeń? | Zdarzenia odmowy dostępu do magazynu/tokenu/i źródła | Korelacja i fałszywe alarmy bez ujawniania sekretów |
| Czy wydanie spowodowało regresję? | Porównanie opóźnień/i błędów według rewizji | Podobny zestaw żądań, przedział czasu i wielkość próbki |

Pulpit powinien przedstawiać liczbę żądań, błędy, percentyle opóźnień,
czas oczekiwania na połączenie z bazą danych, ograniczanie żądań przez dostawcę oraz rewizję wdrożenia. Odróżniaj brak aktywności
od braku telemetrii. Korzystaj ze zmierzonych wartości bazowych i celów poziomu usług,
a nie z wymyślonych progów procentowych/opóźnienia skopiowanych z przykładu.

## Opracuj procedurę umożliwiającą podjęcie działań

Dla każdego alertu zapisz, jakiej usługi dotyczy, jego ważność, właściciela, zapytanie diagnostyczne,
bezpieczne działanie łagodzące, ścieżkę eskalacji i sposób weryfikacji odzyskania sprawności.

W przypadku podwyższonego poziomu błędów narzędzi porównaj wyniki narzędzi z błędami/dostawcy.
W przypadku wolnych odpowiedzi rozdziel czas pobierania połączenia z puli, czas bazy danych, czas tworzenia osadzeń
i czas hosta/oraz bramy. W przypadku obaw dotyczących izolacji ogranicz dostęp za pośrednictwem
zatwierdzonego procesu i zachowaj zanonimizowane dowody; nigdy nie wyłączaj RLS, aby przywrócić
dostępność.

Awaria eksportera nie może po cichu wyglądać jak brak aktywności przy prawidłowym działaniu. Monitoruj
opróżnianie bufora eksportu/niezależnie od błędów i określ ograniczoną politykę buforowania oraz/odrzucania danych.
Dane uwierzytelniające do audytu i monitorowania powinny mieć minimalne wymagane uprawnienia i ograniczony czas przechowywania.

## Ćwiczenie

Zarejestruj lokalny pomyślny raport, odmowę dostępu do magazynu i awarię zależności,
nie zapisując prywatnych argumentów. Na podstawie tych pól zdarzeń opracuj pulpit i regułę alertu.
W ramach ćwiczenia w chmurze zaobserwuj te same przypadki syntetyczne
w docelowym zasobie.

Sprawdź, czy rozumiesz: `tool_finished` obejmuje zarówno operacje zakończone powodzeniem, jak i niepowodzeniem
Samo w sobie nie może służyć jako licznik sukcesów.

## Czego się nauczysz

Telemetria jest użyteczna, gdy zachowuje granice żądań, prywatność i znaczenie
wyników. [Poprzednia: wdrożenie](../10-Deployment/README.md) |
[Następna: dobre praktyki](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->