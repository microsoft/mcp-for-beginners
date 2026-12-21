# Audyt walidacji programu nauczania MCP

> **Historyczna baza odniesienia, 2 grudnia 2026 r.:** Ten częściowy raport zachowuje
> oryginalne migawki audytu i przykładowe wyniki; nie jest raportem o bieżącym
> stanie migracji ani poświadczeniem bezpieczeństwa. Zobacz
> [raport naprawczy](./REMEDIATION_REPORT.md) dotyczący późniejszych zmian, bieżącego zakresu
> weryfikacji i pozostałych przeszkód. Ten raport uzupełniający jest
> dostarczany osobno w [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> jego względny link wymaga scalenia tego PR.
>
> **Korekta, 3 grudnia 2026 r.:** Kontrola przeprowadzona przez audyt koordynujący
> rzeczywistego stanu każdego rekordu wykazała, że oba eksporty zawierające 185 rekordów miały
> **184 otwarte alerty** (21 krytycznych, 45 wysokich, 96 średnich, 22 niskie) oraz jeden średni
> alert, który naprawiono już 23 października, przed tym audytem. Niezależne
> zapytanie stronicowane potwierdziło te stany. Baner informujący o 184 alertach był
> poprawny; 185 zwróconych rekordów nie oznaczało 185 otwartych alertów. Żadnego zamknięcia na żywo
> nie przypisuje się proponowanym poprawkom. Pierwotne liczby poniżej pozostają
> danymi historycznymi, a nie skorygowanymi sumami bieżącego stanu; zobacz
> [raport naprawczy](./REMEDIATION_REPORT.md) zawierający końcowe uzgodnienie.
> Odrzucone alerty Dependabot
> otwarte alerty skanowania kodu i porady dotyczące repozytorium zwróciły po
> zero; te liczby nie potwierdzają zakresu skanowania. Skanowanie sekretów
> zwróciło HTTP 404, a ustawienia zabezpieczeń HTTP 403/404, więc te funkcje
> pozostają **NIEZWERYFIKOWANE**. Poprawki w otwartych PR-ach nie oznaczają zamknięcia aktywnych alertów.

## Podsumowanie dla kierownictwa

**Stan: częściowy; nie jest to poświadczenie bezpieczeństwa.** Ten audyt rozpoczęto od
`main` w dniu `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2 grudnia,
2026. Wygenerowane tłumaczenia i przetłumaczone obrazy zostały wykluczone.
Opisy poprawek odnoszą się do przygotowanych pull requestów, a nie do zmian już
scalonych z `main`.

Bieżąca specyfikacja nadal ma wersję **2026-07-28**. Kilka przetestowanych przykładów
korzysta z tej wersji; osiem testowanych serwerów JavaScript/i TypeScript nadal negocjuje
wersję 2025-11-25. Są to przykłady zgodności ze starszą wersją, a nie implementacje
bieżącego protokołu.

Obie stronicowane migawki GitHub zawierają **185 otwartych alertów Dependabot**.
Nie odrzucono żadnych alertów, nie scalono żadnych pull requestów ani nie
obrócono żadnego sekretu. Skanowanie sekretów było niedostępne; pusta odpowiedź dotycząca alertów skanowania kodu
nie potwierdza, że CodeQL obejmuje repozytorium.

| Ważność | Aktywne przed | Aktywne po | Nowe, poza pierwotnym zakresem, lokalnie | Już rozwiązane w audytowanej gałęzi main | Nadal podatne lub lokalnie niezaktualizowane |
|---|---:|---:|---:|---:|---:|
| Krytyczne | 21 | 21 | 4 | 2 | 15 |
| Wysokie | 45 | 45 | 36 | 0 | 9 |
| Średnie | 97 | 97 | 89 | 1 | 7 |
| Niskie | 22 | 22 | 20 | 0 | 2 |
| Łącznie | 185 | 185 | 149 | 3 | 33 |

Są to **liczby wystąpień alertów**, a nie unikatowych luk. Lokalne
porównania zakresów nie są równoznaczne z rozwiązaniem problemów przez GitHub, świeżym, kompleksowym
skanowaniem porad ani dowodem możliwości wykorzystania luk. Liczby GitHub pozostaną niezmienione, dopóki
opiekunowie nie scalą odpowiednich zmian, a GitHub nie przeliczy alertów.

Ograniczony dostępem raport uzupełniający zawiera 185-wierszowy Rejestr alertów, pierwotne
i końcowe porównania wersji, identyfikatory porad, grupy poprawek, poszczególne
przeszkody oraz pełny wykaz. Surowe, uwierzytelnione eksporty alertów i
zredagowane wyniki skanowania sekretów celowo nie są **przekazywane w tym
publicznym repozytorium**, zgodnie z [SECURITY.md](./SECURITY.md).
Raport uzupełniający i dowody z poleceń zachowano wraz z sesją audytu.

## Baza odniesienia

Oficjalne źródła sprawdzono **2 grudnia 2026 r. (UTC)**. Wersja pakietu nie jest
wersją protokołu, a zapowiedź wydania nie dowodzi, że przykład się kompiluje.

| Komponent | Najnowsza zaobserwowana stabilna wersja | Źródło i zastrzeżenia |
|---|---|---|
| Specyfikacja MCP | 2026-07-28 | [Specyfikacja](https://modelcontextprotocol.io/specification), [wydanie](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [dziennik zmian](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Pełna stronicowana historia wydań nie zawierała nowszego wydania ani RC; wersja 2026-07-28-RC poprzedza wydanie finalne. |
| Python `mcp` | 2.3.0 | [Oficjalne wydanie](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 lub nowszy. |
| Rozdzielony SDK TypeScript | 2.4.0 | [Oficjalne wydanie](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core i server-legacy to osobne pakiety. Wydanie adaptera Node to 2.1.2. |
| Monolityczny SDK TypeScript `@modelcontextprotocol/sdk` | 1.32.2 | [Oficjalne wydanie](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Nie instaluj nieistniejącego monolitycznego SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Oficjalne wydanie](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Wykonanie w środowisku uruchomieniowym pozostaje niezweryfikowane. |
| Java SDK | 2.2.0 | [Oficjalne wydanie](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Oficjalne wydanie](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI i bazowy Java SDK mają różne numery wersji. |
| Rust `rmcp` | 3.12.1 | [Oficjalne wydanie](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Nie występuje | W audytowanych modułach angielskich nie znaleziono śledzonych manifestów zależności Go. |
| MCP Inspector | Wydanie 2.17.0 | [Oficjalne wydanie](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Skonfigurowane lustro npm zgłosiło wersję 2.16.0; zgodność publikacji i wykonanie Inspector 2.17.0 są **NIEZWERYFIKOWANE**. |
| Autoryzacja | 2026-07-28 | [Oficjalne wymagania dotyczące autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Najlepsze praktyki bezpieczeństwa | 2026-07-28 | [Oficjalne wskazówki dotyczące bezpieczeństwa](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Rejestr alertów

Ograniczony dostępem rejestr zawiera jeden wiersz dla każdego aktywnego alertu, w tym źródło,
numer, GHSA/CVE, ważność i podany wynik CVSS, pakiet, ekosystem, manifest,
moduł, zakres podatności, wersję z poprawką, zależność i jej zakres,
PR Dependabot, wiek w dniach UTC, wersje bazowe, końcowe oraz sposób rozstrzygnięcia.
Brakujące pola oznaczono jako **NIEZWERYFIKOWANE**, i nie uzupełniano ich przez wnioskowanie.

Eksport obejmuje wszystkie strony otwartych i odrzuconych alertów Dependabot, otwarte
alerty skanowania kodu oraz porady dotyczące repozytorium. Obie migawki zwróciły:

| Źródło | Zaobserwowany wynik |
|---|---|
| Otwarte alerty Dependabot | 185: 179 npm, 2 pip, 4 Rust |
| Odrzucone alerty Dependabot | 0 |
| Otwarte alerty skanowania kodu | 0; aktywacja skanera i zakres języków niezweryfikowane |
| Otwarte alerty skanowania sekretów | **NIEZWERYFIKOWANE: HTTP 404**, wyłączone lub niedostępne |
| Porady dotyczące bezpieczeństwa repozytorium | 0 |
| Otwarte PR-y Dependabot | 0; brak PR-ów Dependabot do przeglądu lub scalenia |

Trzy aktywne alerty są nieaktualne w odniesieniu do audytowanych `main` plików blokad. W
ograniczonym dostępem dodatku zapisano dokładne dowody i zalecono ponowne obliczenie przed
rozważeniem `inaccurate` odrzucenia. Nie zaliczono ich jako naprawionych tymi poprawkami.
Pozostałe nierozwiązane grupy mają przypisaną rolę odpowiedzialną, wyraźnie wskazaną przeszkodę i
środek zaradczy na czas jej usuwania; repozytorium nie przypisało odpowiedzialności żadnej konkretnej osobie.

### Przygotowane pull requesty

| Zakres | Pull request | Liczba pierwotnych wystąpień alertów, których dotyczy poprawka | Ograniczenia |
|---|---|---:|---|
| Moduł 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Wszystkie 12 testów uwierzytelniania przechodzi; nie oznacza to, że npm audit nie wykrywa problemów. |
| Moduł 03 npm i kalkulatory | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Dwa zastępcze polecenia testowe kończą się niepowodzeniem; czysta instalacja basic-host jest zablokowana; migracja ze starszego SDK jest niepełna. |
| Blokady laboratorium modułu 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Usunięto również dwa osierocone wpisy blokady, które miały już poprawki; zewnętrzne działania Git/na komputerze nie zostały wykonane. |

Użyto natywnego rozwiązywania zależności przez menedżer pakietów. Zachowano istniejące wartości integralności SHA512
dla niezmienionych artefaktów npm. Blokady Pythona zachowują oryginalne
publiczne adresy URL i skróty artefaktów; ich grafy zależności odpowiadają natywnemu `uv`
ponownemu wygenerowaniu. Celowo nie wprowadzono adresów URL rejestru specyficznych dla lustra.
Moduł 04 nie ma zmian zależności netto: próba aktualizacji nie rozwiązała
pozostałych alertów.

## Wykaz

Statyczny wykaz obejmuje **77 potencjalnych katalogów głównych próbek/laboratoryjnych** oraz **46
manifesty zależności** z modułów od 00 do 12. Niektóre katalogi główne zawierają lekcje zbiorcze
lub laboratoria z osadzonym kodem; nie oznacza to, że istnieje 77 niezależnie uruchamialnych
aplikacji ani że wyliczono wszystkie fragmenty kodu w blokach.

<!-- audit:inventory-summary -->

| Wykryty typ | Potencjalne katalogi główne |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/osadzone fragmenty kodu | 16 |
| Notatnik | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Ograniczony dostępem wykaz zawiera wymagane pola dla każdego katalogu głównego: moduł, ścieżkę,
język, zadeklarowane środowisko uruchomieniowe, deklarację MCP SDK i rozwiązaną wersję, jeśli
są dostępne, wspomniane i zaobserwowane wersje protokołu, sygnały dotyczące transportu, stan
przeglądu uwierzytelniania, wykrywanie testów, stan przeglądu kroków uruchomienia w pliku README/oraz liczbę alertów według ważności. Dopasowania słów kluczowych nie są dowodem poprawnej autoryzacji
ani działania transportu.
—

### Przypięte wersje i decyzje dotyczące zgodności

- Bieżące, modularne pakiety TypeScript w przykładzie uwierzytelniania rozwiązują zależność do SDK 2.4.0;
  zakresy w jego manifeście są zgodne z tą stabilną linią wersji.
- Przetestowane przykłady monolitycznego SDK 1.x pozostają starszą wersją. Zachowaj ich oznaczenia, dopóki
  importy, API, manifesty, klienci i testy protokołu nie zostaną zmigrowane wspólnie; samo
  pomyślne kompilowanie TypeScript nie wystarcza.
- Przykład studium przypadku w Pythonie `<2` ogranicza maksymalną wersję, aby chronić zgodność z Chainlit/i Semantic Kernel
  . Świeże rozwiązanie zależności z ograniczeniami zakończyło się powodzeniem `pip-audit`. Usunięcie
  ograniczenia bez przetestowania integracji jest **NIEZWERYFIKOWANE**.
- Deklaracje Rust `rmcp` w wersji 2.1.0 pozostają w tyle za stabilną wersją 3.12.1. Przykłady Java korzystające ze Spring
  AI 2.0.2 pozostają w tyle za wersją 2.1.0. Weryfikacja zgodności i naprawy przy tych ograniczeniach
  wymagają brakujących łańcuchów narzędzi; nie zastosowano nieprzetestowanej aktualizacji głównej wersji.
- Deklaracje C# w wersji 2.4.0 odpowiadają zaobserwowanej bazowej wersji SDK, ale przywracanie pakietów,
  kompilacje, testy i wykonanie protokołu pozostają **NIEZWERYFIKOWANE**.
- Zależności Inspector obejmują starsze komponenty SDK oraz komponenty w wersjach przedpremierowych. Rozbieżność
  między lustrami uniemożliwia stwierdzenie, że zainstalowano najnowszą wersję Inspector.

Ograniczony dostępem dodatek zawiera indeks przypiętych wersji według wierszy źródłowych i uzasadnienia decyzji.
Wzmianki w tekście nie są automatycznie uznawane za egzekwowane ograniczenia zależności.

## Zgodność ze specyfikacją

Poniższe oceny dotyczą **przytoczonych dowodów**, a nie każdego wystąpienia w
repozytorium. Poprawność dokumentacji to nie to samo co zgodność działania w środowisku uruchomieniowym.

<!-- audit:conformance -->

| Wymaganie | Ocena | Plik/dowody z wierszy | Zastrzeżenia |
|---|---|---|---|
| Bezstanowy rdzeń i metadane żądań | Poprawnie opisane w przewodniku; starszy kod pozostaje | `01-CoreConcepts/mcp-2026-07-28.md:73` | Siedem nowoczesnych testów wykrywania w Pythonie zakończyło się powodzeniem; osiem testowanych celów JS/i TS nadal używa uzgadniania starszej wersji. |
| Wykrywanie i błędy wersji | Poprawnie opisane w przewodniku i przetestowanym nowoczesnym podzbiorze | `01-CoreConcepts/mcp-2026-07-28.md:73` | Siedem celów odrzuciło nieobsługiwaną wersję z kodem -32022. |
| Nagłówki routingu i usunięte żądanie GET/wznawialność | Poprawnie opisane w przewodniku; inne przykłady HTTP NIEZWERYFIKOWANE | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Testy HTTP uwierzytelniania przechodzą; brak potwierdzenia zgodności HTTP w całym repozytorium. |
| Żądania i odpowiedzi wejściowe MRTR | Błędny przykład poprawiono | `01-CoreConcepts/mcp-2026-07-28.md:106` | Przykład używa teraz metody/params i schematu obiektu; InputRequiredResult zweryfikowano względem typów MCP 2.3.0. |
| Wymagane resultType | Dodano brakujące objaśnienie; przetestowany podzbiór jest poprawny | `01-CoreConcepts/mcp-2026-07-28.md:135` | Wszystkie zaobserwowane odpowiedzi pomyślnych nowoczesnych testów kontrolnych zawierają complete. |
| Usunięte ping i/setLevel | Dodano brakujące objaśnienie | `01-CoreConcepts/mcp-2026-07-28.md:151` | Udokumentowano poziom logowania dla każdego żądania; nie przeprowadzono wyczerpujących testów braku tych metod. |
| Zadania i rozszerzenia | Poprawnie opisane w przewodniku; skorygowano oznaczenia w przewodniku do nauki | `01-CoreConcepts/mcp-2026-07-28.md:170` | Nie wykonano w pełni integracji eksperymentalnych z Tasks. |
| Pola pamięci podręcznej i deterministyczne listy | Poprawiono niepełne objaśnienie; zaobserwowano w przetestowanym podzbiorze | `01-CoreConcepts/mcp-2026-07-28.md:144` | Sprawdzono nowoczesne odpowiedzi testów kontrolnych obsługujące pamięć podręczną; wielokrotne listy narzędzi zachowały kolejność w ramach każdego procesu. |
| Błąd brakującego zasobu -32602 | Poprawnie opisane w przewodniku; pokrycie błędów w środowisku uruchomieniowym NIEZWERYFIKOWANE | `01-CoreConcepts/mcp-2026-07-28.md:225` | Nie twierdzimy, że przetestowano gałąź obsługi brakującego zasobu na każdym serwerze. |
| 3.14 Próbkowanie | Prawidłowa informacja o wycofaniu i zamiennik | `03-GettingStarted/14-sampling/README.md:4` | Wywołania zamiennika opartego na dostawcy mają status UNVERIFIED bez danych uwierzytelniających. |
| 5.4 Korzenie | Prawidłowa informacja o wycofaniu i zamiennik | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Wyraźnie zaznaczono, że korzenie nie są mechanizmem kontroli dostępu. |
| 5.6 Próbkowanie | Prawidłowa informacja o wycofaniu i zamiennik | `05-AdvancedTopics/mcp-sampling/README.md:4` | Dostrajanie/przykłady dostawcy nie zostały wyczerpująco wykonane. |
| Jawne uchwyty między wywołaniami | Poprawiono w przewodniku; dodano wyjaśnienie dotyczące autoryzacji | `01-CoreConcepts/mcp-2026-07-28.md:93` | Udokumentowano powiązanie z wywołującym, autoryzację poszczególnych operacji, wygaśnięcie i cofnięcie. |
| Host/klient/serwer/terminologia modelu | Poprawiono w próbkowanych definicjach podstawowych; globalny przegląd UNVERIFIED | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Host tworzy komponenty klienta; intencja modelu sama w sobie nie stanowi implementacji transportu MCP. |

<!-- /audit:conformance -->

Siedem celów dla Pythona zaakceptowało wykrywanie z 2026-07-28 i odrzuciło nieobsługiwaną
wersję z `-32022`osiem celów JavaScript/i TypeScript uzgodniło starszą
równoważną wersję. Powtarzane `tools/list` żądania miały stabilną kolejność w obrębie
każdego testowanego procesu. Nie dowodzi to kolejności między instancjami ani obsługi wszystkich
scenariuszy zestawu testów zgodności.

## Wyniki próbek

**PASS** poniżej oznacza, że wskazany test zakończył się powodzeniem, a nie że każdy żądany
scenariusz od początku do końca zakończył się powodzeniem. **FIXED** oznacza odtworzoną i poprawioną
wadę. **FAIL** oznacza, że wykonany test zakończył się niepowodzeniem. **BLOCKED** oznacza, że wymagana
weryfikacja jest niepełna. Poniżej znajduje się pełna macierz dla poszczególnych korzeni.

<!-- audit:sample-results -->

| Korzeń | Wykonane testy | Stan | Zastrzeżenia |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm bundle PASS | BLOCKED | Testy kompilacji/instalacji zakończyły się powodzeniem; pełna/weryfikacja integracji próbek pozostaje niekompletna |
| `03-GettingStarted/01-first-server/solution/dotnet` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/01-first-server/solution/java` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Test stdio zakończył się powodzeniem; nie jest to pełna walidacja/chmurowego/HTTP na podstawie README |
| `03-GettingStarted/01-first-server/solution/rust` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/01-first-server/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Test stdio zakończył się powodzeniem; nie jest to pełna walidacja/chmurowego/HTTP na podstawie README |
| `03-GettingStarted/02-client` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/02-client/solution/dotnet` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/02-client/solution/java` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/02-client/solution/python` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/02-client/solution/rust` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/02-client/solution/server` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/02-client/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Test stdio zakończył się powodzeniem; nie jest to pełna walidacja/chmurowego/HTTP na podstawie README |
| `03-GettingStarted/03-llm-client/solution/dotnet` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/03-llm-client/solution/java` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/03-llm-client/solution/python` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/03-llm-client/solution/rust` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Test stdio zakończył się powodzeniem; nie jest to pełna walidacja/chmurowego/HTTP na podstawie README |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Test stdio zakończył się powodzeniem; nie jest to pełna walidacja/chmurowego/HTTP na podstawie README |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Test stdio zakończył się powodzeniem; nie jest to pełna walidacja/chmurowego/HTTP na podstawie README |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/06-http-streaming/solution/python` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | Test stdio zakończył się powodzeniem; nie jest to pełna walidacja/chmurowego/HTTP na podstawie README |
| `03-GettingStarted/10-advanced/code/typescript` | npm bundle FAIL | FAIL | Kompilacja się powiodła; zadeklarowany test to atrapowy test kończący się niepowodzeniem |
| `03-GettingStarted/11-simple-auth/code/basic/python` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm bundle PASS | BLOCKED | Testy kompilacji/instalacji zakończyły się powodzeniem; pełna weryfikacja próbek/integracji pozostaje niekompletna |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm bundle PASS | BLOCKED | Testy kompilacji/instalacji zakończyły się powodzeniem; pełna weryfikacja próbek/integracji pozostaje niekompletna |
| `03-GettingStarted/11-simple-auth/solution/python` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm bundle PASS | BLOCKED | Testy kompilacji/instalacji zakończyły się powodzeniem; pełna weryfikacja próbek/integracji pozostaje niekompletna |
| `03-GettingStarted/14-sampling/code/python` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/14-sampling/solution/python` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm bundle FAIL | FAIL | Kompilacja się powiodła; zadeklarowany test to atrapowy test kończący się niepowodzeniem |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm bundle FAIL | BLOCKED | Czysta instalacja zablokowana z powodu niedostępnego wymaganego artefaktu z mirroru |
| `03-GettingStarted/samples/csharp/src` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/samples/java/calculator` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/samples/javascript` | npm bundle PASS; stdio PASS (2025-11-25) | FIXED | Poprawiono odtworzony błąd protokołu stdout; test regresji działań arytmetycznych i dzielenia przez zero zakończył się powodzeniem |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28); 2 testy pytest i bezpośrednie testy funkcji/protokołu zakończyły się powodzeniem | PASS | Testy stdio kalkulatora zakończyły się powodzeniem; nie jest to ogólna certyfikacja zgodności |
| `03-GettingStarted/samples/rust` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `03-GettingStarted/samples/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | FIXED | Poprawiono odtworzony błąd protokołu stdout; test regresji działań arytmetycznych i dzielenia przez zero zakończył się powodzeniem |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `04-PracticalImplementation/samples/java/containerapp` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `04-PracticalImplementation/samples/javascript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Test stdio zakończył się powodzeniem; nie jest to pełna walidacja/chmurowego/HTTP na podstawie README |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | Test stdio zakończył się powodzeniem; nie jest to pełna walidacja/chmurowego/HTTP na podstawie README |
| `04-PracticalImplementation/samples/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Test stdio zakończył się powodzeniem; nie jest to pełna walidacja/chmurowego/HTTP na podstawie README |
| `05-AdvancedTopics` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `05-AdvancedTopics/mcp-oauth2-demo` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `05-AdvancedTopics/web-search-mcp` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `08-BestPractices/reliability-sidecars/python` | 6 testów unittest zakończyło się powodzeniem | PASS | Przetestowano udokumentowane ćwiczenie niezawodności lokalnej; nie deklaruje się integracji z usługą hostowaną |
| `09-CaseStudy/docs-mcp/solution/python` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | Test stdio zakończył się powodzeniem; nie jest to pełna walidacja/chmurowego/HTTP na podstawie README |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm bundle PASS | BLOCKED | Testy kompilacji/instalacji zakończyły się powodzeniem; pełna weryfikacja próbek/integracji pozostaje niekompletna |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | Wykrywanie/test makiety pogody zakończył się powodzeniem; celowo nie wywołano zewnętrznych narzędzi Git ani VS Code |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm bundle PASS | BLOCKED | Testy kompilacji/instalacji zakończyły się powodzeniem; pełna weryfikacja próbek/integracji pozostaje niekompletna |
| `11-MCPServerHandsOnLabs/00-Introduction` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `11-MCPServerHandsOnLabs/01-Architecture` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `11-MCPServerHandsOnLabs/02-Security` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `11-MCPServerHandsOnLabs/03-Setup` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `11-MCPServerHandsOnLabs/04-Database` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | UNVERIFIED — środowisko wykonawcze; tylko inwentaryzacja statyczna | BLOCKED | Wymagana konfiguracja od podstaw wyłącznie na podstawie README, testy środowiska/wykonawczego, wywołania narzędzi lub integracje nie zostały w pełni sprawdzone |
| `11-MCPServerHandsOnLabs/06-Tools` | NIEZWERYFIKOWANE działanie środowiska uruchomieniowego; tylko inwentaryzacja statyczna | ZABLOKOWANE | Wymagana czysta konfiguracja wyłącznie na podstawie pliku README, wywołania narzędzi/środowiska uruchomieniowego lub integracje nie zostały w pełni przetestowane |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | NIEZWERYFIKOWANE działanie środowiska uruchomieniowego; tylko inwentaryzacja statyczna | ZABLOKOWANE | Wymagana czysta konfiguracja wyłącznie na podstawie pliku README, wywołania narzędzi/środowiska uruchomieniowego lub integracje nie zostały w pełni przetestowane |
| `11-MCPServerHandsOnLabs/08-Testing` | NIEZWERYFIKOWANE działanie środowiska uruchomieniowego; tylko inwentaryzacja statyczna | ZABLOKOWANE | Wymagana czysta konfiguracja wyłącznie na podstawie pliku README, wywołania narzędzi/środowiska uruchomieniowego lub integracje nie zostały w pełni przetestowane |
| `11-MCPServerHandsOnLabs/09-VS-Code` | NIEZWERYFIKOWANE działanie środowiska uruchomieniowego; tylko inwentaryzacja statyczna | ZABLOKOWANE | Wymagana czysta konfiguracja wyłącznie na podstawie pliku README, wywołania narzędzi/środowiska uruchomieniowego lub integracje nie zostały w pełni przetestowane |
| `11-MCPServerHandsOnLabs/10-Deployment` | NIEZWERYFIKOWANE działanie środowiska uruchomieniowego; tylko inwentaryzacja statyczna | ZABLOKOWANE | Wymagana czysta konfiguracja wyłącznie na podstawie pliku README, wywołania narzędzi/środowiska uruchomieniowego lub integracje nie zostały w pełni przetestowane |
| `11-MCPServerHandsOnLabs/11-Monitoring` | NIEZWERYFIKOWANE działanie środowiska uruchomieniowego; tylko inwentaryzacja statyczna | ZABLOKOWANE | Wymagana czysta konfiguracja wyłącznie na podstawie pliku README, wywołania narzędzi/środowiska uruchomieniowego lub integracje nie zostały w pełni przetestowane |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | NIEZWERYFIKOWANE działanie środowiska uruchomieniowego; tylko inwentaryzacja statyczna | ZABLOKOWANE | Wymagana czysta konfiguracja wyłącznie na podstawie pliku README, wywołania narzędzi/środowiska uruchomieniowego lub integracje nie zostały w pełni przetestowane |

<!-- /audit:sample-results -->

### Polecenia i zaobserwowane wyniki

| Kontrola | Polecenia | Zaobserwowane dowody |
|---|---|---|
| Kontrole projektów npm | W każdym z 17 projektów: `npm ci --ignore-scripts --no-audit --no-fund`, zadeklarowana kompilacja, zadeklarowane testy, jeśli występują | Zaliczyło 14 zestawów poleceń, nie zaliczyły 3. Większość projektów nie ma testów. Skrypty cyklu życia zostały celowo wyłączone, więc nie jest to dosłowne wykonanie każdej procedury konfiguracji opisanej w pliku README. |
| Test regresji kalkulatora | JavaScript `npm test`; TypeScript `npm test` kompiluje, a następnie uruchamia wspólny test | Oba testy zaliczone. Przed poprawką tekst startowy na stdout powodował błąd parsowania JSON. Sprawdzono wszystkie cztery narzędzia arytmetyczne oraz dzielenie przez zero. |
| Uwierzytelnianie TypeScript | `npm run build` oraz `npm test` | Kompilacja i 12 testów zaliczone. Logowanie przez zewnętrznego dostawcę autoryzacji nie zostało przetestowane. |
| Kalkulator Python | `python -m pytest -q`; istniejące `test_calculator.py` | Dwa testy pytest i bezpośrednie kontrole funkcji/protokołu zaliczone. |
| Moduł pomocniczy niezawodności | `python -m unittest discover` w przykładowym katalogu | Zaliczyło sześć testów, w tym przypadki błędów/restartu/i współbieżności. |
| Test dymny protokołu Stdio | Lokalne dla sesji `smoke-stdio.py` uruchamia każdy serwer i wysyła komunikaty JSON-RPC | 14 ZALICZONYCH, 1 ZABLOKOWANY. Przetestowano wykrywanie lub starszą inicjalizację, ponowne wyświetlanie listy narzędzi, sprawdzone bezpieczne wywołania narzędzi, udostępnione zasoby/szablony i podpowiedzi. Sprawdzono wymagane nowoczesne pola `resultType` oraz pamięci podręcznej. |
| Składnia Pythona | Przeanalizuj składnię wszystkich śledzonych angielskich plików Pythona za pomocą `ast.parse` | Przeanalizowano składnię 39 plików. Nie potwierdza to poprawności działania. |
| Przywrócenie blokad środowiska laboratoryjnego | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Przywrócono oba końcowe kanoniczne pliki blokad; po 38 pakietów w każdym. Kontrole dymne użyły dokładnie tych środowisk laboratoryjnych. |

Zaawansowane projekty TypeScript i MCP Apps my-app kompilują się, ale zadeklarowane w nich
skrypty testowe to niezaimplementowane atrapowe placeholdery. Nie można ukończyć czystej instalacji basic-host,
ponieważ skonfigurowany mirror zwraca 404 dla wymaganego artefaktu.
Nie należy po cichu usuwać tych błędów ani twierdzić, że próbki zostały w pełni przetestowane.

Do odizolowanych narzędzi audytowych użyto Node 24.23.0 i Python 3.13.14. Na hoście
było środowisko uruchomieniowe .NET, ale nie zestaw SDK .NET, a także brakowało łańcucha narzędzi/Maven dla Javy i/Cargo dla Rusta.
Te kompilacje, testy, natywne skanery i kontrole protokołu na żywo są **NIEZWERYFIKOWANE**.
Nie wprowadzono globalnych zmian środowiska uruchomieniowego na współdzielonym komputerze.

Kod zależny od chmury, wycofanie modeli/dostępność wdrożeń, konfiguracja Azure,
aktywne przepływy OAuth z dostawcami, izolacja RLS bazy danych, interakcje z VS Code
oraz zachowanie HTTP poza testami uwierzytelniania pozostają **NIEZWERYFIKOWANE**.
Nie podano poświadczeń. Nie należy zakładać, że aliasy wdrożeniowe są
kanonicznymi identyfikatorami modeli. Nie skompilowano ani nie porównano z implementacją każdego fragmentu z README,
ani nie dodano brakujących testów dymnych we wszystkich laboratoriach.

## Ustalenia dotyczące bezpieczeństwa

### Przegląd treści

W [źródłowym przewodniku po bezpieczeństwie](./02-Security/mcp-security-best-practices.md)
omówiono już walidację odbiorcy tokenu, brak przekazywania dalej, uchwyty powiązane z wywołującym,
najmniejsze uprawnienia, granice danych wejściowych, zmiany definicji narzędzi i zgodę na proxy.
Przykład [uwierzytelniania](./02-Security/samples/cimd-dcr-auth/README.md) rozróżnia
walidację serwera zasobów od obowiązków serwera/autoryzacji,
preferuje CIMD, opisuje zabezpieczenia PKCE i SSRF oraz zawiera przetestowane testy JWT i
zakresów. Te obserwacje nie stanowią pełnego przeglądu wszystkich fragmentów dotyczących bezpieczeństwa.

<!-- audit:security-coverage -->

| Temat | Ocena | Plik/dowody w postaci numerów wierszy |
|---|---|---|
| OAuth 2.1 / PKCE | Uwzględniono w konfiguracji uwierzytelniania; aktywny przepływ dostawcy NIEZWERYFIKOWANY | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadane chronionego zasobu i wskaźniki zasobów | Uwzględniono w wytycznych uwierzytelniania; współdziałanie między dostawcami NIEZWERYFIKOWANE | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Walidacja odbiorcy / brak przekazywania dalej | Uwzględniono; testy/zakresów JWT zaliczone w przykładzie uwierzytelniania | `02-Security/mcp-security-best-practices.md:42` |
| Walidacja wystawcy RFC 9207 | Poprawiono warunkową regułę braku wystawcy; przepływ klienta w przeglądarce NIEZWERYFIKOWANY | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| Preferowane CIMD / DCR przestarzałe | Uwzględniono; przetestowano klasyfikację mechanizmu | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Problem zdezorientowanego zastępcy | Uwzględniono; pełna implementacja proxy NIEZWERYFIKOWANA | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Opisano jako obowiązek serwera autoryzacji; zakres implementacji NIEZWERYFIKOWANY | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Przejęcie sesji i uchwytu | Uwzględniono dla uchwytów; wszystkie zachowane starsze sesje NIEZWERYFIKOWANE | `02-Security/mcp-security-best-practices.md:56` |
| Wstrzykiwanie poleceń do promptu, zatruwanie i rug pulls | Granice/uwzględniono kontrolę zmian metadanych; skuteczność NIEZWERYFIKOWANA | `02-Security/mcp-security-best-practices.md:76` |
| Najmniejsze uprawnienia i walidacja danych wejściowych | Uwzględniono; nie dowodzi to, że egzekwują je wszystkie osadzone przykłady | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / przekazywanie DNS | NIEZWERYFIKOWANE we wszystkich przykładach HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Obsługa sekretów i tokenów/rejestrowanie PII | Częściowe pokrycie skanerem; historia i wszystkie ścieżki rejestrowania NIEZWERYFIKOWANE | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID i RLS bazy danych | Przejrzano wybrane fragmenty; izolacja dzierżawców i aktywny przepływ tożsamości NIEZWERYFIKOWANE | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Poprawiony tekst edukacyjny wyjaśnia warunkowe odrzucanie przy braku`iss` wystawcy,
stan MRTR chroniony integralnością oraz autoryzację przy każdej operacji na uchwycie.
Baza danych, zaawansowane OAuth, Entra ID i inne duże osadzone przykłady
nadal wymagają uruchomienia i semantycznego przeglądu wiersz po wierszu. Nie twierdzimy, że
cała obsługa autoryzacji, powłoki, SQL, ścieżek plików, Origin, rejestrowania tokenów ani PII
jest bezpieczna.

### Zakres przeglądu kodu

Pomocnicze narzędzie do przeglądu bezpieczeństwa dostępne w tym środowisku przyjmowało wyłącznie zmienione
pliki i odmówiło przeglądu stanu bazowego, gdy początkowa różnica była pusta. Dlatego
jego odpowiedź o pustej różnicy **nie jest** oceną podatności stanu bazowego.
Nie stwierdzono tu niezależnie potwierdzonej nowej podatności w kodzie źródłowym stanu bazowego.

| # | Poziom istotności | Plik | Wiersze | Podatność | Pewność |
|---|----------|------|-------|---------------|------------|

Pusta tabela odzwierciedla **niepełny przegląd stanu bazowego,**, a nie zerowe ryzyko w repozytorium.
Znane alerty dotyczące zależności są w całości wyszczególnione w ograniczonym rejestrze alertów.
Potencjalnie wrażliwe ustalenia dotyczące kodu źródłowego należy zgłaszać do MSRC, a nie jako publiczne zgłoszenia.

### Skanery zależności i sekretów

| Skaner | Wynik | Ograniczenia zakresu |
|---|---|---|
| `npm audit --package-lock-only --json` | Podjęto próbę dla wszystkich 17 manifestów npm; w większości zablokowane przez HTTP 429 w skonfigurowanej usłudze audytowej | Późniejszy pomyślny audyt projektu uwierzytelniania nadal zgłasza nierozwiązany znany alert. Bezpośredni dostęp do rejestru nie powiódł się z powodu błędu TLS. Niepowodzenie nie oznacza braku podatności; zakres wykrywania nowych alertów pozostaje niezweryfikowany. |
| `pip-audit` | Brak znanych podatności we wszystkich pięciu plikach manifestu Pythona/sprawdzono cele rozwiązywania zależności | Środowisko kalkulatora, zaawansowane wymagania, ograniczone wymagania studium przypadku oraz oba dokładne zamrożone środowiska laboratoryjne. Początkowo nieaktualne narzędzie pip zaktualizowano w odizolowanym środowisku i ponownie przeprowadzono audyt. Są to nowe rozstrzygnięcia zależności lub kontrole dokładnych środowisk, zgodnie z opisem, a nie skan wszystkich historycznych plików blokad. |
| Natywne skanowanie NuGet | **NIEZWERYFIKOWANE** | `dotnet list package --vulnerable --include-transitive` wymaga brakującego zestawu SDK. |
| OWASP dependency-check | **NIEZWERYFIKOWANE** | Narzędzia/Java i Maven są niedostępne. |
| `cargo audit` | **NIEZWERYFIKOWANE** | Narzędzia/Rust i Cargo są niedostępne. Udokumentowano cztery alerty Rusta. |
| `govulncheck` | Nie dotyczy | Nie wykryto manifestów Go. |
| Gitleaks 8.30.1 | Trzy zredagowane kandydaty w drzewie roboczym | Prywatna weryfikacja wskazała jedno podstawienie powłoki niebędące sekretem oraz dwa wygasłe dokumentacyjne tokeny JWT. Ważność podpisów i aktualna akceptacja tych tokenów pozostają niezweryfikowane; żaden z nich nie został potwierdzony jako aktywne poświadczenie. Wykluczono wygenerowane tłumaczenia, zależności i kompilacje. Nie skanowano historii Git. |

Ukończone skany uzupełniające nie wykazały nowych potwierdzonych alertów dotyczących aplikacji poza aktywnym rejestrem
alertów. Niekompletne skany natywne oznaczają, że nie stanowi to
dowodu, że GitHub wykrył wszystkie problemy. Jeśli kandydat jest prawdziwym poświadczeniem, należy uznać
je za przejęte: właściciel musi je natychmiast zmienić i zdecydować o przepisaniu historii.
Nie kopiuj wartości tokenów do zgłoszeń, PR-ów ani tego raportu.

### Ustawienia bezpieczeństwa repozytorium

Sprawdzono ustawienia; żadnego nie zmieniono.

| Ustawienie | Obserwacja | Zalecane działanie |
|---|---|---|
| Alerty Dependabot | Działający dostęp do odczytu 185 aktywnych alertów; punkt końcowy ustawień zwrócił HTTP 404 | Administrator powinien potwierdzić ustawienia i zezwolić na ponowne obliczenie po scaleniu. |
| Aktualizacje zabezpieczeń | **NIEZWERYFIKOWANE: HTTP 404** | Wymagana weryfikacja przez administratora; brak otwartych PR-ów Dependabot nie dowodzi, że aktualizacje są wyłączone. |
| Aktualizacje wersji | Nie znaleziono śledzonych `.github/dependabot.yml` ani `.yaml` plików | Po przeglądzie przez opiekunów dodaj pokrycie dla każdego katalogu manifestów i ekosystemu. |
| Domyślna konfiguracja CodeQL/języków | **NIEZWERYFIKOWANE: HTTP 403**, wymagana autoryzacja administratora; nie znaleziono śledzonego przepływu pracy CodeQL | Potwierdź rzeczywistą konfigurację i pokrycie obecnych języków. |
| Skanowanie sekretów/ochrona przed wypchnięciem | **NIEZWERYFIKOWANE**: punkt końcowy alertów zwrócił 404, ustawień zabezpieczeń repozytorium brak w odpowiedzi | Administrator musi rozróżnić wyłączone funkcje od niewystarczających uprawnień dostępu. |
| Prywatne zgłaszanie podatności | Interfejs API jawnie zwrócił `enabled: false` | Potwierdź zasady z opiekunami; MSRC jest udokumentowaną ścieżką zgłaszania. Nie włączaj konkurencyjnej ścieżki zgłaszania bez zgody. |

## Problemy z dokumentacją

Narzędzie sprawdzające linki przeanalizowało **158 angielskich plików Markdown,**, znajdując **599 lokalnych
wystąpień linków** oraz **601 unikalnych zewnętrznych adresów docelowych** przed nowym raportem.
Znalazło 583 istniejące ścieżki lokalne i 16 wystąpień brakujących ścieżek. Wśród wyników zewnętrznych
530 było osiągalnych, 34 kandydatów na HTTP 404/zostało potwierdzonych żądaniem GET,
27 odpowiedzi HTTP niezweryfikowanych, 9 błędów sieciowych oraz 1 pominięty przykładowy/lokalny URL.
Błąd 404 wymagający uwierzytelnienia lub zależny od kontekstu nie musi oznaczać, że zasób został wycofany.

<!-- audit:links -->

| Źródło | Cel | Ustalenie |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Brakująca ścieżka (4 wystąpienia) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Brakująca ścieżka (2 wystąpienia) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Brakująca ścieżka (2 wystąpienia) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Brakująca ścieżka (4 wystąpienia) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Brakująca ścieżka (2 wystąpienia) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Brakująca ścieżka (2 wystąpienia) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; zamiennik NIEZWERYFIKOWANY |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; zamiennik NIEZWERYFIKOWANY |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; zamiennik NIEZWERYFIKOWANY |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; zamiennik NIEZWERYFIKOWANY |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; zamiennik NIEZWERYFIKOWANY |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; zamiennik NIEZWERYFIKOWANY |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; zamiennik NIEZWERYFIKOWANY |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; zamiennik NIEZWERYFIKOWANY |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; zamiennik NIEZWERYFIKOWANY |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; zamiennik NIEZWERYFIKOWANY |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; zamiennik NIEZWERYFIKOWANY |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; zamiennik NIEZWERYFIKOWANY |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; zamiennik NIEZWERYFIKOWANY |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; zamiennik NIEZWERYFIKOWANY |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; zamiennik NIEZWERYFIKOWANY |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; zamiennik NIEZWERYFIKOWANY |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; zamiennik NIEZWERYFIKOWANY |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; zamiennik NIEZWERYFIKOWANY |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; zamiennik NIEZWERYFIKOWANY |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; zamiennik NIEZWERYFIKOWANY |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; zamiennik NIEZWERYFIKOWANY |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; zamiennik NIEZWERYFIKOWANY |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; zamiennik NIEZWERYFIKOWANY |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; zamiennik NIEZWERYFIKOWANY |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; zamiennik NIEZWERYFIKOWANY |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; zamiennik NIEZWERYFIKOWANY |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; zamiennik NIEZWERYFIKOWANY |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; zamiennik NIEZWERYFIKOWANY |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; zamiennik NIEZWERYFIKOWANY |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; zamiennik NIEZWERYFIKOWANY |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; zamiennik NIEZWERYFIKOWANY |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; zamiennik NIEZWERYFIKOWANY |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; zamiennik NIEZWERYFIKOWANY |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; zamiennik NIEZWERYFIKOWANY |

<!-- /audit:links -->

Łącza w surowym HTML, kotwice nagłówków, dynamicznie generowane adresy URL oraz adresy URL wewnątrz
ogrodzonych przykładów nie zostały wyczerpująco sprawdzone. Ograniczony zakres dowodów zachowuje
wszystkie mapowania adresów URL/ze źródła. Nie zgadywano adresu URL zamiennika wyłącznie po to, by uciszyć
kontrolę.

Główny plik README i przewodnik po kursie zawierają teraz odnośniki do tego audytu i rozróżniają starsze
przykłady od bieżącej dostępności SDK. Dziennik zmian odnotowuje te korekty.
Pliki README obu kalkulatorów opisują rzeczywisty, starszy protokół, testowanie i wymagania dotyczące
stderr. Pozostałe fragmenty kodu i pełna tabela programu nauczania nie zostały
wyczerpująco uzgodnione ze wszystkimi zmienionymi zależnościami.

PR #1279 podnosi minimalne wymagania dotyczące TypeScript w plikach README serwera pierwszego, klienta i klienta LLM
do Node.js 20, zgodnie z zablokowanym adapterem Hono, zamiast deklarować zgodność
z Node.js 18. Wszystkie zablokowane zakresy wersji Node w tych projektach
akceptują 20.0.0; jest to kontrola metadanych, a nie uruchomienie na Node.js 20.

## Priorytetowe działania naprawcze

| Priorytet | Działanie | Moduł odpowiedzialny/rola | Nakład pracy |
|---|---|---|---|
| Krytyczny | Przejrzeć i scalić trzy ograniczone zakresowo PR-y, a następnie ponownie sprawdzić alerty; nie zakładać, że zostaną automatycznie zamknięte | Opiekunowie modułów 02, 03, 10 | M |
| Krytyczny | Rozwiązać pozostałe grupy alertów i zweryfikować każdą ścieżkę, której dotyczą; blokery znajdują się w ograniczonym rejestrze | Opiekunowie modułów 03, 04, 10 oraz przykładu Rust | L |
| Wysoki | Poufnie ocenić potencjalne sekrety i niedostępne alerty skanowania sekretów; rotować tylko po potwierdzeniu prawdziwych danych uwierzytelniających | Osoba odpowiedzialna za bezpieczeństwo repozytorium, właściciele danych uwierzytelniających | M |
| Wysoki | Ukończyć podstawowy przegląd bezpieczeństwa kodu źródłowego, skanowanie natywnych ekosystemów, kontrole HTTP i chmury,/kontrole bazy danych oraz czyste instalacje opisane wyłącznie w plikach README | Wszyscy opiekunowie przykładów | L |
| Wysoki | Zmigrować starsze przykłady SDK z testami regresji na poziomie protokołu; zachować wyraźne oznaczenia starszych wersji do czasu weryfikacji | Moduły 03, 04, 09, 10 | L |
| Średni | Zastąpić nieskuteczne testy zastępcze i dodać brakujące testy dymne; uzupełnić dowody wykonania dla każdego przykładu | Moduł 03 i pozostałe laboratoria | L |
| Średni | Uzgodnić trzy nieaktualne alerty z grafami zależności gałęzi domyślnej przed ich uzasadnionym odrzuceniem | Administrator bezpieczeństwa repozytorium | S |
| Średni | Potwierdzić ustawienia bezpieczeństwa i dodać obsługę aktualizacji wersji pod nadzorem opiekunów | Administratorzy repozytorium | M |
| Niski | Naprawić potwierdzone lokalne odnośniki i zweryfikować zamienniki dla zewnętrznych kandydatów na błędy 404 | Moduły od 02 do 12 i nawigacja główna | M |
| Niski | Wygenerować ponownie tłumaczenia po scaleniu zatwierdzonych zmian w angielskim źródle | Osoby odpowiedzialne za automatyzację tłumaczeń | S |

## Decyzje wymagające udziału człowieka

- Wyznaczyć osoby odpowiedzialne za nierozwiązane grupy alertów i nieukończone wykonanie
  przykładów; wskazane w tym raporcie role nie są przypisane do konkretnych osób.
- Zdecydować, czy zachować starsze lekcje, czy sfinansować w pełni zweryfikowane migracje SDK.
- Przywrócić dostęp do niedostępnych, załatanych artefaktów lub wybrać wspierane
  zamienniki po przeglądzie zgodności. Nie omijać kontroli certyfikatów.
- Decydować o odrzuceniu alertów dopiero po sprawdzeniu ograniczonych dowodów
  dotyczących ich zastosowania; w tym przypadku nie odrzucono żadnego.
- Jeśli którykolwiek potencjalny sekret okaże się prawdziwy, należy go zmienić i zdecydować, czy trzeba
  przepisać historię. Nie podjęto prób rotacji danych uwierzytelniających ani destrukcyjnych operacji na historii.
- Poprosić administratora o weryfikację niedostępnych ustawień skanera i decyzję, czy
  wyłączone prywatne raportowanie jest zamierzone zgodnie z polityką MSRC.
- Zapewnić zatwierdzone środowiska testowe chmury i/bazy danych oraz dane uwierzytelniające za pośrednictwem
  bezpiecznych kanałów na potrzeby pozostałych walidacji na żywo.

## Dowody i werdykt

Sesja audytu zachowuje opatrzone znacznikami czasu eksporty alertów przed zmianami i po nich, błędy API,/oficjalne metadane wydań, inwentarz i pliki JSON z przypiętymi wersjami,
logi poleceń npm,
`pip-audit` wyniki, dokładne rezultaty kontroli żądań stdio, wyniki kontroli odnośników oraz
zredagowany raport Gitleaks. Poufny dokument towarzyszący odwołuje się do tych artefaktów
bez zatwierdzania danych uwierzytelniających ani surowych, uwierzytelnionych zapisów bezpieczeństwa.

**Aktualny względem najnowszej specyfikacji MCP: częściowo. Czy wszystkie przykłady działają:
nie ustalono. Czy są bezpieczne: nie ustalono.** Stan bazowy jest aktualny, a
konkretne wady materiałów dydaktycznych i kalkulatorów zostały poprawione, ale osiem zaobserwowanych
serwerów nadal korzysta ze starszego protokołu, a znaczny zakres kontroli wykonania/i bezpieczeństwa
pozostaje niezweryfikowany. Ostatnie zapytanie na żywo nadal wykazuje **185 otwartych alertów Dependabot:
21 krytycznych, 45 o wysokim, 97 o średnim i 22 o niskim priorytecie**. Trzy nowe PR-y lokalnie przesuwają 149 pierwotnych
wystąpień alertów poza zgłoszone zakresy; trzy inne alerty na żywo były
już rozwiązane w skontrolowanej gałęzi main, a 33 nadal dotyczą kodu lub pozostają nienaprawione
lokalnie. Liczba alertów skanowania sekretów jest nieznana, a nie zerowa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->