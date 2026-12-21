# Python-migraatiokortti

> Tämä oppitunti kohdistuu [MCP-spesifikaatioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä tätä korttia siirtääksesi Python-MCP-palvelimen ja -asiakkaan SDK 1.x:stä
(25.11.2025 ja sitä aiemmista versioista) MCP Python SDK 2.3.0:aan (2026-07-28). Python on
laboratorion suoritettava polku. Jokainen katkelma ja jälki tässä ajettiin versiolla `mcp==2.3.0`
Python 3.13:ssa. Virallinen opas on
[Siirtyminen v2:een](https://py.sdk.modelcontextprotocol.io/migration/).

## Palvelin: `FastMCP` muuttuu muotoon `MCPServer`

Oppaan
[FastMCP nimetty uudelleen MCPServeriksi](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
osiossa kerrotaan uudelleennimeämisestä. Pakettia `mcp.server.fastmcp` ei enää ole versiossa
2.3.0.

```python
# Before: SDK 1.x
from mcp.server.fastmcp import FastMCP

server = FastMCP("modern-weather")
```

```python
# After: SDK 2.3.0 (solution/python/modern_peer.py)
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Työkalun sisällä `ctx.fastmcp` on nyt `ctx.mcp_server`. Muuten `@server.tool()`
funktiot eivät muutu. stdio-tilassa `server.run()` vastaa
`server/discover` ja pyyntökohtainen `_meta` vuoden 2026-07-28 versiota, ja hyväksyy yhä
vanhemman asiakkaan `initialize` kättelyn. Siksi yksi prosessi voi
tuottaa sekä alla olevat ennen- että jälkeen-jäljet.

## Asiakas: eksplisiittinen kerroksittain rakentaminen muuttuu muotoon `Client(target)`

Versiossa 1.x rakensit kolme kerrosta itse: siirtokerroksen, istunnon ja
`initialize` kättelyn. Tämä kerroksittain rakentaminen toimii edelleen versiossa 2.3.0, ja se käyttää yhä versiota
2025-11-25. Näin laboratorio tallentaa ennen-jäljen (`capture_before` kohdassa
`probe_client.py`).

```python
# Before: explicit transport, session, and handshake
from mcp import ClientSession, StdioServerParameters, stdio_client

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        init = await session.initialize()  # always 2025-11-25 here
        result = await session.call_tool("get_forecast", {"city": "Seattle"})
```

Versiossa 2.3.0 `Client` hoitaa kaikki kolme kerrosta ja valitsee protokollan käyttämällä `mode`
([Asiakkaan oletustila on mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Mitä verkossa lähetetään ensin | Kohteeseen `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (oletus) | `server/discover`. Vanhanmallisessa vastauksessa varatapa vaihtuu tilaan `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Ei mitään. Asiakas ottaa version käyttöön kokeilematta sitä. | `2026-07-28` |
| `"legacy"` | `initialize`, tavu tavulta kuten versiossa 1.x. | `2025-11-25` |

Kolmannessa sarakkeessa näkyy tulostettu `client.protocol_version` ajettaessa
katkelma kullakin tilalla. Kenttä `mode` ja sen dokumenttimerkkijono ovat riveillä
`mcp/client/client.py` L335–342, ja `Client.__aenter__` (L452–475) haarat
käsittelevät sitä näin: `"legacy"` kutsuu `initialize`, `"auto"` kutsuu `negotiate_auto`, ja
kiinteä versio kutsuu `adopt` kokeilematta (L467).

### Kaksi oletusta, jotka on hyvä tietää ennen niihin luottamista

- **`mode="auto"` siirtyy varatilaan lähes minkä tahansa virheen yhteydessä.** `negotiate_auto`
  (`mcp/client/_probe.py` L52–114) kutsuu `initialize()` jokaisen JSON-RPC-
  virheen yhteydessä, paitsi -32022-virheen silloin, kun yhteistä versiota ei ole (L71–81). HTTP:n kautta
  siirtokerros muuntaa pelkän 401-vastauksen JSON-RPC-virheeksi, joten puuttuva tunniste
  alentaa yhteyden versiota. Testi
  `test_sdk_auto_mode_downgrades_on_a_bare_401` kirjaa tämän. Laboratorion
  `negotiate()` on tiukempi: käyttöoikeusvirhe tai HTTP 401/403 ei koskaan valitse
  aikakautta.
- **Kiinteän version `mode` asetus ei lähetä koetusta.** Vanhan palvelimen kanssa, joka ei tarkista
  versiota `initialize`, ensimmäinen pyyntö on varsinainen `tools/call`, ja vanha
  palvelin suorittaa sen. SDK hylkää vastauksen jälkikäteen, koska tuloksesta puuttuu
  versio `resultType`. Testi
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` osoittaa, että
  kutsu suoritettiin ennen kuin asiakas huomasi asian. Jos sivuvaikutuksilla on merkitystä, tee ensin koetus
  käyttäen `negotiate()` tässä laboratoriossa tai käytä `mode="auto"` omaa todennuksen
  käsittelyäsi.

Koetuksen aikakatkaisu tiedostossa `mode="auto"` on `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Se ei ole `Client` argumentti, joten laboratorion
`negotiate()` käyttää `probe_timeout` sen sijaan arvoa, ja testit käyttävät 0,5 sekuntia.

## Tallennettu jälki

Tässä on sama `get_forecast` kutsu samaan `modern_peer.py`:een, tiedostosta
toimitetut jäljet. Rivien pituutta on lyhennetty komennolla `…`.

**Ennen** (`traces/before-2025-11-25.jsonl`): kättely ja sen jälkeen pelkät pyynnöt.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Jälkeen** (`traces/after-2026-07-28.jsonl`): yksi koetus ja sen jälkeen jokainen pyyntö
sisältää oman `_meta`versionsa, ja jokaisessa tuloksessa on `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Uudelleennimetyt tuonnit eivät paljasta tätä. Jälki paljastaa: ei `initialize`-kättelyä eikä
`notifications/initialized`-kättelyä, vaan versio jokaisessa pyynnössä. `prove_revision()`
Tiedosto `probe_client.py` lukee jäljen ja palauttaa `legacy 2025-11-25` ensimmäisen tiedoston
ensimmäisen jäljen ja `modern 2026-07-28` toisen jäljen.
`test_committed_traces_prove_old_and_new` tarkistaa tämän, ja
`test_fresh_captures_match_the_committed_traces` epäonnistuu, jos uusi tallenne
eroaa toimitetuista tiedostoista.

## SDK 2.3:n tarkistukset `x-mcp-header` työkalua rekisteröitäessä

Vuoden 2026-07-28 työkalusivulla sanotaan `x-mcp-header` ”SAA käyttää vain
primitiivityyppisiä parametreja (kokonaisluku, merkkijono, totuusarvo). Parametrit, joiden
tyyppi on number, eivät ole sallittuja”
([Työkalumääritykset](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Versiosta 2.3.0 alkaen SDK valvoo tätä työkalua rekisteröitäessä, ei asiakkaan
kutsuessa sitä. Versio
[2.3.0:n julkaisutiedoissa](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
sanotaan `@mcp.tool()`, `add_tool`, ja `Tool.from_function` aiheuttavat poikkeuksen
`InvalidSignature` (PR:ssä #3620). Asennetussa SDK:ssa poikkeuksen aiheuttava kohta on rivillä
`mcp/server/mcpserver/tools/base.py` L109, ja säännöt ovat riveillä
`mcp/shared/inbound.py` L191–232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` osoittaa asian: `float`
parametri aiheuttaa poikkeuksen määrittelykoristeessa, kun taas sama annotaatio `str`
parametrille rekisteröityy. Jos 1.x-palvelimessa oli otsakeannotaatio `float`,
`str | None`, lista- tai enum-parametrille, tuonti epäonnistuu nyt. Valinnaisen otsakkeen kohdalla
julkaisutiedoissa annetaan ohje
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Muita vastaan tulevia uudelleennimeämisiä

Oppaan [migraatio-ohjeen](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` tilalla on nyt `MCPError`
  ([McpError nimetty uudelleen](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` on poistettu. Käytä `streamable_http_client`tai välitä
  URL-merkkijono kohteeseen `Client`
  ([streamablehttp_client poistettu](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` ja `httpx-sse` on korvattu nimillä `httpx2`
  ([httpx2-muunnos](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Jos stdio-työnkulkusi käyttää palvelimen käynnistämää näytteenottoa, tiedonkeruuta tai
  juuria, oppaan mukaan tulee välittää `mode="legacy"`. Vuoden 2026-07-28 yhteys
  hylkää ne virheellä `NoBackChannelError`.

## Suorita jaettu keskustelujälki

Oppitunnin [tilattoman ytimen oppitunnissa](../../17-stateless-core/README.md) on yksi
[verkossa kulkeva keskustelujälki](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) joka jokaisen
kielen palvelimen on toistettava. Suorita komennot
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Odotettu tulos: `Ran 1 test` ja `OK`. Tulos havaittiin tätä korttia varten.

Suorita sitten tämän laboratorion testikokoelma hakemistosta
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (katso sen
[README-tiedosto](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Odotettu tulos: `Ran 20 tests` ja `OK`.

Palaa takaisin [oppitunnin yleiskatsaukseen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->