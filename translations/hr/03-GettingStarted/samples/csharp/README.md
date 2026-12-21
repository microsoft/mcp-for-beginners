# Osnovna usluga MCP kalkulatora

Ova je lekcija namijenjena za [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) uz službeni C# SDK 2.4.1.

Ova usluga pruža osnovne operacije kalkulatora putem protokola Model Context Protocol (MCP). Osmišljena je kao jednostavan primjer za početnike koji uče o implementacijama MCP-a.

Za više informacija pogledajte [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Što ćete naučiti

Povezati host s lokalnim kalkulatorom i pregledati rezultat alata.

## Preduvjeti i automatizirani testovi

Upotrijebite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). U potpunom klonu repozitorija slijedite [upute za .NET testove](../../tests/dotnet/README.md) kako biste izgradili primjer i pokrenuli jedinične aritmetičke testove te strogi `2026-07-28` test provjere rada preko stdio sučelja.
Pogledajte [lekciju o prvom poslužitelju](../../01-first-server/README.md).

SDK upravlja otkrivanjem, metapodacima po zahtjevu i omotnicama rezultata. Test provjere rada poziva svaki alat i provjerava da dijeljenje s nulom vraća pogrešku alata.

## Značajke

Ova usluga kalkulatora nudi sljedeće mogućnosti:

1. **Osnovne aritmetičke operacije**:
   - Zbrajanje dvaju brojeva
   - Oduzimanje jednog broja od drugoga
   - Množenje dvaju brojeva
   - Dijeljenje jednog broja drugim (uz provjeru dijeljenja nulom)

## Konfiguracija

Za novu sesiju Copilota slijedite [lekciju za VS Code](../../04-vscode/README.md)
da biste dodali **naredbeni (stdio)** poslužitelj. Upotrijebite `dotnet run --project` nakon čega slijedi
apsolutna putanja do `03-GettingStarted/samples/csharp/src/calculator.csproj`
u vašoj radnoj kopiji. Stavite putanju u navodnike ako sadrži razmake.

Sljedeća konfiguracija kojom upravlja uređivač namijenjena je zastarjelom lokalnom
harnessu. Njegov se ulazni prompt ne može proslijediti Copilotu. Pogledajte
[referencu za konfiguraciju](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
prije ponovne upotrebe.

1. **Konfigurirajte naslijeđeni MCP poslužitelj**:
   - Otvorite svoj radni prostor u VS Codeu.
   - Izradite datoteku `.vscode/mcp.json` u mapi radnog prostora da biste konfigurirali MCP poslužitelje. Primjer konfiguracije:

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

   - Od vas će se zatražiti korijenska mapa GitHub repozitorija, koju možete dohvatiti naredbom `git rev-parse --show-toplevel`.

## Korištenje usluge

Usluga putem MCP protokola izlaže sljedeće krajnje točke API-ja:

- `add(numberA, numberB)`: Zbrajanje dvaju brojeva
- `subtract(numberA, numberB)`: Oduzimanje drugog broja od prvoga
- `multiply(numberA, numberB)`: Množenje dvaju brojeva
- `divide(numberA, numberB)`: Dijeljenje prvog broja drugim (uz provjeru dijeljenja nulom)
- `is_prime(number)`: Provjera je li broj prost

## Testiranje uz Github Copilot Chat u VS Codeu

1. Pokušajte poslati zahtjev usluzi putem MCP protokola. Na primjer, možete zatražiti:
   - „Zbroji 5 i 3”
   - „Oduzmi 10 od 4”
   - „Pomnoži 6 i 7”
   - „Podijeli 8 s 2”
   - „Je li 37854 prost broj?”
2. Odaberite alate konfiguriranog poslužitelja kalkulatora u Copilotu. Pregledajte
   pojedinosti poziva alata i rezultat kako biste potvrdili da je alat pokrenut.


## Verzija u spremniku

Prethodno je rješenje odlično kada imate instaliran .NET SDK i sve su ovisnosti dostupne. Međutim, ako želite dijeliti rješenje ili ga pokrenuti u drugom okruženju, možete upotrijebiti verziju u spremniku.

1. Pokrenite Docker i provjerite radi li.
1. U terminalu prijeđite u mapu `03-GettingStarted\samples\csharp\src` 
1. Da biste izgradili lokalnu Dockerovu sliku za uslugu kalkulatora, pokrenite:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Objavljivanje slike nije obavezno i zahtijeva registar te odgovarajuće ovlasti.
Za lokalni primjer nije potrebno učitavanje.

## Korištenje verzije u Dockeru s naslijeđenom konfiguracijom

Sljedeći `servers` i `envFile` primjer je konfiguracija kojom upravlja uređivač i nije izvorna Copilotova konfiguracija. Za novu sesiju Copilota dodajte naredbu
u konfiguraciji
`docker run --rm -i mcp-calculator` pomoću **MCP: Add Server** umjesto toga.

1. U datoteci `.vscode/mcp.json` zamijenite konfiguraciju poslužitelja sljedećim sadržajem:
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
   Oznaka `--rm` uklanja spremnik nakon zaustavljanja, a `-i` zadržava
   standardni ulaz otvorenim za MCP poruke. Posljednji je argument lokalna slika.

## Testiranje verzije u Dockeru

U naslijeđenoj konfiguraciji kojom upravlja uređivač pokrenite poslužitelj njegovom
**radnjom Pokreni** . U sesiji Copilota upotrijebite konfiguriranu naredbu.
Zatim zatražite od kalkulatora da izvrši neku operaciju i pregledajte rezultat alata.

## Rješavanje problema

Ako se poslužitelj ne pokrene, provjerite putanju projekta i odabrani .NET SDK.
Za opciju sa spremnikom provjerite radi li Docker i je li lokalna slika
uspješno izgrađena.

## Provjerite svoje razumijevanje

Zašto Dockerova naredba upotrebljava `-i`? Time se standardni ulaz ostavlja otvorenim za MCP
poruke.

## Sažetak

Lokalni kalkulator putem stdio sučelja izlaže alate za aritmetičke operacije i provjeru prostih brojeva.

## Što slijedi

Nastavite s lekcijom [o svom prvom klijentu](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->