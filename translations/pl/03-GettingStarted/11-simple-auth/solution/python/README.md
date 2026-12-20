# Weryfikowanie tokenów dostępu OAuth z ograniczonym zakresem

Ta lekcja jest zgodna ze specyfikacją [Specyfikacja MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom lokalny serwer MCP, który akceptuje tokeny z ograniczonym zakresem od zaufanego wystawcy.

## Czego się nauczysz

Zweryfikować podpis i deklaracje tokenu oraz wymagać określonego zakresu.

## Wymagania wstępne

Użyj CPython **3.13.17**, **mcp==2.3.0**, i **PyJWT==2.15.1**.
Potrzebujesz zaufanego wystawcy, który może wydać token dostępu dla tego lokalnego zasobu.
Terminologię JWT, RS256 i JWKS objaśniono w
[laboratorium JWT](../../code/jwt-lab/python/README.md).

## Konfiguracja i uruchomienie

W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

W systemie macOS lub Linux użyj `source .venv/bin/activate` i
`[ -e .env ] || cp .env.example .env`. Krok kopiowania zachowuje istniejący
`.env` plik.
Ustaw `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, oraz `MCP_RESOURCE` dla zaufanego
serwera autoryzacji i lokalnego punktu końcowego. Zasób musi być
`http://127.0.0.1:8000/mcp` dla tego polecenia uruchomienia.
Uzyskaj token dostępu z tym zasobem/jako odbiorcą oraz dokładnym zakresem
`Admin.Write`; ustaw `MCP_ACCESS_TOKEN`. Weryfikator wymaga `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, a także rozdzielanego spacjami `scope` ciągu.
Zachowaj zgodność konfiguracji wystawcy z dokładnym adresem URL wystawcy w tokenie.
Poza lokalnym środowiskiem programistycznym używaj HTTPS dla wystawcy i JWKS.

```powershell
python server.py
```

W drugim terminalu, z tym samym środowiskiem, uruchom `python client.py`.
Wynik zawiera bieżący czas z przesunięciem `+00:00` UTC.
Nigdy nie zatwierdzaj w repozytorium `.env`. `util.py` weryfikuje tokeny; nie generuje już
tokenów ani nie zapisuje poświadczeń do `.env`.

## Czego się nauczysz i co zweryfikujesz

Serwer weryfikuje podpisy RS256 za pomocą skonfigurowanego adresu URL JWKS,
wystawcę, odbiorców, termin ważności, deklaracje tożsamości i dokładne członkostwo w zakresie.
SDK `AuthSettings(validate_token_resource=True)` dodaje powiązanie z zasobem.
SDK udostępnia metadane chronionego zasobu RFC 9728 i odpowiedzi 401;
RFC 8707 wiąże wydane tokeny z tym zasobem.
Serwer nie przekazuje tokenów dostępu do innej usługi.

Etap [podstawowy](../../code/basic/python/README.md) korzysta z tego samego weryfikatora, ale
wymaga `mcp:read`; ten etap demonstruje inną politykę autoryzacji.
Laboratorium [JWT](../../code/jwt-lab/python/README.md) objaśnia podpisy, a nie
wydawanie tokenów OAuth. Żaden z etapów nie zastępuje prawdziwego serwera autoryzacji.

Uruchom [wspólne testy Pythona](../../../tests/python/README.md) z
katalogu głównego repozytorium. Testują rzeczywisty nasłuch HTTP i testowego wystawcę JWKS,
wystawcy/odbiorców/terminu ważności
błędy, sprawdzanie dokładnego zakresu, metadane, znaczniki czasu UTC oraz kontrole Host/Origin.
Te testy offline nie potwierdzają integracji z zewnętrznym wystawcą ani interaktywnego
logowania/PKCE; wymagają one osobnego, skonfigurowanego serwera autoryzacji.

Wzorzec źródłowy: [oficjalna autoryzacja SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Sprawdź swoją wiedzę

Czy ten serwer wydaje tokeny? Nie. Weryfikuje tokeny dostępu z skonfigurowanego
serwera autoryzacji.

## Rozwiązywanie problemów

Jeśli klient nie może się połączyć, sprawdź, czy serwer działa na porcie 8000.
W przypadku błędu 401 lub 403 sprawdź, czy wystawca, odbiorcy, termin ważności i
`Admin.Write` zakres są zgodne z ustawieniami. Nie udostępniaj tokenu ani dzienników zawierających
go.

## Podsumowanie

Serwer weryfikuje tokeny wydane przez wystawcę i wymusza wymagany zakres.

## Co dalej

Przejdź do [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->