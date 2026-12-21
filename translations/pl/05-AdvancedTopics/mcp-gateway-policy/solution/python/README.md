# Polityka bramy w Pythonie

> Lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom bramę polityk, serwer MCP i atrapę dostawcy na loopbacku, a następnie
obserwuj, jak klient hosta odzwierciedla nagłówki, podnosi zakresy uprawnień, przenosi ślad i bezpiecznie ponawia
próbę zapisu po utracie odpowiedzi. Najpierw przeczytaj [omówienie lekcji](../../README.md) najpierw.

## Wymagania wstępne i konfiguracja

Użyj Python 3.13.17. W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux `source .venv/bin/activate` zamiast tego.
Jedynym przypiętym pakietem jest MCP SDK 2.3.0. Laboratorium importuje także `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, a także `opentelemetry-api`, które
ta wersja SDK instaluje.

## Uruchamianie

```powershell
python -W error client.py
```

Klient uruchamia dostawcę, serwer MCP i bramę na wolnych
portach loopback, przeprowadza jeden scenariusz i wypisuje pięć wierszy JSON. Porównaj je
z [oczekiwanym wynikiem](../../README.md#run-the-lab).

Aby pozostawić stos uruchomiony i wysyłać własne żądania, uruchom
`python gateway.py --port 8765`. Wypisuje adres URL bramy i wystawcę laboratoryjnego,
i działa do naciśnięcia Ctrl+C. W drugim terminalu, w tym katalogu, wygeneruj
token laboratoryjny dla tej bramy:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Wyślij go jako `Authorization: Bearer <token>` z nagłówkami routingu opisanymi w
lekcji. Brama odrzuca każde żądanie zawierające `Origin` nagłówek,
więc użyj klienta innego niż przeglądarka, takiego jak `curl`.

## Pliki

| Plik | Zawartość |
| --- | --- |
| `gateway.py` | Brama polityk, moduł `running_stack()` pomocniczy i błąd z utraconą odpowiedzią. |
| `server.py` | `MCPServer` z `get_forecast` i `book_slot`, obsługujący idempotencję `BookingStore`, oraz `ProviderStub`. |
| `client.py` | `HostClient`: odzwierciedlanie nagłówków, ograniczone podnoszenie uprawnień, kontekst śladu i bezpieczne ponowienia. |
| `tokens.py` | Wystawca laboratoryjny: tokeny HS256, hierarchia zakresów, zgoda i wymiana kodu z `iss`. |
| `tracing.py` | W3C `traceparent` parsowanie kontekstu śledzenia, filtrowanie baggage i dziennik spanów w pamięci. |
| `test_gateway.py` | 44 testy pogrupowane według kryterium. |

## Weryfikacja

```powershell
python -W error -m unittest -v test_gateway
```

Oczekuj 44 zaliczonych testów. Działają offline i nasłuchują wyłącznie na `127.0.0.1` na
portach efemerycznych. `python -m pytest -q` uruchamia te same testy.

| Klasa testowa | Kryterium |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, a wersja protokołu odpowiada treści; `tools/list` bez `Mcp-Name` przechodzi. |
| `McpParamTests` | Poprawna `Region` , nieprawidłowe adnotacje oraz niezgodności nagłówka/z treścią. |
| `AuthorizationTests` | Błędy wystawcy, odbiorcy, wygaśnięcia i podpisu (401) są odrębne od błędów zakresów uprawnień (403); nagłówki nigdy nie stanowią autoryzacji. |
| `StepUpTests` | Wyzwanie, zgoda, suma zakresów uprawnień, jedna próba ponowienia, odmowa, ograniczona liczba ponowień i RFC 9207 `iss`. |
| `TraceTests` | Ten sam identyfikator śladu i powiązania nadrzędne są zachowywane przez dostawcę, wraz z `tracestate`; wrażliwe dane baggage są odrzucane. |
| `DroppedResponseTests` | Nowy identyfikator żądania z tym samym kluczem operacji powoduje utworzenie jednej rezerwacji. |
| `DemoTests` | `client.py` wypisuje wynik opisany w lekcji. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->