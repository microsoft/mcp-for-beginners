# Nastavitev priljubljenih odjemalcev gostitelja MCP

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Začetna; neobvezno. **Ocenjeni čas:** 45–90 minut, brez
nastavitve. **Predpogoj:** [Vaš prvi strežnik](../01-first-server/README.md).

**Neobvezna pot:** Od [vašega prvega strežnika](../01-first-server/README.md);
nato pa se vrnite na [učna pot](../README.md#your-learning-path).

> [!NOTE]
> Primeri HTTP v tem vodniku uporabljajo **Streamable HTTP** transport, ki je na voljo na
> končni točki strežnika `/mcp` končna točka (na primer `http://localhost:8080/mcp`). Starejša
> transport HTTP+SSE (`/sse` končna točka) je bila v specifikaciji MCP opuščena
> `2025-03-26`; uporabljajte jo samo za stare strežnike, ki še niso bili preseljeni.
> Ti `localhost` primeri so namenjeni samo lokalni uporabi. Oddaljeni strežniki potrebujejo HTTPS ter
> ustrezno preverjanje pristnosti in avtorizacijo.

Ta vodnik pojasnjuje, kako konfigurirati strežnike MCP in jih uporabljati s priljubljenimi gostiteljskimi
aplikacijami umetne inteligence. Vsak gostitelj ima svoj način konfiguracije. V njegovi
dokumentaciji preverite podporo za različico protokola in funkcije strežnika.

## Kaj se boste naučili

Prepoznati gostitelja in njegove odjemalce MCP, izbrati lokalno ali HTTP-povezavo ter
pred povezavo pregledati dovoljenja, ki jih strežnik potrebuje.

## Kaj je gostitelj MCP?

Aplikacija **gostitelja MCP** je aplikacija umetne inteligence, ki ustvari odjemalca MCP za vsak
strežnik, s katerim se poveže. Gostitelj je vmesnik, ki ga uporabljate; odjemalci
si izmenjujejo sporočila s strežniki, ki zagotavljajo orodja in podatke.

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

## Predpogoji

- Strežnik MCP, s katerim se želite povezati (glejte [Modul 3.1 – Prvi strežnik](../01-first-server/README.md))
- Gostiteljska aplikacija, nameščena v vašem sistemu
- Osnovno poznavanje konfiguracijskih datotek JSON

---

## 1. Claude Desktop

**Claude Desktop** je uradna namizna aplikacija Anthropic z izvorno podporo za MCP.

### Namestitev aplikacije Claude Desktop

1. Prenesite Claude Desktop s strani [claude.ai/download](https://claude.ai/download)
2. Namestite aplikacijo in se prijavite z računom Anthropic

### Konfiguracija aplikacije Claude Desktop

Claude Desktop uporablja konfiguracijsko datoteko JSON za določanje strežnikov MCP.
Spodaj navedene poti in primeri imen strežnikov so nadomestni; zamenjajte jih z
ukazi za strežnike, ki ste jih namestili. Pred zagonom preglejte vsak ukaz.

**Mesto konfiguracijske datoteke:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Primer konfiguracije:**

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

### Možnosti konfiguracije

| Polje | Opis | Primer |
|-------|-------------|---------|
| `command` | Izvedljiva datoteka za zagon | `"python"`, `"node"`, `"npx"` |
| `args` | Argumenti ukazne vrstice | `["-m", "my_server"]` |
| `env` | Spremenljivke okolja | `{"API_KEY": "xxx"}` |
| `cwd` | Delovni imenik | `"/path/to/server"` |

> **Oddaljeni strežniki:** `claude_desktop_config.json` zažene lokalne strežnike (stdio)
> . Če želite povezati Claude Desktop z oddaljenim strežnikom Streamable HTTP, odprite
> **Nastavitve → Povezovalniki → Dodaj povezovalnik po meri** in vnesite
> `https://.../mcp` URL strežnika. Glejte [Povezovanje z oddaljenimi strežniki MCP](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Preizkušanje nastavitve

1. Shranite konfiguracijsko datoteko
2. Popolnoma znova zaženite Claude Desktop (zaprite aplikacijo in jo znova odprite)
3. Odprite nov pogovor
4. Poiščite ikono 🔌, ki označuje povezane strežnike
5. Prosite Claude, naj uporabi eno od vaših orodij

### Odpravljanje težav z aplikacijo Claude Desktop

**Strežnik ni prikazan:**
- S sintaktičnim preverjevalnikom za JSON preverite pravilnost konfiguracijske datoteke
- Preverite, ali je pot do ukaza pravilna
- Preverite dnevnike Claude Desktop: Pomoč → Pokaži dnevnike

**Strežnik se ob zagonu sesuje:**
- Najprej ročno preizkusite strežnik v terminalu
- Preverite, ali so spremenljivke okolja pravilno nastavljene
- Preverite, ali so nameščene vse odvisnosti

---

## 2. VS Code z GitHub Copilot

VS Code podpira MCP prek razširitev za GitHub Copilot Chat.

### Predpogoji za VS Code

1. Nameščen VS Code 1.99 ali novejši
2. Nameščena razširitev GitHub Copilot
3. Nameščena razširitev GitHub Copilot Chat

### Konfiguracija VS Code

Za novo sejo Copilota sledite navodilom v lekciji [za VS Code](../04-vscode/README.md)
in uporabite izvorno konfiguracijo Copilota. Spodnji primeri uporabljajo starejšo
obliko, ki jo upravlja urejevalnik, za opuščeni Local harness; obstoječe ustrezne
vnose je mogoče posredovati Copilotu. Glejte [referenco konfiguracije](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za različne oblike in omejitve.

**Starejša konfiguracija delovnega prostora** (`.vscode/mcp.json`):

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

Uporabite `"type": "http"` za strežnike, ki uporabljajo transport Streamable HTTP, in `"type": "sse"` samo za strežnike, ki še vedno uporabljajo starejši transport HTTP+SSE.

**Starejša uporabniška konfiguracija:** uporabniški vnosi, ki jih upravlja urejevalnik, uporabljajo enako
`servers` obliko, na primer:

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

Glejte [Uporaba strežnikov MCP v VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) za vse možnosti.

### Uporaba MCP v VS Code

1. Odprite sejo klepeta in kot cilj seje izberite **Copilot** kot cilj seje.
2. Izberite **Konfiguriraj orodja** v vnosnem polju klepeta, da si ogledate orodja MCP ter jih omogočite ali onemogočite
3. Z naravnim jezikom pokličite orodja: »Izračunaj 25 * 48 s kalkulatorjem«

### Odpravljanje težav z VS Code

**Strežniki MCP se ne naložijo:**
- V podoknu Izhod → »MCP« poiščite dnevnike napak
- Znova naložite okno: Ctrl+Shift+P → »Developer: Reload Window«
- Najprej preverite, ali se strežnik zažene samostojno

---

## 3. Cursor

**Cursor** je urejevalnik kode, zasnovan z umetno inteligenco, z vgrajeno podporo za MCP.

### Namestitev aplikacije Cursor

1. Prenesite Cursor s strani [cursor.com](https://cursor.com)
2. Namestite aplikacijo in se prijavite

### Konfiguracija aplikacije Cursor

Cursor uporablja konfiguracijsko obliko, podobno tisti v Claude Desktop.

**Mesto konfiguracijske datoteke:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Primer konfiguracije:**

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

Vnos `github` uporablja uradni oddaljeni strežnik MCP GitHuba ([github/github-mcp-server](https://github.com/github/github-mcp-server)); starejši paket `@modelcontextprotocol/server-github` npm je arhiviran in se ne vzdržuje več. `${env:GITHUB_PAT}` iz okolja prebere osebni žeton za dostop do GitHuba, zato žeton ni shranjen v datoteki.

### Uporaba MCP v Cursorju

1. Odprite klepet z umetno inteligenco v Cursorju (Ctrl+L / Cmd+L)
2. Orodja MCP se samodejno prikažejo med predlogi
3. Prosite umetno inteligenco, naj opravi opravila z uporabo povezanih strežnikov

---

## 4. Cline

**Cline** je odprtokodni kodirni agent, ki deluje kot razširitev za VS Code, vtičnik za JetBrains in orodje ukazne vrstice. Vsi omogočajo enako podporo za MCP. Spodnji razdelki uporabljajo vmesnik CLI.

### Namestitev aplikacije Cline

```bash
npm install -g cline
```

### Konfiguracija aplikacije Cline

Najprej se prijavite ali konfigurirajte ponudnika modela:

```bash
cline auth
```

Strežnike MCP dodajte z interaktivnim čarovnikom. Pri strežniku stdio je vse, kar sledi `--` ukaz in njegovi argumenti; oddaljeni strežniki zahtevajo vrsto transporta in URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Čarovnik zahteva interaktivni terminal (TTY).

### Uporaba aplikacije Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Glejte `cline --help` in [cline.bot](https://cline.bot) za vse možnosti.

---

## 5. Windsurf

**Windsurf** je še en urejevalnik kode z umetno inteligenco in podporo za MCP.

### Konfiguracija aplikacije Windsurf

Windsurf je zdaj del aplikacije Devin Desktop, njegova nastavitev MCP pa se je spremenila. Strežniki MCP se konfigurirajo v datoteki `mcp_config.json` za projekt, ki je lahko (vključena v repozitorij,) ali pa v uporabniški datoteki. Lokacije datotek in oblika so opisane v [dokumentaciji za MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Podpira transporte stdio, Streamable HTTP in SSE.

---

## Primerjava vrst transporta

V aktualni dokumentaciji gostitelja preverite podprte transporte in različice
protokola. MCP določa dva standardna transporta:

- **stdio** (standardni vhod/standardni izhod) poveže gostitelja z lokalnim procesom, ki ga zažene.
- **Streamable HTTP** omogoča povezavo z lokalnim ali oddaljenim strežnikom (končna točka je običajno
  `/mcp`).

Stari HTTP+SSE (`/sse`) je opuščen. Nekateri gostitelji ga še vedno sprejemajo za starejše
strežnike, novi strežniki pa naj uporabljajo Streamable HTTP.

---

## Pogoste težave

### Strežnik se ne zažene

1. **Najprej strežnik ročno preizkusite:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Preverite pot do ukaza:**
   - Če je mogoče, uporabite absolutne poti
   - Preverite, ali je izvedljiva datoteka v spremenljivki PATH

3. **Preverite odvisnosti:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Strežnik se poveže, vendar orodja ne delujejo

1. **Preverite dnevnike strežnika** - Večina gostiteljev ima možnosti beleženja
2. **Preverite registracijo orodij** - Za preizkus uporabite MCP Inspector
3. **Preverite dovoljenja** - Nekatera orodja potrebujejo dostop do datotek ali/omrežja

### Spremenljivke okolja niso posredovane

- Nekateri gostitelji omejujejo spremenljivke okolja
- Uporabite `env` izrecno konfiguracijsko polje
- V konfiguracijske datoteke ne vključujte občutljivih podatkov (uporabite upravljanje skrivnosti)

---

## Varnostni napotki

1. **Nikoli ne vključujte ključev API** v konfiguracijske datoteke
2. **Za občutljive podatke uporabite spremenljivke okolja** za občutljive podatke
3. **Omejite dovoljenja strežnika** na najmanjši potreben obseg
4. **Preglejte kodo strežnika** preden mu omogočite dostop do svojega sistema
5. **Uporabljajte sezname dovoljenih** za dostop do datotečnega sistema in omrežja

## Preverite svoje razumevanje

Zakaj je treba strežnik pregledati, preden ga dodate v gostitelja? Orodja strežnika lahko dostopajo do
datotek ali omrežij z dovoljenji, ki so jim dodeljena v vašem računalniku.

## Povzetek

Gostitelj MCP se prek odjemalca poveže z vsakim strežnikom. Izberite transport, ki ga
podpirata obe strani, in pred povezavo preglejte dovoljenja strežnika.

---

## Kaj sledi

Vrnite se na [učno pot](../README.md#your-learning-path). Povezano gradivo najdete v virih:
oglejte si [MCP Inspector](../13-mcp-inspector/README.md),
[vaš prvi strežnik](../01-first-server/README.md)ali
[napredne teme](../../05-AdvancedTopics/README.md).

---

## Dodatni viri

- [Dokumentacija MCP za Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Uporaba strežnikov MCP v VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Specifikacija MCP – transporti](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Dokumentacija MCP za Cursor](https://cursor.com/docs/context/mcp)
- [Uradni register strežnikov MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->