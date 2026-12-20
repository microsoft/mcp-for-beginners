# Wielokrotna wymiana w Pythonie

Ta lekcja dotyczy specyfikacji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naucz się zwracać `input_required`, chronić stan, uzyskiwać decyzję użytkownika i
ponawiać próbę z dokładnym echem stanu. Przeczytaj
[informacje o tożsamości lekcji i granicach ponawiania](../../README.md#protect-continuation-state).

## Wymagania wstępne i konfiguracja

Użyj Pythona 3.13.17. W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

W systemach macOS/i Linuxa aktywuj za pomocą `source .venv/bin/activate` zamiast tego.
Przypięte wersje to MCP SDK 2.3.0, Uvicorn 0.54.0 i httpx2 2.17.0.
Minimalna obsługiwana wersja SDK to 2.0.0; ten przykład korzysta z nowszej wersji docelowej repozytorium.

## Uruchom

```powershell
python -W error client.py
```

Oczekuj `input_required: original request has ended`Wpisz `brief` gdy pojawi się
monit, a następnie oczekuj `complete: brief note about MCP`. Powtórz, używając `decline`
lub `cancel`; nie powinien pojawić się żaden komunikat. Klient nigdy automatycznie nie wyraża zgody.

W przypadku HTTP pozostaw ten serwer uruchomiony:

```powershell
python -W error server.py --http
```

W drugim terminalu, w tym samym środowisku:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Interakcja przebiega tak samo. Zatrzymaj serwer, naciskając Ctrl+C.

## Uruchom ćwiczenie w trybie URL

`url_server.py` udostępnia `demo_forecast`, które zbiera fikcyjny klucz API na
własnej stronie dostępnej przez loopback. `url_client.py` wyświetla dokładny URL i pyta o zgodę, zanim
otworzy przeglądarkę; nigdy samodzielnie nie pobiera zawartości spod tego URL-a i ponawia pierwotne wywołanie
w celu uzyskania wyniku. Najpierw przeczytaj
[omówienie lekcji](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Wpisz `open`, zaloguj się na stronie jako `local-process`, wpisz przykładowy klucz, na przykład
`demo-key-12345`, a następnie naciśnij Enter w terminalu. Oczekuj
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Wpisz `decline` zamiast tego, aby zobaczyć
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Dodaj `--no-browser` aby wyświetlić URL zamiast otwierać przeglądarkę.

W przypadku HTTP pozostaw uruchomiony `python -W error url_server.py --http` , a następnie uruchom:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Zaloguj się na stronie jako `local-alice`, czyli tożsamość wysyłaną przez tego klienta.

Oba klienty odrzucają `resultType` którego nie rozpoznają, zamiast uznawać go
za ukończony; zobacz
[Sprawdź resultType, zanim podejmiesz działanie](../../README.md#check-resulttype-before-you-act).

## Sprawdź

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Oczekuj pięciu zaliczonych testów protokołu, `Ran 27 tests` z `OK` dla trybu URL
i `resultType` testami oraz `preview_note` narzędziem. Testy uruchamiają i zatrzymują
własne serwery i przed rozpoczęciem czekają na odpowiedź każdego serwera HTTP.
Inspector sprawdza wykrywanie, a testy klienta SDK obejmują całą wymianę.
Zobacz [źródła API i dowody](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->