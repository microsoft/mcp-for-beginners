# Siirrä marraskuun vertaispalvelin käyttöön ja selvitä, mitä protokollaa käytettiin

> Tämä oppitunti käsittelee [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK:n päivittäminen ei kerro, mitä protokollaa yhteytesi käyttää. Vuodelle
2026-07-28 rakennettu asiakas voi silti päätyä keskustelemaan vanhan
palvelimen kanssa version 2025-11-25 mukaisesti, eikä mikään epäonnistu. Tässä harjoituksessa testaat vanhoja ja uusia vertaisia, palaat
marraskuun versioon vain, jos olet sallinut sen, ja tallennat liikennetallenteen,
joka todistaa, mitä versiota käytettiin.

Ajattele tätä puheluna, joka alkaa kysymyksellä: ”Puhutko uutta
murretta?” Jos vastaus on kyllä, jatkat. Jos vastaus on ”Kyllä, mutta vain
näitä versioita”, valitset niistä yhden ja jatkat uudella murteella. Jos toinen
osapuoli on ymmällään tai ei vastaa, vaihdat vanhaan murteeseen, mutta vain, jos
sinulla on siihen lupa. Jos toinen osapuoli sanoo: ”Sinulla ei ole lupaa soittaa
tähän numeroon”, et vaihda murretta. Hankit luvan.

## Oppimistavoitteet

- Vertaa versioiden 2025-11-25 ja 2026-07-28 mukaisia yhteyksiä liikenteen tasolla.
- Testaa komennolla `server/discover` ja käsittele kaikki määrityksen määrittelemät tilanteet.
- Luo asiakas, joka vaatii versiota 2026-07-28 ja ilmoittaa virheestä selkeästi sen sijaan, että siirtyisi vanhempaan versioon.
- Pidä lupavirheet poissa varalogiikasta.
- Ilmoita erikseen, jos ominaisuutta ei tueta tai sen käyttö epäonnistuu.
- Selvitä Pythonin, TypeScriptin, C#, Javan ja Rustin siirtymäerot ja
  vertaa kutakin samaan yhteiseen liikennetallenteeseen.

## Edellytykset

Suorita ensin [tilaton pyyntöjen käsittely ja eksplisiittiset kahvat](../17-stateless-core/README.md)
. Siinä esitellään `server/discover`, pyyntökohtainen `_meta`ja tässä harjoituksessa uudelleen käytettävä yhteinen
liikennetallenne.

| Kieli | Ajoympäristö | Lukittu SDK-versio | Ohjeet |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-ratkaisu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript-ratkaisu](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# ratkaisu](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust-ratkaisu](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java-ratkaisu](solution/java/README.md) |

Harjoitus toimii ilman verkkoyhteyttä. Jokainen vertainen on paikallinen prosessi, eikä pilvipalveluita tai
tunnistetietoja tarvita. Python on pääpolku, ja jäädytetyt Python-vertaiset
hakemistossa [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) palvelevat kaikkia kieliä. TypeScript-,
C#-, Rust- ja Java-ratkaisut käyttävät samoja vertaisia omilla SDK-versioillaan ja
tallentavat omat jälkensä. Java SDK 2.2.0:ssa ei ole automaattista varaversioon siirtymistä, joten Java-ratkaisussa version alentaminen valitaan erikseen. Kullekin kielelle on myös oma
siirtymäkorttinsa
[Siirtymäkortti](#language-deltas). Go on mukana vain viitemerkintänä.

## Mitä versioiden välillä muuttui

Version [2026-07-28 muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
poistaa `initialize` kättelyn ja istunnot (SEP-2575, SEP-2567). Nämä
ovat liikenteessä näkyvät muutokset:

| | 2025-11-25 (ennen) | 2026-07-28 (jälkeen) |
| --- | --- | --- |
| Aloitus | `initialize`, sitten `notifications/initialized` | valinnainen `server/discover` testaus |
| Version sijainti | Kättelyssä, kerran yhteyttä kohti | Jokaisessa `_meta` pyynnössä |
| Palvelimen tunniste | `serverInfo` tuloksessa `initialize` jokaisessa | `io.modelcontextprotocol/serverInfo` tuloksessa `_meta` |
| Tila | Yksi istunto yhteyttä kohti (`Mcp-Session-Id` HTTP:n päällä) | Ei istuntoa; jokainen pyyntö käsitellään itsenäisesti ([elinkaari](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Tulokset | Tavalliset tulosoliot | Mukana `resultType`, esimerkiksi `"complete"` (SEP-2322); myös luettelotulokset sisältävät `ttlMs` ja `cacheScope` (SEP-2549) |
| Versioristiriita | Palvelin valitsee version vastauksessaan | `-32022` `UnsupportedProtocolVersionError` ja `data.supported` ([versioinnin](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Pythonissa palvelimen muutos on pieni. `MCPServer` korvaa `FastMCP`, ja
sama prosessi hyväksyy edelleen vanhan asiakkaan kättelyn. Siksi yksi palvelin
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)tuotti sekä ennen- että jälkeen-tilanteen jäljet
alla:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Asiakkaan muutokseen kätkeytyy versioon siirtyminen. Käsin rakennetut kerrokset käyttävät edelleen
versiota 2025-11-25 SDK-versiossa 2.3.0. `Client` testaa oletusarvoisesti:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Koko [Python-kortti](cards/python.md) sisältää ennen- ja jälkeen-tilanteet sekä
tilataulukon ja tallennetut jäljet.

## Lue liikenne: ennen, jälkeen ja varaversioon siirtyminen

Tämä on harjoituksen kommentoitu tallenne. Se on koottu kolmesta versionhallintaan tallennetusta
jäljestä hakemistossa [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Kukin `→` tai `←`
rivi on yksi tiivistetty JSON-RPC-viesti, jossa kentät on rajattu `…` tarvittaessa.
`→` merkitsee suuntaa asiakkaalta palvelimelle ja `←` suuntaa palvelimelta asiakkaalle.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Jälkitiedostot sisältävät myös `event` merkintöjä, kuten `probe` ja `negotiated`.
. Ne ovat asiakkaan muistiinpanoja, eivät liikenneviestejä. `prove_revision()` ohittaa
ne ja päättelee ajanjakson pelkkien viestien perusteella.

> [!TIP]
> Tämä tallenne on tarkoitettu luettavaksi. Koneellisesti tarkistettava tallenne on
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) tilattomuuden
> ydinoppitunnissa. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> toistaa sen minkä tahansa kielen palvelinta vasten, kuten kohdassa
> [Vertaa kaikkia kieliä samaan tallenteeseen](#check-every-language-against-one-transcript).

## Päätä, milloin siirrytään varaversioon

stdio- [taaksepäinyhteensopivuuden säännöissä](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
sanotaan, että molempia ajanjaksoja tukeva asiakas **PITÄISI** testata komennolla `server/discover`
ennen muita pyyntöjä. Tulos ratkaisee käytettävän ajanjakson:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Varaversioon siirtymistä **EI SAA** kytkeä yhteen tiettyyn virhekoodiin, sillä vanhat palvelimet vastaavat tuntemattomaan ennen
-pyyntöä ”toteutuskohtaisilla`initialize` virheillä, kuten
virheillä (tai `-32601` virheellä `-32602`) tai eivät vastaa lainkaan”
([stdio-yhteyden kautta](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio-tilanteet

| Testin tulos | Määrityksen mukainen toiminta | Tämän harjoituksen `negotiate()` | SDK 2.3.0:n `mode="auto"` | testi |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Uusi. Valitse versio joukosta `supportedVersions`. | Uusi | Uusi | `test_discover_success_runs_modern` |
| (b) `-32022` yhteisen version kanssa | Uusi. Käytä luettelossa olevaa versiota; älä siirry varaversioon. | Yrittää uudelleen kerran kyseisellä versiolla | Yrittää kerran uudelleen | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, yhteistä versiota ei ole | Uusi. Älä siirry varaversioon. | `NoMutualVersionError` | Antaa virheen, jos `supported` luettelee vain uusia versioita; muussa tapauksessa siirtyy varaversioon | `test_no_mutual_version_never_falls_back` |
| `-32020` tai `-32021` | Tunnistetut uudet virheet osoittavat, että palvelin on uusi | `ModernPeerError` | Siirtyy varaversioon | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, jokin muu virhe tai tulos, joka ei ole `DiscoverResult` | Vanha. Siirry varaversioon. | Siirtyy varaversioon vain, jos se on sallittua | Siirtyy varaversioon | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Vastausta ei saada aikakatkaisun kuluessa | Vanha. Siirry varaversioon. | Siirtyy varaversioon vain, jos se on sallittua; aikakatkaisun voi asettaa | Siirtyy varaversioon 10 sekunnin jälkeen | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Lupavirhe (`-32010`, tämän harjoituksen käyttämä toteutuskohtainen koodi) | Kirjaimellisen tulkinnan mukaan ”mikä tahansa muu virhe”, joten vanha | `PermissionDeniedError`; ei koskaan siirry varaversioon | Siirtyy varaversioon | `test_permission_error_on_the_probe_never_falls_back` |

SDK-sarake perustuu `negotiate_auto` tiedostoon
`mcp/client/_probe.py` (L52-114). SDK yrittää uudelleen yhteisen `-32022` (L72-77)
version yhteydessä ja lähettää `initialize` kaikista muista JSON-RPC-virheistä (L80-81). Testauksen
aikakatkaisu on `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Lupavirherivi on yksi kohta, jossa harjoitus poikkeaa tarkoituksella määrityksen kirjaimellisesta tulkinnasta.
Versioinnin
[sivulla](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
sanotaan, että kaikki muu kuin tunnistettu uusi virhe ”osoittaa vanhaa
palvelinta”. Harjoituksessa lupavirheen ei katsota olevan näyttöä kumpaankaan suuntaan, vaan
toiminta pysäytetään. Asiakas voi aina toimia näin: vain uusia versioita tukeva asiakas epäonnistuu tässä joka tapauksessa, eikä
ilman lupaa lähetetty `initialize` ratkaise
lupaongelmaa.

### Streamable HTTP -tilanteet

HTTP-yhteydellä toimiva molempia ajanjaksoja tukeva asiakas **VOI** kokeilla ensin uutta pyyntöä. Kun käytössä on
`400 Bad Request`, sen **PITÄISI** tarkastella runkoa: tunnistettu uusi virhe
tarkoittaa pyynnön uutta yritystä tai korjaamista, ja tyhjä tai tunnistamaton runko tarkoittaa
siirtymistä varaversioon
([Streamable HTTP -yhteyden kautta](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Vastaus | Tämä harjoitus | Testi |
| --- | --- | --- |
| 400 ja tyhjä runko | Vanhan version mahdollinen merkki. Siirtyy varaversioon vain, jos se on sallittua. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 tai 403 | `PermissionDeniedError`, myös silloin, kun vanha versio on sallittu | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx tai aikakatkaisu | `PeerUnavailableError`. Palvelukatkos ei ole näyttöä käytetystä ajanjaksosta. | Käsitellään käytäntökoodissa; jäädytettyä vertaista ei ole |

HTTP-sääntö koskee `400` runkoja. Virhe `401` tai `403` johtuu
[valtuutuksesta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, ei versioinnista, joten harjoitus ei koskaan tulkitse sitä ajanjakson merkiksi. TypeScript SDK:n
testauskäytäntö päätyy samaan tulokseen. SDK 2.3.0:n `mode="auto"` käytäntö ei: HTTP:n kautta
pelkkä 401 muuttuu JSON-RPC-virheeksi, ja asiakas siirtyy vanhempaan versioon.
`test_sdk_auto_mode_downgrades_on_a_bare_401` tallentaa tämän toiminnan, jotta
näet, miksi harjoitus kiertää sen.

> [!IMPORTANT]
> Puuttuvasta tunnisteesta johtuva siirtyminen vanhempaan versioon peittää varsinaisen ongelman. Asiakas
> yhdistää version 2025-11-25 mukaisesti ja epäonnistuu myöhemmin tai toimii vähemmillä ominaisuuksilla, eikä kukaan tarkista
> tunnistetietoja. Nosta lupavirheet esiin ennen kuin harkitset
> ajanjaksoa.

## Estä hiljainen siirtyminen vanhempaan versioon

Määrityksen yhteensopivuustaulukon mukaan vain uusia versioita tukeva asiakas epäonnistuu vanhan version
palvelinta vasten. Asiakkaan **PITÄISI** testata ensin, jotta epäonnistuminen on
ennakoitavissa ja käyttäjälle näytetään ”toimintakehotteen sisältävä virheilmoitus”
([versiointia käsittelevällä sivulla](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Harjoitus valvoo tätä kahdella tavalla:

1. **Yhdistettäessä.** `negotiate(allow_legacy=False)` antaa virheen
   `DowngradeRefusedError` jos testaus osoittaa palvelimen olevan vanha.
2. **Jäljen perusteella.** `require_modern(records)` antaa virheen `SilentDowngradeError`
   ellei liikenteestä käy ilmi onnistunut `server/discover` ja että kaikissa myöhemmissä
   pyynnöissä oli mukana `2026-07-28` kenttä `_meta`. Käytä tätä CI-tarkistuksena.

`test_client_requiring_modern_fails_loudly_on_old_peer` kattaa molemmat tapaukset.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` osoittaa
miksi toinen tarkistus on tärkeä: `Client(mode="2026-07-28")` ei lähetä testausta, joten
vanha vertainen käsittelee pyynnön, ennen kuin SDK hylkää vastauksen. Jälki `tools/call` osoittaa, että kutsu suoritettiin, ja
merkitsee sen. `require_modern` Merkitsemätön ominaisuus ei tarkoita epäonnistumista

## Tuki puuttuu, mutta toiminta ei ole epäonnistunut

Kun vertainen ei ilmoita ominaisuutta tai luettele työkalua, harjoitus
raportoi `unsupported` eikä lähetä mitään. Epäonnistunut `failed` tulos tarkoittaa, että pyyntö
lähetettiin ja jokin meni pieleen: JSON-RPC-virhe, `isError`tai tulos, joka
rikkoo työkalun `outputSchema`skeeman. Nämä vaativat erilaiset korjaukset. Unsupported
tarkoittaa, että valitset toisen tavan. Failed tarkoittaa, että selvität ongelman.

Määrittely [tools-määrittely](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
sanoo, että palvelinten **TÄYTYY** palauttaa tulosskeeman mukaisia rakenteisia tuloksia, ja asiakasohjelmien
PITÄISI **validoida ne. SDK 2.3.0 validoi kohdassa** ja nostaa virheen "Invalid structured content returned by tool"
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) ja nostaa virheen "Invalid structured content returned by tool" (L1154). Laboratorio
raportoi tämän muodossa `failed`, molemmissa aikakausissa.

| Tapaus | Tulos | Testi |
| --- | --- | --- |
| `structuredContent` täsmää `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` ei täsmää `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Vanha vertaisohjelma, jolla ei ole resources-ominaisuutta | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Kielten erot

Kussakin SDK:ssa 2025-11-25 jää jossain oletusarvoksi, joten pelkkä päivitys voi
jättää sinut käyttämään vanhaa revisiota. Tässä taulukossa näkyy, mitä pitää muuttaa. Kunkin kortin mukana ovat
yksityiskohdat ja lähderivit.

| Kieli | Ennen (2025-11-25-tyylinen) | Jälkeen (2026-07-28) | Päivityksen sudenkuoppa | Lähde | Kortti |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` kanssa `mode="auto"` tai `mode="2026-07-28"` | HTTP:n kautta, `mode="auto"` palautuu vanhempaan versioon pelkän 401-vastauksen jälkeen; kiinnitetty versio ei lähetä koetusta | [Siirtyminen versioon v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | asiakas, palvelin ja core 2.4.0 sekä `@modelcontextprotocol/node` 2.1.2; `serveStdio()` tai `createMcpHandler()` kanssa `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Oletuksena `connect()` on yhä vuoden 2025 kättely | [Tuki versiolle 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Tilallinen HTTP; `ProtocolVersion` jäi aiempaan revisioon | `ProtocolVersion = "2026-07-28"` palvelimen ja asiakkaan asetuksissa; `WithHttpTransport(o => o.Stateless = true)` | Versiota määrittämätön asiakas siirtyy varaversioon 5 sekunnin `DiscoverProbeTimeout`jälkeen, minkä kylmäkäynnistys voi ohittaa | [v2.0.0-julkaisu](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` ja `.client`, mukaan lukien vanha tilaton palvelin | `io.modelcontextprotocol.modern.server.McpServer` ja `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Vanha tilaton versio ei ole 2026-07-28; Spring AI pysyy vanhassa versiossa ilman asetusta | [v2.2.0-julkaisu](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` kanssa `ClientLifecycleMode::Discover` tai `Auto`; `with_legacy_session_mode(false)` | `serve()` suorittaa edelleen `initialize` | [rmcp-v3.0.0-julkaisu](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go ja Ruby eivät kuulu tämän kurssin kieliin. Näissä
[Go- ja Ruby-viitemuistiinpanoissa](cards/reference-go-ruby.md) käsitellään Go 1.9.0:n
`StreamableHTTPOptions.Stateless` ja Ruby 1.13.0:n tilausväylää.

> [!NOTE]
> Erot on koottu kunkin SDK:n versiotunnisteellisista julkaisutiedoista ja lähdekoodista. Alla oleva
> yhteinen keskusteluloki suoritettiin kaikilla kielillä 2026-12-04. Kunkin kortin
> mukaan siinä kerrotaan, mitkä sen muut katkelmat on suoritettu.

### Tarkista kaikki kielet saman keskustelulokin avulla

Jokaisen kielen tilaton core-palvelin toistaa saman yhdeksänvaiheisen
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) kanssa
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Suorita kukin seuraavista
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Kieli | Kansio | Koonti | Keskustelulokitesti | Suorita tässä |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Kyllä: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` sitten `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Kyllä, stdio-kiertotavan avulla (katso alta) |
| C# | `dotnet` | `dotnet restore` sitten `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Kyllä: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Kyllä: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Kyllä: `Ran 1 test`, `OK` |

Komentoriveillä käytetään Windows-polkuja. Käytä macOS:ssä tai Linuxissa kenoviivojen sijaan vinoviivoja.
Esimerkki-CI suorittaa saman keskustelulokin kaikilla viidellä kielellä.

Keskustelulokista löytyi yksi SDK-poikkeama. TypeScript SDK 2.4.0:n `serveStdio`
versio lakkaa tarkistamasta protokollaversiota ensimmäisen uuden pyynnön jälkeen, joten
tuettu versio päätyi palvelimelle sen sijaan, että olisi palautettu `-32022`. TypeScript-ratkaisussa lisätään merkitty pyyntökohtainen tarkistus. Katso
TypeScript-kortista
[TypeScript-kortti](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
lisätietoja.

Ominaisuuksien [matriisissa](capability-matrix.md) luetellaan kunkin ominaisuuden ja
kielen kohdalla sen osoittava testi, tapaukset, joiden odotetaan olevan
tukemattomia, ja syy siihen, miksi solun tila on UNVERIFIED.

Valinnainen [päivätty etähavainto](remote-observations/README.md) osoittaa
miksi tällä erolla on merkitystä: 5. joulukuuta Microsoft Learn kieltäytyi nykyaikaisesta
löytämisestä, kun taas erikseen valittu vanha yhteys neuvotteli versiosta 2025-06-18.
Tallenteet eivät muuta kurssin heinäkuun tavoitetta. Tavallinen laboratorio toimii edelleen ilman verkkoyhteyttä.

## Tasot ja työkalut vastaavat eri kysymyksiin

- **SDK-tasot.** SDK-luettelossa [SDK-luettelo](https://modelcontextprotocol.io/docs/sdk),
  Rust ja Ruby ovat tasolla 1 ja Java tasolla 2. Taso ei takaa
  laajennustukea: [SDK-tasojen sivulla](https://modelcontextprotocol.io/community/sdk-tiers)
  sanotaan, että Tasksin kaltaiset laajennukset "eivät ole pakollisia millään tasolla".
- **Kolme tarkistusta, kolme kysymystä.** Pakettien palautus kertoo: ”Ratkesivatko kiinnitetyt
  versiot?” [Inspector 2.18.0:n](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  onnistuminen kertoo: ”Vastasiko tämä palvelin tälle yhdelle asiakkaalle?” Onnistunut
  [ylävirran vaatimustenmukaisuuden](https://github.com/modelcontextprotocol/conformance)
  skenaario kertoo: ”Toimiiko palvelin kyseisen skenaarion odotusten mukaisesti?”
  Vaatimustenmukaisuusversio v0.1.16 julkaistiin 2026-03-27 eli ennen revisiota
  2026-07-28, joten tarkista, kattaako skenaario tavoittelemasi revision. Mikään
  näistä kolmesta ei kerro, mitä revisiota tietyssä yhteydessä käytettiin. Jälki
  kertoo sen.

## Suorita laboratorio

Suorita komennot hakemistosta [`solution/python`](solution/python/README.md), asenna kiinnitetty SDK
ja kokeile ensin uutta vertaisohjelmaa ja sitten vanhaa:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Odotettu tuloste:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Toinen komento päättyy tarkoituksella koodiin 1. Katso
[Python-ratkaisusta](solution/python/README.md) muut vertaisohjelmat: hiljainen,
virheellistä dataa lähettävä sekä käyttöoikeusvirheellä kieltäytyvä.

## Varmennus

Suorita hakemistosta `solution/python`:

```powershell
python -W error -m unittest -v test_migration
```

Odotuksena ovat `Ran 25 tests` ja `OK`. Testipaketti ei tarvitse verkkoyhteyttä, ja testit
jotka odottavat hiljaista vertaisohjelmaa, läpäisevät 0,5 sekunnin aikakatkaisulla nukkumisen sijaan. Se
tarkistaa myös, että:

- tallennetut ennen-, jälkeen- ja varaversiojäljet osoittavat versiot 2025-11-25,
  2026-07-28 ja tarkoituksellisen varaversioon siirtymisen, ja uusi tallenne vastaa niitä
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 hylkää `x-mcp-header` annotaation `float` parametrissa, kun
  rekisteröit työkalun (`test_x_mcp_header_is_validated_at_registration`).
  Määrittely [tools-määrittely](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  sallii annotaation vain kokonaisluku-, merkkijono- ja totuusarvoparametreissa.

Python-ratkaisun [README-tiedosto](solution/python/README.md#verify) yhdistää kaikki 25
testiä siihen, mitä ne osoittavat.

## Lähteiden alkuperä

- Määrittely 2026-07-28:
  [stdio-yhteensopivuus vanhempien versioiden kanssa](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP -yhteensopivuus vanhempien versioiden kanssa](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versiointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [elinkaari](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [työkalut](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  ja [muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, sekä
  `src/mcp/server/mcpserver/tools/base.py`.
  [v2.3.0-julkaisutiedoissa](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  kuvataan rekisteröinnin yhteydessä tehtävä `x-mcp-header` validointi (#3620).
- TypeScript-, C-#-, Java-, Rust-, Go- ja Ruby-lähteet on lueteltu kunkin
  [kortissa](#language-deltas).
- Kohdassa `solution/python` jäädytetyt vertaisohjelmat käyttävät vain vakiokirjastoa
  siirrossa lähetettäville tavuille, joten SDK:n päivitys ei voi muuttaa niiden lähettämää sisältöä.

Palaa [moduulin oppimispolkuun](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->