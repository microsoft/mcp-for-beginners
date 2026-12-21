# Nastavenie obľúbených klientskych aplikácií hostiteľa MCP

Táto lekcia vychádza zo špecifikácie [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník; voliteľné. **Odhadovaný čas:** 45–90 minút, bez
času na nastavenie. **Predpoklad:** [Váš prvý server](../01-first-server/README.md).

**Voliteľná cesta:** Od [vášho prvého servera](../01-first-server/README.md);
potom sa vráťte na [vzdelávaciu cestu](../README.md#your-learning-path).

> [!NOTE]
> Príklady HTTP v tejto príručke používajú prenos **Streamable HTTP** dostupný na adrese
> serverový `/mcp` koncový bod (napríklad `http://localhost:8080/mcp`). Starší prenos
> HTTP+SSE (`/sse` koncový bod) bol v špecifikácii MCP označený za zastaraný
> `2025-03-26`; používajte ho iba pre staršie servery, ktoré ešte neprešli na nový prenos.
> Tieto `localhost` príklady sú určené iba na lokálne použitie. Vzdialené servery potrebujú HTTPS a
> vhodné overovanie a autorizáciu.

Táto príručka opisuje konfiguráciu a používanie serverov MCP v obľúbených aplikáciách
hostiteľa s umelou inteligenciou. Každá aplikácia má vlastný spôsob konfigurácie. V jej
dokumentácii si overte podporu revízie protokolu a funkcií servera.

## Čo sa naučíte

Rozpoznať hostiteľa a jeho klientov MCP, vybrať lokálne alebo HTTP pripojenie a
pred pripojením skontrolovať oprávnenia, ktoré server potrebuje.

## Čo je hostiteľ MCP?

Hostiteľ MCP **je** aplikácia s umelou inteligenciou, ktorá vytvára klienta MCP pre každý
server, ku ktorému sa pripája. Hostiteľ je rozhranie, ktoré používate; klienti
si vymieňajú správy so servermi, ktoré poskytujú nástroje a údaje.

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

## Predpoklady

- Server MCP, ku ktorému sa chcete pripojiť (pozrite si [Modul 3.1 – Prvý server](../01-first-server/README.md))
- Aplikácia hostiteľa nainštalovaná vo vašom systéme
- Základná znalosť konfiguračných súborov JSON

---

## 1. Claude Desktop

**Claude Desktop** je oficiálna počítačová aplikácia spoločnosti Anthropic s natívnou podporou MCP.

### Inštalácia Claude Desktop

1. Stiahnite si Claude Desktop zo stránky [claude.ai/download](https://claude.ai/download)
2. Nainštalujte aplikáciu a prihláste sa pomocou účtu Anthropic

### Konfigurácia Claude Desktop

Claude Desktop používa konfiguračný súbor JSON na definovanie serverov MCP.
Cesty a názvy ukážkových serverov nižšie sú zástupné hodnoty; nahraďte ich
príkazmi serverov, ktoré ste nainštalovali. Pred spustením si každý príkaz skontrolujte.

**Umiestnenie konfiguračného súboru:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Príklad konfigurácie:**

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

### Možnosti konfigurácie

| Pole | Opis | Príklad |
|-------|-------------|---------|
| `command` | Spustiteľný súbor, ktorý sa má spustiť | `"python"`, `"node"`, `"npx"` |
| `args` | Argumenty príkazového riadka | `["-m", "my_server"]` |
| `env` | Premenné prostredia | `{"API_KEY": "xxx"}` |
| `cwd` | Pracovný adresár | `"/path/to/server"` |

> **Vzdialené servery:** `claude_desktop_config.json` spúšťa lokálne servery (stdio)
> Ak chcete pripojiť Claude Desktop k vzdialenému serveru Streamable HTTP, otvorte
> **Nastavenia → Konektory → Pridať vlastný konektor** a zadajte
> `https://.../mcp` adresu URL servera. Pozrite si [Pripojenie k vzdialeným serverom MCP](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Testovanie nastavenia

1. Uložte konfiguračný súbor
2. Úplne reštartujte Claude Desktop (ukončite aplikáciu a znova ju otvorte)
3. Otvorte novú konverzáciu
4. Vyhľadajte ikonu 🔌 označujúcu pripojené servery
5. Požiadajte Claude, aby použil niektorý z vašich nástrojov

### Riešenie problémov s Claude Desktop

**Server sa nezobrazuje:**
- Skontrolujte syntax konfiguračného súboru pomocou validátora JSON
- Overte správnosť cesty k príkazu
- Skontrolujte protokoly Claude Desktop: Pomocník → Zobraziť protokoly

**Server pri spustení zlyhá:**
- Najprv server otestujte manuálne v termináli
- Skontrolujte, či sú premenné prostredia nastavené správne
- Overte, či sú nainštalované všetky závislosti

---

## 2. VS Code s GitHub Copilot

VS Code podporuje MCP prostredníctvom rozšírení GitHub Copilot Chat.

### Predpoklady pre VS Code

1. Nainštalovaný VS Code 1.99 alebo novší
2. Nainštalované rozšírenie GitHub Copilot
3. Nainštalované rozšírenie GitHub Copilot Chat

### Konfigurácia VS Code

Ak chcete začať novú reláciu Copilot, postupujte podľa [lekcie VS Code](../04-vscode/README.md)
a použite natívnu konfiguráciu Copilot. V nižšie uvedených príkladoch sa používa starší
formát spravovaný editorom pre zastaraný Local harness; oprávnené existujúce
položky možno preposlať do Copilotu. Pozrite si [referenčnú príručku ku konfigurácii](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
s informáciami o rôznych formátoch a obmedzeniach.

**Staršia konfigurácia pracovného priestoru** (`.vscode/mcp.json`):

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

Použite `"type": "http"` pre servery, ktoré používajú prenos Streamable HTTP, a `"type": "sse"` iba pre servery, ktoré stále používajú starší prenos HTTP+SSE.

**Staršia konfigurácia používateľa:** položky používateľa spravované editorom používajú rovnaký
`servers` formát, napríklad:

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

Pozrite si [Používanie serverov MCP vo VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) so všetkými možnosťami.

### Používanie MCP vo VS Code

1. Otvorte reláciu chatu a vyberte **Copilot** ako cieľ relácie.
2. V poli na zadávanie správ vyberte **Konfigurovať nástroje** a zobrazte nástroje MCP a povoľte alebo zakážte ich
3. Použite prirodzený jazyk na vyvolanie nástrojov: „Vypočítaj 25 * 48 pomocou kalkulačky“

### Riešenie problémov s VS Code

**Servery MCP sa nenačítavajú:**
- V paneli Výstup → „MCP“ skontrolujte chybové protokoly
- Znova načítajte okno: Ctrl+Shift+P → „Developer: Reload Window“
- Najprv overte, či server funguje samostatne

---

## 3. Cursor

**Cursor** je editor kódu navrhnutý s dôrazom na umelú inteligenciu a so vstavanou podporou MCP.

### Inštalácia Cursor

1. Stiahnite si Cursor zo stránky [cursor.com](https://cursor.com)
2. Nainštalujte aplikáciu a prihláste sa

### Konfigurácia Cursor

Cursor používa podobný formát konfigurácie ako Claude Desktop.

**Umiestnenie konfiguračného súboru:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Príklad konfigurácie:**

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

Položka `github` používa oficiálny vzdialený server MCP od GitHubu ([github/github-mcp-server](https://github.com/github/github-mcp-server)); starší `@modelcontextprotocol/server-github` balík npm je archivovaný a ďalej sa neudržiava. `${env:GITHUB_PAT}` načíta osobný prístupový token GitHubu z vášho prostredia, takže token sa neukladá do súboru.

### Používanie MCP v aplikácii Cursor

1. Otvorte chat s umelou inteligenciou v aplikácii Cursor (Ctrl+L / Cmd+L)
2. Nástroje MCP sa automaticky zobrazia v návrhoch
3. Požiadajte umelú inteligenciu o vykonanie úloh pomocou pripojených serverov

---

## 4. Cline

**Cline** je agent na programovanie s otvoreným zdrojovým kódom, ktorý funguje ako rozšírenie VS Code, doplnok JetBrains aj nástroj príkazového riadka. Všetky podporujú MCP rovnako. Nižšie uvedené časti používajú rozhranie CLI.

### Inštalácia Cline

```bash
npm install -g cline
```

### Konfigurácia Cline

Najprv sa prihláste alebo nakonfigurujte poskytovateľa modelu:

```bash
cline auth
```

Pridajte servery MCP pomocou interaktívneho sprievodcu. V prípade servera stdio je všetko za `--` príkazom a jeho argumentmi; vzdialené servery vyžadujú typ prenosu a adresu URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Sprievodca vyžaduje interaktívny terminál (TTY).

### Používanie Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Pozrite si `cline --help` a [cline.bot](https://cline.bot) so všetkými možnosťami.

---

## 5. Windsurf

**Windsurf** je ďalší editor kódu poháňaný umelou inteligenciou s podporou MCP.

### Konfigurácia Windsurf

Windsurf je teraz súčasťou Devin Desktop a jeho nastavenie MCP sa zmenilo. Servery MCP sa konfigurujú v súbore `mcp_config.json` pre projekt (uloženom v repozitári) alebo pre používateľa. Umiestnenie a formát súboru sú opísané v [dokumentácii MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Podporuje prenosy stdio, Streamable HTTP a SSE.

---

## Porovnanie typov prenosu

V aktuálnej dokumentácii hostiteľa si overte podporované prenosy a verzie
protokolu. MCP definuje dva štandardné prenosy:

- **stdio** (štandardný vstup/a výstup) spája hostiteľa s lokálnym procesom, ktorý spustí.
- **Streamable HTTP** sa môže pripojiť k lokálnemu alebo vzdialenému serveru (koncový bod zvyčajne
  `/mcp`).

Starší prenos HTTP+SSE (`/sse`) je zastaraný. Niektorí hostitelia ho stále podporujú pre staršie
servery, ale nové servery by mali používať Streamable HTTP.

---

## Bežné riešenia problémov

### Server sa nespustí

1. **Najprv server otestujte manuálne:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Skontrolujte cestu k príkazu:**
   - Ak je to možné, používajte absolútne cesty
   - Overte, či sa spustiteľný súbor nachádza v PATH

3. **Skontrolujte závislosti:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Server sa pripojí, ale nástroje nefungujú

1. **Skontrolujte protokoly servera** – Väčšina hostiteľov ponúka možnosti zapisovania protokolov
2. **Overte registráciu nástrojov** – Otestujte ich pomocou MCP Inspector
3. **Skontrolujte oprávnenia** – Niektoré nástroje potrebujú prístup k súborom/a sieti

### Premenné prostredia sa neodovzdávajú

- Niektorí hostitelia upravujú premenné prostredia
- Použite pole `env` konfigurácie výslovne
- Do konfiguračných súborov neukladajte citlivé údaje (používajte správu tajomstiev)

---

## Osvedčené bezpečnostné postupy

1. **Nikdy nevkladajte kľúče API** do konfiguračných súborov
2. **Na citlivé údaje používajte** premenné prostredia
3. **Obmedzte oprávnenia servera** iba na nevyhnutný rozsah
4. **Skontrolujte kód servera** pred udelením prístupu k vášmu systému
5. **Používajte zoznamy povolených položiek** pre prístup k súborovému systému a sieti

## Overte si porozumenie

Prečo treba server pred pridaním k hostiteľovi skontrolovať? Nástroje servera môžu pristupovať k
súborom alebo sieťam pomocou oprávnení udelených vo vašom počítači.

## Zhrnutie

Hostiteľ MCP sa pripája ku každému serveru prostredníctvom klienta. Vyberte prenos,
ktorý podporujú obe strany, a pred pripojením skontrolujte oprávnenia servera.

---

## Čo ďalej

Vráťte sa na [vzdelávaciu cestu](../README.md#your-learning-path). Súvisiace
materiály nájdete v témach [MCP Inspector](../13-mcp-inspector/README.md),
[váš prvý server](../01-first-server/README.md), prípadne si pozrite
[pokročilé témy](../../05-AdvancedTopics/README.md).

---

## Ďalšie zdroje

- [Dokumentácia MCP pre Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Používanie serverov MCP vo VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Špecifikácia MCP – prenosy](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Dokumentácia MCP pre Cursor](https://cursor.com/docs/context/mcp)
- [Register oficiálnych serverov MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->