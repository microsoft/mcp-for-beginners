# Server MCP stdio – řešení .NET

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálním C# SDK 2.4.1.

## Přehled

Toto řešení komunikuje prostřednictvím standardního vstupu a výstupu, místo aby otevíralo naslouchající HTTP port. SDK implementuje zjišťování, metadata verze a schopností pro každý požadavek a `resultType` pole.

## Co se naučíte

Spustit server stdio a prozkoumat jeho čtyři nástroje.

## Předpoklady

- [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) pro Inspector 2.18.0
- Základní znalost vkládání závislostí v .NET
- Projděte si [lekci o stdio](../../README.md).

## Pokyny k nastavení

Tyto příkazy spusťte z tohoto adresáře.

### Krok 1: Obnovení závislostí

```bash
dotnet restore
```

### Krok 2: Sestavení projektu

```bash
dotnet build
```

## Spuštění serveru

Server stdio se spouští jinak než starý server založený na HTTP. Místo spuštění webového serveru komunikuje prostřednictvím stdin/stdout:

```bash
dotnet run
```

**Důležité**: Zdá se, že server zamrzl – je to normální! Čeká na zprávy JSON-RPC ze stdin.
Server zapisuje dodaná jména a čísla do stderr. Používejte necitlivé
příklady a před sdílením protokoly zkontrolujte.

## Testování serveru

Při automatických kontrolách postupujte podle pokynů [k testování .NET](../../../tests/dotnet/README.md) z úplné kopie repozitáře. Tyto pokyny připínají verzi protokolu `2026-07-28` a testují zjišťování i všechny čtyři nástroje.

### Metoda 1: Použití MCP Inspectoru (Doporučeno)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Tímto se:
1. Spustí váš server jako podproces
2. Otevře webové rozhraní pro testování
3. Umožní interaktivně testovat všechny nástroje serveru

### Metoda 2: Přímé testování z příkazového řádku

Vypište nástroje bez otevření interaktivního uživatelského rozhraní:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Pokud váš registr npm neobsahuje připnutou verzi Inspectoru, v pokynech k
[testování .NET](../../../tests/dotnet/README.md) je vysvětleno, jak jej
sestavit ze zdrojového kódu. Ponechte `--protocol-era modern` abyste se vyhnuli starému výchozímu nastavení
CLI.

### Dostupné nástroje

Server poskytuje tyto nástroje:

- **add_numbers(a, b)**: Sečte dvě čísla
- **multiply_numbers(a, b)**: Vynásobí dvě čísla
- **get_greeting(name)**: Vygeneruje osobní pozdrav
- **get_server_info()**: Získá informace o serveru

Metody C# se nazývají `AddNumbers`, `MultiplyNumbers`atd.; MCP C# SDK je zveřejňuje v snake_casesnake_case, proto tato jména používejte při volání nástrojů.

### Testování s Claude Desktop

Chcete-li tento server používat s Claude Desktop, přidejte tuto konfiguraci do souboru `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Nejprve projekt sestavte a použijte absolutní cestu ke zkompilovanému souboru DLL, protože Claude
Desktop server nespouští z této složky. Tím také zabráníte tomu, aby se výstup sestavení
dostal do proudu protokolu stdio.

## Struktura projektu

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Volba přenosu

Tato konzolová aplikace používá `Host.CreateApplicationBuilder()` a `WithStdioServerTransport()`. Pro síťovou službu použijte samostatný ukázkový příklad [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), který používá ASP.NET Core a `app.MapMcp()`.

**Poznámka ke starší verzi:** HTTP+SSE je zastaralé. Streamable HTTP je nadále podporováno; nejde o stejný přenos jako zastaralý přístup HTTP+SSE.

## Funkce pro vývoj

- **Vkládání závislostí**: Plná podpora DI pro služby a protokolování
- **Strukturované protokolování**: Správné protokolování do stderr pomocí `ILogger<T>`
- **Atributy nástrojů**: Přehledná definice nástrojů pomocí `[McpServerTool]` atributů
- **Asynchronní podpora**: Všechny nástroje podporují asynchronní operace
- **Zpracování chyb**: Zpracování chyb a protokolování bez náhlého ukončení

## Tipy pro vývoj

- Používejte `ILogger` pro protokolování (nikdy nezapisujte přímo do stdout)
- Před testováním sestavte pomocí `dotnet build` nejprve
- Pro vizuální ladění testujte pomocí Inspectoru
- Veškeré protokolování jde do stderr: `Program.cs` nastavuje `LogToStandardErrorThreshold = LogLevel.Trace` pro konzolový logger, jehož výchozím cílem je stdout
- Server správně zpracovává signály pro ukončení

Toto řešení ukazuje přenos stdio v .NET a aktuální specifikaci
MCP.

## Řešení problémů

Pokud se Inspectoru nedaří spustit server, ověřte, zda bylo `dotnet build` dokončeno a zda
zkompilovaný soubor DLL existuje na výše uvedené cestě.

## Ověřte své znalosti

Proč by se protokoly serveru měly zapisovat do stderr? Stdout přenáší zprávy MCP klientovi.

## Shrnutí

Server zpracovává volání nástrojů prostřednictvím stdio, aniž by otevíral HTTP port.

## Co dál

Pokračujte tématem [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->