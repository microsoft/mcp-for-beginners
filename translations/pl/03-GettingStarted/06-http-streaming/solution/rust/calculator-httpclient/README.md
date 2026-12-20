# Klient Rust dla Streamable HTTP

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom klienta Rust, aby połączyć się z oddzielnym lokalnym serwerem kalkulatora.

## Czego się nauczysz

Odkrywać narzędzie MCP i wywoływać je przez Streamable HTTP.

## Wymagania wstępne

Użyj oficjalnego SDK Rust `rmcp` oraz pełnego klonu repozytorium zawierającego
sąsiedni serwer.
Użyj Rust 1.100.1 (edycji 2024).
Zapoznaj się z [lekcją Streamable HTTP](../../../README.md).

## -1- Uruchom serwer Streamable HTTP

W katalogu tego klienta otwórz terminal i uruchom:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Pozostaw otwarty terminal serwera. Otwórz drugi terminal w katalogu tego klienta
na potrzeby kolejnych kroków.

## -2- Zainstaluj zależności i zbuduj projekt

```bash
cargo build --locked
```

## -3- Uruchom przykład

```bash
cargo run --locked
```

Klient wyświetla narzędzie `add` i zgłasza `Result: 5`. Pozostałe informacje o wykrywaniu
zależą od serwera.

Domyślny punkt końcowy to `http://127.0.0.1:8000/mcp`. Aby wybrać inny lokalny
serwer, przekaż jego URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Klient jawnie wybiera tryb wykrywania. SDK wysyła wersję protokołu
i możliwości klienta w każdym żądaniu `_meta`, a także standardowe
`Mcp-Method` i `Mcp-Name` nagłówki. Nie jest używany handshake inicjalizacyjny ani identyfikator sesji
jest używany.

## -4- Przetestuj przykład

```bash
cargo test --locked
```

Test uruchamia tego klienta względem lokalnego fixture i sprawdza rzeczywiste
metadane i nagłówki żądania, wykrywanie, wyświetlanie listy oraz dodawanie.

## Czego się nauczyłeś

Odkrywać narzędzia i wywoływać je przez bezstanowy Streamable HTTP.

## Rozwiązywanie problemów

Jeśli klient nie może się połączyć, sprawdź, czy sąsiedni serwer działa pod adresem
URL przekazanym klientowi oraz czy port nie jest zajęty przez inny proces.

## Sprawdź swoją wiedzę

Czy klient HTTP uruchamia serwer? Nie. Uruchom serwer w osobnym
terminalu przed uruchomieniem klienta.

## Podsumowanie

Klient wykrywa serwer kalkulatora i wywołuje jego narzędzia przez HTTP.

## Co dalej

Kontynuuj, korzystając z [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->