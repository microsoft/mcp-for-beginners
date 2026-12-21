# Przykładowy kalkulator w Rust

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten opcjonalny przykład uzupełnia lekcję [Twój pierwszy serwer](../../01-first-server/README.md)
i korzysta z oficjalnego SDK dla Rust `rmcp` 3.12.1.

Użyj Rust 1.100.1 (edycji 2024).

## Czego się nauczysz

Uruchom lokalny kalkulator i sprawdź, jak zgłasza nieprawidłowe dzielenie.

## Wymagania wstępne

Zapoznaj się z powyższą lekcją o pierwszym serwerze i użyj Rust 1.100.1. Inspector
wymaga również Node.js.

Oto fragment kalkulatora z [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## Instalacja

W katalogu `03-GettingStarted/samples/rust`, uruchom:

```bash
cargo build --locked
```

## Uruchamianie

```bash
cargo run --locked
```

Serwer czeka na klienta na stdin i pozostawia stdout dla komunikatów protokołu.
Stdio to połączenie standardowego wejścia i wyjścia używane przez klienta.
Klienci dołączają do każdego żądania wersję protokołu i możliwości klienta,
więc uzgadnianie inicjalizacyjne nie jest potrzebne. Klient może wywołać `server/discover`
najpierw, aby sprawdzić, co obsługuje serwer, albo wysłać zwykłe żądanie, takie jak
`tools/list` najpierw; obie opcje są prawidłowe.

## Testowanie

```bash
cargo test --locked
```

Testy obejmują działania arytmetyczne, dzielenie przez zero oraz klienta oficjalnego SDK, który
odkrywa serwer, wyświetla narzędzia w deterministycznej kolejności i wywołuje każde z nich.
Dzielenie przez zero jest błędem narzędzia (`isError: true`), a nie pomyślnym wynikiem tekstowym.

Przygotuj skompilowany ze źródeł interfejs wiersza poleceń Inspector 2.18.0 zgodnie z instrukcjami dotyczącymi
[pierwszego serwera](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Aby sprawdzić wywołanie narzędzia, uruchom je w nowoczesnym trybie protokołu:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

W PowerShell użyj `$env:INSPECTOR_CLI` zamiast `"$INSPECTOR_CLI"` oraz
zastąp końcowe `\` znakiem backtick.
Wynik dodawania powinien zawierać `5`.

## Czego się nauczyłeś

Udostępniaj wiele narzędzi o określonych typach przez stdio i jawnie zgłaszaj błędy obliczeń.

## Sprawdź swoją wiedzę

Co się dzieje, gdy dzielnik wynosi zero? Narzędzie zwraca wynik błędu.

## Rozwiązywanie problemów

Jeśli serwer się nie kompiluje, sprawdź, czy Rust i Cargo są zainstalowane oraz czy
uruchomiono polecenie kompilacji w tym katalogu.

## Podsumowanie

Lokalny serwer udostępnia narzędzia arytmetyczne i odrzuca dzielenie przez zero.

## Co dalej

Przejdź do [swojego pierwszego klienta](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->