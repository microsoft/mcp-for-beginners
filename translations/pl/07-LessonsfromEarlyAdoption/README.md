# Wnioski z wczesnego wdrażania

[![Film przedstawiający wnioski z doświadczeń pierwszych użytkowników MCP](../../../translated_images/pl/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Jeśli film pokazuje starszą składnię SDK, skorzystaj z poniższego źródła z przypisaną wersją.

MCP standaryzuje dostęp do narzędzi, zasobów i promptów. Sam nie wybiera
modelu, nie zapewnia zgodności z przepisami branżowymi ani nie gwarantuje bezpieczeństwa działań narzędzia.
Ten moduł rozróżnia **przykładowe scenariusze edukacyjne** od **udokumentowanych
projektów zewnętrznych**, a następnie przekształca scenariusze w lokalną aplikację, którą można uruchomić.

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średniozaawansowany, z przystępnymi wskazówkami dla początkujących. **Czas:** 20–40 minut
na główną lekcję i lokalne ćwiczenie, bez konfiguracji i pobierania. Realizacja
opcjonalnych projektów zajmie więcej czasu.

## Zanim zaczniesz

Kontynuuj od [Modułu 06: Społeczność i współpraca](../06-CommunityContributions/README.md).
Powtórz omawiane w nim pojęcia i upewnij się, że wiesz, jak współdziałają host, klient, serwer, narzędzie, zasób i
prompt.
Jeśli są to dla Ciebie nowe pojęcia, wróć do [Podstawowych pojęć](../01-CoreConcepts/README.md).
Do lokalnego ćwiczenia potrzebujesz Pythona i terminala; instrukcje
[konfiguracji](samples/python/README.md) zawierają wymagane wersje. Nie potrzebujesz konta w chmurze
ani prawdziwych danych klientów.

W tej lekcji pojęcie **fixture** oznacza stałe dane testowe, **a** routing modeli
oznacza wybór dostawcy modelu, który obsługuje żądanie; **autoryzacja** to
sprawdzanie, czy dana tożsamość ma uprawnienia do wykonania działania.
Zestaw **SDK** to zestaw do tworzenia oprogramowania; **schemat** określa strukturę
danych, a **transport** przenosi komunikaty między klientem a serwerem.
**JSON-RPC** to format komunikatów używany przez MCP do żądań, odpowiedzi i
powiadomień; **metadane** to dodatkowe informacje dołączone do komunikatu.
Pamięć **podręczna** tymczasowo przechowuje wyniki do ponownego użycia; **tenant** to
organizacja lub inny odizolowany klient.

Postępuj według tej ścieżki: uruchom lokalnego klienta, przeczytaj trzy scenariusze, sprawdź swoją
wiedzę, a następnie zdecyduj, czy chcesz zapoznać się z
[przewodnikiem po serwerze Microsoft](microsoft-mcp-servers.md). Przewodnik jest opcjonalną
odnogą przed przejściem do [Modułu 10: Tworzenie przepływów pracy MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Cele nauki

Po ukończeniu tego modułu będziesz umieć:

- Analizować wymagania integracyjne w obszarach obsługi klienta, ochrony zdrowia i finansów.
- Tworzyć i testować aplikację MCP z narzędziami, zasobami i promptami.
- Rozróżniać możliwości protokołu od zasad dotyczących hosta, dostawcy i autoryzacji.
- Oceniać zewnętrzną implementację na podstawie źródeł i dowodów uzyskanych przez uruchomienie kodu.
- Projektować eksperymenty dotyczące routingu, zarządzania promptami i generowania z weryfikacją.

## Uruchamianie aplikacji edukacyjnej

Zacznij od [przykładu w Pythonie](samples/python/README.md). Korzysta on wyłącznie z oficjalnego
`mcp==2.3.0` SDK i danych syntetycznych. Nie są potrzebne konto, klucz API, pobieranie modelu,
dokumentacja pacjenta, baza danych ani płatne zasoby.

Ten [serwer](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) udostępnia trzy narzędzia tylko do odczytu, zasób
oraz prompt. Klient [uruchamia](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) ten serwer za pośrednictwem
standardowego wejścia i wyjścia (stdio), wykrywa jego możliwości i wywołuje każdą
funkcję. Uruchom przykład zgodnie z plikiem README, a następnie miej pod ręką wynik JSON podczas czytania poniższych scenariuszy. Jeśli wykrywanie zakończy się przekroczeniem limitu czasu, zajrzyj do sekcji rozwiązywania problemów w przykładzie i skorzystaj z podanych oczekiwanych wartości, by śledzić
omawiane koncepcje podczas badania błędu.
Jeden uruchamialny przykład w wybranym języku ułatwia porównywanie zagadnień dziedzinowych. W przypadku innych języków
zapoznaj się z działającymi implementacjami w wersjonowanych przykładach

C
i
[Java# Przykład](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
Są to osobne artefakty z Modułu 04, a nie implementacje [w językach C i Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
scenariuszy z Modułu 07.#/Zmiany w protokole
Dziennik zmian z

### 2026-07-28

opisuje zmiany istotne dla tych przykładów. SDK obsługuje komunikaty protokołu, dzięki czemu kod aplikacji może skupiać się na narzędziach i danych. [Nowoczesne żądania są samowystarczalne; nie wymagają](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
uzgadniania ani sesji na poziomie protokołu.
Informuje o obsługiwanych wersjach i możliwościach.

- Każde żądanie zawiera wersję protokołu i możliwości klienta w
  `initialize`/`notifications/initialized` Wyniki zawierają
- `server/discover` identyfikator określający ich rodzaj. W przypadku wyników, które można buforować,
- podaje `_meta`.
  czas ważności w milisekundach, a `resultType` wskazuje,
  `ttlMs` czy odpowiedź jest przeznaczona do użytku publicznego, czy prywatnego. `cacheScope` Brakujące zasoby zwracają błąd JSON-RPC
  ; nieobsługiwane rewizje używają
- Żądania Streamable HTTP wymagają `-32602`oraz, w stosownych przypadkach, `-32022`.
- W tym przykładzie używane jest stdio, a `Mcp-Method` nie są testowane nagłówki HTTP ani zdalna autoryzacja `Mcp-Name`.
  Nowe aplikacje nie powinny korzystać z przestarzałych funkcji Roots, Sampling ani Logging. **Wywołania dostawcy modelu pozostaw w aplikacji, a diagnostykę stdio kieruj do stderr.**.
- SDK obsługuje obudowy komunikatów. Samo użycie Pythona
  nie jest

dowodem wykrywania: ten tryb wstępnie przygotowuje lokalny wynik wykrywania. Przykład `Client(mode="2026-07-28")` jawnie wysyła żądanie wykrywania do podprocesu i przyjmuje zweryfikowaną odpowiedź.
SDK może też obsługiwać starszych klientów; ten przykład nie pokazuje odrzucania starszych wersji.
Trzy przykładowe scenariusze
To

## wymyślone scenariusze szkoleniowe

a nie relacje o nazwanych ani anonimowych **klientach. Nie ma tu danych potwierdzających obniżenie kosztów, poprawę wyników klinicznych,**, przyspieszenie wdrożenia ani certyfikację zgodności.
Scenariusz 1: Obsługa klienta w przedsiębiorstwie
Problem

### Różne zespoły wsparcia chcą udzielać spójnych odpowiedzi, jednocześnie testując różnych dostawców modeli. Wspólna wiedza nie powinna zależeć od danych treningowych modelu ani dawać mu uprawnień do aktualizowania kont klientów.

**Projekt aplikacji:** Umieść zatwierdzone artykuły pomocy za narzędziem tylko do odczytu,
udostępnij ich rewizje i zapewnij wielokrotnego użytku prompt do weryfikacji. Host wybiera model i przedstawia proponowaną odpowiedź do sprawdzenia. Osobne narzędzie do aktualizowania zgłoszeń, jeśli zostanie dodane, wymaga własnych zasad autoryzacji i potwierdzania; prompt z prośbą o zgodę nie jest mechanizmem egzekwowania uprawnień.
Wypróbuj

**W wynikach klienta znajdź:** . Klient wywołuje
z
Wynik zawiera artykuł pomocy
, jego rewizję, stałe wskazówki oraz
. Temat ostrzega przed proszeniem o hasła lub tokeny dostępu. Nieznane tematy powodują jawne błędy narzędzia.

**Prompt:** zawiera wybrany artykuł i jego rewizję. `support`Pobranie promptu nie uruchamia modelu ani nie wysyła odpowiedzi klientowi. Zasób
`lookup_support_article` opisuje stały zbiór danych i granice danych. `topic="billing"`.
Wniosek `KB-DEMO-001`MCP standaryzuje interfejs do zatwierdzonych informacji kontekstowych. Routing modeli,
`requires_human_review=true`przechowywanie poświadczeń, izolacja pamięci podręcznej, egzekwowanie weryfikacji i uprawnienia systemu zgłoszeń pozostają obowiązkami aplikacji. Adnotacje narzędzi są wskazówkami, `account_access` a nie mechanizmami kontroli dostępu.
Ćwiczenie projektowe

Zaproponuj klucz pamięci podręcznej zawierający tenant, rewizję artykułu, `review_support_response` kontekst autoryzacji i konfigurację modelu. Wyjaśnij, jak odebranie dostępu unieważnia buforowane odpowiedzi. Nie buforuj tekstu klienta tylko dlatego, że dwa żądania wydają się podobne.
Zmierz, zanim stwierdzisz poprawę
`training://scenarios` Użyj tych samych syntetycznych pytań i kryteriów oceny dla każdego dostawcy. Zapisuj osobno poprawność odpowiedzi, wskazanie źródła, opóźnienie, liczbę tokenów i rzeczywiste dane wejściowe dotyczące ceny. Przykład nie wywołuje modeli, więc nie dostarcza dowodów na koszty modeli ani jakość odpowiedzi.

**Scenariusz 2: Informacje medyczne i weryfikacja przez człowieka:** Problem
Zespół kliniczny chce przećwiczyć weryfikowanie podsumowań wygenerowanych przez AI,
nie ujawniając danych pacjentów ani nie myląc wyszukiwania informacji z diagnozą.
Projekt aplikacji

**Zacznij od fikcyjnego przypadku i jawnego określenia pochodzenia danych.:** Rzeczywiste wdrożenie wymagałoby weryfikacji tożsamości, autoryzacji na poziomie dokumentacji,
dostępu ograniczonego do niezbędnego minimum, zasad przechowywania oraz odpowiednio chronionych zdarzeń audytowych. Organizacja ochrony zdrowia musi niezależnie ocenić mające zastosowanie wymogi prawne, kliniczne i umowne; ustawienie SDK nie może poświadczyć
zgodności z HIPAA.
Wypróbuj

**W wynikach klienta znajdź:** . Klient wywołuje
z
i zwraca
fikcyjny przepływ pracy oraz trzy kroki weryfikacji: potwierdź użycie danych testowych, porównaj z zatwierdzonym źródłem i zasięgnij opinii wykwalifikowanego klinicysty w sprawie interpretacji. Nie przyjmuje objawów, historii choroby, identyfikatora pacjenta ani dowolnego zapytania. Inne identyfikatory przypadków i brak wymaganych argumentów powodują błąd.

### Wniosek

**Określ granice danych przed dodaniem konektora do elektronicznej dokumentacji medycznej:** EHR
. Ten przykład pobiera materiał szkoleniowy; nie

**diagnozuje, nie zaleca leczenia, nie integruje się z systemem EHR ani nie dowodzi skuteczności klinicznej.:** Ćwiczenie projektowe
Narysuj granice autoryzacji między hostem, serwerem MCP
a repozytorium EHR. Zdecyduj, gdzie należy weryfikować uprawnienia dostępu danego pracownika ochrony zdrowia
przy każdym żądaniu.
Opisz przydatne zdarzenia audytowe, nie umieszczając
tekstu pacjenta w dziennikach diagnostycznych.

**Zmierz, zanim stwierdzisz poprawę:** Korzystając z syntetycznych danych testowych zatwierdzonych przez klinicystów, `healthcare` oceń wierność źródłu i pominięte informacje. Przykład nie dowodzi bezpieczeństwa klinicznego, skuteczności w praktyce ani zgodności z przepisami: nie przeprowadzono
`get_training_case` badania klinicznego, wdrożenia w rzeczywistych warunkach ani oceny zgodności. `case_id="DEMO-001"` Scenariusz 3: Obliczenia ryzyka finansowego
Problem
Wiele działów potrzebuje powtarzalnych obliczeń z jawnymi
danymi wejściowymi i możliwym do prześledzenia wzorem, a nie liczbami wygenerowanymi przez model bez weryfikacji.
Projekt aplikacji

**Pozostaw deterministyczne obliczenia w kodzie aplikacji.:** Udostępniaj ograniczone dane wejściowe i ustrukturyzowane wyniki przez MCP. Wersjonuj wzór
(niezależnie od protokołu i zachowuj wystarczające informacje o pochodzeniu danych do weryfikacji.) Wypróbuj
W wynikach klienta znajdź
. Klient wywołuje

**z następującymi argumentami tekstowymi::** Wzór demonstracyjny to ekspozycja pomnożona przez prawdopodobieństwo niewypłacalności,
a następnie pomnożona przez jeden minus stopa odzysku. Oczekiwana strata wynosi
USD. **Wynik zawiera ciągi wejściowe,**. , oraz zastrzeżenie, że nie jest to skalibrowany model ryzyka
ani porada finansowa.

**Kwoty są ciągami dziesiętnymi od zera do:** , z maksymalnie dwoma
miejscami po przecinku. Prawdopodobieństwa i stopy odzysku mieszczą się w zakresie od zera do jednego i mają maksymalnie cztery miejsca po przecinku. Odrzucane są notacja naukowa, wartości nieskończone i dane spoza zakresu.
Arytmetyka
pozwala uniknąć błędów zaokrągleń liczb zmiennoprzecinkowych w systemie binarnym; końcowa kwota jest zaokrąglana do centów metodą „połówki w górę”.

### Wniosek

**Powtarzalny wzór nie dowodzi kalibracji modelu,:** bezstronności, zatwierdzenia przez organy regulacyjne ani przydatności do udzielania kredytów lub inwestowania.
Wymagają one niezależnych dowodów i nadzoru.

**Ćwiczenie projektowe:** Dodaj drugą wersję wzoru, używając syntetycznych danych testowych.
Wymagaj jawnego wyboru wersji i testów regresyjnych dla granicznych przypadków zaokrągleń.
Wyjaśnij, jak audytor odróżni zmianę wzoru od zmiany danych wejściowych.

**Zmierz, zanim stwierdzisz poprawę:** Sprawdź znane wyniki, przypadki brzegowe `finance` i zachowanie przy odrzucaniu danych. Testy weryfikują arytmetykę i działanie transportu,
`estimate_demo_expected_loss` a nie dokładność prognozowania ryzyka, wykrywanie oszustw ani zgodność z przepisami.

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Zapoznaj się z udokumentowanymi projektami zewnętrznymi
Przeczytaj `"12.00"` przewodnik Microsoft po serwerach MCP
i zapoznaj się ze źródłami, `formula_version="demo-el-v1"`,
`synthetic=true`ograniczeniami konfiguracji oraz stanem zgodności każdego serwera. Publiczne repozytorium
ani dostępna strona internetowa nie dowodzą zgodności

na poziomie protokołu. `999999999.99`Automatyzacja przeglądarki za pomocą Playwright MCP
Źródło
Playwright MCP
opisuje narzędzia przeglądarki wykorzystujące ustrukturyzowane migawki dostępności. `Decimal` Migawka dostępności przedstawia dostępne dla technologii asystujących elementy strony i
ich wzajemne relacje w postaci ustrukturyzowanych danych.

**Korzystaj z implementacji wydawcy, zamiast odtwarzać ją przy użyciu:** wymyślonego
interfejsu API.
Do eksperymentu edukacyjnego użyj odizolowanego profilu przeglądarki i jednorazowej strony lokalnej. Najpierw poproś o nawigację i sprawdzenie strony, a potem porównaj wygenerowany test z jawnymi asercjami. Traktuj zawartość strony jako niezaufane dane wejściowe.

**Dostęp do przeglądarki może ujawnić poświadczenia i umożliwić zapis; sam MCP nie izoluje przeglądarki ani nie zapewnia, że każda interakcja będzie możliwa do audytu.:** Przed poleganiem na Playwright MCP sprawdź obsługiwane rewizje protokołu i zachowanie przeglądarki w używanej wersji; wpływ na produktywność
mierz osobno.
Azure MCP i hosting to odrębne kwestie

**Plik:** README Azure MCP
opisuje narzędzia dla usług Azure oraz odrębne opcje hostingu zdalnego.
Azure MCP Server nie oznacza tego samego co zarządzany hosting dowolnych aplikacji MCP. Jeśli zdecydujesz się na wdrożenie, korzystaj z udokumentowanych szablonów wdrożeniowych; w tej lekcji nie ma uruchamialnego

## zasobu niestandardowego.

Do eksperymentu wybierz jedną operację tylko do odczytu i ustal wymaganą rolę o najmniejszych uprawnieniach, zanim połączysz konto. Nie włączaj operacji zapisu tylko po to, by przeglądać katalog. [Sprawdź dostęp do usług Azure, wdrożenie, konfigurację tożsamości, granice uprawnień w chmurze i rewizje protokołu dla własnego środowiska.](microsoft-mcp-servers.md) NLWeb i Foundry
Plik
README NLWeb `2026-07-28` opisuje konwersacyjne interfejsy witryn internetowych wykorzystujące ustrukturyzowaną zawartość stron i

### możliwość udostępnianą przez MCP. Opisano w nim implementacje weryfikujące koncepcję,

a nie ogólną gwarancję dla każdego wdrożenia. [Stare eksperymentalne repozytorium Foundry](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
teraz kieruje użytkowników do wersji zapoznawczej zdalnego serwera Foundry MCP. Nie traktuj dawnych eksperymentalnych instrukcji uruchamiania jako instrukcji dotyczących bieżącej usługi.
Sprawdź obsługę protokołu i gotowość do wdrożenia produkcyjnego dla konkretnego wdrożenia;
nie zakładaj, że którykolwiek z projektów ma zmierzone wyniki uzyskane u klientów.
Projekty praktyczne
To zadania rozszerzające, a nie dodatkowe ukończone lub przetestowane przykłady. `createServer` Zacznij lokalnie od syntetycznych danych testowych i zamockowanych dostawców.

Projekt 1: Tworzenie routingu między wieloma dostawcami
Zmiany w protokole
Dziennik zmian z
2026-07-28
opisuje zmiany istotne dla tych przykładów. SDK obsługuje komunikaty protokołu, dzięki czemu kod aplikacji może skupiać się na narzędziach i danych.

Nowoczesne żądania są samowystarczalne; nie wymagają
uzgadniania ani sesji na poziomie protokołu.
Informuje o obsługiwanych wersjach i możliwościach.

### Każde żądanie zawiera wersję protokołu i możliwości klienta w

Wyniki zawierają [identyfikator określający ich rodzaj. W przypadku wyników, które można buforować,](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
podaje
czas ważności w milisekundach, a
wskazuje,
czy odpowiedź jest przeznaczona do użytku publicznego, czy prywatnego. `mcp.microsoft.com/v1` Brakujące zasoby zwracają błąd JSON-RPC

; nieobsługiwane rewizje używają
Żądania Streamable HTTP wymagają
oraz, w stosownych przypadkach,

W tym przykładzie używane jest stdio, a
nie są testowane nagłówki HTTP ani zdalna autoryzacja

### Nowe aplikacje nie powinny korzystać z przestarzałych funkcji Roots, Sampling ani Logging.

Wywołania dostawcy modelu pozostaw w aplikacji, a diagnostykę stdio kieruj do stderr. [SDK obsługuje obudowy komunikatów. Samo użycie Pythona](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
nie jest
dowodem wykrywania: ten tryb wstępnie przygotowuje lokalny wynik wykrywania. Przykład `ask` jawnie wysyła żądanie wykrywania do podprocesu i przyjmuje zweryfikowaną odpowiedź.
SDK może też obsługiwać starszych klientów; ten przykład nie pokazuje odrzucania starszych wersji.

Trzy przykładowe scenariusze [To](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
wymyślone scenariusze szkoleniowe
a nie relacje o nazwanych ani anonimowych

klientach. Nie ma tu danych potwierdzających obniżenie kosztów, poprawę wyników klinicznych,
przyspieszenie wdrożenia ani certyfikację zgodności.

## Scenariusz 1: Obsługa klienta w przedsiębiorstwie

Problem
Różne zespoły wsparcia chcą udzielać spójnych odpowiedzi, jednocześnie testując różnych dostawców modeli. Wspólna wiedza nie powinna zależeć od danych treningowych modelu ani dawać mu uprawnień do aktualizowania kont klientów.

### Projekt aplikacji

**Cel:** Zachować jeden interfejs MCP, porównując trzy adaptery modeli.

Zaimplementować po stronie hosta politykę routingu z jawnymi identyfikatorami dostawców i modeli.
Zacząć od trzech deterministycznych lokalnych atrap, a następnie przetestować niedostępnych dostawców,
limity czasu i różne formaty odpowiedzi. Dane uwierzytelniające dostawców przechowywać poza
promptami i systemem kontroli wersji. Pamięć podręczną uwzględniającą dzierżawców dodać dopiero po określeniu zasad jej
unieważniania. Raportować decyzje routingu, opóźnienia i błędy, nie
rejestrując poufnych treści żądań.

**Dowody spełnienia kryteriów akceptacji:** Uruchomić ten sam zestaw przypadków testowych przez każdy adapter; pokazać,
który dostawca obsłużył każde żądanie, przetestować propagację limitu czasu i wykazać,
że wpis pamięci podręcznej nie może przekroczyć granic dzierżawcy ani uprawnień. Pulpit
nawigacyjny jest przydatny tylko wtedy, gdy odzwierciedla te pomiary, a nie wymyślone oszczędności.

### Projekt 2: Zarządzanie zatwierdzonymi wersjami promptów

**Cel:** Wersjonować, przeglądać i pobierać prompty za pośrednictwem spójnego API.

Rozszerzyć scenariusz obsługi klienta o wersjonowany magazyn promptów. Oddzielić wersje robocze od
zatwierdzonych, egzekwować zatwierdzanie w kodzie aplikacji oraz niezależnie kontrolować uprawnienia do odczytu
i wprowadzania zmian. Uwzględnić wersję promptu w rekordach ewaluacji.
W nowoczesnym MCP katalogu narzędzi nie należy uzależniać od wcześniejszych
żądań danego połączenia; dostęp do chronionych danych należy egzekwować w chwili wykonania.

**Dowody spełnienia kryteriów akceptacji:** Wykazać, że nieautoryzowana zmiana kończy się niepowodzeniem, niezatwierdzona
wersja nie może być udostępniana jako zatwierdzona, a ewaluację można odtworzyć
dla określonej wersji. Używać wyłącznie lokalnego magazynu testowego.

### Projekt 3: Generowanie treści z weryfikacją

**Cel:** Zbudować proces generowania obejmujący weryfikację, informacje zwrotne i pochodzenie treści.

Użyć narzędzia obsługi klienta i promptu, aby przygotować kontekst dla lokalnej atrapy modelu.
Oddzielić pobraną treść od zaufanych instrukcji. Przy każdym szkicu przechowywać
rewizję źródła, konfigurację modelu i decyzję recenzenta.
Publikację uczynić osobną, jawnie autoryzowaną operacją; w ramach tego ćwiczenia nie dodawać
rzeczywistych operacji zapisu do poczty e-mail, systemu zgłoszeń ani mediów społecznościowych.

**Dowody spełnienia kryteriów akceptacji:** Zademonstrować generowanie szkiców, odrzucone i zatwierdzone
ścieżki weryfikacji oraz dane wejściowe zawierające mylące, osadzone instrukcje.
Mierzyć zgodność faktów z ustalonymi artykułami, a nie tylko płynność wypowiedzi.

## Przyszłe kierunki i badania

Traktuj je jako pytania do zbadania, a nie gwarancje zaimplementowane w protokole:

- Jak powinny współdziałać autoryzacja i aktualność pamięci podręcznej w różnych organizacjach?
- Które procesy multimodalne skorzystają bardziej z zasobów MCP niż z danych wejściowych narzędzia?
- Jak host może porównać zmiany schematu, uprawnień i wersji przed włączeniem
  zaktualizowanego serwera?
- Jakich dowodów rejestr powinien wymagać poza opisem wydawcy?
- Jak wdrożenie brzegowe powinno równoważyć ograniczenia zasobów i opóźnienie odpowiedzi?

Porównaj propozycje z
[aktualną specyfikacją](https://modelcontextprotocol.io/specification/2026-07-28/)
i [rozszerzeniami](https://modelcontextprotocol.io/extensions/overview).
Nie opisuj proponowanego rozszerzenia zgodności ani procesu certyfikacji jako
funkcji, która już istnieje.

## Sprawdź swoją wiedzę

1. Które pole w danych wyjściowych klienta wskazuje, że przypadek medyczny jest
   syntetyczny? Dlaczego ten wynik nie potwierdza skuteczności klinicznej?
2. Sprawdź, czy `finance.expected_loss_usd` jest `"12.00"`. Oblicz
   1,000 × 0.02 × (1 − 0.40) i porównaj z wynikiem.
3. Jeśli prompt wymaga zatwierdzenia przez człowieka, co jeszcze aplikacja musi zrobić
   przed opublikowaniem odpowiedzi?

**Sprawdź:** Pole obiektu medycznego `synthetic` ma wartość `true`; fikcyjny
przypadek testowy nie jest badaniem klinicznym. Obliczenie daje 12 USD. Aplikacja
musi samodzielnie egzekwować weryfikację i autoryzację: sam tekst promptu nie
zapobiega zapisowi.

## Dalsze ćwiczenia

1. Zastąp politykę aplikacji w jednym scenariuszu, zachowując jego interfejs MCP.
   Określ, które testy powinny się zmienić, a które pozostać bez zmian.
2. Napisz specyfikację techniczną jednego projektu praktycznego, uwzględniając granice
   danych, zachowanie w razie awarii i wykonywalne kryteria akceptacji.
3. Wybierz serwer zewnętrzny z przewodnika towarzyszącego. Zapisz jego dokładne wydanie,
   wersję hosta, transport, odpowiedź na wykrywanie i wynik jednego narzędzia tylko do odczytu.
   Zapisz każdy krok, którego nie możesz wykonać, i wyjaśnij dlaczego.
4. Zaproponuj eksperyment w innej branży. Oddziel cele poglądowe od
   zmierzonych wyników i określ, co obaliłoby twoją hipotezę.

## Dodatkowe zasoby

- [Oficjalny SDK Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Cykl życia z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autoryzacja z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Katalog projektów MCP firmy Microsoft](https://github.com/microsoft/mcp)

## Podsumowanie i dalsze kroki

Przykład wykorzystuje MCP do udostępniania syntetycznych materiałów referencyjnych i deterministycznych
obliczeń. Aplikacja nadal odpowiada za uprawnienia, weryfikację i wszelkie wywołania
modeli. Opisy zewnętrznych serwerów w źródłach nie potwierdzają zgodności
ani bezpieczeństwa.

Opcjonalnie zapoznaj się z [przewodnikiem po serwerach Microsoft](microsoft-mcp-servers.md), lub
kontynuuj ścieżkę z przewodnikiem i przejdź do [Modułu 10: Tworzenie procesów MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->