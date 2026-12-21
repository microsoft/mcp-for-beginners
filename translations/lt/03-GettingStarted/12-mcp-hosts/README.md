# Populiarių MCP prieglobos programų klientų nustatymas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Pradedantiesiems; neprivaloma. **Planuojama trukmė:** 45–90 minučių, neįskaitant
sąrankos. **Būtina sąlyga:** [Jūsų pirmasis serveris](../01-first-server/README.md).

**Pasirenkamas kelias:** Nuo [jūsų pirmojo serverio](../01-first-server/README.md);
tada grįžkite į [mokymosi kelią](../README.md#your-learning-path).

> [!NOTE]
> Šiame vadove pateiktuose HTTP pavyzdžiuose naudojamas **Streamable HTTP** transportas, pasiekiamas adresu
> serverio `/mcp` galinį punktą (pavyzdžiui, `http://localhost:8080/mcp`). Senasis
> HTTP+SSE transportas (`/sse` galinis punktas) buvo nebenaudojamas nuo MCP specifikacijos
> `2025-03-26`; naudokite jį tik seniems serveriams, kurie dar nebuvo perkelti.
> Šie `localhost` pavyzdžiai skirti tik vietiniam naudojimui. Nuotoliniams serveriams reikia HTTPS ir
> tinkamo autentifikavimo bei autorizavimo.

Šiame vadove aptariama, kaip konfigūruoti ir naudoti MCP serverius su populiariomis DI prieglobos
programomis. Kiekviena priegloba konfigūruojama savaip. Patikrinkite jos
dokumentacijoje, ar palaikoma serverio protokolo versija ir funkcijos.

## Ko išmoksite

Atpažinti prieglobą ir jos MCP klientus, pasirinkti vietinį arba HTTP ryšį ir
prieš prisijungiant peržiūrėti serveriui reikalingas teises.

## Kas yra MCP priegloba?

MCP **priegloba** yra DI programa, kuri sukuria MCP klientą kiekvienam
serveriui, prie kurio prisijungia. Priegloba yra sąsaja, kuria naudojatės; klientai
keičiasi pranešimais su serveriais, teikiančiais įrankius ir duomenis.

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

## Būtinos sąlygos

- MCP serveris, prie kurio norite prisijungti (žr. [3.1 modulį – pirmasis serveris](../01-first-server/README.md))
- Jūsų sistemoje įdiegta prieglobos programa
- Pagrindinės žinios apie JSON konfigūracijos failus

---

## 1. Claude Desktop

**Claude Desktop** yra oficiali „Anthropic“ darbalaukio programa, kurioje savaime palaikomas MCP.

### Įdiekite Claude Desktop

1. Atsisiųskite Claude Desktop iš [claude.ai/atsisiuntimų puslapio](https://claude.ai/download)
2. Įdiekite programą ir prisijunkite prie savo „Anthropic“ paskyros

### Konfigūruokite Claude Desktop

Claude Desktop MCP serveriams apibrėžti naudoja JSON konfigūracijos failą.
Toliau pateikti keliai ir serverių pavadinimų pavyzdžiai yra tik vietaženkliai; pakeiskite juos
įdiegtų serverių komandomis. Prieš vykdydami kiekvieną komandą, ją peržiūrėkite.

**Konfigūracijos failo vieta:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Konfigūracijos pavyzdys:**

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

### Konfigūracijos parinktys

| Laukas | Aprašas | Pavyzdys |
|-------|-------------|---------|
| `command` | Vykdytina programa | `"python"`, `"node"`, `"npx"` |
| `args` | Komandinės eilutės argumentai | `["-m", "my_server"]` |
| `env` | Aplinkos kintamieji | `{"API_KEY": "xxx"}` |
| `cwd` | Darbinis katalogas | `"/path/to/server"` |

> **Nuotoliniai serveriai:** `claude_desktop_config.json` paleidžia vietinius (stdio)
> serverius. Norėdami prijungti Claude Desktop prie nuotolinio Streamable HTTP serverio, atidarykite
> **Settings → Connectors → Add custom connector** ir įveskite serverio
> `https://.../mcp` URL. Žr. [Prisijungimas prie nuotolinių MCP serverių](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Sąrankos tikrinimas

1. Išsaugokite konfigūracijos failą
2. Visiškai paleiskite Claude Desktop iš naujo (uždarykite ir vėl atidarykite programą)
3. Atidarykite naują pokalbį
4. Ieškokite 🔌 piktogramos, rodančios prijungtus serverius
5. Paprašykite Claude pasinaudoti vienu iš jūsų įrankių

### Claude Desktop trikčių šalinimas

**Serveris nerodomas:**
- Patikrinkite konfigūracijos failo sintaksę naudodami JSON tikrintuvą
- Įsitikinkite, kad komandos kelias teisingas
- Peržiūrėkite Claude Desktop žurnalus: Help → Show Logs

**Paleidžiant serveris užstringa:**
- Pirmiausia išbandykite serverį terminale rankiniu būdu
- Patikrinkite, ar teisingai nustatyti aplinkos kintamieji
- Įsitikinkite, kad įdiegtos visos priklausomybės

---

## 2. VS Code su GitHub Copilot

VS Code palaiko MCP per GitHub Copilot Chat plėtinius.

### VS Code būtinos sąlygos

1. Įdiegta VS Code 1.99 arba naujesnė versija
2. Įdiegtas GitHub Copilot plėtinys
3. Įdiegtas GitHub Copilot Chat plėtinys

### Konfigūruokite VS Code

Norėdami pradėti naują Copilot seansą, vadovaukitės [VS Code pamoka](../04-vscode/README.md)
ir naudokite savąją Copilot konfigūraciją. Toliau pateikti pavyzdžiai naudoja senesnį
redaktoriaus valdomą formatą, skirtą nebenaudojamai Local aplinkai; tinkami esami
įrašai gali būti perduoti Copilot. Žr. [konfigūracijos nuorodą](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
apie skirtingus formatus ir apribojimus.

**Pasenusi darbo srities konfigūracija** (`.vscode/mcp.json`):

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

Naudokite `"type": "http"` serveriams, naudojantiems Streamable HTTP transportą, o `"type": "sse"` tik serveriams, kurie vis dar naudoja senąjį HTTP+SSE transportą.

**Pasenusi naudotojo konfigūracija:** redaktoriaus valdomiems naudotojo įrašams naudojamas tas pats
`servers` formatas, pavyzdžiui:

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

Žr. [MCP serverių naudojimas VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) visas parinktis.

### MCP naudojimas VS Code

1. Atidarykite pokalbio seansą ir pasirinkite **Copilot** kaip seanso tikslą.
2. Pasirinkite **Configure Tools** pokalbio įvesties lauke, kad pamatytumėte MCP įrankius ir galėtumėte juos įjungti arba išjungti
3. Naudokite natūralią kalbą įrankiams iškviesti: „Apskaičiuok 25 * 48 naudodamas skaičiuotuvą“

### VS Code trikčių šalinimas

**MCP serveriai neįkeliami:**
- Patikrinkite klaidų žurnalus srityje Output → „MCP“
- Iš naujo įkelkite langą: Ctrl+Shift+P → „Developer: Reload Window“
- Patikrinkite, ar serveris veikia atskirai

---

## 3. Cursor

**Cursor** yra DI pritaikytas kodo redaktorius su integruotu MCP palaikymu.

### Įdiekite Cursor

1. Atsisiųskite Cursor iš [cursor.com](https://cursor.com)
2. Įdiekite programą ir prisijunkite

### Konfigūruokite Cursor

Cursor naudoja panašų į Claude Desktop konfigūracijos formatą.

**Konfigūracijos failo vieta:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Konfigūracijos pavyzdys:**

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

Įrašas `github` naudoja oficialų nuotolinį „GitHub“ MCP serverį ([github/github-mcp-server](https://github.com/github/github-mcp-server)); senesnis `@modelcontextprotocol/server-github` npm paketas yra archyvuotas ir nebepalaikomas. `${env:GITHUB_PAT}` iš aplinkos nuskaito asmeninį „GitHub“ prieigos raktą, todėl jis neišsaugomas faile.

### MCP naudojimas Cursor

1. Atidarykite Cursor DI pokalbį (Ctrl+L / Cmd+L)
2. MCP įrankiai automatiškai rodomi pasiūlymuose
3. Paprašykite DI atlikti užduotis naudojant prijungtus serverius

---

## 4. Cline

**Cline** yra atvirojo kodo programavimo agentas, veikiantis kaip VS Code plėtinys, „JetBrains“ papildinys ir komandų eilutės įrankis. Visuose juose MCP palaikomas vienodai. Toliau pateiktuose skyriuose naudojama CLI.

### Įdiekite Cline

```bash
npm install -g cline
```

### Konfigūruokite Cline

Pirmiausia prisijunkite arba sukonfigūruokite modelio teikėją:

```bash
cline auth
```

Interaktyviuoju vedliu pridėkite MCP serverių. Jei serveris naudoja stdio, visa dalis po `--` yra komanda ir jos argumentai; nuotoliniams serveriams nurodykite transportą ir URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Vedliui reikia interaktyvaus terminalo (TTY).

### Cline naudojimas

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Žr. `cline --help` ir [cline.bot](https://cline.bot) visas parinktis.

---

## 5. Windsurf

**Windsurf** yra dar vienas DI pagrįstas kodo redaktorius, palaikantis MCP.

### Konfigūruokite Windsurf

Windsurf dabar yra Devin Desktop dalis, o MCP sąranka pasikeitė. MCP serveriai konfigūruojami faile `mcp_config.json` ; tai gali būti projekto (saugykloje esantis) arba jūsų naudotojo failas. Failų vietos ir formatas aprašyti [MCP dokumentacijoje](https://docs.windsurf.com/windsurf/cascade/mcp). Palaikomi stdio, Streamable HTTP ir SSE transportai.

---

## Transporto tipų palyginimas

Patikrinkite dabartinėje prieglobos dokumentacijoje, kokie transportai ir protokolo
versijos palaikomi. MCP apibrėžia du standartinius transportus:

- **stdio** (standartinė įvestis/ir išvestis) sujungia prieglobą su jos paleidžiamu vietiniu procesu.
- **Streamable HTTP** gali prisijungti prie vietinio arba nuotolinio serverio (galinis punktas paprastai
  `/mcp`).

Senasis HTTP+SSE (`/sse`) nebenaudojamas. Kai kurios prieglobos jį vis dar priima seniems
serveriams, tačiau nauji serveriai turėtų naudoti Streamable HTTP.

---

## Dažniausių trikčių šalinimas

### Serveris nepasileidžia

1. **Pirmiausia išbandykite serverį rankiniu būdu:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Patikrinkite komandos kelią:**
   - Jei įmanoma, naudokite absoliučius kelius
   - Įsitikinkite, kad vykdomasis failas yra PATH kintamajame

3. **Patikrinkite priklausomybes:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Serveris prisijungia, bet įrankiai neveikia

1. **Patikrinkite serverio žurnalus** – Dauguma prieglobų turi žurnalų parinktis
2. **Patikrinkite įrankių registraciją** – Išbandykite naudodami MCP Inspector
3. **Patikrinkite teises** – Kai kuriems įrankiams reikia prieigos prie failų/ir tinklo

### Aplinkos kintamieji neperduodami

- Kai kurios prieglobos išfiltruoja aplinkos kintamuosius
- Aiškiai nurodykite `env` konfigūracijos lauką
- Konfigūracijos failuose nelaikykite slaptų duomenų (naudokite paslapčių valdymo priemones)

---

## Saugumo geriausios praktikos

1. **Niekada neįtraukite API raktų** į konfigūracijos failus
2. **Naudokite aplinkos kintamuosius** slaptiems duomenims
3. **Apribokite serverio teises** tik tuo, ko reikia
4. **Peržiūrėkite serverio kodą** prieš suteikdami prieigą prie savo sistemos
5. **Naudokite leidžiamųjų sąrašus** prieigai prie failų sistemos ir tinklo

## Pasitikrinkite, ką išmokote

Kodėl prieš pridedant serverį prie prieglobos reikia jį peržiūrėti? Serverio įrankiai gali pasiekti
failus ar tinklus naudodami jūsų kompiuteryje suteiktas teises.

## Santrauka

MCP priegloba prie kiekvieno serverio jungiasi per klientą. Pasirinkite abiejų pusių palaikomą transportą
ir prieš prisijungdami peržiūrėkite serveriui suteikiamas teises.

---

## Kas toliau

Grįžkite į [mokymosi kelią](../README.md#your-learning-path). Susijusią
medžiagą rasite [MCP Inspector](../13-mcp-inspector/README.md),
[pirmasis serveris](../01-first-server/README.md)arba
[išplėstinės temos](../../05-AdvancedTopics/README.md).

---

## Papildomi ištekliai

- [Claude Desktop MCP dokumentacija](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [MCP serverių naudojimas VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP specifikacija – transportai](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP dokumentacija](https://cursor.com/docs/context/mcp)
- [Oficialus MCP serverių registras](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->