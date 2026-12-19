# Ydinarkkitehtuurin käsitteet

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPythonia **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspectoria **2.18.0**.
Tämä on arkkitehtuurioppitunti, joka käsittelee [jaettua sovellusta](../solution/README.md),
ei toista itsenäistä palvelinta.
Varaa aikaa 45–90 minuuttia, asennusta ja latauksia lukuun ottamatta. Lue ensin
[johdanto](../00-Introduction/README.md) ennen offline-harjoitusta
joka edellyttää myös [ratkaisun asennusta](../solution/README.md#run-without-external-services).

## Oppimistavoitteet

- Analysoi protokolla-, liiketoiminta-, data- ja infrastruktuurikerrokset.
- Selitä kunkin komponentin vastuualue.
- Suunnittele monivuokralainen relaatiotietokantaskeema.
- Toteuta yhteyspoolaus ja resurssien elinkaaren hallinta.
- Sovella virheenkäsittelyn ja lokituksen käytäntöjä.
- Arvioi arkkitehtuurin kompromisseja.

## Seuraa riippuvuuskaaviota

| Tiedosto | Vastuualue | Lue tämä saadaksesi tietoa |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, työkaluista, pääkäyttäjän tarkistuksista ja MRTR:stä | Pyyntöjen rajat |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Asetuksista, repositorio- ja upotusmallien protokollista sekä todellisista sovittimista | Resurssien elinkaari ja SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Vähittäiskaupan tauluista, avaimista, RLS:stä ja indekseistä | Tietojen eheys |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Virallisesta asiakkaasta, eksplisiittisestä löytämisestä ja kutsuista | Protokollan kulku isäntäpuolella |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Vain operaattorille tarkoitetusta upotusten tuonnista | Luku- ja kirjoitusoikeuksien erottelu |

`create_server(repository, embedder, principal)` yhdistää virallisen SDK:n
injektoituihin ulkoisiin riippuvuuksiin. Tuotantoympäristö luo todelliset sovittimet tiedostossa
`dependencies`; testit luovat valetoteutukset testipaketissa. Tuotantoympäristössä ei ole
ympäristömuuttujaa, jolla tietoturva poistettaisiin käytöstä tai tietokanta vaihdettaisiin valetietoihin.

Tuotantoympäristön elinkaari avaa yhteyspoolin ja HTTP-asiakkaan kerran ja sulkee ne
sammutuksen yhteydessä. Jokainen tietokantatoiminto hankkii oman yhteyden ja transaktion.
Älä säilytä varattua yhteyttä, myymälävalintaa tai haltijatunnusta
prosessinlaajuisessa "nykyisen käyttäjän" olioissa.

## Erota siirtoyhteyden elinkaari käyttöoikeuksista

MCP 2026-07-28 -pyynnöt ovat itsenäisiä. HTTP-yhteyden tai stdio-putken käyttäminen uudelleen
ei todenna uutta toimintoa. Paikallisen prosessin pääkäyttäjän määrittää
luotettu operaattori, ja kukin työkalukutsu antaa myymälän ja
kyselyparametrit.

Etäkäyttöä varten useille käyttäjille muodosta pääkäyttäjä kunkin HTTP-pyynnön yhteydessä
**validoidusta tunnisteesta**, ja käytä sitten kyseiseen pyyntöön rajattua pääkäyttäjää samassa palvelun
rajapinnassa. Älä tee siitä `ALLOWED_STORES` asiakkaan ohjattavissa äläkä käytä välitettyä otsaketta
identiteettinä ilman suojattua, todennettua yhdyskäytäväsopimusta.

Näitä rajattuja kyselyitä varten ei tarvita kutsujen yli säilyvää sovelluskahvaa. Jos
lisäät sivutuksen tai raportointitehtävän, tee kahvasta eksplisiittinen, läpinäkymätön, lyhytikäinen,
peruutettavissa oleva ja todennettuun kutsujaan, vuokraajaan, toimintoon ja
normalisoituihin argumentteihin sidottu. Tarkista käyttöoikeudet jokaisella haulla. Kahva ei ole haltijan
tunnistetieto eikä oikeus vaihtaa myymälää.

## Suunnittele tietokantakerros

Jokainen vuokraajalle kuuluva taulu sisältää `store_id`. Yhdistelmäviiteavaimet estävät
yhden myymälän rivikohtaa viittaamasta toisen myymälän tuotteeseen tai myyntiin.
Kyselyissä on eksplisiittinen myymälärajaus **ja niissä** käytetään RLS:ää lisäsuojana.

`PostgresRepository.connection` avaa `transaction(readonly=True)` ja kutsuu
`set_config('app.store_id', $1, true)`. Lopullinen `true` tekee kontekstista
transaktion paikallisen. Vahvistuksen, peruutuksen ja keskeytyksen on kaikkien vapautettava
yhteys siten, ettei seuraavan kutsujan myymälä jää siihen liitetyksi.

Suoritusaikainen rooli ei ole taulun omistaja, pääkäyttäjä eikä `BYPASSRLS` rooli. Sillä on vain
SELECT-oikeudet. Yhteyspooli rajoittaa samanaikaiset yhteydet viiteen ja
asettaa komennon aikakatkaisuksi kymmenen sekuntia/statement-aikakatkaisu. Nämä ovat esimerkkirajoja,
eivät yleispäteviä mitoitusohjeita.

## Valitse hyödylliset virheet ja telemetria

Odotetut syöte-, käyttöoikeus- ja riippuvuusvirheet muuttuvat työkalun virheiksi,
eivät tyhjiksi onnistuneiksi raporteiksi. Tietokannan/palveluntarjoajan tiedot pidetään operaattorin
diagnostiikassa vain puhdistettuina virhetyyppeinä. Työkalujen nimet ja kulunut aika ovat
turvallisia operatiivisia tunnisteita; raakakehotteet, SQL-arvot, tunnisteet ja asiakasrivit
eivät ole.

Raportointityökalu kirjoittaa puhdistetun rivimäärän stderr-virtaan Pythonin
`logging` moduulin kautta. Se ei lähetä MCP-lokitusilmoituksia: protokollan lokitus
(`logging/setLevel`, `notifications/message`) on vanhentunut versiossa 2026-07-28, joten
esimerkki ei ole riippuvainen SDK:n vanhentuneesta lokitusaputoiminnosta. Pyyntö, joka
sisältää `io.modelcontextprotocol/logLevel` metadata-avaimen, ei silti saa
protokollan lokitusilmoitusta. Operaattorin lokit pysyvät stderr-virrassa, jotta stdout sisältää vain MCP:n
JSON-RPC:tä.

## Harjoitus

Suorita [offline-testijoukko](../solution/README.md#run-without-external-services).
Seuraa yhtä onnistunutta raporttia ja yhtä tietokantavirhettä lähdekoodissa ja
testeissä. Piirrä sitten oma kerrosrajasi etäkäyttöön, jossa pääkäyttäjä todennetaan
tunnisteella, muuttamatta repositorion rajapintaa.

Vertaa jaetun skeeman RLS-ratkaisua vuokraajakohtaisiin erillisiin tietokantoihin. Käsittele
yhteyksien määrää, migraatioita, varmuuskopioiden palautusta, operaattorien virheitä ja vaikutusaluetta.
Selitä, miksi indeksihakujen pakottaminen tai yhteyspoolin kasvattaminen ilman mittauksia
voi heikentää suorituskykyä.

Tarkista vastauksesi: transaktion paikallinen myymäläasetus päättyy transaktion mukana,
mutta pooli voi käyttää yhteyttä uudelleen. Erillinen tietokanta vuokraajaa kohden tarjoaa
toisenlaisen eristysrajan, mutta lisää provisiointi- ja migraatiotyötä.

## Mitä opit

Jaa infrastruktuuri, älä implisiittistä käyttäjävaltuutta.
[Edellinen: johdanto](../00-Introduction/README.md) |
[Seuraava: tietoturva ja monivuokralaisuus](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->