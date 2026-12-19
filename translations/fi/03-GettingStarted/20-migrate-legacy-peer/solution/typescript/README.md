# Vanhan vertaisen harjoitus TypeScriptissä

> Tämä oppitunti käsittelee [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä on TypeScript-versio oppitunnin vanhan vertaisen/uuden vertaisen harjoituksesta.
Yhdistät virallisen TypeScript-asiakasohjelman samoihin jäädytettyihin vertaisiin, joita
[Python-ratkaisu](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) käyttää, ja todistat verkkoliikenteestä, mikä protokollaversio
oli käytössä. Testit näyttävät, missä SDK 2.4.0 palautuu versioon 2025-11-25, missä
se kieltäytyy yhteydestä ja miten hiljainen versioon palautuminen voidaan estää.

Lue ensin [oppitunti](../../README.md) ja
[TypeScript-siirtymäkortti](../../cards/typescript.md) . Niissä selitetään
säännöt, jotka tämä testikokoelma tarkistaa.

## Tarvittavat asiat

- Node.js 26.14.0.
- Python 3.10 tai uudempi asennettuna `PATH` nimellä `python`. Vertaispalvelimet käyttävät vain
  Pythonin vakiokirjastoa, joten niille ei tarvitse asentaa mitään. Jos
  tulkkisi nimi on `python3`, määritä `PYTHON=python3` ennen testien
  suorittamista.

Asiakasohjelman versio on `@modelcontextprotocol/client` lukittu versioon 2.4.0. TypeScriptin versio on
lukittu versioon 6.0.3 ja `@types/node` versioon 26.0.0. Ohituksella `cross-spawn` lukitaan
alkuperäisen 7.1.1-julkaisun commit `f408280b07671b1c24d22c7282259016da80403a`,
, käyttäen samaa arkiston käytäntöä kuin [tilattoman ytimen ratkaisu](../../../17-stateless-core/solution/typescript/README.md)
. npm tarkistaa lukitustiedoston arkiston eheyden.

## Testien suorittaminen

Suorita tästä kansiosta:

```powershell
npm ci
npm run build
npm test
```

Odota tulokseksi `tests 30`, `pass 30` ja `fail 0` alle 15 sekunnissa. Kukin testi
käynnistää oman vertaisprosessinsa ja pysäyttää sen testin päättyessä.

## Testikokoelman toiminta

Testit eivät sisällä MCP-palvelinta. Ne käynnistävät Python-vertaiset tiedostosta
`../python` käyttäen `python <peer>.py`:

| Vertainen | Kuvaus |
| --- | --- |
| `auth_error_peer.py` | Tiukka 2026-07-28-stdio-palvelin. `get_forecast` vaatii `WEATHER_TOKEN=let-me-in`, tai palauttaa `-32010`. Se vastaa `initialize` käyttäen `-32022`. |
| `legacy_peer.py` | Jäädytetty 2025-11-25-stdio-palvelin. `--discover-error` valitsee, miten se vastaa `server/discover`. |
| `broken_peer.py` | Kuollut vertainen, joka on hiljaa tai kirjoittaa roskaa. |
| `http_peer.py` | Jäädytetty 2025-11-25 Streamable HTTP -palvelin, joka vastaa `server/discover` tilakoodilla 400, 401 tai 403. |

Kohteen apurit `src` hoitavat kokeilun tehtävät:

- `trace.ts` tallentaa jokaisen JSON-RPC-viestin stdio-yhteydestä (`recordTransport`) tai
  HTTP-yhteydestä (`recordingFetch`). `proveRevision()` päättelee pelkästä jäljityksestä
  käytetyn version. `requireModern()` heittää poikkeuksen `SilentDowngradeError` ellei
  jäljityksessä näy onnistunutta `server/discover` ja jokaisen myöhemmän pyynnön mukana ole
  arvoa `2026-07-28` kohdassa `_meta`. Käytä sitä CI-tarkistuksena.
- `peers.ts` käynnistää vertaiset. `InPlaceStdioClientTransport` on tyhjä
  luokan `StdioClientTransport`. SDK 2.4.0 suorittaa stdio-koettimen lyhytikäisessä rinnakkaisprosessissa vain perusluokassa, joten aliluokka pitää
  koettimen istunnon prosessissa, jossa jäljitys voi havaita sen.
  koettimen istunnon prosessissa, jossa jäljitys voi havaita sen.
- `outcomes.ts` ilmoittaa `unsupported` jos vertainen ei ilmoita
  ominaisuutta tai luettele työkalua lähettämättä pyyntöä. Se ilmoittaa
  `failed` jos pyyntö lähetettiin ja epäonnistui.
- `policy.ts` sisältää kokeilun käyttöoikeussäännön, joka kuvataan kohdassa
  [SDK:n havaittu toiminta](#observed-sdk-behavior).

## Mitä kukin testi todistaa

Testien nimet näkyvät muodossa `suite > test`.

| Testi | Mitä se todistaa | Sääntö |
| --- | --- | --- |
| 2026-07-28-vertaispalvelin automaattitilassa > havaitsee version 2026-07-28, ei koskaan lähetä initialize-pyyntöä ja saa skeeman mukaista rakenteista sisältöä | `mode: 'auto'` antaa `getProtocolEra() === 'modern'` ja `2026-07-28`. Jäljitys on `server/discover`, `tools/list`, `tools/call`, jokaisen pyynnön mukana kulkee `2026-07-28` kohdassa `_meta`, ja `requireModern()` onnistuu. | stdio: kahden aikakauden asiakasohjelma "**TULISI** koettimella `server/discover` ennen minkään muun pyynnön lähettämistä" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 2026-07-28-vertaispalvelin automaattitilassa > käyttää koetinta rinnakkaisprosessissa perusluokan StdioClientTransport-luokan kanssa, joten istunnon jäljitys ei voi todistaa aikakautta | Perusluokan `StdioClientTransport`kanssa istunnon jäljitys alkaa kohdasta `tools/list`, joten `proveRevision()` sanoo `unproven` ja `requireModern()` heittää poikkeuksen, vaikka `getProtocolEra()` sanoo `modern`. | Käytäntö: todista aikakausi tallentamastasi verkkoliikenteestä |
| 2025-11-25-vertaispalvelin automaattitilassa > palautuu initialize-pyyntöön, kun palvelimen discover/saa virheeksi method-not-found, invalid-params, toteutusmääritteisen virheen tai tyhjän tuloksen (neljän testin) | `-32601`, `-32602`, `-32000` ja tyhjän tuloksen tapauksessa kaikki palautuvat versioon `initialize` kohdassa `2025-11-25`. Kutsu toimii silti, ja `requireModern()` heittää poikkeuksen. | stdio: "Palautumisen **EI TULISI** perustua yhteen tiettyyn virhekoodiin" |
| 2025-11-25-vertaispalvelin automaattitilassa > näyttää initialize-pyynnön mutta ei koetinta, kun perusluokan StdioClientTransport suorittaa koettimen rinnakkaisprosessissa | Rinnakkaiskoettimen kanssa istunnon jäljitys näyttää `initialize` ja `notifications/initialized` mutta ei `server/discover`. | Kuten edellä, käytäntö |
| hiljainen palautuminen epäonnistuu > kiinnitystila kieltäytyy 2025-11-25-vertaispalvelimesta ennen initialize-pyyntöä | `{ pin: '2026-07-28' }` hylkää koodilla `SdkError` koodi `EraNegotiationFailed`. Vain `server/discover` lähetettiin. | [Versiointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): uusi asiakasohjelma vanhaa palvelinta vasten: "stdio-yhteydessä asiakasohjelmien **TULISI** lähettää ensin `server/discover` jotta virhe havaitaan deterministisesti" |
| hiljainen palautuminen epäonnistuu > kiinnitystila ei rinnakkaiskoettimen kanssa koskaan käynnistä istunnon omaa prosessia | Rinnakkaiskoettimen kanssa kiinnitystila epäonnistuu ennen kuin istunnon prosessi lähettää mitään. | Versiointi, kuten edellä |
| hiljainen palautuminen epäonnistuu > oletustila käyttää versiota 2025-11-25 ilman koetinta, ja jäljityksen tarkistus havaitsee sen | Oletustila (`'legacy'`) lähettää ensin `initialize` yhdistää versioon `2025-11-25`, ja kutsu toimii. Vain `requireModern()` huomaa tämän. | Käytäntö: kokeilun jäljityksen tarkistus |
| hiljainen palautuminen epäonnistuu > oletustila epäonnistuu selvästi vain 2026-07-28-versiota tukevan vertaispalvelimen kanssa | Tiukka vertainen kieltäytyy `initialize` koodilla `UnsupportedProtocolVersionError` (`-32022`) ja `supported: ['2026-07-28']`, joten `connect()` hylkää yhteyden. | [Versiointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): vanha asiakasohjelma uutta palvelinta vasten epäonnistuu, ja virhekoodi on toteutusmääritteinen. Vain uusia versioita tukeva palvelin "**TULISI** ilmoittaa tukemansa protokollaversiot virheessä, jonka se palauttaa `initialize` pyynnöstä" |
| vertaisesta, joka ei koskaan vastaa koettimeen > tulee stdio-yhteydessä vanha 500 ms:n koetinaikakatkaisun jälkeen automaattitilassa | Jos vastausta ei tule ajassa `probe.timeoutMs` , yhteys palautuu versioon `initialize`. | stdio: "ei vastaa kohtuullisessa ajassa: palvelin on vanha" |
| vertaisesta, joka ei koskaan vastaa koettimeen > epäonnistuu kiinnitystilassa palautumisen sijaan | Sama hiljaisuus hylätään koodilla `EraNegotiationFailed` kiinnitystilassa. | Versiointi, kuten edellä: epäonnistu deterministisesti |
| vertaisesta, joka ei koskaan vastaa koettimeen > epäonnistuu aikarajan sisällä, kun vertainen on kuollut (hiljainen tai kirjoittaa roskaa) | Kuollut vertainen hylätään koodilla `SdkError` koodi `RequestTimeout` koetin- ja pyyntöaikakatkaisujen puitteissa. Jäljitys pysyy `unproven`. | Käytäntö: rajaa jokainen odotus |
| todennus ei koskaan valitse versiota Streamable HTTP:n kautta > 401 koettimeen hylkää yhteyden muodostamisen() eikä initialize-pyyntöä lähetetä koskaan | 401 hylätään koodilla `SdkHttpError` koodi `ClientHttpAuthentication`, tilakoodi 401. Ainoa HTTP-vaihto on koetin. | Käytäntö: 401 ja 403 johtuvat [valtuutuksesta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), eivät versioinnista |
| todennus ei koskaan valitse versiota Streamable HTTP:n kautta > 403, jossa on insufficient_scope välittyy InsufficientScopeError-virheenä eikä initialize-pyyntöä lähetetä koskaan | 403, jossa on `WWW-Authenticate: Bearer error="insufficient_scope"` hylätään koodilla `InsufficientScopeError`, joka ei ole `SdkError`. Ei `initialize`. | Kuten edellä |
| todennus ei koskaan valitse versiota Streamable HTTP:n kautta > pelkkä 403 koettimeen hylätään virheellä ClientHttpForbidden | 403 ilman kyseistä otsaketta hylätään koodilla `SdkHttpError` koodi `ClientHttpForbidden`. Testi vastaa koettimeen paikallisella `fetch` sijaispalvelimella. | Kuten edellä |
| katkos ei ole näyttöä versiosta Streamable HTTP:n kautta > 500 koettimeen hylätään virheellä EraNegotiationFailed | 500 hylätään koodilla `SdkHttpError` koodi `EraNegotiationFailed`, tilakoodi 500. Käyttää sijaispalvelinta. | Käytäntö: katkos ei ole näyttöä versiosta |
| katkos ei ole näyttöä versiosta Streamable HTTP:n kautta > jos vastausta ei tule koettimen aikakatkaisun aikana, pyyntö hylätään virheellä RequestTimeout | Jumiin jäänyt koetin hylätään koodilla `SdkError` koodi `RequestTimeout` HTTP-yhteydessä. Palautumista ei tapahdu. Käyttää sijaispalvelinta. | Kuten edellä |
| koettimen tyhjä 400-vastaus > palautuu versioon 2025-11-25 automaattitilassa | Tyhjä 400-vastaus palautuu versioon `initialize`, minkä jälkeen `tools/list` ja `tools/call` toimivat. | Streamable HTTP: 400-vastauksen kohdalla asiakkaan "**TULISI** tarkastella vastausrunkoa"; tyhjä runko tarkoittaa "palauta versioon `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| koettimen tyhjä 400-vastaus > epäonnistuu kiinnitystilassa palautumisen sijaan | Sama 400-vastaus hylätään koodilla `EraNegotiationFailed` kiinnitystilassa. | Kuten edellä |
| ei-tuettu ei tarkoita epäonnistunutta > ilmoittaa puuttuvan ominaisuuden ja puuttuvan työkalun ei-tuetuiksi lähettämättä niitä | `resources` ja `get_alerts` ovat `unsupported`. Kumpaakaan `resources/list` eikä `tools/call` lähetetä. | Käytäntö: ei-tuettu ja epäonnistunut vaativat eri korjaukset |
| käyttöoikeusvirhe on epäonnistuminen, ei syy palautua > estetty tools/kutsu epäonnistuu, ja istunto pysyy versiossa 2026-07-28 | `-32010` kohdassa `tools/call` on `failed`, versio pysyy `modern`, eikä `initialize` lähetetä. Tunnisteen kanssa kutsu `ok`. | Käytäntö: korjaa tunnistetiedot, älä koskaan palauta versiota |
| käyttöoikeusvirhe on epäonnistuminen, ei syy palautua > SDK 2.4.0:n automaattitila tulkitsee estetyn stdio-koettimen vanhaksi palvelimeksi ja lähettää initialize-pyynnön | Käytettäessä `--guard-discover`, koetin saa vastaukseksi `-32010`, ja `'auto'` lähettää pyynnön silti. Tallentaa SDK:n toiminnan. `initialize` Tallentaa SDK:n toiminnan. | stdio-määrityksen sanamuodon mukaan: "mikä tahansa muu virhe ... palvelin on vanha" |
| käyttöoikeusvirhe on epäonnistuminen, ei syy palautua > kokeilun tarkistus pysäyttää estetyn stdio-koettimen ennen initialize-pyyntöä | `refusePermissionFallback()` hylkää `connect()` koodilla `PermissionDeniedError` ennen kuin `initialize` lähetetään. | Käytäntö: kokeilun tarkoituksellinen poikkeama sanamuodosta |
| käyttöoikeusvirhe on epäonnistuminen, ei syy palautua > myös kiinnitystila pysäyttää estetyn stdio-koettimen ennen initialize-pyyntöä | Kiinnitystila hylkää koodilla `EraNegotiationFailed`, ja vain `server/discover` lähetettiin. | Versiointi, kuten edellä: epäonnistu deterministisesti |
| jäsenneltyä sisältöä, joka rikkoo tulosteen skeemaa > asiakas hylkää ja ilmoittaa epäonnistuneeksi (moderni, perinteinen) | Kun `--bad-output`, `callTool()` heittää poikkeuksen `ProtocolError` `-32602` ”Structured content does not match the tool's output schema”, molemmilla aikakausilla. Virheellinen sisältö on siirrossa, joten työkalu suoritettiin. | [Työkalut](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): ”Palvelinten **TÄYTYY** tarjota jäsenneltyjä tuloksia, jotka noudattavat tätä skeemaa” ja ”asiakkaiden **TULISI** tarkistaa jäsennellyt tulokset tätä skeemaa vasten” |
| jäsenneltyä sisältöä, joka rikkoo tulosteen skeemaa > ei tarkisteta SDK 2.4.0:ssa, kun callTool() suoritetaan ennen listTools() | Ilman aiempaa `listTools()`, `callTool()` palauttaa virheellisen sisällön ilman virhettä. Tämä kuvaa SDK:n toimintaa. | Sama kuin yllä |

## Havaittu SDK:n toiminta

Nämä havainnot perustuvat 5.12.2026 suoritettuihin testeihin SDK:n versiolla 2.4.0, Node.js:n versiolla 26.14.0
ja Pythonin versiolla 3.13.14 Windowsissa.

- **stdio-koetin suoritetaan sisarprosessissa.** Peruskoetin
  `StdioClientTransport` käyttää lyhytikäistä toista prosessia, joten
  istuntosi jäljessä ei näy `server/discover`. Käytä aliluokkaa, kuten
  `InPlaceStdioClientTransport`, jos haluat koettimen samaan jäljitykseen.
- **HTTP-todennus ei koskaan ratkaise, kumpaa versiota käytetään.** 401 johtaa virheeseen
  `SdkHttpError(ClientHttpAuthentication)` ja pelkkä 403 johtaa virheeseen
  `SdkHttpError(ClientHttpForbidden)`403, jossa on
  `error="insufficient_scope"` johtaa sen sijaan virheeseen `InsufficientScopeError` : siirtokerroksen käyttöoikeuksien laajennuspolku aiheuttaa sen, kun et ole määrittänyt
  OAuth-palveluntarjoajaa, ja virhe välittyy
  sellaisenaan. Käsittele molemmat, jos `connect()` käsittelet 403-virheen. Python SDK 2.3.0 siirtyy käyttämään varaversiota pelkän 401-virheen yhteydessä; TypeScript SDK
  2.4.0 ei tee niin.
  Käyttöoikeusvirhe stdio-koettimessa valitsee käytettävän version
- **käsittelee.** `'auto'`
  kuten mitä tahansa muutakin tunnistamatonta virhettä ja lähettää `-32010` Tämä noudattaa stdio-säännön sanamuotoa, mutta peittää todellisen ongelman. `initialize`.
  Käytä kiinnitystilaa tai esimerkiksi tällaista ehtoa:
  Tulosteen validointi edellyttää välimuistin lämmittämistä `refusePermissionFallback()`.
- **tarkistaa.** `callTool()` aiemmin välimuistiin tallennettua
  `structuredContent` vasten, molemmilla aikakausilla. Ilman tätä kutsua validointia ei tehdä. Siksi `outputSchema` hakee ensin työkaluluettelon.
  `listTools()`Kuollut stdio-vertaisprosessi johtaa tilaan
  Hiljaisuus stdio-koettimessa `tryTool()` tarkoittaa perinteistä versiota, joten
- **lähettää ja aikakatkaistaan sitten virheellä `initialize`.** . Välitä
  arvo funktiolle `'auto'` rajoittaaksesi odotusaikaa. `initialize` Ei käsitelty
  `RequestTimeout`VAHVISTAMATON `{ timeout }` Linux ja macOS `connect()` Testisarja suoritettiin vain Windowsissa. Esimerkin CI suorittaa sen

## Linuxissa, eikä sitä ole vielä suoritettu missään CI-ajossa.

**Korjaava:**

- **uudelleenyritys.** Python-testisarja tarkistaa, että asiakas
  yrittää kerran uudelleen molempien tukemalla versiolla sen jälkeen, kun
- **Tätä porttausta ei ole testattu, koska `-32022` se vaatisi asiakkaan, joka tarjoaa ensin tuntematonta versiota. SDK:n.** valinta saattaisi mahdollistaa tämän, mutta sitä ei kokeiltu.
  ja `-32022`koettimessa
  Yksikään jäädytetty vertaisprosessi ei lähetä niitä, joten
  `supportedProtocolVersions` SDK:n toimintaa niiden suhteen ei testattu.
- **`-32020` Julkista `-32021` Lukitustiedosto sisältää sisäisen npm-välityspalvelimen, jota.** muut versionhallintaan tallennetut lukitustiedostot käyttävät.
  julkisesta rekisteristä ei
- **suoritettu. `npm ci`.** Julkinen
  Lukitustiedosto sisältää sisäisen npm-välityspalvelimen, jota `npm ci` muut versionhallintaan tallennetut lukitustiedostot käyttävät.
  julkisesta rekisteristä ei suoritettu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->