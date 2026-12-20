# MCP w praktyce: rzeczywiste studia przypadków

[![MCP w praktyce: rzeczywiste studia przypadków](../../../translated_images/pl/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_

Protokół kontekstu modelu (MCP) zmienia sposób, w jaki aplikacje AI komunikują się z danymi, narzędziami i usługami. Ta sekcja przedstawia rzeczywiste studia przypadków, które pokazują praktyczne zastosowania MCP w różnych scenariuszach biznesowych.

## Przegląd

W tej sekcji przedstawiono konkretne przykłady wdrożeń MCP, pokazujące, jak organizacje wykorzystują ten protokół do rozwiązywania złożonych wyzwań biznesowych. Analiza tych studiów przypadków pozwoli Ci poznać wszechstronność, skalowalność i praktyczne korzyści MCP w rzeczywistych zastosowaniach.

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Serwery zewnętrzne mogą obsługiwać inną wersję; przed połączeniem sprawdź ich zgodność
z nią. Przykład w lokalnej dokumentacji obsługuje docelową wersję.

## Ścieżka przez studia przypadków

Po [module 8](../08-BestPractices/README.md), zacznij od
[przypadku dokumentacji](./docs-mcp/README.md): jego ćwiczenie offline wymaga Pythona
ale nie wymaga konta w chmurze. Następnie wybierz interesujący Cię przypadek. Pozostałe przypadki
to przede wszystkim analizy projektowe; ich opcjonalne procesy na żywo wymagają
korzystania z usług zewnętrznych i mogą wiązać się z kosztami.

| Przypadek | Czego się nauczysz | Poziom i czas |
|---|---|---|
| [Pobieranie dokumentacji](./docs-mcp/README.md) | Uruchom lokalnego klienta i porównaj wyniki offline z dokumentacją dostępną na żywo. | Średnio zaawansowany, 45–90 minut |
| [Agenci podróży](./travelagentsample.md) | Prześledź żądanie w aplikacji i narzędziach MCP. | Średnio zaawansowany, 20–40 minut |
| [Azure DevOps i YouTube](./UpdateADOItemsFromYT.md) | Zaplanowanie zatwierdzonej aktualizacji ze sprawdzeniem wersji. | Średnio zaawansowany, 20–40 minut |
| [API Management](./apimsample.md) | Udostępnienie operacji REST jako narzędzia i uwzględnienie kontroli dostępu. | Średnio zaawansowany, 20–40 minut |
| [Publikowanie w mediach społecznościowych](./publora-social-publishing.md) | Zaprojektowanie zabezpieczeń dla narzędzia modyfikującego dane zewnętrzne. | Średnio zaawansowany, 20–40 minut |
| [Katalog GitHub MCP](#7-github-mcp-registry--accelerating-agentic-integration) | Ocena integracji przed obdarzeniem jej zaufaniem. | Średnio zaawansowany, 20–40 minut |

Szacunki nie obejmują instalacji, pobierania plików, konfiguracji kont ani
udostępniania zasobów w chmurze. Indeks służy do nawigacji i nie jest dodatkową lekcją z określonym czasem.
Przed rozpoczęciem wykonaj podstawowe ćwiczenia dotyczące serwera i klienta w
[module 3](../03-GettingStarted/README.md) oraz zapoznaj się z zagadnieniami
[bezpieczeństwa](../02-Security/README.md). W terminologii MCP *host* to aplikacja, która
używa klienta MCP do komunikacji z serwerem; *narzędzie* to operacja, którą
serwer udostępnia. Zobacz [podstawowe pojęcia](../01-CoreConcepts/README.md) , aby sobie je przypomnieć.

## Najważniejsze cele nauki

Analizując te studia przypadków:

- Dowiesz się, jak zastosować MCP do rozwiązywania konkretnych problemów biznesowych
- Poznasz różne wzorce integracji i podejścia architektoniczne
- Rozpoznasz najlepsze praktyki wdrażania MCP w środowiskach korporacyjnych
- Poznasz wyzwania i rozwiązania napotykane podczas rzeczywistych wdrożeń
- Odkryjesz możliwości zastosowania podobnych wzorców we własnych projektach

## Wybrane studia przypadków

### 1. [Agenci podróży Azure AI — implementacja referencyjna](./travelagentsample.md)

Prześledź żądanie dotyczące podróży przez orkiestrator aplikacji oraz niezależnie
hostowane narzędzia MCP. Orkiestrator koordynuje agentów; MCP zapewnia
granicę klient-serwer dla narzędzi.

### 2. [Aktualizowanie elementów Azure DevOps na podstawie danych z YouTube](./UpdateADOItemsFromYT.md)

Zaplanuj zatwierdzoną aktualizację elementu roboczego Azure DevOps na podstawie liczby
wyświetleń filmu w YouTube. Przed zapisem sprawdź źródło, liczbę, znacznik czasu i wersję elementu.

### 3. [Pobieranie dokumentacji w czasie rzeczywistym za pomocą MCP](./docs-mcp/README.md)

Uruchom klienta Python z lokalnym, wyselekcjonowanym serwerem dokumentacji. Opcjonalnie
porównaj wynik z wyszukiwaniem w Microsoft Learn na żywo, używając jawnie określonej
zgodności ze starszą wersją.

### 4. [Interaktywny generator planu nauki z MCP](./docs-mcp/README.md)

W tym samym przypadku dotyczącym dokumentacji podaj temat i czas trwania, aby utworzyć tygodniowe
sekcje na podstawie wyników wyszukiwania. Wynik nie jest odpowiedzią wygenerowaną przez LLM ani
zweryfikowanym sylabusem certyfikacyjnym.

### 5. [Dokumentacja w edytorze z serwerem MCP w VS Code](./docs-mcp/README.md)

Ten sam przypadek dotyczący dokumentacji obejmuje opcjonalny przewodnik po VS Code. Skonfiguruj
serwer zdalny, zleć wyszukiwanie tylko do odczytu i sprawdź jego źródła.

### 6. [Tworzenie serwera MCP w APIM](./apimsample.md)

Wybierz operację API, którą chcesz udostępnić jako narzędzie, i rozważ mechanizmy kontroli dostępu.
Opcjonalny przewodnik wykorzystuje Azure API Management (APIM), co może wiązać się z kosztami.

### 7. [Rejestr GitHub MCP — przyspieszenie integracji agentowej](https://github.com/mcp)

Katalog GitHub MCP pomaga znaleźć integracje serwerów.

#### Przegląd
Serwery łączą aplikacje z zewnętrznymi narzędziami i danymi. Katalog może pomóc
znaleźć potencjalne rozwiązania; nie potwierdza jednak ich bezpieczeństwa ani zgodności.

#### Opis problemu
Serwery różnią się wydawcą, uprawnieniami, jakością i obsługiwaną wersją protokołu.
Nieznaną integrację należy sprawdzić przed nawiązaniem połączenia.

#### Architektura rozwiązania
Sprawdź wpis, źródło wydawcy i instrukcje konfiguracji. Przed połączeniem sprawdź
wymagane uprawnienia oraz zgodność z używanym klientem.

#### Potencjalne korzyści
Wpisy mogą ułatwić znalezienie szczegółów konfiguracji. Stanowią punkt
wyjścia do oceny, a nie rekomendację.

#### Znaczenie strategiczne
Zapisz sprawdzoną wersję i uprawnienia, aby inna osoba mogła
powtórzyć ocenę.

#### Wypróbuj: oceń wpis

Otwórz [katalog GitHub MCP](https://github.com/mcp), wybierz jeden wpis,
a następnie zapisz nazwę wydawcy, repozytorium źródłowe, wymagane uprawnienia i
udokumentowaną wersję protokołu. Nie instaluj go na potrzeby tego ćwiczenia. Jeśli
brakuje którejś z tych informacji, oznacz ją jako nieznaną i przed połączeniem sprawdź
dokumentację wydawcy. Wpis w katalogu ułatwia wyszukiwanie, ale nie
dowodzi, że serwer jest bezpieczny ani że obsługuje określoną wersję protokołu.

### 8. [Publikowanie w mediach społecznościowych przez agenta](./publora-social-publishing.md)

To studium przypadku omawia **zdalny serwer MCP z możliwością zapisu** — którego narzędzia
mogą wykonywać działania zewnętrzne — na przykładzie publikowania w mediach społecznościowych. Rozważa
wersję roboczą, zatwierdzenie przez człowieka i zaplanowanie publikacji, bez konieczności tworzenia prawdziwego posta.

Uwzględnij autoryzację, zatwierdzanie przez człowieka, bezpieczne ponawianie prób i testowanie w odizolowanym środowisku.
Adnotacje narzędzi są wskazówkami, a nie mechanizmem egzekwowania uprawnień.

## Podsumowanie

Te przypadki pokazują różne zastosowania MCP: odczytywanie dokumentacji, łączenie się
z istniejącymi interfejsami API i koordynowanie pracy, która może zmieniać dane zewnętrzne. Wykorzystuj te
wzorce jako punkt wyjścia, a nie certyfikaty gotowości do wdrożenia produkcyjnego.
Sprawdź wybraną wersję protokołu, SDK, zachowanie dostawcy i autoryzację
w środowisku, w którym zamierzasz uruchomić każdą integrację.

## Dodatkowe materiały

- [Repozytorium GitHub agentów podróży Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Narzędzie MCP Azure DevOps](https://github.com/microsoft/azure-devops-mcp)
- [Narzędzie MCP Playwright](https://github.com/microsoft/playwright-mcp)
- [Serwer MCP Microsoft Docs](https://github.com/MicrosoftDocs/mcp)
- [Rejestr GitHub MCP — przyspieszenie integracji agentowej](https://github.com/mcp)
- [Przykłady społeczności MCP](https://github.com/microsoft/mcp)

## Sprawdź swoją wiedzę

Wybierz jeden przypadek i wyjaśnij, która aplikacja koordynuje pracę, która
operacja jest narzędziem MCP i jakiego uprawnienia ono wymaga. Na przykład w
przypadku dokumentacji klient Python wywołuje narzędzie wyszukiwania tylko do odczytu;
serwer nie koordynuje planu nauki.

## Co dalej

- Poprzednio: [Module 8: najlepsze praktyki](../08-BestPractices/README.md)
- Zacznij: [Pobieranie dokumentacji](./docs-mcp/README.md)
- Po studiach przypadków: [Module 5: zaawansowane tematy](../05-AdvancedTopics/README.md)
- Opcjonalne laboratorium w późniejszym terminie: [Module 10: przepływy pracy AI](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->