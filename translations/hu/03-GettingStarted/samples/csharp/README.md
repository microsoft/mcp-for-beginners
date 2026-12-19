# Alapszintű MCP-számológép-szolgáltatás

Ez a lecke a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) és a hivatalos C# SDK 2.4.1.

Ez a szolgáltatás alapvető számológép-műveleteket biztosít a Model Context Protocolon keresztül (MCP). Egyszerű példaként szolgál azoknak a kezdőknek, akik az MCP-megvalósításokkal ismerkednek.

További információért lásd a [C# SDK-t](https://github.com/modelcontextprotocol/csharp-sdk)

## Amit megtanulsz

Kapcsolódás egy helyi számológéphez és egy eszközeredmény megtekintése.

## Előfeltételek és automatizált tesztek

Használd a [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (10.0.15-ös futtatókörnyezetet). Egy teljes repository-klónban kövesd [a .NET-tesztelési útmutatót](../../tests/dotnet/README.md) a minta összeállításához, a számtani egységtesztek és egy szigorú `2026-07-28` stdio smoke teszt futtatásához.
Tekintsd át az [első szerverről szóló leckét](../../01-first-server/README.md).

Az SDK kezeli a felderítést, a kérésenkénti metaadatokat és az eredményborítékokat. A smoke teszt minden eszközt meghív, és ellenőrzi, hogy a nullával való osztás eszközhibát ad vissza.

## Funkciók

Ez a számológép-szolgáltatás a következő lehetőségeket kínálja:

1. **Alapvető számtani műveletek**:
   - Két szám összeadása
   - Egy szám kivonása egy másikból
   - Két szám összeszorzása
   - Egy szám elosztása egy másikkal (nullával való osztás ellenőrzésével)

## Konfiguráció

Új Copilot-munkamenethez kövesd a [VS Code-os útmutatót](../../04-vscode/README.md)
egy **Command (stdio)** szerver hozzáadásához. Használd a `dotnet run --project` majd ezt kövesse
az abszolút elérési utat: `03-GettingStarted/samples/csharp/src/calculator.csproj`
a checkoutodban. Ha az elérési út szóközöket tartalmaz, tedd idézőjelek közé.

A következő, szerkesztő által kezelt konfiguráció az elavult Local
harnesshez készült. A bemeneti promptját nem lehet továbbítani a Copilotnak. Mielőtt újra felhasználnád, tekintsd meg a
[konfigurációs hivatkozást](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
.

1. **Régi MCP-szerver konfigurálása**:
   - Nyisd meg a munkaterületedet a VS Code-ban.
   - Hozz létre egy `.vscode/mcp.json` fájlt a munkaterület mappájában az MCP-szerverek konfigurálásához. Példakonfiguráció:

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

   - A rendszer kérni fogja a GitHub-repository gyökérmappáját, amelyet a parancsból kérdezhetsz le, `git rev-parse --show-toplevel`.

## A szolgáltatás használata

A szolgáltatás a következő API-végpontokat teszi elérhetővé az MCP-protokollon keresztül:

- `add(numberA, numberB)`: Két szám összeadása
- `subtract(numberA, numberB)`: A második szám kivonása az elsőből
- `multiply(numberA, numberB)`: Két szám összeszorzása
- `divide(numberA, numberB)`: Az első szám elosztása a másodikkal (nullával való osztás ellenőrzésével)
- `is_prime(number)`: Ellenőrzi, hogy egy szám prímszám-e

## Tesztelés a GitHub Copilot Chat segítségével a VS Code-ban

1. Próbálj kérést küldeni a szolgáltatásnak az MCP-protokoll használatával. Például ezt kérheted:
   - „Add össze az 5-öt és a 3-at”
   - „Vonj ki 10-ből 4-et”
   - „Szorozd össze a 6-ot és a 7-et”
   - „Oszd el a 8-at 2-vel”
   - „A 37854 prímszám?”
2. Válaszd ki a Copilotban a konfigurált számológép-szerver eszközeit. Tekintsd át az
   eszközhívás részleteit és az eredményt, hogy meggyőződj arról, hogy az eszköz lefutott.


## Konténeres változat

Az előző megoldás remekül használható, ha telepítve van a .NET SDK, és minden függőség rendelkezésre áll. Ha azonban meg szeretnéd osztani a megoldást, vagy más környezetben szeretnéd futtatni, használhatod a konténeres változatot.

1. Indítsd el a Dockert, és ellenőrizd, hogy fut-e.
1. Terminálból lépj be a mappába `03-GettingStarted\samples\csharp\src` 
1. A számológép-szolgáltatáshoz tartozó helyi Docker-lemezkép összeállításához futtasd a következőt:
   ```bash
   docker build -t mcp-calculator .
   ``` 

A lemezkép közzététele nem kötelező, és registryt, valamint megfelelő hozzáférést igényel.
A helyi példához nincs szükség feltöltésre.

## A Docker-konténeres változat használata régi konfigurációval

A következő `servers` és `envFile` példa szerkesztő által kezelt, nem natív Copilot-konfiguráció. Új Copilot-munkamenethez add hozzá a parancsot
helyette a natív Copilot-konfigurációban. Új Copilot-munkamenethez add hozzá a parancsot
`docker run --rm -i mcp-calculator` a **MCP: Add Server** lehetőséggel helyette.

1. A `.vscode/mcp.json` fájlban cseréld le a szerverkonfigurációt a következőre:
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
   A `--rm` jelző eltávolítja a konténert leállás után, a `-i` pedig nyitva tartja
   a standard bemenetet az MCP-üzenetek számára. Az utolsó argumentum a helyi lemezkép.

## A Docker-konténeres változat tesztelése

A régi, szerkesztő által kezelt konfigurációban indítsd el a szervert a
**Start** művelettel. Copilot-munkamenetben ehelyett használd a konfigurált parancsot.
Ezután kérd meg a számológépet egy művelet elvégzésére, majd tekintsd meg az eszköz eredményét.

## Hibaelhárítás

Ha a szerver nem indul el, ellenőrizd a projekt elérési útját és a kiválasztott .NET SDK-t.
Konténer használatakor ellenőrizd, hogy fut-e a Docker, és hogy a helyi lemezkép
sikeresen összeállt-e.

## Ellenőrizd, mit tanultál

Miért használja a Docker-parancs a `-i`? Nyitva tartja a standard bemenetet az MCP
üzenetei számára.

## Összefoglalás

A helyi számológép számtani és prímszám-ellenőrző eszközöket tesz elérhetővé stdio-n keresztül.

## Mi következik?

Folytasd a [legelső klienseddel](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->