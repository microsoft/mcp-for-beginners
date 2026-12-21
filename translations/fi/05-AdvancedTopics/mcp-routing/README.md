# Reititä MCP-työkalupyynnöt

Tämä oppitunti kohdistuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Pythonia **3.13.17** ja `mcp` **2.3.0** moduulin
[vaatimuksista](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, pois lukien asetukset, lataukset,
ja pilviprovisiointi. Suorita ensin [Moduuli 09](../../09-CaseStudy/README.md)
ja valmistele [paikallinen testiympäristö](../README.md#run-and-validate).
Reititys valitsee kohteen, joka käsittelee pyynnön.
Kuormituksen hallinta hidastaa tai hylkää uutta työtä, kun palvelu saavuttaa kapasiteettinsa.
Idempotentti toiminto voidaan toistaa ilman lisävaikutuksia.

## Oppimistavoitteet

- Toteuta sisältöön perustuva reititys tunnettuihin palveluihin.
- Erota sovellustason reititys HTTP-metodin/nimen perusteella tehtävästä reitityksestä.
- Suunnittele kuormantasaus aikarajojen, terveystarkistusten ja kuormituksen hallinnan avulla.
- Toteuta valtuutus ennen taustajärjestelmän valintaa.

## Suorita esimerkki

Edistynyt [palvelin](../../../../05-AdvancedTopics/samples/advanced_server.py) tarjoaa
`route_query` in virallisen MCP SDK:n kautta. Sen topic-enum valitsee
yhden kahdesta tunnetusta taustajärjestelmästä, `weather` tai `security`, ja palauttaa sekä tekstin että
lähdetunnisteen. Ei-tuetut kohteet hylätään skeeman validoinnissa.

Komennolla `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Asiakas tulostaa protokollan löytämistiedot ja fixture-asiakirjat; se ei
kutsu `route_query`. Testi kutsuu kyseistä työkalua arvoilla `security` ja tarkistaa, että
tuloksen `source` on `security`; se tarkistaa myös, että mielivaltainen URL-osoite
hylätään. Odota pytestin onnistumis-/epäonnistumisyhteenvetoa. Jos `mcp` ei voida tuoda,
aktivoi ympäristö kohdassa [moduulin määritys](../README.md#run-and-validate).

Silta [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
osoittaa mallin valitsevan tämän työkalun eksplisiittisellä sallittujen luettelolla ja hyväksynnällä
ennen kuin isäntä suorittaa kutsun. Malli ei voi antaa mielivaltaista
kohde-URL-osoitetta tai muuttaa sallittuja työkaluja.

## Reititystasot

| Taso | Vastuu |
| --- | --- |
| MCP:n HTTP-siirtokerros | Yhdistä `Mcp-Method`/`Mcp-Name` toimintoon |
| Sovelluskäytäntö | Tarkista identiteetti, käyttöoikeudet, syötteet ja kohteet |
| Sisältöreititin | Valitse pyydetyn aiheen käyttöoikeudet täyttävä taustajärjestelmä |
| Kuormantasaaja | Valitse terve replika valtuutettujen taustajärjestelmien joukosta |
| Palveluntarjoajan asiakas | Rajaa pyynnöt; käytä palvelukohtaisia tunnistetietoja |

Reititysotsakkeet eivät ole identiteettiväitteitä. Älä käytä mallin luomia otsakkeita
käytäntöjen ohittamiseen. Aihe tai asiakirjan nimi valitsee kontekstin, ei oikeuksia.

## Skaalaa päätöksenteko turvallisesti

Käytä eksplisiittisiä reitityssääntöjä ennen mallipohjaisen luokittelijan käyttöönottoa.
Mittaa luokittelijan virheet, viive ja kustannukset merkittyjä kyselyitä vasten. Jos
luokittelija ei pysty tekemään varmaa valintaa, ilmoita eksplisiittisesti, ettei pyyntöä tueta,
tai pyydä tarkennusta
[usean edestakaisen viestin pyynnön (MRTR)](../mcp-protocol-features/README.md)avulla. Kun kyseessä on
MRTR, palvelin pyytää syötettä ja asiakas yrittää uudelleen vastauksella.
Älä lähetä arkaluonteisia tietoja huomaamatta toiselle palveluntarjoajalle.

Valtuutetussa taustajärjestelmässä käytä kuormantasaukseen mitattua jonon pituutta, viivettä ja terveystietoja
Rajoita samanaikaisuutta ja uudelleenyrityksiä; ulkoisia
sivuvaikutuksia aiheuttavan työkalukutsun on oltava idempotentti ennen vikasietoista siirtymää. Sulakekatkaisijoiden on ilmoitettava
palvelun olevan poissa käytöstä, eikä niiden pidä palauttaa keksittyjä tuloksia.

MCP ei enää tarjoa affiniteettiin protokollaistuntoa. Sijoita tarvittava
useiden kutsujen välinen tila valtuutettuun jaettuun taustajärjestelmään ja välitä
[palvelimen luoma kahva](../mcp-root-contexts/README.md). Löytämistietojen ja työkalujen
luettelot eivät saa vaihdella yhteyden mukaan.

## Harjoittele

Lisää kolmas sallittujen aiheiden joukkoon kuuluva aihe ja testaa sen reitti sekä mielivaltaisen
URL-osoitteen hylkääminen. Suunnittele kahden replikan taustajärjestelmä ja määritä sen aikaraja,
samanaikaisuuden yläraja, terveystarkistuskäytäntö ja uudelleenyrityssäännöt. Paikallinen esimerkki ei
mittaa kuormitusta eikä testaa hajautettua vikasietoista siirtymää; testaa nämä
käyttöönotossasi ennen kuin luotat niihin.

## Tarkista ja kertaa

Voiko malli valita tässä esimerkissä mielivaltaisen taustajärjestelmän URL-osoitteen? Ei. Työkalu
hyväksyy vain `weather` ja `security` aiheita. Reititys valitsee kohteen
käytäntöjen tarkistamisen jälkeen; reititysvalinta itsessään ei ole valtuutus.

## Seuraavaksi

**Edellinen:** [eksplisiittinen konteksti](../mcp-root-contexts/README.md) ·
**Seuraava:** [kutsu mallia suoraan](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->