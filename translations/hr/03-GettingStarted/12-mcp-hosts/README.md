# Postavljanje popularnih MCP klijentskih aplikacija

Ova je lekcija usklađena sa specifikacijom [MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Početna; neobavezno. **Procijenjeno vrijeme:** 45–90 minuta, ne uključujući
postavljanje. **Preduvjet:** [Vaš prvi poslužitelj](../01-first-server/README.md).

**Neobavezna putanja:** Od [vašeg prvog poslužitelja](../01-first-server/README.md);
zatim se vratite na [put učenja](../README.md#your-learning-path).

> [!NOTE]
> Primjeri za HTTP u ovom vodiču upotrebljavaju prijenos **Streamable HTTP** koji se poslužuje na
> krajnjoj točki poslužitelja `/mcp` krajnja točka (primjerice `http://localhost:8080/mcp`). Zastarjeli prijenos
> HTTP+SSE (`/sse` krajnja točka) zastarjela je u specifikaciji MCP-a
> `2025-03-26`; upotrebljavajte ga samo za naslijeđene poslužitelje koji još nisu migrirani.
> Primjeri su `localhost` namijenjeni samo lokalnoj upotrebi. Udaljeni poslužitelji zahtijevaju HTTPS i
> odgovarajuću autentifikaciju i autorizaciju.

Ovaj vodič objašnjava kako konfigurirati MCP poslužitelje i upotrebljavati ih s popularnim AI
aplikacijama domaćinima. Svaka aplikacija domaćin ima vlastiti pristup konfiguraciji. U njezinoj
dokumentaciji provjerite podršku za reviziju protokola i značajke poslužitelja.

## Što ćete naučiti

Prepoznati aplikaciju domaćina i njezine MCP klijente, odabrati lokalnu ili HTTP vezu te
pregledati potrebne dozvole poslužitelja prije povezivanja.

## Što je MCP host?

MCP **host** AI je aplikacija koja stvara MCP klijenta za svaki
poslužitelj s kojim se povezuje. Host je sučelje koje upotrebljavate; klijenti
razmjenjuju poruke s poslužiteljima koji pružaju alate i podatke.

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

## Preduvjeti

- MCP poslužitelj za povezivanje (pogledajte [Modul 3.1 – Prvi poslužitelj](../01-first-server/README.md))
- Aplikacija domaćin instalirana na vašem sustavu
- Osnovno poznavanje konfiguracijskih datoteka JSON

---

## 1. Claude Desktop

**Claude Desktop** službena je Anthropicova stolna aplikacija s izvornom podrškom za MCP.

### Instalacija aplikacije Claude Desktop

1. Preuzmite Claude Desktop sa stranice [claude.ai/preuzimanje](https://claude.ai/download)
2. Instalirajte aplikaciju i prijavite se svojim Anthropic računom

### Konfiguracija aplikacije Claude Desktop

Claude Desktop upotrebljava konfiguracijsku datoteku JSON za definiranje MCP poslužitelja.
Putanje i nazivi oglednih poslužitelja u nastavku služe kao rezervirana mjesta; zamijenite ih
naredbama za poslužitelje koje ste instalirali. Pregledajte svaku naredbu prije pokretanja.

**Lokacija konfiguracijske datoteke:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Primjer konfiguracije:**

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

### Mogućnosti konfiguracije

| Polje | Opis | Primjer |
|-------|-------------|---------|
| `command` | Izvršna datoteka koju treba pokrenuti | `"python"`, `"node"`, `"npx"` |
| `args` | Argumenti naredbenog retka | `["-m", "my_server"]` |
| `env` | Varijable okruženja | `{"API_KEY": "xxx"}` |
| `cwd` | Radni direktorij | `"/path/to/server"` |

> **Udaljeni poslužitelji:** `claude_desktop_config.json` pokreće lokalne poslužitelje (stdio)
> . Da biste povezali Claude Desktop s udaljenim poslužiteljem Streamable HTTP, otvorite
> **Postavke → Poveznici → Dodaj prilagođenu poveznicu** i unesite
> `https://.../mcp` URL poslužitelja. Pogledajte [Povezivanje s udaljenim MCP poslužiteljima](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Testiranje postavljanja

1. Spremite konfiguracijsku datoteku
2. Potpuno ponovno pokrenite Claude Desktop (zatvorite aplikaciju i ponovno je otvorite)
3. Otvorite novi razgovor
4. Potražite ikonu 🔌 koja označava povezane poslužitelje
5. Zamolite Claude da upotrijebi neki od vaših alata

### Rješavanje problema s aplikacijom Claude Desktop

**Poslužitelj se ne prikazuje:**
- Provjerite sintaksu konfiguracijske datoteke pomoću validatora JSON
- Provjerite je li putanja naredbe točna
- Provjerite zapisnike aplikacije Claude Desktop: Pomoć → Prikaži zapisnike

**Poslužitelj se ruši pri pokretanju:**
- Najprije ručno testirajte poslužitelj u terminalu
- Provjerite jesu li varijable okruženja ispravno postavljene
- Provjerite jesu li instalirane sve ovisnosti

---

## 2. VS Code s GitHub Copilotom

VS Code podržava MCP putem proširenja GitHub Copilot Chata.

### Preduvjeti za VS Code

1. Instaliran VS Code 1.99 ili noviji
2. Instalirano proširenje GitHub Copilot
3. Instalirano proširenje GitHub Copilot Chat

### Konfiguracija aplikacije VS Code

Za novu sesiju Copilota slijedite lekciju za [VS Code](../04-vscode/README.md)
i upotrijebite izvornu konfiguraciju Copilota. Primjeri u nastavku koriste stariji
format kojim upravlja uređivač za zastarjeli Local harness; prihvatljivi postojeći
unosi mogu se proslijediti Copilotu. Pogledajte [referencu konfiguracije](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za informacije o različitim formatima i ograničenjima.

**Naslijeđena konfiguracija radnog prostora** (`.vscode/mcp.json`):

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

Upotrijebite `"type": "http"` za poslužitelje koji koriste prijenos Streamable HTTP, a `"type": "sse"` samo za poslužitelje koji još koriste naslijeđeni prijenos HTTP+SSE.

**Naslijeđena korisnička konfiguracija:** korisnički unosi kojima upravlja uređivač koriste isti
`servers` format, primjerice:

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

Pogledajte [Upotreba MCP poslužitelja u aplikaciji VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) za sve mogućnosti.

### Upotreba MCP-a u aplikaciji VS Code

1. Otvorite sesiju čavrljanja i odaberite **Copilot** kao cilj sesije.
2. Odaberite **Konfiguriraj alate** u polju za unos poruke da biste vidjeli MCP alate te ih omogućili ili onemogućili
3. Upotrijebite prirodni jezik za pozivanje alata: „Izračunaj 25 * 48 pomoću kalkulatora”

### Rješavanje problema s aplikacijom VS Code

**MCP poslužitelji se ne učitavaju:**
- U oknu Izlaz → „MCP” potražite zapisnike pogrešaka
- Ponovno učitajte prozor: Ctrl+Shift+P → „Developer: Reload Window”
- Najprije provjerite radi li poslužitelj samostalno

---

## 3. Cursor

**Cursor** uređivač je koda s pristupom AI-ju u prvom planu i ugrađenom podrškom za MCP.

### Instalacija aplikacije Cursor

1. Preuzmite Cursor sa stranice [cursor.com](https://cursor.com)
2. Instalirajte aplikaciju i prijavite se

### Konfiguracija aplikacije Cursor

Cursor koristi format konfiguracije sličan onome u aplikaciji Claude Desktop.

**Lokacija konfiguracijske datoteke:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Primjer konfiguracije:**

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

Unos `github` koristi službeni GitHubov udaljeni MCP poslužitelj ([github/github-mcp-server](https://github.com/github/github-mcp-server)); stariji `@modelcontextprotocol/server-github` npm paket je arhiviran i više se ne održava. `${env:GITHUB_PAT}` čita GitHubov osobni pristupni token iz vašeg okruženja, pa se token ne pohranjuje u datoteci.

### Upotreba MCP-a u aplikaciji Cursor

1. Otvorite Cursorov AI razgovor (Ctrl+L / Cmd+L)
2. MCP alati automatski se pojavljuju među prijedlozima
3. Zamolite AI da izvrši zadatke pomoću povezanih poslužitelja

---

## 4. Cline

**Cline** agent je za programiranje otvorenog koda koji se izvodi kao proširenje za VS Code, dodatak za JetBrains i alat naredbenog retka. Svi oni dijele istu podršku za MCP. U odjeljcima u nastavku koristi se sučelje naredbenog retka.

### Instalacija aplikacije Cline

```bash
npm install -g cline
```

### Konfiguracija aplikacije Cline

Najprije se prijavite ili konfigurirajte davatelja modela:

```bash
cline auth
```

Dodajte MCP poslužitelje pomoću interaktivnog čarobnjaka. Za poslužitelj stdio sve nakon `--` predstavlja naredbu i njezine argumente; udaljenim poslužiteljima zadaju se prijenos i URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Za čarobnjak je potreban interaktivni terminal (TTY).

### Upotreba aplikacije Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Pogledajte `cline --help` i [cline.bot](https://cline.bot) za sve mogućnosti.

---

## 5. Windsurf

**Windsurf** još je jedan uređivač koda pokretan umjetnom inteligencijom s podrškom za MCP.

### Konfiguracija aplikacije Windsurf

Windsurf je sada dio aplikacije Devin Desktop, a postavljanje MCP-a se promijenilo. MCP poslužitelji konfiguriraju se u datoteci `mcp_config.json` za projekt, koja može biti (uključena u repozitorij) ili se može odnositi na vašeg korisnika. Lokacije i format datoteke opisani su u [dokumentaciji za MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Podržani su prijenosi stdio, Streamable HTTP i SSE.

---

## Usporedba vrsta prijenosa

U aktualnoj dokumentaciji aplikacije domaćina provjerite podržane prijenose i verzije
protokola. MCP definira dva standardna prijenosa:

- **stdio** (standardni ulaz/i izlaz) povezuje host s lokalnim procesom koji pokreće.
- **Streamable HTTP** može se povezati s lokalnim ili udaljenim poslužiteljem (krajnja točka obično
  `/mcp`).

Naslijeđeni HTTP+SSE (`/sse`) zastario je. Neki ga hostovi još prihvaćaju za starije
poslužitelje, no novi bi poslužitelji trebali koristiti Streamable HTTP.

---

## Uobičajeno rješavanje problema

### Poslužitelj se ne pokreće

1. **Najprije ručno testirajte poslužitelj:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Provjerite putanju naredbe:**
   - Kad god je moguće, koristite apsolutne putanje
   - Provjerite nalazi li se izvršna datoteka u varijabli PATH

3. **Provjerite ovisnosti:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Poslužitelj se povezuje, ali alati ne rade

1. **Provjerite zapisnike poslužitelja** - Većina hostova ima mogućnosti bilježenja
2. **Provjerite registraciju alata** - Testirajte pomoću alata MCP Inspector
3. **Provjerite dozvole** - Nekim su alatima potrebni pristup datotekama ili/pristup mreži

### Varijable okruženja se ne prosljeđuju

- Neki hostovi pročišćavaju varijable okruženja
- Izričito upotrijebite polje `env` konfiguracije
- Izbjegavajte povjerljive podatke u konfiguracijskim datotekama (koristite upravljanje tajnama)

---

## Najbolji sigurnosni postupci

1. **Nikad ne pohranjujte API ključeve** u konfiguracijskim datotekama
2. **Za povjerljive podatke koristite varijable okruženja** za povjerljive podatke
3. **Ograničite dozvole poslužitelja** samo na ono što je potrebno
4. **Pregledajte kod poslužitelja** prije nego što mu odobrite pristup svom sustavu
5. **Koristite popise dopuštenih stavki** za pristup datotečnom sustavu i mreži

## Provjerite svoje razumijevanje

Zašto pregledati poslužitelj prije dodavanja u host? Alati poslužitelja mogu pristupati
datotekama ili mrežama pomoću dozvola dodijeljenih na vašem računalu.

## Sažetak

MCP host povezuje se sa svakim poslužiteljem putem klijenta. Odaberite prijenos
koji podržavaju obje strane i pregledajte dozvole poslužitelja prije povezivanja.

---

## Što slijedi

Vratite se na [put učenja](../README.md#your-learning-path). Povezane
materijale potražite u odjeljcima [MCP Inspector](../13-mcp-inspector/README.md),
[vaš prvi poslužitelj](../01-first-server/README.md)ili
[napredne teme](../../05-AdvancedTopics/README.md).

---

## Dodatni resursi

- [Dokumentacija za MCP u aplikaciji Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Upotreba MCP poslužitelja u aplikaciji VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Specifikacija MCP-a – prijenosi](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Dokumentacija za MCP u aplikaciji Cursor](https://cursor.com/docs/context/mcp)
- [Službeni registar MCP poslužitelja](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->