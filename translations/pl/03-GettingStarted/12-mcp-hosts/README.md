# Konfigurowanie popularnych klientów hostów MCP

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Początkujący; opcjonalnie. **Szacowany czas:** 45–90 minut, bez
konfiguracji. **Wymagania wstępne:** [Twój pierwszy serwer](../01-first-server/README.md).

**Ścieżka opcjonalna:** Od [swojego pierwszego serwera](../01-first-server/README.md);
a następnie wróć do [ścieżki nauki](../README.md#your-learning-path).

> [!NOTE]
> Przykłady HTTP w tym przewodniku korzystają z transportu **Streamable HTTP** udostępnianego pod adresem
> serwera `/mcp` endpoint (na przykład `http://localhost:8080/mcp`).
> Starszy transport HTTP+SSE (`/sse` endpoint) został uznany za przestarzały w specyfikacji MCP
> `2025-03-26`; używaj go tylko w przypadku starszych serwerów, które nie zostały jeszcze zmigrowane.
> Przykłady `localhost` dotyczą wyłącznie połączeń lokalnych. Serwery zdalne wymagają HTTPS oraz
> odpowiedniego uwierzytelniania i autoryzacji.

W tym przewodniku opisano konfigurację i używanie serwerów MCP w popularnych aplikacjach hostujących AI.
Każdy host ma własny sposób konfiguracji. Sprawdź w jego
dokumentacji, czy obsługuje wersję protokołu i funkcje serwera.

## Czego się nauczysz

Rozpoznasz hosta i jego klientów MCP, wybierzesz połączenie lokalne lub HTTP oraz
sprawdzisz uprawnienia wymagane przez serwer przed nawiązaniem połączenia.

## Czym jest host MCP?

Host **MCP** to aplikacja AI, która tworzy klienta MCP dla każdego
serwera, z którym się łączy. Host jest interfejsem, z którego korzystasz; klienci
wymieniają wiadomości z serwerami udostępniającymi narzędzia i dane.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Wymagania wstępne

- Serwer MCP, z którym chcesz się połączyć (zobacz [Moduł 3.1 — Pierwszy serwer](../01-first-server/README.md))
- Aplikacja hosta zainstalowana w systemie
- Podstawowa znajomość plików konfiguracyjnych JSON

---

## 1. Claude Desktop

**Claude Desktop** to oficjalna aplikacja komputerowa firmy Anthropic z natywną obsługą MCP.

### Instalowanie Claude Desktop

1. Pobierz Claude Desktop ze strony [claude.ai/download](https://claude.ai/download)
2. Zainstaluj aplikację i zaloguj się na swoje konto Anthropic

### Konfigurowanie Claude Desktop

Claude Desktop używa pliku konfiguracyjnego JSON do definiowania serwerów MCP.
Podane niżej ścieżki i przykładowe nazwy serwerów są symboliczne; zastąp je
poleceniami dla zainstalowanych serwerów. Przed uruchomieniem każdego polecenia sprawdź je.

**Lokalizacja pliku konfiguracyjnego:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Przykładowa konfiguracja:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Opcje konfiguracji

| Pole | Opis | Przykład |
|-------|-------------|---------|
| `command` | Program wykonywalny do uruchomienia | `"python"`, `"node"`, `"npx"` |
| `args` | Argumenty wiersza poleceń | `["-m", "my_server"]` |
| `env` | Zmienne środowiskowe | `{"API_KEY": "xxx"}` |
| `cwd` | Katalog roboczy | `"/path/to/server"` |

> **Serwery zdalne:** `claude_desktop_config.json` uruchamia lokalne serwery (stdio)
> . Aby połączyć Claude Desktop ze zdalnym serwerem Streamable HTTP, otwórz
> **Ustawienia → Łączniki → Dodaj niestandardowy łącznik** i podaj
> `https://.../mcp` URL serwera. Zobacz [Łączenie ze zdalnymi serwerami MCP](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Testowanie konfiguracji

1. Zapisz plik konfiguracyjny
2. Całkowicie uruchom ponownie Claude Desktop (zamknij aplikację i otwórz ją ponownie)
3. Otwórz nową rozmowę
4. Sprawdź, czy widoczna jest ikona 🔌, która wskazuje połączone serwery
5. Poproś Claude o użycie jednego z narzędzi

### Rozwiązywanie problemów z Claude Desktop

**Serwer nie pojawia się na liście:**
- Sprawdź składnię pliku konfiguracyjnego za pomocą walidatora JSON
- Upewnij się, że ścieżka do polecenia jest prawidłowa
- Sprawdź dzienniki Claude Desktop: Pomoc → Pokaż dzienniki

**Serwer ulega awarii podczas uruchamiania:**
- Najpierw przetestuj serwer ręcznie w terminalu
- Sprawdź, czy zmienne środowiskowe są prawidłowo ustawione
- Upewnij się, że zainstalowano wszystkie zależności

---

## 2. VS Code z GitHub Copilot

VS Code obsługuje MCP za pośrednictwem rozszerzeń GitHub Copilot Chat.

### Wymagania wstępne dotyczące VS Code

1. Zainstalowany VS Code w wersji 1.99 lub nowszej
2. Zainstalowane rozszerzenie GitHub Copilot
3. Zainstalowane rozszerzenie GitHub Copilot Chat

### Konfigurowanie VS Code

Aby rozpocząć nową sesję Copilot, skorzystaj z [lekcji VS Code](../04-vscode/README.md)
i użyj natywnej konfiguracji Copilot. Poniższe przykłady używają starszego
formatu zarządzanego przez edytor dla przestarzałego lokalnego mechanizmu Local; kwalifikujące się istniejące
wpisy można przekazywać do Copilot. Zobacz [dokumentację konfiguracji](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
zawierającą informacje o różnych formatach i ograniczeniach.

**Starsza konfiguracja obszaru roboczego** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Użyj `"type": "http"` w przypadku serwerów korzystających z transportu Streamable HTTP, a `"type": "sse"` tylko w przypadku serwerów nadal korzystających ze starszego transportu HTTP+SSE.

**Starsza konfiguracja użytkownika:** wpisy użytkownika zarządzane przez edytor korzystają z tego samego
`servers` formatu, na przykład:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

Zobacz [Korzystanie z serwerów MCP w VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) — tam znajdziesz wszystkie opcje.

### Korzystanie z MCP w VS Code

1. Otwórz sesję czatu i wybierz **Copilot** jako cel sesji.
2. Wybierz **Konfiguruj narzędzia** w polu wprowadzania tekstu czatu, aby wyświetlić narzędzia MCP i włączyć je lub wyłączyć
3. Użyj języka naturalnego, aby wywołać narzędzia: „Oblicz 25 * 48 za pomocą kalkulatora”

### Rozwiązywanie problemów z VS Code

**Serwery MCP się nie ładują:**
- Sprawdź dzienniki błędów w panelu Dane wyjściowe → „MCP”
- Załaduj ponownie okno: Ctrl+Shift+P → „Developer: Reload Window”
- Najpierw sprawdź, czy serwer działa samodzielnie

---

## 3. Cursor

**Cursor** to edytor kodu stworzony z myślą o AI, z wbudowaną obsługą MCP.

### Instalowanie Cursor

1. Pobierz Cursor ze strony [cursor.com](https://cursor.com)
2. Zainstaluj aplikację i zaloguj się

### Konfigurowanie Cursor

Cursor korzysta z formatu konfiguracji podobnego do Claude Desktop.

**Lokalizacja pliku konfiguracyjnego:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Przykładowa konfiguracja:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

Wpis `github` korzysta z oficjalnego zdalnego serwera MCP GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); starszy `@modelcontextprotocol/server-github` pakiet npm został zarchiwizowany i nie jest już utrzymywany. `${env:GITHUB_PAT}` odczytuje osobisty token dostępu GitHub ze zmiennej środowiskowej, więc token nie jest przechowywany w pliku.

### Korzystanie z MCP w Cursor

1. Otwórz czat AI w Cursor (Ctrl+L / Cmd+L)
2. Narzędzia MCP pojawiają się automatycznie w sugestiach
3. Poproś AI o wykonanie zadań przy użyciu połączonych serwerów

---

## 4. Cline

**Cline** to agent programistyczny typu open source działający jako rozszerzenie VS Code, wtyczka JetBrains i narzędzie wiersza poleceń. Wszystkie wersje obsługują MCP w ten sam sposób. Poniższe sekcje dotyczą interfejsu CLI.

### Instalowanie Cline

```bash
npm install -g cline
```

### Konfigurowanie Cline

Najpierw zaloguj się lub skonfiguruj dostawcę modelu:

```bash
cline auth
```

Dodaj serwery MCP za pomocą interaktywnego kreatora. W przypadku serwera stdio wszystko po `--` stanowi polecenie i jego argumenty; serwery zdalne wymagają określenia transportu i adresu URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Kreator wymaga interaktywnego terminala (TTY).

### Korzystanie z Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Zobacz `cline --help` oraz [cline.bot](https://cline.bot) — tam znajdziesz wszystkie opcje.

---

## 5. Windsurf

**Windsurf** to kolejny edytor kodu wspomagany przez AI z obsługą MCP.

### Konfigurowanie Windsurf

Windsurf jest teraz częścią Devin Desktop, a konfiguracja MCP uległa zmianie. Serwery MCP konfiguruje się w pliku `mcp_config.json` dla projektu, który można (dodać do repozytorium,) lub dla użytkownika. Lokalizacje i format pliku opisano w [dokumentacji MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Obsługiwane są transporty stdio, Streamable HTTP i SSE.

---

## Porównanie typów transportu

Sprawdź aktualną dokumentację hosta, aby poznać obsługiwane transporty i wersje
protokołu. MCP definiuje dwa standardowe transporty:

- **stdio** (standardowe wejście/i wyjście) łączy hosta z uruchamianym przez niego procesem lokalnym.
- **Streamable HTTP** umożliwia połączenie z serwerem lokalnym lub zdalnym (punkt końcowy zwykle
  `/mcp`).

Starszy HTTP+SSE (`/sse`) jest przestarzały. Niektóre hosty nadal go obsługują w przypadku starszych
serwerów, ale nowe powinny korzystać z transportu Streamable HTTP.

---

## Typowe problemy i ich rozwiązania

### Nie można uruchomić serwera

1. **Najpierw przetestuj serwer ręcznie:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Sprawdź ścieżkę polecenia:**
   - W miarę możliwości używaj ścieżek bezwzględnych
   - Upewnij się, że plik wykonywalny znajduje się w zmiennej PATH

3. **Sprawdź zależności:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Serwer łączy się, ale narzędzia nie działają

1. **Sprawdź dzienniki serwera** — większość hostów udostępnia opcje rejestrowania
2. **Sprawdź rejestrację narzędzi** — użyj MCP Inspector do testowania
3. **Sprawdź uprawnienia** — niektóre narzędzia wymagają dostępu do plików/lub sieci

### Zmienne środowiskowe nie są przekazywane

- Niektóre hosty filtrują zmienne środowiskowe
- Użyj pola konfiguracji `env` jawnie
- Nie umieszczaj poufnych danych w plikach konfiguracyjnych (korzystaj z zarządzania sekretami)

---

## Najlepsze praktyki w zakresie bezpieczeństwa

1. **Nigdy nie umieszczaj kluczy API** w plikach konfiguracyjnych
2. **Używaj zmiennych środowiskowych** do przechowywania poufnych danych
3. **Ogranicz uprawnienia serwera** do niezbędnego minimum
4. **Sprawdź kod serwera** przed przyznaniem mu dostępu do systemu
5. **Stosuj listy dozwolonych** dla dostępu do systemu plików i sieci

## Sprawdź swoją wiedzę

Dlaczego przed dodaniem serwera do hosta należy go sprawdzić? Narzędzia serwera mogą uzyskiwać dostęp do
plików lub sieci, korzystając z uprawnień przyznanych na Twoim komputerze.

## Podsumowanie

Host MCP łączy się z każdym serwerem za pośrednictwem klienta. Wybierz transport
obsługiwany przez obie strony i sprawdź uprawnienia serwera przed nawiązaniem połączenia.

---

## Co dalej

Wróć do [ścieżki nauki](../README.md#your-learning-path). Powiązane
materiały: [MCP Inspector](../13-mcp-inspector/README.md),
[Twój pierwszy serwer](../01-first-server/README.md), a także
[zaawansowane tematy](../../05-AdvancedTopics/README.md).

---

## Dodatkowe materiały

- [Dokumentacja MCP Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Korzystanie z serwerów MCP w VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Specyfikacja MCP — transporty](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Dokumentacja MCP Cursor](https://cursor.com/docs/context/mcp)
- [Oficjalny rejestr serwerów MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->