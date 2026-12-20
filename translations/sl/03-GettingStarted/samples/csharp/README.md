# Osnovna storitev MCP kalkulatorja

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) z uradnim kompletom SDK za C# SDK 2.4.1.

Ta storitev ponuja osnovne operacije kalkulatorja prek protokola Model Context Protocol (MCP). Zasnovana je kot preprost primer za začetnike, ki se učijo o implementacijah MCP.

Za več informacij glejte [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Kaj se boste naučili

Povezati gostitelja z lokalnim kalkulatorjem in pregledati rezultat orodja.

## Predpogoji in samodejni testi

Uporabite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (izvajalno okolje 10.0.15). V celotnem klonu repozitorija upoštevajte [navodila za testiranje .NET](../../tests/dotnet/README.md) za gradnjo vzorca in izvajanje aritmetičnih enotskih testov ter strogega `2026-07-28` preizkusa stdio.
Oglejte si [lekcijo o prvem strežniku](../../01-first-server/README.md).

SDK poskrbi za odkrivanje, metapodatke za posamezne zahteve in ovojnice rezultatov. Preizkus stdio pokliče vsa orodja in preveri, ali deljenje z nič vrne napako orodja.

## Funkcije

Ta storitev kalkulatorja ponuja naslednje zmogljivosti:

1. **Osnovne aritmetične operacije**:
   - Seštevanje dveh števil
   - Odštevanje enega števila od drugega
   - Množenje dveh števil
   - Deljenje enega števila z drugim (s preverjanjem deljenja z nič)

## Konfiguracija

Za novo sejo Copilota upoštevajte [lekcijo za VS Code](../../04-vscode/README.md)
za dodajanje **Command (stdio)** strežnika. Uporabite `dotnet run --project` čemur naj sledi
absolutna pot do `03-GettingStarted/samples/csharp/src/calculator.csproj`
v vašem delovnem izvodu. Pot postavite v narekovaje, če vsebuje presledke.

Naslednja konfiguracija, ki jo upravlja urejevalnik, je namenjena zastarelemu lokalnemu
ogrodju. Njegovega vhodnega poziva ni mogoče posredovati Copilotu. Oglejte si
[referenco konfiguracije](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pred ponovno uporabo.

1. **Konfigurirajte podedovani strežnik MCP**:
   - Odprite delovni prostor v VS Code.
   - Ustvarite `.vscode/mcp.json` datoteko v mapi delovnega prostora za konfiguracijo strežnikov MCP. Primer konfiguracije:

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

   - Pozvani boste, da vnesete korensko mapo GitHubovega repozitorija, ki jo lahko pridobite z ukazom, `git rev-parse --show-toplevel`.

## Uporaba storitve

Storitev prek protokola MCP ponuja naslednje končne točke API-ja:

- `add(numberA, numberB)`: Sešteje dve števili
- `subtract(numberA, numberB)`: Odšteje drugo število od prvega
- `multiply(numberA, numberB)`: Pomnoži dve števili
- `divide(numberA, numberB)`: Deli prvo število z drugim (s preverjanjem deljenja z nič)
- `is_prime(number)`: Preveri, ali je število praštevilo

## Preizkus z Github Copilot Chat v VS Code

1. Poskusite poslati zahtevo storitvi prek protokola MCP. Lahko na primer vprašate:
   - »Seštej 5 in 3«
   - »Odštej 10 od 4«
   - »Pomnoži 6 in 7«
   - »Deli 8 z 2«
   - »Ali je 37854 praštevilo?«
2. V Copilotu izberite orodja konfiguriranega strežnika kalkulatorja. Preglejte
   podrobnosti klica orodja in rezultat ter preverite, ali se je orodje zagnalo.


## Različica v vsebniku

Prejšnja rešitev je odlična, če imate nameščen SDK za .NET in so na voljo vse odvisnosti. Če pa želite rešitev deliti ali jo zagnati v drugem okolju, lahko uporabite različico v vsebniku.

1. Zaženite Docker in se prepričajte, da deluje.
1. V terminalu se pomaknite v mapo `03-GettingStarted\samples\csharp\src` 
1. Za izdelavo lokalne Dockerjeve slike za storitev kalkulatorja zaženite:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Objava slike ni obvezna in zahteva register ter ustrezen dostop.
Lokalni primer ne zahteva prenosa.

## Uporaba različice v Dockerju s podedovano konfiguracijo

Naslednji `servers` in `envFile` primer upravlja urejevalnik in ni
izvorna konfiguracija Copilota. Za novo sejo Copilota dodajte ukaz
`docker run --rm -i mcp-calculator` z uporabo **MCP: Add Server** namesto tega.

1. V `.vscode/mcp.json` datoteki zamenjajte konfiguracijo strežnika z naslednjo:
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
   Zastavica `--rm` odstrani vsebnik po njegovem zaustavljanju, zastavica `-i` pa ohrani
   standardni vhod odprt za sporočila MCP. Zadnji argument je lokalna slika.

## Preizkus različice v Dockerju

V podedovani konfiguraciji, ki jo upravlja urejevalnik, zaženite strežnik z njegovim dejanjem
**Zaženi** . V seji Copilota namesto tega uporabite konfigurirani ukaz.
Nato prosite kalkulator, naj izvede operacijo, in preglejte rezultat orodja.

## Odpravljanje težav

Če se strežnik ne zažene, preverite pot projekta in izbrani SDK za .NET.
Pri uporabi vsebnika preverite, ali Docker deluje in ali je bila lokalna slika
uspešno izdelana.

## Preverite svoje razumevanje

Zakaj ukaz Docker uporablja `-i`? S tem ohrani standardni vhod odprt za sporočila MCP
.

## Povzetek

Lokalni kalkulator prek stdio ponuja orodja za aritmetiko in preverjanje praštevil.

## Kaj sledi

Nadaljujte z [vašim prvim odjemalcem](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->