# .NET calculator client

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) z oficjalnym C# SDK 2.4.1.

Uruchom klienta, który uruchamia lokalny serwer kalkulatora .NET.

## Czego się nauczysz

Wykrywać serwer i wywoływać jego narzędzie dodawania przez stdio.

## Wymagania wstępne

Użyj [zestawu .NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (środowisko uruchomieniowe 10.0.15).
Użyj pełnego klonu repozytorium i uruchamiaj polecenia z tego katalogu.
Zapoznaj się z [pierwszą lekcją o kliencie](../../README.md).

Klient przypina wersję `McpClientOptions.ProtocolVersion` do `2026-07-28`, co zapobiega przejściu na starszy mechanizm uzgadniania. SDK wykrywa serwer i wysyła metadane wersji oraz możliwości z każdym żądaniem.

## -1- Zbuduj serwer

Klient uruchamia skompilowany serwer z sąsiedniego
[serwera](../server/README.md) projektu, więc najpierw go zbuduj:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Zainstaluj zależności

```bash
dotnet restore
```

## -3- Uruchom przykład

```bash
dotnet run
```

Klient wyświetla `add` narzędzie i zgłasza `Result: Sum 4`. Komunikaty dziennika serwera
mogą być również wyświetlane na stderr.

## Test automatyczny

Po sklonowaniu całego repozytorium postępuj zgodnie z [instrukcjami testowania .NET](../../../tests/dotnet/README.md). Zestaw testów uruchamia tego klienta i sprawdza `Result: Sum 4` oprócz odpowiedzi serwera na poziomie protokołu.

## Rozwiązywanie problemów

Jeśli klient nie może uruchomić serwera, zbuduj sąsiedni projekt `server` zgodnie z
powyższymi instrukcjami i sprawdź wersję SDK. Następnie uruchom klienta z tego katalogu.

## Sprawdź swoją wiedzę

Dlaczego najpierw trzeba zbudować serwer? Ten klient uruchamia skompilowany zestaw serwera.

## Podsumowanie

Klient uruchamia serwer, wykrywa jego narzędzie i je wywołuje.

## Co dalej

Przejdź do [lekcji o kliencie LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->