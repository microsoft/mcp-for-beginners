# Dostosuj transport bez zmieniania MCP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj języka Python **3.13.17** i oficjalnego `mcp` SDK **2.3.0**, przypiętego w pliku
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, z wyłączeniem konfiguracji, pobierania
i aprowizacji w chmurze. Ukończ [Moduł 09](../../09-CaseStudy/README.md)
i przygotuj [lokalne środowisko testowe](../README.md#run-and-validate).
Transport przenosi komunikaty MCP między klientem a serwerem.
Komunikat-zatruty wielokrotnie nie przechodzi przetwarzania i wymaga przemyślanej
polityki obsługi zamiast niekończącej się pętli ponowień.
Operację idempotentną można powtarzać bez wywoływania dodatkowego efektu.
Zdarzenia wysyłane przez serwer (SSE) to sposób, w jaki serwer wysyła zdarzenia przez HTTP.
JSON-RPC to format komunikatów używany w żądaniach i odpowiedziach.
Żądanie wymagające wielu rund komunikacji (MRTR) umożliwia serwerowi poproszenie o dane wejściowe, zanim klient
ponowi operację z odpowiedzią.

## Cele nauki

- Oddziel semantykę JSON-RPC/i MCP od mechanizmu dostarczania transportu.
- Zaimplementuj ograniczone kolejki, korelację odpowiedzi i czyszczenie po anulowaniu.
- Zachowaj metadane poszczególnych żądań i bieżące zachowanie wykrywania.
- Oceń projekty dla Event Grid/i Event Hubs, nie wymyślając interfejsów SDK.
- Wybieraj standardowe transporty, gdy klient wymagający interoperacyjności musi się połączyć.

## Uruchom przykład

Transport [kolejkowy](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstruje
granicę adaptera. Wykorzystuje publiczne niskopoziomowe `Server` wywołania zwrotne,
strumienie pamięci oficjalnego SDK i `ClientSession`.

Z poziomu `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Przykład kolejki udostępnia `echo` narzędzie i wypisuje `Bounded queue transport`.
Testy podają podsumowanie/zaliczonych i niezaliczonych testów. Jeśli `mcp` nie można zaimportować, aktywuj
środowisko utworzone podczas [konfiguracji modułu](../README.md#run-and-validate).

Dwie ograniczone, jednokomunikatowe kolejki przenoszą `SessionMessage` obiekty między
klientem a serwerem. SDK obsługuje identyfikatory żądań, wykrywanie, metadane wersji,
schematy i obwiednie odpowiedzi. Adapter uruchamia serwer w grupie
zadań i anuluje ją oraz/czeka na jej zakończenie po zamknięciu połączenia. Walidacja danych
ogranicza długość wejściowego ciągu do echa do 1000 znaków.

To **edukacyjny transport działający w jednym procesie,**, a nie format przewodowy brokera,
trwała kolejka ani mechanizm autoryzacji rozproszonej. Nie zapewnia łączności z
Event Grid, Event Hubs, Kafka ani Pulsar. Prawdziwy adapter sieciowy
musi niezależnie serializować i weryfikować ramki oraz uwierzytelniać komunikujące się z nim podmioty.

## Zachowaj obecny kontrakt

Każde żądanie jest samodzielne; wykrywanie nie tworzy sesji.
Używaj `server/discover`, wersji i możliwości klienta określanych dla każdego żądania oraz
`resultType` w wynikach. Stabilne listy zawierają aktualne wskazówki dotyczące pamięci podręcznej. Zachowaj
odrębność tożsamości komunikatu transportowego i identyfikatora żądania JSON-RPC.

Dostarczaj powiadomienia o postępie i diagnostyczne powiązane z żądaniem razem z
wynikami MRTR i obsługuj `input_required` ponowienie przez klienta zamiast inicjować niezamówione wywołania RPC w przeciwnym kierunku. Weryfikuj każdy
stan kontynuacji i nie wnioskuj o uprawnieniach na podstawie partycji kolejki.
Aprowizacja w chmurze

Dostarczenie przez trwałego brokera z gwarancją co najmniej raz nie sprawia, że narzędzie wywołujące skutki uboczne działa
dokładnie raz. Określ idempotencję aplikacyjną, eliminowanie duplikatów, ograniczony
czas przechowywania, terminy, anulowanie i obsługę komunikatów-zatruć. Ponowne dostarczenie
po niepewnym wyniku nie może bez ostrzeżenia dwukrotnie wykonać płatnej operacji.

## Standardowa alternatywa HTTP

Przykład [HTTP](../../../../05-AdvancedTopics/samples/http_server.py) korzysta z oficjalnego transportu Streamable HTTP
oraz kontroli nagłówka Host dla loopbacka i/Origin. Uruchom go z katalogu modułu:

```powershell
python samples\http_server.py
```

Bieżące żądania POST zawierają `Mcp-Method` oraz `Mcp-Name` gdy jest to wymagane.
`MCP-Protocol-Version` a metadane treści żądania muszą być zgodne. Strumienie GET, identyfikatory zdarzeń SSE
i ich `Last-Event-ID` ponowne dostarczanie oraz nagłówki sesji protokołu nie należą do
bieżącego transportu. Długotrwałe powiadomienia o zmianach wykorzystują włączony opcjonalnie
`subscriptions/listen` strumień POST.

Lokalny serwer arytmetyczny celowo nie wymaga uwierzytelniania i nie zawiera
danych chronionych. Skorzystaj z przykładu [OAuth](../mcp-oauth2-demo/README.md) przed
zaprojektowaniem chronionego wdrożenia zdalnego.

## Ćwiczenie projektowe dotyczące Event Grid i Event Hubs

Pozostaw standardowy punkt końcowy MCP na brzegu i korzystaj z brokera za narzędziem,
chyba że klient i serwer celowo zaimplementują ten sam niestandardowy
transport. Dzięki temu zachowana jest interoperacyjność klientów, a semantyka dostarczania brokera
jest odizolowana od zachowania protokołu.

W przypadku Event Grid zdecyduj, jak webhook potwierdza odbiór niezależnie od
ukończenia działania narzędzia, jak wykrywane są zduplikowane zdarzenia i gdzie można
odebrać odpowiedź. W przypadku Event Hubs określ klucze partycji, punkty kontrolne konsumentów,
kolejność i czas przechowywania. W obu projektach stosuj poświadczenia zarządzane, minimalne
uprawnienia, szyfrowanie, bezpieczną telemetrię i autoryzację dla każdej operacji.

Testuj dostarczanie w niewłaściwej kolejności i duplikatów, zbyt duże komunikaty,
anulowanie, wygasłe żądania i utracone odpowiedzi. Mierz opóźnienia i długość kolejki
przy ograniczonym obciążeniu. Testy przykładu kolejki nie potwierdzają rzeczywistego
dostarczania przez brokera Azure, wdrożenia ani wydajności; wymagają one aprowizowanych
zasobów i odrębnych testów.

## Sprawdź i podsumuj

Czy przykład kolejki działający w jednym procesie zapewnia trwałe dostarczanie? Nie. Jego ograniczone
kolejki demonstrują wymianę komunikatów i czyszczenie w jednym procesie. Adapter
rozproszony wymaga niezależnie zweryfikowanego uwierzytelniania, dostarczania i obsługi
ponownego odtwarzania, przy zachowaniu kontraktu żądań i odpowiedzi MCP.

## Materiały źródłowe

- [Wymagania dotyczące transportu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Co dalej

**Poprzednio:** [inżynieria kontekstu](../mcp-contextengineering/README.md) ·
**Następnie:** [funkcje protokołu](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->