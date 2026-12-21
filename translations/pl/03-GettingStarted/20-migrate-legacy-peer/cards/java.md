# Karta migracji w Javie

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj tej karty, aby przenieść partnera MCP w Javie z rewizji 2025-11-25 do
2026-07-28. Obejmuje ona wyłącznie zgodność podstawowych funkcji i nie zawiera ćwiczeń dotyczących rozszerzeń.

## Wybór biblioteki

- **Oficjalny SDK.** Użyj MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API z 2026-07-28 znajduje się w `io.modelcontextprotocol.modern.server` (punkcie
  wejścia `McpServer`) i `io.modelcontextprotocol.modern.client` (punkcie wejścia
  `McpClient`). Starsze `io.modelcontextprotocol.server` i
  `io.modelcontextprotocol.client` pakiety pozostają bez zmian i nadal obsługują
  wcześniejsze rewizje. Wybór pakietu oznacza wybór protokołu. Zobacz
  [informacje o wydaniu 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  oraz
  [nowoczesny przewodnik po serwerze](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Jawnie wybierz nowoczesny protokół. Bez
  tego ustawienia serwer lub połączenie pozostaje przy starszym protokole:
  - Serwer: `spring.ai.mcp.server.protocol=MODERN`. Zobacz
    [MCP 2026-07-28 („Nowoczesne”) serwery](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klient: ustaw `protocol: MODERN` dla każdego
    `spring.ai.mcp.client.streamable-http.connections.<name>` wpisu. Zobacz
    [MCP 2026-07-28 („Nowoczesne”) połączenia](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** nie jest oficjalnym SDK MCP. Lista
  [SDK](https://modelcontextprotocol.io/docs/sdk) wymienia
  `modelcontextprotocol/java-sdk` dla Javy. Przykład LangChain4j nie dowodzi zgodności z
  2026-07-28.

## Starszy tryb bezstanowy to nie lipcowy tryb bezstanowy

Starszy bezstanowy serwer SDK (`McpStatelessSyncServer` z
`HttpServletStatelessServerTransport`) obsługuje rewizję 2025-11-25 i wcześniejsze
rewizje. Uruchomienie go bez sesji nie czyni z niego serwera 2026-07-28.
Informacje o wydaniu 2.2.0 umieszczają nowy protokół we własnym pakiecie, „aby
odróżnić ten «nowoczesny, bezstanowy» protokół od «starszej, bezstanowej»
implementacji”.

## Co się zmienia

- Nie ma `initialize` uzgadniania. Nowoczesny serwer odrzuca `initialize`
  błędem nieobsługiwanej wersji. Klienci wywołują `server/discover`lub wysyłają
  żądanie bezpośrednio.
- Każde żądanie zawiera wersję protokołu, możliwości klienta i informacje o kliencie
  w `_meta`. Brakująca koperta powoduje błąd Invalid Params (`-32602`), a
  nieobsługiwana wersja powoduje `-32022`.
- Nie ma `Mcp-Session-Id` nagłówka. Stan jest przechowywany w uchwytach wydawanych przez serwer
  powiązanych z wywołującym.
- Klienci HTTP wysyłają `Mcp-Method` oraz `Mcp-Name`, a serwer sprawdza je
  względem treści żądania (`-32020` w przypadku niezgodności).
- Żądania inicjowane przez serwer zastępują żądania wieloetapowe: serwer
  zwraca wynik z `resultType: "input_required"`korzenie,
  próbkowanie i rejestrowanie są
  [przestarzałe](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Zobacz
  [dziennik zmian](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Poziom i rozszerzenia

Java ma poziom 2 na [liście SDK](https://modelcontextprotocol.io/docs/sdk).
Strona [poziomów SDK](https://modelcontextprotocol.io/community/sdk-tiers) informuje, że
SDK poziomu 2 „są aktywnie utrzymywane i zmierzają do pełnej obsługi specyfikacji”.
Poziom nigdy nie gwarantuje obsługi rozszerzeń: ta sama strona informuje, że
rozszerzenia protokołu, takie jak Tasks, „nie są wymagane na żadnym poziomie”. Java SDK
2.2.0 wymienia Tasks w sekcji „Jeszcze nieobsługiwane” dla
[serwera](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
oraz wymienia „Rozszerzenia, w tym Tasks” dla
[klienta](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Nie deklaruj obsługi rozszerzeń w Javie na podstawie tej karty.

## Uruchom kontrolę zgodności

Port lekcji
[bezstanowego rdzenia](../../17-stateless-core/solution/java/README.md) uruchamia
te same niezależne od języka testy co rozwiązania w Pythonie, TypeScript i C# rozwiązania.
Użyj Temurin JDK 25.0.5.1+2, Maven 3.9.x i Python 3.13.17. Uruchom z
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Oczekiwane:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test protokołu:** `Ran 5 tests` i `OK`.
- **Test transkrypcji:** `Ran 1 test` i `OK`. Test odtwarza wszystkie dziewięć kroków
  wspólnego śladu komunikacji.

Testy te obejmują wykrywanie, kopertę dla każdego żądania i błędy wersji,
wskazówki pamięci podręcznej ze stałą kolejnością narzędzi oraz uchwyt powiązany z wywołującym między
dwiema replikami. Nie obejmują żądań wieloetapowych,
`subscriptions/listen`zasobów ani żadnych rozszerzeń.

## Uruchom ćwiczenie ze starszym partnerem

Ćwiczenie [ze starszym partnerem w Javie](../solution/java/README.md) łączy nowoczesne i starsze klienty SDK 2.2.0 z tymi samymi zamrożonymi partnerami w Pythonie co rozwiązanie w Pythonie i sprawdza przesyłane dane. Użyj tego samego JDK i Maven oraz Pythona 3.10 lub
nowszego, tak jak
w
późniejszej wersji `python`. Uruchom z
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Oczekuj `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testy
zaobserwowały następujące zachowanie SDK 2.2.0:

- **Brak automatycznego przełączania awaryjnego.** Nowoczesny klient nigdy nie wysyła
  `initialize`, a starszy klient zawsze to robi. Wybór pakietu oznacza
  wybór epoki, więc rozwiązanie przełącza się awaryjnie tylko wtedy, gdy wyraźnie to włączysz.
- **Nowoczesny klient sam nie sonduje.** Najpierw wywołaj `discover()` .
  Bez tego `tools/call` żądanie do partnera 2025-11-25 kończy się powodzeniem bez błędu,
  ponieważ klient traktuje brakujące `resultType` jako ukończone. Tylko ślad
  może to wykryć.
- **Nowoczesny klient nie weryfikuje `structuredContent`** względem
  `outputSchema`. Rozwiązanie przeprowadza walidację za pomocą
  `JsonSchemaValidator`. Starszy klient weryfikuje tylko wtedy, gdy wywołasz
  `enableCallToolSchemaCaching(true)`.
- **Odpowiedzi HTTP 401 i 403 są dostarczane jako `McpHttpStatusException`** wraz ze statusem,
  nagłówkami i treścią, dzięki czemu wyzwanie `WWW-Authenticate` zostaje zachowane. Rozwiązanie
  nigdy nie wysyła `initialize` po tych odpowiedziach.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->