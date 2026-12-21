# Serwer kalkulatora dla klienta .NET

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) z oficjalnym C# SDK 2.4.1.

Zbuduj serwer kalkulatora używany przez klienta .NET.

## Czego się nauczysz

Uruchom serwer stdio i połącz go z towarzyszącym klientem.

## Wymagania wstępne

Użyj [zestawu SDK .NET 10 w wersji 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (środowiska uruchomieniowego 10.0.15) i pełnej kopii repozytorium.
Zapoznaj się z [pierwszą lekcją o kliencie](../../README.md).

## Budowanie i uruchamianie

Z tego katalogu:

```shell
dotnet build
dotnet run --no-build
```

Serwer oczekuje na żądania stdio i zapisuje dzienniki do stderr. SDK obsługuje wykrywanie, metadane protokołu dla każdego żądania oraz koperty wyników. Jego `add` przyjmuje argumenty całkowite `a` oraz `b`; `a=2, b=4` zwraca `Sum 6`.

Podstawowy klient [podstawowy klient](../dotnet/README.md) uruchamia automatycznie zbudowany serwer. Nie pozostawiaj uruchomionego osobnego procesu serwera.

## Testowanie

W katalogu głównym repozytorium postępuj zgodnie z [instrukcjami testowania .NET](../../../tests/dotnet/README.md). Zestaw testów korzysta ze ścisłego `2026-07-28` klienta do wykrywania serwera, wyświetlania listy i wywoływania `add`, a także weryfikowania błędów nieobsługiwanej wersji bez uzgadniania inicjalizacji.

## Rozwiązywanie problemów

Jeśli klient nie może uruchomić serwera, uruchom `dotnet build` w tym katalogu
i sprawdź, czy wybrano zestaw SDK .NET 10.

## Sprawdź swoją wiedzę

Czy klient .NET wymaga osobnego procesu serwera? Nie. Klient
automatycznie uruchamia skompilowany serwer.

## Podsumowanie

Towarzyszący klient uruchamia ten skompilowany serwer jako podproces.

## Co dalej

Uruchom [podstawowego klienta .NET](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->