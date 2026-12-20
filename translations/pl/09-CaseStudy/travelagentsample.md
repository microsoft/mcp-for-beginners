# Studium przypadku: Azure AI Travel Agents

## Omówienie

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
to aplikacja referencyjna oparta na wielu agentach. Jej koordynator interpretuje
prośbę dotyczącą podróży i wywołuje wyspecjalizowane narzędzia za pośrednictwem klientów MCP. MCP standaryzuje te
interakcje z narzędziami; sam nie koordynuje agentów ani nie przechowuje rozmów.

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średnio zaawansowany. **Czas:** 20–40 minut, bez uwzględnienia konfiguracji, pobierania
i udostępniania zasobów w chmurze. Najpierw zapoznaj się z [dokumentacją przypadku](./docs-mcp/README.md)
. Do tej analizy potrzebna jest przeglądarka i dostęp do powiązanego kodu źródłowego; uruchomienie
aplikacji jest opcjonalne.

„ *Koordynator* ” to kod aplikacji, który koordynuje kolejne kroki. Klient MCP
łączy aplikację z serwerem udostępniającym operacje zwane narzędziami.

Ten opis opiera się na nadrzędnym
[pliku README w rewizji c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
sprawdzonej 3 grudnia 2026 r. Zgodność zewnętrznej aplikacji ze specyfikacją
MCP 2026-07-28 nie została tu zweryfikowana. Opis architektury nie stanowi dowodu
obsługi protokołu ani gotowości do użycia w środowisku produkcyjnym.

## Cele nauki

- Odróżnić koordynację aplikacji od dostępu do narzędzi MCP.
- Prześledzić drogę prośby użytkownika przez wyspecjalizowane usługi i z powrotem do interfejsu.
- Porównać platformy orkiestracji, zachowując ten sam interfejs narzędzi.
- Wskazać, gdzie należy umieścić wdrażanie, tożsamość, wnioskowanie modelu i obserwowalność.

## Architektura

![Interfejs użytkownika aplikacji podróżniczej, koordynatory i niezależnie hostowane serwery narzędzi MCP](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

W dokumentacji nadrzędnej aplikacji opisano trzy samodzielne opcje orkiestracji:
**LangChain.js**, **LlamaIndex.TS**, oraz **Microsoft Agent Framework**. Każdy
koordynator zarządza agentami i klientami MCP. Serwery MCP są implementowane
niezależnie w Pythonie, Node.js, Javie i .NET.

Udokumentowane obowiązki agentów to:

| Komponent | Obowiązek |
|---|---|
| Rozumienie zapytania klienta | Wyodrębnianie preferencji podróżniczych z prośby użytkownika. |
| Rekomendowanie miejsc docelowych | Sugerowanie miejsc docelowych na podstawie tych preferencji. |
| Planowanie planu podróży | Przygotowanie harmonogramu i planu podróży. |
| Echo Ping | Udostępnianie przykładowego, niewielkiego serwera MCP do sprawdzania łączności. |

Kontenery ułatwiają wdrażanie w Azure Container Apps. W nadrzędnym pliku README
opisano również instrumentację OpenTelemetry i Aspire Dashboard. Koordynator,
dostawca modelu i serwery MCP to odrębne zagadnienia: zmiana
punktu końcowego modelu nie musi wymagać zmiany schematu wejściowego narzędzia.

Nie zakładaj, że każde wdrożenie obejmuje Azure AI Search, że serwer MCP
zarządza rozmową ani że mechanizmy kontroli tożsamości są włączone tylko
dlatego, że aplikacja działa w Azure. Sprawdź wybrany wariant nadrzędny
i konfigurację wdrożenia pod kątem tych właściwości.

## Prześledź prośbę dotyczącą podróży

Rozważ prośbę: „Zaplanuj trzydniowy pobyt w Paryżu z muzeami i transportem publicznym
”

1. Interfejs użytkownika wysyła prośbę do wybranego koordynatora aplikacji.
2. Komponent rozumienia zapytania wyodrębnia miejsce docelowe, czas trwania i
   preferencje. Host przechowuje wymagany stan rozmowy.
3. Koordynator używa klientów MCP, aby wywołać odpowiednie narzędzia do wyboru miejsca docelowego i
   planowania podróży. Każdy serwer niezależnie weryfikuje argumenty narzędzi.
4. Koordynator łączy wyniki narzędzi z wynikami modelu i zwraca plan
   do interfejsu użytkownika.
5. Obserwowalność rejestruje poszczególne wywołania, dzięki czemu można odróżnić awarie
   od niekompletnej lub nieobsługiwanej rekomendacji.

To koncepcyjny przebieg udokumentowanych komponentów, a nie zarejestrowane
wykonanie. Rekomendacje podróżnicze nie są potwierdzonymi rezerwacjami. Każde rozszerzenie
umożliwiające rezerwację lub płatność wymaga wyraźnej zgody i autoryzacji po stronie serwera;
adnotacje narzędzi są wskazówkami, a nie mechanizmem egzekwowania uprawnień.

## Analiza praktyczna

Skorzystaj z nadrzędnych instrukcji
[konfiguracji i architektury](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
dla wybranej rewizji zamiast kopiować stary skrypt wdrożeniowy.

1. W powiązanym pliku README znajdź diagram architektury i wybierz jeden
   koordynator. Wskaż na diagramie interfejs użytkownika, koordynator i serwery narzędzi.
2. Zapisz ścieżkę prośby o wyjazd do Paryża od użytkownika do usługi planowania podróży
   i z powrotem. Porównaj ją z [powyższym przebiegiem koncepcyjnym](#follow-a-travel-request).
3. Opcjonalnie: przejrzyj wybraną implementację, aby prześledzić schemat narzędzia i jego
   implementację. Zapisz dane wejściowe, wyjściowe, źródła danych i możliwe błędy.
4. Jeśli uruchamiasz ją we własnym środowisku, sprawdź faktyczną wersję protokołu.
   W przypadku MCP 2026-07-28 wyślij żądanie z `2026-07-28` wersją w
   `_meta` (na przykład `server/discover`, a następnie sprawdź `supportedVersions`),
   i wylistuj oraz wywołaj narzędzie tylko do odczytu. Pomyślne `initialize` uzgodnienie potwierdza
   wyłącznie interoperacyjność ze starszymi wersjami, a nie obsługę bieżącego protokołu.
5. Porównaj ten sam interfejs narzędzi w innym wariancie orkiestracji. Oddziel
   stan specyficzny dla platformy od komunikatów protokołu i logiki biznesowej.

Lokalny podgląd nadrzędnej aplikacji używa Docker Model Runner i dużego modelu; nie należy
dołączania go do testów offline w Pythonie w tym module. Wdrożenie w Azure może utworzyć
zasoby generujące koszty. Przed uruchomieniem sprawdź wymagania wstępne, szacunkowe koszty,
ustawienia tożsamości i instrukcje czyszczenia zasobów.

Jeśli ścieżka do kodu źródłowego uległa zmianie, skorzystaj z powyższego, przypiętego pliku README, zamiast zakładać,
że najnowsza gałąź jest identyczna. Jeśli model lokalny lub kontener nie uruchamia się,
sprawdź wymagania wstępne i dzienniki nadrzędnego projektu; ćwiczenie z diagramem nie
wymaga wdrożenia.

## Sprawdź swoją wiedzę

Który komponent koordynuje agentów? Robi to koordynator; MCP obsługuje
żądania narzędzi w komunikacji klient-serwer. Rekomendacja nie jest potwierdzoną rezerwacją.
W przypadku narzędzia do rezerwacji wymagaj wyraźnej zgody i egzekwuj autoryzację po stronie
serwera, a nie tylko w treści promptu.

## Wzorce do wykorzystania w innych projektach

Pozostaw koordynację w aplikacji, udostępniaj wąskie interfejsy narzędzi i
weryfikuj dane na granicy serwera. W przypadku chronionych narzędzi HTTP stosuj tożsamość i autoryzację dla każdego żądania,
zamiast polegać na wcześniejszym połączeniu lub identyfikatorze
sesji. W przypadku chronionych serwerów zdalnych preferuj
[bieżący proces autoryzacji MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
; poświadczenia dla stdio pobieraj ze środowiska.

To zalecenia projektowe dotyczące własnej implementacji, a nie twierdzenia, że
każdy wariant nadrzędny już je realizuje.

## Materiały źródłowe

- [Kod źródłowy Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Wersjonowanie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Lokalny klient nowoczesnej dokumentacji MCP](./docs-mcp/solution/python/README.md)

## Co dalej

- Poprzednio: [Pobieranie dokumentacji](./docs-mcp/README.md)
- Opcjonalny następny przypadek: [Aktualizowanie elementów Azure DevOps na podstawie YouTube](./UpdateADOItemsFromYT.md)
- Wróć do: [Przegląd studiów przypadków](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->