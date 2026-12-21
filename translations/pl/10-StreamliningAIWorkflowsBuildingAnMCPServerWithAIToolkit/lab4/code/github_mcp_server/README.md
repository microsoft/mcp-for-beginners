# Serwer MCP przepływu pracy GitHub

Poznaj jawne zatwierdzanie klonowania repozytoriów Git i uruchamiania edytora.
Ta lekcja jest przeznaczona dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj CPython **3.13.17**, SDK MCP **2.3.0**, opcjonalnego debugpy **1.8.22**,
i opcjonalnego Inspectora **2.18.0**. Te lokalne narzędzia dydaktyczne nie są
uwierzytelnioną usługą produkcyjną.

To działający materiał uzupełniający do [Laboratorium 4](../../README.md). Serwer udostępnia
dwa narzędzia, ale operator musi jawnie zatwierdzić ich skutki uboczne.
Lista dozwolonych zawiera adresy URL repozytoriów, których użycie operator dopuszcza.

## Instalacja i uruchamianie

W tym katalogu, w PowerShellu:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Punkt końcowy to `http://127.0.0.1:3001/mcp`. W przypadku klientów stdio użyj tego samego
interpretera z `src\__init__.py stdio`. Oba narzędzia są od razu widoczne,
ale skutki uboczne są blokowane do czasu skonfigurowania uprawnień przez operatora.
Po zakończeniu zatrzymaj serwer HTTP, naciskając Ctrl+C.

W przypadku uv ustaw `UV_PROJECT_ENVIRONMENT` na krótką, dedykowaną ścieżkę, na przykład
`$env:TEMP\mcp10-github-uv`. Aby zastosować zatwierdzone rozstrzygnięcia zależności przechodnich, uruchom
`uv sync --frozen --extra dev
--python 3.13.17`, a następnie `uv run --frozen python src/__init__.py http`.
Zobacz [uwagi dotyczące konfiguracji i platform](../../../README.md#install-and-test-the-complete-module).

## Zatwierdzanie konkretnego przepływu pracy

Zatrzymaj nasłuchiwanie przed zmianą środowiska. W swoim terminalu
wybierz istniejący, dedykowany obszar roboczy, który nie jest kopią repozytorium materiałów szkoleniowych.
Użyj repozytorium GitHub przez HTTPS, do którego odczytu masz uprawnienia:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Najpierw utwórz `C:\mcp-workshop` samodzielnie; serwer nie wybierze za Ciebie obszaru roboczego
macOS/Linux użyj bezwzględnej ścieżki do natywnego pliku wykonywalnego VS Code, a nie
opakowującego skryptu powłoki. Wersja Insiders używa `MCP_VSCODE_INSIDERS_EXE` i
`use_insiders: true` argumentu narzędzia.

| Narzędzie | Argumenty | Pomyślny wynik strukturalny |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Folder i adres URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Folder i edytor |

Do klonowania użyj dokładnego adresu URL z listy dozwolonych oraz nowego względnego folderu docelowego.
Uruchomienie edytora wymaga istniejącego folderu względnego oraz opcjonalnego `use_insiders`.
Zatwierdzone adresy URL wielu repozytoriów można rozdzielić przecinkami. Nie są akceptowane symbole wieloznaczne,
dane uwierzytelniające w adresach URL, lokalne adresy URL Git ani dowolne hosty.
Podmoduły nie są klonowane rekurencyjnie. Ścieżki folderów muszą wskazywać
lokalizacje ściśle wewnątrz obszaru roboczego. Nie przyznawaj niezaufanym użytkownikom lokalnym prawa zapisu do tego
obszaru roboczego: kontrole ścieżek nie chronią przed równoczesnymi zmianami w systemie plików.

Najpierw przetestuj wykrywanie narzędzi i odmowę dostępu, korzystając z
[wspólnych instrukcji Inspectora](../../../inspector/README.md). Rzeczywiste klonowanie
wymaga zgody operatora i dostępu do sieci. Wynik narzędzia potwierdzający
uruchomienie edytora nie dowodzi, że jego interfejs graficzny został wyświetlony ani że projekt jest godny zaufania.
Przejrzyj sklonowany kod i użyj funkcji zaufania do obszaru roboczego w VS Code przed włączeniem rozszerzeń,
zadań lub skryptów projektu.

## Debugowanie i testowanie

Zatrzymaj nasłuchiwanie i uruchom serwer pod kontrolą debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

W VS Code wybierz środowisko i dołącz debugger Python do portu 5678.
Połącz klienta MCP osobno; nie istnieje automatyczny profil uruchamiania Toolkit.

Aby przetestować narzędzia bez zewnętrznych działań w GitHubie ani na komputerze, użyj
[środowiska walidacyjnego w katalogu głównym modułu](../../../README.md#install-and-test-the-complete-module).
Z katalogu modułu:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testy korzystają z tymczasowego repozytorium Git, przechwyconego procesu edytora i rzeczywistego
wywołania narzędzia MCP. Nie klonują repozytoriów z GitHuba, nie modyfikują kopii materiałów szkoleniowych
ani nie uruchamiają rzeczywistego edytora.

## Granice wdrożenia

Serwer HTTP nasłuchuje na interfejsie loopback, z dokładną listą dozwolonych wartości/Origin. Ustaw `PORT` aby to zmienić,
i zaktualizuj wszystkie adresy URL klientów. Nie udostępniaj publicznie nieuwierzytelnionego serwera.
W aplikacjach desktopowych preferuj stdio. Użycie produkcyjne wymaga
[kontroli autoryzacji i izolacji](../../../README.md#connect-and-deploy-safely)
opisanych w przeglądzie modułu.

## Rozwiązywanie problemów

- Jeśli klonowanie zostanie odrzucone, sprawdź, czy adres URL dokładnie odpowiada wpisowi w
  `MCP_ALLOWED_REPOSITORIES`, a także czy `MCP_WORKSPACE` istnieje. Uruchom ponownie
  serwer po zmianie zmiennych środowiskowych.
- Jeśli cel już istnieje, wybierz inny folder względny. Po
  przekroczeniu limitu czasu sprawdź wszelkie częściowe pliki w folderze docelowym przed ponowną próbą.
- Jeśli uruchomienie edytora zostanie odrzucone, potwierdź swoją zgodę, `MCP_ALLOW_EDITOR`,
  natywną ścieżkę do pliku wykonywalnego oraz istnienie folderu. Próba uruchomienia
  nie dowodzi, że okno edytora zostało otwarte.
- Jeśli port 3001 jest zajęty, zatrzymaj inny serwer nasłuchujący albo ustaw `PORT` i zaktualizuj
  adres URL klienta.

Wróć do [Laboratorium 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->