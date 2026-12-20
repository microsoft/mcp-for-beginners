# Uruchom ten przykład

Ta lekcja jest zgodna ze specyfikacją [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) i korzysta przy tym z oficjalnego C# SDK 2.4.1.

Uruchom klienta .NET, który łączy model z lokalnym serwerem kalkulatora.

## Czego się nauczysz

Konwertować narzędzia MCP na definicje narzędzi modelu i uruchamiać wybrane narzędzie.

## Wymagania wstępne

> [!NOTE]
> Wdróż aktywny model, taki jak `gpt-5.1` w Microsoft Foundry i skonfiguruj
> jego punkt końcowy, klucz API i nazwę wdrożenia.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Użyj [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (środowiska uruchomieniowego 10.0.15).
Użyj pełnego klonu repozytorium i uruchamiaj polecenia z tego katalogu. Żądania do dostawcy
mogą wiązać się z opłatami. Stały prompt arytmetyczny i definicje narzędzi
są wysyłane do dostawcy modelu; jeśli je zmienisz, używaj przykładów niezawierających poufnych danych.
Argumenty wywołania narzędzia są wyświetlane, więc sprawdź wynik przed jego udostępnieniem.

Klient MCP przypina wersję protokołu `2026-07-28` dzięki czemu wykrywanie narzędzi i metadane poszczególnych żądań nie przechodzą po cichu na starszy uzgadniany protokół. Klient OpenAI wywołuje model bezpośrednio; ten przykład nie korzysta z inicjowanego przez serwer próbkowania MCP.

## Zbuduj serwer

Klient uruchamia skompilowany serwer .NET z katalogu `02-client/solution/server`, więc najpierw go zbuduj:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Zainstaluj biblioteki

```sh
dotnet restore
```

Spowoduje to zainstalowanie klienta OpenAI dla .NET i zestawu SDK Model Context Protocol.

## Uruchom

```sh
dotnet run
```

W przypadku modelu, który wybierze narzędzie `add` , sprawdź jego nazwę i argumenty oraz
wpisz `y` aby zatwierdzić. Odmowa lub brak interaktywnego wejścia powoduje bezpieczne przerwanie. Wynik
może wyglądać podobnie do poniższego; wybór i odpowiedź modelu mogą się różnić.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Klient pobiera listę narzędzi serwera, przekazuje ich definicje modelowi
i wyświetla wynik, gdy model wybierze narzędzie. Ten przykład nie wysyła
wyniku narzędzia z powrotem do modelu, by uzyskać kolejną odpowiedź.

## Testowanie bez poświadczeń do chmury

W pełnym klonie repozytorium postępuj zgodnie z [instrukcjami testowania .NET](../../../tests/dotnet/README.md). Zestaw testów uruchamia lokalny symulowany punkt końcowy modelu, sprawdza wygenerowaną definicję narzędzia i weryfikuje, czy nieinteraktywne wywołanie narzędzia jest odrzucane. Nie wykonuje wywołań do chmury i nie wymaga poświadczeń.

Uruchomienie na żywo w Microsoft Foundry wymaga poświadczeń i aktywnego wdrożenia.
Symulator nie weryfikuje autoryzacji w chmurze ani dostępności modelu.

## Rozwiązywanie problemów

Jeśli klient nie może uruchomić serwera, sprawdź, czy `dotnet build` zostało wykonane w katalogu
W przypadku błędów dostawcy sprawdź punkt końcowy, nazwę wdrożenia
i klucz API w tym samym terminalu; nie udostępniaj klucza.

## Sprawdź swoją wiedzę

Czy symulator offline weryfikuje dostęp do wdrożenia w chmurze? Nie. Testuje
klienta i serwer MCP bez wysyłania żądania do chmury.

## Podsumowanie

Klient przekazuje modelowi definicje narzędzi MCP i wywołuje serwer.

## Co dalej

Kontynuuj, korzystając z [serwera w VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->