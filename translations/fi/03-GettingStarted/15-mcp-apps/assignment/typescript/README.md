# Kivi-paperi-sakset-sovelluksen tehtävä

Tämä oppitunti perustuu määrityksen versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä on stdio-aloitusprojekti, ei joukko tiedostoja, jotka kopioidaan toisen projektin päälle.

## Mitä opit

Laajennat MCP Appin työkalutuloksen esitystapaa.

## Edellytykset

Kertaa [MCP Apps -oppitunti](../../README.md) ja käytä Node.js 26.14.0 LTS:ää
koko repositorion kloonilla.

## Rakenna ja suorita

Tästä hakemistosta:

```sh
cd my-app
npm ci
npm run build
```

Hakemistosta `my-app`, määritä moderni MCP Apps -yhteensopiva isäntä käynnistämään palvelin
komennolla `node --import tsx main.ts`, tai käynnistä palvelin ja kutsu sitä Inspectorilla:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Tulos ilmoittaa voiton, häviön tai tasapelin; palvelimen valinta on satunnainen.
Isäntä tai Inspector käynnistää palvelimen standardisyötteen ja -tulosteen kautta
(stdio), joten älä käynnistä erillistä `npm start` tätä yhteyttä varten.

## Laajenna sovellusta

Työkalu `play-rps` linkittää mukana toimitettuun `ui://get-time/mcp-app.html` resurssiin.
Laajenna tuloksen esitystapaa tiedostossa `src/mcp-app.ts`, ja rakenna se uudelleen. Käytä
[täydellistä HTTP-esimerkkiä](../../code/typescript/README.md) yhdistääksesi
mukana toimitettuun selainisäntään sen sijaan, että määrittäisit työpöydän stdio-isännän.

## Vianmääritys

Jos käyttöliittymäresurssi ei lataudu, rakenna se uudelleen hakemistosta `my-app` HTML:n luomiseksi.
Jos Inspectorin asennus rekisteristäsi ei onnistu, katso
[lähdekoodista koottava vaihtoehto](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Tarkista, mitä opit

Sisältääkö tämä stdio-aloitusprojekti selainisännän? Ei. Käytä linkitettyä HTTP-
esimerkkiä ja sen isäntää selaimella testaamiseen.

## Yhteenveto

Isäntä renderöi sovellusresurssin, johon `play-rps` työkalu linkittää.

## Seuraavaksi

Vertaa tekemiäsi muutoksia [täydelliseen HTTP-esimerkkiin](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->