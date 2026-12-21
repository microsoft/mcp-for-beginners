# Powitanie MCP chronione przez OAuth

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
oraz MCP Java SDK 2.2.0. Wersję Spring Boot znajdziesz w [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Etap 3 · Poziom średniozaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji,
pobierania i aprowizacji w chmurze. Najpierw ukończ [Moduł 02: zabezpieczenia](../../02-Security/README.md)
oraz [proste uwierzytelnianie](../../03-GettingStarted/11-simple-auth/README.md).

OAuth umożliwia klientowi uzyskanie tokenu dostępu do chronionego zasobu. W tym przykładzie
zasobem jest punkt końcowy MCP, a odbiorca tokenu identyfikuje ten
punkt końcowy. W przykładzie użyto grantu client credentials dla programu działającego
we własnym imieniu; przykład nie pokazuje logowania użytkownika.
Token dostępu jest tokenem sieciowym JSON (JWT): podpisanym zbiorem oświadczeń obejmujących
wystawcę, zamierzonego odbiorcę i uprawnienia. Zakres określa uprawnienie
żądane przez klienta.

Serwer **wystawca** to serwer autoryzacji, który wystawia token. Token typu
**token okaziciela** jest przedstawiany przez klienta w celu uzyskania dostępu do przeznaczonego dla niego zasobu,
dlatego należy zachować go w tajemnicy. Metadane chronionego zasobu informują klienta, który
zasób jest chroniony i gdzie znaleźć jego serwer autoryzacji.

> [!WARNING]
> To lokalny przykład edukacyjny komunikacji między maszynami, a nie produkcyjny dostawca tożsamości
> . Klienci i tokeny są przechowywani w pamięci, a klucze podpisywania zmieniają się
> przy uruchomieniu. Nigdy nie wdrażaj wspólnego sekretu klienta ani sekretu przechowywanego w systemie kontroli wersji.

## Czego się nauczysz

- Wystawiać token dostępu za pomocą grantu OAuth client credentials.
- Odkrywać metadane chronionego zasobu zgodnie z RFC 9728.
- Żądać tokenu dla zasobu MCP, używając parametru `resource` resource.
- Weryfikować wystawcę, odbiorcę i zakres tokenu JWT `mcp.access` w żądaniach MCP.
- Wywoływać rzeczywiste narzędzie MCP przy użyciu oficjalnego SDK i uwierzytelniania za pomocą tokenu okaziciela.

Narzędzie `hello` MCP jest dostępne pod adresem `/mcp`. Nie ma sesji ani uzgadniania przy uruchamianiu.
SDK dostarcza metadane i nagłówki HTTP dla każdego żądania.

## Konfiguracja

Otwórz PowerShell w `05-AdvancedTopics\mcp-oauth2-demo`. Ustaw
`OAUTH_CLIENT_SECRET` na unikatową lokalną wartość, nie umieszczając jej w plikach źródłowych
ani w historii powłoki. Wprowadź wartość po wyświetleniu monitu:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` wyświetla ustawienia;
Spring Boot nie wczytuje automatycznie `.env` plików.

```powershell
mvn clean verify
```

Testy dostarczają tymczasowy lokalny sekret, uruchamiają serwer na losowym lokalnym porcie, uzyskują
token i używają oficjalnego SDK do odnalezienia i wywołania narzędzia greeting.
Nie używa się poświadczeń Azure ani zewnętrznego dostawcy autoryzacji.
Kompilacja powinna zakończyć się komunikatem `BUILD SUCCESS`. Jeśli Maven lub Java nie zostaną znalezione,
zainstaluj wymienione wyżej wersje i ponownie otwórz terminal; jeśli kompilacja się nie powiedzie,
przeczytaj pierwszy błąd Maven zamiast przechodzić do polecenia uruchamiającego serwer.

## Uruchamianie lokalne

W tym katalogu, po ustawieniu `OAUTH_CLIENT_SECRET` :

```powershell
mvn spring-boot:run
```

Usługa nasłuchuje na `127.0.0.1:8081`. Transport MCP dopuszcza wyłącznie nagłówki Host i Origin z adresów loopback
. Brak tokenu okaziciela powoduje odpowiedź 401 z wyzwaniem
`WWW-Authenticate` zawierającym odnośnik do metadanych chronionego zasobu:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

W drugim terminalu PowerShell ustaw tę samą lokalną `OAUTH_CLIENT_SECRET`,
wartość, a następnie zażądaj tokenu bez zapisywania go do pliku:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Serwer autoryzacji odrzuca brakujące lub niezgodne wskaźniki zasobu.
Serwer zasobów akceptuje wyłącznie tokeny JWT podpisane kluczem tego dema, z
skonfigurowanym wystawcą, zasobem MCP jako odbiorcą i wymaganym zakresem.

`OAuthMcpProtocolTest.java` pokazuje dołączanie tokenu do każdego żądania oficjalnego
SDK:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Wywołaj `client.discover()`, `client.tools().list()`, a następnie
`client.tool("hello").arguments(Map.of()).call()`. Powitanie to
`Hello from MCP OAuth2 Demo!`; wynik narzędzia zawiera `resultType: "complete"`.
. Zasoby i prompty są puste.

Używając tego samego przechowywanego w pamięci `$token`sprawdź powitanie za pomocą Inspector:
Ten opcjonalny krok wymaga Node.js **26.14.0** oraz dostępu do sieci, aby pobrać
wskazany pakiet Inspector.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Jawnie określ wersję protokołu i nie umieszczaj tokenu w plikach ani w systemie kontroli
wersji. `--stored-auth-only` zapobiega nieoczekiwanemu interaktywnemu logowaniu; to
polecenie przekazuje token okaziciela bezpośrednio, zamiast używać OAuth w przeglądarce.
Oczekuj `Hello from MCP OAuth2 Demo!` w ukończonym wyniku wywołania narzędzia. Jeśli otrzymasz
401, sprawdź, czy serwer działa, oba terminale używają tego samego sekretu,
a token został zażądany dla `http://127.0.0.1:8081/mcp`. Po zakończeniu zatrzymaj serwer
za pomocą Ctrl+C.

## Sprawdź swoją wiedzę

Dlaczego token dostępu przeznaczony dla innego API nie wystarczy? Serwer
porównuje odbiorcę tokenu z własnym zasobem MCP. Lokalny przykład
weryfikuje tę granicę; nie tworzy produkcyjnej usługi tożsamości.

## Kontener

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Kontener korzysta z Java 25. Opublikowany port hosta pozostaje dostępny wyłącznie przez loopback.
Uruchamianie w kontenerze jest niezależne od testów Maven. Uruchom je w terminalu,
w którym `OAUTH_CLIENT_SECRET` nadal jest ustawione, i zatrzymaj je za pomocą Ctrl+C.

Po ćwiczeniu lokalnym lub opcjonalnym ćwiczeniu z kontenerem wyczyść zmienne i
ustawienie środowiska w każdym terminalu PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Środowisko produkcyjne i logowanie interaktywne

W przypadku klientów interaktywnych użyj zewnętrznego serwera autoryzacji OAuth 2.1 z
grantem authorization code plus PKCE, weryfikacją wystawcy, trwałymi kluczami, krótkotrwałymi
tokenami powiązanymi z zasobem i zarządzanymi poświadczeniami. Grant
poświadczeń klienta w tym przykładzie nie implementuje logowania przez przeglądarkę, PKCE, CIMD ani DCR.
Dynamic Client Registration (DCR) rejestruje klienta na serwerze
autoryzacji. To demo nie przekazuje tokenów dostawcy modelu do serwera MCP.
PKCE wiąże kod autoryzacyjny z klientem, który o niego wystąpił; metoda S256
wyznacza wyzwanie przy użyciu funkcji skrótu SHA-256. CIMD
(Client ID Metadata Documents) opisuje klienta za pomocą opublikowanych metadanych.
Lekcja [dotycząca Entra](../mcp-security-entra/README.md) dokładniej wyjaśnia interaktywny
przepływ.

W przypadku zmiany lokalnego adresu skonfiguruj `DEMO_OAUTH_ISSUER` i
`DEMO_OAUTH_RESOURCE` zgodnie z żądaniem tokenu i metadanymi, a także
sprawdź listy dozwolonych HTTP. Nie udostępniaj tego działającego w tym samym procesie serwera autoryzacji
jako usługi produkcyjnej. Przepływy z użyciem Entra ID na żywo, zewnętrznego dostawcy, wdrożenia Azure
i kontenera nadal wymagają osobnej walidacji zależnej od poświadczeń.

Zobacz [aktualne wymagania dotyczące autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Co dalej

**Poprzednia:** [proste uwierzytelnianie](../../03-GettingStarted/11-simple-auth/README.md) ·
**Następna:** [Microsoft Entra ID i autoryzacja MCP](../mcp-security-entra/README.md).
Projekt [wdrożenia Azure](./apimoauth.md) to opcjonalny zaawansowany powrót do tematu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->