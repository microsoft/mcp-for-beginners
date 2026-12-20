# Klient kalkulatora w języku Rust

Ta lekcja dotyczy specyfikacji [specyfikacja MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten przykład korzysta z oficjalnego SDK języka Rust `rmcp` 3.12.1.

Uruchom klienta, który uruchamia lokalny serwer kalkulatora w Rust.

## Czego się nauczysz

Odkryj serwer i wywołaj jego narzędzie dodawania przez stdio.

## Wymagania wstępne

Użyj Rust 1.100.1 (edycja 2024). Ten klient uruchamia
[pierwszy serwer Rust](../../../01-first-server/solution/rust/README.md) za pomocą
`cargo run --quiet --locked`; instalacja .NET nie jest potrzebna.
Użyj pełnej kopii repozytorium i uruchamiaj polecenia z tego katalogu.
Zapoznaj się z [pierwszą lekcją o kliencie](../../README.md).

## -1- Zainstaluj zależności i zbuduj projekt

```bash
cargo build --locked
```

## -2- Uruchom przykład

```bash
cargo run --locked
```

Nie musisz samodzielnie uruchamiać serwera. Klient wyświetla `add` narzędzie
i zgłasza `Result: 5`; dzienniki serwera są też wyświetlane na stderr. Pozostałe szczegóły wykrywania
zależą od serwera.

Klient jawnie wybiera tryb wykrywania zamiast przestarzałego trybu
inicjalizacji SDK. Każde żądanie zawiera jego wersję i możliwości klienta;
serwer odrzuca nieobsługiwane wersje.

## -3- Przetestuj przykład

```bash
cargo test --locked
```

Test dymny uruchamia tego klienta, który wykrywa rzeczywisty serwer Rust i wyświetla
jego narzędzia oraz wywołuje `add`.

## Czego się nauczyłeś

Uruchom serwer jako proces potomny i użyj wykrywania, listowania narzędzi oraz ich wywoływania
przez stdio.

## Rozwiązywanie problemów

Jeśli klient nie może uruchomić serwera, sprawdź, czy Rust i Cargo są dostępne
oraz czy powiązane rozwiązanie pierwszego serwera znajduje się w kopii repozytorium.

## Sprawdź swoją wiedzę

Czy uruchamiasz serwer osobno? Nie. Klient uruchamia go jako potomny
proces.

## Podsumowanie

Klient uruchamia serwer w Rust i wywołuje jego narzędzie dodawania.

## Co dalej

Kontynuuj, przechodząc do [lekcji o kliencie LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->