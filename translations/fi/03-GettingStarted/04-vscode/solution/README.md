# VS Code -määritysesimerkki

Tämä oppitunti käsittelee [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Määritä paikallinen palvelin Copilotille VS Codessa ja vertaa sitten vanhaa
editorin hallinnoimaa määritysmuotoa.

## Mitä opit

Lisää stdio-palvelin ja tarkista työkalukutsun tulos.

## Edellytykset

Käytä VS Codea Copilotin ja [TypeScriptin ensimmäinen palvelin](../../01-first-server/solution/typescript/README.md)
kanssa, joka on rakennettu koko repositoriokloonissa.

## Nykyinen Copilot-määritys

Rakenna [TypeScriptin ensimmäinen palvelin](../../01-first-server/solution/typescript/README.md).
Suorita Copilot-istunnossa **MCP: Add Server**, valitse **Command (stdio)**,
ja anna `node` ja sen jälkeen rakennetun palvelimen absoluuttinen polku `build/index.js`.
Nimeä se `hello-mcp` ja valitse **Global** > **Copilot Global**. Pyydä Copilotia
käyttämään sen `add` työkalua ja tarkista työkalun tulos. Katso [oppitunti](../README.md)
kaikki vaiheet.

## Vanhan määrityksen esimerkki

Alla oleva määritys on vanhempi editorin hallinnoima esimerkki vanhentuneelle
Local harnessille. Sopivat merkinnät voidaan välittää Copilotille, mutta
.NET-esimerkin Local-kohtainen syötekehote ei. Katso
[määritysviite](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ennen määrityksen uudelleenkäyttöä.

### Vanha editorin hallinnoima mcp.json

Tässä on viitetiedostona käytettävä tiedosto, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Kopioi se `.vscode` kansioon siinä työtilassa, jonka avaat VS Codessa.

Muuta palvelinmerkintää tarvittaessa niin, että se osoittaa palvelimeesi, mukaan lukien sen suorittamiseen tarvittava täydellinen komento. Käytä absoluuttista polkua tai jotakin seuraavista `${workspaceFolder}`suhteellista polkua, kuten `build/index.js` toimii vain, kun avaamasi työtila on itse palvelimen kansio.

Edellä mainitussa esimerkkitiedostossa palvelinmerkintä näyttää tältä. Oletuksena on, että avasit tämän repositorion työtilana ja käynnistät TypeScript-palvelimen hakemistosta [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), joten käännä palvelin ensin:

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

Saatat joutua antamaan GitHub-repositorion juuren, jonka voi hakea komennolla, `git rev-parse --show-toplevel`.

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

node.js-merkintä vastaa komennon suorittamista `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`.NET-merkintä toimii myös arvon `${workspaceFolder}` sijasta `${input:repository-root}` kun avasit repositorion työtilana.

- Muuta tätä palvelinmerkintää sen mukaan, missä palvelintiedostosi sijaitsee tai mitä palvelimen käynnistäminen edellyttää valitsemastasi suoritusympäristöstä ja palvelimen sijainnista riippuen.

## Vanhan palvelimen ominaisuuksien käyttäminen

- Napsauta `play` -kuvaketta, kun olet lisännyt *mcp.json* tiedoston *.vscode* kansioon,

    Huomaa, että työkalukuvake muuttuu ja käytettävissä olevien työkalujen määrä kasvaa. Työkalukuvake sijaitsee GitHub Copilotin chat-kentän yläpuolella.

## Työkalun suorittaminen vanhassa käyttöliittymässä

- Kirjoita chat-ikkunaan kehote, joka vastaa työkalusi kuvausta. Voit esimerkiksi käynnistää työkalun `add` kirjoittamalla esimerkiksi "add 3 to 20".

    Chat-tekstikentän yläpuolelle pitäisi ilmestyä työkalu, jonka voit valita suoritettavaksi, kuten tässä kuvassa:

    ![Aiempi chat-käyttöliittymä, jossa pyydetään hyväksyntää add-työkalun suorittamiseen.](../../../../../translated_images/fi/vscode-agent.d5a0e0b897331060.webp)

    Työkalun valitseminen tuottaa numeerisen tuloksen "23", jos kehotteesi oli aiemmin mainitsemamme kaltainen.

## Vianmääritys

Jos Copilot ei pysty käynnistämään palvelinta, tarkista, että palvelin on rakennettu ja että
määritetty absoluuttinen polku osoittaa kohteeseen `build/index.js`.

## Tarkista ymmärryksesi

Mihin `${workspaceFolder}` viittaa editorin hallinnoimassa esimerkissä? Se on
VS Codessa avaamasi kansio, joten palvelimen polun on oltava suhteessa kyseiseen
kansioon. Copilotin natiivimääritys käyttää eri muotoa.

## Yhteenveto

Nykyinen Copilot-määritys ja vanha editorin hallinnoima määritys käyttävät eri
muotoja palvelimen rekisteröintiin.

## Seuraavaksi

Jatka [stdio-siirtotavasta](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->