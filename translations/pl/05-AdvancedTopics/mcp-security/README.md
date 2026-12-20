# Zabezpiecz zaawansowaną aplikację MCP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Przykłady w Pythonie używają **3.13.17** i `mcp` **2.3.0**. Chroniony przykład w Javie
używa Javy **25.0.5.1+2**, Spring AI **2.1.0**, oraz MCP Java SDK **2.2.0**.
Zobacz [przypięte wersje dla Pythona](../../../../05-AdvancedTopics/requirements.txt) oraz
[próbkę OAuth](../mcp-oauth2-demo/README.md) aby zapoznać się z pełną konfiguracją.

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, nie licząc konfiguracji, pobierania
i aprowizacji chmury. Najpierw ukończ [zabezpieczenia w module 02](../../02-Security/README.md),
[prostego uwierzytelniania](../../03-GettingStarted/11-simple-auth/README.md),
oraz [OAuth](../mcp-oauth2-demo/README.md) i
[Entra ID](../mcp-security-entra/README.md) lekcje z etapu 3.

Decyzja autoryzacyjna określa, czy uwierzytelniony wywołujący może wykonać
operację. Zgoda odnotowuje pozwolenie udzielone przez osobę; nie zastępuje
kontroli autoryzacji po stronie serwera. Atak typu server-side request forgery (SSRF) występuje
gdy atakujący powoduje, że serwer pobiera niezamierzony zasób sieciowy.
Atak typu cross-site request forgery (CSRF) nakłania przeglądarkę do wysłania niepożądanego
żądania z użyciem istniejących poświadczeń użytkownika.
Żądanie z wieloma rundami komunikacji (MRTR) pozwala serwerowi poprosić o dane wejściowe, zanim klient
ponowi operację z odpowiedzią.

## Cele nauczania

- Rozróżniaj uwierzytelnianie, autoryzację, zgodę i bezpieczeństwo modelu.
- Stosuj aktualne wymagania dotyczące wykrywania OAuth i tokenów powiązanych z zasobem.
- Zapobiegaj zachowaniom typu confused deputy, przekazywaniu tokenów, SSRF i niewłaściwemu używaniu uchwytów.
- Ograniczaj wykonywanie narzędzi i traktuj pobrane instrukcje jako niezaufane dane.
- Planuj monitorowanie operacyjne i kontrolę łańcucha dostaw bez wyolbrzymiania zakresu zabezpieczeń.

## Określ granice zaufania

Host MCP zawiera komponenty klienta komunikujące się z serwerami. Model może
zaproponować wywołanie narzędzia, ale host i serwer nadal odpowiadają za zasady.
Opisy narzędzi, prompty i adnotacje wyników nie stanowią autoryzacji.
Uwierzytelnij wywołującego, sprawdź uprawnienia do operacji, zweryfikuj jej
argumenty, uzyskaj wymaganą zgodę i dopiero wtedy ją wykonaj.

W przypadku stdio host uruchamia lokalny proces i przekazuje poświadczenia przez
zmienne środowiskowe lub mechanizm przechowywania sekretów. Przepływy OAuth HTTP nie są mechanizmem uwierzytelniania
dla stdio. Lokalny proces nadal wymaga izolacji systemu plików,
zasady najmniejszych uprawnień i sprawdzonej konfiguracji uruchamiania.

## Lista kontrolna autoryzacji HTTP

Korzystaj z normatywnej
[specyfikacji autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
oraz
[najlepszych praktyk bezpieczeństwa](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Granica | Wymagane zachowanie implementacji |
| --- | --- |
| Wykrywanie zasobu | Metadane RFC 9728 i publiczne wyzwanie 401 |
| Wykrywanie wystawcy | Weryfikuj metadane wystawcy RFC 8414/OpenID Connect |
| Przepływ w przeglądarce | PKCE S256, state i dokładnie zarejestrowane URI przekierowania |
| Docelowy zasób tokenu | RFC 8707 `resource` dla kanonicznego zasobu MCP |
| Odpowiedź autoryzacyjna | Powiąż z oczekiwanym wystawcą; weryfikuj obecną `iss` |
| zadeklarowaną `iss` obsługę | Odrzuć brakującą `iss` gdy obsługa jest zadeklarowana |
| Weryfikacja tokenu | Podpis, wystawca, odbiorca, wygaśnięcie, zakresy lub role |
| Przechowywanie poświadczeń | Izoluj poświadczenia według wystawcy serwera autoryzacji |
| Rejestracja klienta | CIMD lub wstępna rejestracja; DCR jest przestarzałe |

W przypadku klientów interaktywnych używaj przepływu kodu autoryzacyjnego z PKCE S256. Wysyłaj
RFC 8707 `resource` zarówno w żądaniach autoryzacyjnych, jak i tokenowych. Zapisz
oczekiwanego wystawcę w transakcji PKCE i porównaj każdą obecną odpowiedź
`iss` przez dokładne porównanie ciągów znaków przed wymianą kodu. Jeśli metadane określają
`authorization_response_iss_parameter_supported: true`, odrzuć również brakujący
`iss` element. Weryfikuj token i uprawnienia właściwe dla operacji przy każdym
żądaniu do zasobu, a nie tylko podczas wykrywania.

Preferuj dokumenty metadanych identyfikatora klienta (CIMD) tam, gdzie są obsługiwane, albo
wstępną rejestrację. Nie używaj ponownie poświadczeń klienta po zmianie wystawcy.

CIMD nie sprawia, że dowolne metadane HTTPS są bezpieczne. Ogranicz rozmiar i czas pobierania,
weryfikuj przekierowania, rozwiązuj adresy docelowe i ponownie je weryfikuj, a także blokuj
adresy prywatne, pętli zwrotnej, łącza lokalnego i metadanych chmurowych, chyba że zezwala na nie wyraźnie
odrębna lokalna polityka programistyczna. Stosuj te same zabezpieczenia SSRF
do metadanych zasobów, metadanych wystawcy oraz pobierania adresów URL inicjowanego przez narzędzia.

Klienci publiczni nie mogą bezpiecznie przechowywać sekretu klienta. Klienci poufni muszą chronić
swoje poświadczenia, najlepiej za pomocą zarządzanej tożsamości lub bezpiecznego
magazynu poświadczeń. Nie traktuj zdolności modelu do powtarzania sekretu jako uwierzytelniania.

## Nie przekazuj tokenów

Serwer MCP musi odrzucać tokeny niewystawione dla odbiorcy będącego jego własnym zasobem.
Nie akceptuj tokenu przeznaczonego dla Microsoft Graph lub Foundry i nie przekazuj go
bez zmian. Uzyskaj osobne poświadczenie dla systemu podrzędnego przez jawnie
autoryzowaną wymianę, przepływ delegowany lub tożsamość obciążenia. Egzekwuj zarówno
autoryzację operacji MCP, jak i autoryzację podrzędnego interfejsu API.

Działając jako serwer proxy OAuth, uzyskaj **zgodę każdego klienta przed** rozpoczęciem
przepływu nadrzędnego. Powiąż zgodę z użytkownikiem, identyfikatorem klienta, zakresami i dokładnym
URI przekierowania. Istniejący plik cookie zgody dostawcy nadrzędnego nie autoryzuje
nowo zarejestrowanego klienta MCP. Stosuj ochronę CSRF, jednorazowy state, bezpieczne
pliki cookie i zabezpieczenia przed osadzaniem w ramkach dla zgody w przeglądarce.

## Bezstanowość nie oznacza braku wymagań dotyczących uprawnień

W aktualnym rdzeniu protokołu nie ma sesji ani uzgadniania inicjalizacji.
Każde żądanie zawiera wersję i możliwości w `_meta`; routing HTTP używa
`Mcp-Method` oraz `Mcp-Name` tam, gdzie są wymagane. Te pola to niezaufane metadane,
a nie tożsamość. Nigdy nie autoryzuj na podstawie nazwy klienta, identyfikatora połączenia ani zapamiętanej
sesji.

Przykład [kontekstu](../../../../05-AdvancedTopics/samples/advanced_server.py) pokazuje jawne
uchwyty wystawiane przez serwer, z terminem ważności, możliwością unieważnienia i kontrolą właściciela. Powiązanie z użytkownikiem systemu operacyjnego
dotyczy wyłącznie lokalnego stdio. Serwer zdalny musi powiązać uchwyty z
zweryfikowanym podmiotem i ponownie autoryzować każde użycie w oparciu o współdzielony magazyn. Trudność odgadnięcia
sama w sobie nie jest autoryzacją.

MRTR `requestState` po zwróceniu przez klienta znajduje się pod kontrolą atakującego.
Chroń stan wpływający na logikę biznesową, wiążąc go z integralnością, podmiotem, operacją,
parametrami i terminem ważności. W przypadku działań jednorazowych dodaj wymuszanie jednokrotnego użycia po stronie serwera.
Nie traktuj pozyskiwania danych przez formularz jako zamiennika
uwierzytelniania ani zatwierdzenia skutków ubocznych.

## Zabezpieczenia transportu lokalnego

Lokalny serwer testowy HTTP [serwer testowy HTTP](../../../../05-AdvancedTopics/samples/http_server.py) nasłuchuje na `127.0.0.1`
i umożliwia jawne listy dozwolonych nagłówków Host i Origin. Udostępnia wyłącznie operacje arytmetyczne
i **nie jest** zabezpieczonym punktem końcowym produkcyjnym. Kontrole adresu pętli zwrotnej i Origin
ograniczają ryzyko DNS rebinding; nie zastępują uwierzytelniania.

Użyj [przykładu OAuth](../mcp-oauth2-demo/README.md) do chronionego lokalnego przepływu
maszyna–maszyna. Testy sprawdzają rzeczywiste wystawianie tokenów, odrzucanie nieprawidłowych
zasobów, weryfikację wystawcy i odbiorcy oraz wywołania narzędzi z użyciem oficjalnego SDK.
To nie jest produkcyjny serwer autoryzacji ani implementacja logowania w przeglądarce.

## Bezpieczeństwo modeli i narzędzi

Traktuj fragmenty wyników wyszukiwania, dokumenty, wyniki narzędzi i argumenty agentów jako
niezaufane dane. Oddzielaj instrukcje, zachowuj pochodzenie, stosuj listy dozwolonych
narzędzi i miejsc docelowych oraz wymagaj jawnej zgody na działania wrażliwe.
Ograniczaj rozmiar danych wejściowych i wyjściowych, współbieżność, czas wykonywania i koszt dostawcy.
Używaj izolacji/procesów lub kontenerów dla obciążeń wykonywalnych; nie udostępniaj
nieograniczonej powłoki ani narzędzia zapisu plików jako przykładu dla początkujących.

Microsoft Prompt Shields i Azure AI Content Safety mogą dostarczać dodatkowe sygnały
wykrywania; nie stanowią gwarancji ochrony przed prompt injection ani
granicy autoryzacji. Przed ich włączeniem przetestuj fałszywe alarmy, przeoczenia, awarie i wymagania
dotyczące przechowywania danych. Nie deklaruje się tutaj integracji na żywo z Content Safety.
Nie twierdzimy, że taka integracja jest dostępna.

## Monitorowanie i łańcuch dostaw

Zapisuj logi stdio w stderr i używaj OpenTelemetry lub zatwierdzonego potoku telemetrycznego
dla wdrożeń. Redaguj tokeny, klucze API w ciągach zapytań, treści osobiste
i nieprzetworzone wyjątki dostawców. Rejestruj nazwy operacji, bezpieczne kody
stanu, czasy trwania, identyfikatory korelacji i decyzje dotyczące zasad. Ogranicz
dostęp do telemetrii i świadomie ustal okres jej przechowywania.

Przypinaj wersje zależności, sprawdzaj wydania upstream, uruchamiaj natywne skanowanie zależności
i zachowuj przetestowane pliki blokad, jeśli używa ich dany ekosystem. Pomyślny test jednostkowy
nie potwierdza zakresu skanowania zależności. Zgłoszone
problemy bezpieczeństwa sprawdzaj za pośrednictwem prywatnego procesu bezpieczeństwa repozytorium.

## Testy i dowody

W katalogu `05-AdvancedTopics`, uruchom:

```powershell
python -m pytest tests -q
```

Sprawdź ukierunkowane testy dotyczące nieprawidłowego właściciela,/wygasłych uchwytów, nieprawidłowych Host i
Origin, błędów wersji protokołu, awarii dostawcy oraz jawnej zgody Foundry
Zgodnie z dokumentacją uruchom osobne testy przykładu Java z jego katalogu.
To kontrole zachowania, a nie test penetracyjny ani poświadczenie bezpieczeństwa.
Te kontrole nie obejmują połączeń na żywo z Entra, zewnętrznym OAuth, wdrożeniem Azure ani
usługami bezpieczeństwa; wymagają one skonfigurowanych zasobów i poświadczeń.

## Sprawdź i podsumuj

Czy token OAuth przeznaczony dla innego interfejsu API wystarczy, by wywołać ten zasób MCP? Nie.
Weryfikuj docelowego odbiorcę tokenu i uprawnienia do każdej operacji.
Metadane wykrywania i uchwyt dostarczony przez klienta nie potwierdzają tożsamości.

## Co dalej

**Poprzednia:** [skalowalność](../mcp-scaling/README.md) ·
**Następna:** [wyszukiwanie w sieci](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->