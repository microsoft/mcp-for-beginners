# Chroń endpoint MCP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Połącz lokalnego klienta MCP z serwerem chronionym tokenem dostarczonym przez wystawcę.

## Czego się nauczysz

Skonfiguruj weryfikację tokenów i odróżniaj uwierzytelnianie od wystawiania tokenów.

## Wymagania wstępne

Użyj CPython **3.13.17**, **mcp==2.3.0**, i **PyJWT==2.15.1**.
Potrzebujesz zaufanego wystawcy, który może wystawić token dostępu dla tego lokalnego zasobu.
Terminologię JWT, RS256 i JWKS znajdziesz w [laboratorium JWT](../../jwt-lab/python/README.md).

## Konfiguracja i uruchamianie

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
Ustaw `OAUTH_ISSUER` i `OAUTH_JWKS_URL` na zaufanego wystawcę oraz jego publiczny
adres URL zestawu kluczy, a następnie ustaw
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Uzyskaj od tego wystawcy token dostępu RS256 z odbiorcą/zasób równy
wartości `MCP_RESOURCE` i dokładnym zakresem `mcp:read`. Umieść go w `MCP_ACCESS_TOKEN`.
Poza lokalnym środowiskiem programistycznym używaj HTTPS dla wystawcy i JWKS.

```powershell
python server.py
```

Uruchom `python client.py` w drugim terminalu, używając tego samego środowiska.
Klient wykrywa nowoczesny serwer i wywołuje `get_time`, która zwraca
znacznik czasu UTC uwzględniający strefę czasową. Nigdy nie zatwierdzaj `.env` ani nie używaj klucza API dostawcy jako tokenu dostępu
MCP.

## Czego się nauczysz

Oficjalne SDK `TokenVerifier` i `AuthSettings` wymuszają uwierzytelnianie,
dokładne zakresy i powiązanie z zasobem. Ten etap korzysta ze wspólnego
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), który weryfikuje podpisy RS256
względem JWKS, wystawcę, odbiorcę, wymagane deklaracje tożsamości i
wygaśnięcie tokenu. Etap rozwiązania wymaga `Admin.Write` zamiast `mcp:read`.
Nie pozostaje żaden stały token ani niestandardowe oprogramowanie pośredniczące do analizowania nagłówków.

SDK publikuje `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Nieuwierzytelnione wywołania otrzymują odpowiedź 401 z `WWW-Authenticate` i wskaźnikiem do metadanych
. Tokeny prawidłowe, ale bez wymaganego zakresu, otrzymują odpowiedź 403.
Żądanie tokenu dla dokładnego zasobu jest zgodne z RFC 8707.
Ten przykład korzysta z istniejącego tokenu; nie demonstruje interaktywnego
logowania, wyrażania zgody ani PKCE.

Uruchom [wspólne testy Python](../../../../tests/python/README.md) z katalogu głównego
repozytorium. Korzystają one z lokalnego wystawcy JWKS przeznaczonego wyłącznie do testów i używają rzeczywistych podpisów RSA,
a nie weryfikatora omijającego kontrolę. Integracja z zewnętrznym wystawcą wymaga
danych uwierzytelniających i zaufanego wystawcy.

Wzorzec źródłowy: [autoryzacja oficjalnego SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Sprawdź swoją wiedzę

Czy ten przykład wystawia tokeny dostępu? Nie. Weryfikuje tokeny od zaufanego
wystawcy.

## Rozwiązywanie problemów

Jeśli klient nie może się połączyć, sprawdź, czy serwer działa na porcie 8000.
W przypadku błędu 401 lub 403 sprawdź, czy wystawca, odbiorca, termin ważności i `mcp:read`
zakres są zgodne z ustawieniami. Nie udostępniaj tokenu ani dzienników, które go zawierają.

## Podsumowanie

Serwer weryfikuje token dostępu dostarczony przez wystawcę, zanim obsłuży żądanie.

## Co dalej

Kontynuuj, korzystając z [rozwiązania uwierzytelniania](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->