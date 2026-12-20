# Laboratorium uwierzytelniania Enterprise: rozwiązanie w TypeScript

> Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten port uruchamia podstawowy kontrakt laboratorium w jednym procesie, używając tych samych lokalnych wystawców,
odbiorców i identyfikatorów klientów co [rozwiązanie w Pythonie](../python/README.md). Nie
wymaga MCP SDK, ponieważ obejmuje wydawanie tokenów i ich weryfikację, a nie transport MCP. Przy każdym uruchomieniu generowane są klucze podpisujące, więc repozytorium nie zawiera żadnych
kluczy
.

## Wymagania wstępne

- Node.js 26.14.0
- Brak zasobów w chmurze, kont i dostępu do sieci

## Uruchomienie

W tym folderze uruchom:

```powershell
npm ci
npm run build
npm test
```

Oczekuj `tests 13`, `pass 13`i `fail 0`. Aby wyświetlić podsumowanie każdego scenariusza bez tokenów, uruchom
Aby wyświetlić podsumowanie bez tokenów, uruchom `npm start`.

## Co potwierdzają testy

Każdy test kończy się audytem w `src/audit.ts`, który weryfikuje każdy token
wydany lub zaakceptowany i zgłasza wyjątek, jeśli którykolwiek przepływ rozszerzył dostęp. Przepływ, który musi się
zatrzymać, nie zwraca też tokenu ani wyniku narzędzia.

| Kryterium | Test |
| --- | --- |
| Trzy różne grupy odbiorców w wymianie ID-JAG, a serwer MCP odrzuca token ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Token client credentials nie ma podmiotu użytkownika i nie może wywołać narzędzia delegowanego przez użytkownika | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Token z nieprawidłową grupą odbiorców zostaje odrzucony, a token kontrolny z prawidłową grupą odbiorców — zaakceptowany | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Przejście na delegowanie użytkownika, gdy EMA nie jest reklamowane | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Prawidłowa odmowa, gdy wymagane jest EMA lub nie ma opcji awaryjnej | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Niezgodność `iss` RFC 9207 zatrzymuje klienta przed wysłaniem jakiegokolwiek żądania tokenu | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Odrzucenie tokenu odświeżania powoduje ponowną autoryzację z tymi samymi zakresami | `handles a declined refresh token by re-authorizing with the same scopes` |
| Brak `offline_access` żądania, gdy AS go nie wymienia | `doesn't ask for offline_access when the AS doesn't list it` |
| Odświeżenie nigdy nie dodaje zakresów | `never lets a refresh add scopes` |
| Adresy URL metadanych zawierające ścieżkę, w kolejności SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Dane uwierzytelniające są przypisane do wystawcy | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegowanie użytkownika z PKCE, `resource`, i uwierzytelnianie step-up | `user delegation steps up to notes:write and acts for Alice` |

Jeśli usuniesz `iss` porównanie z `checkAuthorizationResponse` w
`src/client.ts`, dwa testy RFC 9207 zakończą się niepowodzeniem.

## Czego ten port nie powtarza

Laboratorium w Pythonie obejmuje również poniższe zagadnienia, których ten port nie uwzględnia:

- dostawców uwierzytelniania MCP Python SDK w odniesieniu do zestawów danych testowych
- rejestrację CIMD i DCR po przeniesieniu serwera oraz DCR `application_type`
- tabele naruszeń deklaracji ID-JAG i politykę grup IdP
- test wysyłający niezgodne `Mcp-Method` lub `Mcp-Name` nagłówki. Serwer
  zasobów je sprawdza, ale żaden test w tym porcie nie wysyła niezgodnych wartości.
- kontrole zgodności transkrypcji i pliku README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->