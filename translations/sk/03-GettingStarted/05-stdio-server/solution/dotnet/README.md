# MCP server stdio – riešenie .NET

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C## SDK 2.4.1.

## Prehľad

Toto riešenie komunikuje prostredníctvom štandardného vstupu a výstupu, namiesto toho, aby otváralo HTTP listener. SDK implementuje vyhľadávanie, metadáta verzie a možností pre jednotlivé požiadavky a `resultType` polia.

## Čo sa naučíte

Spustiť server stdio a preskúmať jeho štyri nástroje.

## Predpoklady

- [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) pre Inspector 2.18.0
- Základná znalosť vkladania závislostí v .NET
- Prečítajte si [lekciu o stdio](../../README.md).

## Pokyny na nastavenie

Tieto príkazy spustite z tohto adresára.

### Krok 1: Obnovenie závislostí

```bash
dotnet restore
```

### Krok 2: Zostavenie projektu

```bash
dotnet build
```

## Spustenie servera

Server stdio sa spúšťa inak ako starý server založený na HTTP. Namiesto spustenia webového servera komunikuje cez stdin/a stdout:

```bash
dotnet run
```

**Dôležité**: Server bude vyzerať, akoby zamrzol – je to normálne! Čaká na správy JSON-RPC zo stdin.
Server zapisuje dodané mená a čísla do stderr. Používajte necitlivé
príklady a pred zdieľaním si prezrite záznamy.

## Testovanie servera

Pri automatizovaných kontrolách postupujte podľa [pokynov na testovanie v .NET](../../../tests/dotnet/README.md) z úplného klonu repozitára. Tieto pokyny určujú verziu protokolu `2026-07-28` a testujú vyhľadávanie aj všetky štyri nástroje.

### Metóda 1: Použitie MCP Inspector (Odporúčané)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Týmto sa:
1. Spustí váš server ako podproces
2. Otvorí webové rozhranie na testovanie
3. Umožní interaktívne testovať všetky nástroje servera

### Metóda 2: Priame testovanie z príkazového riadka

Vypíšte zoznam nástrojov bez otvorenia interaktívneho používateľského rozhrania:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Ak váš register npm neobsahuje pripnuté vydanie Inspector,
[pokyny na testovanie v .NET](../../../tests/dotnet/README.md) vysvetľujú, ako ho
zostaviť zo zdrojového kódu. Ponechajte `--protocol-era modern` aby ste sa vyhli zastaranej
predvolenej hodnote.

### Dostupné nástroje

Server poskytuje tieto nástroje:

- **add_numbers(a, b)**: Sčíta dve čísla
- **multiply_numbers(a, b)**: Vynásobí dve čísla
- **get_greeting(name)**: Vytvorí osobný pozdrav
- **get_server_info()**: Získa informácie o serveri

Metódy C## sa nazývajú `AddNumbers`, `MultiplyNumbers`, a tak ďalej; MCP C## SDK ich zverejňuje v snake_case snake_case, preto tieto názvy používajte pri volaní nástrojov.

### Testovanie s aplikáciou Claude Desktop

Ak chcete tento server používať s aplikáciou Claude Desktop, pridajte túto konfiguráciu do svojho `claude_desktop_config.json`:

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

Najprv zostavte projekt a použite absolútnu cestu ku skompilovanému DLL, pretože Claude
Desktop nespúšťa server z tohto priečinka. Takisto sa tým zabezpečí, že výstup zostavenia
nebude súčasťou prúdu protokolu stdio.

## Štruktúra projektu

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Výber prenosu

Táto konzolová aplikácia používa `Host.CreateApplicationBuilder()` a `WithStdioServerTransport()`. Pre sieťovú službu použite samostatnú ukážku [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), ktorá využíva ASP.NET Core a `app.MapMcp()`.

**Poznámka k zastaraným možnostiam:** HTTP+SSE je zastarané. Streamable HTTP je naďalej podporované; nejde o rovnaký prenos ako pri zastaranom prístupe HTTP+SSE.

## Funkcie pre vývoj

- **Vkladanie závislostí**: Plná podpora DI pre služby a zaznamenávanie
- **Štruktúrované zaznamenávanie**: Správne zaznamenávanie do stderr pomocou `ILogger<T>`
- **Atribúty nástrojov**: Čistá definícia nástrojov pomocou `[McpServerTool]` atribútov
- **Asynchrónna podpora**: Všetky nástroje podporujú asynchrónne operácie
- **Spracovanie chýb**: Šetrné spracovanie chýb a zaznamenávanie

## Tipy na vývoj

- Používajte `ILogger` na zaznamenávanie (nikdy nezapisujte priamo do stdout)
- Pred testovaním zostavte pomocou `dotnet build` najprv
- Na vizuálne ladenie testujte pomocou Inspector
- Všetko zaznamenávanie smeruje do stderr: `Program.cs` nastaví `LogToStandardErrorThreshold = LogLevel.Trace` pre zapisovač konzoly, ktorého predvoleným cieľom je stdout
- Server správne spracúva signály na ukončenie

Toto riešenie demonštruje prenos stdio pomocou .NET a aktuálnej špecifikácie MCP
.

## Riešenie problémov

Ak Inspector nedokáže spustiť server, skontrolujte, či sa `dotnet build` dokončilo a či
sa skompilovaný DLL nachádza na vyššie uvedenej ceste.

## Overte svoje vedomosti

Prečo by sa mali záznamy servera zapisovať do stderr? Stdout prenáša správy MCP klientovi.

## Zhrnutie

Server spracúva volania nástrojov cez stdio bez otvorenia portu HTTP.

## Čo ďalej

Pokračujte témou [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->