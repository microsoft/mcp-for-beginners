# Poznaj podpisane deklaracje JWT

Ta lekcja jest zgodna z [specyfikacją MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Podpisz i zweryfikuj lokalny token demonstracyjny bez uruchamiania serwera MCP.

## Czego się nauczysz

Rozpoznawać typowe deklaracje JWT i wyjaśniać, co weryfikuje podpis.

## Wymagania wstępne

Używaj CPythona **3.13.17** i **PyJWT[crypto]==2.15.1**.
Pozostałe przykłady MCP korzystają z **mcp==2.3.0**; to laboratorium wprowadzające nie
udostępnia punktu końcowego MCP.

## Konfiguracja i uruchomienie

W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

W systemie macOS lub Linux aktywuj środowisko za pomocą `source .venv/bin/activate`.
Program generuje efemeryczny klucz RSA, podpisuje token JWT RS256 ważny przez pięć minut,
a następnie weryfikuje podpis, wystawcę, odbiorców i datę ważności przed wyświetleniem deklaracji.
Klucz i token nie są zapisywane na dysku.

Dane wyjściowe to słownik Pythona zawierający `iss` (wystawcę,), `aud` (zamierzonego
odbiorcę,), `sub` (podmiot,), `client_id`, `scope`, `iat` (czas wystawienia), a także
`exp` (datę ważności). Czasy zmieniają się przy każdym uruchomieniu.

## Czego się nauczysz

JSON Web Tokens (Tokeny JWT) zawierają deklaracje: stwierdzenia, takie jak informacja o tym, kto wystawił token i
dla kogo jest przeznaczony. RS256 to algorytm podpisu wykorzystujący klucz prywatny
do podpisywania i klucz publiczny do weryfikacji. JWKS to opublikowany zestaw kluczy publicznych, którego
weryfikator może użyć do sprawdzenia podpisów.

Podpisywanie JWT demonstruje integralność, a nie logowanie OAuth ani serwer
autoryzacji. Wygenerowany klucz z przykładu służy wyłącznie do nauki; nie używaj tego laboratorium
do tworzenia tokenów dla chronionego serwera.
Podstawowy [serwer MCP](../../basic/python/README.md) zamiast tego ufa
JWKS zewnętrznego wystawcy i wymaga tokenu dostępu powiązanego z zasobem.

Uruchom [wspólne testy Pythona](../../../../tests/python/README.md) z
katalogu głównego repozytorium, aby sprawdzić laboratorium i przypadki błędów rzeczywistego weryfikatora HTTP.
To laboratorium nie implementuje logowania interaktywnego ani PKCE.

Dokumentacja: [korzystanie z PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Rozwiązywanie problemów

Jeśli Python nie może zaimportować `jwt` lub `cryptography`, aktywuj środowisko wirtualne
i uruchom ponownie `python -m pip install -r requirements.txt` w tym katalogu.

## Sprawdź swoją wiedzę

Czy podpisywanie JWT implementuje logowanie OAuth? Nie. Podpisywanie demonstruje integralność;
logowanie i autoryzacja wymagają dodatkowych mechanizmów.

## Podsumowanie

Podpis JWT chroni deklaracje przed niewykrytą modyfikacją; nie
implementuje logowania.

## Co dalej

Przejdź dalej do [podstawowego serwera MCP](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->