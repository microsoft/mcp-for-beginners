# Procedury obsługi narzędzi niskiego poziomu

Ta lekcja jest zgodna ze specyfikacją [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom lokalny serwer z typowanym rejestrem narzędzi i procedurami obsługi żądań niskiego poziomu.

## Czego się nauczysz

Wyświetlać listę narzędzi i weryfikować ich argumenty przed wywołaniem procedury obsługi.

## Wymagania wstępne

Użyj Node.js 26.14.0 LTS i modular SDK 2.4.0. Ten przykład zawiera typowany
rejestr narzędzi i instaluje procedury obsługi metod tekstowych niskiego poziomu dla `tools/list`
oraz `tools/call` za pomocą `McpServer.server`. Zod weryfikuje argumenty przed
uruchomieniem wywołań zwrotnych; SDK dodaje nowoczesną otoczkę żądania i odpowiedzi.
Najpierw zapoznaj się z [zaawansowaną lekcją o serwerze](../../README.md) .

## Instalacja, kompilacja i uruchamianie

W tym katalogu wykonaj:

```sh
npm ci
npm run build
npm start
```

Serwer zapisuje diagnostykę uruchamiania na stderr i oczekuje na komunikaty JSON-RPC na
stdin. Brak danych na stdout nie oznacza błędu. Zatrzymaj serwer, naciskając **Ctrl+C**.

## Testowanie

```sh
npm test
```

Test kompiluje przykład, sprawdza wywołania zwrotne operacji arytmetycznych i schematy JSON,
a następnie wywołuje oba narzędzia za pośrednictwem oficjalnego klienta SDK przypiętego do wersji `2026-07-28`.

W Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Lista zawiera `add` oraz `subtract`, z których każde wymaga wartości liczbowych `a` i `b`.
Wywołanie zwraca wynik tekstowy zawierający odpowiedź wywołania zwrotnego `3`.
Wynik narzędzia zawiera również przekazane argumenty; podczas testowania przykładu używaj wartości
niezawierających danych wrażliwych.

Użyj `--tool-name add2` aby wypróbować nieznane narzędzie, lub `--tool-arg a=1 c=2`
aby pominąć wymagane argumenty `b`. Inspector może odrzucić nieznane nazwy przed przekazaniem wywołania;
bezpośrednie wywołanie dociera do `isError: true` wyniku. Nieprawidłowe
argumenty zwracają błąd narzędzia z komunikatem diagnostycznym Zod, a nie prawidłowy
wynik działania arytmetycznego.

Zobacz [wspólny zestaw testów protokołu](../../../tests/javascript/README.md) aby znaleźć
testy surowych komunikatów oraz rozwiązanie awaryjne z Inspectorem korzystające z oficjalnego źródła, gdy rejestr
nie zawiera przypiętej wersji.

## Rozwiązywanie problemów

Jeśli polecenie nie może znaleźć skompilowanego pliku lub pakietu, uruchom `npm ci` oraz
`npm run build` w tym katalogu, zanim spróbujesz ponownie.

## Sprawdź swoją wiedzę

Co się dzieje, gdy wywołujący pominie wymagany argument? Walidator zgłasza
błąd narzędzia zamiast zwrócić wynik działania arytmetycznego.

## Podsumowanie

Rejestr opisuje narzędzia i weryfikuje ich argumenty przed przekazaniem wywołania.

## Co dalej

Wróć do [zaawansowanej lekcji o serwerze](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->