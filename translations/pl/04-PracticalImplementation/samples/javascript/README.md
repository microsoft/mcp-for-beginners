# Praktyczny serwer JavaScript

Ta lekcja jest zgodna ze specyfikacją [Specyfikacja MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj Node.js `26.14.0`, `@modelcontextprotocol/server` i klienta testowego `2.4.0`,
oraz Zod `4.6.7`. To jedna z opcji w ramach
[praktycznej lekcji implementacji](../../README.md), której realizacja zajmuje 60–120
minut, bez uwzględnienia konfiguracji i pobierania. Znaj podstawy JavaScriptu i narzędzi MCP.
Uruchomisz serwer, przetestujesz narzędzie i zasób oraz ustalisz, które
odpowiedzi są symulowane.
SDK to biblioteka używana do tworzenia serwera. Szablon zasobu definiuje
adresy z częścią zmienną; walidacja schematu sprawdza, czy argumenty narzędzia
mają oczekiwaną strukturę. Zdarzenie monitorujące to komunikat emitowany przez program
w celu zapisania informacji o tym, co się wydarzyło.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) demonstruje narzędzie do uzupełniania, szablon zasobu,
`search://{query}` walidację schematu i lokalne zdarzenia monitorujące.
Identyfikator modelu to `demo-model`: odpowiedzi, liczby tokenów i opóźnienia są
symulowane. Nie kontaktujemy się z żadnym dostawcą AI ani wyszukiwarki; nie jest to też przykład generowania strumieniowego.
Tokeny to fragmenty tekstu używane przez model; liczby tokenów w tym przykładzie są
symulowane, a nie oparte na pomiarach użycia modelu.

## Instalacja i uruchamianie

W tym katalogu:

```powershell
npm ci
npm start
```

Serwer oczekuje na klienta przez standardowe wejście/wyjście (stdio). Nie wpisuj
w nim poleceń powłoki. Dzienniki są wysyłane na standardowe wyjście błędów (stderr); standardowe wyjście
(stdout) jest zarezerwowane dla komunikatów MCP.
Naciśnij Ctrl+C, aby zatrzymać serwer. Aby przetestować go bez Inspectora, zatrzymaj go
i uruchom poniższy wspólny zestaw testów; zestaw uruchamia własny serwer.

Implementacja korzysta z funkcji SDK `registerTool` i `registerResource`
metod. `serveStdio` rozpoczyna komunikację przy użyciu bieżącego protokołu i
odrzuca starsze sposoby nawiązywania połączenia. Sama lista obsługiwanych wersji
nie określa sposobu wysyłania wiadomości.

## Uruchom wspólne testy protokołu

Zestaw uruchamia zarówno ten serwer, jak i skompilowaną wersję w TypeScript:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Odkrywanie pozwala klientowi poznać możliwości serwera. Cztery testy
sprawdzają rzeczywiste odkrywanie, narzędzie do uzupełniania, nieprawidłowe dane
wejściowe modelu, szablony zasobów i odczyty, spójność listy narzędzi, żądania i
metadane pamięci podręcznej, nieobsługiwane wersje oraz brak starszych uzgodnień. Metadane pamięci podręcznej
opisują, czy wynik można przechowywać i ponownie wykorzystywać.
Korzystają z prawdziwego, oficjalnego SDK i surowych komunikatów stdio, a nie z imitacji protokołu.
Oczekuj czterech zaliczonych testów i braku błędów. Jeśli `npm ci` zakończy się niepowodzeniem, sprawdź
wersję Node.js i połączenie z rejestrem pakietów. Jeśli zestaw nie może znaleźć
kompilacji TypeScript, przed uruchomieniem powtórz kroki instalacji i kompilacji `npm test`.

## Inspekcja serwera

Najpierw wykonaj [konfigurację Inspector CLI](../../README.md#inspector-cli-setup) .
W tym katalogu:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Polecenia Inspector uruchamiane ad hoc domyślnie korzystają ze starszej generacji protokołu.
Ten przykład nie ma zdalnego odbiornika ani implementacji OAuth. OAuth to
mechanizm przyznawania dostępu do usług; tutaj granicę zaufania wyznacza
lokalny proces uruchamiający serwer.

## Sprawdź i kontynuuj

Znajdź `completion` rejestrację w [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Co ona
zwraca bez kontaktowania się z modelem?

Serwer weryfikuje dane wejściowe narzędzia i udostępnia szablon zasobu; zarówno jego
uzupełnianie, jak i odpowiedzi wyszukiwania są symulowane. Wróć do
[ćwiczenia z lekcji](../../README.md#exercise) lub wypróbuj
[stronicowanie](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->