# Configurarea clienților populari pentru gazde MCP

Această lecție se bazează pe [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător; opțional. **Durată estimată:** 45–90 de minute, fără a include
configurarea. **Cerință preliminară:** [Primul tău server](../01-first-server/README.md).

**Parcurs opțional:** De la [primul tău server](../01-first-server/README.md);
apoi revino la [parcursul de învățare](../README.md#your-learning-path).

> [!NOTE]
> Exemplele HTTP din acest ghid folosesc transportul **Streamable HTTP** , disponibil la
> al serverului `/mcp` punctul final (de exemplu `http://localhost:8080/mcp`). Transportul
> HTTP+SSE mai vechi (`/sse` punct final) a fost depreciat în specificația MCP
> `2025-03-26`; folosește-l doar pentru serverele vechi care nu au fost încă migrate.
> Exemplele `localhost` sunt doar locale. Serverele la distanță necesită HTTPS și
> autentificare și autorizare adecvate.

Acest ghid explică modul de configurare și utilizare a serverelor MCP cu aplicații-gazdă AI populare.
Fiecare gazdă are propria abordare de configurare. Consultă
documentația pentru a verifica dacă sunt acceptate revizia protocolului și funcționalitățile serverului.

## Ce vei învăța

Să identifici o gazdă și clienții săi MCP, să alegi o conexiune locală sau HTTP și
să verifici permisiunile de care are nevoie un server înainte de conectare.

## Ce este o gazdă MCP?

O **gazdă MCP** este o aplicație AI care creează un client MCP pentru fiecare
server la care se conectează. Gazda este interfața pe care o folosești; clienții
schimbă mesaje cu serverele, care furnizează instrumente și date.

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

## Cerințe preliminare

- Un server MCP la care să te conectezi (vezi [Modulul 3.1 - Primul server](../01-first-server/README.md))
- Aplicația-gazdă instalată pe sistemul tău
- Cunoștințe de bază despre fișierele de configurare JSON

---

## 1. Claude Desktop

**Claude Desktop** este aplicația desktop oficială Anthropic, care acceptă nativ MCP.

### Instalarea Claude Desktop

1. Descarcă Claude Desktop de la [claude.ai/download](https://claude.ai/download)
2. Instalează aplicația și conectează-te cu contul tău Anthropic

### Configurarea Claude Desktop

Claude Desktop folosește un fișier de configurare JSON pentru a defini serverele MCP.
Căile și numele serverelor din exemplele de mai jos sunt substituenți; înlocuiește-le cu
comenzile serverelor pe care le-ai instalat. Verifică fiecare comandă înainte de a o rula.

**Locația fișierului de configurare:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Exemplu de configurare:**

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

### Opțiuni de configurare

| Câmp | Descriere | Exemplu |
|-------|-------------|---------|
| `command` | Executabilul de rulat | `"python"`, `"node"`, `"npx"` |
| `args` | Argumentele liniei de comandă | `["-m", "my_server"]` |
| `env` | Variabilele de mediu | `{"API_KEY": "xxx"}` |
| `cwd` | Directorul de lucru | `"/path/to/server"` |

> **Servere la distanță:** `claude_desktop_config.json` lansează servere locale (stdio)
> . Pentru a conecta Claude Desktop la un server Streamable HTTP la distanță, deschide
> **Setări → Conectori → Adaugă un conector personalizat** și introdu
> `https://.../mcp` adresa URL a serverului. Consultă [Conectarea la servere MCP la distanță](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Testarea configurării

1. Salvează fișierul de configurare
2. Repornește complet Claude Desktop (închide aplicația și redeschide-o)
3. Deschide o conversație nouă
4. Caută pictograma 🔌 care indică serverele conectate
5. Încearcă să-i ceri lui Claude să folosească unul dintre instrumentele tale

### Depanarea Claude Desktop

**Serverul nu apare:**
- Verifică sintaxa fișierului de configurare cu un validator JSON
- Asigură-te că calea către comandă este corectă
- Verifică jurnalele Claude Desktop: Ajutor → Afișează jurnalele

**Serverul se blochează la pornire:**
- Testează mai întâi serverul manual în terminal
- Verifică dacă variabilele de mediu sunt setate corect
- Asigură-te că toate dependențele sunt instalate

---

## 2. VS Code cu GitHub Copilot

VS Code acceptă MCP prin extensiile GitHub Copilot Chat.

### Cerințe preliminare pentru VS Code

1. VS Code 1.99 sau o versiune ulterioară instalată
2. Extensia GitHub Copilot instalată
3. Extensia GitHub Copilot Chat instalată

### Configurarea VS Code

Pentru o sesiune Copilot nouă, urmează [lecția despre VS Code](../04-vscode/README.md)
și folosește configurația Copilot nativă. Exemplele de mai jos folosesc formatul
mai vechi, gestionat de editor, pentru Local harness, depreciat; intrările existente
eligibile pot fi redirecționate către Copilot. Consultă [referința de configurare](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pentru diferențele dintre formate și limitările acestora.

**Configurarea veche a spațiului de lucru** (`.vscode/mcp.json`):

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

Folosește `"type": "http"` pentru serverele care folosesc transportul Streamable HTTP și `"type": "sse"` doar pentru serverele care încă folosesc transportul HTTP+SSE vechi.

**Configurarea veche a utilizatorului:** Intrările utilizatorului gestionate de editor folosesc același
`servers` format, de exemplu:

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

Consultă [Utilizarea serverelor MCP în VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) pentru toate opțiunile.

### Utilizarea MCP în VS Code

1. Deschide o sesiune de chat și selectează **Copilot** ca destinație a sesiunii.
2. Selectează **Configurează instrumentele** în câmpul de introducere a mesajului pentru a vedea instrumentele MCP și a le activa sau dezactiva
3. Folosește limbajul natural pentru a invoca instrumente: „Calculează 25 * 48 cu ajutorul calculatorului”

### Depanarea VS Code

**Serverele MCP nu se încarcă:**
- Verifică panoul Output → „MCP” pentru jurnalele de erori
- Reîncarcă fereastra: Ctrl+Shift+P → „Developer: Reload Window”
- Verifică mai întâi dacă serverul rulează independent

---

## 3. Cursor

**Cursor** este un editor de cod bazat pe AI, cu suport MCP încorporat.

### Instalarea Cursor

1. Descarcă Cursor de la [cursor.com](https://cursor.com)
2. Instalează aplicația și conectează-te

### Configurarea Cursor

Cursor folosește un format de configurare similar cu cel din Claude Desktop.

**Locația fișierului de configurare:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Exemplu de configurare:**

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

Intrarea `github` folosește serverul MCP la distanță oficial al GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); vechiul `@modelcontextprotocol/server-github` pachet npm este arhivat și nu mai este întreținut. `${env:GITHUB_PAT}` citește un token de acces personal GitHub din mediul tău, astfel încât tokenul nu este stocat în fișier.

### Utilizarea MCP în Cursor

1. Deschide chatul AI din Cursor (Ctrl+L / Cmd+L)
2. Instrumentele MCP apar automat în sugestii
3. Cere-i AI-ului să efectueze sarcini folosind serverele conectate

---

## 4. Cline

**Cline** este un agent de programare open-source, disponibil ca extensie VS Code, plugin JetBrains și instrument în linia de comandă. Toate oferă același suport MCP. Secțiunile de mai jos folosesc interfața CLI.

### Instalarea Cline

```bash
npm install -g cline
```

### Configurarea Cline

Conectează-te sau configurează mai întâi un furnizor de modele:

```bash
cline auth
```

Adaugă servere MCP cu ajutorul expertului interactiv. Pentru un server stdio, tot ce urmează după `--` reprezintă comanda și argumentele acesteia; pentru serverele la distanță, specifică un transport și o adresă URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Expertul necesită un terminal interactiv (TTY).

### Utilizarea Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Consultă `cline --help` și [cline.bot](https://cline.bot) pentru toate opțiunile.

---

## 5. Windsurf

**Windsurf** este un alt editor de cod bazat pe AI, cu suport MCP.

### Configurarea Windsurf

Windsurf face acum parte din Devin Desktop, iar configurarea MCP s-a schimbat. Serverele MCP se configurează într-un fișier `mcp_config.json` pentru un proiect, fie (inclus în depozitul de cod) fie pentru utilizatorul tău. Locațiile și formatul fișierului sunt descrise în [documentația MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Sunt acceptate transporturile stdio, Streamable HTTP și SSE.

---

## Compararea tipurilor de transport

Consultă documentația actuală a gazdei pentru a verifica transporturile acceptate și
versiunile protocolului. MCP definește două transporturi standard:

- **stdio** (intrare/ieșire standard) conectează o gazdă la un proces local pe care aceasta îl pornește.
- **Streamable HTTP** se poate conecta la un server local sau la distanță (punctul final, de obicei
  `/mcp`).

HTTP+SSE vechi (`/sse`) este depreciat. Unele gazde îl acceptă încă pentru serverele
mai vechi, dar serverele noi ar trebui să folosească Streamable HTTP.

---

## Depanare frecventă

### Serverul nu pornește

1. **Testează mai întâi serverul manual:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Verifică calea către comandă:**
   - Folosește căi absolute, dacă este posibil
   - Asigură-te că executabilul se află în PATH

3. **Verifică dependențele:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Serverul se conectează, dar instrumentele nu funcționează

1. **Verifică jurnalele serverului** - Majoritatea gazdelor oferă opțiuni de jurnalizare
2. **Verifică înregistrarea instrumentelor** - Folosește MCP Inspector pentru testare
3. **Verifică permisiunile** - Unele instrumente au nevoie de acces la fișiere/și la rețea

### Variabilele de mediu nu sunt transmise

- Unele gazde filtrează variabilele de mediu
- Folosește câmpul `env` de configurare în mod explicit
- Evită datele sensibile în fișierele de configurare (folosește gestionarea secretelor)

---

## Cele mai bune practici de securitate

1. **Nu include niciodată chei API** în fișierele de configurare
2. **Folosește variabile de mediu** pentru date sensibile
3. **Limitează permisiunile serverului** la strictul necesar
4. **Verifică codul serverului** înainte de a-i acorda acces la sistemul tău
5. **Folosește liste de autorizare** pentru accesul la sistemul de fișiere și la rețea

## Verifică-ți cunoștințele

De ce ar trebui să verifici un server înainte de a-l adăuga la o gazdă? Instrumentele unui server pot accesa
fișiere sau rețele folosind permisiunile acordate pe computerul tău.

## Rezumat

O gazdă MCP se conectează la fiecare server printr-un client. Alege un transport
acceptat de ambele părți și verifică permisiunile serverului înainte de conectare.

---

## Ce urmează

Revino la [parcursul de învățare](../README.md#your-learning-path). Pentru materiale conexe,
consultă [MCP Inspector](../13-mcp-inspector/README.md),
[primul tău server](../01-first-server/README.md)sau
[subiectele avansate](../../05-AdvancedTopics/README.md).

---

## Resurse suplimentare

- [Documentația MCP pentru Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Utilizarea serverelor MCP în VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Specificația MCP - Transporturi](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Documentația MCP pentru Cursor](https://cursor.com/docs/context/mcp)
- [Registrul oficial al serverelor MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->