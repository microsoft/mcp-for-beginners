# Lokalna autoryzacja JWT

Ta lekcja jest oparta na [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom lokalny serwer, który sprawdza podpisany token szkoleniowy i jego zakres.

## Czego się nauczysz

Wygenerujesz token, wywołasz chronione narzędzie i sprawdzisz, jak odrzucany jest nieprawidłowy zakres.

## Wymagania wstępne

Użyj Node.js 26.14.0 LTS. To lokalne ćwiczenie z HS256 uczy walidacji tokenów i
sprawdzania zakresów, a nie produkcyjnego OAuth. Nie udostępniaj serwera publicznie ani nie używaj ponownie jego
tokenów szkoleniowych.
Najpierw zapoznaj się z [lekcją uwierzytelniania](../../README.md) .

## Konfiguracja i uruchomienie

W tym katalogu zainstaluj zależności i zbuduj projekt:

```sh
npm ci
npm run build
```

Wygeneruj klucz do podpisywania w PowerShell, a następnie token o krótkim czasie ważności:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generator zapisuje token w ignorowanym `.env.token` pliku, nie
wypisując go ani nie zmieniając `.env`. Wygenerowanie kolejnego tokenu zastępuje `.env.token`.
Nie udostępniaj tokenu ani nie zatwierdzaj pliku. Ogranicz dostęp do pliku za pomocą
uprawnień systemu operacyjnego. Token wygasa po godzinie.
W systemach POSIX generator przed zapisem ustawia uprawnienia wyłącznie dla właściciela,
również przy zastępowaniu istniejącego pliku. W systemie Windows samodzielnie skonfiguruj listę ACL pliku;
bity trybu POSIX nie zapewniają ochrony za pomocą list ACL systemu Windows.
W drugim terminalu, w tym katalogu, uruchom `npm run client`. Klient odczytuje
ten token, a serwer `2026-07-28`;
weryfikuje HS256, czas wygaśnięcia, wystawcę, odbiorcę, użytkownika i `User.Read` zakres
przy każdym żądaniu. Ustaw ten sam `JWT_SECRET` podczas ponownego uruchamiania serwera.

Serwer nasłuchuje na `127.0.0.1:8000/mcp`, odrzuca niezaufane nagłówki Host/i wartości Origin,
a także nie utrzymuje transportów sesji. `process-files` otrzymuje swoją listę plików
jawnie, zamiast utrwalać ukryty stan poszczególnych sesji. Klient
zgłasza `Files processed: 3`: przykład zlicza podane nazwy; nie
odczytuje tych plików. W `src/server.ts`zmień wymagany zakres z `User.Read`
na `User.Write`, przebuduj i uruchom ponownie serwer, aby zaobserwować `403`. Po zakończeniu przywróć pierwotny
zakres i ponownie zbuduj projekt.

## Pojęcia

JSON Web Token (JWT) zawiera oświadczenia, takie jak wystawca i odbiorca.
HS256 podpisuje token za pomocą współdzielonego klucza tajnego; zakres określa uprawnienie.
To lokalne ćwiczenie nie jest serwerem autoryzacyjnym OAuth.

## Rozwiązywanie problemów

Jeśli klient lub skrypt sprawdzający token zgłasza `Run npm run generate first`,
uruchom `npm run generate` z tego katalogu, aby utworzyć `.env.token`, a następnie spróbuj ponownie.

Jeśli klient otrzyma `401`, wygeneruj nowy token z tym samym `JWT_SECRET`
którego używa uruchomiony serwer. Jeśli połączenie jest odrzucane, sprawdź, czy serwer
jest uruchomiony.

## Uruchamianie testów regresyjnych

Uruchom `npm test` z tego katalogu, aby sprawdzić regresje związane z generowaniem tokenów i plikami tokenów.
Wspólny zestaw testów walidacyjnych JavaScript również uruchamia te testy.
Test uprawnień POSIX jest pomijany w systemie Windows i nie weryfikuje list ACL systemu Windows.

## Sprawdź swoją wiedzę

Czy sam prawidłowy podpis wystarczy, aby uzyskać dostęp? Nie. Ten serwer sprawdza również
oświadczenia tokenu i wymagany zakres.

## Podsumowanie

Serwer sprawdza podpis tokenu, jego oświadczenia i wymagany zakres.

## Co dalej

Przejdź dalej do [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->