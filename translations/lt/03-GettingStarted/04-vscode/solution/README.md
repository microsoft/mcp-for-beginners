# VS Code konfigūracijos pavyzdys

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sukonfigūruokite vietinį Copilot serverį programoje VS Code, tada palyginkite
redaktoriaus valdomą konfigūracijos formatą.

## Ko išmoksite

Pridėti stdio serverį ir patikrinti įrankio iškvietimo rezultatą.

## Būtinosios sąlygos

Naudokite VS Code su Copilot ir [pirmuoju TypeScript serveriu](../../01-first-server/solution/typescript/README.md)
sukurtu pilname saugyklos klone.

## Dabartinė Copilot sąranka

Sukurkite [pirmąjį TypeScript serverį](../../01-first-server/solution/typescript/README.md).
Copilot sesijoje paleiskite **MCP: Add Server**, pasirinkite **Command (stdio)**,
ir įveskite `node` po kurio nurodykite absoliutų kelią iki sukurto `build/index.js`.
Pavadinkite jį `hello-mcp` ir pasirinkite **Global** > **Copilot Global**. Paprašykite Copilot
naudoti jo `add` įrankį ir patikrinkite jo rezultatą. Žr. [pamoką](../README.md)
kurioje pateikti visi veiksmai.

## Senosios konfigūracijos pavyzdys

Toliau pateikta konfigūracija yra senesnis redaktoriaus valdomas pavyzdys, skirtas nebenaudojamai
Local aplinkai. Tinkamus įrašus galima perduoti Copilot, tačiau
specialios Local įvesties užklausos .NET pavyzdyje perduoti negalima. Žr.
[konfigūracijos nuorodą](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
prieš pakartotinai ją naudodami.

### Senasis redaktoriaus valdomas mcp.json

Štai failas, kurį galite naudoti kaip pavyzdį, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Nukopijuokite jį į `.vscode` aplanką darbo srityje, kurią atidarote programoje VS Code.

Pakeiskite serverio įrašą pagal poreikį, kad jis nurodytų jūsų serverį, įskaitant visą jo paleidimo komandą. Naudokite absoliutų kelią arba `${workspaceFolder}`: santykinį kelią, pavyzdžiui, `build/index.js` veiks tik tada, jei atidaryta darbo sritis yra paties serverio aplankas.

Aukščiau nurodytame pavyzdiniame faile serverio įrašas atrodo taip. Daroma prielaida, kad atidarėte šią saugyklą kaip darbo sritį, o TypeScript serveris paleidžiamas iš [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), todėl pirmiausia sukurkite tą serverį:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Gali tekti įvesti GitHub saugyklos šakninį katalogą, kurį galima gauti vykdant komandą, `git rev-parse --show-toplevel`.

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
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

node.js įrašas atitinka paleidimą `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. .NET įrašas taip pat veikia su `${workspaceFolder}` vietoj `${input:repository-root}` kai atidarėte saugyklą kaip darbo sritį.

- Pakeiskite šį serverio įrašą atsižvelgdami į serverio failo vietą arba į tai, ko reikia serveriui paleisti, priklausomai nuo pasirinktos vykdymo aplinkos ir serverio vietos.

## Naudokite senosios serverio versijos funkcijas

- Spustelėkite `play` piktogramą, kai pridėsite *mcp.json* į *.vscode* aplanką,

    Atkreipkite dėmesį, kaip pasikeičia įrankių piktograma ir padidėja galimų įrankių skaičius. Įrankių piktograma yra tiesiai virš GitHub Copilot pokalbio lauko.

## Įrankio paleidimas senojoje sąsajoje

- Pokalbio lange įveskite užklausą, atitinkančią jūsų įrankio aprašą. Pavyzdžiui, norėdami iškviesti įrankį, `add` įveskite ką nors panašaus į „add 3 to 20“.

    Virš pokalbio teksto lauko turėtumėte matyti rodomą įrankį, kurį galėsite pasirinkti ir paleisti, kaip parodyta šiame paveikslėlyje:

    ![Ankstesnė pokalbio sąsaja, kurioje prašoma patvirtinti įrankio „add“ paleidimą.](../../../../../translated_images/lt/vscode-agent.d5a0e0b897331060.webp)

    Pasirinkus įrankį turėtų būti pateiktas skaitinis rezultatas „23“, jei užklausa buvo tokia, kaip minėta anksčiau.

## Trikčių šalinimas

Jei Copilot negali paleisti serverio, patikrinkite, ar serveris sukurtas ir ar
sukonfigūruotas absoliutus kelias nurodo į `build/index.js`.

## Pasitikrinkite, ar supratote

Ką reiškia `${workspaceFolder}` redaktoriaus valdomame pavyzdyje? Tai yra
aplankas, kurį atidarėte programoje VS Code, todėl serverio kelias turi būti santykinis šio
aplanko atžvilgiu. Savosios Copilot konfigūracijos formatas kitoks.

## Santrauka

Dabartinėje Copilot sąrankoje ir senojoje redaktoriaus valdomoje konfigūracijoje serveris registruojamas skirtingais
formatais.

## Kas toliau

Tęskite nagrinėdami [stdio transportą](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->