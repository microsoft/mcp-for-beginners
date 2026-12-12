# Základná kalkulačková služba MCP

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

Táto služba poskytuje základné operácie kalkulačky prostredníctvom protokolu Model Context Protocol (MCP). Je navrhnutá ako jednoduchý príklad pre začiatočníkov, ktorí sa učia o implementáciách MCP.

Ďalšie informácie nájdete v [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Čo sa naučíte

Pripojiť hostiteľa k lokálnej kalkulačke a skontrolovať výsledok nástroja.

## Predpoklady a automatizované testy

Použite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Z úplného klonu úložiska postupujte podľa pokynov [na testovanie .NET](../../tests/dotnet/README.md) na zostavenie ukážky a spustenie jednotkových testov aritmetiky a prísneho `2026-07-28` testu stdio.
Pozrite si [lekciu prvého servera](../../01-first-server/README.md).

SDK zabezpečuje vyhľadávanie, metadáta pre jednotlivé požiadavky a obálky výsledkov. Test smoke test zavolá každý nástroj a overí, že delenie nulou vráti chybu nástroja.

## Funkcie

Táto kalkulačková služba ponúka tieto možnosti:

1. **Základné aritmetické operácie**:
   - Sčítanie dvoch čísel
   - Odčítanie jedného čísla od druhého
   - Násobenie dvoch čísel
   - Delenie jedného čísla druhým (s kontrolou delenia nulou)

## Konfigurácia

Ak chcete začať novú reláciu Copilot, postupujte podľa [lekcie pre VS Code](../../04-vscode/README.md)
a pridajte **príkazový (stdio)** server. Použite `dotnet run --project` a zaň uveďte
absolútnu cestu k `03-GettingStarted/samples/csharp/src/calculator.csproj`
vo svojom klone úložiska. Ak cesta obsahuje medzery, uzavrite ju do úvodzoviek.

Nasledujúca konfigurácia spravovaná editorom je určená pre zastaraný nástroj Local
harness. Jeho vstupnú výzvu nemožno odovzdať do Copilotu. Pozrite si
[referenčnú príručku ku konfigurácii](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pred opätovným použitím.

1. **Konfigurácia zastaraného servera MCP**:
   - Otvorte pracovný priestor vo VS Code.
   - Vytvorte súbor `.vscode/mcp.json` v priečinku pracovného priestoru na konfiguráciu serverov MCP. Príklad konfigurácie:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Zobrazí sa výzva na zadanie koreňového priečinka úložiska GitHub, ktorý možno získať pomocou príkazu, `git rev-parse --show-toplevel`.

## Používanie služby

Služba sprístupňuje prostredníctvom protokolu MCP tieto koncové body API:

- `add(numberA, numberB)`: Sčíta dve čísla
- `subtract(numberA, numberB)`: Odčíta druhé číslo od prvého
- `multiply(numberA, numberB)`: Vynásobí dve čísla
- `divide(numberA, numberB)`: Vydelí prvé číslo druhým (s kontrolou delenia nulou)
- `is_prime(number)`: Overí, či je číslo prvočíslo

## Testovanie pomocou GitHub Copilot Chat vo VS Code

1. Skúste odoslať službe požiadavku pomocou protokolu MCP. Môžete napríklad požiadať:
   - „Sčítaj 5 a 3“
   - „Odčítaj 10 od 4“
   - „Vynásob 6 a 7“
   - „Vydeľ 8 dvomi“
   - „Je 37854 prvočíslo?“
2. V Copilote vyberte nástroje nakonfigurovaného kalkulačkového servera. Skontrolujte
   podrobnosti volania nástroja a výsledok, aby ste potvrdili, že sa nástroj spustil.


## Kontajnerová verzia

Predchádzajúce riešenie je skvelé, keď máte nainštalované .NET SDK a všetky závislosti. Ak však chcete riešenie zdieľať alebo ho spustiť v inom prostredí, môžete použiť kontajnerovú verziu.

1. Spustite Docker a skontrolujte, či je spustený.
1. V termináli prejdite do priečinka `03-GettingStarted\samples\csharp\src` 
1. Ak chcete vytvoriť lokálny obraz Dockeru pre kalkulačkovú službu, spustite:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Publikovanie obrazu je voliteľné a vyžaduje register a príslušné oprávnenia.
Lokálny príklad nevyžaduje nahratie.

## Používanie verzie v Dockeri so zastaranou konfiguráciou

Nasledujúci `servers` a `envFile` príklad spravuje editor a nejde o natívnu konfiguráciu Copilotu. Ak chcete začať novú reláciu Copilot, pridajte príkaz
do natívnej konfigurácie Copilotu. V novej relácii Copilot pridajte príkaz
`docker run --rm -i mcp-calculator` pomocou možnosti **MCP: Add Server** namiesto toho.

1. V súbore `.vscode/mcp.json` nahraďte konfiguráciu servera nasledujúcou konfiguráciou:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Prepínač `--rm` odstráni kontajner po jeho zastavení a `-i` ponechá
   štandardný vstup otvorený pre správy MCP. Posledný argument je lokálny obraz.

## Testovanie verzie v Dockeri

V starej konfigurácii spravovanej editorom spustite server pomocou akcie
**Start** . V relácii Copilot namiesto toho použite nakonfigurovaný príkaz.
Potom požiadajte kalkulačku o vykonanie operácie a skontrolujte výsledok nástroja.

## Riešenie problémov

Ak sa server nespustí, skontrolujte cestu k projektu a vybrané .NET SDK.
Pri použití kontajnera overte, či je Docker spustený a či bol lokálny obraz
úspešne vytvorený.

## Overte svoje vedomosti

Prečo príkaz Dockeru používa `-i`? Vďaka tomu zostáva štandardný vstup otvorený pre správy MCP
.

## Zhrnutie

Lokálna kalkulačka sprístupňuje cez stdio nástroje na aritmetické operácie a overovanie prvočísel.

## Čo ďalej

Pokračujte lekciou [prvého klienta](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->