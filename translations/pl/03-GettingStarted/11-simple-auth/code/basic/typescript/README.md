# Lokalne uwierzytelnianie za pomocą tokenu bearer

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom lokalny serwer chroniony poświadczeniem typu bearer.

## Czego się nauczysz

Wyślij token testowy w żądaniu i sprawdź, jak odrzucany jest nieprawidłowy token.

## Wymagania wstępne

Użyj Node.js 26.14.0 LTS. To lokalne poświadczenie testowe, a nie serwer
autoryzacji OAuth ani projekt uwierzytelniania przeznaczony do produkcji. Wdrożenia zdalne
wymagają HTTPS i przepływu autoryzacji określonego w specyfikacji.
Najpierw zapoznaj się z [lekcją o uwierzytelnianiu](../../../README.md) .

## Konfiguracja i uruchomienie

W tym katalogu zainstaluj zależności i zbuduj przykład:

```sh
npm ci
npm run build
```

W PowerShell wygeneruj losowy token testowy i uruchom serwer:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Skopiuj wyświetlony token w bezpieczne miejsce; nie zatwierdzaj go w repozytorium ani nie udostępniaj danych z terminala.
W drugim oknie terminala PowerShell w tym katalogu ustaw
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` i uruchom
`npm run client`.
Przypięty klient wykrywa serwer i wywołuje `get-current-time`.
Wynik zawiera listę tego narzędzia i bieżący czas UTC; czas będzie się zmieniał.
Serwer nasłuchuje wyłącznie na `127.0.0.1:8000`, sprawdza nagłówki Host i Origin oraz weryfikuje
poświadczenie typu bearer przy każdym żądaniu. Nie tworzy sesji MCP.

Zmień wartość zmiennej środowiskowej klienta, aby sprawdzić `401 Unauthorized`. Brakujące
poświadczenia oraz poświadczenia bez `Bearer` przedrostka również są odrzucane.

## Pojęcia

Poświadczenie typu bearer zapewnia dostęp każdemu, kto się nim posłuży. Zachowaj je w tajemnicy.
Ten przykład porównuje lokalny token; nie wydaje ani nie weryfikuje tokenów OAuth.

## Rozwiązywanie problemów

Jeśli klient nie może się połączyć, sprawdź, czy serwer nadal działa, czy oba
terminale używają tego samego tokenu i czy port 8000 nie jest zajęty przez inny proces.

## Sprawdź swoją wiedzę

Czy token testowy to produkcyjna implementacja OAuth? Nie. Ten przykład
używa lokalnego poświadczenia typu bearer i nie implementuje serwera autoryzacji.

## Podsumowanie

Klient wysyła lokalny token testowy w każdym żądaniu do serwera.

## Co dalej

Przejdź do [rozwiązania dotyczącego uwierzytelniania](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->