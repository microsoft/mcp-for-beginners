# Bezstanowy rdzeń z .NET

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Poznaj rzeczywiste wykrywanie, metadane dla każdego żądania, jawne uchwyty oraz międzyreplikacyjną
autoryzację. Przeczytaj [lekcję oraz ostrzeżenie dotyczące tożsamości wyłącznie lokalnej](../../README.md)
przed uruchomieniem trybu HTTP.

## Wymagania wstępne i konfiguracja

Użyj .NET SDK 10.0.404 i Python 3.13.17 do uruchomienia testera korzystającego ze standardowej biblioteki.
W tym katalogu:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` i `ModelContextProtocol.AspNetCore` są przypięte do
2.4.1, z docelową wersją `net10.0`. Minimalna obsługiwana wersja SDK to 2.0.0; w tym przykładzie użyto
nowszego celu repozytorium. Kompilacja traktuje ostrzeżenia jako błędy.

## Uruchom

```powershell
dotnet run --no-build -- --client
```

Oczekuj `Discovered 2026-07-28`, obu nazw narzędzi oraz wyniku zawierającego `guide`.
Klient przypina rewizję i przeprowadza rzeczywiste wykrywanie bez powrotu do starszego mechanizmu.

W przypadku HTTP pozostaw uruchomiony ten serwer:

```powershell
dotnet run --no-build -- --http
```

W innym terminalu:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Oczekuj wyniku JSON zawierającego `guide`. Testy sprawdzają, czy utworzenie i
kontynuacja korzystają z różnych replik. Zatrzymaj serwer, naciskając Ctrl+C.

## Weryfikacja

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Oczekuj pięciu zaliczonych testów i dwóch wyświetlonych narzędzi. Testy uruchamiają i zatrzymują własne
serwery. Informacje o pochodzeniu API i ograniczeniach dowodów znajdziesz w [lekcji](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->