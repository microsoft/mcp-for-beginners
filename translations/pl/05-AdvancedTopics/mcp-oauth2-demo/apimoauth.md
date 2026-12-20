# Zaplanuj wdrożenie MCP chronione OAuth w Azure

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps hostuje kontener; Azure API Management (APIM) jest
bramą przed jego punktem końcowym MCP.

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji, pobierania
i aprowizacji chmury. Najpierw ukończ [zabezpieczenia w module 02](../../02-Security/README.md),
oraz [lokalną lekcję OAuth](README.md), a także [moduł 09](../../09-CaseStudy/README.md).
APIM to brama, która może uwierzytelniać żądania i kierować je, zanim dotrą do
zaplecza; nie zastępuje kontroli autoryzacji zaplecza.
Udostępnianie zasobów między źródłami (CORS) określa, które źródła przeglądarki mogą odczytywać
odpowiedzi; nie zastępuje autoryzacji.
OpenID Connect (OIDC) to warstwa tożsamości oparta na OAuth.

> [!IMPORTANT]
> Ten dodatek to lista kontrolna projektu wdrożenia, a nie przetestowana instrukcja wdrażania na Azure.
> Niezmienione lokalne demo nie jest
> gotowe do publicznego udostępnienia. W lokalnych testach nie sprawdzano aplikacji Container App, polityki APIM ani zewnętrznego dostawcy tożsamości
> ani poświadczeń chmurowych.

## Czego się nauczysz

- Określić publiczny zasób MCP i wystawcę serwera autoryzacji.
- Opisać kontrole wymagane w bramie i na zapleczu.
- Zaplanować testy akceptacyjne przed uznaniem wdrożenia za gotowe do produkcji.

## Wersje docelowe i testowane źródła

| Komponent | Cel |
|---|---|
| Specyfikacja MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Zobacz [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js dla Inspector | 26.14.0 |

Zacznij od [lokalnej konfiguracji i instrukcji Inspector](README.md). Rzeczywista
implementacja, a nie drugi przykład konfiguracji, jest punktem odniesienia:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) rejestruje
  narzędzie greeting i listy dozwolonych wartości Host dla loopback/i źródeł Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  rozdziela filtry serwera autoryzacji i serwera zasobów, publikuje
  metadane chronionego zasobu oraz weryfikuje wystawcę, odbiorcę zasobu i zakres.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definiuje
  lokalnego wystawcę, zasób i port.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  sprawdza lokalne wydawanie tokenów, metadane, uwierzytelnione wywołania MCP i
  przypadki odrzucenia transportu.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  sprawdza konfigurację klienta i odrzuca nieprawidłowych wystawców i odbiorców JWT.

Te testy nie dowodzą, że brama zachowuje się tak samo.
To ćwiczenie nie zawiera gotowej do wdrożenia polityki APIM.

## Wybierz publiczny zasób i wystawcę

Serwer **autoryzacji** identyfikuje serwer, który podpisuje tokeny.
Odbiorca **zasobu** identyfikuje interfejs API, do którego token daje dostęp. Identyfikator klienta
identyfikuje wywołującą aplikację; nie jest odbiorcą zasobu MCP.

Na przykład poniższe wartości to symbole zastępcze projektu, a nie wdrożone punkty końcowe:

| Ustawienie | Przykład | Wymagana zgodność |
|---|---|---|
| Publiczny zasób MCP | `https://mcp.example.com/mcp` | Parametr `resource` zasobu klienta, odbiorca JWT, kontrola odbiorcy APIM i kontrola odbiorcy zaplecza |
| Wystawca serwera autoryzacji | `https://login.example.com/tenant` | Metadane dostawcy, wystawca JWT, zaufanie APIM i zaufanie zaplecza |
| Wymagane uprawnienie | `mcp.access` | Uprawnienia tokenu i reguły autoryzacji zarówno bramy,/jak i zaplecza |
| Metadane chronionego zasobu | Publiczny adres URL HTTPS reklamowany przez wyzwanie MCP | Pole `resource` to publiczny zasób MCP; `authorization_servers` wskazuje zaufanego wystawcę |

Użyj identyfikatora URI publicznego zasobu MCP jako odbiorcy, nawet jeśli APIM łączy się z
inną prywatną nazwą hosta zaplecza. Zachowaj spójność tych wartości zamiast
osłabiać weryfikację przez akceptowanie identyfikatora klienta lub tokenu niepowiązanego API.

Przykład używa lokalnego przepływu poświadczeń klienta, rejestru klientów w pamięci
i kluczy podpisywania generowanych podczas uruchamiania. Zmiana `DEMO_OAUTH_ISSUER` lub
`DEMO_OAUTH_RESOURCE` zmienia adresy demo; nie integruje zewnętrznego dostawcy tożsamości,
nie utrwala kluczy ani nie konfiguruje zaufania produkcyjnego.

Przed wdrożeniem zaimplementuj i zweryfikuj integrację z dedykowanym serwerem autoryzacji,
z trwałą rotacją kluczy i zarządzaniem poświadczeniami.
Klienci interaktywni wymagają przepływu kodu autoryzacji OAuth 2.1 z
PKCE, weryfikacji wystawcy odpowiedzi autoryzacyjnej oraz aktualnych wymagań
rejestracji klienta, z preferowaniem CIMD zamiast przestarzałego DCR. Lokalna
demonstracja komunikacji maszyna-maszyna nie implementuje tych przepływów interaktywnych. Postępuj zgodnie z
[aktualnymi wymaganiami autoryzacji MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Przygotuj granicę aplikacji Container App

Dla tego niestandardowego serwera Java użyj samodzielnej aplikacji kontenerowej. Hostowanie kontenera
nie dodaje ani nie aktualizuje automatycznie autoryzacji MCP.

1. Zbuduj i zweryfikuj projekt lokalnie, korzystając z [README](README.md), a następnie
   zbuduj [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) w środowisku z Dockerem. Uruchamianie kontenera
   nie jest objęte lokalnymi testami Maven.
2. Zaplanuj docelowy port ingress równy **8081**, wartości użytej w tym przykładzie. Jego domyślny
   `SERVER_ADDRESS=127.0.0.1` nie jest dostępny przez przekierowanie portów kontenera.
   Nasłuchiwanie wewnątrz kontenera na `SERVER_ADDRESS=0.0.0.0` jest konieczne dla
   ingress, ale nie oznacza, że aplikacja jest gotowa do publicznego użycia.
3. Zachowaj walidator nagłówków SDK. Zastąp lokalne listy dozwolonych
   przeanalizowanymi, jawnymi wartościami Host zaplecza i/bramy oraz zatwierdzonymi źródłami Origin
   dla wybranej topologii. Nie usuwaj walidacji ani nie używaj nieograniczonych
   symboli wieloznacznych, aby umożliwić routing. Ufaj przekazywanym nagłówkom tylko od
   kontrolowanej przez siebie bramy.
4. Preferuj prywatne zaplecze dostępne dla APIM albo ogranicz ingress zaplecza do
   planowanej sieci bramy. Nie udostępniaj aplikacji Container App publicznie
   wyłącznie po to, by uprościć konfigurację bramy.
5. Wymagaj HTTPS na granicy publicznej i weryfikuj certyfikaty TLS zaplecza.
   Przechowuj poświadczenia w zarządzanych wpisach tajnych lub Key Vault, a nie w warstwach obrazu,
   poleceniach ani plikach źródłowych.
6. Rozwiąż kwestie trwałości kluczy i integracji z dostawcą przed dodaniem replik.
   Klucze podpisywania w niezmienionym demo, generowane oddzielnie dla każdego procesu, nie stanowią współdzielonej usługi tożsamości
   i zmieniają się po ponownym uruchomieniu.

Informacje o obsługiwanych opcjach hostingu i ingress znajdziesz w
[MCP w Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
oraz [ingress Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Skonfiguruj granicę APIM

Użyj APIM do ochrony istniejącego punktu końcowego MCP HTTP i kierowania do niego. Nie zakładaj,
że włączenie zarządzanej funkcji MCP aktualizuje protokół zaplecza.

**Weryfikuj na obu granicach.** Skonfiguruj odpowiednią
politykę weryfikacji tokenu, która przed przekazaniem żądań narzędzi sprawdza zaufany podpis, wystawcę, wygaśnięcie, publicznego odbiorcę MCP
i wymagane uprawnienie. Dopasuj format faktycznego oświadczenia zakresu lub uprawnienia aplikacji u dostawcy. Zachowaj włączoną weryfikację JWT i
uprawnień po stronie zaplecza, nawet jeśli APIM weryfikuje to samo żądanie.
Polityka

APIM `validate-jwt` może korzystać z dokumentu wykrywania OpenID Connect dostawcy, aby zlokalizować klucze podpisywania.
Użyj metadanych i konfiguracji rotacji kluczy obsługiwanych przez faktycznego dostawcę.
To demo nie włącza wykrywania OIDC:
nie zakładaj, że `/.well-known/openid-configuration` istnieje, i nie myl
wykrywania serwera autoryzacji z metadanymi chronionego zasobu MCP.

**Zapewnij dostępność wykrywania.** Udostępniaj metadane chronionego zasobu bez
wymagania tokenu dostępu, który klienci próbują uzyskać. Zachowaj wyzwanie 401
`WWW-Authenticate` i jego `resource_metadata` adres URL. Wyzwanie
i metadane muszą zawierać dostępne publiczne adresy URL HTTPS, a nie adresy loopback ani
prywatne adresy kontenera. Jeśli APIM odrzuci żądanie, zanim dotrze ono do
zaplecza, własna odpowiedź 401 APIM musi zawierać odpowiednie wyzwanie metadanych.
Wykrywanie serwera autoryzacji i punkty końcowe tokenów trzymaj poza wymaganiem tokenu dostępu dla trasy
narzędzi MCP; punkt końcowy tokenu nadal wymaga uwierzytelnienia klienta
przewidzianego przez dostawcę.

Połączone lokalne demo tworzy wyzwanie metadanych z lokalnego wystawcy,
ponieważ obie role współdzielą jedno źródło. Oddzielenie serwera autoryzacji
od zasobu MCP wymaga dostosowania tej logiki i przetestowania jej przez
bramę; sama zmiana właściwości adresu nie wystarczy.

**Zachowaj protokół.** Przekazuj żądania POST `/mcp`, treść JSON wraz z
wartością dla każdego żądania `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`oraz
wymagane nagłówki negocjacji treści. Zachowaj błędy JSON-RPC i przesyłanie strumieniowe
odpowiedzi POST bez zastępowania ich stroną logowania HTML, buforowania postępu aż do
zakończenia ani stosowania nieodpowiedniego limitu czasu. Nie dodawaj uzgadniania przy uruchamianiu,
nagłówka sesji ani transportu GET z możliwością wznawiania. Nie współdziel buforowanych wyników
MCP uwierzytelnionych użytkowników.

**Nie przekazuj niezwiązanych tokenów.** Ten sam token okaziciela powiązany z zasobem MCP
może przejść przez APIM do własnego zaplecza MCP, gdzie zostanie ponownie zweryfikowany.
To przekazywanie tokenu przez bramę dla jednego zasobu logicznego, a nie zgoda na akceptowanie
tokenu wystawionego dla innego API ani przekazywanie go do usługi podrzędnej. Uzyskuj
osobne, prawidłowo ukierunkowane poświadczenia autoryzowane dla wywołań podrzędnych.
Nigdy nie wyłączaj weryfikacji zaplecza ani nie zastępuj kontroli odbiorcy, aby token został
zaakceptowany.

Zobacz [zabezpieczanie dostępu MCP w APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
oraz [dokumentację zasad validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Lista kontrolna akceptacji wdrożenia

Wykonaj te kontrole względem publicznej bramy i zapisz rzeczywiste polecenia
oraz wyniki, zanim opiszesz wdrożenie jako działające:

- Brak tokenu zwraca 401 z dostępnym wyzwaniem metadanych chronionego zasobu;
  metadane wskazują publiczny zasób i zaufanego wystawcę.
- Nieprawidłowy wystawca, odbiorca lub uprawnienia, wygasłe tokeny i nieprawidłowe podpisy
  są odrzucane zarówno przez APIM, jak i zaplecze. Żadna alternatywna trasa nie omija kontroli.
- Autoryzowany klient używający aktualnego protokołu wykrywa serwer, wyświetla listę i wywołuje
  `hello`oraz otrzymuje oczekiwane powitanie przez APIM.
- Surowe odpowiedzi zachowują `resultType`; nieobsługiwane wersje są odrzucane;
  zabezpieczenia Origin/i Host oraz zachowanie ograniczające metody do POST pozostają skuteczne.
- Przesyłanie strumieniowe, jeśli jest używane, zachowuje postęp i zakończenie. Buforowanie bramy,
  CORS, zasady obsługi błędów i limity czasu nie zmieniają kontraktu MCP.
- Testy ponownego uruchomienia, rotacji klucza podpisywania i replik zachowują zamierzone
  zachowanie autoryzacji, nie ujawniając tokenów w dziennikach.

Lokalne wyniki Java i Inspector dotyczą wyłącznie lokalnego przykładu; nie
potwierdzają działania wdrożenia Azure. Zweryfikuj zasoby Azure, routing, zasady,
zaufanie do dostawcy i koszty wdrożenia dla własnej skonfigurowanej instalacji.

## Sprawdź i przejdź dalej

Jeśli brama weryfikuje token, czy zaplecze może pominąć własne kontrole odbiorcy i
uprawnień? Nie. Stosuj i weryfikuj autoryzację na obu granicach.
Ten dodatek jest ćwiczeniem projektowym, a nie instrukcją wdrożenia. Wróć do
[indeksu zaawansowanych tematów](../README.md) , aby wybrać inny temat Etapu 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->