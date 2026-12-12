# Server MCP cu transport stdio

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător. **Durată estimată:** 45–90 de minute, fără timpul de configurare.
**Condiție prealabilă:** [Primul tău server](../01-first-server/README.md).

**Parcurs:** [Anterior: VS Code](../04-vscode/README.md) |
[Următorul: Streamable HTTP](../06-http-streaming/README.md).

Folosește **stdio** atunci când un client lansează un proces de server local. Folosește
**Streamable HTTP** pentru un server găzduit separat, cu autentificare
și controale de securitate HTTP. Niciunul dintre transporturi nu este universal mai sigur
sau mai rapid; alege-l în funcție de limitele mediului tău de implementare.

Transportul stdio transmite mesaje MCP prin intrarea și ieșirea standard ale procesului copil.
Transportul HTTP+SSE moștenit este învechit; acest lucru nu
înseamnă că răspunsurile SSE din Streamable HTTP actual sunt învechite.

## Prezentare generală

Această lecție explică modul de creare și utilizare a serverelor MCP folosind transportul stdio.

## Obiective de învățare

La sfârșitul acestei lecții, vei putea să:

- Construiești un server MCP folosind transportul stdio.
- Depanezi un server MCP folosind Inspector.
- Utilizezi un server MCP din Visual Studio Code.
- Alegi stdio pentru un proces local gestionat de client și HTTP pentru un server găzduit.


## Transportul stdio - Cum funcționează

Transportul stdio este unul dintre cele două transporturi standard din specificația MCP
`2026-07-28`. Iată cum funcționează:

- **Comunicare simplă**: Serverul citește mesaje JSON-RPC de la intrarea standard (`stdin`) și trimite mesaje la ieșirea standard (`stdout`).
- **Bazat pe procese**: Clientul lansează serverul MCP ca subprocess.
- **Formatul mesajelor**: Mesajele sunt cereri, notificări sau răspunsuri JSON-RPC individuale, delimitate prin caractere de linie nouă.
- **Jurnalizare**: Serverul POATE scrie șiruri UTF-8 la ieșirea de eroare standard (`stderr`) în scopuri de jurnalizare.

### Cerințe esențiale:
- Mesajele TREBUIE delimitate prin caractere de linie nouă și NU TREBUIE să conțină caractere de linie nouă în interior
- Serverul NU TREBUIE să scrie nimic în `stdout` care să nu fie un mesaj MCP valid
- Clientul NU TREBUIE să scrie nimic în `stdin` serverului care să nu fie un mesaj MCP valid

### TypeScript

Exemplul de [TypeScript](#typescript-stdio-server-example) folosește punctul de intrare modern pentru servire în locul unei conexiuni de negociere moștenite.
serving entry în locul unei conexiuni de negociere moștenite.

### Python

Laboratorul de [Python](#step-1-create-a-basic-stdio-server) creează un `MCPServer`
(numit `FastMCP` în SDK 1.x), înregistrează instrumente cu decoratori și pornește transportul
stdio cu `server.run(transport="stdio")`.

### .NET

Acest fragment configurează transportul; exemplul complet de mai jos definește și
clasa `Tools` .

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

Spre deosebire de serverele care folosesc transportul HTTP+SSE moștenit, serverele stdio:

- Nu necesită configurarea unui server web sau a unor puncte finale HTTP
- Sunt lansate de client ca subprocessuri
- Comunică prin fluxurile stdin/și stdout
- Sunt mai simple de implementat și depanat

## Exercițiu: Crearea unui server stdio

Pentru a crea serverul nostru, trebuie să avem în vedere două aspecte:

- Clientul lansează serverul ca subprocess și comunică cu acesta prin stdin/și stdout, deci nu sunt necesare un server web sau puncte finale HTTP.
- stdout este rezervat mesajelor JSON-RPC, așadar toate mesajele de jurnalizare trebuie trimise la stderr.

## Laborator: Crearea unui server MCP stdio simplu

În acest laborator, creează un server stdio local cu instrumente pe care le poate apela un client MCP.

### Cerințe preliminare

- Python 3.10 sau o versiune ulterioară
- SDK-ul MCP pentru Python: `pip install "mcp[cli]>=2.3.0,<3"`
- Cunoștințe de bază despre programarea asincronă

## Diferențe esențiale față de abordarea SSE învechită

Aici, abordarea învechită înseamnă transportul HTTP+SSE moștenit, nu
formatul de răspuns SSE folosit de Streamable HTTP.

**Transport stdio (Standard actual):**

- Model simplu de subprocess - clientul lansează serverul ca proces copil
- Comunicare prin stdin/și stdout folosind mesaje JSON-RPC
- Nu este necesară configurarea unui server HTTP
- Nu este necesar un ascultător de rețea pentru procesul serverului local
- Depanare și dezvoltare mai simple

**Transport HTTP+SSE** (învechit din
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Necesită un server HTTP cu puncte finale SSE
- Configurare mai complexă, cu infrastructură de server web
- Considerații suplimentare de securitate pentru punctele finale HTTP
- Înlocuit acum de Streamable HTTP pentru scenariile bazate pe web

### Crearea unui server cu transport stdio

Pentru a crea serverul nostru stdio, trebuie să:

1. **Importăm bibliotecile necesare** - Avem nevoie de componentele serverului MCP și de transportul stdio
2. **Creăm o instanță de server** - Definim serverul cu capabilitățile sale
3. **Definim instrumentele** - Adăugăm funcționalitatea pe care dorim să o expunem
4. **Configurăm transportul** - Configurăm comunicarea stdio
5. **Rulăm serverul** - Pornim serverul și gestionăm mesajele

Să construim acest server pas cu pas:

### Pasul 1: Crearea unui server stdio de bază

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### Pasul 2: Adăugarea mai multor instrumente

Adaugă aceste funcții în `server.py` înainte de blocul `if __name__ == "__main__"`
. În caz contrar, serverul pornește înainte ca acestea să fie înregistrate.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### Pasul 3: Rularea serverului

Salvează codul ca `server.py` și rulează-l din linia de comandă:

```bash
python server.py
```

Serverul va porni și va aștepta intrări de la stdin. Acesta comunică folosind mesaje JSON-RPC prin transportul stdio.

### Pasul 4: Testarea cu Inspector

Îți poți testa serverul folosind MCP Inspector:

1. Pornește Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Selectează **era modernă** a protocolului și conectează-te la serverul tău
3. Testează instrumentele pe care le-ai creat

## Depanarea serverului stdio

### Utilizarea MCP Inspector

MCP Inspector este un instrument valoros pentru depanarea și testarea serverelor MCP. Iată cum să-l folosești cu serverul stdio:

1. **Rulează Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Selectează modul de protocol modern și conectează-te**, apoi testează serverul:
   - Vezi capabilitățile serverului
   - Testează instrumentele cu parametri diferiți
   - Monitorizează mesajele JSON-RPC
   - Depanează problemele de conectare

Dacă registrul tău npm nu oferă Inspector 2.18.0, consultă alternativa de
[compilare din sursa CLI](../13-mcp-inspector/README.md#installation).

### Utilizarea VS Code

Inspector lansează propriul proces de server. O lansare separată de depanare în VS Code
pornește un alt proces, astfel că punctele de întrerupere nu vor observa serverul
Inspector. Folosește jurnale stderr sau atașează un depanator la procesul lansat de
client.

### Sfaturi uzuale pentru depanare

- Folosește `stderr` pentru jurnalizare - nu scrie niciodată în `stdout` deoarece este rezervat mesajelor MCP
- Asigură-te că toate mesajele JSON-RPC sunt delimitate prin caractere de linie nouă
- Testează mai întâi instrumente simple, înainte de a adăuga funcționalități complexe
- Folosește Inspector pentru a verifica formatele mesajelor

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Conectarea serverului stdio la Claude Desktop

După ce ai creat serverul MCP stdio, îl poți conecta la Claude Desktop
ca gazdă separată, dacă clientul MCP al acesteia acceptă versiunea de protocol a serverului.
Pentru VS Code cu Copilot, urmează lecția despre
[VS Code](../04-vscode/README.md) în schimb.

### Configurare

1. **Adaugă o intrare pentru un server MCP** în `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) sau în `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Creează fișierul dacă nu există și păstrează intrările existente.
   Înlocuiește calea exemplificativă cu calea absolută către serverul tău:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Setează `command` la executabilul Python din mediul în care ai
   instalat dependențele serverului. În căile Windows, escapează barele oblice inverse
   ca `\\` în JSON.

2. **Repornește Claude**: Închide și redeschide Claude pentru a încărca noua configurație a serverului.

3. **Testează conexiunea**: Începe o conversație cu Claude și încearcă să folosești instrumentele serverului:
   - „Mă poți saluta folosind instrumentul de salut?”
   - „Calculează suma dintre 15 și 27”
   - „Care sunt informațiile despre server?”

### Exemplu de server stdio în TypeScript

Fișierul [soluție TypeScript](solution/typescript/README.md) inclusă în depozit implementează aceste patru instrumente. Punctul său complet de intrare este:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Exemplu de server stdio în .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Rezumat

În această lecție actualizată, ai învățat cum să:

- Construiești servere MCP locale folosind transportul actual **stdio**
- Deosebești transportul HTTP+SSE învechit de stdio și Streamable HTTP
- Creezi instrumente care pot fi apelate de clienții MCP
- Depanezi serverul folosind MCP Inspector
- Integrezi serverul stdio cu VS Code și Claude

Stdio evită deschiderea unui ascultător HTTP pentru un proces copil local. Nu
înlocuiește autorizarea, proiectarea sigură a instrumentelor sau transportul HTTP modern pentru
implementări la distanță.


## Exercițiu: Testarea serverului stdio

Acum că ai creat serverul stdio, să-l testăm pentru a ne asigura că funcționează corect.

### Cerințe preliminare

1. Asigură-te că ai la dispoziție Node.js și npm pentru Inspector 2.18.0.
2. Salvează codul serverului ca `server.py`.

### Testarea cu Inspector

1. **Pornește Inspector cu serverul tău**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Deschide interfața web**, selectează modul de protocol modern și conectează-te.

3. **Testează instrumentele**: 
   - Încearcă instrumentul `get_greeting` cu nume diferite
   - Testează instrumentul `calculate_sum` cu diverse numere
   - Apelează instrumentul `get_server_info` pentru a vedea metadatele serverului

4. **Monitorizează comunicarea**: Inspector afișează mesajele JSON-RPC schimbate între client și server.

### Ce ar trebui să vezi

Când serverul pornește corect, ar trebui să vezi:
- Capabilitățile serverului afișate în Inspector
- Instrumente disponibile pentru testare
- Schimburi de mesaje JSON-RPC reușite
- Răspunsurile instrumentelor afișate în interfață

### Probleme uzuale și soluții

**Serverul nu pornește:**
- Verifică dacă toate dependențele sunt instalate: `pip install "mcp[cli]>=2.3.0,<3"`
- Verifică sintaxa și indentarea Python
- Caută mesaje de eroare în consolă

**Instrumentele nu apar:**
- Asigură-te că sunt prezenți decoratorii `@server.tool()` decoratori
- Verifică dacă funcțiile instrumentelor sunt definite înainte de `main()`
- Asigură-te că serverul este configurat corect

**Probleme de conexiune:**
- Asigură-te că serverul folosește corect transportul stdio
- Verifică dacă există alte procese care interferează
- Verifică sintaxa comenzii Inspector

## Temă

Adaugă un instrument local la serverul tău și testează-l cu mai multe intrări. Dacă
alegi să apelezi un API extern, evită să trimiți date sensibile și tratează
răspunsul acestuia ca fiind de neîncredere.
## Soluție

[Soluție](./solution/README.md) Iată o posibilă soluție cu cod funcțional.

## Idei principale

Ideile principale ale acestui capitol sunt următoarele:

- Transportul stdio este mecanismul recomandat pentru serverele MCP locale.
- Transportul stdio permite comunicarea fără întreruperi între serverele și clienții MCP folosind fluxurile standard de intrare și ieșire.
- Poți folosi atât Inspector, cât și Visual Studio Code pentru a utiliza direct servere stdio, simplificând depanarea și integrarea.

## Verifică-ți cunoștințele

Unde ar trebui să scrie un server stdio jurnalele de diagnosticare? Folosește stderr; stdout transmite
mesajele MCP către client.

## Exemple 

- [Calculator Java](../samples/java/calculator/README.md)
- [Calculator .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculator JavaScript](../samples/javascript/README.md)
- [Calculator TypeScript](../samples/typescript/README.md)
- [Calculator Python](../../../../03-GettingStarted/samples/python) 

## Ce urmează

Acum că ai învățat să construiești servere MCP cu transportul stdio, poți explora subiecte mai avansate:

- **Următorul**: [Streaming HTTP cu MCP (Streamable HTTP)](../06-http-streaming/README.md) - Află despre celălalt mecanism de transport acceptat pentru serverele la distanță
- **Avansat**: [Cele mai bune practici de securitate MCP](../../02-Security/README.md) - Implementează securitatea în serverele MCP
- **Producție**: [Strategii de implementare](../09-deployment/README.md) - Implementează serverele pentru utilizare în producție

## Resurse suplimentare

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Specificația actuală
- [Documentația SDK MCP](https://github.com/modelcontextprotocol) - Referințe SDK pentru toate limbajele
- [Exemple din comunitate](../../06-CommunityContributions/README.md) - Mai multe exemple de servere din comunitate

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->