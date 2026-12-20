# Serwer TypeScript stdio

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom lokalny serwer MCP komunikujący się przez standardowe wejście i wyjście.
Host uruchamia serwer jako podproces i wymienia ustrukturyzowane żądania
i odpowiedzi JSON-RPC za pośrednictwem tych strumieni.

## Czego się nauczysz

Odkrywać narzędzia i wywoływać je za pomocą transportu stdio.

## Wymagania wstępne

Użyj Node.js 26.14.0 LTS i modularnego SDK 2.4.0.
Ten przykład uzupełnia [lekcję stdio](../../README.md).

## Konfiguracja i uruchamianie

W tym katalogu:

```sh
npm ci
npm run build
npm run inspector
```

W Inspectorze wybierz nowoczesną generację protokołu. Aby przeprowadzić kontrolę wyłącznie przez CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Lista narzędzi zawiera `add`, `multiply`, `get_greeting`, a także `get_server_info`.
Na przykład `add` z `a` ustawionym na `2` oraz `b` ustawionym na `3` zwraca
`2 + 3 = 5`.

Jeśli rejestr pakietów nie może znaleźć Inspector 2.18.0, skorzystaj z
[instrukcji kompilacji ze źródeł](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
jako alternatywy dostępnej wyłącznie przez CLI.

Wywołaj `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, a także `get_server_info()`.
`serveStdio(createServer)` obsługuje wykrywanie i nowoczesne koperty żądań
(informacje towarzyszące każdemu żądaniu). SDK dodaje pola transportowe `resultType`
i pola pamięci podręcznej, aby opisać kompletność i ponowne wykorzystanie odpowiedzi; wywołujący nie
inicjują sesji MCP. Diagnostyka uruchamiania trafia na stderr, nigdy na stdout.

`npm start` oczekuje na dane wejściowe JSON-RPC i nie otwiera portu HTTP. Host
zwykle sam uruchamia ten proces. Użyj hosta obsługującego `2026-07-28`
wykrywanie i przypnij tę wersję, zamiast zakładać domyślną wersję SDK.

## Rozwiązywanie problemów

Jeśli Inspector nie może uruchomić serwera, sprawdź, czy `npm ci` i `npm run build`
zostały wykonane w tym katalogu, zanim spróbujesz ponownie.

## Sprawdź swoją wiedzę

Czy `npm start` otwiera port HTTP? Nie. Serwer oczekuje na komunikaty stdio.

## Podsumowanie

Host MCP uruchamia serwer jako podproces i wymienia komunikaty przez stdio.

## Co dalej

Przejdź do [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->