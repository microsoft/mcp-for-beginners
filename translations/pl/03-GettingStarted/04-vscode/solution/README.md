# Przykład konfiguracji VS Code

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skonfiguruj lokalny serwer dla Copilot w VS Code, a następnie porównaj starszy
format konfiguracji zarządzany przez edytor.

## Czego się nauczysz

Dodaj serwer stdio i sprawdź wynik wywołania narzędzia.

## Wymagania wstępne

Użyj VS Code z Copilotem i [pierwszym serwerem TypeScript](../../01-first-server/solution/typescript/README.md)
utworzonym w pełnej kopii repozytorium.

## Bieżąca konfiguracja Copilot

Zbuduj [pierwszy serwer TypeScript](../../01-first-server/solution/typescript/README.md).
W sesji Copilot uruchom **MCP: Add Server**, wybierz **Command (stdio)**,
i wpisz `node` a następnie bezwzględną ścieżkę do zbudowanego `build/index.js`.
Nadaj mu nazwę `hello-mcp` i wybierz **Global** > **Copilot Global**. Poproś Copilot
o użycie jego `add` narzędzia i sprawdź wynik działania. Zobacz [lekcję](../README.md)
zawierającą pełne instrukcje.

## Przykład starszej konfiguracji

Poniższa konfiguracja to starszy przykład zarządzany przez edytor dla przestarzałego
Local harness. Kwalifikujące się wpisy można przekazać do Copilot, ale
specyficzny dla Local prompt wejściowy w przykładzie .NET nie może zostać przekazany. Zobacz
[dokumentację konfiguracji](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
przed ponownym użyciem.

### Starszy plik mcp.json zarządzany przez edytor

Oto plik, którego możesz użyć jako odniesienia, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Skopiuj go do `.vscode` folderu w obszarze roboczym otwieranym w VS Code.

W razie potrzeby zmień wpis serwera tak, aby wskazywał Twój serwer, w tym pełne polecenie do jego uruchomienia. Użyj ścieżki bezwzględnej lub `${workspaceFolder}`: ścieżka względna, taka jak `build/index.js` działa tylko wtedy, gdy otwarty obszar roboczy jest folderem samego serwera.

W przywołanym wyżej pliku przykładowym wpis serwera wygląda następująco. Zakłada on, że to repozytorium zostało otwarte jako obszar roboczy, i uruchamia serwer TypeScript z [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), więc najpierw zbuduj ten serwer:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Może być konieczne podanie katalogu głównego repozytorium GitHub, który można pobrać za pomocą polecenia, `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

Wpis node.js odpowiada uruchomieniu `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Wpis .NET działa również z `${workspaceFolder}` zamiast `${input:repository-root}` gdy repozytorium zostało otwarte jako obszar roboczy.

- Zmień ten wpis serwera, aby dopasować go do lokalizacji pliku serwera lub wymagań dotyczących jego uruchamiania, zależnie od wybranego środowiska wykonawczego i lokalizacji serwera.

## Korzystanie z funkcji starszego serwera

- Kliknij ikonę `play` , po dodaniu *mcp.json* do folderu *.vscode* ,

    Zauważ, że ikona narzędzi zmienia się, zwiększając liczbę dostępnych narzędzi. Ikona narzędzi znajduje się bezpośrednio nad polem czatu w GitHub Copilot.

## Uruchamianie narzędzia w starszym interfejsie

- Wpisz w oknie czatu polecenie zgodne z opisem narzędzia. Na przykład, aby uruchomić narzędzie `add` wpisz coś w rodzaju „dodaj 3 do 20”.

    Nad polem tekstowym czatu powinno pojawić się narzędzie z opcją jego uruchomienia, jak na ilustracji:

    ![Wcześniejszy interfejs czatu z prośbą o zgodę na uruchomienie narzędzia add.](../../../../../translated_images/pl/vscode-agent.d5a0e0b897331060.webp)

    Wybranie narzędzia powinno dać wynik liczbowy „23”, jeśli wpisano polecenie podobne do wspomnianego wcześniej.

## Rozwiązywanie problemów

Jeśli Copilot nie może uruchomić serwera, sprawdź, czy serwer został zbudowany i czy
skonfigurowana ścieżka bezwzględna wskazuje na `build/index.js`.

## Sprawdź swoją wiedzę

Do czego odnosi się `${workspaceFolder}` w przykładzie zarządzanym przez edytor? To
folder otwarty w VS Code, więc ścieżka serwera musi być względna względem tego
folderu. Natywna konfiguracja Copilot używa innego formatu.

## Podsumowanie

Bieżąca konfiguracja Copilot i starsza konfiguracja zarządzana przez edytor używają różnych
formatów rejestrowania serwera.

## Co dalej

Kontynuuj, korzystając z [transportu stdio.](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->