# Server MCP stdio – riešenie .NET

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

## Prehľad

Toto riešenie komunikuje cez štandardný vstup a výstup namiesto otvorenia HTTP listenera. SDK implementuje zisťovanie nástrojov, metadáta verzie a funkcií pre každú požiadavku a `resultType` polia.

## Čo sa naučíte

Spustiť server stdio a preskúmať jeho štyri nástroje.

## Požiadavky

- [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) pre Inspector 2.18.0
- Základné znalosti vkladania závislostí v .NET
- Pozrite si [lekciu o stdio](../../README.md).

## Pokyny na nastavenie

Spustite tieto príkazy z tohto adresára.

### Krok 1: Obnovenie závislostí

```bash
dotnet restore
```

### Krok 2: Zostavenie projektu

```bash
dotnet build
```

## Spustenie servera

Server stdio sa spúšťa inak ako starý server založený na HTTP. Namiesto spustenia webového servera komunikuje cez stdin/stdout:

```bash
dotnet run
```

**Dôležité**: Zdá sa, že server zamrzol – je to normálne! Čaká na správy JSON-RPC zo stdin.
Server zapisuje poskytnuté názvy a čísla do stderr. Používajte necitlivé
príklady a pred zdieľaním skontrolujte protokoly.

## Testovanie servera

Pri automatizovaných kontrolách postupujte podľa [pokynov na testovanie .NET](../../../tests/dotnet/README.md) z úplného klonu úložiska. Tie určujú verziu protokolu `2026-07-28` a testujú zisťovanie nástrojov aj všetky štyri nástroje.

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

Ak vaše úložisko npm neobsahuje pripnuté vydanie Inspectora,
[pokyny na testovanie .NET](../../../tests/dotnet/README.md) vysvetľujú, ako ho
zostaviť zo zdrojového kódu. Ponechajte `--protocol-era modern` aby ste sa vyhli zastaranému
predvolenému nastaveniu CLI.

### Dostupné nástroje

Server poskytuje tieto nástroje:

- **add_numbers(a, b)**: Sčíta dve čísla
- **multiply_numbers(a, b)**: Vynásobí dve čísla
- **get_greeting(name)**: Vytvorí personalizovaný pozdrav
- **get_server_info()**: Získa informácie o serveri

Metódy jazyka C# sa nazývajú `AddNumbers`, `MultiplyNumbers`a podobne; MCP C# SDK ich zverejňuje vo formáte snake_case, preto pri volaní nástrojov používajte tieto názvy.

### Testovanie s Claude Desktop

Ak chcete tento server používať s Claude Desktop, pridajte túto konfiguráciu do svojho `claude_desktop_config.json`:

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
Desktop nespúšťa server z tohto priečinka. Tým sa tiež zabezpečí, že výstup zostavenia
sa nedostane do toku protokolu stdio.

## Štruktúra projektu

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Výber prenosového protokolu

Táto konzolová aplikácia používa `Host.CreateApplicationBuilder()` a `WithStdioServerTransport()`. Pre sieťovú službu použite samostatnú ukážku [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), ktorá používa ASP.NET Core a `app.MapMcp()`.

**Poznámka k zastaranému riešeniu:** HTTP+SSE je zastarané. Streamable HTTP je naďalej podporované; nejde o rovnaký prenosový protokol ako zastaraný prístup HTTP+SSE.

## Funkcie na vývoj

- **Vkladanie závislostí**: Úplná podpora DI pre služby a protokolovanie
- **Štruktúrované protokolovanie**: Správne protokolovanie do stderr pomocou `ILogger<T>`
- **Atribúty nástrojov**: Čistá definícia nástrojov pomocou `[McpServerTool]` atribútov
- **Asynchrónna podpora**: Všetky nástroje podporujú asynchrónne operácie
- **Spracovanie chýb**: Šetrné spracovanie chýb a protokolovanie

## Tipy na vývoj

- Používajte `ILogger` na protokolovanie (nikdy nezapisujte priamo do stdout)
- Pred testovaním zostavte pomocou `dotnet build` projekt
- Na vizuálne ladenie testujte pomocou Inspectora
- Všetko protokolovanie smeruje do stderr: `Program.cs` nastavuje `LogToStandardErrorThreshold = LogLevel.Trace` pre zapisovač konzoly, ktorého predvoleným cieľom je stdout
- Server správne spracúva signály na vypnutie

Toto riešenie ukazuje prenos stdio pomocou .NET a aktuálnej špecifikácie MCP
.

## Riešenie problémov

Ak Inspector nedokáže spustiť server, skontrolujte, či sa `dotnet build` dokončilo a či
skompilovaný DLL existuje na vyššie uvedenej ceste.

## Overte si, čo ste sa naučili

Prečo sa majú protokoly servera zapisovať do stderr? Stdout prenáša správy MCP klientovi.

## Zhrnutie

Server spracúva volania nástrojov cez stdio bez otvorenia portu HTTP.

## Čo ďalej

Pokračujte témou [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->