# Przykład autoryzacji CIMD

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Opcjonalne zaawansowane ćwiczenie. Szacowany czas:** 60–120 minut, bez uwzględnienia konfiguracji,
pobierania, konfiguracji dostawcy i udostępniania zasobów w chmurze. Najpierw ukończ
[lekcję o bezpieczeństwie](../../README.md), [lekcję o prostym uwierzytelnianiu](../../../03-GettingStarted/11-simple-auth/README.md),
i [lekcję o OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) .
To ćwiczenie wymaga zgodnego z nim zewnętrznego dostawcy autoryzacji oraz publicznego
punktu końcowego HTTPS; lokalne testy ich nie wymagają.
Zaawansowane [pojęcia](../../README.md#terms-for-the-advanced-references)
objaśniają JWT, PKCE i powiązane zagadnienia dotyczące autoryzacji.

Ten przykład w TypeScript porównuje dwa sposoby, w jakie klient OAuth może uzyskać tożsamość
przed uzyskaniem dostępu do chronionego serwera MCP:

- **Dokumenty metadanych identyfikatora klienta (CIMD)** wykorzystują stabilny adres URL HTTPS jako
  `client_id`. Jest to preferowany mechanizm dla klientów i serwerów
  autoryzacji, które nie mają wcześniej ustalonej relacji.
- **Dynamiczna rejestracja klienta (DCR)** prosi serwer autoryzacji o wygenerowanie
  nieprzejrzystego identyfikatora klienta w czasie działania. MCP `2026-07-28` zachowuje DCR wyłącznie dla zgodności wstecznej
  .

W przykładzie użyto stabilnego MCP TypeScript SDK v2 i bezstanowego modelu
MCP `2026-07-28` . Został on zaprojektowany z myślą o zewnętrznym serwerze autoryzacji OAuth 2.1/OpenID
Connect, takim jak Auth0. Serwer MCP jest serwerem zasobów: weryfikuje tokeny dostępu, ale nie uwierzytelnia użytkowników ani nie wystawia
tokenów.
Serwer

**Wersje docelowe:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
serwer TypeScript/klient/core **2.4.0**, adapter Node **2.1.2**, i adapter
Express **2.0.2**. Serwer odrzuca starszy ruch; klienci testowi przypinają
wersję zamiast włączać automatyczny powrót do starszej wersji. Postępuj zgodnie z
[wymaganiami dotyczącymi autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
i [najlepszymi praktykami bezpieczeństwa](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Cele nauki

Po ukończeniu tego przykładu będziesz umieć:

- Wyjaśnić, dlaczego CIMD jest preferowane zamiast DCR w przypadku nowych klientów MCP.
- Opublikować prawidłowy dokument CIMD dla publicznego klienta natywnego.
- Skonfigurować serwer zasobów MCP do wykrywania OAuth i weryfikacji JWT.
- Przetestować CIMD i DCR z tym samym serwerem MCP i serwerem autoryzacji.
- Wymusić zakres OAuth w narzędziu MCP.
- Określić, które obowiązki należą do klienta, serwera zasobów i
  serwera autoryzacji.

## Architektura

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

Serwer autoryzacji wybiera i weryfikuje mechanizm rejestracji.
Serwer MCP widzi jedynie wynikowe, zweryfikowane `client_id` roszczenie. Adres URL HTTPS
z ścieżką ma postać identyfikatora CIMD; nie dowodzi to, że dostawca zweryfikował dokument metadanych. Nieprzejrzysty identyfikator nie wystarcza, by potwierdzić DCR, ponieważ wcześniej zarejestrowany klient również może używać nieprzejrzystego identyfikatora; opcjonalne
ustawienie
może również używać nieprzejrzystego identyfikatora; opcjonalne
`DCR_CLIENT_ID_PREFIX` ustawienie

## Priorytet rejestracji

Klienci MCP obsługujący wszystkie mechanizmy powinni stosować następującą kolejność:

1. Użyj wcześniej zarejestrowanych informacji o kliencie, jeśli są już dostępne.
2. Użyj CIMD, jeśli serwer autoryzacji ogłasza
   `client_id_metadata_document_supported: true`.
3. Użyj DCR jako rozwiązania zastępczego tylko wtedy, gdy serwer ogłasza
   `registration_endpoint`.
4. Poproś użytkownika o wcześniej zarejestrowane informacje o kliencie, jeśli żadna z powyższych opcji nie jest
   dostępna.

## Układ projektu

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Wymagania wstępne

- Node.js **26.14.0 LTS** lub nowszy. Skrypty używają `--env-file` i `--import`.
- serwera autoryzacji OAuth 2.1/OpenID Connect obsługującego:
  - Przepływ kodu autoryzacyjnego z PKCE S256.
  - Metadanych chronionego zasobu OAuth i wskaźników zasobów.
  - Tokenów dostępu JWT i punktu końcowego JWKS.
  - CIMD oraz DCR, jeśli chcesz porównać starszy mechanizm zastępczy.
- MCP Inspector **2.18.0** lub innego wyraźnie nowoczesnego klienta MCP `2026-07-28` .
- Publicznego adresu URL HTTPS dokumentu CIMD. Do ćwiczenia nadaje się tunel deweloperski; w środowisku produkcyjnym użyj stabilnej domeny.
  w ćwiczeniu; w środowisku produkcyjnym użyj stabilnej domeny.

## Instalacja i testowanie

W katalogu głównym repozytorium przejdź do katalogu przykładu:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

W PowerShellu użyj `cd 02-Security\samples\cimd-dcr-auth` zamiast tego. Następnie uruchom:

```bash
npm ci
npm run build
npm test
```

Testy używają tymczasowych lokalnych kluczy podpisywania, wystawcy testowego loopback oraz
tej samej aplikacji HTTP i weryfikatora JWT, których używa `npm start`. Nie wymagają konta u
serwera autoryzacji. Pomyślne uruchomienie kończy się bez niezaliczonych testów.
Testy obejmują:

- Strukturę dokumentu CIMD i ograniczenia adresów URL.
- Prawidłową klasyfikację adresów URL i nieprzejrzystych identyfikatorów klientów.
- Obsługę żądań i odpowiedzi DCR.
- Odrzucanie niezabezpieczonych punktów końcowych DCR innych niż loopback.
- Weryfikację podpisu JWT, wystawcy, odbiorcy, terminu ważności, identyfikatora klienta i zakresu.
- Wykrywanie oraz oba narzędzia przez rzeczywiste HTTP, bez nagłówków uzgadniania ani sesji.
- `resultType`wskazówek dotyczących prywatnej pamięci podręcznej, wymaganych nagłówków HTTP oraz `-32022` błędów.
- Sprawdzanie/Origin, analizowanie Bearer, odrzucanie tokenów i eskalację zakresu HTTP. `403` eskalację zakresu.
- Wymianę kodu autoryzacyjnego S256 z `resource` i poświadczeniami przypisanymi do wystawcy
  przy użyciu oficjalnego klienta SDK. Fixture symuluje zgodę użytkownika; to nie jest test interaktywnej przeglądarki ani logowania u rzeczywistego dostawcy.
  przy użyciu oficjalnego klienta SDK. Fixture symuluje zgodę użytkownika; to nie jest test interaktywnej przeglądarki ani logowania u rzeczywistego dostawcy.
- Sprawdzanie RFC 9207 przed wymianą kodu, w tym obecnego `iss` bez
  ogłoszenia i brakującego `iss` w przypadku ogłoszonej obsługi.
- Nową rejestrację po wybraniu innego serwera autoryzacji.

Fixture nie pobiera publicznego adresu URL CIMD ani nie implementuje produkcyjnego
serwera autoryzacji. Publiczny hosting dokumentu HTTPS oraz zgoda dostawcy,
weryfikacja CIMD, zasady dotyczące tokenów odświeżania i konfiguracja panelu nadal wymagają
ręcznej weryfikacji.

### Integracja z Inspector

Ustaw `INSPECTOR_CLI` na bezwzględną ścieżkę do zainstalowanego lub zbudowanego ze źródeł punktu wejścia CLI Inspector
w wersji 2.18.0, a następnie uruchom:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Uruchamia to odizolowane usługi loopback, uruchamia właściwy Inspector z
`--transport http --protocol-era modern --connect-timeout 15000`, wyświetla
narzędzia, wywołuje oba narzędzia za pomocą zweryfikowanego testowego JWT i wyłącza wszystkie usługi.
Nie używa zapisanych danych stanu OAuth.

## Konfiguracja serwera autoryzacji

Dokładne nazwy opcji zależą od dostawcy. Skonfiguruj następujące możliwości:

1. Utwórz serwer API lub zasobów, którego identyfikator dokładnie odpowiada adresowi URL MCP,
   łącznie z `/mcp`, na przykład `http://127.0.0.1:3001/mcp`.
2. Używaj tokenów dostępu RS256 i dołącz `client_id` lub `azp` roszczenie.
3. Dodaj `tool:greet` uprawnienie lub zakres.
4. Włącz przepływ kodu autoryzacyjnego z PKCE S256 dla publicznych klientów natywnych.
5. Włącz dokumenty metadanych identyfikatora klienta.
6. Wyłącznie na potrzeby porównania włącz dynamiczną rejestrację klienta.
7. Upewnij się, że metadane serwera autoryzacji ogłaszają:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` gdy DCR jest włączone
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` gdy odpowiedzi
     zawierają RFC 9207 `iss`

### Przykład Auth0

W Auth0 włącz rejestrację dokumentów metadanych identyfikatora klienta, rejestrację dynamiczną aplikacji OIDC
oraz zgodność z parametrem zasobu. Utwórz API,
którego identyfikatorem jest dokładny adres URL MCP, i dodaj `tool:greet` uprawnienie.
Zezwól użytkownikowi testowemu i klientom zewnętrznym na żądanie tego uprawnienia.

Panele dostawców i dostępność funkcji zmieniają się z czasem. Przed użyciem tych ustawień poza tym ćwiczeniem sprawdź
dokumentację dostawcy.

## Konfiguracja przykładu

Utwórz `.env` na podstawie przykładu:

```powershell
Copy-Item .env.example .env
```

W powłokach zgodnych z bash:

```bash
cp .env.example .env
```

Ustaw następujące wartości:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Ważne szczegóły:

- `AUTHORIZATION_SERVER_ISSUER` musi dokładnie odpowiadać `issuer` w wykrytych
  metadanych serwera autoryzacji, łącznie z ewentualnym końcowym ukośnikiem.
- `MCP_SERVER_URL` musi odpowiadać odbiorcy tokenu dostępu.
- `CLIENT_METADATA_URL` musi używać HTTPS, zawierać ścieżkę inną niż główna i być
  publicznym adresem URL, pod którym dostępna jest trasa metadanych. Ciągi zapytania i fragmenty są odrzucane, aby trasa i
  pozostały identyczne. `client_id` pozostały identyczne.
- `OAUTH_REDIRECT_URIS` to rozdzielona przecinkami lista dozwolonych wartości. Domyślnie jest to adres zwrotny loopback MCP
  Inspector.
- `DCR_CLIENT_ID_PREFIX` jest opcjonalne i zależne od dostawcy. Pozostaw puste, jeśli
  dostawca nie ma wiarygodnego prefiksu DCR.

## Publikowanie dokumentu CIMD

Uruchom tunel przekazujący publiczny punkt początkowy HTTPS do `127.0.0.1:3001`.
Ustaw `CLIENT_METADATA_URL` na ten punkt początkowy z dodanym `/client-metadata.json`, a następnie uruchom:

```bash
npm run build
npm start
```

Sprawdź oba dokumenty wykrywania:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Punkt końcowy health zwraca `{"status":"ok"}`; punkty końcowe metadanych zwracają
JSON. Sprawdź `client_id` w metadanych klienta oraz identyfikator zasobu
w metadanych chronionego zasobu i porównaj je ze skonfigurowanymi adresami URL.

Wartość `client_id` zwracana przez publiczny adres URL metadanych HTTPS musi być bajt w bajt
identyczna z tym adresem URL. Serwer autoryzacji musi zweryfikować dokument i
jego URI przekierowania przed wydaniem tokenu.

> [!NOTE]
> W przykładzie dokument klienta i serwer zasobów MCP są hostowane w jednym procesie,
> aby uprościć ćwiczenie. W środowisku produkcyjnym klient MCP samodzielnie posiada i hostuje swój dokument CIMD, niezależnie od serwera zasobów.
> aby uprościć ćwiczenie. W środowisku produkcyjnym klient MCP samodzielnie posiada i hostuje swój dokument CIMD, niezależnie od serwera zasobów.

## Porównanie CIMD i DCR

Uruchom MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Użyj Streamable HTTP i połącz się z `http://127.0.0.1:3001/mcp`.
Użyj Inspector 2.18.0 w **nowoczesnym** trybie protokołu; nie wybieraj automatycznego
powrotu do starszej wersji. Jeśli rejestr nie opublikował wersji 2.18.0, użyj
[oficjalnego źródła wydania](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
zamiast korzystać ze starszej wersji Inspector.

### CIMD (Preferowane)

1. Wpisz publiczny `CLIENT_METADATA_URL` jako identyfikator klienta OAuth.
2. Zażądaj `tool:greet` oraz wszelkich zakresów tożsamości wymaganych przez dostawcę.
3. Zaloguj się i wyraź zgodę.
4. Wywołaj `registration-info`. Zgłasza `mechanism: "cimd"`.
5. Wywołaj `greet` z `{"name":"Ada"}`. Przy `tool:greet`, wynikiem tekstowym jest
   `Hello, Ada.` Bez tego zakresu serwer rzuca wyzwanie żądaniu.

### DCR (Mechanizm zastępczy zapewniający zgodność)

1. Wyczyść zapisany stan OAuth w Inspector.
2. Pozostaw identyfikator klienta OAuth pusty, aby Inspector mógł użyć ogłoszonego
   `registration_endpoint`.
3. Zaloguj się i wyraź zgodę.
4. Wywołaj `registration-info`.
5. Jeśli `DCR_CLIENT_ID_PREFIX` odpowiada identyfikatorom wygenerowanym przez dostawcę, narzędzie
   zgłasza `mechanism: "dcr"`; w przeciwnym razie prawidłowo zgłasza
   `opaque-client-id`.

Możesz też bezpośrednio zademonstrować żądanie rejestracji:

```bash
npm run build
npm run register:dcr
```

Pomocnicze narzędzie wyświetla zwrócony identyfikator klienta, ale nigdy nie wyświetla sekretu klienta.
Każdy zwrócony sekret traktuj jako poufny i przechowuj w odpowiednim magazynie sekretów.

## Rozwiązywanie problemów

- **Brak zmiennej środowiskowej:** Sprawdź `.env` względem `.env.example` i uruchom ponownie serwer. Nie udostępniaj tokenów ani sekretów, prosząc o pomoc.
  i uruchom ponownie serwer. Nie udostępniaj tokenów ani sekretów, prosząc o pomoc.
- **Niezgodność wystawcy lub odbiorcy:** Porównaj dokładnie skonfigurowanego wystawcę,
  łącznie z końcowym ukośnikiem, z metadanymi dostawcy. Odbiorca tokenu
  musi odpowiadać `MCP_SERVER_URL`, łącznie z `/mcp`.
- **Niewystarczający zakres:** Zażądaj `tool:greet` od dostawcy i uzyskaj
  nowy token przed wywołaniem `greet`.
- **CIMD nie jest pobierane:** Upewnij się, że publiczny adres URL metadanych HTTPS jest
  osiągalny dla dostawcy i dokładnie odpowiada zwróconemu przez niego `client_id`.
  Zakres obsługi i ustawienia zgody zależą od dostawcy.
- **Pakiet Inspector jest niedostępny:** Użyj oficjalnego wydania ze źródeł, do którego odnośnik podano
  powyżej; lokalny zestaw testów nie wymaga Inspector.

Po zakończeniu zatrzymaj serwer za pomocą Ctrl+C i wyłącz tunel deweloperski.

## Narzędzia

| Narzędzie | Wymagany zakres | Cel |
| --- | --- | --- |
| `registration-info` | Zweryfikowany klient | Zgłoś typ identyfikatora klienta |
| `greet` | `tool:greet` | Zademonstruj autoryzację dla poszczególnych narzędzi |

## Uwagi dotyczące bezpieczeństwa

- Weryfikuj podpisy JWT za pomocą punktu końcowego JWKS serwera autoryzacji.
- Wymagaj dokładnej zgodności wystawcy i odbiorcy.
- Wymagaj roszczeń dotyczących wygaśnięcia i identyfikatora klienta.
- Nigdy nie akceptuj tokenu wystawionego dla innego zasobu.
- Nigdy nie przekazuj tokenu MCP do dalszego API.
- Powiąż poświadczenia DCR z wystawcą, który je utworzył.
- Kluczuj tokeny i rejestracje według wystawcy; rejestruj ponownie po zmianie
  serwerów autoryzacji. Przed wymianą kodu porównaj każdą obecną wartość
  `iss` dokładnie z wystawcą zapisanym przed przekierowaniem, nawet jeśli nie została
  ogłoszona. Odrzuć brakujące `iss` gdy metadane ogłaszają obsługę.
- Weryfikuj URI przekierowania CIMD przez dokładne dopasowanie.
- Stosuj zabezpieczenia SSRF, gdy serwer autoryzacji pobiera adresy URL CIMD.
- Egzekwuj zasady dotyczące rozwiązywanych adresów i przekierowań dla OAuth/pobrań CIMD, ograniczając
  rozmiar odpowiedzi/limity czasu i ograniczony wychodzący ruch sieciowy. To lokalne laboratorium sprawdza
  skonfigurowane schematy punktów końcowych i tożsamość wystawcy, a nie ogólną politykę
  SSRF dla dowolnych publicznych metadanych.
- Używaj HTTPS dla punktów końcowych autoryzacji i metadanych poza interfejsem loopback
  w środowisku programistycznym.
- Nie wyciągaj wniosków o DCR na podstawie nieprzejrzystego identyfikatora klienta, chyba że dostawca udokumentował
  niezawodną konwencję identyfikatorów.

## Bieżące zachowanie protokołu

Każde żądanie zawiera zarezerwowaną wersję protokołu, informacje o kliencie i możliwości
w `_meta`. HTTP wymaga ponadto `MCP-Protocol-Version`, `Mcp-Method`,
i `Mcp-Name` dla `tools/call`. SDK dostarcza i weryfikuje te pola.
Używaj `server/discover`, a nie `initialize`; GET i DELETE zwracają `405`.
Serwer weryfikuje `Host` oraz obecny `Origin`, weryfikuje każdy JWT i
wysyła wyzwanie `greet` przy użyciu `403 insufficient_scope` przed wywołaniem, gdy jest to potrzebne.
`registration-info` nadal działa ze zweryfikowanym tokenem, któremu brakuje `tool:greet`.

SDK emituje `resultType: "complete"` i domyślnie ustawia odkrywanie z możliwością buforowania/listy
wyników na `ttlMs: 0`, `cacheScope: "private"`. Ten przykład udostępnia wyłącznie narzędzia
: nie zaimplementowano zasobów, promptów, subskrypcji ani interakcji MRTR.
Wskazówki dotyczące MRTR, jawnych uchwytów stanu, izolacji systemu plików i rejestrowania dla każdego żądania
znajdziesz na [liście kontrolnej modułu](../../README.md#secure-the-current-request-model).

### Uwagi dotyczące starszych rozwiązań

[Roots, Sampling, Logging i DCR są przestarzałe, ale nie zostały usunięte](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Opcjonalny pomocnik DCR porównuje mechanizmy rejestracji; nie włącza
obsługi starszego protokołu MCP. W przypadku nowych klientów preferuj CIMD lub wstępną rejestrację.

## Źródła

- [Specyfikacja autoryzacji MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Rejestracja klienta MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Najlepsze praktyki bezpieczeństwa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Przewodnik autoryzacji MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Dynamiczna rejestracja klienta OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Projekt dokumentu metadanych identyfikatora klienta OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Podziękowania

Podejście dydaktyczne polegające na zestawieniu obu rozwiązań zostało zainspirowane przez
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Ten
przykład jest oryginalną implementacją niezależną od dostawcy, zbudowaną przy użyciu oficjalnego
MCP TypeScript SDK v2 na potrzeby tego programu nauczania.

## Czego się nauczysz

Serwer lokalny weryfikuje tokeny przy każdym żądaniu i wymaga `tool:greet`
dla `greet`. CIMD i DCR to sposoby identyfikowania lub rejestrowania klienta; żaden z nich
nie zastępuje weryfikacji tokenu ani autoryzacji przez serwer zasobów.

## Kontynuuj naukę

**Poprzednia:** [Lekcja o bezpieczeństwie](../../README.md) i
[Lekcja OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Następna:** [Bezpieczeństwo Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->