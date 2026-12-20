# Pagrindinės skaičiuoklės MCP paslauga

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ir oficialiajam C# SDK 2.4.1.

Ši paslauga teikia pagrindines skaičiuoklės operacijas per Model Context Protocol (MCP). Ji sukurta kaip paprastas pavyzdys pradedantiesiems, norintiems išmokti kurti MCP realizacijas.

Daugiau informacijos rasite [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Ko išmoksite

Prijungti pagrindinę programą prie vietinės skaičiuoklės ir peržiūrėti įrankio rezultatą.

## Būtinosios sąlygos ir automatiniai testai

Naudokite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (vykdymo aplinką 10.0.15). Išsamiai nukopijavę saugyklą, vadovaukitės [.NET testavimo instrukcijomis](../../tests/dotnet/README.md) ir sukurkite pavyzdį bei paleiskite aritmetikos vienetų testus ir griežtą `2026-07-28` stdio dūmų testą.
Peržiūrėkite [pirmosios serverio pamoką](../../01-first-server/README.md).

SDK pasirūpina aptikimu, kiekvienos užklausos metaduomenimis ir rezultatų apvalkalais. Dūmų testas iškviečia kiekvieną įrankį ir patikrina, ar dalijant iš nulio grąžinama įrankio klaida.

## Funkcijos

Ši skaičiuoklės paslauga teikia šias galimybes:

1. **Pagrindinės aritmetinės operacijos**:
   - Dviejų skaičių sudėtis
   - Vieno skaičiaus atimtis iš kito
   - Dviejų skaičių daugyba
   - Vieno skaičiaus dalyba iš kito (su dalybos iš nulio patikra)

## Konfigūracija

Norėdami pradėti naują Copilot seansą, vadovaukitės [VS Code pamoka](../../04-vscode/README.md)
ir pridėkite **Command (stdio)** serverį. Naudokite `dotnet run --project` po kurio nurodykite
absoliutų kelią iki `03-GettingStarted/samples/csharp/src/calculator.csproj`
savo saugyklos kataloge. Jei kelyje yra tarpų, jį įrašykite kabutėse.

Toliau pateikta redaktoriaus valdoma konfigūracija skirta pasenusiai Local
aplinkai. Jos įvesties užklausos negalima persiųsti į Copilot. Prieš naudojant ją iš naujo, žr.
[konfigūracijos nuorodą](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
.

1. **Konfigūruokite seną MCP serverį**:
   - Atidarykite savo darbo sritį VS Code.
   - Sukurkite `.vscode/mcp.json` failą darbo srities aplanke, kad sukonfigūruotumėte MCP serverius. Konfigūracijos pavyzdys:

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

   - Jūsų bus paprašyta įvesti GitHub saugyklos šakninį katalogą, kurį galima gauti naudojant komandą, `git rev-parse --show-toplevel`.

## Paslaugos naudojimas

Paslauga per MCP protokolą pateikia šiuos API galinius taškus:

- `add(numberA, numberB)`: sudėti du skaičius
- `subtract(numberA, numberB)`: atimti antrąjį skaičių iš pirmojo
- `multiply(numberA, numberB)`: padauginti du skaičius
- `divide(numberA, numberB)`: padalyti pirmąjį skaičių iš antrojo (su patikra, ar daliklis nėra nulis)
- `is_prime(number)`: patikrinti, ar skaičius yra pirminis

## Testavimas naudojant Github Copilot Chat programoje VS Code

1. Pabandykite pateikti užklausą paslaugai naudodami MCP protokolą. Pavyzdžiui, galite paprašyti:
   - „Sudėkite 5 ir 3“
   - „Iš 4 atimkite 10“
   - „Padauginkite 6 iš 7“
   - „Padalykite 8 iš 2“
   - „Ar 37854 yra pirminis skaičius?“
2. Pasirinkite Copilot sukonfigūruoto skaičiuoklės serverio įrankius. Peržiūrėkite
   įrankio iškvietimo informaciją ir rezultatą, kad įsitikintumėte, jog įrankis buvo paleistas.


## Konteinerizuota versija

Ankstesnis sprendimas puikiai tinka, kai įdiegtas .NET SDK ir paruoštos visos priklausomybės. Tačiau jei norite bendrinti sprendimą arba paleisti jį kitoje aplinkoje, galite naudoti konteinerizuotą versiją.

1. Paleiskite Docker ir įsitikinkite, kad jis veikia.
1. Terminale pereikite į aplanką `03-GettingStarted\samples\csharp\src` 
1. Norėdami sukurti vietinį skaičiuoklės paslaugos Docker atvaizdą, paleiskite:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Atvaizdo publikavimas nėra privalomas; tam reikia registro ir atitinkamos prieigos.
Vietiniame pavyzdyje įkelti atvaizdo nereikia.

## Konteinerizuotos versijos naudojimas su sena konfigūracija

Toliau pateiktas `servers` ir `envFile` pavyzdys valdomas redaktoriaus ir nėra
savaiminė Copilot konfigūracija. Norėdami pradėti naują Copilot seansą, pridėkite komandą
`docker run --rm -i mcp-calculator` naudodami **MCP: Add Server** vietoj jos.

1. Faile `.vscode/mcp.json` pakeiskite serverio konfigūraciją šia:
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
   Vėliavėlė `--rm` pašalina konteinerį jam sustojus, o `-i` palieka
   standartinę įvestį atvirą MCP pranešimams. Paskutinis argumentas yra vietinis atvaizdas.

## Konteinerizuotos versijos testavimas

Senoje redaktoriaus valdomoje konfigūracijoje paleiskite serverį naudodami jo
**Start** veiksmą. Copilot seanse naudokite sukonfigūruotą komandą.
Tada paprašykite skaičiuoklės atlikti operaciją ir peržiūrėkite įrankio rezultatą.

## Trikčių šalinimas

Jei serveris nepasileidžia, patikrinkite projekto kelią ir pasirinktą .NET SDK.
Jei naudojate konteinerį, įsitikinkite, kad Docker veikia ir vietinis atvaizdas
buvo sėkmingai sukurtas.

## Pasitikrinkite, ar supratote

Kodėl Docker komandoje naudojama `-i`? Taip standartinė įvestis paliekama atvira MCP
pranešimams.

## Santrauka

Vietinė skaičiuoklė per stdio teikia aritmetikos ir pirminių skaičių tikrinimo įrankius.

## Kas toliau

Tęskite nuo [pirmojo kliento](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->