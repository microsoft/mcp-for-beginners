# Serwer Rust Streamable HTTP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom lokalny serwer kalkulatora w języku Rust przez Streamable HTTP.

## Czego się nauczysz

Udostępniać i testować przez HTTP narzędzie dodawania.

## Wymagania wstępne

Użyj oficjalnego SDK Rust `rmcp` 3.12.1 oraz Node.js do uruchomienia Inspectora.
Użyj Rust 1.100.1 (edycji 2024).
Uruchom poniższe polecenia z tego katalogu.
Zapoznaj się z lekcją [Streamable HTTP](../../../README.md).

## -1- Zainstaluj zależności i zbuduj projekt

```bash
cargo build --locked
```

## -2- Uruchom przykład

```bash
cargo run --locked
```

Serwer nasłuchuje na `http://127.0.0.1:8000` i udostępnia MCP przez Streamable HTTP
pod adresem `/mcp`. Przygotuj zbudowane ze źródeł CLI Inspector 2.18.0 zgodnie z opisem w
[instrukcjach dotyczących pierwszego serwera](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
a następnie przetestuj je w nowoczesnym trybie protokołu:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Wywołanie narzędzia zwraca tekst `6` z `isError: false`W programie PowerShell użyj
`$env:INSPECTOR_CLI` zamiast `"$INSPECTOR_CLI"` i zastąp każdy końcowy
`\` znakiem odwrotnego apostrofu.

To lokalny, nieuwierzytelniony przykład do nauki, a nie wdrożenie produkcyjne.
Nasłuchuje wyłącznie na interfejsie loopback i sprawdza nagłówek `Host` są odrzucane; klienci wiersza poleceń bez nagłówka
`Origin` są dozwoleni. `Origin` są dozwoleni.

Każde żądanie zawiera własny kontekst protokołu w `_meta` i standardowym
`Mcp-Method` nagłówku (`Mcp-Name` używanym przy wywołaniach narzędzi). Serwer korzysta z bezstanowych
odpowiedzi, bez uzgadniania inicjalizacji, identyfikatorów sesji ani strumienia zdarzeń GET.

## -3- Przetestuj przykład

```bash
cargo test --locked
```

Testy korzystają z nieużywanego portu loopback i sprawdzają wykrywanie, listowanie oraz dodawanie
za pomocą oficjalnego klienta Rust i surowych żądań HTTP. Sprawdzają typy wyników,
wskazówki dotyczące buforowania list, nieobsługiwane wersje, odrzucone źródła i hosty przeglądarki
oraz brak identyfikatora sesji i punktu końcowego GET.

## Czego się nauczysz

Udostępniać narzędzie kalkulatora przez bezstanowy Streamable HTTP z kontekstem dla każdego żądania.

## Rozwiązywanie problemów

Jeśli Inspector nie może się połączyć, sprawdź, czy serwer działa na porcie 8000 i
czy żaden inny proces nie korzysta z tego portu.

## Sprawdź swoją wiedzę

Czy serwer loopback jest wdrożeniem produkcyjnym? Nie. Nie uwierzytelnia
wywołujących go klientów i służy do lokalnej nauki.

## Podsumowanie

Serwer udostępnia lokalne, nieuwierzytelnione narzędzie dodawania przez HTTP.

## Co dalej

Przejdź dalej do [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->