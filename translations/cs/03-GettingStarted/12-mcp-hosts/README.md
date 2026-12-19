# Nastavení oblíbených klientských aplikací hostitele MCP

Tato lekce se vztahuje ke specifikaci [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začátečník; nepovinné. **Odhadovaný čas:** 45–90 minut, bez započítání
nastavení. **Předpoklad:** [Váš první server](../01-first-server/README.md).

**Nepovinná cesta:** Od [vašeho prvního serveru](../01-first-server/README.md);
se pak vraťte na [výukovou cestu](../README.md#your-learning-path).

> [!NOTE]
> Příklady HTTP v této příručce používají transport **Streamable HTTP** , který je dostupný na adrese
> koncový bod serveru `/mcp` koncový bod (například `http://localhost:8080/mcp`). Transport
> starší HTTP+SSE (`/sse` koncový bod) byl ve specifikaci MCP označen jako zastaralý
> `2025-03-26`; používejte ho pouze u starších serverů, které ještě nepřešly na novější variantu.
> Tyto `localhost` příklady jsou určeny pouze pro místní použití. Vzdálené servery vyžadují HTTPS a
> odpovídající ověřování a autorizaci.

Tato příručka popisuje, jak konfigurovat a používat servery MCP v oblíbených aplikacích
hostitelů s umělou inteligencí. Každý hostitel má vlastní způsob konfigurace. Ověřte si v jeho
dokumentaci podporu revize protokolu a funkcí serveru.

## Co se naučíte

Určit hostitele a jeho klienty MCP, zvolit místní nebo HTTP připojení a
před připojením zkontrolovat oprávnění, která server potřebuje.

## Co je hostitel MCP?

Hostitel MCP **hostitel MCP** je aplikace s umělou inteligencí, která vytváří klienta MCP pro každý
server, ke kterému se připojuje. Hostitel je rozhraní, které používáte; klienti
si vyměňují zprávy se servery, které poskytují nástroje a data.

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

## Předpoklady

- Server MCP, ke kterému se chcete připojit (viz [Modul 3.1 – První server](../01-first-server/README.md))
- Aplikace hostitele nainstalovaná ve vašem systému
- Základní znalost konfiguračních souborů JSON

---

## 1. Claude Desktop

**Claude Desktop** je oficiální desktopová aplikace společnosti Anthropic s nativní podporou MCP.

### Instalace Claude Desktop

1. Stáhněte si Claude Desktop z webu [claude.ai/download](https://claude.ai/download)
2. Nainstalujte aplikaci a přihlaste se pomocí svého účtu Anthropic

### Konfigurace Claude Desktop

Claude Desktop používá konfigurační soubor JSON k definování serverů MCP.
Níže uvedené cesty a příklady názvů serverů jsou zástupné; nahraďte je
příkazy pro servery, které jste nainstalovali. Před spuštěním každý příkaz zkontrolujte.

**Umístění konfiguračního souboru:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Příklad konfigurace:**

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

### Možnosti konfigurace

| Pole | Popis | Příklad |
|-------|-------------|---------|
| `command` | Spustitelný soubor, který se má spustit | `"python"`, `"node"`, `"npx"` |
| `args` | Argumenty příkazového řádku | `["-m", "my_server"]` |
| `env` | Proměnné prostředí | `{"API_KEY": "xxx"}` |
| `cwd` | Pracovní adresář | `"/path/to/server"` |

> **Vzdálené servery:** `claude_desktop_config.json` spouští místní servery (stdio)
> serverů. Chcete-li Claude Desktop připojit ke vzdálenému serveru Streamable HTTP, otevřete
> **Nastavení → Konektory → Přidat vlastní konektor** a zadejte adresu
> `https://.../mcp` URL. Viz [Připojení ke vzdáleným serverům MCP](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Otestování nastavení

1. Uložte konfigurační soubor
2. Úplně restartujte Claude Desktop (ukončete aplikaci a znovu ji otevřete)
3. Otevřete novou konverzaci
4. Vyhledejte ikonu 🔌 označující připojené servery
5. Požádejte Claude, aby použil některý z vašich nástrojů

### Řešení problémů s Claude Desktop

**Server se nezobrazuje:**
- Zkontrolujte syntaxi konfiguračního souboru pomocí validátoru JSON
- Ověřte, zda je cesta k příkazu správná
- Zkontrolujte protokoly Claude Desktop: Nápověda → Zobrazit protokoly

**Server při spuštění havaruje:**
- Nejprve server ručně otestujte v terminálu
- Zkontrolujte, zda jsou správně nastavené proměnné prostředí
- Ověřte, že jsou nainstalovány všechny závislosti

---

## 2. VS Code s GitHub Copilot

VS Code podporuje MCP prostřednictvím rozšíření GitHub Copilot Chat.

### Předpoklady pro VS Code

1. Nainstalovaný VS Code 1.99 nebo novější
2. Nainstalované rozšíření GitHub Copilot
3. Nainstalované rozšíření GitHub Copilot Chat

### Konfigurace VS Code

Pokud začínáte novou relaci Copilotu, postupujte podle [lekce VS Code](../04-vscode/README.md)
a použijte nativní konfiguraci Copilotu. Níže uvedené příklady používají starší
formát spravovaný editorem pro zastaralý Local harness; způsobilé stávající
záznamy lze předat Copilotu. Různé formáty a omezení najdete v [referenční příručce ke konfiguraci](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
.

**Zastaralá konfigurace pracovního prostoru** (`.vscode/mcp.json`):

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

Použijte `"type": "http"` pro servery, které používají transport Streamable HTTP, a `"type": "sse"` pouze pro servery, které stále používají starší transport HTTP+SSE.

**Zastaralá konfigurace uživatele:** Uživatelské záznamy spravované editorem používají stejný
`servers` formát, například:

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

Viz [Používání serverů MCP ve VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) – najdete zde všechny možnosti.

### Používání MCP ve VS Code

1. Otevřete chatovací relaci a jako cíl relace vyberte **Copilot** .
2. V chatovacím poli vyberte **Konfigurovat nástroje** a zobrazte nástroje MCP; poté je povolte nebo zakažte
3. Nástroje můžete vyvolávat přirozeným jazykem: „Vypočítej 25 * 48 pomocí kalkulačky“

### Řešení problémů s VS Code

**Servery MCP se nenačítají:**
- Chybové protokoly zkontrolujte v panelu Výstup → „MCP“
- Znovu načtěte okno: Ctrl+Shift+P → „Developer: Reload Window“
- Nejprve ověřte, že server funguje samostatně

---

## 3. Cursor

**Cursor** je editor kódu zaměřený na umělou inteligenci s integrovanou podporou MCP.

### Instalace Cursor

1. Stáhněte si Cursor z webu [cursor.com](https://cursor.com)
2. Nainstalujte aplikaci a přihlaste se

### Konfigurace Cursor

Cursor používá podobný formát konfigurace jako Claude Desktop.

**Umístění konfiguračního souboru:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Příklad konfigurace:**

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

Položka `github` používá oficiální vzdálený server MCP od GitHubu ([github/github-mcp-server](https://github.com/github/github-mcp-server)); starší `@modelcontextprotocol/server-github` balíček npm je archivovaný a neudržovaný. `${env:GITHUB_PAT}` načítá osobní přístupový token GitHubu z prostředí, takže token není uložen v souboru.

### Používání MCP v Cursor

1. Otevřete chat s umělou inteligencí v Cursoru (Ctrl+L / Cmd+L)
2. Nástroje MCP se automaticky zobrazí v návrzích
3. Požádejte umělou inteligenci o provedení úkolů pomocí připojených serverů

---

## 4. Cline

**Cline** je open-source programovací agent, který funguje jako rozšíření VS Code, plugin pro JetBrains a nástroj příkazového řádku. Všechny varianty podporují MCP stejně. Níže uvedené části používají CLI.

### Instalace Cline

```bash
npm install -g cline
```

### Konfigurace Cline

Nejprve se přihlaste nebo nakonfigurujte poskytovatele modelu:

```bash
cline auth
```

Přidejte servery MCP pomocí interaktivního průvodce. U serveru stdio je vše za `--` příkaz a jeho argumenty; u vzdálených serverů zadejte transport a adresu URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Průvodce vyžaduje interaktivní terminál (TTY).

### Používání Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Viz `cline --help` a [cline.bot](https://cline.bot) – najdete zde všechny možnosti.

---

## 5. Windsurf

**Windsurf** je další editor kódu s umělou inteligencí a podporou MCP.

### Konfigurace Windsurf

Windsurf je nyní součástí Devin Desktop a jeho nastavení MCP se změnilo. Servery MCP se konfigurují v souboru `mcp_config.json` pro projekt, který může být (commitnutý do repozitáře) nebo určený pro vašeho uživatele. Umístění souboru a formát jsou popsány v [dokumentaci MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Podporuje transporty stdio, Streamable HTTP a SSE.

---

## Porovnání typů transportu

Informace o podporovaných transpor tech a verzích protokolu najdete v aktuální
dokumentaci hostitele. MCP definuje dva standardní transporty:

- **stdio** (standardní vstup/a výstup) propojuje hostitele s místním procesem, který spustí.
- **Streamable HTTP** umožňuje připojení k místnímu nebo vzdálenému serveru (koncový bod obvykle
  `/mcp`).

HTTP+SSE (zastaralý) (`/sse`) je zastaralý. Někteří hostitelé ho stále přijímají kvůli starším
serverům, nové servery by však měly používat Streamable HTTP.

---

## Běžné řešení problémů

### Server se nespustí

1. **Nejprve server ručně otestujte:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Zkontrolujte cestu k příkazu:**
   - Pokud možno používejte absolutní cesty
   - Ověřte, že je spustitelný soubor v PATH

3. **Ověřte závislosti:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Server se připojí, ale nástroje nefungují

1. **Zkontrolujte protokoly serveru** - Většina hostitelů nabízí možnosti protokolování
2. **Ověřte registraci nástrojů** - K testování použijte MCP Inspector
3. **Zkontrolujte oprávnění** - Některé nástroje potřebují přístup k souborům nebo/síti

### Proměnné prostředí se nepředávají

- Někteří hostitelé proměnné prostředí filtrují
- Použijte `env` explicitně pole konfigurace
- Do konfiguračních souborů neukládejte citlivá data (použijte správu tajných údajů)

---

## Doporučené bezpečnostní postupy

1. **Nikdy neukládejte klíče API** do konfiguračních souborů
2. **Pro citlivá data používejte proměnné prostředí** pro citlivá data
3. **Omezte oprávnění serveru** pouze na nezbytná oprávnění
4. **Před poskytnutím přístupu k systému** si prohlédněte kód serveru
5. **Používejte seznamy povolených položek** pro přístup k souborovému systému a síti

## Ověřte si, co jste se naučili

Proč byste měli server před přidáním k hostiteli zkontrolovat? Nástroje serveru mohou přistupovat k
souborům nebo sítím s využitím oprávnění udělených ve vašem počítači.

## Shrnutí

Hostitel MCP se připojuje ke každému serveru prostřednictvím klienta. Zvolte transport
podporovaný oběma stranami a před připojením zkontrolujte oprávnění serveru.

---

## Co dál

Vraťte se na [výukovou cestu](../README.md#your-learning-path). Související
materiály najdete v [MCP Inspectoru](../13-mcp-inspector/README.md),
[prvním serveru](../01-first-server/README.md)nebo v
[pokročilých tématech](../../05-AdvancedTopics/README.md).

---

## Další zdroje

- [Dokumentace MCP pro Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Používání serverů MCP ve VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Specifikace MCP – transporty](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Dokumentace MCP pro Cursor](https://cursor.com/docs/context/mcp)
- [Oficiální registr serverů MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->