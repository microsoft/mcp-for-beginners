# Tilattomat pyynnöt ja eksplisiittiset kahvat

Tämä oppitunti kohdistuu versioon [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Luo kori palvelimella A ja lisää sitten asiakirja palvelimella B. Tavallinen
vuorotteleva yhdyskäytävä vuorottelee pyyntöjen välillä ilman tahmeaa reititystä. Kori on
sovelluksen dataa, ei protokollaistunto.

## Oppimistavoitteet

- Etsi palvelin STDIO-yhteyden kautta ja valitse tuettu protokollaversio.
- Lähetä itsenäiset pyyntömetatiedot ja niitä vastaavat HTTP-reititysotsakkeet.
- Välitä palvelimen luoma kahva kutsujen välillä ja valtuuta jokainen käyttökerta.
- Korvaa Roots sallittujen luetteloon kuuluvalla asiakirja-argumentilla.
- Tarkastele `resultType`, yksityisiä välimuistivihjeitä ja versiointivirheitä siirrossa.

## Edellytykset

Suorita ensin [ensimmäisen palvelimesi](../01-first-server/README.md) ja
[ensimmäisen asiakkaasi](../02-client/README.md). Valitse yksi paikallinen toteutus:

| Kieli | Suoritusympäristö | Kiinnitetty SDK-versio | Ohjeet |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-ratkaisu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulaariset paketit 2.4.0; Node-sovitin 2.1.2 | [TypeScript-ratkaisu](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` ja ASP.NET Core -integraatio 2.4.1 | [C# ratkaisu](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (moderni API) | [Java-ratkaisu](solution/java/README.md) |
| Rust | Rust 1.100.1, edition 2024 | `rmcp` 3.12.1 | [Rust-ratkaisu](solution/rust/README.md) |

Pilviresursseja, mallin API:a tai yksityisiä tunnistetietoja ei tarvita. Ensimmäiset
vakaat, tukea tarjoavat SDK-julkaisut on dokumentoitu
[tuen vähimmäisversioiden taulukossa](../../working/mcp-2026-07-28-migration.md#sdk-support).
Näissä esimerkeissä käytetään uudempia, repositorion kohteiksi määritettyjä versioita sen sijaan, että ne palautettaisiin näihin
vähimmäisversioihin. Kaikki viisi palvelinta läpäisevät samat `test_protocol.py` ja
`test_transcript.py` siirtotason tarkistukset. Java- ja Rust-portit kattavat vain keskeisen
vaihdon: etsinnän, pyyntökohtaiset `_meta`, `-32022`, järjestetyt `tools/list`,
ja korin kahvan. Niiden README-tiedostoissa kerrotaan, mitä ne eivät kata.

## Suorita harjoitus

Noudata valitsemasi ratkaisukansion määritysohjeita. Käynnistä ensin asiakas:
se käynnistää oikean STDIO-palvelimen ja testaa etsintää sen sijaan, että olettaisi
paketin versionumeron todistavan yhteensopivuuden. HTTP-tilassa käynnistä palvelin yhdessä pääteikkunassa
ja suorita asiakas komennolla `--url http://127.0.0.1:8017/mcp` toisessa.

HTTP-ohjelma käynnistää kaksi toisistaan riippumatonta MCP-kuuntelijaa ja yhdyskäytävän yhdessä
prosessissa. Molemmat kuuntelijat käyttävät samaa rajattua sovellustietovarastoa. Ohjelma tulostaa:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Asiakas luo korin ja välittää sen arvaamattoman `basket_id` tunnisteen
`add_document` osoitteeseen `document: "guide"`. Tuloste sisältää `guide`; Python myös
tulostaa `Created on A; continued on B` (järjestyksen voi vaihtaa).
Protokollatestit varmistavat jokaisella kielellä, että luonti- ja jatkopyynnöt päätyvät eri
replikoihin.

Jokainen HTTP-pyyntö sisältää `Mcp-Method`, `MCP-Protocol-Version`-arvon ja, kun kyse on
`tools/call`, `Mcp-Name`-arvosta. Yhdyskäytävä säilyttää nämä otsakkeet; SDK tarkistaa
ne JSON-RPC-vaipan arvoihin. Metatiedot sisältävät protokollaversion, asiakkaan
ominaisuudet ja asiakastiedot jokaisessa **yksittäisessä** kutsussa.

## Tärkeät rajat

> [!WARNING]
> Julkiset merkkijonot `Bearer local-alice` ja `Bearer local-bob` ovat opetusnäytteitä
> eivätkä tuotantokäyttöön tarkoitettuja todennustietoja. Kuka tahansa paikallinen käyttäjä, joka tietää ne, voi
> esiintyä kumpana tahansa identiteettinä. Kaikki kuuntelijat sidotaan loopback-osoitteeseen, Host-otsaketta rajoitetaan,
> ja hyväksytään vain `http` Origin-otsakkeet kohteille `localhost` tai `127.0.0.1`.
> Tyhjät, virheelliset ja muut Origin-arvot hylätään. Älä paljasta näitä päätepisteitä
> äläkä välitä niitä tunnelin kautta.

STDIO-prosessiraja tarjoaa kiinteän identiteetin `local-process`.
Ei `clientInfo` eikä työkalun argumentti määritä identiteettiä. Tuntematon
HTTP-opetustunnistetieto hylätään ennen SDK-käsittelijää.

Kori kuuluu sen luojalle, vanhenee viiden minuutin kuluttua ja sisältää vain
sallittujen luettelossa olevia asiakirja-avaimia. Toinen identiteetti ei voi käyttää sitä. Ajattele
`basket_id` sitä lunastuskuittina, älä avaimena jonkun toisen koriin: se kertoo
palvelimelle, mitä koria tarkoitat, mutta ei todista, että saat käyttää sitä. Palvelin
tarkistaa jokaisella kutsulla soittajan identiteetin korin omistajaa vasten.
`../private.txt`
ei ole avattava polku vaan tuntematon avain. Lisäyksen toistaminen ei luo
kaksoiskappaleita. Tietovarastossa voi olla enintään 100 voimassa olevaa koria, ja se tyhjenee uudelleenkäynnistyksen yhteydessä.

Tämä **ei** ole esimerkki hajautetusta pysyväistallennuksesta: erilliset prosessit tarvitsisivat
jaetun tietokannan, jossa on atominen valtuutus ja päivitykset. Kahvan luonti
ei ole idempotenttia; älä yritä sitä uudelleen sokkona, jos vastauksen saaminen on epävarmaa.

## Yhteensopivuuden, välimuistien ja virheiden tarkastelu

Normaalituloksissa on `resultType: "complete"`Löytämisen/luettelotuloksissa näkyvät
SDK:n välimuistivihjeet; tässä harjoituksessa työkaluluettelot pidetään arvossa `ttlMs: 0`,
`cacheScope: "private"`. Välimuistia ei toteuteta eikä välimuistiosumien
eristystä taata. Älä koskaan jaa kutsujakohtaisia välimuistitietoja vain siksi, että metodin
nimi täsmää.

Testit lähettävät tuetun alueen ulkopuolisen version uudessa STDIO-prosessissa ja odottavat
`-32022`-arvoa, minkä jälkeen ne näyttävät kelvollisen HTTP-pyynnön version hylkäämisen jälkeen.
Python-asiakas näyttää lisäksi tämän vain luku -palautumistavan suoraan.
TypeScriptin automaattinen neuvottelu sallii vain arvon `2026-07-28`; C# kiinnittää kyseisen version.
Mikään toteutus ei siirry huomaamatta vanhaan kättelyyn.

Samat testit tarkistavat myös työkalujen vakaan järjestyksen, puuttuvat metatiedot (`-32602`),
ja ristiriitaiset nimetyt otsakkeet (`-32020`), yksityisen omistajuuden, kielletyt asiakirja-
avaimet, toistetut lisäykset ja varsinaisten SDK-asiakkaiden HTTP-metatiedot. Läpinäkyvä
testitallennin välittää pyynnöt oikeille SDK-palvelimille; se ei
korvaa niitä MCP-palvelimen valemallilla. Erilliset paloitetut pyynnöt kulkevat suoraan
yhdyskäytävän kautta ilman tallenninta. Puskuroitaessa pyyntöä TypeScriptin
yhdyskäytävä poistaa saapuvat kehystysotsakkeet, jotta `fetch` kehystää seuraavan yhteyden uudelleen.

## Inspector ja lähteiden alkuperä

Käytä kielikohtaisen README-tiedoston Inspector 2.18.0 -komentoja. Valitse nimenomaisesti
moderni tila: Inspectorin oletustila on vanha. `tools/list` pitäisi näyttää
`create_basket` ja `add_document`; `tools/call create_basket` palauttaa kahvan.
Inspector-komento käynnistää uuden STDIO-prosessin, joten kahva ei säily
erillisten CLI-kutsujen välillä. Käytä tähän työnkulkuun SDK-asiakasta tai testejä.

Rajapinnan taustalla olevat lähteet:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` ja
  `src/mcp/server/mcpserver/server.py`
  ([julkaisu](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([lähde](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([lähde](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Katso [versiointisäännöt](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
ja [vanhentuneiden ominaisuuksien rekisteri](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Tallennetut ajot ja rajoitukset löytyvät [siirtymäraportista](../../working/mcp-2026-07-28-migration.md).

## Mitä seuraavaksi

Jatka aiheeseen [käyttäjän syöte usealla edestakaisella kierroksella](../18-multi-round-trip/README.md),
palaa [moduulien oppimispolkuun](../README.md#your-learning-path), tai tutustu aiheeseen
[suorat palveluntarjoaja-asiakkaat](../03-llm-client/README.md) malli-integraatiota varten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->