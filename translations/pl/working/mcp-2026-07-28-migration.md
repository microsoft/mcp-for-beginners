# Inwentaryzacja migracji MCP 2026-07-28

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data inwentaryzacji:** 2026-12-04.
**Punkt odniesienia:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Stan:** inwentaryzacji z wynikami migracji warstwy 1, usunięć warstwy 2 i przykładów warstwy 3;
nie jest to certyfikat ukończenia obejmujący całe repozytorium.
Wyniki (migracji) warstwy 1 zapisano w
[Wyniki warstwy 1](#layer-1-outcomes-migration-pr). Faktyczne usunięcia zapisano
w [rejestrze usunięć](#removal-ledger) a
[wyniki warstwy 2](#layer-2-outcomes-removal-pr). Nowe uruchamialne przykłady i
pozostałe luki zapisano w [wynikach warstwy 3](#layer-3-outcomes-feature-pr).

## Zakres i metoda

Przed edycją jakiegokolwiek pliku repozytorium wyliczono wszystkie 13 887 śledzonych ścieżek.
W plikach tekstowych, w tym we wszystkich śledzonych tłumaczeniach, wyszukano wzorce dotyczące
wersji, cyklu życia, Roots, Sampling, Logging, transportu, Tasks i postępu.
Manifesty zależności zinwentaryzowano niezależnie od trafień słów kluczowych.
Inwentaryzacja wykazała 77 manifestów, 160 angielskich wpisów lekcji/przykładowych plików README lub modułów
Markdown, 156 angielskich plików pasujących do starych lub nowych terminów protokołu oraz
2896 pasujących przetłumaczonych plików w 55 katalogach językowych.
Są to liczby plików, a nie liczby nieprawidłowych przykładów.

Wyszukiwanie obejmowało `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, magazyny sesji,
trwałe kierowanie, `roots/list`, `list_roots`, `listRoots`, wywołania zwrotne roots/zmian
powiadomienia, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, subskrypcje zasobów, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, a także postęp od klienta do serwera.
Zbiór rozszerzeń obejmował również notebooki, skrypty, manifesty i pliki blokad.

Większość przykładów została już przeniesiona we wcześniejszych zmianach. Dopasowane słowo nie stanowi
dowodu na używanie starego zachowania protokołu. Na przykład testy negatywne sprawdzają, czy usunięty
nagłówek jest nieobecny; lekcja Apps zawiera zwykłe narzędzie o nazwie `ping`; a Java
używa `initialize` do generatora kluczy. Żaden z tych przypadków nie dotyczy podtrzymywania połączenia protokołu.

## Źródła normatywne i różnice względem żądania

Przeczytaj przed klasyfikacją przykładów:

- [Końcowy dziennik zmian](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Rejestr przestarzałych funkcji](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Wpis na blogu o wersji kandydującej](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Przestarzałe funkcje SDK Python](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Istniejąca lekcja migracji](../01-CoreConcepts/mcp-2026-07-28.md)
- [Końcowe zasady wersjonowania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Końcowe zasady MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Rozszerzenie Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Żądana grupa funkcji | Zweryfikowany stan i konsekwencje implementacyjne |
| --- | --- |
| Uzgadnianie połączenia, nagłówek sesji protokołu, podtrzymywanie połączenia protokołu | Usunięte z nowoczesnego rdzenia; zachowaj testy negatywne i celową dokumentację zgodności, a nie aktywne zalecane użycie. |
| Możliwości Roots, Sampling, Logging | Przestarzałe, ale nieusunięte; najwcześniejsze możliwe usunięcie to rewizja z 2027-07-28 lub późniejsza. Nie wprowadzaj ich w nowych przykładach. |
| Zamiennik Sampling | Rejestr normatywny zaleca bezpośrednie API dostawcy. MRTR zmienia sposób dostarczania nadal przestarzałego ładunku Sampling; nie sprawia, że Sampling staje się aktywną, nieprzestarzałą funkcją. Preferuj istniejące przykłady bezpośredniego użycia dostawcy. |
| Elicitation | Użyj MRTR. Końcowe `inputRequests` wartości zawierają `method` i `params`; nie kopiuj przestarzałego `type`/`schema` formatu z wpisu na blogu o wersji RC. |
| Zamiennik Roots | Użyj jawnych argumentów narzędzia, identyfikatorów URI zasobów lub konfiguracji serwera. Osadzone żądanie Roots to mechanizm zgodności, a nie preferowany nowy projekt. |
| Metadane żądania | Wymagane są wersja protokołu i możliwości klienta; tożsamość klienta jest ZALECANA, a nie OBOWIĄZKOWA. W tych przykładach należy przesyłać tożsamość. Nie jest ona uwierzytelnianiem. |
| Wykrywanie i routing HTTP | Zaimplementuj wykrywanie; odzwierciedlaj metodę i wersję protokołu w nagłówkach HTTP. `Mcp-Name` dotyczy nazwanych operacji, a nie bez wyjątku każdego RPC. |
| Wyniki i wskazówki dotyczące pamięci podręcznej | Zwykłe wyniki rdzenia używają `complete`; MRTR używa `input_required`. Wyniki zakończonych operacji wykrywania, które można buforować,/list/read wymagają `ttlMs` i `cacheScope`; nie każdy wynik można buforować. |
| Tasks | Rozszerzenie wprowadza `resultType: "task"`. Zachowaj je, zamiast wymuszać, by każda odpowiedź miała `complete`. Użyj get/update/cancel; usunięte operacje wynikowe list/nie są zamiennikami. |
| Powiadomienia i strumieniowanie | W przypadku zmian używaj subskrypcji odpowiedzi POST wymagających jawnego włączenia. Postęp jest przesyłany z serwera do klienta i przypisany do żądania. Nie ma samodzielnego GET ani odtwarzania zdarzeń/po wznowieniu. |
| Logi | Preferuj logowanie języka programowania do stderr i OpenTelemetry. Logowanie protokołu na żądanie pozostaje przestarzałym mechanizmem zgodności, a nie przykładem nowej obserwowalności. |
| Autoryzacja i schematy | Weryfikuj obecność wystawcy przed wymianą kodu; powiąż dane logowania z wystawcą; preferuj CIMD/zamiast wstępnej rejestracji przez DCR. Używaj rzeczywistej obsługi JSON Schema 2020-12, w tym lokalnych odwołań i ograniczonej walidacji. |
| Audyt dosłownych zerowych trafień | Niezgodne z zachowaniem istniejących tłumaczeń, wymaganym historycznym raportem migracji/i wyróżnionymi uwagami, testami negatywnymi oraz prawidłowymi osadzonymi ładunkami zgodności. Podaj surowe trafienia i sklasyfikuj każdy wyjątek; nie usuwaj przydatnych testów ani nie przepisuj historii, by sztucznie uzyskać zero. |

Stwierdzenie rejestru przestarzałych funkcji, że żadna funkcja nie została usunięta *zgodnie z
zasadami cyklu życia* nie unieważnia niekompatybilnych usunięć w dzienniku zmian.
Obowiązuje końcowa specyfikacja, a nie historyczny wpis na blogu o wersji kandydującej.

## Obsługa SDK

Sprawdzono informacje o wydaniach, zamiast wnioskować o obsłudze protokołu na podstawie wersji głównej
wersji. Minimalna obsługiwana wersja i przetestowany/przypięty cel repozytorium to odrębne kwestie.
Zachowaj obecne cele wymagane przez [AGENTS.md](../AGENTS.md), zamiast
obniżać wersje już zmigrowanych przykładów do pierwszego wydania zapewniającego obsługę.
Żaden przykład nie jest LEGACY tylko dlatego, że brakuje lokalnego kompilatora lub lustra pakietów.

| SDK | Pierwsza stabilna obsługa potwierdzona informacjami o wydaniach | Obecny cel repozytorium | Uwagi |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Użyj `MCPServer` i nowoczesnego `Client`; sprawdź rzeczywisty ruch wykrywania. |
| TypeScript/modułowe SDK JavaScript | [rdzeń 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) i zgodne pakiety modułowe | 2.4.0; adapter Node 2.1.2 | Stary monolityczny/przestarzały adapter nie jest celem. Pakiety mają niezależne wersje adapterów. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Zweryfikuj wykrywanie/i negocjację dla każdego żądania, a nie tylko odwołania do pakietów. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Użyj `io.modelcontextprotocol.modern`. Informacje o wydaniu wyraźnie stwierdzają, że nowoczesne rozszerzenia klienta nie są jeszcze obsługiwane. |
| Spring AI | [potwierdzona wersja wydania zapewniająca obsługę 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Jawne `MODERN` jest obecne w konfiguracjach serwera. Najwcześniejszego wydania zapewniającego obsługę nie ustalono niezależnie. |
| Rust | [samo rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` nadal wybiera stary cykl życia; użyj jawnego cyklu życia wykrywania. |
| Inspector | [aktualna stabilna wersja 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Wydanie zawiera poprawki zabezpieczeń. Nie zastępuj go starszą domyślną wersją z lustra. |

## Inwentaryzacja przykładów i decyzje

Ścieżki z nawiasami klamrowymi wyliczają sąsiednie foldery, a nie dodatkowe, nieprzeanalizowane projekty.
`ok` oznacza, że w inwentaryzacji statycznej nie wykryto aktywnego, zabronionego użycia; wykonanie
pozostaje **NIEZWERYFIKOWANE** do czasu odnotowania poniżej. Obsługiwana wersja SDK nie jest
stwierdzeniem, że zaimplementowano każde opcjonalne rozszerzenie. Współdzielone manifesty testowe dziedziczą
SDK przykładu, do którego należą; przykłady korzystające wyłącznie z chmurowego SDK nie są serwerami MCP SDK.

| plik/folder | lekcja | język/SDK | używane funkcje | stan (usunięte/przestarzałe/w porządku) | czy SDK obsługuje 2026-07-28? (T/N + wersja) | decyzja (MIGRATE / REMOVE / LEGACY / KEEP) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Bezpieczeństwo | modułowe SDK TypeScript | Nowoczesny HTTP, CIMD, kontrole wystawcy, jawna zgodność z DCR | w porządku | T, 2.4.0 | KEEP |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Pierwszy serwer | C#, Spring AI, Python, Rust, TypeScript | Wykrywanie, narzędzia, stdio/HTTP, metadane | w porządku | T, 2.4.0 / 2.1.0 z Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klient | C#, Java, Python, Rust, TypeScript | Nowoczesne wykrywanie i wywołania kalkulatora | w porządku | T, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Listy klienta | C#, Java, Python, TypeScript | Nowoczesne przykłady klienta objęte zestawami testów | w porządku | T, wersje przypięte przez zestaw właścicielski | KEEP |
| `03-GettingStarted/02-client/client_example_rust.rs` | Osierocony wpis klienta | Rust | Przestarzałe `serve()` i nieistniejąca ścieżka do sąsiedniego kalkulatora | usunięte | T, rmcp 3.12.1 obsługuje zamiennik | REMOVE: wykonano w warstwie 2; duplikat uruchamialnego rozwiązania Rust |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Klient modelu | C#, Java, Python, Rust, TypeScript | Bezpośrednia integracja z dostawcą i dyspozytornia narzędzi | w porządku | T, manifesty właścicielskie używają aktualnych celów | KEEP |
| `03-GettingStarted/04-vscode/solution` | VS Code | Konfiguracja hosta | Uruchom lokalny kalkulator | w porządku | T, odwołania do nowoczesnych serwerów; obsługa hosta to odrębna kwestia | KEEP |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Nowoczesny transport lokalny | w porządku | T, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Aktualny serwer modułowy, ale przestarzały opis pakietu | w porządku | T, 2.4.0 | MIGRATE: popraw etykietę specyfikacji i zweryfikuj plik wykonywalny. **Wykonano w warstwie 1:** `package.json` opis wskazuje teraz 2026-07-28; zweryfikowano kompilację, surowy protokół stdio i Inspector 2.17.0 (zobacz wyniki) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Postęp przypisany do żądania i bezstanowe wywołania | w porządku | T, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Nowoczesny klient, serwer MODERN, postęp | w porządku | T, 2.2.0 / Spring AI 2.1.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Jawne wykrywanie, bezstanowy HTTP | w porządku | T, 3.12.1 | KEEP |
| `03-GettingStarted/07-aitk/solution` | Przydział zestawu narzędzi | Lista Python | Narzędzie pierwiastka kwadratowego kalkulatora | w porządku | T, odwołanie do rozwiązania Python 2.3.0 | KEEP |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Zaawansowany serwer | Python/TypeScript | Schematy i procedury obsługi narzędzi niskiego poziomu | w porządku | T, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Lokalne uwierzytelnianie bearer | Python/TypeScript | Chroniony nowoczesny punkt końcowy | w porządku | T, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Laboratorium JWT | Biblioteki JWT, bez SDK MCP | Ćwiczenia z weryfikacji tokenów | w porządku | T dzięki towarzyszącym nowoczesnym przykładom uwierzytelniania; brak samodzielnej zależności MCP | KEEP |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Uwierzytelnianie o ograniczonym zakresie | Python/TypeScript | Tokeny dostępu JWT i nowoczesne narzędzia | w porządku | T, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/14-sampling/code/python` | Żądania modelu obsługiwane przez klienta | Python | Osadzanie przestarzałego Sampling przez MRTR, wywołanie zwrotne dostawcy, porównanie z bezpośrednim wywołaniem LLM | przestarzałe | T, 2.3.0; nie jest to wyjątek z powodu nieobsługiwanego SDK | REMOVE: wykonano w warstwie 2; zamienniki z bezpośrednim dostawcą i elicitation są podlinkowane |
| `03-GettingStarted/14-sampling/solution/python` | Przypisanie zadania produktowego | Python | Ten sam przestarzały ładunek Sampling przez MRTR | przestarzały | Y, 2.3.0 | USUŃ: zrobiono w warstwie 2; przydatne wnioski zachowano w zastępczej notatce |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Zasoby UI, host w piaskownicy, wywołania narzędzi aplikacji | OK | Y, core 2.4.0; ext-apps 2.0.4 | ZACHOWAJ; odróżnij nazwę narzędzia aplikacji od usuniętego RPC core |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Launcher Apps | opakowanie npm | Uruchamianie projektu potomnego | OK | Y przez manifest projektu potomnego | ZACHOWAJ |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK dostawcy | Wykrywanie Toolbox w zewnętrznej usłudze | OK | Y, MCP 2.3.0; działanie usługi na żywo niezweryfikowane | ZACHOWAJ |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Kalkulatory | Wszystkie sześć głównych języków | Narzędzia, wykrywanie, nowoczesne transporty | OK | Y, przypięte wersje docelowe | ZACHOWAJ |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Wspólne testy | C#, Node, Python | Pozytywne testy nowoczesnego działania i negatywne asercje dotyczące usuniętych metod | OK | Y, wersje przypięte do przykładów | MIGRUJ tylko testy powiązane ze zmienionymi/usuniętymi przykładami; zachowaj negatywne asercje |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktyczne wdrożenie | C#/Aspire | Nowoczesne ustawienia HTTP i usług | OK | Y, MCP 2.4.0; projekty infrastrukturalne nie zależą od MCP | ZACHOWAJ |
| `04-PracticalImplementation/samples/java/containerapp` | Bezpieczeństwo treści | Java/LangChain4j | Nowoczesne wywołania narzędzi i zewnętrzny dostawca bezpieczeństwa | OK | Y, skonfigurowano nowoczesnego klienta; dostawca wymaga danych uwierzytelniających | ZACHOWAJ |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktyczne serwery | JavaScript, TypeScript, Python | Nowoczesne narzędzia/zasoby/prompty | OK | Y, 2.4.0 / 2.3.0 | ZACHOWAJ |
| `04-PracticalImplementation/pagination` | Paginacja | Python | Ograniczone listowanie i kursory | OK | Y, wspólny zestaw testów Python 2.3.0 | ZACHOWAJ |
| `05-AdvancedTopics/samples` oraz główny requirements | Wspólny zaawansowany zestaw | Python | Jawne uchwyty, elicitation MRTR, postęp, bezpośredni dostawca, transport kolejki | OK | Y, 2.3.0 | ZACHOWAJ; rozszerz obsługę języków osobno |
| `05-AdvancedTopics/mcp-root-contexts` | Jawny kontekst | Wspólny zestaw Python | Jawne argumenty/zasoby i autoryzowane uchwyty, a nie możliwości Roots | OK | Y, 2.3.0 | ZACHOWAJ: już teraz stanowi użyteczny zamiennik |
| `05-AdvancedTopics/mcp-sampling` | Bezpośrednie generowanie przez dostawcę | Wspólny zestaw Python | Provider Responses API, a nie protokół Sampling | OK | Y, 2.3.0 | ZACHOWAJ: zamiennik zalecany przez rejestr |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | NOWOCZESNY chroniony serwer | OK | Y, 2.2.0 / 2.1.0 | ZACHOWAJ |
| `05-AdvancedTopics/web-search-mcp` | Wyszukiwanie w sieci | Wspólny zestaw Python | Narzędzia wyszukiwania i bezpośrednie wywołania dostawcy | OK | Y, 2.3.0 | ZACHOWAJ |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integracja agenta | Python/notatnik | Lokalny mostek MCP i granica chmury | OK | Y, wspólna przypięta wersja 2.3.0; działanie usługi na żywo niezweryfikowane | ZACHOWAJ |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Agent hostowany | Dostawca/SDK agentów | Zatwierdzanie zewnętrznego Toolbox i wyszukiwanie narzędzi | OK | Brak bezpośredniego SDK serwera MCP; zewnętrzny protokół niezweryfikowany | ZACHOWAJ, wyraźnie pozostaw zastrzeżenia dotyczące wersji usługi |
| `06-CommunityContributions/samples/python` | Wkład CSV | Python | Nowoczesne narzędzia i ograniczone wejście CSV | OK | Y, 2.3.0 | ZACHOWAJ |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenariusze wczesnego wdrażania | Python | Nowoczesne narzędzia i testy odizolowane od dostawcy | OK | Y, 2.3.0 | ZACHOWAJ |
| `08-BestPractices/samples/python` | Najlepsze praktyki | Python | Walidacja narzędzi, ograniczone działanie, nowoczesne metadane | OK | Y, 2.3.0 | ZACHOWAJ |
| `08-BestPractices/reliability-sidecars/python` | Pomocnicza warstwa niezawodności | Python, bez zależności od MCP | Ponawianie prób i idempotencja na poziomie aplikacji | OK | Brak SDK protokołu; można używać wraz z nowoczesnymi serwerami | ZACHOWAJ |
| `09-CaseStudy/docs-mcp/solution/python` | Pobieranie dokumentacji | Python | Nowoczesne narzędzia dokumentacyjne i plany nauki | OK | Y, 2.3.0 | ZACHOWAJ |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Dokumentacja edytora | Konfiguracja hosta | Zewnętrzny serwer w VS Code | OK | Host zewnętrzny/zachowanie serwera niezweryfikowane | ZACHOWAJ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` oraz główny pyproject | Laboratoria przepływów pracy | Python | Przeglądarka/pogoda/Narzędzia GitHub, wykrywanie, jawne zatwierdzanie | OK | Y, 2.3.0 | ZACHOWAJ |
| `11-MCPServerHandsOnLabs/solution` oraz requirements-test | Baza danych/Laboratoria RAG | Python | Nowoczesne narzędzia, MRTR, przestarzałe wywołanie logowania protokołu | przestarzałe | Y, 2.3.0 | MIGRUJ emisję logów do stderr i zaktualizuj zależne testy/dokumentacji. **Zrobiono w warstwie 1:** `sales_summary` logi do stderr przez `logging`; test przewodowy, pięć plików README laboratoriów i `VALIDATION.md` zaktualizowane (zob. wyniki) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Angielski tekst lekcji | Program nauczania | Dokumentacja i wbudowane fragmenty kodu | Aktualne objaśnienia oraz historyczne/odniesienia do przestarzałych elementów | OK | Przypisz fragmenty kodu do tabeli odpowiedniego SDK | MIGRUJ pozostałe zalecenia/wyłącznie nawigacyjne; zachowaj prawidłowe ostrzeżenia |
| `01-CoreConcepts/mcp-2026-07-28.md` | Co się zmieniło | Porównanie historyczne | Celowo pozostawione przykłady/przed i po zmianach w protokole | OK | To nie jest wykonywalny przestarzały przykład | ZACHOWAJ; nigdy nie usuwaj |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Dowody historyczne | Dokumentacja | Wcześniejsze wersje i odnotowane ograniczenia | OK | To nie są uruchamialne przykłady | ZACHOWAJ historię; dopisz aktualne wyniki |
| `translations/**`, `translated_images/**` | Wygenerowany program nauczania | Wygenerowane kopie | Starsze odniesienia do protokołu, w tym już usunięte lekcje po angielsku | przestarzałe/usunięte odniesienia | Nie wyciągaj wniosków o obsłudze SDK na podstawie przetłumaczonego tekstu | Pozostaw bez zmian; wygeneruj ponownie na podstawie zmienionych źródeł angielskich |

W tym początkowym wykazie nie ma potwierdzonych przykładów LEGACY korzystających z nieobsługiwanych SDK.
Nie dodawaj fałszywego oznaczenia legacy do SDK obsługującego nowoczesne funkcje tylko dlatego, że wykonanie nie powiodło się
na tym komputerze. Brak obsługi funkcji należy opisać w tabeli luk.

## Rejestr usunięć

Warstwa 2 usuwa z podstawy warstwy 1 następujące pliki. Podane ścieżki to
zapisy historyczne, a nie odnośniki do plików, które już nie istnieją. Chroniona
lekcja „Co się zmieniło” oraz wygenerowane tłumaczenia pozostają bez zmian.

| Obszar faktycznie usunięty lub zachowany | Powód | Co go zastępuje |
| --- | --- | --- |
| USUŃ `03-GettingStarted/02-client/client_example_rust.rs` | Przestarzały cykl życia; dubluje uruchamialnego, nowoczesnego klienta Rust i nie ma niezależnego wpisu manifestu/testowego; odwołuje się do nieistniejącego serwera sąsiedniego | [Nowoczesne rozwiązanie Rust](../03-GettingStarted/02-client/solution/rust/README.md); lekcja klienta zachowuje ten odnośnik i dodaje notatkę o zamienniku |
| USUŃ `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Transport MRTR jest nowoczesny, ale Sampling pozostaje przestarzały; porównanie z bezpośrednim dostawcą dubluje istniejące omówienie generowania | [Klienci modeli korzystający z bezpośredniego dostawcy](../03-GettingStarted/03-llm-client/README.md), [bezpośrednie generowanie](../05-AdvancedTopics/mcp-sampling/README.md), oraz [elicitation MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| USUŃ `03-GettingStarted/14-sampling/solution/README.md` oraz `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Zadanie produktowe powtarza tę samą przestarzałą funkcję i zależy od usuniętego pomocniczego dostawcy | [Notatka o zamienniku lekcji](../03-GettingStarted/14-sampling/README.md); bez zduplikowanego zadania i nieaktualnego odnośnika do przyszłego przykładu |
| USUŃ sekcje samouczka i fragmenty kodu z `03-GettingStarted/14-sampling/README.md` | Stary tekst błędnie przedstawiał MRTR jako sposób na unowocześnienie Sampling | Krótka notatka zastępcza w istniejącej ścieżce, z odnośnikami do bezpośredniego dostawcy/aktualnego elicitation i normatywnego oznaczenia jako przestarzałe/odnośników do dziennika zmian |
| USUŃ `03-GettingStarted/tests/python/test_sampling.py`; zastąp wyłącznie testy ochrony niezależne od funkcji | Katalog specyficzny dla przykładu/testy dostawcy nie mają już przypisanego przykładu; usunięcie niezwiązanej ochrony kontynuacji spowodowałoby regresję pokrycia | [Testowa fikstura elicitation](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [Regresje MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), oraz istniejące [testy bezpośredniego dostawcy](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` zachowuje powiązanie z uwierzytelnionym podmiotem |
| Samodzielne Roots/Nazwy folderów lekcji Sampling w module 05 | Nie kwalifikują się do usunięcia: treść już uczy korzystania z jawnych kontekstów/bezpośrednie API | Zachowaj aktualne zamienniki i doprecyzuj uwagi o przestarzałych elementach |
| Narzędzie aplikacji Apps o nazwie `ping` | To nie jest usunięte RPC core; zwykłe `tools/call` nazwy są definiowane przez aplikację | Zachowaj funkcje Apps; doprecyzuj nazwę lub zmień ją tylko w razie potrzeby, aby uniknąć nieporozumień |

Łącznie usunięto 15 plików: wykaz Rust, 13 plików z kodem i/dokumentacją lekcji 14 oraz plik testu Sampling. Ścieżka lekcji pozostaje krótką notatką.
Łącznie usunięto 15 plików: wykaz Rust, 13 plików z kodem i dokumentacją lekcji 14 oraz plik testu Sampling. Ścieżka lekcji pozostaje krótką notatką.
Nie zmieniono wersji SDK; usunięcie dwóch przestarzałych manifestów nie oznacza aktualizacji wersji.

Poprawki nawigacji przychodzącej dotyczą katalogu głównego `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, lekcji klienta i zaawansowanego serwera, Apps
nawigacji, dokumentacji wspólnych testów Python oraz aktualnego wpisu `changelog.md`
. Wzmianki w audycie dziennika zmian/pozostają jako historia, a nie aktywne
odnośniki ani instrukcje. `.github/samples.json` nie rejestruje już żadnego z
usuniętych przykładów, testy fragmentów dokumentacji nie oczekują już bloków kodu Python
w notatce zastępczej, a testy regresyjne selekcji CI odrzucają wycofane katalogi główne.

Integralność kontynuacji, wygaśnięcie, powiązanie z/wywołującym żądanie i identyczne ponowne odtworzenie
nadal są objęte testami przy użyciu rzeczywistego SDK elicitation. Testowa fikstura nie jest
nową próbką luk, produkcyjnym systemem zatwierdzania ani zamiennikiem warstwy 3.

## Mapa programu nauczania

Języki oznaczają kod źródłowy, który można uruchomić, lub omawiane fragmenty kodu, a nie tłumaczenia.
Moduł 03 standardowo obsługuje Python, TypeScript, C#, Java i Rust; jego kalkulator JavaScript
jest również pełnoprawnym przykładem. Moduł 05 to głównie Python oraz Java
OAuth i Python/C# hostowani agenci. Brak języka poniżej nie oznacza problemu z obsługą SDK.

| Moduł/lekcja | Zagadnienia | Języki lub forma |
| --- | --- | --- |
| 00 Wprowadzenie; glosariusz | Hosty, klienci, serwery, terminologia | Koncepcyjnie |
| 01 Podstawowe zagadnienia; co się zmieniło | Narzędzia/zasoby/prompty, metadane, wykrywanie, historyczne różnice | Python, JavaScript, C#, fragmenty Java; diagramy migracji |
| 02 Bezpieczeństwo; mechanizmy kontroli bezpieczeństwa; najlepsze praktyki i strony szybkiego dostępu | Granice autoryzacji, wstrzykiwanie promptów, zaufanie, zakresy | Zagadnienia koncepcyjne, przykład CIMD w TypeScript |
| 02 Azure Content Safety i przewodnik implementacji | Granica bezpieczeństwa dostawcy | Zagadnienia koncepcyjne powiązane z praktycznymi przykładami |
| 03.01 Pierwszy serwer | Narzędzia i transporty | Python, TypeScript, C#, Java, Rust |
| 03.02 Klient | Wykrywanie, listowanie narzędzi/wywoływanie | Python, TypeScript, C#, Java, Rust |
| 03.03 Klient LLM | Bezpośrednia integracja dostawcy po stronie klienta | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Konfiguracja hosta | JSON i odnośniki do uruchamialnych serwerów |
| 03.05 Stdio | Transport lokalnego procesu, dyscyplina stderr | Python, TypeScript, C# |
| 03.06 Strumieniowanie HTTP | Bezstanowy HTTP, postęp ograniczony do żądania | Python, C#, Java, Rust |
| 03.07 Zestaw narzędzi | Host/eksperymenty z modelem | Zadanie w Pythonie i wskazówki dotyczące hosta |
| 03.08 Testowanie | Asercje protokołu i mocki dostawcy | Wspólne zestawy Python, Node, C#, Java, Rust |
| 03.09 Wdrażanie | Wdrażanie bezstanowe i autoryzacja | Koncepcyjnie |
| 03.10 Zaawansowane zagadnienia | Narzędzia niskiego poziomu i walidacja | Python, TypeScript |
| 03.11 Proste uwierzytelnianie | Bearer/tokeny dostępu JWT, zakresy | Python, TypeScript |
| 03.12 Hosty | Konfiguracja właściwa dla hosta | JSON i wskazówki |
| 03.13 Inspector | Wykrywanie i wykonywanie narzędzi, debugowanie | Polecenia Inspector |
| 03.14 Notatka o zamienniku Sampling | Wskazówki dotyczące bezpośredniego dostawcy i elicitation; przestarzały samouczek usunięty w warstwie 2 | Wyłącznie materiały referencyjne; brak uruchamialnego przykładu Sampling |
| 03.15 Apps | Zasób UI, narzędzia, host w piaskownicy | Tylko TypeScript |
| 03.16 Foundry Toolbox | Narzędzia zewnętrznego Toolbox | Python; wymagana chmura |
| 03.17 Bezstanowy core | Wykrywanie, metadane, jawne uchwyty, rotacyjni odbiorcy, wskazówki dotyczące prywatnej pamięci podręcznej | Python, TypeScript, C# |
| 03.18 Wejście wieloetapowe | Elicitation, decyzje użytkownika, chroniony stan, identyfikatory ponowień, limity odtwarzania | Python, TypeScript, C# |
| 03 Kalkulatory | Implementacje narzędzi, błędy, nowoczesne testy protokołu | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktyczna implementacja; paginacja | Narzędzia/zasoby/prompty, bezpieczeństwo treści, wdrażanie, stronicowanie | Python, TypeScript, JavaScript, C#, Java; stronicowanie w Pythonie |
| 05.01 Integracja | Granice dostawcy | Wspólny Python |
| 05.02 Multimodalność | Typowana zawartość/audio/tekstowa | Wspólny Python |
| 05.03 OAuth | Nowoczesny MCP chroniony przez OAuth | Java/Spring AI |
| 05.04 Jawny kontekst | Dozwolone argumenty, URI zasobów, wygasające uchwyty | Wspólny Python |
| 05.05 Routing | Routing aplikacji; wskazówki dotyczące nagłówków | Wspólny Python; brak uruchamialnej bramy nagłówków |
| 05.06 Bezpośrednie generowanie | Bezpośrednie API dostawcy, limity, obsługa błędów | Wspólny Python |
| 05.07 Skalowanie | Repliki i stan aplikacji | Koncepcyjnie; brak działającego przykładu z algorytmem round-robin |
| 05.08 Bezpieczeństwo | Autoryzacja dla każdej operacji | Odnośniki i wskazówki dotyczące Pythona |
| 05.09 Wyszukiwanie w sieci | Narzędzia oparte na dostawcach | Python |
| 05.10 Strumieniowanie w czasie rzeczywistym | Ograniczony postęp/anulowanie | Wspólny Python; brak działającego przykładu subskrypcji |
| 05.11 Wyszukiwanie w czasie rzeczywistym | Zapytania uwzględniające kontekst | Wspólny Python |
| 05.12 Entra | Tożsamość i autoryzacja | Wskazówki; granica chmury |
| 05.13 Integracja z agentem Foundry | Most MCP i izolacja dostawców | Python/notebook |
| 05.14 Inżynieria kontekstu | Budżety kontekstu i pobieranie | Wspólny Python |
| 05.15 Transport niestandardowy | Kolejka wewnątrz procesu przenosząca rzeczywiste komunikaty MCP | Python |
| 05.16 Funkcje protokołu | Wykrywanie, elicytacja MRTR, postęp, wskazówki dotyczące pamięci podręcznej | Wspólny Python |
| 05.17 Agenci adwersarialni | Wspólne narzędzia, przeciwstawne role rozumowania | Wspólny Python |
| 05.18 Agent hostowany | Wykrywanie Toolbox, zatwierdzanie, wyszukiwanie narzędzi | Python, C#; wymagana chmura |
| 06 Społeczność | Projektowanie wkładu i ograniczone narzędzia CSV | Python |
| 07 Wczesne wdrożenia; serwery Microsoft | Kompromisy scenariuszy i granice hosta/usługi | Scenariusze w Pythonie i wskazówki koncepcyjne |
| 08 Najlepsze praktyki; niezawodnościowe sidecary | Walidacja, ponawianie prób, idempotencja, anulowanie | Python |
| 09 Indeks studiów przypadku | Wzorce produkcyjne i zastrzeżenia | Koncepcyjnie |
| 09 Azure DevOps/YouTube | Automatyzacja zewnętrzna i zatwierdzanie zapisów | Koncepcyjnie/zewnętrzne |
| 09 API Management | Brama API–narzędzie | Zewnętrzne/wskazówki dotyczące chmury |
| 09 Docs MCP, scenariusze 1–3 | Pobieranie, plany nauki, integracja z edytorem | Python i konfiguracja hosta |
| 09 Publora | Zdalne publikowanie i autoryzacja | Wskazówki dotyczące usługi zewnętrznej |
| 09 Agenci podróżniczy | Orkiestracja agentów | Wskazówki dotyczące przykładu zewnętrznego |
| 10 Laboratorium 1 | Modele i hosty | Konfiguracja zestawu narzędzi |
| 10 Laboratorium 2 | Narzędzia przeglądarkowe i klient modelu | Python |
| 10 Laboratorium 3 | Serwer pogody i Inspector | Python |
| 10 Laboratorium 4 | Autoryzowany GitHub/Automatyzacja w VS Code | Python |
| 11.00 Wprowadzenie | Integracja z bazą danych | Wspólne rozwiązanie handlu detalicznego w Pythonie |
| 11.01 Architektura | Repozytorium/granice dostawców | Wspólne rozwiązanie handlu detalicznego w Pythonie |
| 11.02 Bezpieczeństwo | Autoryzacja sklepów i wielodostępność | Wspólne rozwiązanie handlu detalicznego w Pythonie |
| 11.03 Konfiguracja | Zależności i usługi lokalne | Python, SQL, kontenery |
| 11.04 Baza danych | Schemat, zabezpieczenia wierszy, wektory | SQL |
| 11.05 Serwer MCP | Nowoczesny cykl życia i MRTR | Python |
| 11.06 Narzędzia | Ograniczone zapytania dotyczące handlu detalicznego | Python |
| 11.07 Wyszukiwanie semantyczne | Granica osadzania i pobieranie | Python, PostgreSQL/pgvector |
| 11.08 Testowanie | Integracja protokołu i bazy danych | Python |
| 11.09 VS Code | Konfiguracja hosta lokalnego | JSON |
| 11.10 Wdrażanie | Chroniona granica zdalna | Wskazówki; lokalny przykład używa stdio |
| 11.11 Monitorowanie | Dzienniki aplikacji i metryki | Python; rejestrowanie protokołu wymaga migracji |
| 11.12 Najlepsze praktyki | Autoryzacja, obsługa błędów, operacje | Wspólne rozwiązanie w Pythonie |
| 12 Narzędzia; 12.01 Aplikacja Copilot | Konfiguracja hosta i zatwierdzanie narzędzi | Konfiguracja i wskazówki |

## Analiza luk

P1 to podstawowy serwer/poprawność klienta i zastąpienie usuniętych materiałów dydaktycznych.
P2 obejmuje opcjonalne rozszerzenia, głębsze zagadnienia operacyjne i dodatkową zgodność językową.
P3 to materiały uzupełniające. Proponowane ścieżki nie są odnośnikami, dopóki nie powstaną.
Przeszukanie kodu źródłowego całego repozytorium nie wykazało jawnego, uruchamialnego `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, ani schematu JSON `2020-12` ćwiczenia.
Niejawna obsługa w SDK to nie to samo co lekcja praktycznie wykorzystująca tę funkcję.

| Pojęcie | czy jest obecnie omówione? (gdzie) | luka | proponowany przykład | moduł docelowy | języki | priorytet (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Bezstanowe żądania i jawne uchwyty | [03.17](../03-GettingStarted/17-stateless-core/README.md), dodane w warstwie 3 | Zamknięte dla trzech języków; trwała pamięć rozproszona pozostaje poza zakresem | Wspólny magazyn aplikacji, jawny uchwyt koszyka, dwa odbiorniki, brak wymogu przywiązania do instancji | 03 | Python, TypeScript, C# | P1 |
| Wykrywanie i wybór wersji | [03.17](../03-GettingStarted/17-stateless-core/README.md), dodane w warstwie 3 | Zamknięte dla trzech języków; dokładne wersje Pythona przypięte w CI | Rzeczywiste wykrywanie przez STDIO, błędy nieobsługiwanej początkowej wersji, odzyskiwanie po błędach HTTP, wyłącznie nowoczesne klienty SDK | 03 | Python, TypeScript, C# | P1 |
| Elicytacja MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), dodana w warstwie 3 | Zamknięte dla trzech języków; dokładne wersje Pythona przypięte w CI | Niepoufne dane wejściowe użytkownika, akceptacja/odmowa/anulowanie, chroniony stan, dokładne echo i nowe identyfikatory | 03 | Python, TypeScript, C# | P1 |
| Zastąpienie Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), dodane w warstwie 3 | Zamknięte dla trzech języków | Klucze dokumentów z listy dozwolonych jako zwykłe argumenty; bez dowolnych ścieżek ani możliwości Roots | 03 | Python, TypeScript, C# | P1 |
| Zastąpienie Sampling | Bezpośrednie klienty dostawców w 03.03; generowanie w 05.06; [uwaga o zastąpieniu](../03-GettingStarted/14-sampling/README.md) | Zamknięte dzięki ponownemu użyciu i nowym odnośnikom do danych wejściowych użytkownika w różnych językach/kontekst | Bez zduplikowanego przykładu ładunku Sampling; MRTR nie przywraca Sampling do użycia | 03 i 05 | Istniejące klienty w Pythonie, TypeScript, C#, Javie, Rust | P1 |
| Subskrypcje zmian | Opis w lekcjach dotyczących/protokołu i strumieniowania | Brak działającego, opcjonalnego strumienia, potwierdzenia, oznaczania powiadomień i czyszczenia po rozłączeniu | `mcp-subscriptions` | 05 | Python, TypeScript, C# po weryfikacji kodu źródłowego | P2 |
| Rozszerzenie Tasks | Opis w lekcjach dotyczących podstawowych pojęć i migracji | Brak działającego trwałego cyklu życia zadań:/pobieranie/aktualizowanie/anulowanie | `mcp-tasks` z jawną negocjacją rozszerzenia i błędami stanu końcowego | 05 | Python, TypeScript, C# po weryfikacji kodu źródłowego; potwierdzona luka nowoczesnego klienta rozszerzenia Java 2.2 | P2 |
| MCP Apps | Działający serwer TypeScript/host w 03.15 | Zgodność Pythona/i C# oraz macierz hostów | Rozszerzyć istniejącą lekcję, zamiast tworzyć kolejny przykład w TypeScript | 03.15 | Python, C# tylko jeśli interfejsy API SDK rozszerzenia zostaną zweryfikowane | P2 |
| Zakres pamięci podręcznej i nagłówki routingu | [03.17](../03-GettingStarted/17-stateless-core/README.md) Brama i kontrole przewodowe | Spójność nagłówków/Uwzględniono prywatne wskazówki z TTL równym zero; izolacja trafień pamięci podręcznej nadal odroczona | Brak implementacji pamięci podręcznej ani twierdzeń o przetestowanym ponownym wykorzystaniu pamięci podręcznej | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry i stderr | Rejestratory stderr i opis monitorowania | Brak ćwiczenia propagacji kontekstu śledzenia; rozwiązanie handlu detalicznego nadal emituje przestarzałe dzienniki protokołu | `mcp-observability`, jawny `_meta` kontekst plus przechwytywanie stderr | 05 | Python, TypeScript, C# po weryfikacji kodu źródłowego | P2 |
| Wzmocnienie autoryzacji | Przykład CIMD w TypeScript i testy wystawcy | Dodatkowa zgodność językowa; nie można zakładać, że zewnętrzna usługa autoryzacji została przetestowana | Rozszerzyć istniejącą lekcję autoryzacji zamiast ją duplikować | 02 | Python, C# po zweryfikowaniu obsługi w SDK autoryzacji | P2 |
| Pełny schemat JSON 2020-12 | Zwykłe wygenerowane schematy | Brak ukierunkowanego przykładu `$defs`/`$ref`/złożenia i wyjścia niebędącego obiektem | `mcp-json-schema` z lokalnym rozwiązywaniem odwołań i ograniczeniami walidacji | 05 | Python, TypeScript, C# po weryfikacji kodu źródłowego | P2 |
| Przed/po migracji | Chroniona lekcja 01 „Co się zmieniło” | Brak działającego porównania migracji obok siebie | Dodać opatrzone komentarzami porównanie do istniejącej lekcji po sprawdzeniu przykładów zastępczych | 01 | Najpierw Python; nie przywracać starych zaleceń | P3 |

## Plan weryfikacji i dowody

**Inwentaryzacja zakończona:** pełne skanowanie śledzonych plików, manifesty SDK, mapa tematów po angielsku,
porównanie z oficjalną specyfikacją oraz kontrole obsługi w informacjach o wydaniach.
**Dowody wykonania warstwy 1:** zapisano w
[Wyniki warstwy 1](#layer-1-outcomes-migration-pr). Przykłady, których warstwa 1
nie zmieniła, nie zostały ponownie uruchomione, a wcześniejsze twierdzenia o testach repozytorium nie są nowymi
dowodami.

Początkowe rozpoznanie środowiska wykazało jedynie program uruchamiający Python ze Sklepu Windows, brak poleceń
Node/npm/Java/Maven/i Rust w PATH oraz program uruchamiający .NET, który nie zgłaszał zainstalowanego
SDK. Próba inwentaryzacji w Pythonie nie uruchomiła procesu Pythona i
została przerwana; ukończoną inwentaryzację przeprowadzono w PowerShell/zamiast .NET.
Podejmij próbę odizolowanego udostępnienia narzędzi po konkretnych błędach braku narzędzia, bez
zmieniania ustawień współdzielonego komputera. Nie przypisuj niedostępności środowiska uruchomieniowego
piaskownicy ani nie oznaczaj błędnie przykładu jako LEGACY.

Dla każdej zmiany/lub nowego przykładu zapisz dokładne wersje SDK/i środowiska uruchomieniowego, polecenie kompilacji/i testów,
kod wyjścia, błędy wersji protokołu, metadane żądania,/wskazówki dotyczące protokołu, `resultType`, wskazówki pamięci podręcznej,
udostępniane funkcje oraz wynik działania Inspector 2.17.0. Traktuj ostrzeżenia o wycofaniu jako błędy.
W przypadku surowego HTTP zweryfikuj wymagane nagłówki i brak stanu sesji protokołu.
Granice dostawcy mockuj wyłącznie w testach; kontrole z rzeczywistym dostawcą raportuj osobno.
Zakończ działanie każdego procesu uruchomionego na potrzeby weryfikacji.

Uruchom lokalną walidację celów odnośników i fragmentów w języku angielskim i tłumaczeniach,
oddzielając istniejące wcześniej błędy w tłumaczeniach od regresji. Plików tłumaczeń
nie można naprawiać ręcznie. Dostępność zewnętrznych odnośników to osobna kontrola
sieci; sprawdzenie składni Markdown za pomocą grep nie weryfikuje odnośników.
Nie twierdź, że nie ma żadnych niedziałających odnośników, jeśli jakakolwiek kategoria nie została sprawdzona lub nadal zawiera błędy.

## Wyniki warstwy 1 (PR migracyjny)

Data: 2026-12-04. Gałąź `leestott-migrate-samples-mcp-2026-07-28`.

### Wprowadzone zmiany

| Ścieżka | Zmiana | Uzasadnienie |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` dzienniki `sales_summary row_count=<n>` za pośrednictwem Pythona `logging` (stderr) zamiast `ctx.session.send_log_message` | Możliwość rejestrowania protokołu jest przestarzała od 2026-07-28; pomocnik SDK zgłosił `MCPDeprecationWarning` (4 ostrzeżenia w przebiegu bazowym) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Wywołania `logging.basicConfig(level=logging.INFO)` w punkcie wejścia serwera testowego | Sprawić, by wiersz stderr był widoczny w teście przewodowym |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture przechwytuje stderr; `test_wire_mrtr_and_stderr_logging` sprawdza brak `notifications/message` nawet przy `io.modelcontextprotocol/logLevel: info`, sprawdza wiersz stderr i potwierdza, że ponowiona próba nie wysyła powiadomienia dziennika | Zastępuje sprawdzenie, że przychodzi powiadomienie dziennika protokołu |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Tekst lekcji informuje teraz, że dzienniki operatora trafiają do stderr i że powiadomienia dziennika protokołu nie są emitowane; `08-Testing` pokazuje polecenie `-W error` pytest | Zachować spójność lekcji angielskich z kodem |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Zaktualizowane wiersze oraz podsekcja „ponowna walidacja 2026-12-04” | Zapisać odstępstwo i dowody |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` podaje 2026-07-28 (było 2025-11-25) | Nieaktualna etykieta; kod już używał `serveStdio` z `legacy: "reject"` |
| `changelog.md` | Nowy wpis „4 grudnia 2026” | Konwencja repozytorium dotycząca istotnych zmian |

### Podbicia wersji SDK

Brak. Każdy manifest jest już zgodny z docelowymi wersjami przypiętymi w AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 z adapterem Node 2.1.2, C# 2.4.0 na net10.0, SDK Java
2.2.0 z Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Minimalne obsługiwane wersje
SDK w powyższej tabeli podano osobno i niczego nie obniżono.

### Zweryfikowane punkty wejścia (przegląd statyczny, zmiany niepotrzebne)

| Obszar | Dowody | Wynik |
| --- | --- | --- |
| TypeScript/Klienci JavaScript | `versionNegotiation` przypięci do 2026-07-28 | Nowoczesne; bez zmian |
| TypeScript/Serwery stdio JavaScript | `serveStdio(..., { legacy: "reject" })` | Nowoczesne; bez zmian |
| TypeScript/Serwery HTTP JavaScript | `createMcpHandler` transport na każde żądanie | Nowoczesne; bez zmian |
| C# | Każdy klient ustawia `McpClientOptions { ProtocolVersion = "2026-07-28" }`; serwery HTTP używają `WithHttpTransport(o => o.Stateless = true)` | Nowoczesne; bez zmian |
| Java | Każdy import ma postać `io.modelcontextprotocol.modern.*`; serwery Spring AI wybierają `MODERN` | Nowoczesne; bez zmian |
| Serwery stdio w Rust (`01-first-server/solution/rust`, `samples/rust`) | Wywołują `.serve(stdio())` ale nadpisują `supported_protocol_versions()` na `[V_2026_07_28]` wyłącznie. W rmcp 3.12.1 `serve_server_with_ct_inner` odpowiada `server/discover`, akceptuje pierwsze żądanie z kompletnym wbudowanym `_meta`i odrzuca `initialize` ponieważ `negotiate_protocol_version` nie znajduje wersji z uzgadnianiem. Zastrzeżenie inwentaryzacji `serve()` dotyczy strony klienta. | Nowoczesne według analizy kodu źródłowego; **NIEZWERYFIKOWANE przez wykonanie** (nie udostępniono łańcucha narzędzi Rust; nie zmieniono żadnego pliku Rust) |
| Python `docs_client.py` | Domyślnie jest `PROTOCOL_VERSION` z rzeczywistym `send_discover`; `--legacy-server` jest opcjonalne dla jawnie określonego zewnętrznego punktu końcowego, wyświetla komunikat na stderr i jest odrzucane w przypadku dołączonej demonstracji | Celowa opcja zgodności; bez zmian |
| Python `ClientSession(*streams)` w `05-AdvancedTopics/samples/queue_transport.py` | Uruchomiono z `python -W error`: wykrywanie wyświetla 2026-07-28, `tools/list` i `tools/call` kończą się powodzeniem, kod wyjścia 0 | Nowoczesne; bez zmian |
| Osierocony `client_example_rust.rs`, foldery próbek lesson-14 Sampling | Nie zmieniono | Należą do warstwy usuwania |

### Dowody walidacji

Środowiska uruchomieniowe hosta przygotowano w odizolowanym folderze sesji; nie zmieniono żadnego współdzielonego
środowiska. Python 3.13.17 (oficjalny pakiet NuGet), Node 26.14.0
(zweryfikowano SHA-256 względem oficjalnego `SHASUMS256.txt`) i npm 11.21.3.

| Kontrola | Polecenie (z podanego katalogu) | Wynik |
| --- | --- | --- |
| Stan bazowy Labs przed poprawką | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` w `11-MCPServerHandsOnLabs/solution` | 39 zaliczonych, 1 pominięty, 4 `MCPDeprecationWarning` z `server.py:99` |
| Filtr wychwytuje stary kod | To samo polecenie ze starym `server.py` przywróconym | 4 niezaliczone |
| Labs po poprawce | To samo polecenie | 39 zaliczonych, 1 pominięty, bez ostrzeżeń (ostatnie uruchomienie 2026-12-04 16:42 UTC) |
| Instalacja i kompilacja Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Brak błędnych wymagań; kod wyjścia 0 |
| Kompilacja TypeScript stdio | `npm ci` następnie `npm run build` w `03-GettingStarted/05-stdio-server/solution/typescript` | Kod wyjścia 0 |
| Przewód TypeScript stdio | Surowy JSON-RPC przez stdio | `server/discover` zwraca `resultType: "complete"` z `supportedVersions: ["2026-07-28"]`; `tools/list` i `tools/call` kończą się powodzeniem; `ping` i `initialize` zwracają -32601; stdout zawiera wyłącznie JSON-RPC |
| Inspector TypeScript stdio | CLI Inspector 2.17.0, `--protocol-era modern`, `tools/list` i `tools/call` | Powodzenie |
| Próbka transportu kolejki | `python -W error queue_transport.py` w `05-AdvancedTopics/samples` | Kod wyjścia 0 |
| Lint Markdown | `markdownlint-cli2` dla 7 zmienionych plików Markdown, w porównaniu z bazą | 351 problemów przed i po; brak nowych problemów (wszystkie istniały wcześniej, głównie MD013/MD022/MD032 w starych `changelog.md` wpisach) |
| Lokalne odnośniki i fragmenty | Skrypt dla 7 zmienionych plików Markdown | Sprawdzono 80 lokalnych odnośników, 0 brakujących, 0 błędnych fragmentów |

### Niezweryfikowane kwestie i blokery

- **Testy bazy danych Labs.** Jeden test jest pomijany, ponieważ `TEST_DATABASE_URL` nie jest ustawione. Nie było dostępnego działającego PostgreSQL/ani pgvector.
- **Lokalne `httpx2` przypięcie.** `requirements-test.txt` przypina wersję 2.17.0; jedyny osiągalny indeks (to nieaktualne proxy pakietów Microsoft) obsługuje maksymalnie wersję 2.16.2 i `files.pythonhosted.org` nie przechodzi uzgadniania TLS z tego hosta. Lokalny zestaw testów labs uruchomiono z wersją 2.16.2. Nie użyto flag omijających TLS ani instalacji globalnych. **Aktualizacja upstream CI zgłoszona przez koordynatora:** [zadanie labs w warstwie 1 dla systemu Linux](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) zainstalowało dokładną wersję `mcp==2.3.0` i `httpx2==2.17.0`; `python -m pytest -q` zakończyło się wynikiem `39 passed, 1 skipped in 3.00s` w `2026-12-04T16:51:34.6614726Z`. Rozwiązuje to problem uruchamiania labs w CI bez dostępu do sieci przy dokładnym przypięciu wersji, ale nie ograniczenie lokalnego mirrora.
- **Inspector dla serwera labs.** Nie uruchamiano ponownie na potrzeby tej zmiany; wcześniejsze odnotowane uruchomienie znajduje się w `VALIDATION.md`. Test przewodu stdio sprawdza to samo zachowanie.
- **Tryb web Inspector.** Inspector 2.17.0 domyślnie używa starszej wersji protokołu, dlatego doraźne uruchomienia CLI wobec serwerów obsługujących wyłącznie nowoczesny protokół są odrzucane, chyba że `--protocol-era modern` zostanie przekazany. Istniejące `npm run inspector` skrypty i pliki README nie zostały zmienione; użytkownicy wybierają nowoczesną wersję w interfejsie. Odnotowano to wyłącznie jako obserwację.
- **Przypinanie wersji stdio TypeScript.** `serveStdio` przypina połączenie do wersji z pierwszego żądania. Nieprawidłowe `protocolVersion` jako pierwsze żądanie zwraca -32022, ale inna wersja po prawidłowym pierwszym żądaniu nie jest odrzucana. Jest to zgodne z notą migracyjną TypeScript SDK 2.4.0 i nie stanowi błędu próbki.
- **Nie wykonano w warstwie 1:** Java, C# i próbki Rust (nie przygotowano JDK/Maven, .NET SDK ani łańcucha narzędzi Rust, a żaden z tych kodów nie uległ zmianie), a także zestawów testów próbek, których warstwa 1 nie dotknęła. Nie należy traktować tego jako braków w obsłudze ani statusu LEGACY.
- **Stan bazowy odnośników w repozytorium (zgłoszony przez koordynatora).** Sprawdzono 8 375 śledzonych plików Markdown i 36 470 kandydatów na lokalne cele, odfiltrowując 56 fałszywych trafień w kodzie w tekście. Brakujące cele lokalne: angielski 0, wygenerowane tłumaczenia 2 413 (na przykład `translations/ar/01-CoreConcepts/README.md:71` do `./mcp-2026-07-28-release-candidate.md`, a `translations/ar/02-Security/README.md:492` do `./mcp-security-best-practices-2025.md`). Te braki istniały przed rozpoczęciem tych prac i nie można ich poprawiać ręcznie. Zewnętrzne odnośniki HTTP (54 630 wystąpień) oraz 973 odnośników zawierających fragmenty nie sprawdzono, dlatego nie twierdzimy, że „nie ma żadnych niedziałających odnośników” w całym repozytorium.

### Sklasyfikowane wyjątki grep

Celowo nie wykonano grep dającego dosłownie zero wyników. Pozostałe trafienia poza
chronioną lekcją migracyjną to:

- Negatywne asercje, że `Mcp-Session-Id` jest nieobecne: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, oraz testy Java i Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, który stwierdza, że `ping` i `logging/setLevel` są odrzucane.
- Treści historyczne lub objaśniające `2025-11-25` w `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` i `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` oraz `03-GettingStarted/tests/python/test_sampling.py` występowały w warstwie 1; obie usunięto w warstwie 2.
- Cała `translations/` treść, która jest generowana ponownie, a nie edytowana.

### Pliki angielskie wymagające ponownego wygenerowania tłumaczeń

Tłumaczone są wyłącznie pliki Markdown. `translations/` nie zostało zmodyfikowane.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Zmiany w plikach innych niż Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) oraz ten raport roboczy nie wymagają ponownego generowania.

## Wyniki warstwy 2 (PR usuwający)

Data: 2026-12-04. Gałąź `leestott-mcp-invalid-sample-removals`.
Baza: `leestott-migrate-samples-mcp-2026-07-28` na
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Rejestr [usunięć](#removal-ledger) dokumentuje każde faktyczne usunięcie i jego
zastąpienie. Bez aktualizacji SDK, nowych próbek programu nauczania ani ręcznych zmian tłumaczeń.

### Dowody walidacji usunięć

Lokalne środowisko uruchomieniowe: odizolowany CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, i httpx2 **2.16.2**.
Wersja dostawcy jest diagnostycznym zamiennikiem, a nie wersją
OpenAI 3.61.0 przypiętą w repozytorium; zob. ograniczenie poniżej. Nie obniżono wersji w żadnym manifeście.
Node 26.14.0 uruchamia bezpośrednio buforowany program startowy Inspector 2.17.0, z
`MCP_CATALOG_PATH` ograniczonym do artefaktów sesji, a nie katalogu domowego użytkownika.
Wszystkie poniższe polecenia uruchamiano z katalogu głównego repozytorium, o ile nie podano inaczej.

| Kontrola | Polecenie lub dowód | Wynik |
| --- | --- | --- |
| Ukierunkowana kontynuacja/regresje uwierzytelniania | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 zaliczonych w 4,20 s; bez ostrzeżeń |
| Zachowany zestaw testów Python dla modułu 03 | Te same flagi ostrzeżeń z `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 zaliczonych w 39,72 s; rzeczywisty stdio SDK/HTTP, granica bezpośredniego dostawcy zamockowana, bez ostrzeżeń |
| Zbieranie testów, zależności, składnia | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | Zebrano 47 testów; brak błędnych wymagań; kod wyjścia 0 |
| Wybór zestawu testów i rejestr | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 zaliczonych; wybrano 30 wykonywalnych katalogów głównych zestawów; brak katalogu głównego wycofanej próbki |
| Istniejące, aktualne zastąpienie MRTR | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Kod wyjścia 0; `Protocol: 2026-07-28 complete`, siedem narzędzi, zasób/wyniki promptów, `beginner brief about weather`, trzy obserwacje |
| Inspector, fixture wyłącznie testowy | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; powtórzono z `--method tools/call --tool-name list_records` | Wyświetla `record` i `list_records`; zwraca pustą listę, `isError: false`; kod wyjścia 0 |
| Inspector, zachowany serwer MRTR | To samo `tools/list` polecenie z `05-AdvancedTopics/samples/advanced_server.py` | Siedem aktualnych narzędzi; kod wyjścia 0. Interaktywne elicitation sprawdzono testami klienta SDK/a nie tym wywołaniem CLI |
| Wszystkie lokalne angielskie odnośniki i kotwice | Tylko do odczytu `md_link_audit.py --english` z sesji warstwy 1, raport JSON w tej sesji | 177 angielskich plików Markdown, 1 696 lokalnych odnośników, 0 brakujących celów, 0 błędnych fragmentów; nie pobrano 1 061 zewnętrznych odnośników |
| Lokalne cele w całym repozytorium | Wbudowany audyt PowerShell/koordynatora, po przygotowaniu usunięć | 8 372 pliki Markdown, 36 370 kandydatów na lokalne miejsca docelowe, brak brakujących angielskich celów; 2 468 brakujących celów w wygenerowanych tłumaczeniach |
| Chronione pliki i usunięcia | `git diff --cached --exit-code` dotyczące tłumaczeń, przetłumaczonych obrazów, lekcji z informacjami o zmianach oraz obu lekcji zastępujących moduł 05; sprawdzenie istnienia w systemie plików wszystkich usuniętych ścieżek | Chroniona treść bez zmian; usunięte cele nie istnieją |

Zachowany zakres: wyniki pośrednie `input_required` i końcowe, wykrywanie,
wskazówki dotyczące pamięci podręcznej, błędy nieobsługiwanych wersji, brak możliwości elicitation,
zmieniony/wygasły stan, zmienione argumenty, ponowne użycie z niewłaściwym narzędziem, uwierzytelnione
powiązanie podmiotu, zaakceptowane/odrzucone/anulowane dane wejściowe oraz identyczne ponowne odtworzenie.
Surowe ponowienia autoryzacji używają teraz nowych identyfikatorów JSON-RPC. Istniejące negatywne
asercje przewodu dotyczące usuniętych nagłówków/i metod pozostają niezmienione.

### Pozostałe ograniczenia dotyczące usunięć

- **Lint Markdown nie przechodzi bez problemów.** Domyślne `markdownlint-cli2` dla dziesięciu
  zmienionych plików Markdown wykazuje 757 problemów wobec 747 w bazie warstwy 1
  Tylko MD013 (długość wiersza 80 kolumn) występuje w dodanych wierszach, głównie w
  wymaganych tabelach/z dowodami; brak nowych błędów reguł innych niż długość.
  Repozytorium zaleca rozsądną długość wierszy, a nie sztywny limit. Istniejącego
  formatowania nie zmieniano w ramach tej warstwy usuwania.
- **Dokładny lokalny zestaw zależności: NIEZWERYFIKOWANY.** Skonfigurowane proxy pakietów
  udostępnia OpenAI tylko do wersji 3.60.0, więc instalacja niezmienionego
  `openai==3.61.0` wymagania kończy się niepowodzeniem. Bezpośredni dostęp do PyPI nie przechodzi uzgadniania TLS z
  `files.pythonhosted.org`. W uruchomieniu 47 testów użyto diagnostycznej wersji OpenAI 3.60.0;
  nie potwierdza ono dokładnej przypiętej wersji dostawcy. Nie użyto niezabezpieczonego obejścia TLS,
  zmiany ustawień współdzielonego komputera ani zmiany przypiętej wersji w repozytorium.
- **Wygenerowane tłumaczenia wymagają ponownego wygenerowania.** 2 468 brakujących lokalnych
  celów obejmuje 2 413 celów z poziomu bazowego oraz **55 nowych nieaktualnych odnośników**:
  `translations/<language>/03-GettingStarted/02-client/README.md` nadal prowadzi
  do `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Angielskie źródło klienta wskazuje teraz działające rozwiązanie. Wygeneruj ponownie
  wszystkie 55 odpowiedników zamiast edytować je ręcznie lub zachowywać fałszywy atrapowy kod.
- **Zakres odnośników.** Audyt wyrażeń regularnych w całym repozytorium nie pobiera 54 491 kandydatów na
  odnośniki zewnętrzne ani nie weryfikuje 981 kandydatów zawierających fragmenty.
  Osobny audyt angielskich plików sprawdza lokalne fragmenty Markdown, a nie wszystkie
  przetłumaczone kotwice ani całą wyrenderowaną witrynę. Liczby kandydatów różnią się od
  wyników wstępnego audytu, ponieważ fałszywe trafienia w kodzie w tekście są filtrowane wcześniej.
  Dotyczy to braku niedziałających lokalnych odnośników w wersji angielskiej, a nie całego repozytorium.
- **Niezmienione środowiska uruchomieniowe próbek.** Rust, Java i C# nie były uruchamiane lokalnie;
  nie zainstalowano odpowiedniego SDK, a ich kod źródłowy nie uległ zmianie.
  Wywołania dostawcy na żywo i autoryzacja w chmurze pozostają **NIEZWERYFIKOWANE** bez
  danych uwierzytelniających. Nowy fixture służy wyłącznie do testów, a nie jako wdrażalna nowa lekcja.
- **Celowo nie twierdzimy, że dosłowne wyszukiwanie „zero-grep”.** Usunięte nazwy funkcji
  występują w testach negatywnych, dokumentacji historycznej, wyjaśnieniach dotyczących wycofania,
  chronionej lekcji what's-changed, niezmiennych tłumaczeniach oraz nazwie narzędzia
  Apps. Aktywne implementacje Sampling z lekcji 14 zostały usunięte; nazw
  nie ukrywano, aby sztucznie uzyskać zerowy wynik wyszukiwania.

### Angielskie źródła do ponownego wygenerowania dla warstwy 2

Wygeneruj ponownie te zmienione angielskie źródła w wymienionych poniżej
językach docelowych; nie edytuj ręcznie przetłumaczonych plików:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Uzgodnij lub usuń nieaktualne wygenerowane odpowiedniki tych usuniętych źródeł
za pośrednictwem procesu tłumaczenia:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Ten raport roboczy oraz pliki fixture w formacie innym niż Markdown/konfiguracji/i testów nie
wymagają ponownego generowania tłumaczeń. Istniejące wygenerowane odnośniki mogą pozostać nieaktualne
do czasu uruchomienia tego procesu; w tym PR nie przedstawiamy ich jako naprawionych.

### Prośba o porządkowanie tłumaczeń: zablokowana

W ramach dalszych działań poproszono o usunięcie nieaktualnych tłumaczeń. Kontrola ścieżek śledzonych
wykazała **165 faktycznie osieroconych przetłumaczonych plików**: trzy usunięte ścieżki README po angielsku
mają odpowiedniki we wszystkich 55 wygenerowanych językach.
55 przetłumaczonych głównych plików README lekcji 14 nadal ma źródło angielskie (w postaci
zastępczej notatki), podobnie jak 55 lekcji klienta zawierających nieaktualne odnośniki do Rust
. Te 110 plików wymaga ponownego wygenerowania, a nie usunięcia w całości.

Udokumentowany proces Co-op Translator nie jest dostępny w tej gałęzi:
`.github/workflows/` zawiera tylko `samples-ci.yml`. Bieżąca lista
procesów repozytorium również nie obejmuje procesu/porządkowania tłumaczeń. W związku z tym
nie można było przeprowadzić automatycznego porządkowania. Nie dokonano ręcznych zmian w wygenerowanych plikach ani nie zastosowano obejścia w postaci skryptu
usuwającego pliki. Opiekunowie repozytorium muszą przywrócić
zatwierdzony proces tłumaczenia, aby uzgodnić 165 osieroconych plików i
ponownie wygenerować pliki źródłowe, których to dotyczy; ten PR nie twierdzi, że to zrobiono.

## Wyniki warstwy 3 (PR z funkcją)

Data: 2026-12-04. Nowe przykłady używają istniejących wersji docelowych przypiętych w repozytorium, zamiast obniżać je do wersji minimalnych, w których pojawiła się obsługa. Nie edytowano wygenerowanych tłumaczeń.
zamiast obniżać je do wersji minimalnych, w których pojawiła się obsługa. Nie edytowano wygenerowanych tłumaczeń.

### Przykład bezstanowego rdzenia

Dodano [03.17](../03-GettingStarted/17-stateless-core/README.md) w Pythonie,
TypeScript i C# serwery oraz klientów SDK. Dwa niezależne nasłuchujące HTTP
korzystają ze współdzielonego, ograniczonego magazynu w pamięci procesu; trzeci nasłuchujący przekazuje żądania metodą round-robin.
Dowodzi to obsługi uchwytów między nasłuchującymi, a nie trwałego magazynu w oddzielnych procesach.
Wszystkie nasłuchujące są dostępne wyłącznie przez loopback. Publiczne dane uwierzytelniające używane w przykładzie nie służą do rzeczywistego
uwierzytelniania, a `clientInfo` nigdy nie dostarcza właściciela.

| Implementacja | Nowe przypięte wersje | Dowody kompilacji/i uruchomienia | Inspector 2.17.0, nowoczesne STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Pięć testów przeszło na Pythonie 3.13.17 z `-W error`; lokalnie użyto httpx2 2.16.2, dlatego walidacja HTTP z dokładnie przypiętą wersją jest **NIEZWERYFIKOWANA** | `tools/list` oraz `tools/call create_basket` przeszło w tym samym środowisku diagnostycznym |
| TypeScript | modułowy klient/serwer/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; pięć testów przeszło na Node 26.14.0 | `tools/list` i `tools/call create_basket` przeszło |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | kompilacja SDK 10.0.404: zero ostrzeżeń/błędów; pięć testów przeszło | `tools/list` i `tools/call create_basket` przeszło |

Polecenia znajdują się w pliku README każdego języka. Wspólny sterownik testów korzystający ze standardowej biblioteki
uruchamia rzeczywiste implementacje SDK i rejestruje rzeczywisty ruch HTTP
klienta SDK. Weryfikuje wykrywanie, metadane w każdym żądaniu, zgodne nagłówki routingu,
nagłówki `complete`, prywatne/wskazówki listy narzędzi z TTL równym zero, stabilną kolejność narzędzi,
nieobsługiwaną wersję (`-32022`), brakujące metadane (`-32602`), niezgodność
nagłówka (`-32020`), kontynuację między replikami, odmowę dla niewłaściwego właściciela, niedozwolone
klucze dokumentów, idempotentne dodawanie oraz odrzucanie żądań na lokalnej granicy HTTP.
Nowe procesy STDIO niezależnie sprawdzają odrzucanie nieobsługiwanej wersji przy otwieraniu.

Podczas przeglądu wykryto błąd bramy TypeScript, który był maskowany przez normalizację nagłówków w rejestratorze testów.
Bezpośrednie żądania chunked odtworzyły błąd HTTP 500 przed
poprawką. Brama usuwa teraz przychodzący `Transfer-Encoding` nagłówek
wraz z `Content-Length` przed przekazaniem zbuforowanej treści za pomocą `fetch`.
Wspólny test między replikami wysyła rzeczywiste żądania tworzenia i kontynuacji typu chunked bezpośrednio przez wszystkie trzy bramy, bez rejestratora.
bez rejestratora.

Przywrócenie dokładnie przypiętych wersji Pythona nie powiodło się z powodu skonfigurowanego serwera proxy, ponieważ kończy działanie na httpx2 2.16.2.
Bezpieczna ponowna próba z PyPI znalazła wersję 2.17.0, ale uzgadnianie TLS z files.pythonhosted.org nie powiodło się.
Nie obniżono przypiętych wersji ani nie wyłączono weryfikacji TLS. Później CI z dokładnie przypiętymi wersjami zakończyło się powodzeniem, jak odnotowano poniżej. Dzienniki zamykania C w Inspectorze
później CI z dokładnie przypiętymi wersjami zakończyło się powodzeniem, jak odnotowano poniżej. Dzienniki zamykania C w Inspectorze# zawierają anulowanie automatycznej subskrypcji; polecenia kończą się kodem zero.
To nie jest ostrzeżenie o wycofaniu ani lekcja o subskrypcjach, którą przetestowano.
To nie jest ostrzeżenie o wycofaniu ani lekcja o subskrypcjach, którą przetestowano.

### Przykład wieloetapowej wymiany

Dodano [03.18](../03-GettingStarted/18-multi-round-trip/README.md) w tych samych trzech
językach i z tymi samymi przypiętymi wersjami SDK/oraz środowiska uruchomieniowego. Tylko do odczytu `preview_note` narzędzie
prosi o wybór niesensytywnego stylu. Python/i TypeScript jawnie ponawiają próby;
C# korzysta z procedury obsługi danych wejściowych SDK. Wszyscy klienci czekają na decyzję.

| Implementacja | Ochrona stanu i obsługa uprawnień | Dowody kompilacji/i uruchomienia | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, losowy klucz, powiązanie z wywołującym/żądania, TTL wynoszący dziesięć minut; jawna kontrola uprawnienia form | Pięć testów przeszło z `-W error`; lokalne httpx2 2.16.2 oznacza, że walidacja z dokładnie przypiętą wersją 2.17.0 jest **NIEZWERYFIKOWANA** | Wykrywanie nowoczesnego STDIO i `tools/list` przeszło |
| TypeScript | podpisany kodek SDK, losowy klucz, powiązanie z wywołującym/metody, sprawdzony temat narzędzia/i TTL; SDK sprawdza uprawnienia przy każdym nowym żądaniu danych wejściowych | Kompilacja zakończona powodzeniem; pięć testów przeszło | Wykrywanie nowoczesnego STDIO i `tools/list` przeszło |
| C# | Efemeryczna, ograniczona czasowo ochrona danych, powiązanie z wywołującym/metody/narzędzia/i tematu; jawny wyjątek dotyczący uprawnień | Kompilacja: zero ostrzeżeń/błędów; pięć testów przeszło | Wykrywanie nowoczesnego STDIO i `tools/list` przeszło |

Zakres testów obejmuje surowe `input_required` i `complete` wyniki, brakujące/uprawnienie form przekazane wyłącznie w URL
kontrole uprawnień przy ponownym wyświetleniu, akceptację/odmowę/anulowanie, nieprawidłowy
styl, brak odpowiedzi, zmodyfikowany stan, wygaśnięcie, innego wywołującego/temat oraz
bezpieczne ponowne odtworzenie podglądu tylko do odczytu. Testowane są rzeczywiste klienty SDK przez
STDIO i HTTP, w tym odmowa/anulowanie/nierozpoznane dane wejściowe. Zarejestrowany ruch HTTP
potwierdza nowe identyfikatory ponowień, dokładne echo stanu, niezmienione argumenty,
`inputResponses`, uprawnienia form, metadane i nagłówki routingu.
Uruchomienia Inspectora potwierdzają wyłącznie wykrywanie, **a nie** interaktywną realizację.

Python i C# odrzucają brak uprawnienia form przy każdym wywołaniu narzędzia. TypeScript
sprawdza uprawnienie przy nowym żądaniu danych wejściowych; kompletny wynik po istniejącej odpowiedzi nie
wymaga ponownej kontroli uprawnienia danych wejściowych. Żaden język nie traktuje integralności stanu jako
wymuszania jednokrotnego użycia. Tokeny TypeScript są podpisane, a nie szyfrowane. Wszystkie klucze
są lokalne dla procesu; nie twierdzimy, że przetestowano produkcyjną tożsamość, trwały magazyn nonce, rozproszoną
usługę kluczy ani zewnętrznego dostawcę.

### Pozostałe braki i granice walidacji

- Istnieje implementacja P1 i obsługa w głównych językach. Wykonywanie dokładnie przypiętych
  zależności Pythona jest nadal blokowane przez lokalne środowisko, a nie przez braki SDK;
  później testy CI dla Linuksa z dokładnie przypiętymi wersjami obu nowych przykładów Pythona zakończyły się powodzeniem.
  Osobno CI dla Linuksa warstwy 2 zainstalowało mcp 2.3.0 i zaliczyło 47 wspólnych testów
  ([uruchom przebieg 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  nie stanowi to dowodu dla tych nowych przykładów ani httpx2 2.17.0.
- Odłożono subskrypcje P2, Tasks, propagację OpenTelemetry, zaawansowane testy JSON Schema,
  izolację trafień pamięci podręcznej oraz dodatkowe przykłady językowe/uwierzytelniania Apps
  Nie powielano istniejących przykładów Apps/CIMD w TypeScript.
  Ograniczenie rozszerzenia nowoczesnego klienta Java 2.2 pozostaje odrębnie
  potwierdzonym brakiem w informacjach o wydaniu; nie wyciągano nowych wniosków o nieobsługiwanych SDK.
- Obie rodziny są zarejestrowane w istniejącym mechanizmie CI przykładów. Zmiany wspólnego
  sterownika wybierają wszystkie sześć przykładów; testy właściwe dla lekcji wybierają
  odpowiadające im warianty w trzech językach. Zestaw testów selektora zalicza 53 testy.
- Wszystkie osiem nowych plików README przechodzi markdownlint-cli2 0.24.2 z wyłączonym MD013,
  ponieważ repozytorium nie narzuca sztywnego limitu długości wiersza. Dokumentacja zależności
  `node_modules` jest wykluczona.
- Lokalne cele i fragmenty nagłówków w angielskich źródłach są sprawdzane osobno od
  zewnętrznych adresów URL i wygenerowanych tłumaczeń. Audyt źródeł przygotowanych do commita sprawdził
  185 angielskich plików i 1748 lokalnych odnośników: zero brakujących celów i zero nieprawidłowych
  fragmentów; nie pobrano 1087 zewnętrznych odnośników. Dostępność zewnętrznych adresów HTTP i
  naprawa wygenerowanych tłumaczeń pozostają **NIEZWERYFIKOWANE** w tym miejscu; nadal obowiązuje blokada porządkowania warstwy 2
  . Nie twierdzimy, że w całym repozytorium nie ma żadnych niedziałających odnośników.
- Powtórzony audyt wzorca śledzonych plików nadal wykrywa objaśnienia historyczne,
  testy negatywne, istniejącą treść zapewniającą zgodność oraz wygenerowane tłumaczenia.
  Nowe serwery nie implementują usuniętych operacji; asercje braku we
  wspólnym sterowniku są zamierzone. Nie usunięto historycznej ewidencji, aby
  sztucznie uzyskać dosłowny wynik wyszukiwania równy zero.

### Dalsze działania dotyczące bezpieczeństwa

Analiza otwartych zgłoszeń nie wykazała żadnego zwykłego otwartego zgłoszenia dotyczącego luki w zabezpieczeniach.
Alerty Dependabot 1599/i 1601 wskazują `python-dotenv==1.2.1` na zależności w Pythonowym
kliencie modelu i rozwiązaniach z ograniczonym uwierzytelnianiem. Osobny commit przypina obie do wersji 1.2.2,
pierwszego wydania zawierającego poprawkę dla
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Sześć ukierunkowanych testów klienta modelu/uwierzytelniania zakończyło się powodzeniem przy traktowaniu ostrzeżeń jako błędów.
Przykłady wczytują pliki dotenv; nie znaleziono użycia objętych poradą API przepisujących dane
i nie stwierdzamy, że przykłady można wykorzystać do ataku.

Bieżące kontrole GitHub pokazują, że alerty 1599/i 1601 nadal są otwarte, dopóki ta poprawka nie trafi do gałęzi domyślnej
i nie zostanie ponownie przeskanowana. Alerty 1602/i 1603 są już naprawione po tym, jak usunięcie z lekcji 14
trafiło do main; alert 1310 jest już naprawiony. Żadnych alertów nie zamknięto ręcznie.

Końcowe przywrócenie zależności npm ujawniło również dwie przechodnie `cross-spawn` porady bezpieczeństwa w
obu nowych plikach blokady TypeScript: krytyczną
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
oraz poważną [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Obie dotyczą rozwiązanej wersji 7.0.6 i zostały naprawione w 7.1.0. Klienci przykładów
uruchamiają ustalone pliki wykonywalne, zamiast przyjmować dowolne polecenia;
wykrycie problemu zależności nie oznacza, że wykazano możliwość ataku na przykład.

Skonfigurowane lustro npm nie zawiera wersji 7.1.0, a bezpośrednie połączenie TLS z rejestrem npm nie powiodło się.
Zgodnie z istniejącą konwencją z lekcji 3.05 oba nowe manifesty nadpisują teraz
`cross-spawn` zależność, wskazując archiwum wydania 7.1.0 z repozytorium upstream pod niezmiennym commitem
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Adnotowany tag wydania sprawdzono
za pośrednictwem GitHuba; tag nie jest weryfikowany przez GPG. npm wygenerował wpisy blokady i
wartości integralności SHA-512, a `npm ci` zweryfikowano archiwum. `npm ls cross-spawn`
wykazuje tylko wersję 7.1.0 w każdym przykładzie. Obie kompilacje i wszystkie dziesięć testów TypeScript
ponownie zakończyły się powodzeniem. Przypięte wersje MCP SDK pozostają bez zmian.

Późniejszy `npm audit --json` zakończył się błędem HTTP 429 w skonfigurowanym proxy audytowym.
Nie próbowano przeprowadzić powielonego audytu drugiego przykładu po osiągnięciu limitu
żądań. Dlatego świeży, pełny audyt npm jest **NIEZWERYFIKOWANY**, i nie stanowi
twierdzenia o zerowej liczbie luk; konkretne zakresy obu porad bezpieczeństwa i poprawioną wersję upstream
zweryfikowano niezależnie za pomocą GitHuba.

### Dowody z CI po otwarciu PR z funkcją

[Przebieg 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
zakończył się powodzeniem na rewizji `271314b463f09e460101b68ab10130c1373491f5`,
przed osobnym działaniem naprawczym dotyczącym cross-spawn. Wszystkie sześć zadań CI nowych przykładów zakończyło się powodzeniem.
Zadanie bezstanowego przykładu Pythona `145239511138` zainstalowało `httpx2==2.17.0` i zaliczyło
pięć testów w 5.978 s; zadanie MRTR `145239511018` zainstalowało tę samą dokładnie przypiętą wersję i
zaliczyło pięć testów w 9.536 s. Rozstrzyga to kwestię wykonywania z dokładnie przypiętymi wersjami dla tych
niezmienionych źródeł Pythona, nie ukrywając ograniczenia lokalnego lustra.
Wspólne zadanie Pythona `145239515462` zainstalowało dotenv 1.2.2 i zaliczyło 47 testów.
Późniejsze zmiany TypeScript ograniczone do zależności ponownie skompilowano i przetestowano
lokalnie; ten wcześniejszy przebieg CI nie stanowi dowodu dla ich końcowych plików blokady.

### Angielskie źródła do ponownego wygenerowania dla warstwy 3

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

Raport roboczy i kod/konfiguracja/pliki testowe nie wymagają tłumaczenia.
Warstwa usuwania została już scalona przez PR 1353; PR dotyczący funkcji jest kierowany do gałęzi main
bez zmiany bazy ani ponownego uwzględniania tych usunięć.

## Podział PR-ów i ponowne generowanie tłumaczeń

1. `chore(samples): migrate to MCP spec 2026-07-28`: ten wykaz, pozostałe
   migracje, zależne testy/dokumentacja i rzeczywiste dowody walidacji.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: usunięcia objęte zatwierdzonym zakresem
   notatki o zastępstwach, linki i rejestracje zestawów testów; podaj uzasadnienia.
3. `feat(samples): add MCP 2026-07-28 samples`: najpierw próbki P1, jeden commit na
   nową próbkę, uruchamialna zgodność językowa, a następnie P2 tylko tam, gdzie jest obsługiwana i zweryfikowana.

Każdy PR musi zawierać odpowiednie tabele, rzeczywiste zmiany wersji (w tym
„brak”, jeśli przypięte wersje już są zgodne), dowody wykonania, nierozwiązane problemy oraz
dokładne pliki anglojęzyczne wymagające ponownego wygenerowania tłumaczeń.
Kolejne PR-y zależą od poprzedniej warstwy; nie wprowadzaj nowej zawartości, zanim
warstwa usuwania nie zostanie sprawdzona. Nie scalaj automatycznie żadnego PR-a.

Rzeczywista lista angielskich źródeł dla warstwy 1 znajduje się w sekcji
[Wyniki warstwy 1](#english-files-needing-translation-regeneration); lista dla warstwy 2 znajduje się w sekcji
lista w sekcji [Wyniki warstwy 2](#english-sources-for-layer-2-regeneration).
Warstwa 3 musi dodać własną `git diff --name-only` listę. Odpowiadające jej wygenerowane
języki to: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Ponowne generowanie może być też potrzebne w przypadku anglojęzycznych migracji sprzed tej migawki:
2 896 odpowiadających im tłumaczeń nadal zawiera terminologię protokołu. Ta liczba jest
wskaźnikiem z wykazu, a nie dowodem na to, że wszystkie te tłumaczenia są niepoprawne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->