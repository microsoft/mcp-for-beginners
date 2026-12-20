# Kontrole protokołu JavaScript i TypeScript

Ta lekcja dotyczy [Specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Czego się nauczysz

Skorzystaj z tego opcjonalnego materiału referencyjnego na poziomie średniozaawansowanym wraz z
[Testowaniem i debugowaniem](../../08-testing/README.md).
Wlicza się ona do szacowanych 45–90 minut tej lekcji, bez czasu na konfigurację.
Uruchomisz przykładowe testy, a następnie sprawdzisz, czy serwery odpowiadają poprawnie
rzeczywistemu klientowi MCP.

## Wymagania wstępne

Ukończ [Pierwszy serwer TypeScript](../../01-first-server/solution/typescript/README.md).
Aby odświeżyć wiedzę o narzędziach, zasobach i promptach, zobacz
[Podstawowe pojęcia](../../../01-CoreConcepts/README.md).
Użyj Node.js 26.14.0 LTS i npm. Poniższe polecenia używają Bash ((Git Bash w
systemie Windows) ) z głównego katalogu repozytorium. Przeczytaj [Moduł 02](../../../02-Security/README.md)
przed pracą z przykładami uwierzytelniania. Testy nie wymagają prawdziwych danych uwierzytelniających.

## Jak działają kontrole

Każdy przykład ma własne zależności. Wspólny program uruchamiający importuje SDK 2.4.0
z przykładu first-server, zamiast instalować kolejną kopię. Adapter Node
ma wersję 2.1.2; przykłady korzystające z rozszerzenia MCP Apps przypinają wersję 2.0.4.

## Krok 1: Instalacja i kompilacja

Zainstaluj dokładnie te pakiety, które są zapisane w każdym pliku lock, zanim rozpoczniesz kompilację. Nadrzędny
[program uruchamiający MCP Apps](../../15-mcp-apps/README.md) również się kompiluje `my-app` więc oba
najpierw potrzebują swoich pakietów. Uruchom ten blok w Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Krok 2: Testowanie poszczególnych przykładów

Uruchom własne testy przykładów z głównego katalogu repozytorium:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Krok 3: Testowanie serwerów razem

Uruchom wspólny zestaw testów protokołu jeden raz z głównego katalogu repozytorium:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

W końcowym podsumowaniu testów Node nie powinno być żadnych niepowodzeń. Jeśli program uruchamiający zgłosi
brakujący pakiet SDK lub `build/index.js`, sprawdź, który przykład wskazuje błąd
. Przed ponownym uruchomieniem kroku 3 zakończ obie pętle z kroku 1.

Program uruchamiający uruchamia dziewięć serwerów korzystających ze standardowego wejścia i wyjścia (stdio),
trzy cele HTTP oraz hosta testowego dla MCP Apps. Ich klienci używają
`2026-07-28` tej wersji protokołu bez przechodzenia na starszą. Wykrywają
funkcje, wyświetlają listę narzędzi i wywołują je, a także odczytują zasoby, szablony i prompty
tam, gdzie są dostępne. Inne kontrole bezpośrednio sprawdzają komunikaty; na przykład
nieobsługiwana wersja zwraca `-32022` a brakujący zasób zwraca `-32602`.

Ten sam zestaw transpiluje i uruchamia rzeczywisty, samodzielny
`02-client/client_example_typescript.ts`oraz uruchamia skompilowanego podstawowego
klienta.

Kontrole HTTP obejmują nagłówki routingu, sprawdzanie lokalnych wartości Host i Origin,
błędy uwierzytelniania oraz kontrole tokenów opisane w
[Proste uwierzytelnianie](../../11-simple-auth/README.md):
zakres, użytkownika, wystawcę, odbiorców i wygaśnięcie. Sprawdzają też
brak nagłówków sesji protokołu i potwierdzają, że nie ma samodzielnego strumienia
GET.
Ćwiczenie z JWT korzysta z jawnie podanych nazw plików, a nie ze stanu połączenia.
Samodzielne laboratorium JWT to ćwiczenie z podpisywania tokenów, a nie serwer MCP.

Testy klienta modelu symulują dostawcę, uruchamiając jednocześnie rzeczywisty serwer MCP.
Nie są wymagane dane uwierzytelniające do chmury, wdrożenie ani płatne usługi.
Renderowanie w przeglądarce, wywołania dostawcy na żywo, integracje z zewnętrznymi edytorami i
wdrożenie w kontenerze/w chmurze wymagają osobnej weryfikacji.

## Inspector

Użyj Inspector 2.18.0 z `--protocol-era modern`. Jeśli rejestr zwróci błąd 404
dla tej wersji, zbuduj
[oficjalne wydanie](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
zamiast używać starszego pakietu. Testy SDK nie są uruchomieniami Inspector.

Inspector upraszcza wyświetlane przez siebie dane wyjściowe. Wspólne testy sprawdzają również
pola w oryginalnych komunikatach protokołu.

## Sprawdź swoją wiedzę

Czy pomyślny wynik testu klienta modelu oznacza, że dostawca działający na żywo jest skonfigurowany?
Nie. Odpowiedź modelu jest symulowana; klient nadal wywołuje rzeczywisty lokalny
serwer MCP.

## Podsumowanie i następny krok

Testy ukierunkowane sprawdzają poszczególne przykłady. Wspólny zestaw sprawdza
komunikaty wymieniane przez klientów i serwery. Wróć do
[Testowania i debugowania](../../08-testing/README.md) aby zaplanować własny test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->