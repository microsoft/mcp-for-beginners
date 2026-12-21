# Virheenkorjaus MCP Inspectorilla

Tässä oppitunnissa käytetään versiota [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Aloittelija. **Arvioitu kesto:** 30–45 minuuttia, käyttöönottoaika pois lukien.
**Edellytys:** [Ensimmäinen palvelimesi](../01-first-server/README.md) ja
[Streamable HTTP](../06-http-streaming/README.md).

**Oppimispolku:** [Edellinen: Streamable HTTP](../06-http-streaming/README.md) |
[Seuraava: MCP:n tietoturva](../../02-Security/README.md).

> [!NOTE]
> Tämän oppaan verkkoyhteysesimerkeissä käytetään **Streamable HTTP** siirtotapaa
> (`--transport http`) ja palvelimen `/mcp` päätepistettä. Vanhempi HTTP+SSE
> siirtotavan (`/sse` päätepiste) poistettiin käytöstä MCP-määrityksen versiossa `2025-03-26`; käytä
> `--transport sse` vain sellaisten vanhojen palvelimien testaamiseen, joita ei ole vielä siirretty uuteen versioon.

Työkalu **MCP Inspector** on olennainen virheenkorjaustyökalu, jonka avulla voit testata MCP-palvelimiasi vuorovaikutteisesti ja selvittää niiden ongelmia ilman täysimittaista tekoälyisäntäsovellusta. Ajattele sitä MCP:n Postmanina: se tarjoaa visuaalisen käyttöliittymän pyyntöjen lähettämiseen, vastausten tarkasteluun ja palvelimen toiminnan ymmärtämiseen.

## Mitä opit

Yhdistämään Inspectorin palvelimeen, tarkastelemaan sen työkaluja ja vastauksia sekä käyttämään virheiden
tietoja pyyntöjen ongelmien selvittämiseen.

## Miksi käyttää MCP Inspectoria?

MCP-palvelimia rakentaessasi kohtaat usein seuraavanlaisia haasteita:

- **"Onko palvelimeni ylipäätään käynnissä?"** – Inspector näyttää yhteyden tilan
- **"Onko työkaluni rekisteröity oikein?"** – Inspector luettelee kaikki käytettävissä olevat työkalut
- **"Millainen vastausmuoto on?"** – Inspector näyttää täydet JSON-vastaukset
- **"Miksi tämä työkalu ei toimi?"** – Inspector näyttää yksityiskohtaiset virheilmoitukset

## Edellytykset

- Node.js 26.14.0 LTS (käytetään komentorivitarkistuksiin)
- npm (sisältyy Node.js:ään)
- Testattava MCP-palvelin (katso [Moduuli 3.1 – Ensimmäinen palvelin](../01-first-server/README.md))

## Asennus

Inspector 2.17.0:aan vaikuttaa [ylätason tietoturvatiedote](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Käytä sen sijaan korjattua versiota 2.18.0.

Nämä komennot edellyttävät, että Inspector 2.18.0 on saatavilla npm-rekisteristäsi.
Jos rekisteri ei löydä tätä versiota, käytä
[lähdekoodista kääntämisen ohjeita](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pelkän CLI:n vaihtoehtona sen sijaan, että käyttäisit vanhempaa versiota.

### Vaihtoehto 1: Suorita npx:llä (Suositeltu nopeaan testaukseen)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Vaihtoehto 2: Asenna yleisesti

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Vaihtoehto 3: Lisää projektiisi

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Lisää kohteeseen `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Yhdistäminen palvelimeen

Valitse protokollan aikakausi **moderni** käyttöliittymässä. CLI-komentojen on sisällettävä
`--protocol-era modern`; tilapäisen kohteen oletus voi olla vanha protokolla.
Yllä oleva lähdekoodista kääntämisen vaihtoehto koskee CLI:tä, ei verkkokäyttöliittymää.

Kattavan paikallisen esimerkin saat seuraamalla opasta
[TypeScriptin ensimmäisestä palvelimesta](../01-first-server/solution/typescript/README.md):
asenna ja käännä se ja käytä sitten Inspectorin CLI-komentoa `add`
työkalun luettelemiseen. Alla olevissa komennoissa käytetään palvelimen paikkamerkkipolkuja; korvaa ne
oman palvelimesi poluilla.

### stdio-palvelimet (Paikallinen prosessi)

Palvelimille, jotka viestivät vakiosyötteen ja/-tulosteen kautta:

Inspector käynnistää palvelimen minimaalisessa ympäristössä, joten komentotulkin muuttujia
ei välitetä automaattisesti. Käytä `-e` vain ei-arkaluonteisille arvoille.
Jos palvelin tarvitsee tunnistetietoja, käytä ympäristöösi
sopivaa suojattua tunnistetietojen hallintamekanismia sen sijaan, että lisäisit salaisuuksia argumentteihin.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Komentoargumentit voivat näkyä prosessiluetteloissa ja komentotulkin historiassa. Älä
lisää komentoriville oikeita tunnistetietoja.

### Streamable HTTP -palvelimet (Verkko)

HTTP-palveluina toimiville palvelimille:

1. Käynnistä palvelin ensin:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Käynnistä Inspector ja muodosta yhteys:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspectorin käyttöliittymän yleiskatsaus

Seuraava käsitteellinen kaavio havainnollistaa Inspector-istuntoa; se ei ole
tarkka kuvakaappaus nykyisestä käyttöliittymästä:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Työkalujen testaaminen

### Käytettävissä olevien työkalujen luetteleminen

Syöteskeema kuvaa työkalun hyväksymiä parametreja.

1. Napsauta välilehteä **Työkalut** -välilehteä
2. Inspector kutsuu automaattisesti `tools/list`
3. Näet kaikki rekisteröidyt työkalut sekä niiden:
   - työkalun nimen
   - kuvauksen
   - syöteskeeman (parametrit)

### Työkalun kutsuminen

1. Valitse työkalu luettelosta
2. Täytä lomakkeeseen vaaditut parametrit
3. Napsauta **Suorita työkalu**
4. Tarkastele vastausta tulospaneelissa

**Esimerkki: laskurityökalun testaaminen**

Tämä on havainnollistava tulos; tarkka teksti riippuu palvelimesta.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Työkalujen virheiden selvittäminen

Kun työkalu epäonnistuu, Inspector näyttää:

Seuraava on havainnollistava protokollavirhe. Jotkin työkalujen virheet palauttavat sen sijaan
työkalutuloksen, jossa on `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Yleisiä virhekoodeja:
| Koodi | Merkitys |
|------|---------|
| -32700 | Jäsennysvirhe (virheellinen JSON) |
| -32600 | Virheellinen pyyntö |
| -32601 | Menetelmää ei löydy |
| -32602 | Virheelliset parametrit |
| -32603 | Sisäinen virhe |

---

## Resurssien testaaminen

### Resurssien luetteleminen

URI yksilöi resurssin; sen MIME-tyyppi kuvaa sisällön lajia, jota se
palauttaa, kuten `application/json`.

1. Napsauta välilehteä **Resurssit** -välilehteä
2. Inspector kutsuu `resources/list`
3. Näet:
   - resurssien URI:t
   - nimet ja kuvaukset
   - MIME-tyypit

### Resurssin lukeminen

1. Valitse resurssi
2. Napsauta **Lue resurssi**
3. Tarkastele palautettua sisältöä

**Havainnollistava tulos:** Palvelimesi resurssi ja sisältö ovat erilaisia.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Kehotteiden testaaminen

### Kehotteiden luetteleminen

1. Napsauta välilehteä **Kehotteet** -välilehteä
2. Inspector kutsuu `prompts/list`
3. Tarkastele käytettävissä olevia kehotepohjia

### Kehotteen hakeminen

1. Valitse kehote
2. Täytä tarvittavat argumentit
3. Napsauta **Hae kehote**
4. Tarkastele muodostettuja kehoteviestejä

---

## Viestilokin analysointi

Viestiloki näyttää MCP-protokollan viestit. `2026-07-28` ei vaadi
`initialize` kättelyä, eikä mitään pyyntöä tarvitse lähettää ensin. Jokaisen palvelimen TÄYTYY
toteuttaa `server/discover`; asiakas VOI kutsua sitä tai VOI lähettää ensin tavallisen
pyynnön, sillä jokainen pyyntö sisältää oman versionsa ja ominaisuutensa
-kentässä `_meta`.

Alla olevat kaksi viestijälkeä ovat **esimerkkejä kahdesta kelvollisesta järjestyksestä**, eivät sääntö
jota Inspector tai mikään muukaan asiakas noudattaa. Ne on lyhennetty: niistä on luettavuuden vuoksi jätetty pois
pakolliset pyyntömetatiedot ja sisältö. Käytä täydellistä
[manuaalista HTTP-esimerkkiä](../08-testing/README.md#manual-testing) raakoihin pyyntöihin.

**Esimerkki A: tämä asiakas tekee ensin löydön.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Esimerkki B: tämä asiakas ohittaa löydön.** `tools/list` on ensimmäinen moderni
pyyntö, ja se onnistuu:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Jaettu `first-request-without-discovery` vaihe yhteisessä
[3.17:n viestijäljessä](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) tarkistaa
esimerkin B oikealla palvelimella. Suorita se komennolla
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Mitä kannattaa tarkkailla

- **Pyyntö/Vastaus-parit**: Jokaisella `→` pitäisi olla vastaava `←`
- **Virheilmoitukset**: Etsi `"error"` vastauksista
- **Ajoitus**: Suuret viiveet voivat viitata suorituskykyongelmiin
- **Protokollaversio**: Jokaisen pyynnön `_meta` ilmoittaa palvelimen tukeman version `supportedVersions`; tukematon versio palauttaa virheen `-32022`

---

## VS Code -integrointi

Voit suorittaa Inspectorin suoraan VS Codesta:

### launch.json-tiedoston käyttäminen

Avaa käännetty [TypeScriptin ensimmäisen palvelimen esimerkki](../01-first-server/solution/typescript/README.md)
VS Code -työtilaksi. Seuraavat määritykset käyttävät sen
`build/index.js`; käännä esimerkki ensin.

Luo ensin uusi satunnainen `MCP_INSPECTOR_API_TOKEN` ympäristömuuttujaan
jota käytetään VS Coden käynnistämiseen. Esimerkiksi komentotulkissa, jossa Node.js on käytettävissä:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Käynnistä VS Code tästä ympäristöstä, jotta sen tehtävät ja käynnistysmääritys
perivät saman arvon. Älä jaa tunnusta.

Lisää kohteeseen `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Tehtävien käyttäminen

Lisää kohteeseen `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

Tehtävä ja selain käyttävät samaa ympäristöstä saatavaa tunnusta. Tehtävä poistaa
Inspectorin oman selainikkunan käytöstä; sen `endsPattern` odottaa verkkopalvelun
valmiusviestiä. Pidä tunnus ja paikallinen URL-osoite yksityisinä.

---

## Yleisiä virheenkorjaustilanteita

### Tilanne 1: palvelin ei muodosta yhteyttä

**Oireet:** Inspector näyttää tilan ”Yhteys katkaistu” tai jää jumiin tilaan ”Yhdistetään...”.

**Tarkistuslista:**
1. ✅ Onko palvelimen komento oikein?
2. ✅ Onko kaikki riippuvuudet asennettu?
3. ✅ Onko palvelimen polku absoluuttinen vai suhteessa nykyiseen hakemistoon?
4. ✅ Onko tarvittavat ympäristömuuttujat asetettu?

**Virheenkorjauksen vaiheet:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Tilanne 2: työkaluja ei näy

**Oireet:** Työkalut-välilehden luettelo on tyhjä

**Mahdollisia syitä:**
1. Työkaluja ei rekisteröity palvelimen alustuksen yhteydessä
2. Palvelin kaatui käynnistymisen jälkeen
3. `tools/list` -käsittelijä palauttaa tyhjän taulukon

**Virheenkorjauksen vaiheet:**
1. Tarkista viestilokista `tools/list` vastaus
2. Lisää lokitusta työkalujen rekisteröintikoodiin
3. Varmista, että `@mcp.tool()` dekoraattorit ovat mukana (Pythonissa)

### Tilanne 3: työkalu palauttaa virheen

**Oireet:** Työkalukutsu palauttaa virhevastauksen

**Virheen selvittäminen:**
1. Lue virheilmoitus huolellisesti
2. Tarkista, että parametrien tyypit vastaavat skeemaa
3. Lisää try/-lohkoon catch, joka näyttää yksityiskohtaiset virheilmoitukset
4. Tarkista pinon jäljet palvelimen lokeista

**Esimerkki parannetusta virheenkäsittelystä:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Tilanne 4: resurssin sisältö on tyhjä

**Oireet:** Resurssi palautetaan, mutta sen sisältö on tyhjä tai null

**Tarkistuslista:**
1. ✅ Tiedostopolku tai URI on oikein
2. ✅ Palvelimella on oikeus lukea resurssia
3. ✅ Resurssin sisältö palautetaan oikein

---

## Inspectorin lisäominaisuudet

### Mukautetut otsakkeet (HTTP ja SSE)

Näissä komennoissa käytetään tunnuksen paikkamerkkiä. Älä välitä oikeita tunnistetietoja
komentorivillä, missä muut prosessit tai komentotulkin historia voivat paljastaa ne.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Inspectorin virheiden pinon jäljet

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (tai `DEBUG`) saa Inspectorin tulostamaan täydet pinon jäljet virheen yhteydessä. Voit tarkistaa palvelimen toiminnan katsomalla sen stderr-tulostetta, jonka Inspector näyttää verkkokäyttöliittymässä, sekä historiapaneelin viestejä.

### Istuntojen tallentaminen

Inspector voi viedä viestilokeja myöhempää analysointia varten:
1. Napsauta **Vie loki** viestipaneelissa
2. Tallenna JSON-tiedosto
3. Poista lokista ennen sen jakamista tunnistetiedot, tunnukset, henkilötiedot ja muut
   arkaluonteiset tiedot.

---

## Parhaat käytännöt

1. **Testaa varhain ja usein** – Käytä Inspectoria kehityksen aikana, älä vasta ongelmien ilmetessä
2. **Aloita yksinkertaisesti** – Testaa perusyhteys ennen monimutkaisia työkalukutsuja
3. **Tarkista skeema** – Monet virheet johtuvat parametrien tyyppien yhteensopimattomuudesta
4. **Lue virheilmoitukset** – MCP-virheet ovat yleensä kuvaavia
5. **Pidä Inspector auki** – Se auttaa havaitsemaan ongelmat kehityksen aikana

---

## Yhteenveto

Inspector auttaa löytämään palvelimen ominaisuuksia ja kutsumaan niitä sekä tutkimaan
vastauksia. Käytä tämän oppitunnin esimerkeissä modernia protokollatilaa.

## Testaa ymmärrystäsi

1. Mitä Inspector näyttää, kun luettelet työkalut?
2. Todistaako onnistunut paikallinen työkalukutsu, että etäkäyttöönotto on turvallinen?

Työkaluluettelo kuvaa palvelimen käytettävissä olevia työkaluja. Onnistunut kutsu auttaa
tarkistamaan toimintaa, mutta se ei osoita etäkäyttöönottoa turvalliseksi.

## Mitä seuraavaksi

Jatka aiheeseen [MCP:n tietoturva](../../02-Security/README.md). Käy sitten läpi
[yksinkertainen todennus](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), ja
[Microsoft Entra -tietoturva](../../05-AdvancedTopics/mcp-security-entra/README.md).
Palaa sen jälkeen aiheisiin [testaus](../08-testing/README.md) ja
[käyttöönotto](../09-deployment/README.md).

---

## Lisäresurssit

- [MCP Inspectorin GitHub-arkisto](https://github.com/modelcontextprotocol/inspector)
- [MCP-määritys – Protokollaviestit](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 -määritys](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->