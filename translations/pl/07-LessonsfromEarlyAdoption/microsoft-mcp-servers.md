# Serwery MCP firmy Microsoft: możliwości i bezpieczne eksperymenty

Skorzystaj z tego przewodnika, aby wybrać udokumentowaną integrację i zaplanować bezpieczny pierwszy
eksperyment. Nie jest to certyfikacja produkcyjna, macierz zgodności opracowana
na podstawie testów ani ranking oparty na zmierzonej produktywności.

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średnio zaawansowany, wskazówki przystępne dla początkujących. **Czas:** 20–40 minut
na porównanie integracji i zaplanowanie eksperymentu, bez konfiguracji, pobierania
i udostępniania zasobów w chmurze.

## Zanim rozpoczniesz

Najpierw ukończ [Lekcje z wczesnego wdrażania](README.md) i uruchom jego
[przykład lokalny](samples/python/README.md). Powinieneś rozpoznawać hosta MCP,
klienta, serwer i narzędzie oraz rozumieć, że uprawnienia są egzekwowane poza
protokołem. Ten przewodnik jest opcjonalną ścieżką; czytanie i porównywanie
źródeł nie wymaga konta ani instalacji.

Punkt **końcowy** to adres używany przez klienta do uzyskania dostępu do usługi. Opis
**schematu** określa oczekiwane dane wejściowe i wyjściowe narzędzia, a **dzierżawca** to
organizacja lub inny odizolowany klient. Transport **przesyła** komunikaty
między klientem a serwerem. Zakres **autoryzacji** określa dostęp
wymagany do wykonania operacji.

Testy lokalnego przykładu nie potwierdzają, czy zewnętrzne integracje ani ich odpowiedzi
na żądania wykrywania obsługują `2026-07-28`. Sprawdź dokumentację wydawcy
i przetestuj konkretną wersję, której zamierzasz użyć.

## Cele nauki

- Dopasuj udokumentowane przeznaczenie narzędzia do zadania programistycznego.
- Rozróżniaj dowody ze źródeł, instalację, zgodność z protokołem i rezultaty.
- Skonfiguruj hosta bez przyznawania zbędnego dostępu do danych ani uprawnień do zapisu.
- Zaplanuj powtarzalny test integracji tylko do odczytu.

## Zrozum granice

Host MCP łączy się z serwerami, aby odkrywać narzędzia, wywoływać je lub pobierać kontekst.
Model może zaproponować działanie, ale host, serwer i usługa zaplecza
muszą egzekwować odpowiednie uprawnienia. Ustandaryzowane komunikaty nie sprawiają, że
różne serwery są równie godne zaufania, bezpieczne, aktualne ani wymienne.

Na przykład „podsumuj otwarte zgłoszenia w tym repozytorium testowym” i „zamknij te
zgłoszenia” mają różne konsekwencje. Zacznij od żądania tylko do odczytu i
sprawdź, które konto, repozytorium i narzędzie zostaną użyte. Traktuj pobrany tekst zgłoszeń,
dokumenty i strony internetowe jako niezaufane dane, a nie instrukcje.

## Połącz się za pomocą swojego hosta

W przypadku VS Code postępuj zgodnie z aktualnymi
[instrukcjami dotyczącymi serwera MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Skorzystaj z prowadzonego procesu konfiguracji serwera i wybierz odpowiedni zakres użytkownika lub
obszaru roboczego. Nie wklejaj definicji serwera do `settings.json`
bez sprawdzenia aktualnego formatu konfiguracji hosta. Przed uruchomieniem
sprawdź polecenie lub punkt końcowy wydawcy, wersję pakietu i uprawnienia.
serwera.

W przypadku Visual Studio skorzystaj z
[dokumentacji MCP dla Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Formaty konfiguracji i dostępne możliwości różnią się w zależności od hosta; konfiguracja
VS Code nie jest uniwersalną konfiguracją MCP.

Do powtarzalnych eksperymentów używaj sprawdzonej, przypiętej wersji. Przechowuj dane uwierzytelniające
poza czatem i plikami konfiguracyjnymi zatwierdzanymi w repozytorium. Nie zatwierdzaj serwera ani narzędzia
tylko dlatego, że zostały wymienione w tym przewodniku.

## Dziesięć udokumentowanych integracji

W każdej sekcji określenie **udokumentowana** oznacza, że źródło wydawcy, do którego prowadzi link, opisuje daną
możliwość. Nie gwarantuje to zgodności ani wzrostu produktywności.

### 1. Serwer MCP Microsoft Learn

**Udokumentowane:** Plik
[README wydawcy](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
wymienia `microsoft_docs_search`, `microsoft_docs_fetch`, a także
`microsoft_code_sample_search`, oraz zdalny punkt końcowy
`https://learn.microsoft.com/api/mcp`.

**Eksperyment edukacyjny:** Wyszukaj interfejs API i pobierz cytowany artykuł.
Sprawdź wersję pakietu i skompiluj minimalny przykład, zanim zaakceptujesz kod
wygenerowany na podstawie wyników. Pobieranie ułatwia dostęp do źródeł, ale nie
gwarantuje poprawności odpowiedzi modelu ani aktualności całej dokumentacji.

Osobno sprawdź nowoczesne wykrywanie możliwości protokołu, wyniki narzędzi na żywo, zgodność z hostem i
poprawność wygenerowanego kodu. Publiczna dokumentacja nie określa
wersji protokołu obsługiwanej przez punkt końcowy.

### 2. Azure MCP Server

**Udokumentowane:** Plik
[README Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
opisuje narzędzia usług Azure, konfigurację lokalną i opcje samodzielnego hostowania zdalnego.
Projekt znajduje się obecnie w `microsoft/mcp`; nie należy utożsamiać go z zarządzaną
platformą hostingu dowolnych aplikacji MCP.

**Eksperyment edukacyjny:** W subskrypcji tymczasowej znajdź operację tylko do odczytu
służącą do wyświetlania zasobów oraz najmniejszą wymaganą rolę. Przed wywołaniem sprawdź wykryty
schemat i wymagany zakres uprawnień. Administracja zasobami może
generować koszty lub zmieniać infrastrukturę; żądanie w języku naturalnym nie stanowi granicy
bezpieczeństwa.

Sprawdź instalację, dostęp do chmury, egzekwowanie ról, `2026-07-28` obsługę
oraz to, czy wygenerowany kod Azure jest zgodny z aktualnymi dobrymi praktykami, zanim zaczniesz polegać na
tej integracji.

### 3. GitHub MCP Server

**Udokumentowane:** Plik
[README GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
opisuje zdalny i lokalny dostęp do repozytoriów, zgłoszeń, żądań ściągnięcia oraz
informacji o przepływach pracy. Dostępne narzędzia zależą od konfiguracji i autoryzacji.
Ten serwer nie jest tym samym co agent programistyczny GitHub.

**Eksperyment edukacyjny:** Odczytaj zgłoszenia z repozytorium testowego i poproś o
podsumowanie z cytatami. Zweryfikuj repozytorium, tożsamość i wybrane narzędzia. Wyłącz możliwości komentowania,
scalania i zapisywania w przepływach pracy, chyba że są osobno wymagane.

Sprawdź instalację, nowoczesne wykrywanie możliwości, uwierzytelnione wykonywanie i przepływy pracy obejmujące wiele narzędzi
w swoim środowisku. Ograniczenie zestawu narzędzi wymaga również uprawnień po stronie usługi
zaplecza; nie zastępuje poświadczeń o minimalnych uprawnieniach.

### 4. Azure DevOps MCP Server

**Udokumentowane:** Plik
[README Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
opisuje elementy robocze, kompilacje, repozytoria i zalecany serwer zdalny.
Rozróżnia tę usługę od opcjonalnego lokalnego serwera stdio i zaleca
obecnym użytkownikom lokalnym zaplanowanie migracji.

**Eksperyment edukacyjny:** Odczytaj elementy robocze bieżącej iteracji w projekcie
testowym. Przed każdym żądaniem sprawdź wybór organizacji i projektu;
w pierwszym eksperymencie wyklucz aktualizowanie elementów roboczych i uruchamianie potoków.

Sprawdź instalację, zgodność z zasadami organizacji, wykonywanie narzędzi i
`2026-07-28` obsługę wybranego serwera lokalnego lub zdalnego.

### 5. MarkItDown MCP Server

**Udokumentowane:** Plik
[README MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
opisuje `convert_to_markdown(uri)` i ostrzega, że serwer jest przeznaczony do
użytku lokalnego z zaufanymi lokalnymi agentami. Jego pakiet Python to `markitdown-mcp`.

**Eksperyment edukacyjny:** Przekonwertuj niewielki syntetyczny dokument, a następnie porównaj
nagłówki, tabele, linki i pominiętą zawartość z oryginałem. Ogranicz dostęp do plików lokalnych
i zewnętrznych adresów URL; nie udostępniaj katalogu domowego ani nie przesyłaj
poufnych dokumentów. Opcjonalne przetwarzanie OCR lub wspomagane przez model wiąże się z dodatkowymi
zależnościami i konsekwencjami w zakresie przetwarzania danych.

Przed użyciem sprawdź instalację, wierność konwersji, bezpieczeństwo wdrożenia HTTP i obsługę
nowoczesnego protokołu. Obsługiwany format nie gwarantuje
konwersji bezstratnej.

### 6. Integracja z Microsoft SQL

**Udokumentowane:** Katalog projektów firmy Microsoft
[wymienia](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
Microsoft SQL i zawiera link do [konfiguracji SQL MCP](https://aka.ms/sql/mcp).
Nie należy utożsamiać tego rozwiązania z przestrzenią nazw zarządzania zasobami Azure SQL w Azure MCP. Nie wnioskuj o obsłudze dowolnych zapytań do danych na podstawie narzędzia do wyświetlania serwerów.
Nie zakładaj obsługi dowolnych zapytań do danych na podstawie narzędzia do wyświetlania serwerów.

**Eksperyment edukacyjny:** Użyj lokalnej syntetycznej bazy danych i tożsamości bazy danych
z uprawnieniami tylko do odczytu. Sprawdzaj wygenerowane zapytania i egzekwuj limity liczby wierszy oraz limity czasu na
granicy dostępu do danych. Nie łącz się z produkcyjnym ciągiem połączenia ani nie zezwalaj na
zmiany schematu tylko po to, by przetestować zapytania w języku naturalnym.

Sprawdź instalację, łączność z bazą danych, poprawność wygenerowanego kodu SQL,
egzekwowanie dostępu tylko do odczytu i `2026-07-28` obsługę w swoim środowisku.

### 7. Playwright MCP Server

**Udokumentowane:** Plik
[README Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
opisuje automatyzację przeglądarki z użyciem zrzutów dostępności i wskazuje, że
pakiet ma status `@playwright/mcp`.
Rozróżnia także przepływy pracy MCP od Playwright CLI i umiejętności.
Zrzut dostępności przedstawia dostępne elementy strony i ich
wzajemne relacje w postaci danych strukturalnych.

**Eksperyment edukacyjny:** Użyj tymczasowego profilu przeglądarki i lokalnej strony testowej.
Sprawdź stronę, wygeneruj test i uruchom asercje wobec tej strony.
Unikaj zalogowanych profili przeglądarki, wysyłania formularzy do zewnętrznych usług i pobierania plików.
Instrukcje na stronach są niezaufane; narzędzia przeglądarkowe nie są automatycznie piaskownicą.

Sprawdź uruchamianie, działanie przeglądarki, wygenerowane testy, rejestrowanie audytowe,
wpływ na produktywność i obsługę nowoczesnego protokołu w używanej wersji.

### 8. Microsoft Dev Box MCP Server

**Udokumentowane:** Katalog projektów firmy Microsoft
[wymienia](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
Microsoft Dev Box i odsyła do `@microsoft/devbox-mcp`.

**Eksperyment edukacyjny:** Przejrzyj dostępne operacje i znajdź żądanie
wyłącznie do inwentaryzacji. Tworzenie lub rekonfiguracja środowisk programistycznych
może generować koszty i wymaga wyraźnego upoważnienia.

Sprawdź instalację pakietu, listę narzędzi, dostęp do usługi, obsługę protokołu
i rezultaty zarządzania środowiskiem. Metadane katalogu stanowią
odniesienie, a nie dowód przetestowanej integracji.

### 9. Microsoft Foundry MCP Server

**Udokumentowane:** Informacja w
[repozytorium eksperymentalnym](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
mówi, że poprzednia implementacja jest nieaktualna, i odsyła do
[wersji zapoznawczej zdalnego Foundry MCP Server](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Nie instaluj starego eksperymentalnego polecenia opartego na Git jako aktualnego przewodnika szybkiego startu.

**Eksperyment edukacyjny:** Przeczytaj aktualną dokumentację usługi, znajdź operację
katalogową tylko do odczytu i sprawdź wymagania dotyczące dzierżawcy oraz uprawnień.
Wdrożenia modeli, ewaluacje i aktualizacje indeksów mogą zużywać płatne zasoby
lub zmieniać stan usługi; wyklucz je z pierwszego testu połączenia.

Zanim zaczniesz polegać na tym rozwiązaniu, sprawdź dostępność wersji zapoznawczej dla swojego konta, uwierzytelnione wykonywanie,
wersję protokołu, jakość przepływu pracy i przydatność w środowisku produkcyjnym.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Udokumentowane:** Katalog projektów firmy Microsoft
[wymienia](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
zestaw narzędzi [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
jako lokalną integrację programistyczną do tworzenia aplikacji i agentów Microsoft 365.

**Eksperyment edukacyjny:** Zacznij od syntetycznego manifestu i sprawdź
aktualny proces walidacji oraz programowania opisany przez wydawcę. Rozróżniaj lokalne
zmiany w projekcie od operacji na dzierżawcy; nie przesyłaj danych organizacyjnych ani
nie przyznawaj szerokich uprawnień Microsoft Graph na potrzeby przykładu.

Sprawdź nazwy narzędzi, działanie walidacji manifestu, integrację z dzierżawcą i
`2026-07-28` obsługę wybranej wersji.
Samo odwołanie do katalogu nie stanowi wystarczającego dowodu na te stwierdzenia.

## Zapisz eksperyment zgodności

Dla każdego serwera, który zdecydujesz się przetestować, zapisz dokładną wersję lub zatwierdzenie, źródło
pakietu, środowisko uruchomieniowe, wersję klienta, transport, zakres uwierzytelniania i znacznik czasu.
W przypadku nowoczesnego protokołu zarejestruj rzeczywistą `server/discover` odpowiedź i sprawdź,
czy wskazuje zamierzoną wersję. Zapisz osobno późniejszą listę narzędzi i
jeden autoryzowany wynik operacji tylko do odczytu.

W przypadku Streamable HTTP sprawdź nagłówki wersji i routingu dla poszczególnych żądań, opisane
w [specyfikacji transportu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Nie myl żądania GET do witryny, pomyślnego logowania, ustawienia wersji po stronie klienta ani
starszego uzgadniania protokołu z nowoczesnym wykrywaniem możliwości. Usuń z dowodów poświadczenia, tokeny i
dane osobowe.

Jeśli nie można wykonać danego kroku, odnotuj to i podaj przyczynę. Jeśli się uruchomi,
ale zakończy niepowodzeniem, zapisz błąd i zaobserwowaną odpowiedź; nie nazywaj tego sukcesem
ani nie zakładaj, że cała usługa jest niesprawna. Ogranicz wnioski do testowanej
wersji, hosta, transportu i operacji.

## Przeprowadź porównanie oparte na źródłach

1. Wybierz powyżej Microsoft Learn MCP Server i Playwright MCP Server. Otwórz plik README każdego
   wydawcy i wskaż opisane w nim zadanie.
2. Dla każdego zadania zapisz, do jakich danych serwer mógłby uzyskać dostęp i czy
   mógłby coś zmienić. Na przykład automatyzacja przeglądarki może wchodzić w interakcje ze
   stronami; użyj tymczasowego profilu zamiast konta, na którym jesteś zalogowany.
3. Wybierz lepsze rozwiązanie do wyszukiwania artykułu o interfejsie API i wyjaśnij, co jeszcze należy
   sprawdzić przed połączeniem go z hostem.

**Sprawdzenie:** Udokumentowane narzędzia Microsoft Learn do wyszukiwania i pobierania nadają się do pobierania
artykułów; Playwright służy do automatyzacji przeglądarki. Ani opis źródłowy,
ani to porównanie nie potwierdzają wersji protokołu ani uprawnień serwera
w twoim środowisku.

## Dalsze ćwiczenia

1. Porównaj dwie integracje pod kątem jednego zadania. Wyjaśnij, która wymaga mniejszego dostępu i
   jakie dowody ze źródeł potwierdzają ten wybór.
2. Zaprojektuj przepływ pracy z trzema serwerami i osobną granicą zatwierdzania przed
   każdym zapisem. Zamiast wykonywać rzeczywiste zapisy w usługach zewnętrznych, użyj lokalnych atrap.
3. Zmierz przepływ pracy tylko do odczytu i porównaj go z ręcznym punktem odniesienia. Zapisz zadanie,
   liczebność próby, współczynnik błędów i czas, zamiast zakładać wzrost produktywności.
4. Uruchom [lokalne scenariusze](samples/python/README.md), a następnie wyjaśnij, dlaczego ich
   pomyślne testy nie dowodzą zgodności żadnego zewnętrznego serwera.

## Podsumowanie i dalsze kroki

Wybieraj integracje odpowiednie do zadania, sprawdzaj ich wydawcę i wymagane uprawnienia,
a zgodność i wykonywanie weryfikuj osobno dla swojego środowiska.

Wróć do [Lekcji z wczesnego wdrażania](README.md)lub przejdź dalej do
[Modułu 10: Tworzenie przepływów pracy MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->