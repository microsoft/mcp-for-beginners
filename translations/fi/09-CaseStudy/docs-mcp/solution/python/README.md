# Dokumentaatiohaku ja opintosuunnitelmat MCP:n avulla

Käytä virallista MCP:n Python SDK:ta dokumentaation hakemiseen ja
viikko viikolta etenevän opintosuunnitelman laatimiseen. Molemmat komentoriviskenaariot toimivat oletusarvoisesti oikeaa paikallista
MCP-palvelinta vasten ilman tunnistetietoja tai verkkoyhteyttä asennuksen jälkeen.
Samat asiakkaat tukevat etäkäyttöisiä Streamable HTTP -päätepisteitä.

Tämä oppitunti kohdistuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä ratkaisu tukee [dokumentaatiotapausta](../../README.md), joka on
keskitason harjoitus, johon on varattu 45–90 minuuttia asennusaikaa lukuun ottamatta. Suorita ensin
asiakkaan [esittely](../../../../03-GettingStarted/02-client/README.md)
ensin. Asiakas pyytää hakua, ja paikallinen palvelin tarjoaa pienen,
kuratoidun viitejoukon. Alla oleva esittely yhdistää asiakkaan paikalliseen palvelimeen
Streamable HTTP:n kautta käyttäen `--server`. Ilman `--server` (tai käyttäen
`--server demo`), asiakas käynnistää paikallisen palvelimen ja viestii
vakiosyötteen ja -tulosteen kautta (stdio) sen sijaan.

## Edellytykset ja asennus

Käytä Python-versiota 3.10 tai uudempaa. Tämä esimerkki testattiin Python 3.13.17:llä ja
`mcp==2.3.0`. Tästä hakemistosta:

```shell
python -m venv .venv
```

Aktivoi ympäristö:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Azure OpenAI -mallia, Azure-tunnistetietoja tai maksullista käyttöönottoa ei tarvita.

## Käynnistä offline-palvelin

Käynnistä tästä hakemistosta demo loopback-osoitteessa aktivoidussa päätteessä:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Jätä se käyntiin harjoitusten ajaksi ja suorita alla olevat asiakaskomennot
toisessa aktivoidussa päätteessä samassa hakemistossa. Pysäytä palvelin painamalla Ctrl+C,
kun olet valmis. Loopback hyväksyy yhteydet vain omalta koneeltasi; tässä demossa
ei ole todennusta, eikä se sovellu tuotantokäyttöön.

## Skenaario 1: Dokumentaation hakeminen

Suorita vuorovaikutteinen haku:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Kirjoita `Azure Functions`, `Key Vault`tai `MCP`; lopeta kirjoittamalla `exit` tai `quit` .
Toistettavissa oleva yksittäinen kysely:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Palvelin `demo_server.py` tarjoaa työkalun `microsoft_docs_search` käyttäen
`MCPServer`. Se hakee pienestä kuratoidusta viitejoukosta ja merkitsee
jokaisen vastauksen `OFFLINE DEMO`; se ei väitä hakevansa ajantasaista Learn-sisältöä.
Hakuehtoja vastaamattomasta aiheesta ilmoitetaan selkeästi: "Paikallisia viitteitä ei löytynyt".
Yksittäisen kyselyn komennon tulosteessa pitäisi olla `MCP 2026-07-28: server discovery verified.`
ja `OFFLINE DEMO` tulos, joka sisältää Azure Functions -yleiskatsauksen URL-osoitteen.

## Skenaario 2: Opintosuunnitelman luominen

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Jätä argumentit pois, niin voit syöttää aiheen ja keston vuorovaikutteisesti. Kesto on
rajattu 1–12 viikkoon etäpyyntöjen rajoittamiseksi. Asiakas hakee
perusteita ensimmäiselle viikolle, oppaita väliviikoille ja projektin/katsauksen
viimeiselle viikolle. Yhden viikon suunnitelma alkaa perusteista.

Tuloste sisältää osion jokaiselle viikolle sekä työkalun dokumentaatiosisällön,
mukaan lukien lähde-URL-osoitteet. Tämä on deterministinen hakuun perustuva suunnitelma, **ei**
LLM:n luoma vastaus tai varmennettu sertifiointiohjelma. Tulokset voivat olla päällekkäisiä
eri viikkojen välillä; offline-demossa on tarkoituksella vain muutama viite. Tarkista
lähteet ja mukauta harjoituksia oppimistavoitteisiisi.
Tarkista yllä olevan komennon tulosteesta `# Study plan: Azure Functions` ja osiot
`## Week 1` – `## Week 4`. Nollan viikon arvo hylätään ennen yhteyden muodostamista.

## Vianmääritys

- **`No module named mcp`:** Aktivoi virtuaaliympäristö ja suorita yllä olevat
  asennuskomennot uudelleen käyttäen samaa `python` suoritettavaa tiedostoa.
- **Aktivointi estetään PowerShellissä:** Suorita virtuaaliympäristön
  tulkki suoraan käyttäen `-m pip` asennukseen sekä molempiin palvelimen
  ja asiakkaan yllä oleviin komentoihin ja korvaa `python` arvolla `.\.venv\Scripts\python.exe`.
- **Paikallisia viitteitä ei löytynyt:** Kokeile `Azure Functions`, `Key Vault`tai `MCP`.
  Offline-demo ei hae mielivaltaisia aiheita.
- **Etäkohteen haku epäonnistuu:** Tarkista URL-osoite ja palveluntarjoajan tukema versio.
  Käytä `--legacy-server` tarkoituksella vain vanhemmassa päätepisteessä; se ei
  todista nykyisen protokollan tukea.
- **Hakutyökalu puuttuu:** Varmista, että valittu palvelin tarjoaa työkalun
  `microsoft_docs_search`; kaikissa MCP-palvelimissa ei ole kyseistä työkalua.
- **Paikallisen stdio-palvelun haku aikakatkaistaan:** Windowsissa Python 3.13.14:llä ja
  `mcp==2.3.0`, oletusdemo aikakatkaistiin `server/discover` -vaiheen aikana yhdessä
  ympäristössä. Asettamalla arvoksi `$env:PYTHONUNBUFFERED = "1"` PowerShellissä saatiin
  jotkin stdio-kutsut onnistumaan kyseisessä ympäristössä, mutta kaikkia aikakatkaisuja ei
  poistettu. Käytä sen sijaan [loopback HTTP -palvelinta](#start-the-offline-server) jos kutsu epäonnistuu edelleen
  . Tulokset voivat vaihdella muissa kokoonpanoissa.

## Nykyaikaiset etäpalvelimet

Valitse oma nykyaikainen päätepiste komennolla `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Yllä oleva [offline-palvelin](#start-the-offline-server) on yksi esimerkki. Pidä se
sidottuna loopback-osoitteeseen; siinä ei ole todennusta.

Asiakas käyttää versiota **MCP 2026-07-28** nimenomaisesti. Se lähettää `server/discover`,
varmistaa palvelimen `supportedVersions`ja käyttää saatua tulosta, luettelee työkalut ja
kutsuu sitten työkalua `microsoft_docs_search`. Pelkkä SDK:n päivämäärätila voi alustaa haun paikallisesti, joten nimenomainen
asetus on `send_discover` tärkeä palvelimen tarkistamisessa.
Nykyaikaista `initialize` kättelyä ei ole. SDK toimittaa pyyntökohtaiset metatiedot
ja HTTP-reititysotsakkeet, kuten `Mcp-Method` ja `Mcp-Name` työkalukutsuja varten.

Hylätty haku päättyy prosessin nollasta poikkeavaan poistumiskoodiin. Asiakas ei koskaan
siirry automaattisesti vanhempaan versioon. Tekstisisältöä ei oleteta JSON-muotoiseksi; pelkät rakenteiset
tulokset sarjallistetaan, ja työkalujen virheet, tyhjät tulokset sekä muut kuin tekstimuotoiset
sisällöt, joita ei tueta, aiheuttavat selkeän virheen eivätkä tuota onnistunutta opintosuunnitelmaa.

## Microsoft Learn: Nimenomainen yhteentoimivuus vanhojen versioiden kanssa

Päivänä **3. joulukuuta 2026**, todellinen SDK-pyyntö kohteeseen
`https://learn.microsoft.com/api/mcp` palautti
`Method 'server/discover' is not available.` Live-haku ja kahden viikon suunnitelma
onnistuivat vain nimenomaisella yhteentoimivuudella vanhan version kanssa; neuvottelussa sovittiin versioksi **2025-06-18**.
Tämä ei todista, että ulkoinen palvelu tukee MCP 2026-07-28 -versiota.

Joulukuun [5. päivän protokollahavainnot](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
säilyttävät nykyaikaisen haun virheen ja erillisen vanhan version kättelyä koskevan/luettelon
. Niissä havaittiin jälleen versio 2025-06-18 kutsumatta mitään työkalua. Nämä päivätyt
tallenteet täydentävät joulukuun 3. päivän havaintoa, eivät korvaa sitä.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Nämä ovat vain lukuun tarkoitettuja verkkokutsuja. `--legacy-server` tulostaa neuvotellun
version stderr-tulosteeseen ja edellyttää, että päätepiste on valittu nimenomaisesti. Käytä sitä vain, kun
aiot testata vanhempaa ulkoista palvelinta, älä nykyisen version tuen varmentamiseen.
Kun palveluntarjoaja päivittää palvelunsa, poista lippu ja suorita tiukka hakutarkistus uudelleen.
Näitä Learn-kyselyitä varten ei tarvita API-avainta tai Azure-tiliä.

## Toistettava offline-validointi

Suorita projektin juurihakemistosta tämän esimerkin riippuvuuksien asentamisen jälkeen:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testit käynnistävät oikeita `MCPServer` instansseja, käyttävät asennettua `Client`-pakettia ja
syöttävät vain dokumentaatiopalveluntarjoajan tulosteita. HTTP-testit tarkastavat loopback-yhteyden kautta
lähetetyt pyynnöt: haku, työkalujen luettelointi,/kutsuminen, versiometatiedot,
`Mcp-Method`, `Mcp-Name`sekä alustuskättelyn tai istunto-otsakkeen puuttuminen. Lisäksi testataan CLI-aliprosesseja, stdio-oletusta, viikoittaista
sisältöä, syöterajoja ja virheiden välittymistä. Testit eivät ota yhteyttä pilvipalveluihin.
Ne eivät ota yhteyttä pilvipalveluihin.

Offline-testit eivät osoita, että VS Code, todennetut palveluntarjoajat tai
kolmansien osapuolten pilvikäyttöönotot tukevat kohdeversiota.

## Skenaario 3: Dokumentaatio editorissa

Katso natiivin Copilot-asennuksen ohjeet `mcpServers` esimerkistä
[editorin sisäisessä läpikäynnissä](../scenario3/README.md). Mukana tuleva
[määritystiedosto](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) käyttää editorin hallinnoimaa `servers`
muotoa vain yhteensopivuuden säilyttämiseksi olemassa olevan Local-harnessin kanssa; älä käytä sitä natiivina
työtilan juuritason `.mcp.json`määrityksenä. VS Code käsittelee protokollayhteensopivuuden itse, joten
pelkkä määritystiedosto ei vahvista kohdeversion tukea.

## Lähteet

- [Virallinen Python SDK, versio v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Asiakkaan toteutus](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Istunnon haun toteutus](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 -versiointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learnin MCP-palvelin](https://github.com/MicrosoftDocs/mcp)

## Seuraavaksi

Palaa [tapaustutkimukseen](../../README.md#check-your-understanding) vertaillaksesi
paikallisia ja etähakuja tai kokeile valinnaista [VS Code -haaraa.](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->