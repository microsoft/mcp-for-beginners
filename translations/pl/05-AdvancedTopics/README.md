# Zaawansowane zagadnienia MCP

Ta lekcja jest zgodna ze specyfikacją [MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Przykłady w Pythonie korzystają z **3.13.17** oraz oficjalnego `mcp` SDK **2.3.0**.
Przykład OAuth korzysta z Java **25.0.5.1+2**, Spring AI **2.1.0**, i MCP Java
SDK **2.2.0**. Zobacz [działające przykłady](./samples/README.md) wszystkich przypiętych wersji dostawców
oraz [konfigurację OAuth](./mcp-oauth2-demo/README.md) dla wersji Maven i Spring Boot.

[![Zaawansowane MCP: bezpieczni, skalowalni i multimodalni agenci AI](../../../translated_images/pl/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Wybierz obraz, aby obejrzeć nagranie lekcji.

Poznaj integrację multimodalną, skalowalność, bezpieczeństwo i rozwiązania dla przedsiębiorstw
integrację w (MCP) aplikacjach.

## Miejsce tego modułu w kursie

Numery modułów nie określają kolejności, w jakiej należy czytać wszystkie lekcje. Wróć do tego
indeksu w dwóch momentach nauki według ścieżki:

1. **Etap 3: autoryzacja.** Ukończ [Moduł 02: bezpieczeństwo](../02-Security/README.md)
   i [podstawowe uwierzytelnianie](../03-GettingStarted/11-simple-auth/README.md).
   Następnie przerób [OAuth](./mcp-oauth2-demo/README.md) oraz
   [Microsoft Entra ID](./mcp-security-entra/README.md), w tej kolejności. Wróć
   do [testowania](../03-GettingStarted/08-testing/README.md) i wdrażania.
2. **Etap 5: zaawansowane zagadnienia.** Po [Module 09](../09-CaseStudy/README.md),
   wróć tutaj i wybierz pozostałe lekcje zgodnie ze swoimi celami. Zacznij od
   [integracji](./mcp-integration/README.md)lub wybierz temat z tabeli.

Lekcje o OAuth i Entra są na poziomie średniozaawansowanym; pozostałe są zaawansowane.
Zaplanuj około **60–120 minut na lekcję**, bez uwzględnienia konfiguracji, pobierania plików
i udostępniania zasobów w chmurze. Indeks służy do nawigacji, a nie do planowania czasu lekcji.

## Przegląd

Korzystaj z lokalnych przykładów, aby poznać działanie protokołu, a przed wdrożeniem osobno oceń tożsamość,
dostępność usług i przepustowość.

W działających przykładach użyto nowoczesnego wykrywania i metadanych dla każdego żądania, bez
uzgadniania podczas inicjalizacji ani sesji protokołu. Przestarzałe przykłady Roots i Sampling
zastąpiono jawnym kontekstem i bezpośrednimi wywołaniami dostawców.
Tasks to opcjonalne rozszerzenie, a nie eksperymentalna funkcja podstawowa.
Żądanie wymagające wielu rund komunikacji (MRTR) pozwala serwerowi poprosić o dodatkowe dane wejściowe, a
klientowi ponowić operację z otrzymaną odpowiedzią.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- implementować funkcje multimodalne w ramach MCP
- projektować skalowalne architektury MCP dla scenariuszy o dużym obciążeniu
- stosować najlepsze praktyki bezpieczeństwa zgodne z zasadami bezpieczeństwa MCP
- integrować MCP z systemami i platformami AI dla przedsiębiorstw
- optymalizować wydajność i niezawodność w środowiskach produkcyjnych

## Lekcje i przykładowe projekty

| Odnośnik | Tytuł | Opis |
| ------ | ------- | ------------- |
| [5.1 Integracja z Azure](./mcp-integration/README.md) | Integracja z Azure | Dowiedz się, jak zintegrować serwer MCP z Azure |
| [5.2 Przykład multimodalny](./mcp-multi-modality/README.md) | Przykłady multimodalne MCP | Przykłady dźwięku, obrazu i odpowiedzi multimodalnych |
| [5.3 Przykład OAuth2 dla MCP](./mcp-oauth2-demo/README.md) | Demo OAuth2 | Lokalna autoryzacja powiązana z zasobem i rzeczywiste narzędzia MCP; wdrożenie na platformie Azure wymaga osobnej konfiguracji i weryfikacji. |
| [5.4 Jawny kontekst](./mcp-root-contexts/README.md) | Jawny kontekst | Przekazywanie kontekstu za pomocą argumentów, identyfikatorów URI zasobów i autoryzowanych uchwytów tworzonych przez serwer |
| [5.5 Routing](./mcp-routing/README.md) | Routing | Poznaj różne rodzaje routingu |
| [5.6 Bezpośrednie wywołanie modelu](./mcp-sampling/README.md) | Bezpośrednie wywołanie modelu | Zastąp przestarzałe Sampling wywołaniami dostawcy z określonymi ograniczeniami i jawną konfiguracją |
| [5.7 Skalowanie](./mcp-scaling/README.md) | Skalowanie | Dowiedz się więcej o skalowaniu |
| [5.8 Bezpieczeństwo](./mcp-security/README.md) | Bezpieczeństwo | Zabezpiecz swój serwer MCP |
| [5.9 Przykład wyszukiwania w sieci](./web-search-mcp/README.md) | Wyszukiwanie w sieci MCP | Serwer i klient MCP w Pythonie, integrujące się z SerpAPI w celu wyszukiwania w sieci, wiadomościach i produktach w czasie rzeczywistym oraz obsługi pytań i odpowiedzi. Przykład pokazuje orkiestrację wielu narzędzi, integrację z zewnętrznym API i solidną obsługę błędów. |
| [5.10 Strumieniowanie w czasie rzeczywistym](./mcp-realtimestreaming/README.md) | Strumieniowanie | Strumieniowanie danych w czasie rzeczywistym stało się niezbędne we współczesnym świecie opartym na danych, w którym firmy i aplikacje potrzebują natychmiastowego dostępu do informacji, by podejmować decyzje na czas. |
| [5.11 Wyszukiwanie w sieci w czasie rzeczywistym](./mcp-realtimesearch/README.md) | Wyszukiwanie w sieci | Wyszukiwanie w sieci w czasie rzeczywistym: dowiedz się, jak MCP zmienia je, zapewniając ustandaryzowane zarządzanie kontekstem w różnych modelach AI, wyszukiwarkach i aplikacjach. |
| [5.12 Uwierzytelnianie za pomocą Entra ID dla serwerów Model Context Protocol](./mcp-security-entra/README.md) | Uwierzytelnianie za pomocą Entra ID | Microsoft Entra ID zapewnia solidne, chmurowe rozwiązanie do zarządzania tożsamością i dostępem, pomagając zagwarantować, że z serwerem MCP będą komunikować się tylko upoważnieni użytkownicy i aplikacje. |
| [5.13 Integracja agentów z Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integracja z Microsoft Foundry | Dowiedz się, jak integrować serwery Model Context Protocol z agentami Microsoft Foundry, aby umożliwić zaawansowaną orkiestrację narzędzi i funkcje AI dla przedsiębiorstw dzięki ustandaryzowanym połączeniom z zewnętrznymi źródłami danych. |
| [5.14 Inżynieria kontekstu](./mcp-contextengineering/README.md) | Inżynieria kontekstu | Poznaj możliwości technik inżynierii kontekstu dla serwerów MCP, w tym optymalizację kontekstu, dynamiczne zarządzanie kontekstem i strategie skutecznej inżynierii promptów w ramach MCP. |
| [5.15 Niestandardowy transport MCP](./mcp-transport/README.md) | Niestandardowy transport | Dowiedz się, jak implementować niestandardowe mechanizmy transportu w specjalistycznych scenariuszach komunikacji MCP. |
| [5.16 Szczegółowe omówienie funkcji protokołu](./mcp-protocol-features/README.md) | Funkcje protokołu | Poznaj zaawansowane funkcje protokołu, w tym powiadomienia o postępie, anulowanie żądań, szablony zasobów i wzorce obsługi błędów. |
| [5.17 Adwersarialne wnioskowanie wieloagentowe](./mcp-adversarial-agents/README.md) | Agenci adwersarialni | Wykorzystaj dwóch agentów o przeciwstawnych stanowiskach, korzystających z tego samego zestawu narzędzi MCP, aby wykrywać halucynacje, ujawniać przypadki brzegowe i uzyskiwać lepiej skalibrowane wyniki dzięki ustrukturyzowanej debacie. |
| [5.18 Hostowany agent z Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Opcjonalne – wymaga chmury.** Zbuduj hostowanego agenta w Pythonie lub .NET, który pobiera narzędzia z Microsoft Foundry Toolbox, pyta użytkownika o zgodę przed użyciem narzędzi wymagających zatwierdzenia, przypina wersje zestawu narzędzi i korzysta z wyszukiwania narzędzi. Wymaga płatnych zasobów (Azure). |
| [5.19 Rozszerzenia beta](./mcp-beta-extensions/README.md) | Rozszerzenia | **Do wyboru.** Porównaj Skills, Server Cards i Events według etapu cyklu życia i daty, a następnie uruchom lokalny test Events w trybie odpytywania. Żadna z tych funkcji nie jest obowiązkową częścią podstawową. |
| [5.20 Rozszerzenie Tasks: zwróć zadanie, a nie obietnicę](./mcp-tasks/README.md) | Rozszerzenia | Uzgodnij użycie rozszerzenia Beta Tasks, zwróć trwały uchwyt zadania dla długiego wywołania narzędzia, a następnie odpytuj, przekazuj dane wejściowe za pomocą `tasks/update`, anuluj i wznawiaj po ponownym uruchomieniu. Tasks pozostaje nieużywane bez jawnego włączenia. |
| [5.21 Zasady bramy: autoryzuj żądanie, które brama faktycznie przekazuje dalej](./mcp-gateway-policy/README.md) | Bramy | Sprawdź routing i `Mcp-Param-*` nagłówki w odniesieniu do treści, autoryzuj na podstawie tokenu, rozszerzaj zakresy uprawnień, przekazuj kontekst śledzenia W3C i bezpiecznie ponawiaj utracone zapisy. Python i TypeScript, opcjonalnie z zasadami APIM. |
| [5.22 Uwierzytelnianie w przedsiębiorstwie: kto wystawił ten token i dla kogo?](./mcp-enterprise-auth/README.md) | Autoryzacja w przedsiębiorstwie (do wyboru) | Porównaj delegowanie uprawnień użytkownika, poświadczenia klienta i wymianę Enterprise-Managed Authorization ID-JAG według wystawcy i odbiorcy, korzystając wyłącznie z lokalnych wystawców. Python, TypeScript. |
## Uruchamianie i weryfikacja

W przypadku lokalnych przykładów w Pythonie otwórz PowerShell w `05-AdvancedTopics` i
utwórz oraz aktywuj środowisko wirtualne:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Klient wyświetla wybrany protokół, narzędzia, zasób i ograniczony
wynik obserwacji. Polecenie testowe wyświetla podsumowanie zaliczeń//niepowodzeń. Jeśli zasady
PowerShell uniemożliwiają aktywację, użyj `.\.venv\Scripts\python.exe`
zamiast `python` w każdym poleceniu. Jeśli nie można zainstalować zależności,
przed ponowną próbą sprawdź wersję Pythona i komunikat o błędzie pakietu.

W systemie Windows z Pythonem 3.13.14 klient stdio i notatnik działający offline
przekraczały limit czasu podczas wykrywania bez `PYTHONUNBUFFERED=1`; ustawienie go w pokazany sposób pozwoliło
uruchomić oba. Przyczyna problemu nie jest znana, a obejście może działać
inaczej w Pythonie 3.13.17. Jeśli wykrywanie nadal przekracza limit czasu, skorzystaj z
ćwiczenia z kolejką w tym samym procesie i zgłoś błąd zamiast uznawać je za
udane uruchomienie.

Indeks [przykładów](./samples/README.md) przyporządkowuje każdą lekcję do wykonywalnego kodu źródłowego.
Testy korzystają z rzeczywistych, oficjalnych klientów MCP, a granice usług chmurowych/są mockowane.
Notatnik [działający offline](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
nie wymaga poświadczeń do chmury. W przypadku integracji agentów skorzystaj z mostu w Pythonie
i ćwiczenia protokołu offline.

**NIEZWERYFIKOWANE:** Usługi Azure na żywo,/Foundry, zewnętrzni dostawcy tożsamości, SerpAPI
i wdrożenie brokera nie zostały tu przetestowane, ponieważ wymagane zasoby
i poświadczenia były niedostępne. Nie zmierzono charakterystyki obciążenia;
zmierz ją dla swojego wdrożenia.
Syntetyczne dane lokalne są wyraźnie oznaczone i
nigdy nie stanowią awaryjnego rozwiązania produkcyjnego. Lokalne przykłady HTTP z operacjami arytmetycznymi nie są zabezpieczonymi wdrożeniami;
użyj przykładu OAuth do zabezpieczenia transportu i zapoznaj się z aktualnymi
[wymogami](./mcp-security/README.md) autoryzacyjnymi.

## Dodatkowe materiały

Najnowsze informacje na temat zaawansowanych zagadnień MCP znajdziesz w:

- [Dokumentacji MCP](https://modelcontextprotocol.io/)
- [Specyfikacji MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Repozytorium GitHub](https://github.com/modelcontextprotocol)
- [Organizacji Open Worldwide Application Security Project (OWASP) zagrożenia][owasp] -
  Zagrożenia bezpieczeństwa i sposoby ich ograniczania
- [Warsztatach bezpieczeństwa Sherpa](https://azure-samples.github.io/sherpa/) -
  Praktycznym szkoleniu z bezpieczeństwa

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Najważniejsze wnioski

- Implementacje multimodalne MCP rozszerzają możliwości AI poza przetwarzanie tekstu
- Skaluj wdrożenia w przedsiębiorstwie, stosując zmierzone skalowanie poziome i pionowe
- Kompleksowe środki bezpieczeństwa chronią dane i zapewniają właściwą kontrolę dostępu
- Integruj Azure OpenAI i Microsoft Foundry, wyznaczając jawne granice
- Optymalizuj architekturę i świadomie zarządzaj zasobami

## Ćwiczenie

Zaprojektuj implementację MCP klasy korporacyjnej dla konkretnego przypadku użycia:

1. Określ wymagania multimodalne dla swojego przypadku użycia
2. Przedstaw środki bezpieczeństwa potrzebne do ochrony wrażliwych danych
3. Zaprojektuj skalowalną architekturę, która obsłuży zmienne obciążenie
4. Zaplanuj punkty integracji z systemami AI dla przedsiębiorstw
5. Udokumentuj potencjalne wąskie gardła wydajności i strategie ich ograniczania

## Dodatkowe zasoby

- [Dokumentacja Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Dokumentacja Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Co dalej

Na etapie 3 zacznij od [OAuth](./mcp-oauth2-demo/README.md). Na etapie 5
zacznij od [integracji](./mcp-integration/README.md) lub wybierz temat za pomocą tabeli lekcji
aby wybrać zaawansowany temat. Po ukończeniu wybranych zagadnień przejdź do
[wkładu społeczności](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->