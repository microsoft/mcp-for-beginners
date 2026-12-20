# Wejście wieloetapowe z .NET

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Poznaj `InputRequiredException`, chroniony stan z limitem czasu oraz SDK
procedurę obsługi elicitation, która prosi o podjęcie rzeczywistej decyzji przez użytkownika. Przeczytaj
[granice tożsamości i ponownego odtwarzania](../../README.md#protect-continuation-state).

## Wymagania wstępne i konfiguracja

Użyj .NET SDK 10.0.404 i Python 3.13.17 na potrzeby test runnera korzystającego ze standardowej biblioteki.
W tym katalogu:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` i `ModelContextProtocol.AspNetCore` są przypięte do wersji
2.4.1, przeznaczonej dla `net10.0`. Minimalna obsługiwana wersja SDK to 2.0.0; ten przykład używa
nowszej wersji docelowej repozytorium. Kompilacja traktuje ostrzeżenia jako błędy.

## Uruchom

```powershell
dotnet run --no-build -- --client
```

Oczekuj `input_required: original request has ended`. Wpisz `brief` po wyświetleniu monitu
następnie oczekuj `complete: brief note about MCP`. Powtórz, używając `decline`
lub `cancel`; nie oczekuj żadnej notatki. SDK odsyła stan i ponawia próbę dopiero po tym, jak
procedura obsługi zwróci decyzję użytkownika.

W przypadku HTTP pozostaw uruchomiony ten serwer:

```powershell
dotnet run --no-build -- --http
```

W drugim terminalu:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Interakcja przebiega tak samo. Zatrzymaj serwer, naciskając Ctrl+C.

## Weryfikacja

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Oczekuj pięciu zaliczonych testów i `preview_note` narzędzia. Testy uruchamiają i zatrzymują
własne serwery. Inspector sprawdza wykrywanie; testy klienta SDK weryfikują
pełny przebieg. Zobacz [źródła API i dowody](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->