# Server MCP s transportem stdio

Tato lekce vychází z [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začátečník. **Odhadovaná doba:** 45–90 minut bez času na přípravu.
**Předpoklad:** [Váš první server](../01-first-server/README.md).

**Průvodce:** [Předchozí: VS Code](../04-vscode/README.md) |
[Další: Streamable HTTP](../06-http-streaming/README.md).

Použijte **stdio** když klient spouští místní proces serveru. Použijte
**Streamable HTTP** pro samostatně hostovaný server s ověřováním
a bezpečnostními opatřeními pro HTTP. Ani jeden transport není obecně bezpečnější
ani rychlejší; vyberte ho podle hranic svého nasazení.

Transport stdio přenáší zprávy MCP prostřednictvím standardního vstupu
a výstupu podřízeného procesu. Zastaralý transport HTTP+SSE je zavržený; to však neznamená, že jsou zavržené odpovědi SSE v rámci současného Streamable HTTP.
Odpovědi SSE v rámci současného Streamable HTTP zůstávají podporované.

## Přehled

Tato lekce se zabývá tvorbou a používáním serverů MCP pomocí transportu stdio.

## Cíle výuky

Na konci této lekce budete umět:

- Vytvořit server MCP pomocí transportu stdio.
- Ladit server MCP pomocí nástroje Inspector.
- Používat server MCP ve Visual Studio Code.
- Zvolit stdio pro místní proces spravovaný klientem a HTTP pro hostovaný server.


## Transport stdio – jak funguje

Transport stdio je jedním ze dvou standardních transportů ve specifikaci MCP
`2026-07-28`. Funguje takto:

- **Jednoduchá komunikace**: Server čte zprávy JSON-RPC ze standardního vstupu (`stdin`) a odesílá zprávy na standardní výstup (`stdout`).
- **Procesní model**: Klient spouští server MCP jako podřízený proces.
- **Formát zpráv**: Zprávy jsou jednotlivé požadavky, oznámení nebo odpovědi JSON-RPC oddělené novými řádky.
- **Záznamy**: Server MŮŽE zapisovat řetězce UTF-8 na standardní chybový výstup (`stderr`) pro účely záznamu.

### Klíčové požadavky:
- Zprávy MUSÍ být oddělené novými řádky a NESMÍ obsahovat vložené nové řádky
- Server NESMÍ zapisovat nic na `stdout` co není platnou zprávou MCP
- Klient NESMÍ zapisovat na `stdin` serveru nic, co není platnou zprávou MCP

### TypeScript

Příklad v [TypeScriptu](#typescript-stdio-server-example) používá moderní
obslužnou vstupní část namísto zastaralého připojení handshake.

### Python

Ukázka v [Pythonu](#step-1-create-a-basic-stdio-server) vytvoří `MCPServer`
(s názvem `FastMCP` v sadě SDK 1.x), zaregistruje nástroje pomocí dekorátorů a spustí
transport stdio pomocí `server.run(transport="stdio")`.

### .NET

Tento fragment konfiguruje transport; úplný příklad níže také
definuje třídu `Tools` .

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

Na rozdíl od serverů používajících zastaralý transport HTTP+SSE servery stdio:

- Nepotřebují nastavení webového serveru ani koncové body HTTP
- Klient je spouští jako podřízené procesy
- Komunikují prostřednictvím datových proudů stdin/a stdout
- Snáze se implementují a ladí

## Cvičení: Vytvoření serveru stdio

Při vytváření našeho serveru musíme mít na paměti dvě věci:

- Klient spouští server jako podřízený proces a komunikuje s ním přes stdin/a stdout, takže není potřeba webový server ani koncové body HTTP.
- stdout je vyhrazen pro zprávy JSON-RPC, proto se všechny záznamy musí zapisovat na stderr.

## Laboratoř: Vytvoření jednoduchého serveru MCP stdio

V této laboratorní úloze vytvoříte místní server stdio s nástroji, které může klient MCP volat.

### Předpoklady

- Python 3.10 nebo novější
- Sada SDK MCP pro Python: `pip install "mcp[cli]>=2.3.0,<3"`
- Základní znalost asynchronního programování

## Klíčové rozdíly oproti zastaralému přístupu SSE

Zastaralým přístupem se zde rozumí starší transport HTTP+SSE, nikoli
formát odpovědí SSE používaný transportem Streamable HTTP.

**Transport stdio (Současný standard):**

- Jednoduchý model podřízených procesů – klient spouští server jako podřízený proces
- Komunikace přes stdin/a stdout pomocí zpráv JSON-RPC
- Není potřeba nastavovat server HTTP
- Místní proces serveru nenaslouchá v síti
- Snazší ladění a vývoj

**Transport HTTP+SSE** (zastaralý od
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Vyžadoval server HTTP s koncovými body SSE
- Složitější nastavení s infrastrukturou webového serveru
- Další bezpečnostní aspekty pro koncové body HTTP
- Pro webové scénáře ho nyní nahrazuje Streamable HTTP

### Vytvoření serveru s transportem stdio

Při vytváření serveru stdio musíme:

1. **Importovat požadované knihovny** – Potřebujeme komponenty serveru MCP a transport stdio
2. **Vytvořit instanci serveru** – Definovat server a jeho možnosti
3. **Definovat nástroje** – Přidat funkce, které chceme zpřístupnit
4. **Nastavit transport** – Nakonfigurovat komunikaci přes stdio
5. **Spustit server** – Spustit server a zpracovávat zprávy

Pojďme postupovat krok za krokem:

### Krok 1: Vytvoření základního serveru stdio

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

### Krok 2: Přidání dalších nástrojů

Přidejte tyto funkce do `server.py` před blok `if __name__ == "__main__"`
. Jinak se server spustí dříve, než budou zaregistrované.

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

### Krok 3: Spuštění serveru

Uložte kód jako `server.py` a spusťte ho z příkazového řádku:

```bash
python server.py
```

Server se spustí a bude čekat na vstup ze stdin. Komunikuje pomocí zpráv JSON-RPC přes transport stdio.

### Krok 4: Testování pomocí nástroje Inspector

Server můžete otestovat pomocí nástroje MCP Inspector:

1. Spusťte Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Vyberte **moderní** éru protokolu a připojte se k serveru
3. Otestujte vytvořené nástroje

## Ladění serveru stdio

### Použití nástroje MCP Inspector

MCP Inspector je cenný nástroj pro ladění a testování serverů MCP. Zde je návod, jak ho použít se serverem stdio:

1. **Spusťte Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Vyberte režim moderního protokolu a připojte se**, a pak otestujte server:
   - Zobrazte možnosti serveru
   - Otestujte nástroje s různými parametry
   - Sledujte zprávy JSON-RPC
   - Ladění problémů s připojením

Pokud váš registr npm nenabízí Inspector 2.18.0, podívejte se na
[alternativu sestavení ze zdrojového kódu přes CLI](../13-mcp-inspector/README.md#installation).

### Použití VS Code

Inspector spouští vlastní proces serveru. Samostatné spuštění ladění ve VS Code
spustí jiný proces, takže jeho zarážky nebudou zachycovat server
nástroje Inspector. Používejte záznamy stderr nebo připojte ladicí nástroj k procesu spuštěnému
klientem.

### Běžné tipy pro ladění

- Používejte `stderr` pro záznamy – nikdy nezapisujte do `stdout` , protože tento výstup je vyhrazen pro zprávy MCP
- Zajistěte, aby všechny zprávy JSON-RPC byly oddělené novými řádky
- Než přidáte složitější funkce, nejprve testujte jednoduché nástroje
- Pomocí nástroje Inspector ověřte formáty zpráv

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Připojení serveru stdio ke Claude Desktop

Po vytvoření serveru MCP stdio ho můžete připojit ke Claude Desktop
jako k samostatnému hostiteli, pokud jeho klient MCP podporuje verzi protokolu serveru.
Pokyny pro Copilot ve VS Code najdete v
[lekci o VS Code](../04-vscode/README.md) .

### Konfigurace

1. **Přidejte položku serveru MCP** do souboru `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) nebo `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Pokud soubor neexistuje, vytvořte ho a zachovejte stávající položky.
   Nahraďte ukázkovou cestu absolutní cestou k serveru:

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

   Nastavte `command` na spustitelný soubor Pythonu v prostředí, ve kterém jste
   nainstalovali závislosti serveru. Zpětná lomítka v cestách Windows je třeba escapovat
   jako `\\` v JSON.

2. **Restartujte Claude**: Zavřete a znovu otevřete Claude, aby načetl novou konfiguraci serveru.

3. **Otestujte připojení**: Začněte konverzaci s Claude a zkuste použít nástroje svého serveru:
   - „Můžeš mě pozdravit pomocí nástroje pro pozdrav?“
   - „Vypočítej součet 15 a 27“
   - „Jaké jsou informace o serveru?“

### Příklad serveru stdio v TypeScriptu

Verze v repozitáři [řešení v TypeScriptu](solution/typescript/README.md) implementuje tyto čtyři nástroje. Jeho úplný vstupní bod je:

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

### Příklad serveru stdio v .NET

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

## Shrnutí

V této aktualizované lekci jste se naučili:

- Vytvářet místní servery MCP pomocí současného **transportu stdio**
- Rozlišovat zastaralý transport HTTP+SSE od transportů stdio a Streamable HTTP
- Vytvářet nástroje, které mohou volat klienti MCP
- Ladit server pomocí nástroje MCP Inspector
- Integrovat server stdio s VS Code a Claude

Stdio zabraňuje otevření naslouchacího portu HTTP pro místní podřízený proces. Nenahrazuje
autorizaci, bezpečný návrh nástrojů ani moderní transport HTTP pro
vzdálená nasazení.


## Cvičení: Testování serveru stdio

Teď, když jste vytvořili server stdio, otestujte, zda správně funguje.

### Předpoklady

1. Mějte k dispozici Node.js a npm pro Inspector 2.18.0.
2. Uložte kód serveru jako `server.py`.

### Testování pomocí nástroje Inspector

1. **Spusťte Inspector se svým serverem**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Otevřete webové rozhraní**, vyberte režim moderního protokolu a připojte se.

3. **Otestujte nástroje**: 
   - Vyzkoušejte nástroj `get_greeting` s různými jmény
   - Otestujte nástroj `calculate_sum` s různými čísly
   - Zavolejte nástroj `get_server_info` a zobrazte metadata serveru

4. **Sledujte komunikaci**: Inspector zobrazuje zprávy JSON-RPC vyměňované mezi klientem a serverem.

### Co byste měli vidět

Když se server správně spustí, měli byste vidět:
- Možnosti serveru uvedené v nástroji Inspector
- Nástroje dostupné k testování
- Úspěšnou výměnu zpráv JSON-RPC
- Odpovědi nástrojů zobrazené v rozhraní

### Běžné problémy a jejich řešení

**Server se nespustí:**
- Zkontrolujte, zda jsou nainstalovány všechny závislosti: `pip install "mcp[cli]>=2.3.0,<3"`
- Ověřte syntaxi a odsazení Pythonu
- Podívejte se, zda se v konzoli nezobrazují chybové zprávy

**Nástroje se nezobrazují:**
- Zkontrolujte, zda jsou přítomny dekorátory `@server.tool()` dekorační
- Ověřte, že jsou funkce nástrojů definovány před `main()`
- Zkontrolujte, zda je server správně nakonfigurován

**Problémy s připojením:**
- Ověřte, že server správně používá transport stdio
- Zkontrolujte, zda připojení nenarušují jiné procesy
- Ověřte syntaxi příkazu Inspector

## Úkol

Přidejte na server místní nástroj a otestujte ho s několika vstupy. Pokud
se rozhodnete volat externí API, neposílejte citlivá data a považujte jeho
odpověď za nedůvěryhodnou.
## Řešení

[Řešení](./solution/README.md) Zde je jedno z možných řešení s funkčním kódem.

## Hlavní poznatky

Hlavní poznatky z této kapitoly jsou následující:

- Transport stdio je doporučeným mechanismem pro místní servery MCP.
- Transport stdio umožňuje plynulou komunikaci mezi servery MCP a klienty pomocí standardních vstupních a výstupních datových proudů.
- K používání serverů stdio můžete přímo využít Inspector i Visual Studio Code, což usnadňuje ladění a integraci.

## Ověřte si znalosti

Kam má server stdio zapisovat diagnostické záznamy? Používejte stderr; stdout přenáší
zprávy MCP klientovi.

## Ukázky 

- [Kalkulačka v Javě](../samples/java/calculator/README.md)
- [Kalkulačka v .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulačka v JavaScriptu](../samples/javascript/README.md)
- [Kalkulačka v TypeScriptu](../samples/typescript/README.md)
- [Kalkulačka v Pythonu](../../../../03-GettingStarted/samples/python) 

## Co dál

Teď, když jste se naučili vytvářet servery MCP s transportem stdio, můžete prozkoumat pokročilejší témata:

- **Další**: [Streamování HTTP s MCP (Streamable HTTP)](../06-http-streaming/README.md) – Seznamte se s dalším podporovaným transportem pro vzdálené servery
- **Pokročilé**: [Doporučené bezpečnostní postupy pro MCP](../../02-Security/README.md) – Zabezpečte své servery MCP
- **Produkce**: [Strategie nasazení](../09-deployment/README.md) – Nasazujte servery pro produkční použití

## Další zdroje

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – Aktuální specifikace
- [Dokumentace k sadám SDK MCP](https://github.com/modelcontextprotocol) – Referenční příručky SDK pro všechny jazyky
- [Příklady komunity](../../06-CommunityContributions/README.md) – Další příklady serverů od komunity

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->