# Uruchamianie tego przykładu

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom klienta, który uruchamia lokalny serwer MCP i komunikuje się z nim.

## Czego się nauczysz

Pobierzesz prompt, odczytasz zasób i wywołasz narzędzie.

## Wymagania wstępne

Potrzebujesz [Node.js](https://nodejs.org/) 26.14.0 LTS. Użyj obsługiwanej wersji LTS.
Ten przykład towarzyszy [lekcji o kliencie](../../README.md).
Uruchom poniższe polecenia z tego katalogu.

## -1- Zainstaluj zależności

```bash
npm ci
```

## -2- Zbuduj przykład

```bash
npm run build
```

Kompiluje to serwer (`src/index.ts`) i klienta (`src/client.ts`)
do `build/`.

## -3- Uruchom klienta

```sh
npm run client
```

Klient uruchamia serwer przez standardowe wejście i wyjście (stdio), więc
nie potrzebujesz osobnego terminala serwera. Pobiera prompt (wiadomość wielokrotnego użytku),
wyświetla szablony zasobów (wzorce adresów zasobów), odczytuje
`greeting://hello` wywołuje `add` i kończy działanie.

Powinien pojawić się wynik podobny do:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Wynik narzędzia może zawierać dodatkowe metadane.

## Rozwiązywanie problemów

Jeśli klient nie może znaleźć serwera, uruchom `npm ci` i `npm run build` najpierw w tym
katalogu. Klient uruchamia `build/index.js` się.

## Sprawdź swoją wiedzę

Czy potrzebujesz osobnego terminala serwera? Nie. Klient uruchamia serwer stdio.

## Podsumowanie

Klient uruchamia serwer, korzysta z jego promptu, zasobu i narzędzia, a następnie go zamyka.

## Co dalej

Przejdź do [lekcji o kliencie LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->