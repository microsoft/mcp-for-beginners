# Pierwszy serwer w Rust

Ta lekcja jest zgodna z [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten przykład korzysta z oficjalnego SDK Rust `rmcp` 3.12.1.

Uruchom lokalny serwer Rust udostępniający narzędzie dodawania.

## Czego się nauczysz

Uruchom serwer przez stdio i sprawdź jego narzędzie.

## Wymagania wstępne

Użyj Rust 1.100.1 (edycji 2024); zobacz [rustup](https://rustup.rs/). Inspector
polecenia wymagają również [Node.js](https://nodejs.org/).
Uruchom poniższe polecenia z tego katalogu.
Zapoznaj się z [lekcją o pierwszym serwerze](../../README.md).

## -1- Zainstaluj zależności i zbuduj projekt

```bash
cargo build --locked
```

## -2- Uruchom przykład

```bash
cargo run --locked
```

Serwer korzysta z transportu stdio i czeka na klienta na stdin. Cargo może
wyświetlać informacje o kompilacji. Naciśnij `Ctrl+C` aby go zatrzymać.

## -3- Przetestuj przykład

Uruchom testy arytmetyczne, klienta oficjalnego SDK i surowego protokołu:

```bash
cargo test --locked
```

Klient używa `server/discover`, a następnie wysyła wersję i możliwości w każdym
żądaniu `_meta`. Nie jest wymagany handshake inicjalizacyjny. Testy sprawdzają też
`resultType`, wskazówki pamięci podręcznej listy oraz odrzucanie nieobsługiwanej wersji protokołu.

### Przygotuj MCP Inspector 2.18.0

Poniższe polecenia korzystają z interfejsu CLI zbudowanego na podstawie
[oficjalnego kodu źródłowego Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Jeśli pasujący pakiet npm nie jest dostępny w Twoim rejestrze, zbuduj go ze źródeł.
W osobnym katalogu narzędzi uruchom:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

W PowerShellu użyj [przewodnika po kompilacji ze źródeł](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
, a następnie ustaw `$env:INSPECTOR_CLI = $inspector`. Użyj `$env:INSPECTOR_CLI` w miejsce
z `"$INSPECTOR_CLI"` poniżej, a każdy końcowy `\` zastąp znakiem backtick.
Przed uruchomieniem poleceń Inspector wróć do katalogu przykładu Rust.
Inspector filtruje środowisko serwera. W przypadku lokalnej instalacji Rusta dla danej sesji przekaż
przekaż `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`oraz
`CARGO_TARGET_DIR` jawnie, używając wielokrotnie `-e KEY=VALUE` opcji przed `--`.

Inspector uruchamia własną kopię serwera, więc nie musisz pozostawiać uruchomionego serwera
z kroku 2.

Aby wyświetlić listę narzędzi, uruchom:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Powinno być widoczne `add` narzędzie wraz z jego `a` oraz `b` parametrami liczbowymi.

Aby wywołać narzędzie, uruchom:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Zwrócona zawartość narzędzia powinna zawierać `3` i wskazywać, że nie wystąpił błąd narzędzia.

Inspector wyświetla zawartość narzędzia, a nie pełną kopertę komunikatu. Surowe
testy protokołu osobno weryfikują `resultType: "complete"`. Opcja
`--protocol-era modern` wybiera protokół oparty na mechanizmie wykrywania.

## Czego się nauczyłeś

Udostępnij typowane narzędzie kalkulatora przez stdio i wykryj je za pomocą
samodzielnego żądania MCP.

## Rozwiązywanie problemów

Jeśli Inspector nie może uruchomić serwera, sprawdź, czy Rust i Cargo są zainstalowane
i czy `cargo build --locked` działa w tym katalogu.

## Sprawdź swoją wiedzę

Czy Inspector wymaga, aby serwer z kroku 2 nadal działał? Nie. Przedstawione
polecenia Inspectora uruchamiają własny serwer.

## Podsumowanie

Inspector uruchamia serwer i wywołuje jego narzędzie dodawania przez stdio.

## Co dalej

Kontynuuj pracę z [pierwszym klientem](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->