# Testaus ja virheenkorjaus

Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Arvioitu kesto:** 45–90 minuuttia asennusta lukuun ottamatta.
**Edellytys:** [Inspector](../13-mcp-inspector/README.md) ja suojausvaiheeseen, joka
kuvataan [oppimispolussa](../README.md#your-learning-path).

**Oppimispolku:**
[Edellinen: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Seuraava: käyttöönotto](../09-deployment/README.md).

Ennen kuin aloitat MCP-palvelimesi testaamisen, on tärkeää ymmärtää käytettävissä olevat työkalut ja virheenkorjauksen parhaat käytännöt. Tehokas testaus varmistaa, että palvelin toimii odotetusti, ja auttaa tunnistamaan ja ratkaisemaan ongelmat nopeasti. Seuraavassa osiossa esitellään suositeltuja tapoja MCP-toteutuksesi kelpoisuuden tarkistamiseen.

## Yleiskatsaus

Tällä oppitunnilla käsitellään oikean testaustavan ja tehokkaimman testaustyökalun valitsemista.

Kiinnitetty [ylävirran vaatimustenmukaisuustarkistus](../../.github/conformance/README.md) testaa nyt
molempia rooleja: 37 vaadittua palvelinskenaariota ja 32 vaadittua Python SDK -asiakasskenaariota
sekä negatiivisia kontrollitapauksia ja tallennettua verkkoliikennetodistusaineistoa. Lähtötasoon perustuva
palvelintyö kulkee silti läpi tunnetuista virheistään huolimatta; se ei ole puhdas
vaatimustenmukaisuustesti. Asiakaspuolen tarkistuksella ei ole virheiden lähtötasoa, eivätkä sen dokumentoidut
vanhan testimallin poikkeukset ole heinäkuun verkkoliikennetodisteita.

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Kuvailla erilaisia testaustapoja.
- Käyttää eri työkaluja koodisi tehokkaaseen testaamiseen.


## MCP-palvelinten testaaminen

MCP tarjoaa työkaluja palvelinten testaamiseen ja virheenkorjaukseen:

- **MCP Inspector**: Komentorivityökalu, jota voi käyttää sekä CLI-työkaluna että visuaalisena työkaluna.
- **Manuaalinen testaus**: Voit käyttää verkkopyyntöjen tekemiseen esimerkiksi curl-työkalua, mutta mikä tahansa HTTP:tä käyttävä työkalu käy.
- **Yksikkötestaus**: Voit testata sekä palvelimen että asiakkaan ominaisuuksia haluamallasi testauskehyksellä.

### MCP Inspectorin käyttäminen

Inspector on toteutettu Node.js:llä. Komento `npx` voi ladata paketin
jos sitä ei vielä ole paikallisesti saatavilla; npm saattaa tallentaa ladatun paketin välimuistiin.

Työkalu [MCP Inspector](https://github.com/modelcontextprotocol/inspector) auttaa sinua seuraavissa tehtävissä:

- **Palvelimen ominaisuuksien selvittäminen**: Tunnistaa automaattisesti käytettävissä olevat resurssit, työkalut ja kehotteet
- **Työkalujen suorituksen testaaminen**: Kokeilla eri parametreja ja tarkastella vastauksia reaaliajassa
- **Palvelimen metatietojen tarkastelu**: Tarkastella palvelimen tietoja, skeemoja ja määrityksiä

Rakenna [TypeScript first server](../01-first-server/solution/typescript/README.md)
ja suorita sen hakemistossa seuraava komento:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Komento käynnistää Inspectorin ja valitun paikallisen palvelimen. Siirry
näytettyä linkkiä pitkin verkkokäyttöliittymään, valitse moderni protokollakausi ja
muodosta yhteys palvelimen työkalujen, resurssien ja kehotteiden tarkastelemiseksi.

Seuraavassa kuvassa näkyy Inspector 0.10.2 ennen paikalliseen palvelimeen yhdistämistä;
nykyinen käyttöliittymä saattaa näyttää erilaiselta.

![Aiempi Inspector-näkymä, jossa Node stdio -palvelimeen ei ole muodostettu yhteyttä.](../../../../translated_images/fi/connect.141db0b2bd05f096.webp)

Voit käyttää tätä työkalua myös CLI-tilassa, jolloin lisäät `--cli` attribuutin. Tässä on esimerkki työkalun suorittamisesta "CLI"-tilassa, jossa luetellaan kaikki palvelimen työkalut:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Jos npm-rekisteristäsi ei löydy Inspector 2.18.0:aa, käytä
[lähdekoodista kääntämisen ohjeita](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pelkän CLI:n vaihtoehtona.

### Manuaalinen testaus

Sen sijaan, että testaisit palvelimen ominaisuuksia Inspector-työkalulla, voit käyttää myös HTTP:tä hyödyntävää asiakasta, kuten curlia.

Modernit HTTP-pyynnöt ovat toisistaan riippumattomia. Niihin ei kuulu alustusvaihetta eikä
protokollaistunnuksen tunnusta. Käynnistä [perustason todennettu TypeScript-palvelin](../11-simple-auth/code/basic/typescript/README.md)
osoitteessa `http://127.0.0.1:8000/mcp`, määrittämällä `MCP_TOKEN` molemmissa komentotulkeissa paikallisesti luodun
salaisuuden. Seuraavassa Bash-esimerkissä käytetään curlia; PowerShellissä
käytä `curl.exe` ja vastaavaa ympäristömuuttujien syntaksia.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Onnistuneet verkkoliikennetulokset sisältävät `resultType: "complete"`. Myös etsintä- ja luettelovastaukset
sisältävät välimuistin metatietoja, kuten `ttlMs` ja `cacheScope`. Inspector ja SDK:n
apumetodit voivat normalisoida nämä kentät pois: tarkista raakatason vastaukset
verkkoprotokollan sopimuksen kelpoisuutta varmistaessasi. Tukemattomista versioista palautetaan virhe
`-32022`. Puuttuvat tunnistetiedot johtavat HTTP 401 -vastaukseen; hylätyt Host- ja Origin-otsakkeet
johtavat 403-vastaukseen. Esimerkissä ei ole erillistä GET-virtaa.

Käytä [automaattista JS- ja/TS-protokollatestiä](../tests/javascript/README.md) näiden sopimusten
toistettavaan tarkistamiseen ilman pilvitunnistetietoja.

### Yksikkötestaus

Luo työkaluillesi ja resursseillesi yksikkötestejä varmistaaksesi, että ne toimivat odotetusti. Tässä on esimerkki testikoodista.
Asenna [yhteiset Python-testivaatimukset](../tests/python/README.md),
tallenna tämä esimerkki nimellä `test_example.py`ja suorita se samassa ympäristössä:

```sh
python -m pytest -q test_example.py
```

Onnistunut suoritus ilmoittaa yhdestä testistä.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

Edellä oleva koodi tekee seuraavaa:

- Hyödyntää pytest-testauskehystä, jonka avulla voit luoda testejä funktioina ja käyttää assert-lauseita.
- Luo MCP-palvelimen, jossa on `add` työkalu.
- Käyttää `assert` lausetta tiettyjen ehtojen täyttymisen tarkistamiseen.

Lisää esimerkkejä on kohdassa [Python SDK:n luettelometodien testit](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Edellä olevan tiedoston avulla voit testata omaa palvelintasi varmistaaksesi, että ominaisuudet luodaan odotetusti.

Kaikissa tärkeimmissä SDK:issa on vastaavat testausosiot, joten voit mukauttaa ohjeet valitsemaasi suoritusympäristöön.

### Kolme työkalua, kolme kysymystä

Yhden työkalun onnistunut tulos ei vastaa toisen työkalun kysymykseen:

| Todiste | Mihin kysymykseen se vastaa | Mitä se ei todista |
| --- | --- | --- |
| Onnistunut kutsu Inspector 2.18.0:ssa | Saako tämä asiakas yhteyden tähän palvelimeen ja yhden tuloksen? | Mitä protokollaversiota käytettiin tai miten palvelin käsittelee virheelliset syötteet |
| Pakettien palautus | Asentuiko kiinnitetty SDK-versio? | Että koodi käyttää modernia rajapintaa tai neuvottelee `2026-07-28` |
| Onnistunut ylävirran vaatimustenmukaisuusskenaario | Täyttääkö palvelin yhden nimetyn määritysvaatimuksen? | Että työkalusi ovat oikein tai että suorittamattomat skenaariot läpäisevät testin |

Tämä tietovarasto suorittaa CI:ssä kiinnitetyn ylävirran vaatimustenmukaisuustarkistuksen. Oppaassa
[vaatimustenmukaisuustarkistukseen](../../.github/conformance/README.md) kerrotaan täsmällinen
pakettiversio, commit ja skenaariot, ja siinä on tarkoituksella rikkinäinen
palvelin, jonka on saatava työ epäonnistumaan. Käytä sitä mallina omalle CI:llesi: kiinnitä
testipaketti, kirjaa suoritetut skenaariot ja pidä mukana yksi negatiivinen testitapaus.

## Testaa ymmärryksesi

Miksi testata virheellistä työkalun argumenttia? Näin tarkistetaan, että virheellinen syöte tuottaa
virheen eikä sitä tulkita onnistuneeksi tulokseksi.

## Yhteenveto

Käytä Inspectoria vuorovaikutteiseen tutkimiseen, raakaa HTTP:tä verkkoliikenteen yksityiskohtiin ja
automaattisia testejä toistettaviin tarkistuksiin.

## Esimerkit 

- [Java-laskin](../samples/java/calculator/README.md)
- [.NET-laskin](../samples/csharp/README.md)
- [JavaScript-laskin](../samples/javascript/README.md)
- [TypeScript-laskin](../samples/typescript/README.md)
- [Python-laskin](../samples/python/README.md)

## Lisäresurssit

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Seuraavaksi

- Seuraava: [Käyttöönotto](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->