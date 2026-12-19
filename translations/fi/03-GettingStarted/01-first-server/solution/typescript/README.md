# Tämän esimerkin suorittaminen

Tässä oppitunnissa käytetään määritystä [MCP-spesifikaatio 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Mitä opit

Käynnistämään palvelimen ja tarkastelemaan sen työkaluja, resursseja ja kehotetta.

## Edellytykset

Tarvitset [Node.js](https://nodejs.org/) 26.14.0 LTS:n, joka sisältää `npm` ja `npx`. Käytä tuettua LTS-versiota.
Tämä esimerkki liittyy oppaaseen [ensimmäinen palvelimesi](../../README.md). Se sisältää
yhteenlaskutyökalun, tervehdysresurssin ja koodintarkistuskehotteen. Suorita komennot
alla tästä hakemistosta.

## Käsitteet

Työkalu suorittaa toiminnon, resurssi tarjoaa tietoja ja kehote tarjoaa
uudelleenkäytettävän viestin. Stdio siirtää MCP-viestit prosessin standardi-
syötteen ja -tulosteen kautta.

## -1- Asenna riippuvuudet

```bash
npm ci
```

## -2- Rakenna esimerkki

```bash
npm run build
```

Tämä kääntää `src/index.ts` muotoon `build/index.js`.

## -3- Suorita esimerkki

```bash
npm start
```

Palvelin käyttää stdio-siirtotapaa, joten se ei tulosta mitään vaan odottaa asiakkaan yhteyttä stdin-syötteessä. Pysäytä se painamalla `Ctrl+C` .

## -4- Testaa esimerkkiä

Vaiheen 3 palvelimen ei tarvitse olla käynnissä: Inspector käynnistää oman kopionsa palvelimesta. Suorita seuraava komento:

```bash
npm run inspector
```

Tämän pitäisi käynnistää verkkopalvelin, jossa on visuaalinen käyttöliittymä esimerkin testaamiseen.

Kun palvelin on yhdistetty:

- kokeile työkalujen luettelointia ja suorita `add`, argumenteilla 2 ja 4 tuloksena pitäisi näkyä 6.
- siirry resursseihin ja resurssimalleihin ja valitse `greeting`, kirjoita nimi, niin näet tervehdyksen, jossa on antamasi nimi.
- siirry kehotteisiin ja valitse `review-code`, kirjoita koodia, niin näet kehotteen, jossa pyydetään tarkistamaan se.

### Testaus CLI-tilassa

Suorittamasi Inspector on Node.js-sovellus. Voit käynnistää sen myös CLI-tilassa suorittamalla seuraavan komennon:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Tämä luettelee palvelimen työkalut. Tulosteessa on `add` työkalu, jonka numeeriset
`a` ja `b` syötteet ovat seuraavanlaiset; lisätietoja voi näkyä:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Kutsu työkalua kirjoittamalla:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Palautettu teksti sisältää `3`, kuten seuraavassa; lisätietoja
voi näkyä:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Lue tervehdysresurssi kirjoittamalla:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Palautettu sisältö sisältää tervehdyksen, joka on seuraavanlainen; lisäksi
voi näkyä metatietoja:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Lue lisää [MCP Inspectorista](https://github.com/modelcontextprotocol/inspector).

## Vianmääritys

Jos npm-rekisteristä ei löydy Inspector 2.18.0 -versiota, käytä
[lähdekoodista kääntämisen ohjeita](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
rakentaaksesi sen CLI-version sen sijaan. Lähdekoodista käännetty CLI on erillinen verkkokäyttöliittymästä.

## Testaa ymmärrystäsi

Pitääkö Inspectorin käyttää vaiheen 3 palvelinta? Ei. Inspector
käynnistää oman palvelimensa.

## Yhteenveto

Palvelin tarjoaa työkalun, resurssimallin ja kehotteen stdio-yhteyden kautta.

## Seuraavaksi

Jatka oppaaseen [ensimmäinen asiakkaasi](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->