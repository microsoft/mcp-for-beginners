# Löytäminen ei ole sama asia kuin luottamus Pythonissa

> Tässä oppitunnissa käytetään määritystä [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tarkista paikallinen rekisteriluettelo ja kiinnitä ihmisen hyväksymät työkalumääritelmät,
ja käsittele työkalujen tulosteita lainattuina tietoina. Lue [laboratorion yleiskatsaus](../../README.md)
ensin.

## Edellytykset ja käyttöönotto

Käytä Python 3.13.17:ää. Tässä hakemistossa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS:ssä/Linuxissa aktivoi komennolla `source .venv/bin/activate` sen sijaan. Ainoa
kiinnitetty versio on MCP SDK 2.3.0. Skeematarkistus käyttää `jsonschema`, jonka SDK
asentaa jo valmiiksi.

## Suorita

```powershell
python -W error client.py
```

Asiakasohjelma tarkistaa kolme luetteloa hakemistossa `fixtures`, käynnistää `server.py` stdio-yhteyden kautta kolme kertaa ja tulostaa JSON-raportin. Vertaa sitä
odotettuun tulosteeseen
[odotettu tuloste](../../README.md#run-the-lab).

Valinnainen osio on Beta ja vapaaehtoinen. Jokainen suoritus käynnistää testipalvelimen vapaassa
`127.0.0.1` portissa ja pysäyttää sen:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Tiedostot

| Tiedosto | Tarkoitus |
| --- | --- |
| `trust_gate.py` | Luettelon tarkistus, pakettien yhteensovitus, alkuperään perustuva sallittujen luettelo, määritelmien tiivisteiden laskenta, työkalurajoitin ja lainattu tuloste |
| `server.py` | Testipalvelin `MCPServer` . Suorita se komennolla `--variant trusted` tai `--variant changed` stdio-yhteyden kautta. Valinnaista osiota varten `loopback_http` tarjoaa sen osoitteessa `127.0.0.1` AI Catalogin ja Server Cardin kanssa. |
| `client.py` | Kolmen suorituksen esittely |
| `server_card.py` | Betan valinnaisen osion kortin nouto ja tarkistus sekä vertailu kohteeseen `server/discover` |
| `server_card_elective.py` | Suorittaa valinnaisen osion yhdellä korttiversiolla |
| `skill_gate.py` | Skills-valinnaisen osion isäntäpään portinvartija: manifestin tarkistukset, alkuperään sidotut hyväksynnät, tarpeen mukaan tehtävät varmennetut luvut ja `allowed-tools` käyttöoikeuksien myöntäminen |
| `fixtures/skills.json` | Kolme tallennettua `skills/list` tilannekuvaa: luotettu, tiedosto lisättynä ja kuvaus muutettuna |
| `test_discover_vs_trust.py` | 37 offline-testiä |
| `fixtures/` | Kelvollinen luettelo, virheellinen luettelo, väärän nimiavaruuden luettelo sekä paikallisen paketin metatiedot ja sen `mcp-name` tunniste |
| `schema/` | Lukitut rekisteri- ja Server Card -skeemat, niiden lisenssit ja [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) URL-osoitteineen, commit-tunnisteineen ja SHA-256-tiivisteineen |

## Varmista

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Testejä pitäisi läpäistä 37. Voit suorittaa ne myös komennolla
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testit eivät käytä muuta verkkoa kuin `127.0.0.1` eivätkä tunnistetietoja, eikä testipalvelin
kirjoita koskaan mihinkään. Useimmat yhdistävät saman prosessin sisällä toimivaan palvelimeen. Valinnaisen osion
testit käynnistävät HTTP-testipalvelimen vapaassa loopback-portissa, ja dokumentoidun skriptin
testit suorittavat `client.py` ja `server_card_elective.py` aliprosesseina siten, että
varoitukset käsitellään virheinä.

| Testiluokka | Mitä se osoittaa |
| --- | --- |
| `ListingTests` | Kelvollinen luettelo läpäisee tarkistuksen. Virheellinen luettelo ei läpäise lukittua skeemaa, ja väärän nimiavaruuden luettelo epäonnistuu nimiavaruuden ja omistajuuden tarkistuksessa. Samankaltaiset nimiavaruudet, pakettien yhteensopimattomuudet, väärät npm- tai OCI-tunnisteet, versioalueet ja muuttuneet skeematavut hylätään. |
| `DiscoveryIsNotPermissionTests` | Löydettyä työkalua ei voi kutsua ennen kuin se on sallittujen luettelossa. `readOnlyHint` ei anna hyväksyntää. Hyväksyntä määräytyy määritetyn alkuperän, ei `serverInfo`. |
| `ToolPoisoningTests` | Muuttumaton määritys hyväksytään. Muutettu kuvaus, uusi työkalu tai pelkkä huomautuksen muutos estetään, kunnes ihminen hyväksyy sen. Muuttunut tuloste ja injektoitu teksti pysyvät alkuperätietoineen lainattuna datana. |
| `ServerCardElectiveTests` | Betan valinnainen osio: oikea kortti vastaa `server/discover` eikä anna mitään käyttöoikeuksia, poikkeava kortti häviää vertailussa kohteelle `server/discover`, virheellinen kortti ei läpäise skeemaa, tavallinen HTTP loopbackin ulkopuolella torjutaan, ja luettelomerkinnässä on oltava täsmälleen toinen seuraavista: `url` tai `data`. |
| `DocumentedScriptsTests` | Molemmat skriptit suoritetaan komennolla `-W error`, eivät kirjoita mitään stderr-virtaan ja tulostavat keskeiset tulokset. |

Palaa takaisin [laboratorion yleiskatsaukseen](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->