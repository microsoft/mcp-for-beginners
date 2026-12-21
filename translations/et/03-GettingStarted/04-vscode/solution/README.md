# VS Code'i konfiguratsiooni näide

See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Seadista VS Code'is Copiloti jaoks kohalik server ja võrdle seejärel pärandredaktori hallatavat
konfiguratsioonivormingut.

## Mida õpid

Lisa stdio-server ja kontrolli tööriistakutse tulemust.

## Eeltingimused

Kasuta VS Code'i koos Copilotiga ja [TypeScripti esimest serverit](../../01-first-server/solution/typescript/README.md)
täielikus repositooriumi kloonis.

## Praegune Copiloti seadistus

Koosta [TypeScripti esimene server](../../01-first-server/solution/typescript/README.md).
Copiloti seansis käivita **MCP: Add Server**, vali **Command (stdio)**,
ja sisesta `node` ning seejärel ehitatud faili absoluutne tee `build/index.js`.
Pane sellele nimeks `hello-mcp` ja vali **Global** > **Copilot Global**. Palu Copilotil
kasutada selle `add` tööriista ja kontrolli tööriista tulemust. Vaata [õppetundi](../README.md)
täielike juhiste saamiseks.

## Pärandkonfiguratsiooni näide

Allolev konfiguratsioon on vanem redaktori hallatav näide iganenud
Locali käituskeskkonna jaoks. Sobivad kirjed saab Copilotile edasi anda, kuid
.NET-i näite Locali-spetsiifilist sisendviipa ei saa. Vaata
[konfiguratsiooni juhendit](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
enne selle taaskasutamist.

### Pärandredaktori hallatav mcp.json

Siin on fail, mida saad kasutada viitena, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Kopeeri see `.vscode` VS Code'is avatava tööruumi kausta.

Muuda serverikirjet vastavalt vajadusele, et see osutaks sinu serverile, sh serveri käivitamise täielik käsk. Kasuta absoluutset teed või `${workspaceFolder}`: suhtelist teed, näiteks `build/index.js` mis töötab ainult siis, kui avatud tööruum on serveri enda kaust.

Eespool viidatud näitefailis näeb serverikirje välja selline. Eeldatakse, et avasid selle repositooriumi tööruumina ning TypeScripti server käivitatakse kaustast [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), seega koosta see server kõigepealt:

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

Võimalik, et pead sisestama GitHubi repositooriumi juurkausta, mille saab käsu abil hankida, `git rev-parse --show-toplevel`.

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

Node.js-i kirje vastab käsu käivitamisele `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`.NET-i kirje töötab ka koos `${workspaceFolder}` asemel `${input:repository-root}` kui avasid repositooriumi tööruumina.

- Muuda seda serverikirjet vastavalt sellele, kus sinu serverifail asub, või sellele, mida serveri käivitamiseks vajad, olenevalt valitud käituskeskkonnast ja serveri asukohast.

## Pärandserveri funktsioonide kasutamine

- Klõpsa `play` ikoonil, kui oled lisanud *mcp.json* kausta *.vscode* kausta,

    Pane tähele, kuidas tööriistaikoon muutub, kui saadaolevate tööriistade arv suureneb. Tööriistaikoon asub GitHub Copilotis vestlusvälja kohal.

## Tööriista käivitamine pärandliideses

- Sisesta vestlusaknasse viip, mis vastab sinu tööriista kirjeldusele. Näiteks tööriista käivitamiseks `add` sisesta midagi sellist nagu „lisa 3 arvule 20”.

    Vestluse tekstikasti kohale peaks ilmuma tööriist, mille saad käivitamiseks valida, nagu siin näidatud:

    ![Varasem vestlusliides, kus küsitakse luba liitmistööriista käivitamiseks.](../../../../../translated_images/et/vscode-agent.d5a0e0b897331060.webp)

    Tööriista valimine peaks andma arvulise tulemuse „23”, kui kasutasid eespool mainitud viipa.

## Tõrkeotsing

Kui Copilot ei saa serverit käivitada, kontrolli, kas server on koostatud ja kas
konfigureeritud absoluutne tee osutab `build/index.js`.

## Kontrolli arusaamist

Millele viitab `${workspaceFolder}` redaktori hallatavas näites? See on
kaust, mille avasid VS Code'is, seega peab serveri tee olema selle
kausta suhtes suhteline. Copiloti algupärane konfiguratsioon kasutab teistsugust vormingut.

## Kokkuvõte

Praegune Copiloti seadistus ja pärandredaktori hallatav konfiguratsioon kasutavad serveri registreerimiseks erinevaid
vorminguid.

## Järgmiseks

Jätka [stdio-edastusega](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->