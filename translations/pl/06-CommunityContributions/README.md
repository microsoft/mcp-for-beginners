# Społeczność i współtworzenie

Ta lekcja dotyczy [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średniozaawansowany. **Szacowany czas:** 20–40 minut, bez uwzględnienia konfiguracji.
Opcjonalne [praktyczne ćwiczenie z CSV](samples/python/README.md) zajmuje szacunkowo
45–90 minut, bez uwzględnienia konfiguracji.

**Zanim zaczniesz:** Ukończ [Zaawansowane zagadnienia z modułu 05](../05-AdvancedTopics/README.md),
lub w razie potrzeby przejrzyj jego lekcje. Powinieneś wiedzieć, jak klient MCP wywołuje narzędzie
serwera, oraz swobodnie czytać funkcje w Pythonie i JSON. Do
opcjonalnego ćwiczenia potrzebujesz również terminala i Pythona; przykładowy plik README
zawiera instrukcje konfiguracji.

[![Jak współtworzyć MCP: narzędzia, dokumentacja, kod i nie tylko](../../../translated_images/pl/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Wybierz obraz, aby obejrzeć lekcję. Jeśli wideo pokazuje starszą składnię SDK lub
procedury współtworzenia, skorzystaj z poniższego źródła z określoną wersją.

## Przegląd

Współtwórz Model Context Protocol (MCP) poprzez dokumentację, zgłoszenia
błędów, poprawki zestawu SDK (SDK) oraz niezależnie utrzymywane
serwery. Ta lekcja łączy wskazówki dotyczące społeczności z narzędziem, które można uruchomić, służącym do
wartości rozdzielanych przecinkami (CSV), tekstowego formatu danych tabelarycznych.

SDK to biblioteka ułatwiająca implementację protokołu. Przykład korzysta z
Python SDK `mcp==2.3.0` i CPython `3.13.17`. Wersja pakietu i
rewizja protokołu to różne identyfikatory.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Znaleźć odpowiednią społeczność MCP i kanał współtworzenia.
- Rozróżnić zmiany w specyfikacji od wkładu w SDK i serwery.
- Uruchomić niestandardowe narzędzie MCP i zapoznać się z nim.
- Przygotować konkretny wkład poparty możliwymi do odtworzenia dowodami.
- Wyjaśnić, jak udostępnić serwer, nie wymyślając interfejsu API pakietu na poziomie protokołu.

## Ekosystem społeczności MCP

Opiekunowie protokołu i SDK, autorzy serwerów, dostawcy integracji
oraz użytkownicy współtworzą projekty w różnych repozytoriach. Zacznij od
przewodnika współtworzenia danego projektu; nie zakładaj, że wszędzie obowiązuje ten sam proces.
Zgłoszenie **błędu** opisuje problem lub propozycję; **pull request (PR)** proponuje
konkretną zmianę do sprawdzenia przez innych. Serwer udostępnia operacje zwane
**narzędziami**, , a klient wywołuje je w imieniu swojego hosta.

### Oficjalne kanały i zasoby

- [Organizacja MCP w serwisie GitHub](https://github.com/modelcontextprotocol)
- [Dokumentacja MCP](https://modelcontextprotocol.io/)
- [Specyfikacja MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Kanały komunikacji MCP](https://modelcontextprotocol.io/community/communication)
- [Grupy robocze i grupy zainteresowań](https://modelcontextprotocol.io/community/working-interest-groups)
- [Serwery referencyjne](https://github.com/modelcontextprotocol/servers)
- [Przegląd oficjalnych SDK](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### Zasoby społeczności

Katalogi utrzymywane przez społeczność, takie jak
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) i
[PulseMCP](https://www.pulsemcp.com/) ułatwiają odkrywanie projektów. Nie stanowią one
dowodu, że serwer jest bezpieczny, utrzymywany ani zgodny z Twoim hostem.
Sprawdź jego kod źródłowy, historię wydań, wymagane uprawnienia i wyniki testów.
Skorzystaj z oficjalnej strony komunikacji, aby znaleźć aktualne kanały dyskusji,
zamiast polegać na niezweryfikowanym zaproszeniu lub oznaczeniu.

## Współtworzenie MCP

### Wybierz odpowiedni rodzaj wkładu

„ **Schemat** ” opisuje strukturę danych. „ **Test regresyjny** ” wykrywa
wcześniej zaobserwowany problem, jeśli ponownie się pojawi.

| Rodzaj wkładu | Warto dołączyć |
| --- | --- |
| Specyfikacja lub schemat | Problem, rewizja, dyskusja grupy, prototyp |
| Poprawka błędu SDK | Dokładne wydanie, sposób odtworzenia, niezaliczający się test regresyjny |
| Dokumentacja | Poprawka poparta źródłami, odnośniki, przykłady do uruchomienia |
| Nowe narzędzie lub serwer | Wersje, schematy, limity, testy, instalacja |
| Pomoc społeczności | Szczegóły umożliwiające odtworzenie problemu, bez prywatnych danych |

W przypadku zmian w protokole skorzystaj z przewodnika współtworzenia specyfikacji, a w przypadku błędów SDK — ze zgłoszeń
dotyczących danego SDK; przy poprawkach dokumentacji postępuj zgodnie z przewodnikiem repozytorium dokumentacji.
Nowe serwery mogą znajdować się we własnych repozytoriach.

Wartościowym wkładem są również dokumentacja, wstępna analiza zgłoszeń, testowanie, mentoring i poprawa dostępności.
Przestrzegaj kodeksu postępowania, licencji i wymagań dotyczących współtworzenia obowiązujących w danym repozytorium, a także
jego zasad ujawniania użycia AI.

### Proces współtworzenia specyfikacji

Oficjalny [przewodnik współtworzenia](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
wymaga konkretnych dowodów z implementacji i kieruje propozycje do procesu
[Proposal for Enhancement specyfikacji (SEP) (propozycja ulepszenia specyfikacji)](https://modelcontextprotocol.io/community/sep-guidelines).
Omów propozycję z odpowiednią grupą roboczą, zanim ją przygotujesz, i
uzyskaj sponsora, zanim oznaczysz pull request SEP jako gotowy do sprawdzenia.

W dacie sprawdzenia tylko członkowie `modelcontextprotocol` organizacji GitHub
mogli otwierać pull requesty w repozytorium specyfikacji.
Osoby spoza organizacji powinny korzystać z szablonów zgłoszeń lub grup roboczych, aby zgłosić propozycję zmiany. To ograniczenie nie dotyczy
ogólnie SDK ani niezależnych repozytoriów serwerów; sprawdź ich własne
przewodniki.

### Przygotuj repozytorium docelowe

W przypadku prac nad specyfikacją postępuj zgodnie z aktualnymi
[instrukcjami konfiguracji](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Użyj jego `.nvmrc` (wersji Node) i pliku blokady (wersji zależności), a nie
wymagań środowiska uruchomieniowego niezwiązanego z nim SDK. Poniższe nazwy skryptów sprawdzono w odniesieniu do
[`package.json` w `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Zadanie | Skrypt w repozytorium źródłowym |
| --- | --- |
| Weryfikacja źródła schematu TypeScript | `npm run check:schema:ts` |
| Ponowne generowanie artefaktów schematu | `npm run generate:schema` |
| Sprawdzanie dokumentacji | `npm run check:docs` |
| Formatowanie kodu źródłowego i dokumentacji | `npm run format` |
| Podgląd dokumentacji | `npm run serve:docs` |

Lokalne ćwiczenie z CSV nie uruchamia tych poleceń z repozytorium źródłowego. Niektóre wymagają
powłoki zgodnej z POSIX, takiej jak Bash; sprawdź przewodnik źródłowy dla swojego
środowiska. Nie edytuj ręcznie wygenerowanych artefaktów schematu.

## Ćwiczenie ze współtworzenia: lokalny serwer CSV

Narzędzie MCP to operacja udostępniana przez serwer, a nie podklasa zdefiniowana w
„standardowej bibliotece” protokołu. Ten przykład przygotowany na potrzeby kursu korzysta z
oficjalnych API `MCPServer` i `@mcp.tool()` Python SDK.

Otwórz [przykład do uruchomienia i instrukcje konfiguracji](samples/python/README.md).
Ćwiczenie jest opcjonalne: możesz zapoznać się ze wskazówkami dotyczącymi współtworzenia i przejść
do modułu 07 bez instalowania czegokolwiek. Komunikacja odbywa się za pośrednictwem standardowego
wejścia i wyjścia (stdio), kanału komunikacji między lokalnymi procesami.
Pełny kod źródłowy obejmuje:

- [Serwer](../../../06-CommunityContributions/samples/python/csv_server.py): podsumowywanie CSV, filtrowanie wierszy według
  dosłownego ciągu znaków lub konwertowanie wierszy na rekordy zgodne z JSON.
- [Klient](../../../06-CommunityContributions/samples/python/client.py): uruchamianie serwera przez stdio, wysyłanie żądania
  wykrywania, wyświetlanie jego narzędzia i testowanie każdej operacji.
- [Testy](../../../06-CommunityContributions/samples/python/test_csv_server.py): weryfikacja działania CSV, limitów
  danych wejściowych, widocznych błędów i rzeczywistych żądań protokołu.

Ćwiczenie przyjmuje wyłącznie tekst CSV. Nie pobiera adresów URL, nie odczytuje plików lokalnych,
nie ładuje modeli ani nie wymaga pandas. Dane wejściowe są ograniczone do 16 384 bajtów w kodowaniu UTF-8,
(kodowaniu znaków), 100 wierszy danych i 32 kolumn. Program odrzuca
puste lub powtórzone nagłówki oraz wiersze o niezgodnej liczbie pól. Wartości CSV pozostają
ciągami znaków: konwersja nie wnioskuje o
typach liczbowych, nie wykonuje formuł ani nie modyfikuje plików.

### Współtwórz poprawkę błędu

Załóżmy, że filtr CSV błędnie interpretuje wartość wyszukiwaną przez użytkownika jako wyrażenie
regularne. Wzorzec dosłowny `.` spasowałby wtedy niemal każdy wiersz zamiast
kropki. Przykład
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) pokazuje oczekiwane
działanie za pomocą rzeczywistego wywołania narzędzia. To ćwiczenie kursowe, a nie twierdzenie,
że oficjalne SDK zawiera taki błąd.

Aby wprowadzić poprawkę w istniejącym projekcie:

1. Odtwórz zgłoszone działanie w dokładnie określonym wydaniu.
2. Dodaj konkretny test regresyjny, który nie przechodzi przed poprawką.
3. Wprowadź najmniejszą potrzebną zmianę i uruchom wymagane kontrole projektu.
4. W opisie PR przedstaw przyczynę, oczekiwane działanie i zaobserwowane wyniki.

### Rozszerz narzędzie

Wybierz jedno rozszerzenie, na przykład wybieranie podzbioru kolumn. Określ
kontrakt/danych wejściowych i wyjściowych, zachowaj istniejące limity, odrzucaj nieznane kolumny
i dodaj prawdziwy test klienta, zanim zmienisz implementację. Nie zwracaj
komunikatu o powodzeniu dla operacji, która nie została zaimplementowana.

Serwer już obsługuje podsumowywanie, filtrowanie i konwersję. Operacja
przekształcania nie jest celowo reklamowana; jej dodanie to zadanie rozszerzające,
a nie niedokończona ścieżka ukryta za komunikatem o powodzeniu.

### Poznaj aktualne działanie protokołu

MCP `2026-07-28` przekazuje wersję, tożsamość i możliwości w każdym żądaniu;
nie korzysta z uzgadniania inicjalizacyjnego ani identyfikatora sesji MCP. Zobacz
[wersjonowanie i zgodność](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Przykładowy klient wysyła żądanie `server/discover` do serwera, aby ustalić, które
wersje protokołu i możliwości obsługuje. Weryfikuje odpowiedź i wybiera
docelową rewizję. W przeciwnym razie przypięty klient Pythona może użyć lokalnie utworzonego
wyniku wykrywania, dlatego jawne żądanie sprawdza rzeczywisty serwer. Następnie klient
wyświetla narzędzie i wykonuje rzeczywiste wywołania przez stdio.

SDK generuje i weryfikuje schemat danych wejściowych narzędzia (— opis
akceptowanych argumentów —) na podstawie sygnatury funkcji z adnotacjami. Walidacja aplikacji
nadal egzekwuje limity bajtów UTF-8 i wierszy.
Nieprawidłowe dane CSV zwracają wynik narzędzia z błędem, a nie zmyślone dane ani pustą odpowiedź
oznaczoną jako powodzenie. Testy sprawdzają też odrzucenie nieobsługiwanej rewizji protokołu.

## Tworzenie serwerów MCP i ich udostępnianie

### Korzystaj z oficjalnego SDK

Przegląd [SDK](https://modelcontextprotocol.io/docs/sdk) zawiera odnośniki do implementacji w różnych językach
i opisuje poziomy ich obsługi. Jeśli używasz innego języka, zacznij od aktualnych przykładów
i manifestów pakietów, zamiast przekładać nazwy klas z Pythona na zgadywane API.
Moduł zawiera przykład w Pythonie, który można uruchomić. W przypadku innego języka postępuj zgodnie z

przewodnikiem współtworzenia danego SDK i przed publikacją sprawdź wybrane wydanie.
Udostępniaj kod i instrukcje instalacji

### Udostępnij repozytorium serwera wraz z licencją, przypiętymi zależnościami, wykonywalnym

kodem źródłowym, testami i plikiem README. Opisz transport, obsługiwane rewizje protokołu,
schematy danych wejściowych i wyjściowych, przypadki błędów, uprawnienia oraz limity zasobów.
Rozróżnij rewizje/protokołu i schematy danych wejściowych i wyjściowych.
Rozróżnij lokalny proces stdio od usługi zdalnej.

Jeśli dystrybuujesz pakiet Pythona, postępuj zgodnie z
[Podręcznikiem użytkownika narzędzi do pakowania w Pythonie](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Skorzystaj z aktualnego `pyproject.toml` przepływu pracy i przetestuj instalację zbudowanego
artefaktu w czystym środowisku. Nie zakładaj, że zaimportowanie fikcyjnego modułu
`mcp_tools` lub `mcp_server` pakietu implementuje MCP SDK. Używana tutaj zależność
to `mcp`.

To ćwiczenie nie publikuje pakietu, nie zgłasza wpisu do rejestru ani nie wdraża
usługi zdalnej. Publikacja wymaga własnej tożsamości pakietu, danych uwierzytelniających
i weryfikacji wydania. Nigdy nie umieszczaj danych uwierzytelniających w kodzie źródłowym ani dziennikach.

### Korzystaj z istniejącego MCP Registry

Oficjalny [MCP Registry](https://modelcontextprotocol.io/registry/about)
już umożliwia odkrywanie metadanych serwerów. Wskazuje pakiety lub serwery zdalne;
nie jest hostem pakietów ani rejestrem poszczególnych wywołań narzędzi.
Obecnie jest opisywany jako wersja zapoznawcza, dlatego przed przesłaniem metadanych sprawdź aktualny schemat i
[przewodnik publikowania](https://modelcontextprotocol.io/registry/quickstart)
.

W przypadku projektu społecznościowego rozważ ulepszenie dokumentacji lub utworzenie
katalogu tylko do odczytu korzystającego z udokumentowanego API. Nie myl demonstracji operacji CRUD w pamięci
z rejestrem gotowym do produkcji. Publikowanie i usuwanie wymagają weryfikacji tożsamości,
autoryzacji, trwałego przechowywania danych, zabezpieczeń przed nadużyciami i
osoby odpowiedzialnej za działanie usługi. Wpis w rejestrze nie zastępuje sprawdzenia serwera.

### Laboratorium: wykrycie to nie to samo co zaufanie

[Wykrycie to nie to samo co zaufanie](discover-vs-trust/README.md) (45–60 min,
plus opcjonalne 15-minutowe ćwiczenie dodatkowe) porównuje wpis w Registry, kartę
serwera `server/discover`, a także `tools/list`. Weryfikujesz lokalny `server.json`
na podstawie przypiętego schematu i metadanych pakietu, przypinasz definicje narzędzi, aby zmiana opisu
wymagała ponownej akceptacji, i oddzielasz wykrywanie od
uprawnień. Porównanie [rozszerzeń](discover-vs-trust/extensions-comparison.md)
określa opublikowany etap cyklu życia Skills, Server Cards i Events.
Nic nie jest publikowane w rzeczywistym rejestrze.

## Współpraca i dobre praktyki udostępniania

Twórz konkretne pull requesty i konstruktywnie reaguj na uwagi recenzentów. Dobra
recenzja sprawdza:

- **Przejrzystość:** czy inny współtwórca może zainstalować przykład i zrozumieć go?
- **Poprawność:** czy testy obejmują rzeczywiste działanie protokołu i ścieżki błędów?
- **Zgodność:** czy jasno określono SDK, środowisko uruchomieniowe i rewizję protokołu?
- **Uprawnienia:** czy jasno opisano dostęp do danych, wywołania zewnętrzne i skutki uboczne?
- **Kompletność:** czy udokumentowano zależności, ograniczenia i polecenia?

Zgłaszaj problemy związane z bezpieczeństwem prywatnie, zgodnie z zasadami bezpieczeństwa
danego projektu. Nie umieszczaj nieujawnionych szczegółów, tokenów, prywatnych danych CSV ani wrażliwych
dzienników z odtwarzania problemu w publicznym zgłoszeniu ani PR.

## Najważniejsze informacje

- Wybieraj właściwe repozytorium i postępuj zgodnie z obowiązującym w nim procesem współtworzenia.
- Korzystaj z oficjalnych API SDK i uczciwie oznaczaj przykłady kursowe.
- Testuj poprawne działanie i błędy przez rzeczywisty transport.
- Przedstawiaj możliwe do odtworzenia dowody, a nie twierdzenia, że nieuruchomione przykłady działają.
- Rozróżniaj dystrybucję pakietów, odkrywanie serwerów i wywoływanie narzędzi.

## Sprawdź swoją wiedzę

1. Serwer zwraca niewłaściwe wiersze dla filtra z wartością literalną. Gdzie zgłosisz
   problem i jakie informacje pomogą opiekunowi odtworzyć błąd?
2. Dlaczego wpis w rejestrze nie jest dowodem na to, że uruchomienie serwera jest bezpieczne?
3. Dlaczego przykład jawnie żąda `server/discover`?

<details>
<summary>Proponowane odpowiedzi</summary>

1. Zgłoś problem w systemie śledzenia błędów tego serwera i podaj jego wersję, niewielkie, niezawierające poufnych danych
   dane wejściowe, oczekiwany wynik, rzeczywisty wynik oraz kroki pozwalające odtworzyć problem.
2. Wpis opisuje serwer, ale nie weryfikuje niezależnie jego kodu,
   uprawnień, stanu utrzymania ani zgodności.
3. Żądanie sprawdza wersje i możliwości deklarowane przez działający serwer,
   zamiast polegać na lokalnie utworzonym przez klienta wyniku wykrywania.

</details>

Aby poćwiczyć, wykonaj [opcjonalne ćwiczenie z CSV](samples/python/README.md), a następnie
wypróbuj ulepszenie w [Rozszerz narzędzie](#extend-the-tool). Jeśli udostępnisz
zmianę, przestrzegaj zasad współtworzenia obowiązujących w danym projekcie.

## Dodatkowe materiały

- [Python SDK `v2.3.0` kod źródłowy](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Przewodnik współtworzenia Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Projekty społeczności MCP](https://github.com/topics/model-context-protocol)

## Co dalej

Poprzednia: [Zaawansowane zagadnienia](../05-AdvancedTopics/README.md) |
Opcjonalne ćwiczenie: [Przykład z lokalnym plikiem CSV](samples/python/README.md) |
Następna: [Wnioski z wczesnego wdrożenia](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->