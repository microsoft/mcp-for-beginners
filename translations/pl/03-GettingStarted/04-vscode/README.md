# Korzystanie z serwera w trybie GitHub Copilot Agent

Ta lekcja jest zgodna z [specyfikacją MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Początkujący. **Szacowany czas:** 45–90 minut, bez uwzględnienia konfiguracji.
**Wymagania wstępne:** [Utwórz klienta](../02-client/README.md), lokalny serwer MCP
, Visual Studio Code i rozszerzenie GitHub Copilot.
W ćwiczeniu używany jest Node.js 26.14.0 LTS oraz pełna kopia repozytorium.

**Ścieżka:** [Poprzednia: klient z LLM](../03-llm-client/README.md) |
[Następna: transport stdio](../05-stdio-server/README.md).

Visual Studio Code z GitHub Copilot to host MCP. Host tworzy
klienta MCP dla każdego serwera, udostępniając narzędzia tego serwera w
edytorze. Na przykład serwer GitHub MCP może umożliwić pracę z GitHubem za pomocą
promptów, zamiast wpisywania każdego polecenia w terminalu.

## Przegląd

Ta lekcja opisuje, jak połączyć serwer MCP z sesją Copilot w
Visual Studio Code.

## Cele edukacyjne

Po ukończeniu tej lekcji będziesz umieć:

- korzystać z serwera MCP za pośrednictwem Visual Studio Code.
- Uruchamiać funkcje, takie jak narzędzia, za pomocą GitHub Copilot.
- Skonfigurować Visual Studio Code tak, aby wykrywał serwer MCP i nim zarządzał.

## Korzystanie

Użyj interfejsu VS Code, aby dodać serwer do sesji Copilot. Przed jego uruchomieniem sprawdź
polecenie i uprawnienia serwera.

### Wcześniejsze przykłady interfejsu

Te zrzuty ekranu przedstawiają wcześniejszy interfejs. W przypadku sesji Copilot wykonaj
aktualne kroki opisane poniżej.

![Wcześniejsze menu trybów czatu z wybranym trybem Agent.](../../../../translated_images/pl/chat-mode-agent.729a22473f822216.webp)
![Wcześniejszy selektor narzędzi z narzędziami serwerów fetch i memory.](../../../../translated_images/pl/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Wcześniejsza lista serwerów z zatrzymanymi serwerami fetch i memory.](../../../../translated_images/pl/mcp-list-servers.fce89eefe3f30032.webp)

W kolejnych sekcjach omówimy dokładniej korzystanie z interfejsu graficznego.

## Podejście

Oto ogólny zarys podejścia:

- Skonfiguruj plik, aby wykrywał nasz serwer MCP.
- Uruchom/i połącz się z tym serwerem, aby wyświetlił swoje możliwości.
- Korzystaj z tych możliwości w interfejsie GitHub Copilot Chat.

Skoro znamy już przebieg działania, spróbujmy skorzystać z serwera MCP w Visual Studio Code w ramach ćwiczenia.

## Ćwiczenie: korzystanie z serwera

W tym ćwiczeniu skonfigurujemy Visual Studio Code tak, aby wykrywał serwer MCP, dzięki czemu będzie można korzystać z niego w interfejsie GitHub Copilot Chat.

### -1- Zbuduj serwer

W tym przykładzie zakładamy, że otwarto to repozytorium w VS Code. Zaczynamy od
[pierwszego serwera TypeScript](../01-first-server/solution/typescript/README.md).
Najpierw zbuduj ten serwer w jego własnym katalogu projektu:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Dodaj serwer do Copilot

1. W sesji czatu VS Code wybierz **Copilot** jako cel sesji.
1. Otwórz paletę poleceń, uruchom **MCP: Add Server**, i wybierz **Command
   (stdio)**.
1. Wpisz `node` , a następnie podaj bezwzględną ścieżkę do zbudowanego
   `01-first-server/solution/typescript/build/index.js` pliku w swojej kopii repozytorium.
   Jeśli ścieżka zawiera spacje, umieść ją w cudzysłowie.
1. Nadaj serwerowi nazwę `hello-mcp`i wybierz **Global** > **Copilot Global**.
   Przed zaakceptowaniem sprawdź prośbę o zaufanie do serwera.

Konfiguracja prowadzona krok po kroku korzysta z natywnej konfiguracji Copilot. Starszy
`.vscode/mcp.json` `servers` format jest zarządzany przez edytor i należy do
przestarzałego lokalnego mechanizmu Local harness; istniejące wpisy spełniające wymagania można przekazać dalej, ale
nie należy używać tego formatu domyślnie podczas nowej konfiguracji Copilot. Zobacz
[dokumentację konfiguracji](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
dotyczącą udostępniania w obszarze roboczym i zgodności.

### -3- Uruchom narzędzie

1. Poproś Copilot o użycie `hello-mcp` narzędzia addition, aby dodać 22 i 1.
1. Jeśli pojawi się odpowiedni monit, sprawdź wywołanie narzędzia i zatwierdź je. Sprawdź szczegóły wywołania
   i potwierdź, że użyto narzędzia `add` i zwrócono wynik 23.

Jeśli serwer się nie uruchomi, sprawdź bezwzględną ścieżkę i upewnij się, że `node` znajduje się na
ścieżce PATH, a następnie sprawdź dane wyjściowe serwera za pomocą polecenia **MCP: List Servers**. Aby uzyskać
więcej pomocy, zobacz [rozwiązywanie problemów z MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Zadanie

Dodaj serwer do Copilot, wywołaj jego `add` narzędzie i sprawdź wynik.
Następnie wyłącz serwer, gdy nie będzie już potrzebny.

## Rozwiązanie

[Rozwiązanie](./solution/README.md)

## Najważniejsze wnioski

Najważniejsze wnioski z tego rozdziału:

- Visual Studio Code z GitHub Copilot to host, który tworzy klienta dla
  każdego serwera MCP, z którym się łączy.
- Z serwerami można wchodzić w interakcję za pomocą interfejsu GitHub Copilot Chat.
- Natywna konfiguracja Copilot różni się od starszego formatu zarządzanego przez edytor.
  Nie umieszczaj kluczy API we współdzielonych plikach konfiguracyjnych.

## Sprawdź swoją wiedzę

Dlaczego należy sprawdzać zarówno wywołanie narzędzia, jak i odpowiedź na czacie? Szczegóły wywołania narzędzia
pokazują, które narzędzie MCP zostało wywołane i co zwróciło.

## Przykłady

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../samples/csharp/README.md)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../samples/python/README.md)

## Dodatkowe materiały

- [Dokumentacja Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Co dalej

- Następnie: [Tworzenie serwera stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->