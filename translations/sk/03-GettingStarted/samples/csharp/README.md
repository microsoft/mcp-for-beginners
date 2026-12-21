# Základná kalkulačka MCP

Táto lekcia používa [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) a oficiálny C# SDK 2.4.1.

Táto služba poskytuje základné operácie kalkulačky prostredníctvom protokolu Model Context Protocol (MCP). Je navrhnutá ako jednoduchý príklad pre začiatočníkov, ktorí sa učia o implementáciách MCP.

Ďalšie informácie nájdete v [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Čo sa naučíte

Pripojiť hostiteľa k lokálnej kalkulačke a skontrolovať výsledok nástroja.

## Požiadavky a automatizované testy

Použite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). V úplnej kópii repozitára postupujte podľa pokynov na testovanie [pre .NET](../../tests/dotnet/README.md) a zostavte ukážku a spustite aritmetické jednotkové testy a prísny `2026-07-28` test stdio.
Pozrite si [lekciu o prvom serveri](../../01-first-server/README.md).

SDK zabezpečuje zisťovanie, metadáta pre jednotlivé požiadavky a obálky výsledkov. Smoke test volá každý nástroj a overuje, že delenie nulou vráti chybu nástroja.

## Funkcie

Táto služba kalkulačky ponúka nasledujúce možnosti:

1. **Základné aritmetické operácie**:
   - Sčítanie dvoch čísel
   - Odčítanie jedného čísla od druhého
   - Násobenie dvoch čísel
   - Delenie jedného čísla druhým (s kontrolou delenia nulou)

## Konfigurácia

Ak chcete začať novú reláciu Copilotu, postupujte podľa [lekcie pre VS Code](../../04-vscode/README.md)
a pridať **príkaz (stdio)** server. Použite `dotnet run --project` a za ním uveďte
absolútnu cestu k `03-GettingStarted/samples/csharp/src/calculator.csproj`
vo vašej pracovnej kópii. Ak cesta obsahuje medzery, uzavrite ju do úvodzoviek.

Nasledujúca konfigurácia spravovaná editorom je určená pre zastaraný Local
harness. Jeho vstupnú výzvu nemožno presmerovať do Copilotu. Pozrite si
[referenciu konfigurácie](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
až potom ju znova použijete.

1. **Konfigurácia staršieho servera MCP**:
   - Otvorte pracovný priestor vo VS Code.
   - Vytvorte `.vscode/mcp.json` súbor v priečinku pracovného priestoru na konfiguráciu serverov MCP. Príklad konfigurácie:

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

   - Zobrazí sa výzva na zadanie koreňového priečinka repozitára GitHub, ktorý možno získať pomocou príkazu, `git rev-parse --show-toplevel`.

## Používanie služby

Služba sprístupňuje prostredníctvom protokolu MCP nasledujúce koncové body API:

- `add(numberA, numberB)`: Sčítanie dvoch čísel
- `subtract(numberA, numberB)`: Odčítanie druhého čísla od prvého
- `multiply(numberA, numberB)`: Násobenie dvoch čísel
- `divide(numberA, numberB)`: Delenie prvého čísla druhým (s kontrolou delenia nulou)
- `is_prime(number)`: Kontrola, či je číslo prvočíslo

## Testovanie pomocou Github Copilot Chat vo VS Code

1. Skúste odoslať požiadavku službe pomocou protokolu MCP. Môžete sa napríklad opýtať:
   - „Sčítaj 5 a 3“
   - „Odčítaj 10 od 4“
   - „Vynásob 6 a 7“
   - „Vydel 8 číslom 2“
   - „Je 37854 prvočíslo?“
2. V Copilote vyberte nástroje nakonfigurovaného servera kalkulačky. Skontrolujte
   podrobnosti volania nástroja a výsledok a overte, že sa nástroj spustil.


## Kontajnerová verzia

Predchádzajúce riešenie je skvelé, ak máte nainštalované .NET SDK a všetky závislosti. Ak však chcete riešenie zdieľať alebo ho spustiť v inom prostredí, môžete použiť kontajnerovú verziu.

1. Spustite Docker a skontrolujte, či je spustený.
1. V termináli prejdite do priečinka `03-GettingStarted\samples\csharp\src` 
1. Ak chcete vytvoriť lokálny obraz Dockeru pre službu kalkulačky, spustite:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Publikovanie obrazu je voliteľné a vyžaduje register a príslušné prístupové oprávnenia.
Lokálny príklad nevyžaduje nahrávanie.

## Používanie verzie Dockeru so staršou konfiguráciou

Nasledujúci `servers` a `envFile` príklad je spravovaný editorom a nie je
natívnou konfiguráciou Copilotu. Ak chcete začať novú reláciu Copilotu, pridajte príkaz
`docker run --rm -i mcp-calculator` pomocou možnosti **MCP: Add Server** namiesto toho.

1. V `.vscode/mcp.json` súbore nahraďte konfiguráciu servera nasledujúcou konfiguráciou:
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
   Príznak `--rm` odstráni kontajner po jeho zastavení a `-i` ponechá
   štandardný vstup otvorený pre správy MCP. Posledný argument je lokálny obraz.

## Testovanie verzie Dockeru

V staršej konfigurácii spravovanej editorom spustite server pomocou jeho akcie
**Start** . V relácii Copilotu namiesto toho použite nakonfigurovaný príkaz.
Potom požiadajte kalkulačku o vykonanie operácie a skontrolujte výsledok nástroja.

## Riešenie problémov

Ak sa server nespustí, skontrolujte cestu k projektu a vybraté .NET SDK.
Pri použití kontajnera overte, či je Docker spustený a či bol lokálny obraz
úspešne zostavený.

## Overte si, čo ste sa naučili

Prečo príkaz Docker používa `-i`? Vďaka nemu zostáva štandardný vstup otvorený pre správy MCP
správy.

## Zhrnutie

Lokálna kalkulačka sprístupňuje cez stdio nástroje na aritmetické operácie a kontrolu prvočísel.

## Čo ďalej

Pokračujte lekciou [o svojom prvom klientovi.](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->