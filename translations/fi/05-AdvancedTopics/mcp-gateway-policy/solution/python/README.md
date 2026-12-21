# Yhdyskäytäväkäytäntö Pythonissa

> Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käynnistä käytäntöyhdyskäytävä, MCP-palvelin ja palveluntarjoajan tynkäpalvelu loopback-osoitteessa ja
seuraa, kuinka isäntäasiakas peilaa otsakkeita, laajentaa käyttöoikeusalueita, välittää jäljityksen ja yrittää uudelleen
turvallisesti kadonneen kirjoituspyynnön. Lue [oppitunnin yleiskatsaus](../../README.md) ensin.

## Edellytykset ja määritys

Käytä Python 3.13.17:ää. Tässä hakemistossa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS:ssa/Linuxissa aktivoi komennolla `source .venv/bin/activate` sen sijaan.
Ainoa versiolukitus koskee MCP SDK 2.3.0:aa. Laboratorio tuo lisäksi moduulit `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`ja `opentelemetry-api`, jotka
kyseinen SDK-julkaisu asentaa.

## Suorita

```powershell
python -W error client.py
```

Asiakas käynnistää palveluntarjoajan, MCP-palvelimen ja yhdyskäytävän vapaissa
loopback-porteissa, suorittaa yhden läpikäynnin ja tulostaa viisi JSON-riviä. Vertaa niitä
odotettuun tulosteeseen [odotettu tuloste](../../README.md#run-the-lab).

Jos haluat pitää pinon käynnissä ja lähettää omia pyyntöjäsi, suorita
`python gateway.py --port 8765`. Se tulostaa yhdyskäytävän URL-osoitteen ja laboratorion myöntäjän,
ja jatkaa suoritusta, kunnes painat Ctrl+C. Luo toisessa tämän hakemiston päätelaitteessa
laboratoriotunniste tätä yhdyskäytävää varten:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Lähetä se muodossa `Authorization: Bearer <token>` oppitunnissa kuvattujen reititysotsakkeiden
kanssa. Yhdyskäytävä hylkää kaikki pyynnöt, joissa on `Origin` otsake,
joten käytä muuta kuin selainasiakasta, kuten `curl`.

## Tiedostot

| Tiedosto | Sisältö |
| --- | --- |
| `gateway.py` | Käytäntöyhdyskäytävä, `running_stack()` apumoduuli ja vastausten katoamista aiheuttava virhe. |
| `server.py` | `MCPServer` sekä `get_forecast` ja `book_slot`, idempotentti `BookingStore`ja `ProviderStub`. |
| `client.py` | `HostClient`: otsakkeiden peilaus, rajattu käyttöoikeuksien laajennus, jäljityskonteksti ja turvalliset uudelleenyritykset. |
| `tokens.py` | Laboratorion myöntäjä: HS256-tunnisteet, käyttöoikeusalueiden hierarkia, suostumus ja koodinvaihto `iss`. |
| `tracing.py` | W3C:n `traceparent` jäsennys, matkatavaroiden suodatus ja muistissa oleva janaloki. |
| `test_gateway.py` | 44 testiä, ryhmiteltynä kriteerin mukaan. |

## Varmista

```powershell
python -W error -m unittest -v test_gateway
```

Odotuksena on, että kaikki 44 testiä läpäistään. Ne toimivat ilman verkkoyhteyttä ja sitoutuvat vain `127.0.0.1` osoitteeseen
dynaamisissa porteissa. `python -m pytest -q` suorittaa samat testit.

| Testiluokka | Kriteeri |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, ja protokollaversio vastaavat pyynnön runkoa; `tools/list` ilman `Mcp-Name` läpäisee. |
| `McpParamTests` | Kelvollinen `Region` annotaatio, virheelliset annotaatiot ja otsakkeen/rungon ristiriidat. |
| `AuthorizationTests` | Myöntäjän, kohdeyleisön, vanhenemisajan ja allekirjoituksen virheet (401) ovat erillisiä käyttöoikeusalueiden virheistä (403); otsakkeet eivät koskaan myönnä käyttöoikeuksia. |
| `StepUpTests` | Haaste, suostumus, käyttöoikeusalueiden yhdistäminen, yksi uudelleenyritys, kieltäytyminen, rajatut uudelleenyritykset ja RFC 9207 `iss`. |
| `TraceTests` | Sama jäljitystunnus ja yläsolmulinkit palveluntarjoajan läpi; mukana pidetään `tracestate`, arkaluonteiset matkatavarat pudotetaan. |
| `DroppedResponseTests` | Uusi pyyntötunnus samalla toimintotunnisteella luo yhden varauksen. |
| `DemoTests` | `client.py` tulostaa oppitunnissa dokumentoidun tulosteen. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->