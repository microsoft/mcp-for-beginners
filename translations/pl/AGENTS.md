# AGENTS.md

## Przegląd projektu

**MCP dla początkujących** to otwarty program edukacyjny do nauki Model Context Protocol (MCP) — ustandaryzowanego frameworka do interakcji między modelami AI a aplikacjami klienckimi. To repozytorium zawiera obszerne materiały edukacyjne z praktycznymi przykładami kodu w wielu językach programowania.

### Kluczowe technologie

- **Języki programowania**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Frameworki i SDK**: 
  - Modułowy MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, wcześniej FastMCP) dla Pythona
  - LangChain4j (Java)
- **Bazy danych**: PostgreSQL z rozszerzeniem pgvector
- **Platformy chmurowe**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Narzędzia do budowania**: npm, Maven, pip, Cargo
- **Dokumentacja**: Markdown z automatycznym tłumaczeniem na wiele języków (ponad 48 języków)

### Architektura

- **13 modułów programu nauczania (00-12)**: Sekwencyjna ścieżka nauki od podstaw do zaawansowanych zagadnień
- **Laboratoria praktyczne**: Praktyczne ćwiczenia z kompletnym kodem rozwiązań w wielu językach
- **Projekty przykładowe**: Działające implementacje serwerów i klientów MCP
- **System tłumaczeń**: Zautomatyzowany przepływ pracy GitHub Actions obsługujący wiele języków
- **Zasoby graficzne**: Scentralizowany katalog obrazów z przetłumaczonymi wersjami

## Bieżące wersje MCP

Sprawdzone **2026-12-04 (UTC)** na podstawie poniższych oficjalnych źródeł. Są to
docelowe wersje migracji, a nie twierdzenie, że każdy przykład został już zmigrowany.
Strona główna specyfikacji i pełna opublikowana historia wydań
wskazują **2026-07-28** jako najnowszą stabilną wersję. Nie kieruj się
wersją roboczą ani kandydatem do wydania.

| Komponent | Wersja docelowa | Obsługa protokołu lub zasady dotyczące środowiska uruchomieniowego | Oficjalne źródło |
|---|---|---|---|
| Specyfikacja MCP | `2026-07-28` | Bieżąca stabilna wersja | [Specyfikacja](https://modelcontextprotocol.io/specification/2026-07-28), [wydania](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [dziennik zmian](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Użyj bieżącego `MCPServer` API i sprawdź docelowy protokół | [Wydanie](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Używaj modułowych pakietów klienta, serwera i rdzenia; nie używaj starszego adaptera w nowych przykładach | [Wydanie](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Adapter Node dla JavaScript | `2.1.2` | Wydania adaptera mają własną numerację wersji | [Wersje pakietów SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Sprawdź nowoczesne wykrywanie i negocjację przy każdym żądaniu, a nie tylko wersję pakietu; 2.4.1 (2026-12-04) naprawia serializację adnotowanej zawartości, zapisuje właściwości zdefiniowane przez użytkownika jako null i naprawia podwójne kodowanie base64 w próbkowaniu; rozszerzenie Tasks to osobny `ModelContextProtocol.Extensions.Tasks` pakiet 2.4.1 (zależność o dokładnie określonej wersji) | [Wydanie](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Użyj `io.modelcontextprotocol.modern`; starsze API nie jest wersją docelową | [Wydanie](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Wybierz `MODERN` jawnie; starsza wartość domyślna nie potwierdza zgodności | [Wydanie](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Po migracji API sprawdź działanie zgodne z docelowym protokołem | [Wydanie](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, jeśli potrzebny jest zamiennik w Go | `1.9.0` | Obsługuje docelową wersję; nie dodawaj kolejnego języka bez uzasadnienia związanego z daną lekcją | [Wydanie](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Użyj tego stabilnego wydania, a nie starszej wersji domyślnej z mirrora pakietów | [Wydanie](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Zestaw testów zgodności projektu upstream | `0.2.0-alpha.12` (zatwierdzenie `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Przypięto w [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml). Oczekiwane niepowodzenia są ujęte w bazie w [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Przypięta wersja przedpremierowa: tag npm `latest` tag (`0.1.16`) pochodzi sprzed `2026-07-28` i nie ma dla niego zestawu wymagań. Przypnij ponownie stabilne wydanie, gdy będzie obejmować `2026-07-28` | [Repozytorium testów zgodności](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Sprawdzono najnowsze wydanie LTS; używaj tego samego celu w instrukcjach przykładów i CI | [Indeks wydań](https://nodejs.org/dist/index.json) |
| SDK .NET / środowisko uruchomieniowe | `10.0.404` / `10.0.15` | Bieżący aktywny kanał LTS; ustaw jako cel `net10.0` | [Metadane wydania](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Najnowsza rodzina Java LTS to 25 | [Rodziny LTS](https://api.adoptium.net/v3/info/available_releases), [wydanie](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Obsługiwane wydanie CPython wybrane w celu powtarzalnej walidacji przykładów; nie oznacza to, że 3.13 jest najnowszym wydaniem pośrednim | [Wydania dla Windows](https://www.python.org/downloads/windows/), [wydanie](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Sprawdzono bieżący stabilny kompilator | [Manifest kanału stabilnego](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Każda bieżąca lekcja i plik README przykładu muszą zawierać informację:

> Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj [dziennika zmian wersji](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
jako listy kontrolnej migracji. Sama aktualizacja SDK nie wystarczy: przetestuj
`server/discover`, metadane żądań, `resultType`, błędy wersji oraz każdą
funkcję udostępnianą przez przykład. Zaktualizuj lub zastąp przykłady, zamiast przedstawiać
starsze zachowanie protokołu jako bieżące. Uwidocznij nieuniknione blokery i
oznacz niewykonane kontrole jako **NIEZWERYFIKOWANE** oraz podaj przyczynę.

Poprawne wywołanie w MCP Inspector, pomyślne przywrócenie pakietów i zaliczony
scenariusz testowy projektu upstream odpowiadają na trzy różne pytania: „czy
ten element odpowiada na to wywołanie?”, „czy te pakiety można rozwiązać?” i „czy
ta implementacja spełnia kontrole tego scenariusza?”. Nie przedstawiaj jednego z nich jako dowodu
na inny.

**Historia audytów:** Wcześniejsze audyty i analizy luk z podanymi datami pozostają w historii
dla zachowania identyfikowalności. Jeśli nowszy audyt lub ta tabela są sprzeczne ze starszym
źródłem, nowsze źródło z datą ma pierwszeństwo. Aktualizując stronę, która odwołuje się do starszego audytu, wyraźnie to zaznacz,
zamiast usuwać wcześniejszy zapis.

## Polecenia konfiguracji

To repozytorium koncentruje się na dokumentacji. Większość konfiguracji odbywa się w poszczególnych projektach przykładowych i laboratoriach.

### Konfiguracja repozytorium

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Praca z projektami przykładowymi

Projekty przykładowe znajdują się w:
- `03-GettingStarted/samples/` - przykładach specyficznych dla danego języka
- `03-GettingStarted/01-first-server/solution/` - pierwszych implementacjach serwera
- `03-GettingStarted/02-client/solution/` - implementacjach klienta
- `11-MCPServerHandsOnLabs/` - kompleksowych laboratoriach integracji z bazą danych

Każdy projekt przykładowy zawiera własne instrukcje konfiguracji:

#### Projekty/TypeScript/JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Projekty Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Projekty Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Przepływ pracy programistycznej

### Gotowość na MCP 7-28

#### Lista kontrolna gotowości repozytorium

- [x] **Przejrzystość dla nowych współtwórców**: Ten plik określa cel repozytorium,
  jego strukturę, zasady współtworzenia oraz ścieżki konfiguracji przykładów.
- [x] **Polecenia kompilacji,/testów/i lintowania z dokładnymi flagami**:
  - Lintowanie dokumentacji repozytorium:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Audyt wzorców linków w dokumentacji repozytorium:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Walidacja przykładu TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Walidacja przykładu Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Walidacja przykładu Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Jeden realistyczny przepływ pracy, który można przekształcić w narzędzie MCP**:
  `validate_curriculum_change`
- [x] **Dane wejściowe/i wyjściowe są jasno określone** (patrz specyfikacja poniżej).
- [x] **Uprawnienia i tryby awarii są udokumentowane** (patrz specyfikacja poniżej).
- [x] **Możliwość testowania w CI jest jasno określona** (deterministyczne polecenia, jawne
  kody wyjścia i dane wyjściowe odczytywane maszynowo).

#### Kandydat na przepływ pracy narzędzia MCP: `validate_curriculum_change`

##### Cel

Walidacja zmian w dokumentacji programu nauczania i kondycji reprezentatywnego kodu
przykładowego przed scaleniem.

##### Dane wejściowe

- `changed_paths: string[]` (wymagane) - ścieżki względne zmienione w PR.
- `run_docs_lint: boolean` (domyślnie `true`)
- `run_links_audit: boolean` (domyślnie `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (domyślnie: wszystkie `false`)

##### Dane wyjściowe

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Uprawnienia

- Odczyt plików obszaru roboczego i zapis artefaktów wygenerowanych przez narzędzie (np. raportów lintowania
  i dzienników testów) wyłącznie; bez zapisu do `translations/` ani
  `translated_images/`.
- Uruchamianie lokalnych poleceń powłoki.
- Opcjonalny dostęp do sieci wyłącznie na potrzeby przywracania pakietów (`npm ci`,
  `python -m pip install`, `mvn` i rozwiązywania zależności).
- Brak uprawnień do wypychania zmian, scalania lub modyfikowania `translations/` ani
  `translated_images/`.

##### Tryby awarii

- `E_NO_INPUT_PATHS`: `changed_paths` puste.
- `E_INVALID_PATH`: ścieżka wejściowa wychodzi poza katalog główny repozytorium.
- `E_LINT_FAILED`: lintowanie Markdown kończy się kodem różnym od zera.
- `E_LINK_AUDIT_FAILED`: polecenie audytu linków kończy się kodem różnym od zera.
- `E_SAMPLE_TEST_FAILED`: testy przykładu/lub kompilacja kończą się kodem różnym od zera.
- `E_TIMEOUT`: przekroczono skonfigurowany limit czasu polecenia.

##### Zalecana umowa CI

Aby zautomatyzować walidację, skonfiguruj zadanie CI, które:

- Uruchamia się przy żądaniach ściągnięcia dotyczących zmian w `*.md`, kodzie przykładów lub tym pliku.
- Uruchamia dokładnie powyższe polecenia.
- Zachowuje dzienniki jako artefakty.
- Kończy się niepowodzeniem przy każdym kodzie wyjścia różnym od zera.

#### Jeśli dostarczasz serwer MCP z tego repozytorium

- [ ] Zapoznaj się z końcowym `2026-07-28` dziennikiem zmian MCP:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Sprawdź, czy wybrane wydanie SDK obsługuje MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Usuń założenia dotyczące sesji i uzgadniania połączenia; traktuj każde żądanie jako
  samodzielne:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Wysyłaj `Mcp-Method` i `Mcp-Name` nagłówki w surowych żądaniach HTTP:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Zwracaj Invalid Params (`-32602`) w przypadku brakującego zasobu.
- [ ] Przeprowadź migrację przestarzałych Roots, Sampling, Logging i Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Używaj rozszerzenia Tasks zamiast dawnego eksperymentalnego API rdzenia:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Sprawdź autoryzację pod kątem wzmocnienia zabezpieczeń OAuth i OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Struktura dokumentacji

- **Moduły 00-12**: Główne materiały programu nauczania w kolejności sekwencyjnej (moduł 12 jest `12-tooling`)
- **tłumaczeniami/**: Wersje językowe (generowane automatycznie, nie edytuj bezpośrednio)
- **translated_images/**: Zlokalizowane wersje obrazów (generowane automatycznie)
- **obrazy/**: Obrazy źródłowe i diagramy

### Wprowadzanie zmian w dokumentacji

1. Edytuj wyłącznie angielskie pliki Markdown w katalogach modułów w katalogu głównym (00-12)
2. W razie potrzeby zaktualizuj obrazy w katalogu `images/` directory
3. GitHub Action co-op-translator automatycznie wygeneruje tłumaczenia
4. Tłumaczenia są generowane ponownie po wypchnięciu zmian do gałęzi main

### Praca z tłumaczeniami

- **Tłumaczenie automatyczne**: Przepływ pracy GitHub Actions obsługuje wszystkie tłumaczenia
- **NIE edytuj ręcznie plików** w katalogu `translations/` directory
- Metadane tłumaczeń są osadzone w każdym przetłumaczonym pliku
- Obsługiwane języki: ponad 48, w tym arabski, chiński, francuski, niemiecki, hindi, japoński, koreański, portugalski, rosyjski, hiszpański i wiele innych

## Instrukcje testowania

### Walidacja dokumentacji

Ponieważ jest to przede wszystkim repozytorium dokumentacji, testowanie koncentruje się na:

1. **Audyt wzorców linków**: Wyświetlenie listy linków Markdown do przeglądu

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Walidacja przykładów kodu**: Sprawdzenie, czy przykłady kodu się kompilują/uruchamianiu

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lintowanie Markdown**: Sprawdzenie spójności formatowania

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Testowanie projektów przykładowych

Każdy przykład specyficzny dla danego języka zawiera własne podejście do testowania:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## Wytyczne dotyczące stylu kodu

### Styl dokumentacji

- Używaj jasnego języka przystępnego dla początkujących
- W stosownych przypadkach zamieszczaj przykłady kodu w wielu językach
- Stosuj dobre praktyki Markdown:
  - Używaj nagłówków w stylu ATX (`#` składni)
  - Używaj bloków kodu z ogrodzeniami i identyfikatorami języka
  - Dodawaj opisowy tekst alternatywny do obrazów
  - Zachowuj rozsądną długość wierszy (brak sztywnego limitu, ale zachowaj rozsądek)

### Styl przykładów kodu

#### TypeScript/JavaScript
- Używaj modułów ES (`import`/`export`)
- Stosuj konwencje trybu ścisłego TypeScript
- Dodawaj adnotacje typów
- Używaj ES2022

#### Python
- Stosuj wytyczne dotyczące stylu PEP 8
- W razie potrzeby używaj wskazówek dotyczących typów
- Dodawaj docstringi do funkcji i klas
- Korzystaj z nowoczesnych funkcji Pythona (3.10+, minimalna obsługiwana wersja `mcp` SDK)

#### Java
- Stosuj konwencje Spring Boot
- Korzystaj z funkcji Java 21
- Stosuj standardową strukturę projektu Maven
- Dodawaj komentarze Javadoc

### Organizacja plików

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## Kompilacja i wdrażanie

### Wdrażanie dokumentacji

Repozytorium korzysta z GitHub Pages lub podobnej usługi do hostowania dokumentacji (w stosownych przypadkach). Zmiany w gałęzi głównej uruchamiają:

1. przepływ pracy tłumaczeniowej (`.github/workflows/co-op-translator.yml`)
2. automatyczne tłumaczenie wszystkich angielskich plików Markdown
3. lokalizację obrazów w razie potrzeby

### Nie jest wymagany proces kompilacji

To repozytorium zawiera przede wszystkim dokumentację w formacie Markdown. W przypadku podstawowych treści programu nauczania nie jest potrzebna kompilacja ani etap budowania.

### Wdrażanie przykładowych projektów

Poszczególne przykładowe projekty mogą zawierać instrukcje wdrażania:
- Zobacz `03-GettingStarted/09-deployment/` wskazówki dotyczące wdrażania serwera MCP
- przykłady wdrażania w Azure Container Apps w `11-MCPServerHandsOnLabs/`

## Wytyczne dotyczące współtworzenia

### Proces zgłaszania pull requestów

1. **Utwórz fork i sklonuj repozytorium**: Utwórz fork repozytorium i sklonuj go lokalnie
2. **Utwórz gałąź**: Używaj opisowych nazw gałęzi (np. `fix/typo-module-3`, `add/python-example`)
3. **Wprowadź zmiany**: Edytuj wyłącznie angielskie pliki Markdown (nie tłumaczenia)
4. **Przetestuj lokalnie**: Sprawdź, czy pliki Markdown wyświetlają się poprawnie
5. **Prześlij PR**: Używaj jasnych tytułów i opisów PR
6. **CLA**: Podpisz umowę Microsoft Contributor License Agreement, gdy pojawi się odpowiedni monit

### Format tytułu PR

Używaj jasnych, opisowych tytułów:
- `[Module XX] Brief description` w przypadku zmian dotyczących konkretnego modułu
- `[Samples] Description` w przypadku zmian w przykładowym kodzie
- `[Docs] Description` w przypadku ogólnych aktualizacji dokumentacji

### Co warto wnosić

- Poprawki błędów w dokumentacji lub przykładach kodu
- Nowe przykłady kodu w dodatkowych językach
- Doprecyzowania i ulepszenia istniejących treści
- Nowe studia przypadków lub praktyczne przykłady
- Zgłoszenia problemów dotyczących niejasnych lub nieprawidłowych treści

### Czego NIE robić

- Nie edytuj bezpośrednio plików w `translations/` katalogu
- Nie edytuj `translated_images/` katalogu
- Nie dodawaj dużych plików binarnych bez wcześniejszego omówienia
- Nie zmieniaj plików przepływu pracy tłumaczeniowej bez uzgodnienia

## Dodatkowe uwagi

### Utrzymanie repozytorium

- **Dziennik zmian**: Wszystkie istotne zmiany są opisane w `changelog.md`
- **Przewodnik do nauki**: Użyj `study_guide.md` jako przeglądu ułatwiającego poruszanie się po programie nauczania
- **Szablony zgłoszeń**: Do zgłaszania błędów i propozycji funkcji używaj szablonów zgłoszeń GitHub
- **Kodeks postępowania**: Wszyscy współtwórcy muszą przestrzegać kodeksu postępowania Microsoft Open Source

### Ścieżka nauki

Przechodź przez moduły w podanej kolejności (00-12) aby uzyskać najlepsze efekty nauki:
1. **00-02**: Podstawy (Wprowadzenie, kluczowe pojęcia, bezpieczeństwo)
2. **03**: Pierwsze kroki z praktyczną implementacją
3. **04-05**: Implementacja praktyczna i zaawansowane zagadnienia
4. **06-10**: Społeczność, najlepsze praktyki i zastosowania w rzeczywistych projektach
5. **11**: Kompleksowe laboratoria integracji z bazą danych (13 laboratoriów realizowanych kolejno)
6. **12**: Narzędzia do tworzenia MCP

### Zasoby pomocy

- **Dokumentacja**: https://modelcontextprotocol.io/
- **Specyfikacja**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Społeczność i dyskusje**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Powiązane kursy**: Inne ścieżki nauki Microsoft znajdziesz w pliku README.md

### Typowe problemy i ich rozwiązywanie

**P: Mój PR nie przechodzi kontroli tłumaczenia**
O: Upewnij się, że edytujesz wyłącznie angielskie pliki Markdown w katalogach modułów głównych, a nie ich przetłumaczone wersje.

**P: Jak dodać nowy język??**
O: Obsługa języków jest zarządzana za pomocą przepływu pracy co-op-translator. Otwórz zgłoszenie, aby omówić dodanie nowych języków.

**P: Przykłady kodu nie działają**
O: Upewnij się, że postępujesz zgodnie z instrukcjami konfiguracji w pliku README danego przykładu. Sprawdź, czy masz zainstalowane odpowiednie wersje zależności.

**P: Obrazy się nie wyświetlają**
O: Sprawdź, czy ścieżki do obrazów są względne i używają ukośników. Obrazy powinny znajdować się w katalogu `images/` lub w `translated_images/` w przypadku wersji zlokalizowanych.

### Uwagi dotyczące wydajności

- Przepływ pracy tłumaczeniowej może potrwać kilka minut
- Przed zatwierdzeniem duże obrazy należy zoptymalizować
- Dbaj o to, by poszczególne pliki Markdown były ukierunkowane i miały rozsądną wielkość
- Używaj linków względnych, aby zwiększyć przenośność

### Zarządzanie projektem

Projekt stosuje praktyki open source firmy Microsoft:
- Licencja MIT na kod i dokumentację
- Kodeks postępowania Microsoft Open Source
- Współtwórcy muszą podpisać CLA
- Problemy z bezpieczeństwem: postępuj zgodnie z wytycznymi w pliku SECURITY.md
- Pomoc: zasoby pomocy znajdziesz w pliku SUPPORT.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->