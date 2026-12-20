# Uruchamianie tego przykładu

Ta lekcja dotyczy specyfikacji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten przykład korzysta z oficjalnego SDK Rust w wersji `rmcp` 3.12.1.

Uruchom klienta, który łączy model z lokalnym serwerem kalkulatora.

## Czego się nauczysz

Pozwól modelowi wybrać narzędzie i zwróć wynik jego działania, aby model mógł udzielić końcowej odpowiedzi.

## Wymagania wstępne

Korzystaj z Rust 1.100.1 (edycji 2024); zobacz [oficjalny przewodnik instalacji](https://www.rust-lang.org/tools/install).
Użyj pełnego klonu repozytorium, który zawiera sąsiedni serwer Rust oraz wdrożenie modelu
Microsoft Foundry. Polecenia uruchamiaj z tego katalogu. Żądania do dostawcy
mogą wiązać się z opłatami.
Do dostawcy wysyłane są stały prompt arytmetyczny i definicje narzędzi, a także
wynik działania narzędzia, jeśli model je wybierze. Używaj przykładów bez poufnych danych,
jeśli zmienisz prompt.

Klient wywołuje wdrożony model Microsoft Foundry za pośrednictwem punktu końcowego
Azure OpenAI v1.

> [!NOTE]
> Wartość przekazana jako `model` to nazwa wdrożenia Foundry, niekoniecznie
> nazwa bazowego modelu.

## -0- Konfiguracja Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Budowanie przykładu

```bash
cargo build --locked
```

## -2- Uruchamianie przykładu

```bash
cargo run --locked
```

Klient uruchamia serwer MCP kalkulatora z `01-first-server/solution/rust`
bezpośrednio (za pomocą `cargo run`), pobiera listę jego narzędzi i prosi wdrożony model o
dodanie dwóch liczb. Jeśli model wybierze `add`nazwę i argumenty do zatwierdzenia. Wpisz
aby uruchomić `y` wywołanie; każda inna odpowiedź lub uruchomienie bez interaktywnego terminala powoduje odmowę
wywołania. Zatwierdzenie nie oznacza, że narzędzie jest bezpieczne. Jeśli klient zatwierdzi wywołanie,
odsyła wynik do modelu i wyświetla końcową odpowiedź. Sformułowania i zachowanie modelu
mogą się różnić. Wynik może wyglądać następująco:
zestaw SDK dołącza wersję i możliwości klienta do każdego żądania.

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Połączenie MCP korzysta z `server/discover` bez uzgadniania inicjalizacyjnego.
Zestaw SDK dołącza wersję i możliwości klienta do każdego żądania.

## -3- Testowanie bez poświadczeń w chmurze

```bash
cargo test --locked
```

Test korzysta z lokalnej imitacji punktu końcowego modelu i prawdziwego serwera MCP w Rust.
Sprawdza, czy wybrane przez model narzędzie zostaje odrzucone, gdy dane wejściowe nie są interaktywne.
Testowany jest też mechanizm zatwierdzania dla odpowiedzi zatwierdzających, odrzucających i pustych.
Test nie wywołuje Azure ani nie wymaga klucza. Uruchomienie modelu Foundry
wymaga własnego wdrożenia i poświadczeń.

## Czego się nauczysz

Przekształcać schematy narzędzi MCP w definicje funkcji modelu i zwracać wyniki narzędzi do modelu.

## Rozwiązywanie problemów

Jeśli serwer się nie uruchamia, sprawdź, czy pełny klon zawiera sąsiedni serwer
Rust. W przypadku błędów dostawcy sprawdź punkt końcowy, wdrożenie i klucz w
tym samym terminalu, nie udostępniając klucza.

## Sprawdź swoją wiedzę

Czy `cargo test` kontaktuje się z modelem w chmurze? Nie. Korzysta z lokalnej imitacji modelu.

## Podsumowanie

Klient uruchamia wybrane przez model narzędzie i zwraca jego wynik do modelu.

## Co dalej

Przejdź do [korzystając z serwera w VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->