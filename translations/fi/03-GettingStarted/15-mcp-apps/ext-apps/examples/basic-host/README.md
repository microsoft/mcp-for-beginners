# Esimerkki: Perusisäntä

Tämä oppitunti on suunnattu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paikallinen referenssi-isäntä, joka muodostaa yhteyden nykyisiin MCP-palvelimiin ja näyttää
työkalujen käyttöliittymät erillisen alkuperän iframe-hiekkalaatikossa. Se ei ole tuotantokäyttöön tarkoitettu
tietoturvaraja mielivaltaisia epäluotettuja sovelluksia varten.

Tätä perusisäntää voidaan myös käyttää MCP Apps -sovellusten testaamiseen paikallisen kehityksen aikana.

## Mitä opit

Yhdistä isäntä paikalliseen sovelluspalvelimeen ja tarkastele, miten se näyttää työkalun käyttöliittymän.

## Edellytykset

Käytä Node.js 26.14.0 LTS:ää ja selainta. Aloita koko tietovaraston kloonista ja
tutustu [MCP Apps -oppituntiin](../../../README.md).

## Keskeiset tiedostot

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) React-isäntä
  työkalun valintaa, parametreja ja iframe-hallintaa varten.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) Ulompi
  iframe-välityspalvelin, jossa on validointi ja kaksisuuntainen viestien välitys.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) Palvelinyhteys,
  työkalukutsut ja AppBridge-määritys.

## Aloittaminen

Suorita `npm test` teeman regressiotarkistusta varten Vitest 4:llä sekä
`npm run build` isäntäsivujen tyypintarkistamiseen ja paketointiin.
Rakenna ja käynnistä ensin [App-palvelin](../../../code/typescript/README.md).
Käynnistä sitten isäntä tästä hakemistosta:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Oletusarvoisesti isäntä muodostaa yhteyden `http://127.0.0.1:3001/mcp` käyttäen lukittua
`2026-07-28` etsintää ilman SSE:tä tai vanhaa vararatkaisua. Molempien isäntäporttien
8080 ja 8081 on oltava vapaina. Palvelimet sitoutuvat vain osoitteeseen `127.0.0.1` ja hylkäävät
luetteloimattomat Host- ja Origin-arvot. Määritä eri MCP-päätepisteet JSON-
taulukossa tiedostossa `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Valitse selaimessa palvelin ja `get-time` työkalu ja valitse sitten **Kutsu
työkalua**. Tarkista palautettu aikaleima ja renderöity käyttöliittymä; aikaleima
vaihtelee.

## Arkkitehtuuri

Tässä esimerkissä käytetään kaksinkertaisen iframe-kehyksen hiekkalaatikkorakennetta käyttöliittymän eristämiseen:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Miksi kaksi iframe-kehystä??**

- Ulompi iframe toimii erillisessä alkuperässä (portissa 8081), mikä estää suoran
  pääsyn isäntään.
- Sisempi iframe vastaanottaa HTML:ää käyttäen `srcdoc` ja sitä rajoitetaan hiekkalaatikon
  määritteillä.
- Viestit kulkevat ulomman iframe-kehyksen kautta, joka validoi ja välittää ne.

Alkuperien erottelu ja hiekkalaatikon rajoitukset vähentävät pääsyä isännän DOMiin.
Tarkista viestien validointi, CSP, sallitut resurssiverkkotunnukset, valtuutus
ja käyttöönottomääritykset ennen kuin luotat ulkoiseen sovellussisältöön.

## Vianmääritys

Jos isäntä ei saa yhteyttä, tarkista, että sovelluspalvelin on käynnissä osoitteessa
`http://127.0.0.1:3001/mcp` ja että portit 8080 ja 8081 ovat vapaina.
Jos käyttöliittymä ei näy, tarkista työkalun tulos ja rakenna sovellus
palvelimen käyttöliittymä uudelleen.

## Tarkista ymmärryksesi

Korvaavatko iframe-rajoitukset sovelluksen tietoturvakontrollien tarkastelun? Eivät.
Tarkista myös viestien validointi, käyttöoikeudet ja käyttöönottoasetukset.

## Yhteenveto

Isäntä muodostaa yhteyden MCP-palvelimeen ja näyttää siihen linkitetyn sovellusresurssin.

## Seuraavaksi

Palaa [MCP Apps -oppituntiin](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->