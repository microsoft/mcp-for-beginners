# Katalogin välimuistitus TypeScriptissä

> Tämä oppitunti noudattaa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä [välimuistioppitunnin TypeScript-porttaus](../README.md) tarjoaa saman katalogin käyttämällä
TypeScript-SDK:ta. Sen testit laskevat palvelimelle kussakin
skenaariossa saapuvat pyynnöt
[pyyntömäärätaulukon](../README.md#count-the-requests-that-reach-the-server),
joten suorita ensin Python-oppitunti loppuun.

## Edellytykset ja käyttöönotto

Käytä Node.js-versiota 26.14.0. Tässä hakemistossa:

```powershell
npm ci
npm run build
```

Modulaaristen client-, server- ja core-pakettien versio on lukittu arvoon 2.4.0 ja Zodin versio arvoon
4.6.7, `@types/node` 26.0.0 sekä TypeScriptin versio arvoon 6.0.3.

Arvo `cross-spawn` kiinnittää upstream-version 7.1.1 julkaisukommitin
`f408280b07671b1c24d22c7282259016da80403a`, noudattaen repositorion käytäntöä
paikatun Windows-prosessien käynnistysriippuvuuden osalta. npm tarkistaa
lockfile-tiedoston arkiston eheyden; TLS:n ohitusta ei tarvita.

## Suorita

```powershell
npm run client
```

Asiakas käynnistää palvelimen stdio-yhteyden kautta ja tulostaa, mitä kukin luku palautti.
Kuten Python-oppitunnissa, toistuva vastausnumero tarkoittaa, että asiakas toimitti
luvun välimuististaan:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Todellinen tuloste on jaettu useammalle riville. Kukin raportin luku vaatii kaksi
pyyntöä: ensin `input_required` kierros ja sitten vastausta sisältävä uudelleenyritys.
Kumpaakaan ei tallenneta välimuistiin, joten numerot hyppäävät.

`npm start` tarjoaa saman katalogin stdio-yhteyden kautta mille tahansa MCP-asiakkaalle.

## Tutustu tiedostoihin

| Tiedosto | Kuvaus |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Katalogipalvelin sekä laskuri `RequestLog` jokaisesta palvelimelle saapuvasta pyynnöstä ja prosessin sisäinen Streamable HTTP -päätepiste esimerkin bearer-tokenien takana. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` valtuutuskontekstille `createCatalogClient()`sekä `readWithInput()` MRTR-kierroksille. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) ja [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Yllä oleva stdio-esimerkki. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Yksi testi kutakin pyyntömääräskenaariota kohti. |

Palvelin käyttää matalan tason `Server` koska katalogi hallitsee omia
sivujaan. Se asettaa listavihjeen koko palvelimelle asetuksella `cacheHints` ja palauttaa
`ttlMs` sekä `cacheScope` jokaisella lukukerralla Python-palvelimen tavoin.

`createCatalogClient()` kiinnittää version `2026-07-28`, välittää `cachePartition` ja valinnaisen
jaetun `responseCacheStore`sekä poistaa MRTR:n automaattisen täydennyksen käytöstä.
Seuraavassa osiossa selitetään miksi.

## Miten TypeScript-asiakas käyttää välimuistia

TypeScript-asiakas käyttää oletusarvoisesti välimuistia ja kullakin
asiakkaalla on oma yksityinen muistissa oleva tallennustila. Se eroaa Python-asiakkaasta tavoilla, jotka testit tuovat esiin:

| Toiminta | Python `mcp` 2.3.0 | TypeScript-asiakas 2.4.0 |
| --- | --- | --- |
| Luettelo ilman kohdistinta | Tallentaa välimuistiin vain ensimmäisen sivun. | Käy läpi kaikki sivut ja tallentaa ne välimuistiin yhtenä koosteena ensimmäisen sivun vihjeiden alle. Välimuistin tyhjällä listauskerralla lähetetään tässä kaksi pyyntöä. |
| Luettelo kohdistimen kanssa, myös `""` | Päätyy aina palvelimelle. `-32602` virhe poistaa välimuistista ensimmäisen sivun. | Päätyy aina palvelimelle. `-32602` virhe ei poista mitään välimuistista, joten testi pystyy `cacheMode: 'refresh'` aloittamaan uudelleen. |
| Yksityinen osiointi | `CacheConfig(partition=...)` | Valitsin `cachePartition` . |
| Kello | `CacheConfig(clock=...)` | `Date.now`, luetaan asiakasohjelmaa luotaessa. Testeissä se korvataan jäljitelmällä `Date` ensin. |
| Luettelon muutos tai resurssipäivitys `subscriptions/listen` virrassa | SDK poistaa merkinnän välimuistista automaattisesti. | SDK poistaa merkinnän välimuistista automaattisesti. |
| Tulos, joka saadaan käyttämällä `input_required`, tai esitäytetty uudelleenyritys | Ei koskaan välimuistissa. | `readResource()` tallentaa automaattisesti täydennetyn tapahtumaketjun lopputuloksen välimuistiin pelkän URI:n perusteella ja toimittaa kyseisen merkinnän myöhemmälle esitäytetylle uudelleenyritykselle. |

Määrityksessä sanotaan, että uudelleenyrityksen tuloksia, jotka sisältävät `inputResponses` tai
`requestState` **EI SAA** tallentaa välimuistiin. Siinä sanotaan myös, että asiakkaat **EIVÄT SAA** toimittaa välimuistissa olevaa vastausta
pyyntöön, jonka metodi tai parametrit poikkeavat sen pyynnön metodista tai parametreista, jolla vastaus saatiin. Viimeinen rivi rikkoo molempia sääntöjä. Canary-testi
todistaa sen: esitäytetty
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` uudelleenyritys saa välimuistista tallennetun `json` raportin. `csv` raportin.

Siksi testiasiakas asettaa arvoksi `inputRequired: { autoFulfill: false }`. Sitten
`readResource()` hylkää `input_required` tuloksen, joka sisältää
`UNSUPPORTED_RESULT_TYPE`, ja `readWithInput()` ohjaa jokaisen kierroksen käyttämään
`client.request()`, joka ei koskaan lue vastausvälimuistia eikä kirjoita siihen. Jos
canary alkaa epäonnistua SDK-päivityksen jälkeen, tarkista julkaisutiedot ennen kuin
poistat tämän suojauksen.

Määrityksessä kutakin sivua kuvataan itsenäisesti välimuistiin tallennettavana vastauksena.
Kooste on SDK:n suunnitteluratkaisu; se pysyy tässä turvallisena, koska
palvelin soveltaa samaa `cacheScope` jokaiseen sivuun, kuten määritys
edellyttää.

## Varmista toiminta

```powershell
npm test
```

Odotusarvot: `pass 8` ja `fail 0`. Testit suorittavat palvelimen prosessin sisällä käyttäen
Streamable HTTP:tä mukautetulla `fetch`, joten mikään ei kuuntele porttia. Testi
tunnukset `Bearer local-alice` ja `Bearer local-bob` toimivat seuraavien sijasta:
validoidut tunnistetiedot; ne eivät ole oikeita todennuskeinoja.

Tarkista osaamisesi muuttamalla `cachePartition()` palauttamaan vakioarvon ja suorittamalla
testit uudelleen. Kutsujan vaihtumista testaava testi epäonnistuu, koska Bobille toimitetaan Alicen
välimuistiin tallennettu profiili:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Palauta tiiviste ennen kuin jatkat.

## Lähteiden alkuperä

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` ja
  `ClientResponseCache` julkaistussa `dist` paketissa.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` ja `acceptedContent()`.
- [Välimuistimääritys](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  ja [sivutuksen määritys](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->