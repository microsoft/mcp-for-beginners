# Autoryzacja Microsoft Entra ID i MCP

Ta lekcja jest oparta na [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Lokalne ćwiczenia w Pythonie korzystają z wersji Python **3.13.17**, `mcp` **2.3.0**, i
`azure-identity` **1.27.0**. Chroniony
[przykład w Javie](../mcp-oauth2-demo/README.md) korzysta z Java **25.0.5.1+2**,
Spring AI **2.1.0**, i MCP Java SDK **2.2.0**.

**Etap 3 · Poziom średnio zaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji,
pobierania i udostępniania zasobów w chmurze. Najpierw ukończ [Moduł 02: bezpieczeństwo](../../02-Security/README.md),
[podstawowe uwierzytelnianie](../../03-GettingStarted/11-simple-auth/README.md),
oraz [lokalną lekcję OAuth](../mcp-oauth2-demo/README.md).

Microsoft Entra ID to dostawca tożsamości. Wystawia tokeny, które może zweryfikować osobno
skonfigurowany serwer MCP; samo zarejestrowanie aplikacji nie
zabezpiecza punktu końcowego.

W poniższym przepływie używane są następujące pojęcia:

| Termin | Znaczenie |
| --- | --- |
| Wystawca | Serwer autoryzacji, który wystawił token |
| Odbiorca | Zasób, dla którego przeznaczony jest token |
| Zakres lub rola | Uprawnienie wymagane lub przyznane do wykonania operacji |
| JWT | JSON Web Token zawierający podpisane deklaracje, takie jak wystawca i odbiorca |
| OIDC | OpenID Connect — warstwa tożsamości oparta na OAuth |
| SSRF | Fałszowanie żądań po stronie serwera, polegające na nakłonieniu serwera do pobrania danych z niezamierzonego miejsca |
| PKCE | Proof Key for Code Exchange — mechanizm wiążący kod autoryzacyjny z klientem, który o niego wystąpił |
| CIMD | Client ID Metadata Documents — sposób publikowania informacji rejestracyjnych klienta |
| DCR | Dynamic Client Registration — mechanizm rejestracji wycofany z użycia w aktualnej specyfikacji MCP |

## Cele nauki

- Rozróżniaj publicznych i poufnych klientów OAuth od serwerów MCP.
- Planuj rejestracje w Entra dla zdalnego zasobu MCP.
- Weryfikuj odbiorcę, wystawcę, zakresy i role aplikacji przy każdej operacji.
- Oddzielaj autoryzację MCP od poświadczeń Foundry używanych w dalszym etapie.
- Testuj lokalne granice autoryzacji przed wdrożeniem wymagającym poświadczeń.

## Role i przepływ

Serwer MCP jest chronionym zasobem. Klient MCP uzyskuje token dostępu
do tego zasobu. Entra ID jest zewnętrznym dostawcą tożsamości i
autoryzacji; model nie jest żadnym z tych komponentów.

Aplikacja komputerowa lub przeglądarkowa jest zwykle **klientem publicznym**, niezależnie od tego, czy jej
serwer MCP jest lokalny, czy zdalny. Nie może ona bezpiecznie przechowywać sekretu klienta.
Demon z chronionymi poświadczeniami jest **klientem poufnym**. Sama lokalizacja serwera
nie określa typu klienta.

W przypadku interaktywnego klienta HTTP:

1. Odczytaj wyzwanie 401 serwera i metadane chronionego zasobu z RFC 9728.
2. Wykryj wybrany serwer autoryzacji za pomocą zweryfikowanych metadanych OAuth/OIDC.
3. Użyj wstępnie zarejestrowanego klienta lub CIMD, jeśli dostawca je obsługuje.
4. Zażądaj kodu autoryzacyjnego z PKCE S256, ochroną stanu i wskaźnikiem
   RFC 8707 `resource` dla tego zasobu MCP.
5. Przed wymianą kodu porównaj ewentualnego wystawcę w odpowiedzi autoryzacyjnej
   `iss` dokładnie z zapisanym wystawcą. Jeśli metadane deklarują obsługę wystawcy, odrzuć brak
   wystawcy `iss` również.
6. W żądaniu tokenu uwzględnij ten sam wskaźnik zasobu.
7. Wysyłaj token dostępu powiązany z odbiorcą w każdym żądaniu HTTP MCP.

Nie normalizuj wystawcy w odpowiedzi autoryzacyjnej przed porównaniem.
Zapisuj poświadczenia powiązane z wydającym je serwerem autoryzacji, a nie tylko z
nazwą wyświetlaną serwera. DCR jest wycofane z użycia; jeśli utrzymujesz je ze względu na zgodność,
użyj właściwego `application_type` mechanizmu rejestracji powiązanego z wystawcą.

Rejestracje aplikacji Entra i obsługiwane parametry tokenów zależą od
dzierżawy i wybranego przepływu. Sprawdź integrację w oparciu o aktualne
wskazówki Entra i MCP; nie twierdź, że protokół jest zgodny, tylko dlatego, że działa
ogólny token okaziciela OAuth.

## Świadomie skonfiguruj zdalny zasób

Zarejestruj aplikację zasobu i udostępnij ściśle ograniczone delegowane
uprawnienia i/lub role aplikacji. Zarejestruj klienta osobno jako
odpowiedni typ publiczny/lub poufny oraz podaj dokładne identyfikatory URI przekierowania. Używaj
zaufanego wystawcy przypisanego do dzierżawy, chyba że jawnie zaimplementowano i
przetestowano zasady zaufania do wielu dzierżaw.

Serwer zasobów musi weryfikować podpis JWT za pomocą zaufanych kluczy wystawcy,
wystawcę, oczekiwanego odbiorcę, deklaracje czasowe oraz zakresy lub role
wymagane przez każde narzędzie. Akceptowanie dowolnego tokenu z rozpoznanej dzierżawy nie
wystarczy. Bezpiecznie buforuj klucze i obsługuj ich rotację; nie wyłączaj weryfikacji podpisu
ani ważności tokenu w razie niepowodzenia pobierania metadanych.

Publikuj prawidłowe metadane chronionego zasobu i użyteczne wyzwanie za pośrednictwem
aplikacji MCP lub bramy. Sama rejestracja aplikacji Entra
nie publikuje metadanych RFC 9728 dla punktu końcowego MCP.

## Zabezpieczenia transportu i aplikacji

Udostępniaj zdalne punkty końcowe przez HTTPS. W przypadku lokalnego HTTP powiąż usługę z `127.0.0.1` i
sprawdzaj nagłówki Host i Origin względem jawnych list dozwolonych, aby ograniczyć ryzyko
przypisywania DNS do innego adresu. Pobieranie metadanych OAuth/CIMD traktuj jako granicę podatną na SSRF, uwzględniając kontrole
przekierowań i ponownego rozwiązywania DNS.

Nie przekazuj do MCP przychodzącego tokenu Foundry ani Graph ani nie przekazuj dalej
bez zmian tokenu MCP do zasobu podrzędnego. Uzyskaj osobne, autoryzowane poświadczenie
dla zasobu podrzędnego. Jeśli działasz jako serwer proxy OAuth, wymagaj zgody użytkownika dla każdego klienta
przed przepływem do systemu nadrzędnego; istniejący plik cookie ze zgodą dla systemu nadrzędnego nie wystarczy.

MCP nie przechowuje stanu: metadane klienta nie stanowią tożsamości. Gdy aplikacja przechowuje
stan między żądaniami, powiąż dostęp ze zweryfikowanym wywołującym i ponownie sprawdzaj
autoryzację przy każdym użyciu. Lista kontrolna bezpieczeństwa z etapu 5 [lista kontrolna bezpieczeństwa](../mcp-security/README.md)
szczegółowiej omawia uchwyty i żądania obejmujące wiele rund.

## Przećwicz granicę autoryzacji

Skorzystaj z [powitania MCP chronionego OAuth](../mcp-oauth2-demo/README.md) aby poznać metadane,
tokeny powiązane z zasobem, wystawcę//wymuszanie odbiorcy i nowoczesne wywołania narzędzi.
Wbudowany w proces serwer autoryzacji to lokalne środowisko testowe komunikacji między maszynami,
**a nie Entra ID**, i nie obsługuje PKCE w przeglądarce ani CIMD.

Mostek [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
używa `DefaultAzureCredential` do osobnego połączenia z chmurą, a także
oficjalnego, nowoczesnego klienta MCP dla lokalnego podprocesu. Jego testy symulują Foundry
i sprawdzają granice zatwierdzania oraz czyszczenia bez użycia poświadczeń.

Lokalne ćwiczenie nie obejmuje logowania na żywo do Entra, zgody dzierżawy, zewnętrznego
wykrywania serwera autoryzacji ani wdrożenia na platformie Azure. Wymagają one
skonfigurowanej dzierżawy i zasobów. Wykonaj te testy, zanim określisz
wdrożenie jako zabezpieczone przez Entra ID.

## Ćwiczenie

Opisz zamierzonego wystawcę, identyfikator URI zasobu MCP/odbiorcę, delegowane zakresy lub
role aplikacji, identyfikator URI przekierowania i typ klienta. Przetestuj nieprawidłowego wystawcę, nieprawidłowego
odbiorcę, wygasły token, brak zakresu, zmienione metadane i odmowę zgody.
Nigdy nie wklejaj prawdziwych tokenów do kodu źródłowego, notesów, danych testowych ani treści zgłoszeń.

Aby przeprowadzić lokalną kontrolę, wróć do `mvn clean verify` polecenia
Przeprowadź testy tak, aby kończyły się `BUILD SUCCESS` i demonstrowały autoryzację
powiązaną z zasobem bez dzierżawy Entra. Jeśli lokalna kontrola się nie powiedzie, przed kontynuowaniem
sprawdź błąd Maven i wskazówki dotyczące rozwiązywania problemów z lekcji OAuth.

## Sprawdź swoją wiedzę

Czy prawidłowy token z Twojej dzierżawy automatycznie upoważnia do korzystania z każdego narzędzia MCP?
Nie. Serwer musi również zweryfikować zamierzonego odbiorcę i sprawdzić zakresy
lub role wymagane dla każdej operacji. Lokalne ćwiczenie nie weryfikuje
wdrożenia Entra na żywo.

## Materiały referencyjne

- [Autoryzacja MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Najlepsze praktyki w zakresie bezpieczeństwa MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Platforma tożsamości Microsoft](https://learn.microsoft.com/entra/identity-platform/)
- [Uwierzytelnianie Entra w Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Co dalej

**Poprzednio:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Następnie:** [testowanie implementacji MCP](../../03-GettingStarted/08-testing/README.md),
a potem wdrażanie.
Wróć do [integracji agenta Foundry](../mcp-foundry-agent-integration/README.md)
na etapie 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->