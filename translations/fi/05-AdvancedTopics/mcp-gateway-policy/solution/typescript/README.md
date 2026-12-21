# Yhdyskäytävän käytäntö TypeScriptissä

> Tämä oppitunti perustuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä [Python-fixture](../python/README.md) käyttää modulaarista
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` sekä
`@modelcontextprotocol/server`). Siinä on vain testit, ei läpikäyntiä
komentoskriptiä. Lue [oppitunnin yleiskatsaus](../../README.md) ensin.

## Esivaatimukset ja asetukset

Käytä Node.js 26.14.0:aa. Tässä hakemistossa:

```powershell
npm ci
```

`npm ci` asentaa tiedostossa määritetyt tarkat versiot `package-lock.json`. SDK-paketit
on lukittu versioon 2.4.0. Laboratoriossa käytetään myös `jose` labratunnisteiden allekirjoittamiseen ja tarkistamiseen
sekä `zod` työkalun syöteskeemoihin.

## Varmista

```powershell
npm test
npm run build
```

Odotuksena on 27 läpäistyä testiä: yhteenveto näyttää `tests 27`, `pass 27`ja
`fail 0`. `npm run build`
tarkistaa lähteet ja testit tiukassa tilassa ja kirjoittaa `dist/`.

Testit eivät käytä verkkoa. Vain yhdyskäytävä kuuntelee loopback-porttia, jonka
käyttöjärjestelmä valitsee. Yhdyskäytävä kutsuu MCP-palvelinta ja tarjoajan tynkäpalvelua
prosessin sisällä, joten tällä portilla ei ole erillistä palvelimen tai tarjoajan kuuntelijaa.

| Testiryhmä | Kriteeri |
| --- | --- |
| "reititysotsakkeiden on vastattava sisältöä" | `Mcp-Method`, `Mcp-Name`, ja protokollaversion on vastattava sisältöä; `tools/list` ilman `Mcp-Name` läpäisee. |
| "Mcp-Param-Region vastaa huomautettua alueargumenttia" | SDK-asiakas peilaa `Region`; virheelliset huomautukset ja otsakkeen/sisältöä vastaamattomuudet hylätään. |
| "valtuutus perustuu tunnisteeseen, ei koskaan otsakkeisiin" | Myöntäjän, kohdeyleisön ja vanhenemisajan virheet (401) ovat erillisiä käyttöoikeusaluevirheistä (403); henkilöllisyys määräytyy vain tunnisteesta. |
| "korotettu valtuutus" | Haaste, suostumus, käyttöoikeusalueiden yhdistelmä, yksi uusintayritys, kieltäytyminen, rajatut uusintayritykset ja RFC 9207 `iss`. |
| "W3C-jäljityskonteksti kulkee MCP-hypyn yli" | Sama jäljitystunnus, uudet span-tunnukset, säilytetty `tracestate`, ja poistettu arkaluonteinen baggage. |
| "pudonnut vastaus yritetään uudelleen ilman toista sivuvaikutusta" | Uusi pyyntötunnus samalla toimintotunnisteella tekee yhden varauksen. |

Oppitunnin [Varmista toiminta](../../README.md#verify-the-behavior) taulukko
yhdistää kunkin testin nimen kriteeriinsä.

## Tiedostot

| Tiedosto | Sisältö |
| --- | --- |
| `src/gateway.ts` | Käytäntöyhdyskäytävä, `startStack()`, ja pudonneen vastauksen vikatilanne. |
| `src/mcpParams.ts` | `x-mcp-header` skannaus, `Mcp-Param-*` koodaus ja otsakkeen/sisällön tarkistus. |
| `src/server.ts` | `McpServer` sekä `get_forecast` ja `book_slot`, idempotentti `BookingStore`, ja `ProviderStub`. |
| `src/client.ts` | `HostClient`: otsakkeiden peilaus, rajattu korotettu valtuutus, jäljityskonteksti ja turvalliset uusintayritykset. |
| `src/tokens.ts` | Laboratorion tunnisteiden myöntäjä: HS256-tunnisteet, käyttöoikeushierarkia, suostumus ja koodinvaihto käyttäen `iss`. |
| `src/tracing.ts` | W3C `traceparent` jäsentäminen, baggage-suodatus ja muistinsisäinen span-loki. |
| `test/gateway.test.ts` | 27 `node:test` testit suoritetaan komennolla `tsx`. |

## Erot Python-fixtureen verrattuna

- TypeScript SDK 2.4.0 kirjaa varoituksen virheellisestä `x-mcp-header`
  huomautuksesta ja rekisteröi silti työkalun. Python heittää `InvalidSignature`.
  Siksi `src/mcpParams.ts` skannaa huomautukset itse, ja yhdyskäytävä käyttää tätä
  skannausta.
- SDK pitää reititysotsakkeiden tarkistukset sisäisinä, joten `src/gateway.ts` tarkistaa
  `Mcp-Method`, `Mcp-Name`, ja protokollaversion itse.
- Vain Python-testit kattavat `resources/read` URI-tarkistuksen, `Origin`
  sekä GET-pyyntöjen hylkäykset ja tuoreella avaimella tehtävän kaksoisvarauksen esittelyn. The
  TypeScript-yhdyskäytävä hylkää myös `Origin` otsakkeet ja muut kuin POST-pyynnöt, mutta
  mikään TypeScript-testi ei testaa näitä polkuja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->