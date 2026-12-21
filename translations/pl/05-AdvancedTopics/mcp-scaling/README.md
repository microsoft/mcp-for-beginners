# Skalowanie bezstanowej aplikacji MCP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Przykłady do uruchomienia używają Pythona **3.13.17**, `mcp` **2.3.0**, oraz zależności modułu
[zablokowanych w wersjach](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji, pobierania
ani udostępniania zasobów w chmurze. Ukończ [Moduł 09](../../09-CaseStudy/README.md)
i przygotuj [lokalne środowisko testowe](../README.md#run-and-validate).
Skalowanie zwiększa wydajność przez dodawanie zasobów lub kopii usługi (replik).
Na przykład p95 to czas odpowiedzi, w którym lub poniżej którego zakończyło się 95%
zmierzonych żądań.
Czas życia (TTL) to okres, przez który można ponownie użyć wyniku z pamięci podręcznej.
Operację idempotentną można powtarzać bez wywoływania dodatkowego efektu.
Zdarzenia wysyłane przez serwer (SSE) przesyłają zdarzenia serwera przez HTTP. JSON-RPC to
format komunikatów używany w żądaniach i odpowiedziach.

## Cele nauki

- Skaluj repliki bez polegania na stanie połączenia MCP.
- Ogranicz CPU, I/O, współbieżność i koszty dostawcy.
- Korzystaj ze wskazówek dotyczących pamięci podręcznej bez naruszania granic autoryzacji.
- Projektuj obsługę błędów oraz mierz przepustowość i opóźnienia ogona.

## Zacznij od rzeczywistego protokołu

Użyj [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Udostępnia narzędzie arytmetyczne,
korzysta z Streamable HTTP i
nasłuchuje wyłącznie na interfejsie loopback, sprawdzając Host i Origin.

Z `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Serwer nasłuchuje na `http://127.0.0.1:8000` i działa dalej, dopóki nie
naciśniesz Ctrl+C. Samo działanie procesu nie dowodzi skalowalności. Jeśli
port jest już używany, zatrzymaj inną lokalną usługę lub wybierz wolny port w
kopii przykładu, a następnie spróbuj ponownie.

To publicznie dostępne dane **lokalnego zestawu testowego**, a nie uwierzytelnione wdrożenie.
W przypadku chronionych obciążeń zacznij od
[przykładu OAuth](../mcp-oauth2-demo/README.md) oraz
[wymagań bezpieczeństwa](../mcp-security/README.md) zanim udostępnisz usługę.

## Skalowanie poziome i pionowe

Każde bieżące żądanie zawiera wersję protokołu i możliwości klienta;
nie ma uzgadniania inicjalizacyjnego ani `Mcp-Session-Id`. Bezstanowe
repliki mogą obsługiwać niezależne żądania. Odkrywanie nie tworzy
przypiętej sesji, a listy katalogu nie różnią się między połączeniami.

Przechowuj stan aplikacji w autoryzowanej usłudze współdzielonej, wskazywanej przez
jawne uchwyty utworzone przez serwer. Zestaw testowy
[kontekstu](../../../../05-AdvancedTopics/samples/advanced_server.py) celowo przechowuje swoje
krótkotrwałe uchwyty w jednym procesie: pokazuje własność i wygaśnięcie,
**a nie** rozproszony magazyn. Przeniesienie go za moduł równoważenia obciążenia bez
zastąpienia tego magazynu sprawiłoby, że uchwyty byłyby niedostępne na innych replikach.

W przypadku skalowania pionowego ponownie wykorzystuj połączenia z dostawcą, uwzględniaj operacje I/O z obsługą anulowania,
unikaj blokowania pętli zdarzeń i ograniczaj ilość pracy na każde wywołanie. Serwer wyszukiwania
ponownie wykorzystuje jednego klienta HTTP; `stream_observations` akceptuje tylko 1–10 rekordów.
W przypadku zadań intensywnie wykorzystujących CPU używaj ograniczonej puli procesów roboczych zamiast tworzyć nieograniczoną liczbę
zadań.

## Buforowanie

Odkrywanie, listy i odczyty zasobów zawierają `ttlMs` oraz `cacheScope`.
Przestrzegaj zerowego TTL oraz rozróżnienia między publicznymi a prywatnymi danymi w pamięci podręcznej.
Klucze pamięci podręcznej dla chronionych treści muszą uwzględniać kontekst autoryzacji i
istotne parametry; samo współdzielone URI nie wystarczy.

Zwracaj narzędzia w stałej kolejności i celowo unieważniaj dane z pamięci podręcznej.
Nigdy nie buforuj limitu czasu usługi nadrzędnej ani błędu autoryzacji jako pustego,
pomyślnego wyniku. Przestrzegaj wymagań dostawcy dotyczących aktualności danych i licencji.

## Niezawodność i obserwowalność

Ustaw limity czasu dla całej ścieżki żądania i poszczególnych dostawców. Ogranicz ponowienia, w razie potrzeby dodaj losowe opóźnienie
i wymagaj idempotencji aplikacyjnej dla ponawianych efektów
ubocznych. Rozłączona odpowiedź nie dowodzi, że operacja nie została wykonana.
Identyfikatory zdarzeń SSE i `Last-Event-ID` ponowne dostarczanie nie należą do bieżącego
transportu; ponów odpowiednie żądanie z nowym identyfikatorem JSON-RPC.

Mierz częstotliwość żądań, częstość błędów, długość kolejki, wykorzystanie zasobów oraz p50/p95/p99
opóźnienie. Nie umieszczaj tokenów ani prywatnych danych narzędzi w telemetrii. Rozróżniaj
błędy przyjęcia żądania, błędy dostawcy i błędy protokołu.

## Testowanie i dowody

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

To testy funkcjonalne, a nie test wydajności przy dużym obciążeniu. Zaprojektuj test obciążeniowy
z ustalonym obciążeniem, limitem współbieżności, docelowym opóźnieniem i budżetem błędów.
Uruchom go na dwóch chronionych replikach i współdzielonym magazynie kontekstu. Lokalne
testy nie potwierdzają rozproszonego obciążenia, automatycznego skalowania ani przełączenia awaryjnego w chmurze; te
wymagają przygotowanego wdrożenia i pomiarów.

## Sprawdzenie i podsumowanie

Czy dwie repliki mogą bezpiecznie współdzielić uchwyty kontekstu z tego zestawu testowego w obecnej postaci? Nie.
Uchwyty są przechowywane w jednym procesie. Wdrożenie z wieloma replikami wymaga
autoryzowanego współdzielonego magazynu, kontroli przy każdym użyciu i pomiarów wydajności, zamiast
zakładać, że testy funkcjonalne potwierdzają docelową przepustowość.

## Co dalej

**Poprzednia lekcja:** [bezpośrednie wywołanie modelu](../mcp-sampling/README.md) ·
**Następna lekcja:** [bezpieczeństwo](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->