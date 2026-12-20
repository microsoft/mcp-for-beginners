# Tworzenie hostowanego agenta za pomocą Foundry Toolbox

**Opcjonalnie – wymagana chmura.** Ta lekcja nie należy do bezpłatnej ścieżki dla początkujących.

**Etap 5 · Zaawansowany · Opcjonalnie.** **Szacowany czas:** 60–90 minut,
bez uwzględnienia przygotowania zasobów w chmurze. **Wymagania wstępne:**
[Czym jest Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lekcja 3.16) oraz
[Integracja MCP z agentami Foundry](../mcp-foundry-agent-integration/README.md)
(lekcja 5.13).

> [!WARNING]
> **Wymaga Azure (płatne zasoby).** Potrzebujesz subskrypcji Azure,
> [projektu Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> z toolboxem i wdrożonym modelem. Korzystanie z tych zasobów może wiązać się z opłatami
> przez cały okres ich istnienia. Jeśli realizujesz bezpłatną ścieżkę dla początkujących, pomiń tę lekcję; dalsza część kursu od niej nie zależy. Po zakończeniu
> postępuj zgodnie z instrukcjami
> [Czyszczenie zasobów po zakończeniu](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Zastrzeżenie dotyczące hostowanego punktu końcowego:** Ten cel dotyczy lokalnego kodu i
narzędzi używanych w tym kursie, a nie hostowanej usługi firmy Microsoft. Ta lekcja nie potwierdza, której wersji MCP używa hostowany punkt końcowy Foundry Toolbox; kurs nie
przetestował tego punktu końcowego pod kątem zgodności z
przetestował tego punktu końcowego pod kątem zgodności z `2026-07-28`. Przykłady wywołują toolbox
za pośrednictwem bibliotek agentów firmy Microsoft, więc nie wyświetlają wersji protokołu.
Zanim zaczniesz polegać na jakimkolwiek `2026-07-28` zachowaniu, sprawdź
[dokumentację Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
i uruchom skrypt listujący z
[lekcji 3.16,](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
który wyświetla wersję uzgadnianą przez toolbox. Postępy śledź w
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Czego się nauczysz

Po ukończeniu tej lekcji będziesz umieć:

- Uruchomić hostowanego agenta w Pythonie lub .NET, który pobiera narzędzia z
  toolboxa.
- Pokazać, że `require_approval=always` samo w sobie nie zatrzymuje wywołania narzędzia, oraz
  dodać po stronie wywołującego kontrolę wymagającą zatwierdzenia przez użytkownika.
- Przypiąć agenta do jednej wersji toolboxa i wyjaśnić, jak działa promocja wersji.
- Wyjaśnić, kiedy włączyć wyszukiwanie narzędzi w dużym toolboxie.
- Opisać, jak toolbox uwierzytelnia się w narzędziu podrzędnym w imieniu użytkownika.

## Toolkit, Toolbox i most to różne rzeczy

**Foundry Toolkit** to rozszerzenie programu VS Code, które może wygenerować kod początkowy dla
toolboxa. **Foundry Toolbox** to zarządzany punkt końcowy MCP używany w tej lekcji.
**Most MCP** z [lekcji 5.13](../mcp-foundry-agent-integration/README.md) to
wzorzec kursu, w którym własny kod przekazuje narzędzia MCP agentowi. Zobacz
[tabelę porównawczą](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
oraz hasła w glosariuszu dotyczące
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) i
[mostu MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Jak działają przykłady

Każdy przykład składa się z dwóch programów:

- A **hostowany agent,** który udostępnia protokół Responses pod adresem
  `http://localhost:8088`. Łączy się z toolboxem przez MCP za pomocą tokenu
  Microsoft Entra i pozwala modelowi wybierać narzędzia.
- Niewielki **program wywołujący,** który wysyła pytanie do agenta. Gdy agent chce
  uruchomić narzędzie wymagające zatwierdzenia, program wywołujący wyświetla jego nazwę i
  argumenty oraz pyta o zgodę `y/N` przed uruchomieniem czegokolwiek.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Opis tekstowy:* zadajesz pytanie programowi wywołującemu, który wysyła je do
hostowanego agenta. Agent wyświetla listę narzędzi toolboxa. Gdy model wybiera
narzędzie wymagające zatwierdzenia, agent zamiast je wywołać zwraca żądanie zatwierdzenia.
Program wywołujący wyświetla nazwę narzędzia i argumenty oraz pyta o `y`.
Zwraca odpowiedź w tej samej konwersacji. Agent wywołuje narzędzie
tylko po uzyskaniu zgody; w przeciwnym razie odpowiada bez użycia narzędzia.

| Język | Hostowany agent | Program wywołujący | Kontrola zatwierdzenia |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Instrukcje konfiguracji i uruchamiania znajdziesz w plikach [README dla Pythona](python/README.md) i
[README dla .NET](dotnet/README.md).

## Za zatwierdzanie odpowiada Twój kod

W toolboxie możesz oznaczyć narzędzie jako `require_approval=always`
([Skonfiguruj require_approval dla narzędzia](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
To ustawienie to **metadane**. Punkt końcowy MCP toolboxa **nie blokuje**
`tools/call` wywołania tego narzędzia, więc agent nadal może je wywołać bez pytania kogokolwiek o zgodę. Zdanie w monicie systemowym, takie jak „zawsze najpierw pytaj”, również nie
wymusza zatwierdzenia. Kod uruchamiający agenta musi wstrzymać działanie, zapytać
użytkownika i wznowić je dopiero po uzyskaniu zgody. Zobacz
Wymuszanie zatwierdzania narzędzi
[Frameworki agentów są pomocne, ale same nie wykonują kontroli:](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

W Pythonie

- odczytuje `FoundryToolbox` metadane narzędzia `require_approval` gdy nie ustawisz
  , i zamienia wywołanie tego narzędzia w `approval_mode`W .NET
  `mcp_approval_request`.
- opakowuje `AddFoundryToolboxes` narzędzia, aby generowały `always` żądanie zatwierdzenia zamiast się uruchamiać.
  Oba rozwiązania jedynie

tworzą **żądanie. Ktoś nadal musi je wyświetlić użytkownikowi** i odesłać odpowiedź. W tych przykładach robi to program wywołujący, a decyzję
podejmuje jedna niewielka funkcja, którą można przetestować:
Zatwierdza tylko wtedy, gdy wpiszesz

- lub `y` Odrzuca `yes`.
- wszystko inne, w tym pusty wiersz. **Odrzuca** również wtedy, gdy nie ma kogo zapytać
- na przykład gdy dane wejściowe są przekierowane potokiem lub **program działa w CI** Odrzuca (żądanie, którego nie otrzymała, albo takie, w którym brakuje nazwy narzędzia lub
  argumenty nie są obiektem JSON.).
- Wysyła odpowiedź jako **z pasującym** , w ramach tej samej konwersacji
  Python
- , w skróconej wersji; pełna wersja wyświetla też powód odrzucenia `mcp_approval_response` .NET
  `approval_request_id`stosuje te same zasady w (`previous_response_id`).

Nie wyłączaj przechowywania odpowiedzi (`approval.py`Hostowany agent przechowuje każde oczekujące żądanie):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

zatwierdzenia, aby dopasować do niego Twoją odpowiedź. Jeśli program wywołujący wysyła (`ApprovalGate.cs`) , host Python nie zapisuje tego stanu, więc nie można dopasować do niego `ApprovalGate.Decide`.

> [!IMPORTANT]
> **odpowiedzi. Przykłady nigdy nie ustawiają.** Learn zaleca używanie
> chyba że środowisko wykonawcze potrafi wstrzymać działanie, zebrać odpowiedź i wznowić je. Te przykłady to potrafią, dlatego zachowują
> `"store": false`. Porównaj to z pozostałymi materiałami kursu dotyczącymi zatwierdzania:
> `mcp_approval_response` Wskazówki dotyczące zatwierdzania w `store`.

Dodawanie LLM do klienta `require_approval: never` Typowane
zatwierdzanie w
`always`lekcji 5.13

- Zatwierdzanie należy do agenta [w lekcji 3.16.](../../03-GettingStarted/03-llm-client/README.md).
- Moduł`yes` bezpieczeństwa [Przypinanie wersji toolboxa](../mcp-foundry-agent-integration/README.md).
- [Każda zmiana toolboxa tworzy nową, niezmienną](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  wersję
- Zarządzanie wersjami toolboxa [Pierwsza wersja staje się](../../02-Security/README.md).

## toolboxa. Późniejsze wersje nie

trafiają do agentów, dopóki nie **promujesz jednej z nich do wersji domyślnej**
([Toolbox ma dwa punkty końcowe](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Pobieranie punktu końcowego MCP toolboxa `default_version`Rola
Punkt końcowy
[Działanie](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Konsument
([Zawsze udostępnia bieżącą](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Programista | Udostępnia dokładnie tę wersję | Wybierz odpowiedni wariant |
| --- | --- | --- |
| Wybór punktu końcowego toolboxa | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Korzystaj z wersji domyślnej `default_version` |
| punktu końcowego konsumenta | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | . Promowanie nowej wersji zmienia |

narzędzia agenta bez ponownego wdrażania. Oba przykłady domyślnie działają w ten sposób.
([Przypnij wersję](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **punktu końcowego programisty** (. Agent zachowuje te same narzędzia)do czasu zmiany konfiguracji. Użyj tej opcji, aby przetestować wersję przed jej
  promowaniem albo wdrażać zmiany stopniowo, agent po agencie.
- **W przykładzie w Pythonie przypnij wersję, ustawiając** (na)punkt końcowy programisty; ma on pierwszeństwo przed
  . Przykład .NET
  używa

z nazwą toolboxa, co łączy się z punktem końcowym konsumenta `TOOLBOX_ENDPOINT` i korzysta z wersji domyślnej.
Wyszukiwanie narzędzi w dużym toolboxie `TOOLBOX_NAME`Gdy toolbox zawiera wiele narzędzi, wysyłanie modelowi opisów ich wszystkich
marnuje kontekst i zwiększa prawdopodobieństwo błędnych wyborów. `AddFoundryToolboxes` Wyszukiwanie narzędzi
rozwiązuje ten problem. Dodaj

## do toolboxa albo wybierz

Wyszukiwanie
narzędzi w Foundry Toolkit. Następnie
[ukrywa narzędzia toolboxa i](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
zamiast nich udostępnia dwa narzędzia pomocnicze `{"type": "toolbox_search"}` Jak działa wyszukiwanie narzędzi **przyjmuje zapytanie w języku naturalnym
i opcjonalny parametr** (domyślnie 5, maksymalnie 10), `tools/list` a następnie zwraca najlepiej dopasowane definicje narzędzi,
uszeregowane według BM25.
([uruchamia znalezione narzędzie na podstawie jego nazwy.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` Learn zaleca wyszukiwanie narzędzi, gdy toolbox zawiera ich ponad 10–15. Aby ułatwić znajdowanie `query` ważnych narzędzi, ustaw `limit`
  (lub) dla narzędzia
  nadal obowiązuje: kontrola programu wywołującego pokazuje
- `call_tool` rzeczywistą

nazwę narzędzia oraz
argumenty w żądaniu zatwierdzenia, dlatego przed zatwierdzeniem uważnie je przeczytaj. Przykłady nie wymagają zmian w kodzie, aby korzystać z wyszukiwania narzędzi. `pin` Uwierzytelnianie w imieniu użytkownika `additional_search_text` Agent zawsze uwierzytelnia się w toolboxie za pomocą własnej tożsamości Entra
([Twoje](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

poświadczenie programisty podczas lokalnego uruchamiania **. Niektóre narzędzia podrzędne muszą też** wiedzieć,
który użytkownik
`call_tool` wysyła żądanie, na przykład aby odczytać tylko jego pocztę lub

## pliki. Konfigurujesz to w

połączeniu projektu (narzędzia, a nie w
kodzie)agenta
Konfigurowanie delegowania użytkownika Microsoft Entra **Wybierz typ uwierzytelniania dla połączenia** Typ uwierzytelniania
Kto działa **Uwagi**, Foundry lub tożsamość agenta w imieniu użytkownika
Używa kontekstu użytkownika z przychodzącego żądania agenta ([Wersja zapoznawcza](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Tożsamość agenta w imieniu użytkownika
([Wymaga](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| schematu punktu końcowego | Użytkownik loguje się do narzędzia w trakcie konwersacji | Użytkownik osobno wyraża zgodę OAuth |
| --- | --- | --- |
| `UserEntraToken` | Opis tekstowy | użytkownik loguje się w aplikacji klienckiej, która wysyła |
| `AgentOnBehalfOfUser` (**żądanie do hostowanego agenta. Agent wywołuje toolbox za pomocą własnego tokenu i identyfikatora wywołania z żądania. Toolbox wyszukuje połączenie narzędzia, pobiera**) | token delegowany dla tego użytkownika i wywołuje narzędzie podrzędne. Narzędzie zwraca | wyłącznie dane widoczne dla tego użytkownika. `AgentBlueprint` Pamiętaj o tych zasadach: |
| `OAuth2` | Integracje hostowanego agenta przekazują toolboxowi identyfikator wywołania z żądania, aby | ustawić |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*nagłówek:* . Nigdy nie wpisuj go na stałe ani nie używaj ponownie identyfikatora
z innego żądania.
Narzędzia OpenAPI nie obsługują przekazywania tożsamości OAuth
nawet w toolboxie. Użyj dla nich uwierzytelniania anonimowego, opartego na kluczu lub zarządzanej tożsamości.
Przetestuj rozwiązanie z dwoma różnymi użytkownikami i upewnij się, że każdy widzi tylko własne dane.

Nie rejestruj tokenów ani linków zgody.

- Informacje o tych zagadnieniach znajdziesz w sekcjach
  Opcje delegowania użytkownika (i `x-agent-foundry-call-id` Łączenie agenta z toolboxem)Funkcje w wersji zapoznawczej
  Te funkcje toolboxa są w
- [wersji zapoznawczej](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  . Mogą ulec zmianie i mogą nie być
  dostępne we wszystkich regionach:
- Tworzenie hostowanego agenta za pomocą Foundry Toolbox
  Opcjonalnie – wymagana chmura

Ta lekcja nie należy do bezpłatnej ścieżki dla początkujących.
[Etap 5 · Zaawansowany · Opcjonalnie](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
Szacowany czas
[60–90 minut,](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## bez uwzględnienia przygotowania zasobów w chmurze.

Wymagania wstępne **Czym jest Foundry Toolbox?**. lekcja 3.16
oraz

- **Umiejętności** (**Wersja zapoznawcza**):
  [Umiejętności](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Zarządzane konektory** (**Wersja zapoznawcza**): zarządzane serwery MCP obsługiwane przez
  [przestrzenie nazw konektorów](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Długotrwałe zadania** (**Wersja zapoznawcza**):
  [Operacje długotrwałe](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn łączy tę funkcję ze specyfikacją MCP `2025-11-25`. Ten kurs
  nie został przetestowany pod kątem zgodności z `2026-07-28`; zobacz
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** uwierzytelnianie (**Wersja zapoznawcza**): zobacz
  [Zaloguj się w imieniu użytkownika](#sign-in-on-the-users-behalf).

Przykłady nie zależą od żadnej funkcji w wersji zapoznawczej.

## Uruchamianie przykładów

1. Utwórz toolbox lub użyj istniejącego, zawierającego co najmniej jedno narzędzie. Aby sprawdzić, czy kontrola zatwierdzania
   działa, oznacz jedno narzędzie `require_approval=always`. Postępuj zgodnie z instrukcjami w
   [Pobieranie punktu końcowego toolboxa](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   w lekcji 3.16.
2. Postępuj zgodnie z instrukcjami w pliku [Python README](python/README.md) lub w pliku
   [.NET README](dotnet/README.md) aby skonfigurować `.env`, uruchomić agenta i uruchomić
   program wywołujący.
3. Zadaj pytanie wymagające użycia narzędzia zatwierdzania. Najpierw odpowiedz `n` i potwierdź, że
   narzędzie nie zostanie uruchomione. Następnie zadaj pytanie ponownie i odpowiedz `y`.
4. Uruchom testy offline. Sprawdzają reguły zatwierdzania bez platformy Azure.

## Inne języki

Firma Microsoft utrzymuje integracje toolboxów tylko dla języków **Python i .NET** , dlatego ta
lekcja nie zawiera przykładów w językach TypeScript, Java ani Rust. W przypadku innego języka
potrzebny byłby zwykły klient MCP Streamable HTTP, własne logowanie Entra dla
`https://ai.azure.com/.default`oraz własna implementacja kontraktu środowiska uruchomieniowego hostowanego agenta
środowiska uruchomieniowego
([Użyj toolboxa z hostowanym agentem](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Przykłady w innych językach są planowane. Czekają na testy zgodności ze
specyfikacją MCP `2026-07-28`; śledź postępy w
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Czyszczenie po zakończeniu

Usuń utworzone zasoby, aby przestać za nie płacić. Użyj
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` w wersji 1.25 lub nowszej wraz z `microsoft.foundry` rozszerzeniem):

1. Zatrzymaj lokalnego agenta (Ctrl+C) i usuń swój `.env`
   plik. Jeśli uruchomiono hosta Python, można też usunąć jego lokalny folder stanu
   (`~/.agentserver/state_stores`albo folder w `AGENTSERVER_STATE_ROOT`).
2. Usuń toolbox. Jego punkt końcowy przestanie wtedy działać:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Jeśli toolbox jest zadeklarowany w pliku `azure.yaml`, `azd deploy --all`
   utworzy go ponownie; usuń go również z `azure.yaml` także.
3. Usuń wszystkie połączenia utworzone wyłącznie na potrzeby tej lekcji:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Jeśli `azd` utworzono projekt Foundry na potrzeby tej lekcji, uruchom `azd down` z tego
   folderu. Spowoduje to trwałe usunięcie grupy zasobów projektu i
   wszystkich jej zasobów, więc nie uruchamiaj tego polecenia dla współdzielonego projektu. Jeśli wybrano
   istniejący **projekt,** pozostawia `azd down` projekt, jego grupę zasobów
   oraz wdrożonego hostowanego agenta bez zmian; usuń osobno te zasoby, których już nie potrzebujesz
   osobno (na przykład w portalu Foundry).
5. Jeśli utworzono grupę zasobów wyłącznie na potrzeby tej lekcji, można ją usunąć w
   portalu Azure.

Zobacz [Czyszczenie zasobów](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Rozwiązywanie problemów

| Objaw | Co sprawdzić |
| --- | --- |
| Agent kończy działanie z błędem o brakującym ustawieniu | Skopiuj `.env.example` do `.env` i uzupełnij każdą wartość. |
| Odpowiedź HTTP 401 lub 403 z toolboxa | Zaloguj się ponownie za pomocą `az login`i sprawdź swoją rolę w projekcie. Zobacz [Uwierzytelnianie agenta w toolboxie](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agent uruchamia się, ale nie ma żadnych narzędzi | Sprawdź `TOOLBOX_NAME` i upewnij się, że wersja domyślna zawiera narzędzia. Zobacz [Rozwiązywanie problemów z połączeniem](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Nie pojawia się monit o zatwierdzenie | Narzędzie nie jest oznaczone jako `require_approval=always` w wersji używanej przez agenta. Sprawdź wersję lub przypnij ją. |
| Odpowiedź zatwierdzająca zostaje odrzucona | Program wywołujący przesłał odpowiedź w nowej konwersacji lub magazyn był wyłączony. Prześlij ją za pomocą `previous_response_id` i nie ustawiaj `store` na `false`. |
| Program wywołujący odmawia bez pytania | Wejście nie jest interaktywne (przekierowane lub CI). Uruchom program wywołujący w terminalu. |
| Inne problemy | Zobacz [rozwiązywanie problemów w lekcji 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) oraz [Rozwiązywanie problemów](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Nigdy nie umieszczaj tokenów w zgłoszeniach do pomocy technicznej. |

## Sprawdź swoją wiedzę

1. Narzędzie jest oznaczone jako `require_approval=always`. Co uniemożliwia niezatwierdzone wywołanie?
   *Twój kod: program wywołujący pyta użytkownika i zatwierdza wyłącznie po otrzymaniu jednoznacznej odpowiedzi twierdzącej.
   Punkt końcowy toolboxa nie blokuje wywołania.*
2. Program wywołujący działa w CI bez terminala. Co powinna zrobić kontrola zatwierdzania?
   *Odrzucić wywołanie.*
3. Utworzono wersję 3 toolboxa, ale agenci nadal używają wersji 2. Dlaczego?
   *Wersja 3 nie została ustawiona jako domyślna. Ustaw ją jako domyślną lub przypnij agentów do
   punktu końcowego deweloperskiego wersji 3.*
4. Kiedy należy włączyć wyszukiwanie narzędzi? *Gdy toolbox zawiera wiele narzędzi (Learn
   zaleca w przypadku ponad 10–15 narzędzi).*

## Podsumowanie i następny krok

Uruchomiono hostowanego agenta, który pobiera narzędzia z toolboxa Foundry, i
dodano w swoim kodzie kontrolę zatwierdzania, ponieważ toolbox nie wymusza
`require_approval`tego. Zobaczono też, jak przypinać wersje, przeszukiwać duże toolboxy,
i logować się w imieniu użytkownika. Pamiętaj, aby [wyczyścić zasoby](#clean-up-when-you-finish),
, a następnie wrócić do [omówienia tematów zaawansowanych](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->