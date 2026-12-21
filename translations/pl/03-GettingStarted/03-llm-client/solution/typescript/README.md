# Uruchamianie tego przykładu

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten klient korzysta z dużego modelu językowego (LLM) dostarczonego przez dostawcę: wyświetla on
narzędzia serwera MCP, przekazuje je modelowi i wywołuje narzędzie wybrane przez model.

## Czego się nauczysz

Przekazywać definicje narzędzi MCP do modelu i wykonywać wybrane przez niego narzędzia.

## Wymagania wstępne

Potrzebujesz [Node.js](https://nodejs.org/) 26.14.0 LTS oraz wdrożenia modelu w
Microsoft Foundry (Azure OpenAI). Użyj obsługiwanej wersji Node.js LTS.
Uruchom poniższe polecenia z tego katalogu. Żądania do dostawcy mogą wiązać się z opłatami.

## -1- Instalowanie zależności

```bash
npm ci
```

## -2- Konfigurowanie Microsoft Foundry

Aby sprawdzić działanie w trybie offline, uruchom `npm test`. Kompiluje przykład, symuluje punkt końcowy modelu
na localhost i sprawdza zatwierdzanie oraz odmowę w trybie nieinteraktywnym. To
nie weryfikuje działającego wdrożenia Microsoft Foundry.

Wdróż aktywny model, taki jak `gpt-5.1` w Microsoft Foundry, a następnie ustaw:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

W programie PowerShell ustaw te same wartości za pomocą:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Zastąp symbole zastępcze własnymi wartościami. `AZURE_OPENAI_DEPLOYMENT` to
nazwa wdrożenia, która może się różnić od nazwy modelu. Nie zatwierdzaj kluczy w repozytorium.
Dostawca otrzymuje prompt i opisy narzędzi. Używaj przykładów niezawierających danych wrażliwych
i zapoznaj się z zasadami dostawcy dotyczącymi przetwarzania danych.

## -3- Kompilowanie przykładu

```bash
npm run build
```

## -4- Uruchamianie klienta

```sh
npm run client
```

Klient uruchamia serwer (`build/index.js`) za pośrednictwem standardowego wejścia i
wyjścia (stdio) i kończy działanie po zakończeniu. Powinien pojawić się wynik podobny do:
Jeśli model wybierze narzędzie, sprawdź jego nazwę i argumenty, a następnie wpisz `y` aby
je zatwierdzić. Odmowa lub nieinteraktywne dane wejściowe powodują bezpieczne przerwanie działania. Model może
odpowiedzieć bez wybierania narzędzia.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Ten przykład wyświetla wynik narzędzia, ale nie odsyła go do
modelu w celu uzyskania odpowiedzi końcowej. Dzienniki zawierają argumenty i wyniki narzędzi, dlatego używaj
danych niezawierających informacji wrażliwych i sprawdzaj dzienniki przed ich udostępnieniem.

## Rozwiązywanie problemów

Jeśli klient zgłasza, że `AZURE_OPENAI_ENDPOINT` oraz
`AZURE_OPENAI_API_KEY` są wymagane, ustaw obie wartości w terminalu, w którym uruchamiasz
klienta. Jeśli nie można znaleźć wdrożenia, sprawdź punkt końcowy i
`AZURE_OPENAI_DEPLOYMENT` wartość względem wdrożenia w Foundry.

## Sprawdź swoją wiedzę

Czy test offline dowodzi, że wdrożenie Foundry działa? Nie. Symuluje on
punkt końcowy modelu i nie sprawdza autoryzacji w chmurze.

## Podsumowanie

Model wybiera narzędzie, a klient MCP je wykonuje.

## Co dalej

Przejdź dalej do [korzystania z serwera w VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->