# Tämän esimerkin suorittaminen

Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä asiakas käyttää suurta kielimallia (LLM) palveluntarjoajalta: se luettelee
MCP-palvelimen työkalut, välittää ne mallille ja kutsuu mallin valitsemaa työkalua.

## Mitä opit

Välitä MCP-työkalujen määritykset mallille ja suorita sen valitsema työkalu.

## Edellytykset

Tarvitset [Node.js](https://nodejs.org/) 26.14.0 LTS -version sekä mallin käyttöönoton palvelussa
Microsoft Foundry (Azure OpenAI). Käytä tuettua Node.js:n LTS-versiota.
Suorita alla olevat komennot tästä hakemistosta. Palveluntarjoajalle lähetettävistä pyynnöistä voi aiheutua kuluja.

## -1- Asenna riippuvuudet

```bash
npm ci
```

## -2- Määritä Microsoft Foundry

Suorita offline-tarkistusta varten `npm test`. Se kääntää esimerkin, jäljittelee localhost-osoitteessa olevaa mallin päätepistettä ja testaa hyväksynnän sekä ei-vuorovaikutteisen hylkäyksen. Tämä
ei varmista, että Microsoft Foundry -käyttöönotto toimii.
Ota Microsoft Foundryssa käyttöön aktiivinen malli, kuten

ja määritä sitten: `gpt-5.1` Aseta samat arvot PowerShellissä seuraavasti:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Korvaa paikkamerkit omilla arvoillasi.

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

on `AZURE_OPENAI_DEPLOYMENT` käyttöönoton nimi, joka voi poiketa mallin nimestä. Älä tallenna avaimia versionhallintaan.
Palveluntarjoaja saa kehotteen ja työkalujen kuvaukset. Käytä ei-arkaluonteisia
esimerkkejä ja tutustu palveluntarjoajasi tietojenkäsittelykäytäntöihin.
-3- Käännä esimerkki

## -4- Suorita asiakas

```bash
npm run build
```

## Asiakas käynnistää palvelimen

```sh
npm run client
```

standardisyötteen kautta ja (`build/index.js`) tulosteen
stdio (ja sulkeutuu, kun se on valmis. Näytössä pitäisi näkyä seuraavan kaltainen tulos:) Jos malli valitsee työkalun, tarkista sen nimi ja argumentit ja kirjoita
hyväksyäksesi `y` sen
. Hylkäys tai ei-vuorovaikutteinen syöte estää toiminnon oletusarvoisesti. Malli voi
vastata valitsematta työkalua.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Tämä esimerkki tulostaa työkalun tuloksen, mutta ei lähetä tulosta takaisin
mallille lopullista vastausta varten. Lokeihin tallentuvat työkalun argumentit ja tulokset, joten käytä
ei-arkaluonteisia syötteitä ja tarkista lokit ennen niiden jakamista.

## Vianmääritys

Jos asiakas ilmoittaa, että `AZURE_OPENAI_ENDPOINT` ja
`AZURE_OPENAI_API_KEY` vaaditaan, määritä molemmat siinä päätteessä, jossa suoritat
asiakkaan. Jos käyttöönottoa ei löydy, tarkista päätepiste ja
`AZURE_OPENAI_DEPLOYMENT` Foundry-käyttöönottoasi vasten.

## Testaa ymmärrystäsi

Todistaako offline-testi, että Foundry-käyttöönotto toimii? Ei. Testi jäljittelee
mallin päätepistettä eikä tarkista pilvipalvelun käyttöoikeuksia.

## Yhteenveto

Malli valitsee työkalun, ja MCP-asiakas suorittaa sen.

## Seuraavaksi

Jatka [käyttämällä VS Codessa olevaa palvelinta](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->