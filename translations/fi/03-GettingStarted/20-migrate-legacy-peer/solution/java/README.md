# Vanhan vertaispalvelimen harjoitus Javalla

> Tämä oppitunti kohdistuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä on oppitunnin vanhan vertaispalvelimen ja/modernin vertaispalvelimen harjoituksen Java-versio. Sinä
yhdistät virallisen
[MCP Java SDK 2.2.0:n](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
samoihin jäädytettyihin vertaispalvelimiin, joita [Python-ratkaisu](../python/README.md) käyttää,
ja todistat sitten verkkoliikenteestä, mikä protokollaversio oli käytössä. Harjoitus kattaa vain keskeiset ominaisuudet
Javalle ei ole laajennusharjoituksia.

Java SDK 2.2.0:ssa ei ole automaattista varavaihtoehtoa. Sen moderni asiakas
(`io.modelcontextprotocol.modern.client`) käyttää vain versiota 2026-07-28 eikä koskaan
lähetä `initialize`. Sen vanha asiakas (`io.modelcontextprotocol.client`)
käyttää vuoden 2025 versioita ja aloittaa aina lähettämällä `initialize`. Kumpikaan niistä ei
vaihda toiseen. Siksi tässä ratkaisussa version alentaminen tehdään nimenomaiseksi,
valinnaiseksi valinnaksi, ja testit osoittavat, että asiakas, joka edellyttää versiota 2026-07-28,
epäonnistuu selvästi vanhan vertaispalvelimen kanssa sen sijaan, että käyttäisi huomaamatta versiota 2025-11-25.

Lue [oppitunti](../../README.md) ja
[Java-siirtymäkortti](../../cards/java.md) ensin. Niissä selitetään säännöt, joita tämä
testikokonaisuus tarkistaa.

## Vaatimukset

- Temurin JDK 25 (testattu versiolla 25.0.5.1+2) ja Maven 3.9.x (testattu versiolla 3.9.11).
  3.9.11).
- Python 3.10 tai uudempi `PATH` sekä `python`. Vertaispalvelimet käyttävät vain
  Pythonin vakiokirjastoa, joten niitä varten ei tarvitse asentaa mitään. Jos
  tulkkisi nimi on jokin muu, aseta `PYTHON` ympäristömuuttuja, esimerkiksi
  esimerkiksi `$env:PYTHON = "python3"`.

Projektissa käytetään kiinteästi versiota `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 lokitusta varten sekä JUnit 6.1.3:a.

## Testien suorittaminen

Suorita tässä kansiossa:

```powershell
mvn -B -ntp verify
```

Odota, että `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` ja
`BUILD SUCCESS` suoritetaan noin 20 sekunnissa. Jokainen testi käynnistää oman vertaispalvelinprosessinsa
ja pysäyttää sen testin päättyessä. Suorita yksittäinen luokka lisäämällä
`-Dtest=SilentDowngradeTest`.

Suoritus tulostaa tarkoituksella myös joitakin SDK:n lokirivejä. Nämä ovat odotettuja:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: vanha vertaispalvelin vastasi koetukseen arvolla `{}`.
- `Ignoring a malformed message from the server` ja
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  roskaviestivertaispalvelin, jonka moderni ja sitten vanha siirtokerros havaitsivat.
- `Tool call result validation failed`: vanha asiakas hylkää
  `--bad-output`.
- `MCP server process failed with code 1`: Windows ilmoittaa tämän poistumiskoodin
  kun vanha asiakas pysäyttää vertaispalvelimen.

## Testikokonaisuuden toiminta

Testikokonaisuus ei sisällä MCP-palvelinta. Testit käynnistävät Python-vertaispalvelimet
hakemistosta `../python` käyttäen `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Vertaispalvelin | Kuvaus |
| --- | --- |
| `auth_error_peer.py` | Tiukka 2026-07-28-stdio-palvelin. `get_forecast` edellyttää arvoa `WEATHER_TOKEN=let-me-in`, tai palauttaa arvon `-32010`. Se vastaa `initialize` arvolla `-32022`. Tunnisteen kanssa kyseessä on moderni vertaispalvelin. |
| `legacy_peer.py` | Jäädytetty 2025-11-25-stdio-palvelin. `--discover-error` valitsee, miten se vastaa `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, tai pysyy hiljaa. |
| `broken_peer.py` | Kuollut vertaispalvelin, joka on hiljaa tai kirjoittaa roskaa. |
| `http_peer.py` | Jäädytetty 2025-11-25 Streamable HTTP -palvelin, joka vastaa `server/discover` koodilla 400, 401 tai 403. |
<!-- markdownlint-enable MD013 -->

Luokat hakemistossa `src/main/java/com/microsoft/mcp/sample/migration` hoitavat
harjoituksen tehtävät:

- `Negotiator` määrittää yhteyskäytännön. Se lähettää koetuksen `server/discover`
  modernin asiakkaan kautta ja päättelee vastauksesta aikakauden. Se siirtyy
  vanhaan asiakkaaseen vain, jos `Options.allowLegacy()` on tosi.
  `Options.strict()` ei koskaan siirry varavaihtoehtoon.
- `RecordingTransport` ja `RecordingLegacyTransport` käärivät SDK:n omat
  siirtokerrokset ja tallentavat jokaisen JSON-RPC-viestin yhteen jäljitykseen. `WireTrace`.
- `RevisionProof.prove()` päättelee pelkän jäljityksen perusteella, mitä versiota käytettiin.
  `requireModern()` heittää poikkeuksen `SilentDowngrade` ellei jäljityksessä näy
  onnistunut `server/discover` ja että jokainen myöhempi pyyntö sisälsi arvon `2026-07-28`
  kohdassa `_meta`. Käytä sitä CI-tarkistuksena.
- `Exercise.tryTool()` ja `tryResources()` palauttavat arvon `Outcome`:
  `unsupported` jos vertaispalvelin ei ilmoita ominaisuutta tai työkaluluetteloa
  (mitään ei lähetetä), `failed` jos pyyntö lähetettiin ja epäonnistui, tai `ok`.
- `NegotiationException` sisältää käytännön kunkin tuloksen mukaisen aliluokan:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, ja `SilentDowngrade`. Testit tarkistavat tyypin, eivät vain sitä,
  että jokin epäonnistui.

### Verkkoliikenteen tallentaminen

Molemmat SDK-asiakkaat ottavat vastaan siirtokerroksen, jonka rakennat ja annat niille. Modernilla
`McpClientTransport` on yksi menetelmä, `exchange()`, joten `RecordingTransport`
tallentaa jokaisen pyynnön ennen sen välittämistä oikealle siirtokerrokselle, ja
tallentaa jokaisen takaisin saapuvan viestin. `RecordingLegacyTransport` tekee
saman vanhalle asiakkaalle sekä sen `sendMessage()` ja `connect()` menetelmille.

Kaikki asiakkaan lähettämät viestit kulkevat kääreen kautta, joten lähetettyjen
menetelmien luettelo on täydellinen. Kun testi varmistaa, että asiakas lähetti täsmälleen
`server/discover`, `tools/list`, ja `tools/call`, se todistaa, ettei yhtään
`initialize` lähetetty. Vertaispalvelimen ei tarvitse toimia yhteistyössä.

## Mitä kukin testi todistaa

Testien nimet näkyvät muodossa `Class.method`. Kukin luokka vastaa Python-luokkaa
hakemistossa [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) jonka nimi päättyy merkkijonoon
`Tests` sijasta `Test`. Esimerkiksi `StdioCompatibilityTest` vastaa luokkaa
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Testi | Mitä testi todistaa | Sääntö |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Modernia vertaispalvelinta vastaan tiukka asiakas neuvottelee version `2026-07-28`. Asiakas lähettää täsmälleen `server/discover`, `tools/list`, `tools/call`, joten yhtään `initialize`. `structuredContent` vastaa `outputSchema`-arvoa ja `requireModern()` menee läpi. | Kaksiaikakautinen asiakas "**SHOULD** lähettää koetuksen arvolla `server/discover` ennen muiden pyyntöjen lähettämistä" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Asiakas `-32022` joka luettelee arvon `2026-07-28` saa SDK:n yrittämään uudelleen `server/discover` kerran. Tulos on moderni, eikä varavaihtoehtoon siirrytä, vaikka vanhan vertaispalvelimen käyttö olisi sallittua. Käytössä on siirtokerroksen tynkä. | "Asiakkaan **SHOULD** valita molempien tukema versio palvelimen `supported` luettelosta ja yrittää pyyntöä uudelleen" ([versiointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Asiakas `-32022` joka luettelee vain arvon `2099-01-01` heittää poikkeuksen `NoMutualVersion`, vaikka vanhan vertaispalvelimen käyttö olisi sallittua. Käytössä on tynkä. | Versiointi: "tai näytä käyttäjälle virhe, jos yhteensopivaa versiota ei ole"; stdio: "Älä **ei** siirry käyttämään versiota `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ja `-32021` heittää poikkeuksen `ModernPeer`. Käytössä on tynkä. | "tunnistettu moderni JSON-RPC-virhe ... osoittaa palvelimen moderniksi" ([versiointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, ja `{}` kaikki siirtyvät käyttämään versiota `initialize` kohdassa `2025-11-25` kun vanhan vertaispalvelimen käyttö on sallittua. Jäljitys on `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, ja `requireModern()` hylkää sen arvona `legacy`. | "Varavaihtoehtoon siirtymistä **MUST NOT** sitoa yhteen tiettyyn virhekoodiin" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Jos koetuksen aikakatkaisu (1 sekunti) ylittyy ilman vastausta, siirrytään varavaihtoehtoon, kun se on sallittua. Tiukka asiakas heittää poikkeuksen `DowngradeRefused` ("palvelimen/etsintä ei saanut vastausta 1 sekunnissa") sen sijaan. | "ei vastaa kohtuullisen aikakatkaisun kuluessa: palvelin on vanha" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Hiljainen tai roskaa lähettävä vertaispalvelin aiheuttaa poikkeuksen `PeerUnavailable` 7 sekunnin kuluessa, myös varavaihtoehtoon siirtymisen jälkeen. Jäljitys säilyy `unproven`. | Hyvä käytäntö: rajaa jokaisen odotuksen kesto |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Tiukka asiakas vertaispalvelinta `legacy_peer` (`-32601` ja `-32000`) vasten heittää poikkeuksen `DowngradeRefused` viestillä "palvelimen/etsintä epäonnistui koodilla -32601 (Metodia ei löydy). Vertaispalvelin voi olla 2025-11-25-palvelin, mutta tämä asiakas edellyttää versiota 2026-07-28 eikä siirry varavaihtoehtoon initialize-metodia varten." Vain pyyntö `server/discover` lähetettiin. | Moderni asiakas vanhan palvelimen kanssa: "stdio-yhteydessä asiakkaiden **SHOULD** lähettää ensin metodi `server/discover` ennalta määrätyn virheen aiheuttamiseksi; asiakas näyttää sitten käyttäjälle selkeän virheilmoituksen" ([versiointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Paljas moderni asiakas, joka ei lähetä koetusta, lähettää metodin `tools/call` osoitteeseen `legacy_peer`. Vertaispalvelin käsittelee sen vuoden 2025 sääntöjen mukaan, ja SDK palauttaa ennusteen ilman virhettä. Vain `requireModern()` huomaa: "jäljitys osoittaa, ettei onnistumista ole todennettu: pyyntöihin vastattiin, mutta kättely tai etsintä ei onnistunut". | "koetuksen lähettäminen on edelleen **SUOSITELTAVAA**: jotkin vanhat palvelimet ... käsittelevät aikakauden suhteen monitulkintaisen metodin (kuten metodin `tools/call`) vanhan aikakauden sääntöjen mukaan" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK:n vanha asiakas lähettää metodit `initialize` ja `notifications/initialized` ja saa vastaukseksi `2025-11-25`. Vuoden 2025 version saa käyttöön vain valitsemalla kyseisen paketin. `requireModern()` hylkää jäljityksen silti arvona `legacy`. | Hyvä käytäntö: tee version alentamisesta näkyvä valinta |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Jäljitys, jossa sekä `server/discover` että `initialize` onnistuivat, todistaa arvon `conflict`, ja `requireModern()` hylkää sen. | Hyvä käytäntö: harjoituksen jäljityksen tarkistin |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` koetuksen yhteydessä (`--guard-discover`) heittää poikkeuksen `PermissionDenied`, vaikka vanhan vertaispalvelimen käyttö olisi sallittua. | Harjoituksessa poiketaan tarkoituksella määrityksen sanamuodosta; katso [Päätä, milloin varavaihtoehtoon siirrytään](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Ilman tunnistetta aikakausi pysyy modernina, ja `get_forecast` on `failed` viestillä "JSON-RPC-virhe -32010: Käyttö estetty: aseta WEATHER_TOKEN". `requireModern()` onnistuu silti. | Hyvä käytäntö: korjaa tunnistetiedot, älä koskaan alenna versiota |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Koetuksen HTTP 401- ja 403-vastaukset aiheuttavat poikkeuksen `PermissionDenied`, ja vain `server/discover` lähetettiin. SDK:n `McpHttpStatusException` säilyttää `WWW-Authenticate` haasteen (`resource_metadata=` tai `insufficient_scope`). | Hyvä käytäntö: 401- ja 403-vastaukset johtuvat [valtuutuksesta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), eivät versioinnista |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Tyhjä 400-vastaus saa tiukan asiakkaan heittämään poikkeuksen `DowngradeRefused`. Kun vanha tila sallitaan, vanha HTTP-asiakas siirtyy käyttämään samaa URL-osoitetta, ja `get_forecast` se toimii ilman tunnistetietoja. Siksi varasiirtymä on valinnainen. | ”Kohdassa `400 Bad Request`, asiakkaan **PITÄISI** tarkastaa vastausrunko ennen varasiirtymää”; ”Jos runko on tyhjä tai ei ole tunnistettu moderni JSON-RPC-virhe, siirry käyttämään `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Kelvollinen `structuredContent` on `ok` molemmilla aikakausilla. | ”Palvelinten **TÄYTYY** tarjota tämän skeeman mukaisia rakenteisia tuloksia” ([työkaluille](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Kun `--bad-output`, moderni asiakas palauttaa virheellisen sisällön tarkistamatta sitä, joten `Exercise` validoi sen ja ilmoittaa `failed` (”Virheellinen rakenteinen sisältö: ...”). Vanha asiakas hylkää sen itse (”Työkalukutsun tuloksen validointi epäonnistui”). Virheellinen sisältö on välitetty, joten työkalua kyllä suoritettiin. | ”Asiakkaiden **PITÄISI** validoida rakenteiset tulokset tämän skeeman mukaisesti” (työkalut) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Molemmilla aikakausilla, `resources` ja `get_alerts` työkalu ovat `unsupported`. Yhteyden muodostamisen jälkeen ainoa lähetetty pyyntö on `tools/list`; kumpaakaan `resources/list` eikä `tools/call` lähetetä. | Käytännössä: unsupported ja failed vaativat eri korjaukset; katso [Unsupported ei ole sama kuin failed](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Javan jäljityksen suojatarkistus vastaa Pythonin tarkistusta kohteen jäljitysten osalta `../python/traces`: `before` on `legacy` kohdassa `2025-11-25`, `after` läpäisee `requireModern()` ilman `initialize`, ja `fallback` on `legacy` koevastauksen jälkeen. `-32601` Käytännössä: tarkista jokainen kieli yhdellä jäljityksellä | Käytännössä: tarkista jokainen kieli yhdellä jäljityksellä |
<!-- markdownlint-enable MD013 -->

## Havaitut SDK:n toimintatavat

Nämä perustuvat 2026-12-05 tehtyihin testiajoihin: Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 ja Python 3.13.14 Windowsissa.

- **Ei automaattista varasiirtymää.** Moderni asiakas ei koskaan lähetä `initialize`, eikä
  sen versioluetteloa voi muuttaa: `protocolVersions()` rakentajametodi
  on paketin sisäinen (`McpClient.java` L165), ja luettelo on oletusarvoisesti
  `[2026-07-28]` (L91). Vanha asiakas lähettää aina `initialize`. Jotta
  molempia aikakausia voidaan tukea, koodisi valitsee asiakkaan, kuten `Negotiator` tekee myös.
- **Ei automaattista probea.** Moderni asiakas kutsuu `server/discover` vain silloin, kun
  kutsut `discover()`. Ilman sitä vanhalle vertaispäälle tehty kutsu voi onnistua
  huomaamatta, kuten `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` osoittaa.
- **Puuttuva `resultType` lasketaan `complete`.** Vuoden 2025 vastauksesta puuttuu
  `resultType`, ja moderni asiakas hyväksyy sen.
  [oppitunnin 18 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  kuvaa saman puutteen.
- **A `{}` vastaus purkautuu muotoon `DiscoverResult`.** SDK täyttää oletusarvot
  ja kirjaa varoituksen. `Negotiator` tarkistaa raakavastauksesta
  `supportedVersions`, joten `{}` lasketaan vanhaksi.
- **Moderni asiakas ei tarkista `outputSchema`.** `Exercise` validoi
  `structuredContent` SDK:n omalla `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Vanha asiakas tarkistaa `outputSchema`** kun otat käyttöön
  `enableCallToolSchemaCaching(true)`. Sitten se heittää poikkeuksen
  `IllegalArgumentException` (”Työkalukutsun tuloksen validointi epäonnistui”). Kun
  välimuisti on käytössä, se lähettää myös `tools/list` sisällä `initialize()`, minkä vuoksi
  varasiirtymän jäljitys päättyy `tools/list`.
- **`-32022` yritetään uudelleen kerran** asiakkaan versioluettelon ensimmäisellä versiolla, joka
  virheen `supported` sisältää. Muussa tapauksessa asiakas heittää poikkeuksen
  `McpException`. `-32021` saapuu muodossa `McpMissingClientCapabilityException`,
  aliluokka `McpException`.
- **HTTP-virheet säilyttävät tietonsa.** `McpHttpStatusException` sisältää
  `statusCode()`, `headers()`, ja `body()`, joten voit lukea
  `WWW-Authenticate` haasteen ja käynnistää todennusprosessin.
- **Moderni stdio-siirto hylkää rivit, jotka eivät ole JSON-RPC:tä**, joten
  virheellistä dataa lähettävä vertaispää näyttää hiljaiselta: probe päättyy
  `McpTimeoutException`.
- **stdio-varasiirtymä käynnistää vertaispään uudelleen.** Näillä kahdella asiakkaalla ei ole yhteistä
  siirtokerrosta, joten vanha asiakas käynnistää uuden prosessin. HTTP:n yli se
  käyttää samaa URL-osoitetta uudelleen.

## Odotetusti puuttuva

Nämä ovat ominaisuuksia, joita Java SDK 2.2.0 ei tarjoa. Testit käsittelevät niitä
odotettuina, eivät virheinä:

- **Automaattinen molempien aikakausien tila.** Pythonin `mode="auto"` ja TypeScriptin
  `versionNegotiation: { mode: 'auto' }` ominaisuuksille ei ole Java-vastinetta;
  todisteet ovat kohdassa [Havaitut SDK:n toimintatavat](#observed-sdk-behavior). Siksi
  Pythonin `test_sdk_auto_mode_downgrades_on_a_bare_401` ominaisuudella ei ole Java-
  vastinetta: automaattista vanhempaan versioon siirtyvää tilaa ei ole.
- **Protokollaversion valitseminen modernissa asiakkaassa.**
- **Tulosskeeman validointi modernissa asiakkaassa.** `Exercise` tekee sen.
- **Puuttuvan hylkääminen `resultType`.** Purettu tulos ei kerro
  puuttuiko kenttä, joten jäljityksen suojatarkistus on ainoa tarkistus.
- **Laajennukset, mukaan lukien Tasks.** Katso
  [kortti](../../cards/java.md#tier-and-extensions).

## Virallinen SDK, ei LangChain4j

Tässä testikokonaisuudessa käytetään `io.modelcontextprotocol.sdk:mcp`, virallista Java SDK:ta, joka perustuu
viralliseen [SDK:n luetteloon](https://modelcontextprotocol.io/docs/sdk). LangChain4j ei ole
virallinen MCP SDK, eikä LangChain4j-esimerkki osoita 2026-07-28-vaatimustenmukaisuutta.
Spring AI 2.1.0 rakentuu virallisen SDK:n päälle, mutta käyttää edelleen
vanhaa protokollaa, ellet aseta `protocol: MODERN`; katso
[kortti](../../cards/java.md#choose-the-library).

## VAHVISTAMATON

- **Esimerkin CI.** Kansio on rekisteröity kohteessa `.github/samples.json`, ja
  `python .github/scripts/samples_ci.py --run` läpäisi paikallisesti (19 testiä).
  Sitä ei ole vielä ajettu GitHub Actionsissa. Maven-työ vaatii Pythonin
  suorittimelle vertaispäiden käynnistämistä varten.
- **macOS ja Linux.** Testattu vain Windowsissa. Vertaispäät ja aikakatkaisut eivät
  riipu käyttöjärjestelmästä, mutta lokirivit voivat poiketa.
- **Spring AI `protocol: MODERN`.** Testikokonaisuus käyttää SDK:ta suoraan.
- **`-32022`, `-32020`, ja `-32021` aidolta vertaispäältä.** Mikään tallennetuista vertaispäistä ei lähetä
  niitä, joten näissä testeissä käytetään valesiirtokerrosta.
- **HTTP 5xx-, 405- ja 3xx-virheet sekä HTTP-aikakatkaisut.** `Negotiator` käsittelee ne
  käyttökatkona (`PeerUnavailable`), mutta mikään tallennettu vertaispää ei lähetä niitä, joten mikään testi ei
  kata niitä.
- **Jäljityksen virheellinen rivi.** Moderni stdio-siirto hylkää sen
  ennen kuin `RecordingTransport` näkee sen, joten jäljitys ei voi näyttää sitä.
- **`modern_peer.py`.** Se vaatii Python SDK:n. Tässä testikokonaisuudessa käytetään
  standardikirjastoa `auth_error_peer.py` tokenin sisältävän modernin vertaispään kanssa, joten
  Pythonille ei tarvitse asentaa mitään.
- **Pythonin muut tarkistukset.** `RegistrationTests` tarkistaa Python-palvelimen
  `x-mcp-header` rekisteröinnin, ja
  `test_fresh_captures_match_the_committed_traces` tallentaa jäljitykset uudelleen
  Python SDK:lla. Tämä testikokonaisuus toimii vain asiakkaana, eikä siinä ole kumpaakaan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->