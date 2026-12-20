# Praktyczna implementacja

[![Twórz, testuj i wdrażaj aplikacje MCP](../../../translated_images/pl/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Użyj poniższego wersjonowanego kodu źródłowego, jeśli na filmie pokazano starszą składnię SDK.

Ten rozdział pokazuje, jak przekształcić koncepcje MCP w działające narzędzia, zasoby, prompty oraz
klientów. Zacznij od lokalnego przykładu, sprawdź jego działanie w ramach protokołu, a następnie
rozważ dodatkowe zabezpieczenia wymagane przy wdrożeniu zdalnym.

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** średnio zaawansowany. **Szacowany czas ćwiczeń:** 60–120 minut,
bez uwzględnienia konfiguracji, pobierania plików i udostępniania zasobów w chmurze.

## Zanim zaczniesz

Najpierw ukończ lekcje [testowania](../03-GettingStarted/08-testing/README.md) i
[wdrażania](../03-GettingStarted/09-deployment/README.md) .
Powinieneś umieć uruchomić lokalny serwer, użyć klienta do wywołania narzędzia i
wyjaśnić, dlaczego dostęp zdalny wymaga uwierzytelniania i autoryzacji. Wybierz
jeden język, który znasz; nie musisz instalować każdego środowiska uruchomieniowego.

Zestaw **SDK** (zestaw do tworzenia oprogramowania) to zbiór bibliotek służących do tworzenia
oprogramowania. **stdio** (standardowe wejście/wyjście) umożliwia klientowi wymianę komunikatów
z uruchomionym przez niego procesem. Mechanizm **cache** przechowuje wynik, który może zostać ponownie użyty;
metadane pamięci podręcznej informują klienta, czy i jak długo może ponownie użyć wyniku. Brama
**gateway** znajduje się między klientem a serwerem i może sprawdzać lub kierować żądania
sieciowe.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Implementować funkcje MCP za pomocą oficjalnego SDK.
- Debugować i testować rzeczywiste interakcje klienta z serwerem.
- Tworzyć wielokrotnego użytku narzędzia, zasoby i prompty.
- Projektować przepływ pracy łączący kilka narzędzi.
- Wyjaśniać stronicowanie, obsługę błędów i ograniczenia wdrożeń zdalnych.

## Ćwiczenie: wybierz jeden przykład

1. Wybierz jeden wiersz i wykonaj opisane w nim instrukcje konfiguracji i testowania. Python to
   dobry punkt wyjścia, jeśli chcesz zobaczyć razem serwer i klienta.
2. Znajdź jedno zarejestrowane narzędzie i prześledź jego dane wejściowe w wywołaniu klienta
   oraz wyniku. Następnie znajdź zasób lub prompt, jeśli dany przykład go udostępnia.
3. Uruchom test nieprawidłowych danych wejściowych w testach przykładu. Ustal, czy
   błąd wynika z walidacji, działania narzędzia czy problemu z połączeniem.
4. Wróć tutaj, aby wykonać ćwiczenie i sprawdzić swoją wiedzę w teście poniżej.

Pliki README przykładów zawierają polecenia PowerShell; uruchamiaj je z podanych
katalogów. Konfiguracja i zależności różnią się w zależności od języka.

| Przykład | Docelowe SDK | Docelowe środowisko uruchomieniowe | Zakres |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | SDK .NET `10.0.404` | Serwer HTTP i lokalna orkiestracja Aspire |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`i Spring AI `2.1.0` | JDK `25.0.5.1+2`i Maven `3.9.16` | Integracja Spring i granice dostawców |
| [JavaScript](samples/javascript/README.md) | Modułowy serwer/klient `2.4.0` | Node.js `26.14.0` | Narzędzie uzupełniania, szablon zasobu, zdarzenia |
| [TypeScript](samples/typescript/README.md) | Modułowy serwer/klient `2.4.0` | Node.js `26.14.0` | Typowany odpowiednik i wspólne testy protokołu |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Narzędzia, zasoby, prompty, kompletny klient |
| [Stronicowanie](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Ograniczone strony katalogu i zweryfikowane kursory |
| [Buforowanie](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` i `cacheScope` wskazówki, tryby buforowania, współdzielone magazyny |

Są to cele weryfikacji, a nie gwarancja, że każdy zewnętrzny host lub
usługa obsługuje tę wersję. Wersje wydań SDK i wersje protokołu to
różne numery wersji. Postępuj zgodnie z konfiguracją i dowodami podanymi w każdym przykładzie.

Narzędzia uzupełniania Node i Python korzystają z `demo-model` oraz symulowanych odpowiedzi.
Nie łączą się z dostawcą ani nie dowodzą rzeczywistej jakości modelu, opóźnień czy
zużycia tokenów. Testy, w stosownych przypadkach, wykorzystują wstrzyknięte granice dostawcy; wywołania do chmury na żywo
należy sprawdzać osobno.

Oficjalne materiały:

- [Przegląd SDK](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Aktualna specyfikacja](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementowanie podstawowych elementów serwera

**Zasoby** udostępniają kontekst za pośrednictwem URI. Wyświetl listę zasobów lub szablonów zasobów,
a następnie odczytaj określony URI. Przykład w Pythonie udostępnia `models://` oraz
`greeting://{name}` szablon. Dostęp do zasobów nadal wymaga autoryzacji, jeśli
dane nie są publiczne.

**Prompty** dostarczają wielokrotnego użytku komunikaty, które aplikacja może przekazać
modelowi. Pythonowy `review_code` prompt umieszcza podany kod w żądaniu
przeglądu; sam nie uruchamia kodu ani nie przeprowadza przeglądu.

**Narzędzia** udostępniają wywoływane operacje ze schematami danych wejściowych. Model może zaproponować
wywołanie, ale host kontroluje wykonanie, zgodę użytkownika i dostęp. Weryfikuj
argumenty, autoryzuj żądaną operację i w razie
błędu zwracaj widoczny komunikat. Sama walidacja schematu nie autoryzuje działania.

Zapoznaj się z podłączonym kodem źródłowym zamiast kopiować starsze `.tool(...)`, inicjalizację
ani fragmenty wywołań zwrotnych z serwera do klienta. Przykłady Node używają modułowej rejestracji SDK
i nowoczesnego punktu wejścia `serveStdio` . Klient Python przypina
wersję i jawnie wysyła żądania wykrywania, unikając syntetycznej pamięci podręcznej wykrywania przypiętej wersji w SDK.
(

## Testowanie działania protokołu

Nowoczesny protokół nie używa `initialize`,
`notifications/initialized`ani `Mcp-Session-Id`. Każde żądanie zawiera jego
wersję i metadane klienta. Serwery implementują `server/discover`oraz zwracają
metadane serwera i odrzucają nieobsługiwane wersje.

Testy uruchamiają rzeczywistych klientów i serwery. Niektóre wymieniają komunikaty między
procesami za pośrednictwem stdio; inne wysyłają żądania HTTP na adres pętli zwrotnej, który
jest dostępny tylko na twoim komputerze. Niektóre testy sprawdzają również oryginalne komunikaty,
w tym typ wyniku i metadane pamięci podręcznej, a nie tylko sformatowany widok Inspector.
wyświetlający sformatowane dane.

Wspólny zestaw testów Node instaluje obie wersje językowe, kompiluje TypeScript
i uruchamia się raz z poziomu JavaScript. Zestaw testów Python uruchamia też programy do stronicowania
i buforowania. Dokładne polecenia znajdziesz w plikach README.

W serwerach stdio nie zapisuj logów na stdout. Przed ponowieniem spróbuj zdiagnozować błąd;
ponowienie zapisu bez klucza operacji aplikacji i uzgodnienia stanu może
powtórzyć jego skutek uboczny. Klucz operacji to identyfikator, którego aplikacja
używa do rozpoznawania ponowień tego samego zapisu; serwer musi go sprawdzać i zapisywać,
aby to zabezpieczenie działało. Uzgodnienie stanu oznacza sprawdzenie, czy zapis już
został wykonany, zanim zdecydujesz, co zrobić dalej. W przypadku większych
list użyj [ćwiczenia ze stronicowania](pagination/README.md).

## Konfiguracja Inspector CLI

Inspector to opcjonalne narzędzie do wysyłania żądań do serwera MCP;
testy przykładów go nie wymagają. Postępuj zgodnie z [instrukcjami kompilacji ze źródeł](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
aby skompilować Inspector `2.18.0`, a następnie ustaw ścieżkę CLI w PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Wróć do katalogu wybranego przykładu i uruchom udokumentowane polecenia CLI.
Zawsze podawaj `--protocol-era modern`: polecenia ad hoc domyślnie używają
starszego trybu. `--connect-timeout 15000` Wartość podaje się w milisekundach. Użyj jednej zmiennej
`--tool-arg` opcji dla kilku `key=value` argumentów.

To kompiluje CLI, a nie interaktywną aplikację internetową. Używaj wyłącznie
niewrażliwych danych przykładowych i sprawdź zależności przed użyciem prywatnych danych.

## Zabezpiecz wdrożenie zdalne

Lokalne przykłady stdio polegają na zaufanym uruchamianiu procesów. Umieszczenie jednego z nich za
nasłuchem sieciowym nie zapewnia automatycznie uwierzytelniania ani autoryzacji.
W przypadku Streamable HTTP każde żądanie musi zawierać zgodne `Mcp-Method` oraz, jeśli
są wymagane, `Mcp-Name` nagłówki. Brama musi zachować treść żądania i wymagane
metadane, weryfikować lub przekazywać odpowiednie wyzwanie uwierzytelniające i
nie przywracać usuniętego identyfikatora sesji ani starszego `/sse` mechanizmu.

Azure API Management to przykład bramy. Może stosować zasady i
ograniczać częstotliwość żądań, ale serwer nadal musi sprawdzać, czy token został wystawiony
dla niego i czy wywołujący może wykonać żądaną operację. Nie przekazuj
bezpośrednio do usługi podrzędnej tokenu przeznaczonego dla innego zasobu.
Usuwaj dane uwierzytelniające i wrażliwe treści żądań z logów.

Wykonaj to ćwiczenie dotyczące wdrożenia po pomyślnym przejściu lokalnego przykładu:

1. Wybierz przykład HTTP i zapisz jego rzeczywisty port, punkt końcowy oraz środowisko uruchomieniowe.
2. Spakuj aktualny kod źródłowy, a nie starszy zewnętrzny szablon, który uznano za zgodny
   z protokołem. Przechowuj sekrety w magazynie sekretów platformy.
3. Skonfiguruj HTTPS i autoryzację przed udostępnieniem publicznego dostępu. Sprawdź, czy
   token jest przeznaczony dla tego serwera i zapewnia tylko uprawnienia, których
   potrzebuje wywołujący.
4. Skonfiguruj obsługę nagłówków żądań bramy/oraz ograniczenia rozmiaru żądań,
   czasu wykonania i częstotliwości.
5. Używając rzeczywistego klienta SDK, sprawdź wykrywanie i dozwoloną operację za pośrednictwem
   bramy. Sprawdź również, czy brak tokenu, niewłaściwi odbiorcy, niewystarczające
   uprawnienia i sprzeczne nagłówki nazwy/metody powodują błąd.
6. Przetestuj sprzątanie zasobów, rotację danych uwierzytelniających i monitorowanie, nie zapisując
   tokenów ani surowych prywatnych treści w logach.

Lokalne przykłady nie konfigurują zdalnego wdrożenia, dostawcy tożsamości
ani zasad bramy. Sprawdź każdy z tych elementów osobno przed udostępnieniem usługi.
Udostępnianie zasobów może wiązać się z kosztami; użyj subskrypcji testowej i usuń
zasoby po zakończeniu.

Przed wdrożeniem zapoznaj się ze [specyfikacją autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
oraz [lekcjami dotyczącymi bezpieczeństwa](../02-Security/README.md) .

## Ćwiczenie

Zaprojektuj przepływ pracy dla problemu z twojej dziedziny:

1. Wskaż trzy lub cztery przydatne operacje i wymagane uprawnienia.
2. Narysuj interakcje między hostem, dostawcą modelu, klientem MCP i serwerem.
3. Zaimplementuj jedną operację, korzystając z rzeczywistego wzorca SDK w działającym przykładzie.
4. Dodaj prompt opisujący sposób użycia bez przyznawania dodatkowych uprawnień.
5. Przetestuj pomyślne wykonanie, nieprawidłowe dane wejściowe, odmowę i ponowione żądanie.
6. Zdecyduj, który stan wymaga jawnego uchwytu, terminu wygaśnięcia lub klucza operacji.

## Sprawdź swoją wiedzę

1. Czym różni się narzędzie od zasobu i promptu?
2. Dlaczego sama walidacja schematu nie autoryzuje wywołania narzędzia?
3. Co klient musi zrobić z kursorem stronicowania?

**Sprawdź:** Narzędzie wykonuje operację, zasób dostarcza kontekst, a
prompt dostarcza wielokrotnego użytku komunikaty. Autoryzacja osobno określa, czy
wywołujący może wykonać operację. Przekazuj kursor bez zmian, dopóki
serwer nie zwróci pustego kursora następnej strony.

## Podsumowanie i dalsze kroki

Prześledziłeś lokalną operację MCP i zastanowiłeś się, co zmienia się na granicy
sieci. Kontynuuj od [stronicowania](pagination/README.md) i
[buforowania](caching/README.md) w ramach dodatkowych ćwiczeń poświęconych tym zagadnieniom, a następnie zastosuj to, czego
się nauczysz, w
[najlepszych praktykach](../08-BestPractices/README.md) i
[studiach przypadków](../09-CaseStudy/README.md). Aby zgłębić temat w ramach opcjonalnej ścieżki, zobacz
[zaawansowane zagadnienia](../05-AdvancedTopics/README.md).

**Poprzednia lekcja:** [Wdrażanie serwerów MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->