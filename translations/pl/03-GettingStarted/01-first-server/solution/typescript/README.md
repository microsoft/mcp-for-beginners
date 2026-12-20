# Uruchamianie tego przykładu

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Czego się nauczysz

Uruchom serwer i sprawdź jego narzędzie, zasób oraz prompt.

## Wymagania wstępne

Potrzebujesz [Node.js](https://nodejs.org/) w wersji 26.14.0 LTS, która zawiera `npm` oraz `npx`. Użyj obsługiwanej wersji LTS.
Ten przykład uzupełnia [twój pierwszy serwer](../../README.md). Udostępnia narzędzie do
dodawania, zasób powitalny i prompt do przeglądu kodu. Uruchom polecenia
poniżej z tego katalogu.

## Pojęcia

Narzędzie wykonuje działanie, zasób udostępnia dane, a prompt dostarcza
wiadomość do ponownego użycia. Transport stdio przesyła komunikaty MCP przez standardowe
wejście i wyjście procesu.

## -1- Zainstaluj zależności

```bash
npm ci
```

## -2- Zbuduj przykład

```bash
npm run build
```

To kompiluje `src/index.ts` do `build/index.js`.

## -3- Uruchom przykład

```bash
npm start
```

Serwer korzysta z transportu stdio, więc niczego nie wyświetla i czeka na klienta na standardowym wejściu. Naciśnij `Ctrl+C` aby go zatrzymać.

## -4- Przetestuj przykład

Nie musisz pozostawiać uruchomionego serwera z kroku 3: Inspector uruchamia własną kopię serwera. Wykonaj następujące polecenie:

```bash
npm run inspector
```

Powinno to uruchomić serwer WWW z interfejsem graficznym umożliwiającym przetestowanie przykładu.

Po połączeniu serwera:

- spróbuj wyświetlić listę narzędzi i uruchomić `add`, podając argumenty 2 i 4. W wyniku powinno pojawić się 6.
- przejdź do zasobów i szablonów zasobów, a następnie wybierz `greeting`, wpisz imię, a powinno pojawić się powitanie zawierające podane imię.
- przejdź do promptów i wybierz `review-code`, wpisz fragment kodu, a powinien pojawić się prompt z prośbą o jego sprawdzenie.

### Testowanie w trybie CLI

Uruchomiony Inspector to aplikacja Node.js. Możesz też uruchomić go w trybie CLI, wykonując następujące polecenie:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Wyświetla ono narzędzia serwera. Dane wyjściowe obejmują narzędzie `add` z liczbowymi
`a` oraz `b` danymi wejściowymi, podobnie jak w poniższym przykładzie; mogą pojawić się dodatkowe metadane:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Aby wywołać narzędzie, wpisz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Zwrócony tekst zawiera `3`, podobnie jak w poniższym przykładzie; mogą pojawić się
dodatkowe metadane:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Aby odczytać zasób powitalny, wpisz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Zwrócona zawartość obejmuje powitanie, podobne do poniższego; mogą pojawić się
dodatkowe metadane:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Dowiedz się więcej o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Rozwiązywanie problemów

Jeśli rejestr npm nie może znaleźć Inspector 2.18.0, skorzystaj z
[instrukcji kompilacji ze źródeł](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
, aby zamiast tego zbudować jego CLI. CLI zbudowane ze źródeł jest niezależne od interfejsu WWW.

## Sprawdź swoją wiedzę

Czy Inspector wymaga, aby serwer z kroku 3 nadal działał? Nie. Inspector
uruchamia własny serwer.

## Podsumowanie

Serwer udostępnia przez stdio narzędzie, szablon zasobu i prompt.

## Co dalej

Przejdź dalej i utwórz [swojego pierwszego klienta](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->