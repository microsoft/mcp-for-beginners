# Laboratorium 4: Automatyzacja przepływu pracy GitHub i VS Code

Zbuduj narzędzia MCP, które klonują jawnie autoryzowane repozytorium GitHub i otwierają
wynikowy folder w VS Code za pomocą MCP SDK **2.3.0**.
Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Poziom:** Średniozaawansowany. **Czas:** 45–90 minut, bez uwzględnienia konfiguracji, pobierania
i udostępniania zasobów w chmurze.

## Cele nauczania

- Rozróżnij intencje modelu od uprawnień operatora.
- Ogranicz dostęp do systemu plików i procesów, zanim dodasz narzędzia do agenta.
- Zwracaj typowane wyniki i jawne błędy wykonania.
- Testuj narzędzia wywołujące skutki uboczne za pośrednictwem rzeczywistych tras MCP z użyciem odizolowanych danych testowych.
- Odróżniaj lokalny kod szkoleniowy od uwierzytelnionej usługi produkcyjnej.

## Wymagania wstępne

Ukończ [Laboratoria 1–3](../README.md#learning-path). Zainstaluj CPython **3.13.17**
i Git. Uruchomienie edytora wymaga ponadto VS Code lub VS Code
Insiders oraz jawnej zgody operatora. Debugowanie opcjonalnie wykorzystuje debugpy
**1.8.22** oraz [Inspector **2.18.0**](../inspector/README.md).
Do testów nie jest wymagana subskrypcja modelu.

## Projektowanie narzędzi

Przeczytaj [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Udostępnia
`git_clone_repo` oraz `open_in_vscode`; skopiowane narzędzie pogodowe zostało usunięte.
Narzędzia zwracają modele Pydantic, dzięki czemu klienci otrzymują dane wyjściowe czytelne dla maszyn.

Operator (osoba uruchamiająca serwer) konfiguruje dedykowany, istniejący
`MCP_WORKSPACE`. Lista dozwolonych to jawny zestaw dozwolonych wartości.
Każdy żądany folder musi po ścisłym rozwiązaniu ścieżki znajdować się wewnątrz tego katalogu. Klonowanie wymaga ponadto
dokładnego adresu HTTPS GitHub w `MCP_ALLOWED_REPOSITORIES`.
Istniejące lokalizacje docelowe są odrzucane. Proces Git nie pobiera rekurencyjnie podmodułów
i ma ograniczony czas działania. Nie jest używana powłoka.

Otwieranie projektu to osobny skutek uboczny. Wymagaj `MCP_ALLOW_EDITOR=1`
oraz zaufanego natywnego pliku wykonywalnego w `MCP_VSCODE_EXE` lub
`MCP_VSCODE_INSIDERS_EXE`. Narzędzia nie zamieniają ścieżki podanej przez model w
polecenie powłoki ani nie polegają na skojarzeniach plików w systemie Windows.

Adnotacja taka jak `destructiveHint: false` to metadane opisowe, a nie
zezwolenie. Uwierzytelnione wdrożenie nadal wymaga uprawnień przypisanych poszczególnym użytkownikom
oraz procedury potwierdzania przed klonowaniem lub uruchomieniem edytora.

## Uruchamianie przykładu

Postępuj zgodnie z [dokładnymi instrukcjami konfiguracji i poleceniami z przykładu](code/github_mcp_server/README.md).
Domyślnie można wyszukiwać narzędzia, ale oba odmawiają wykonania działań powodujących skutki uboczne. Pozostaw to
ustawienie podczas zapoznawania się ze schematami i wynikami błędów w Inspectorze.
Wypróbuj `git_clone_repo` z adresem HTTPS GitHub i nowym folderem względnym
bez konfigurowania listy dozwolonych. Oczekuj błędu informującego, że repozytorium nie znajduje się
w `MCP_ALLOWED_REPOSITORIES`; klonowanie nie powinno się rozpocząć.

W przypadku desktopowego Agent Buildera lub trybu agenta Copilot ręcznie dodaj lokalny
punkt końcowy Streamable HTTP albo skonfiguruj proces stdio. Używaj tylko wersji hosta
obsługującej wymagany protokół i zatwierdzaj wyłącznie zamierzone narzędzia.
Wybierz dostępny model na swoim koncie; nie polegaj na nazwie modelu z
poprzednich warsztatów.

Po skonfigurowaniu obszaru roboczego, listy dozwolonych repozytoriów i edytora przez operatora
przykładowe polecenie może brzmieć:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Polecenia dla narzędzi nie zastępują potwierdzenia wymuszanego przez hosta. Nie podawaj
danych uwierzytelniających ani nie wykonuj tego polecenia na rzeczywistym repozytorium podczas automatycznej
weryfikacji.

## Testowanie bez modyfikacji zewnętrznych zasobów

W środowisku walidacyjnym [katalogu głównego modułu](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Test Git tworzy i klonuje tymczasowe lokalne repozytorium. Podmienia wyłącznie
zdalne źródło GitHub, więc rzeczywiste operacje Git i systemu plików są wykonywane wewnątrz
danych testowych. Test edytora przechwytuje dokładne wywołanie natywnego procesu
bez otwierania aplikacji. Przypadki dotyczące ponownego użycia lokalizacji docelowej, nieprawidłowego adresu URL, wyjścia poza dozwoloną ścieżkę,
uprawnień i przekroczenia limitu czasu zwracają jawne błędy przez MCP.

Te testy nie stanowią dowodu, że klonowanie z GitHub ani graficzny interfejs pulpitu działają poprawnie. Takie
kontrole wykonuj wyłącznie za osobną zgodą i w dedykowanym katalogu. Zobacz
[ograniczenia produkcyjne](../README.md#connect-and-deploy-safely) przed wdrożeniem
jakiejkolwiek usługi uruchamiającej procesy.

## Sprawdzanie i rozwiązywanie problemów

Dlaczego przykładowe polecenie nie stanowi wystarczającego upoważnienia? Model może zażądać
użycia narzędzia, ale serwer egzekwuje ograniczenia obszaru roboczego, listę dozwolonych adresów URL i wybór
edytora; host produkcyjny wymaga również potwierdzenia przypisanego użytkownikowi. Jeśli wywołanie
zostanie odrzucone mimo zatwierdzenia, sprawdź dokładny adres URL, istniejący obszar roboczy i
ścieżkę względną, korzystając z [instrukcji do przykładu](code/github_mcp_server/README.md#troubleshooting).

## Efekty warsztatów

Przećwiczyłeś wybór modelu, nowoczesne wyszukiwanie narzędzi, automatyzację przeglądarki,
typowane funkcje pogodowe oraz narzędzia przepływu pracy uwzględniające autoryzację.
Poprzednio: [Laboratorium 3: Tworzenie i debugowanie serwera pogodowego](../lab3/README.md).
Przejdź do
[Modułu 11](../../11-MCPServerHandsOnLabs/README.md), albo wróć do
[omówienia Modułu 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->