# Korzystanie z serwera za pomocą Microsoft Foundry Toolkit for Visual Studio Code

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Początkujący; opcjonalnie. **Szacowany czas:** 45–90 minut, nie licząc
konfiguracji. **Wymagania wstępne:** [Pierwszy serwer](../01-first-server/README.md).

**Ścieżka opcjonalna:** Przejdź od [pierwszego serwera](../01-first-server/README.md);
a następnie wróć do [ścieżki nauki](../README.md#your-learning-path).

Podczas tworzenia agenta AI nie chodzi tylko o generowanie inteligentnych odpowiedzi — chodzi również o umożliwienie agentowi podejmowania działań. W tym pomaga Model Context Protocol (MCP) MCP ułatwia agentom spójny dostęp do zewnętrznych narzędzi i usług. Można to porównać do podłączenia agenta do skrzynki narzędziowej, z której może *naprawdę* korzystać.
To tylko analogia, a nie produkt Microsoft Foundry Toolbox; zobacz
[Toolkit a Toolbox i most](#toolkit-vs-toolbox-vs-bridge).

Załóżmy, że podłączysz agenta do serwera MCP z kalkulatorem. Nagle agent może wykonywać działania matematyczne na podstawie samego polecenia, takiego jak „Ile wynosi 47 razy 89?” — bez konieczności zakodowania logiki na stałe ani tworzenia niestandardowych interfejsów API.

## Omówienie

Ta lekcja pokazuje, jak połączyć serwer MCP z kalkulatorem z agentem za pomocą
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
aby umożliwić agentowi wykonywanie działań matematycznych w języku naturalnym.

Microsoft Foundry Toolkit usprawnia tworzenie i testowanie aplikacji generatywnej
AI z modelami lokalnymi i hostowanymi w chmurze.

*Uwaga*: Obecnie Toolkit obsługuje szablony MCP w językach Python i TypeScript.

## Toolkit a Toolbox i most

Trzy podobne nazwy oznaczają różne rzeczy
([słowniku](../../00-Introduction/glossary.md#foundry-toolkit)).

| Nazwa | Co to jest | Kiedy używać | Dowiedz się więcej |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Rozszerzenie VS Code używane w tej lekcji | Tworzysz agentów i serwery MCP w edytorze | [Omówienie Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Zarządzany punkt końcowy MCP w projekcie Foundry dla wielu narzędzi: serwerów MCP, OpenAPI, A2A, wyszukiwania w sieci i innych | Kilka agentów potrzebuje jednego zarządzanego punktu końcowego; wymaga platformy Azure (płatnych zasobów) | [Omówienie Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Most MCP** | Wzorzec kursu: kod hosta udostępnia narzędzia MCP agentowi Foundry jako narzędzia funkcji | Chcesz, aby Twój kod zatwierdzał i wykonywał każde wywołanie | [Lekcja 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) i [wywoływanie funkcji](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit może wygenerować szkielet kodu dla Toolbox. Narzędzie Toolbox oznaczone jako
`require_approval=always` nie blokuje `tools/call`, dlatego kod agenta musi
[najpierw zapytać użytkownika](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Uwaga dotycząca protokołu:** Zgodność Toolbox z MCP 2026-07-28 nie została
> przetestowana; ten kurs nie deklaruje zgodności. Śledź to w
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Celach nauki

Po ukończeniu tej lekcji będziesz umieć:

- Korzystać z serwera MCP za pomocą Microsoft Foundry Toolkit.
- Skonfigurować agenta tak, aby wykrywał i wykorzystywał narzędzia udostępniane przez serwer MCP.
- Korzystać z narzędzi MCP za pomocą języka naturalnego.

## Podejście

Oto ogólny plan działania:

- Utwórz agenta i określ jego monit systemowy.
- Utwórz serwer MCP z narzędziami kalkulatora.
- Połącz narzędzie Agent Builder z serwerem MCP.
- Przetestuj wywoływanie narzędzi przez agenta za pomocą języka naturalnego.

Świetnie, teraz gdy rozumiemy cały proces, skonfigurujmy agenta AI, aby korzystał z narzędzi zewnętrznych za pośrednictwem MCP i zwiększył swoje możliwości!

## Wymagania wstępne

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 i projekt Microsoft Foundry z wdrożonym modelem.
  Korzystanie z modelu może wiązać się z opłatami.

## Ćwiczenie: korzystanie z serwera

W tym ćwiczeniu utworzysz, uruchomisz i rozbudujesz agenta AI korzystającego z narzędzi z
serwera MCP w Visual Studio Code za pomocą Microsoft Foundry Toolkit.

### -0- Krok wstępny: dodaj wdrożenie Microsoft Foundry GPT-5.1

Utwórz zasób Microsoft Foundry, wdróż **GPT-5.1**, i dodaj wdrożenie
do **My Models**. Wybierając wdrożenie, zapoznaj się z
[harmonogramem wycofywania modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

1. Otwórz **Microsoft Foundry Toolkit** z **paska aktywności**.
1. W sekcji **Catalog** wybierz **Models** aby otworzyć **Model Catalog**. Wybranie opcji **Models** otwiera **Model Catalog** na nowej karcie edytora.
1. Połącz się z projektem Microsoft Foundry i wybierz wdrożenie **GPT-5.1** .
1. Kliknij **+ Add** aby dodać wdrożenie do listy **My Models** .
1. Na **pasku aktywności**, potwierdź, że wdrożenie pojawiło się na liście.

### -1- Utwórz agenta

Narzędzie **Agent (Prompt) Builder** umożliwia tworzenie i dostosowywanie własnych agentów opartych na AI. W tej sekcji utworzysz nowego agenta i przypiszesz mu model, który będzie obsługiwał rozmowę.

1. Otwórz **Microsoft Foundry Toolkit** z **paska aktywności**.
1. W sekcji **Tools** wybierz **Agent (Prompt) Builder**. Wybranie opcji **Agent (Prompt) Builder** otwiera **Agent (Prompt) Builder** na nowej karcie edytora.
1. Kliknij przycisk **+ New Agent** . Rozszerzenie uruchomi kreator konfiguracji za pośrednictwem **palety poleceń**.
1. Wpisz nazwę **Calculator Agent** i naciśnij **Enter**.
1. W **Agent (Prompt) Builder**, wybierz wdrożony w Foundry model **GPT-5.1** .

### -2- Utwórz monit systemowy agenta

Po utworzeniu szkieletu agenta pora określić jego osobowość i cel. W tej sekcji użyjesz funkcji **Generate system prompt** do opisania zamierzonego zachowania agenta — w tym przypadku agenta-kalkulatora — i zlecisz modelowi napisanie monitu systemowego.

1. W sekcji **Prompts** kliknij przycisk **Generate system prompt** . Ten przycisk otwiera narzędzie do tworzenia monitów, które wykorzystuje AI do wygenerowania monitu systemowego dla agenta.
1. W oknie **Generate a prompt** wpisz następujący tekst: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Kliknij przycisk **Generate** . W prawym dolnym rogu pojawi się powiadomienie z informacją, że trwa generowanie monitu systemowego. Po zakończeniu generowania monit pojawi się w polu **System prompt** narzędzia **Agent (Prompt) Builder**.
1. Sprawdź **System prompt** i w razie potrzeby go zmodyfikuj.

### -3- Utwórz serwer MCP

Teraz, gdy określono już monit systemowy agenta, który kieruje jego zachowaniem i odpowiedziami, pora wyposażyć go w praktyczne możliwości. W tej sekcji utworzysz serwer MCP z kalkulatorem i narzędziami do wykonywania działań dodawania, odejmowania, mnożenia i dzielenia. Serwer umożliwi agentowi wykonywanie obliczeń w czasie rzeczywistym w odpowiedzi na polecenia w języku naturalnym.

![Zrzut ekranu dolnej części interfejsu Calculator Agent w Microsoft Foundry Toolkit for Visual Studio Code.](../../../../translated_images/pl/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit zawiera szablony do tworzenia serwerów MCP. Użyjemy
szablonu Python do utworzenia serwera MCP z kalkulatorem.

W tym lokalnym ćwiczeniu pozostaw serwer powiązany z interfejsem loopback. Nie wysyłaj poufnych
danych w monitach ani nie udostępniaj poświadczeń; dostawca modelu otrzymuje monity.

*Uwaga*: Obecnie Toolkit obsługuje szablony MCP w językach Python i TypeScript.

1. W sekcji **Tools** narzędzia **Agent (Prompt) Builder**, kliknij przycisk **+ MCP Server** . Rozszerzenie uruchomi kreator konfiguracji za pośrednictwem **palety poleceń**.
1. Wybierz **+ Add Server**.
1. Wybierz **Create a New MCP Server**.
1. Wybierz **python-weather** jako szablon.
1. Wybierz **Default folder** aby zapisać szablon serwera MCP.
1. Wprowadź następującą nazwę serwera: **Calculator**
1. Otworzy się nowe okno Visual Studio Code. Wybierz **Yes, I trust the authors**.
1. W terminalu (**Terminal** > **New Terminal**)utwórz środowisko wirtualne: `python -m venv .venv`
1. W terminalu aktywuj środowisko wirtualne:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Otwórz **pyproject.toml** i upewnij się, że `mcp` zależność jest przypięta do zestawu SDK Python 2.x używanego w tej lekcji: `"mcp[cli]>=2.3.0,<3"`.
1. W terminalu zainstaluj zależności: `pip install -e .[dev]`
1. W widoku **Explorer** na **pasku aktywności**, rozwiń katalog **src** i wybierz plik **server.py** , aby otworzyć go w edytorze.
1. Zastąp kod w pliku **server.py** poniższym kodem i zapisz plik:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Otwórz **src/\_\_init\_\_.py**. W mcp 2.x `host` i `port` są przekazywane do `server.run()` zamiast być ustawiane w `server.settings`. Jeśli szablon zawiera `server.settings.port = port` i `server.settings.host = "127.0.0.1"`, usuń te dwa wiersze i zmień wywołanie `server.run(...)` w tej samej gałęzi, aby serwer korzystał z transportu Streamable HTTP (punktu końcowego `/mcp`) zamiast przestarzałego transportu SSE:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Otwórz **.aitk/mcp.json**. Jeśli wpis serwera używa `"type": "sse"` z adresem URL kończącym się na `/sse`, zmień go tak, aby Agent Builder łączył się z punktem końcowym Streamable HTTP (zachowaj nazwę serwera i port wygenerowane przez szablon):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Uruchom agenta z serwerem MCP z kalkulatorem

Teraz, gdy agent ma już narzędzia, pora ich użyć! W tej sekcji wyślesz agentowi monity, aby sprawdzić i zweryfikować, czy korzysta z odpowiedniego narzędzia serwera MCP z kalkulatorem.

![Zrzut ekranu agenta Calculator Agent wywołującego narzędzia kalkulatora MCP w Microsoft Foundry Toolkit.](../../../../translated_images/pl/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Uruchomisz serwer MCP z kalkulatorem na komputerze lokalnym. Narzędzie **Agent
Builder** udostępnia klienta MCP, który łączy się z serwerem.

1. Naciśnij `F5` aby rozpocząć debugowanie serwera MCP. Narzędzie **Agent (Prompt) Builder** otworzy się na nowej karcie edytora. Stan serwera jest widoczny w terminalu.
1. W polu **User prompt** narzędzia **Agent (Prompt) Builder**, wpisz następujący monit: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Kliknij przycisk **Run** aby wygenerować odpowiedź agenta.
1. Sprawdź wynik agenta. Prawidłowy wynik działania arytmetycznego to **$55**.
1. Sprawdź szczegóły wywołań narzędzi. Model może wybrać inne narzędzia lub odpowiedzieć
   bez użycia żadnego z nich. Przebieg z użyciem narzędzi może wyglądać następująco:
    - Agent wybiera narzędzia **mnożenia** i **odejmowania** .
    - Odpowiednie wartości `a` i `b` są przypisywane narzędziu **mnożenia** .
    - Odpowiednie wartości `a` i `b` są przypisywane narzędziu **odejmowania** .
    - Odpowiedź każdego narzędzia jest przekazywana do odpowiedniego **Tool Response**.
    - Końcowy wynik modelu jest przekazywany w końcowym polu **Model Response**.
1. Wyślij dodatkowe monity, aby dokładniej przetestować agenta. Możesz zmienić istniejący monit w polu **User prompt** , klikając to pole i zastępując dotychczasowy monit.
1. Po zakończeniu testowania agenta możesz zatrzymać serwer w **terminalu** wpisując **CTRL/CMD+C** aby zakończyć.

## Rozwiązywanie problemów

Jeśli instalacja zależności się nie powiedzie, sprawdź wersję Pythona i dane wyjściowe
terminala, a następnie ponów próbę po aktywowaniu środowiska wirtualnego. Jeśli agent
nie może się połączyć, sprawdź wygenerowany port i dane wyjściowe terminala serwera.

## Zadanie

Spróbuj dodać kolejny wpis narzędzia do pliku **server.py** — (na przykład zwracający pierwiastek kwadratowy z liczby). Wyślij dodatkowe monity, które wymagałyby od agenta użycia nowego narzędzia (lub istniejących narzędzi). Pamiętaj o ponownym uruchomieniu serwera, aby załadować dodane narzędzia.

## Rozwiązanie

[Rozwiązanie](./solution/README.md)

## Najważniejsze wnioski

Oto najważniejsze wnioski z tego rozdziału:

- Microsoft Foundry Toolkit może korzystać z serwerów MCP i ich narzędzi.
- Możesz dodawać nowe narzędzia do serwerów MCP, rozszerzając możliwości agenta w miarę zmieniających się potrzeb.
- Microsoft Foundry Toolkit zawiera szablony serwerów MCP, które umożliwiają tworzenie niestandardowych narzędzi.

## Sprawdź swoją wiedzę

Co należy zrobić po dodaniu narzędzia do działającego serwera? Uruchom ponownie
serwer, a następnie sprawdź, czy host wykrywa i wywołuje nowe narzędzie.

## Dodatkowe zasoby

- [Dokumentacja Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Co dalej

Wróć do [ścieżki nauki](../README.md#your-learning-path) i kontynuuj
kluczowe lekcje i etap bezpieczeństwa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->