# Bezstanowy rdzeń w Javie

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Poznaj wykrywanie, metadane dla każdego żądania, jawne uchwyty i replikowaną
autoryzację z oficjalnym SDK MCP dla Javy. Przeczytaj
[lekcję i ostrzeżenie o tożsamości wyłącznie lokalnej](../../README.md) przed uruchomieniem HTTP w tym
trybie.

Ten port korzysta wyłącznie z nowoczesnego API SDK, `io.modelcontextprotocol.modern`. Nie
korzysta ze starszych `io.modelcontextprotocol.server` ani
`io.modelcontextprotocol.client` pakietów ani Springa. Działa jak rozwiązania w Pythonie,
TypeScript i C# i przechodzi te same testy niezależne od języka.

## Wymagania wstępne i konfiguracja

Użyj Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x i Python 3.13.17 do
standardowych programów testowych z biblioteki standardowej. W tym katalogu:

```powershell
mvn -B -ntp clean verify
```

Kompilacja odbywa się za pomocą `--release 25`, uruchamia trzy testy JUnit i tworzy dwa
uruchamialne pliki JAR: `target\server.jar` oraz `target\client.jar`. Ostrzeżenia podczas kompilacji są traktowane jako
błędy.

Wersje przypiętych zależności:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` oraz mapowanie JSON Jackson 3
  mapper).
- `tomcat-embed-core` 11.0.29, kontener serwletów uruchamiający SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, który zapisuje logi na stderr, aby STDIO pozostało czyste.
- JUnit 6.1.3.

Samo SDK korzysta z `reactor-core` 3.9.0-RC1, czyli wersji, którą
`mcp-core` deklaruje wersja 2.2.0. Ten przykład jej nie nadpisuje.

Pliki źródłowe znajdują się w `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` zawiera dwa narzędzia i współdzielony magazyn koszyków:
  uchwyty wydawane przez serwer i powiązane z wywołującym, ważne przez 300 sekund oraz
  limit 100 koszyków.
- `StatelessServer.java` uruchamia jedno SDK `McpServer` przez STDIO albo, z `--http`
  uruchamia dwie repliki Tomcata za bramą.
- `LocalBoundary.java` to filtr serwletów z kontrolami Origin, Host i
  tokenów szkoleniowych. Przekazuje wywołującego do SDK za pośrednictwem kontekstu
  transportu.
- `Gateway.java` to rotacyjna brama HTTP, która dodaje nagłówek `X-Replica` do każdej odpowiedzi
  .
- `StatelessClient.java` to klient SDK: wykrywanie, próba z nieobsługiwaną wersją
  wskazówki pamięci podręcznej i uchwyt, który działa także na innej replice.

## Uruchamianie

```powershell
java -jar target\client.jar
```

Klient uruchamia `target\server.jar` przez STDIO i wypisuje:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klient przypina wersję protokołu i przeprowadza rzeczywiste wykrywanie, bez powrotu do
starszej wersji.

W przypadku HTTP pozostaw ten serwer uruchomiony:

```powershell
java -jar target\server.jar --http
```

Wypisuje `{"url":"http://127.0.0.1:8017/mcp"}`. Użyj `--port 0` do wybrania
wolnego portu. W drugim terminalu:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Oczekiwany wynik: `Created on A; continued on B` (lub `B` następnie `A`) i
`Documents: guide`. Zatrzymaj serwer, naciskając Ctrl+C.

## Weryfikacja

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Oczekiwany wynik:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **test protokołu:** pięć testów zakończonych powodzeniem.
- **test transkrypcji:** jeden test zakończony powodzeniem, który odtwarza wszystkie dziewięć kroków
  wspólnej transkrypcji komunikacji.
- **Inspektor:** dwa narzędzia w tej kolejności: `create_basket` następnie
  `add_document`.

Testy samodzielnie uruchamiają i zatrzymują serwery. Pochodzenie API i ograniczenia
dowodów opisano w [lekcji](../../README.md#inspector-and-source-provenance).

## Co robi, a czego nie robi tutaj SDK Java

SDK obsługuje podstawowe elementy protokołu. W tym przykładzie odpowiada za:

- `server/discover` i kopertę `_meta` dla każdego żądania. Żądanie bez
  `_meta` otrzymuje błąd Invalid Params (`-32602`). Nieobsługiwana wersja powoduje zwrócenie
  `-32022`, wraz z listą obsługiwanych wersji w `data.supported`.
- Wskazówki pamięci podręcznej. `ToolsFeature.ofSync` domyślnie `tools/list` do `ttlMs=0` oraz
  `cacheScope=private`. Repozytorium zwraca narzędzia w ustalonej kolejności.
- Sprawdzanie, czy nagłówki `Mcp-Method` i `Mcp-Name` są zgodne z treścią, oraz zwracanie
  `-32020` w przypadku niezgodności.
- Weryfikacja argumentów narzędzi i wyników ustrukturyzowanych względem schematów wejściowych
  i wyjściowych każdego narzędzia.
- Kontrole nagłówka Host za pomocą `DefaultServerTransportSecurityValidator`.
- Przez HTTP nie ma nagłówka sesji. Każde żądanie jest obsługiwane niezależnie, więc
  brama może przekazać je do dowolnej repliki.

Przykład samodzielnie dodaje kilka elementów, a niektóre funkcje nie są zaimplementowane:

- **Weryfikacja Origin.** Lekcja akceptuje wyłącznie `http` originy dla
  `localhost` lub `127.0.0.1`; puste originy i originy spoza pętli lokalnej otrzymują kod 403.
- **Tożsamość wywołującego.** Mapowanie tokenu bearer na wywołującego to kod przykładowy i
  akceptuje tylko dwa udokumentowane lokalne tokeny szkoleniowe. SDK udostępnia
  `contextExtractor` punkt rozszerzeń przekazujący wywołującego do narzędzi. Przez STDIO nie ma
  nagłówków, więc wywołujący jest `local-process`.
- **Próba z nieobsługiwaną wersją.** Klient SDK zawsze wysyła własną wersję
  protokołu. Klient ręcznie tworzy kopertę żądania `1900-01-01` i
  wysyła ją za pomocą metody `exchange` transportu SDK.
- **Repliki i brama.** Obie repliki działają w jednej maszynie JVM i współdzielą magazyn koszyków
  oraz klucz chroniący stan żądania obejmującego wiele obiegów. Flota
  oddzielnych procesów wymagałaby bazy danych i skonfigurowanego współdzielonego klucza. Brama
  to kod przykładowy, a nie część SDK.
- **Nieobjęte testami.** Żądania obejmujące wiele obiegów (`input_required`),
  `subscriptions/listen`, a także zasoby są obsługiwane przez SDK, ale nie są używane
  w tej lekcji, więc testy ich nie sprawdzają.
- **Nieobsługiwane.** Rozszerzenie Tasks nie jest obsługiwane przez SDK Java 2.2.0
  ([serwera](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [klienta](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Ten przykład nie deklaruje obsługi rozszerzenia.
- **Stabilność API.** Nowoczesne API może ulegać zmianom w wydaniach minor do wersji 3.0.
- **Katalogi tymczasowe.** Tomcat tworzy puste katalogi tymczasowe w
  `%TEMP%\mcp-for-beginners-17-java`. Można je usunąć po uruchomieniu.

## Zakres zmian przy migracji

Oto zmiany względem serwera Java napisanego dla wersji z dnia 2025-11-25.
Źródła:
[informacje o wydaniu SDK Java 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
oraz [dziennik zmian specyfikacji](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Zmiany API w obrębie linii 2.x opisano w pliku
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Wybór API.** Serwer z epoki wersji z 2025-11-25 korzysta ze starszego
  `io.modelcontextprotocol.server.McpServer`. Ten serwer korzysta z
  `io.modelcontextprotocol.modern.server.McpServer`. Wybór protokołu polega na
  wyborze pakietu; nic nie przełącza się automatycznie.
- **Uzgadnianie.** Wymiana `initialize` i `notifications/initialized` została
  usunięta. Nowoczesny serwer odrzuca `initialize` błędem nieobsługiwanej wersji. Klienci wywołują
  lub wysyłają żądanie bezpośrednio. `server/discover`.
- **Możliwości i wersja.** Były uzgadniane raz na połączenie. Teraz
  każde żądanie zawiera je w `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, a także
  `clientInfo`).
- **Sesje.** Nie ma `Mcp-Session-Id` nagłówka ani stanu poszczególnych sesji.
  Serwer nie wysyła nagłówka sesji. Stan jest przechowywany w uchwytach wydawanych przez serwer
  i powiązanych z wywołującym.
- **Nagłówki HTTP.** Klienci wysyłają `Mcp-Method` oraz `Mcp-Name`, a serwer
  sprawdza je względem treści.
- **Katalogi.** Specyfikacje zarejestrowane na serwerze zastępują
  implementowane przez Ciebie repozytoria, takie jak `McpSyncToolRepository`, z
  wskazówkami pamięci podręcznej.
- **Żądania serwer–klient.** Sampling, elicitation, roots i ping zostały
  zastąpione przez `input_required` wyniki. Roots, sampling i logging są
  przestarzałe.

Starsza opcja bezstanowa (`McpStatelessSyncServer` z
`HttpServletStatelessServerTransport`) nie jest protokołem z 2026-07-28. Nadal
obsługuje wersję 2025-11-25 i wcześniejsze. Informacje o wydaniu 2.2.0 mówią, że nowoczesny
pakiet istnieje „aby odróżnić ten «nowoczesny, bezstanowy» protokół od
«starszej, bezstanowej» implementacji”. Jeśli używasz Spring AI 2.1.0, jawnie wybierz
`MODERN` tryb; starsza wartość domyślna nie sprawia, że serwer jest zgodny z
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->