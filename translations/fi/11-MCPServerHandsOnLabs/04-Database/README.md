# Tietokannan suunnittelu ja skeema

Tämä oppitunti on suunnattu [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPythonia **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspectoria **2.18.0**.
Tämän oppitunnin SQL liittyy tietokannan käyttöönottoon, ei itsenäiseen MCP-palvelimeen.
Varaa 45–90 minuuttia asennuksen ja valmistelun lisäksi. Suorita
[käyttöönotto](../03-Setup/README.md); käytännön harjoitus vaatii lisäksi
kertakäyttöisen PostgreSQL-asennuksen, pgvectorin `psql`ja valmisteluroolin.

## Oppimistavoitteet

- Suunnittele usean vuokralaisen vähittäiskaupan skeema.
- Käytä PostgreSQL:ää ja pgvectoria.
- Määritä RLS tietojen eristämistä varten.
- Luo synteettistä testidataa.
- Optimoi vähittäiskaupan kyselyitä mitattujen suorituskykysuunnitelmien perusteella.
- Toteuta ja varmista varmuuskopiointi-/ja palautusmenettelyt.

## Luo johdonmukainen vähittäiskaupan tietomalli

Lue [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) alusta loppuun ennen sen käyttöönottoa.
Se luo kuusi taulua, joissa on vuokralaisavaimet:

| Taulu | Tarkoitus | Tärkeä suhde |
| --- | --- | --- |
| `stores` | Vuokralaisten rekisteri | `store_id` ensisijainen avain |
| `products` | Tuotevalikoima, hinnat ja varasto | `(store_id, product_id)` |
| `customers` | Synteettiset asiakastietueet | `(store_id, customer_id)` |
| `sales` | Päivätyt asiakasostot | Yhdistetty asiakasviiteavain |
| `sale_items` | Tuotteen määrä ja hinta myyntihetkellä | Yhdistetyt myynnin ja tuotteen viiteavaimet |
| `product_embeddings` | Hakuvektorit | Yhdistetty tuotteen viiteavain |

Myyntihetken hinta kuuluu tuoteriville, joten myöhemmät luettelohintojen muutokset eivät
kirjoita historiallisia tuottoja uudelleen. Numeeriset rajoitteet estävät negatiiviset hinnat ja
varastomäärät sekä nollaa pienemmät tai nollan suuruiset myyntimäärät. Yhdistelmäavaimet estävät kauppojen väliset
viittaukset, vaikka kaupat käyttäisivät uudelleen samoja numeerisia tuote-/ja asiakastunnuksia.

Kaikissa kuudessa taulussa RLS on käytössä ja pakotettuna. SELECT-käytäntö vertaa `store_id`
transaktiokohtaista asetusta ja palauttaa tyhjän tuloksen, jos asetus on
puuttuva/tai tyhjä. `mcp_reader` Rooli saa vain SELECT-oikeuden.

## Valmistele eristetty harjoitustietokanta

Käytä eristettyä PostgreSQL-asennusta, jossa pgvector on saatavilla, ja
salasanalla suojattua loopback-kuuntelijaa tai hyväksyttyä yksityistä palvelua. Älä ota käyttöön
trust-todennusta, altista jaettua isäntää tai käytä tuotantotietokantaa uudelleen.

Luo operaattorina **uusi tyhjä, erillinen tietokanta** hyväksyttyjen
tietokantatyökalujesi avulla. Esimerkiksi PostgreSQL:n `createdb` ja `psql` työkalujen
ollessa asennettuina, valitse ensin tarkoitettu isäntä ja valmistelukäyttäjä suojatun
libpq-määrityksen kautta. Valmisteluidentiteetillä on oltava oikeus
luoda tietokanta, rooleja ja laajennus. Jaetussa klusterissa tarkista ensin, etteivät
roolien nimet `mcp_reader` ja `mcp_ingest` ole jo käytössä: roolit ovat
klusterin laajuisia.

Seuraavat komennot suoritetaan `solution`. Käytä salasanakehotetta tai suojattua
tunnistetietotiedostoa sen sijaan, että upottaisit salasanan komentoon:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` tulostaa tavallisesti onnistuttaessa ei mitään; jokainen `psql` komento päättyy merkkiin
`COMMIT`. Pysäytä, jos jokin komento epäonnistuu. Tiedostot luovat objekteja; ne eivät poista
olemassa olevia tietokantoja eivätkä huomaamatta korvaa aiempaa harjoitusympäristöä. Siemen vaatii
valmistelun pääkäyttäjän, koska pakotettu RLS koskee tavallisia omistajia.

Luo kyseisessä erillisessä klusterissa ei-omistava kirjautumisrooli, joka perii
`mcp_reader`. Käytä vuorovaikutteista salasanakehotetta, älä versionhallintaan tallennettua SQL-salasanaa:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Suorita psql:ssä `\password zava_app`ja myönnä sitten CONNECT-oikeus erilliseen harjoitustietokantaan
tietokantakäytäntösi mukaisesti. Pidä valmistelurooli
ja tietojen syöttörooli erillään roolista `zava_app`. Varmista, ettei ajonaikainen kirjautuminen voi
luoda objekteja skeemassa `public` tai `retail`; peruuta julkisen skeeman luontioikeudet
jos klusterisi oletukset yhä myöntävät niitä.

Upotusvaihetta varten luo **eri** kirjautumisrooli, joka perii `mcp_ingest`
ja aseta sen salasana vuorovaikutteisesti:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Skeema antaa tälle ryhmälle lukuoikeuden sekä INSERT-/ja UPDATE-oikeudet vain upotuksiin,
kauppakohtaisilla kirjoituskäytännöillä. Se ei myönnä kirjoitusoikeuksia myyntiin/tai asiakkaisiin
eikä jäsenyyttä ajonaikaiselle kirjautumiselle. Käytä tätä kirjautumista vain `INGEST_DATABASE_URL`.

Siementiedosto sisältää kaksi kauppaa, kolme tuotetta, synteettisiä asiakkaita ja
myyntejä, joiden loppusummat tunnetaan. Se ei sisällä **keksittyjä upotuksia**. Suorita se
erillisenä valmistelun pääkäyttäjänä; pakotettu RLS ei ole tarkoituksellinen peruste
myöntää kirjoitusoikeuksia ajonaikaiselle roolille.

## Varmista todellinen eristys

Määritä `TEST_DATABASE_URL` rajoitetulla ajonaikaisella kirjautumisella ja suorita
[reaaliaikainen RLS-testi](../solution/README.md#verify-real-postgresql-isolation).
Se tarkistaa puuttuvan kontekstin, molemmat kaupat yhden yhteyden poolissa, samanaikaiset
pyynnöt, peruutuksen jälkeisen siivouksen ja estetyt kirjoitukset.

Offline-transaktiomockit eivät todista RLS:ää. PostgreSQL-jäsennin ei todista,
että pgvector-laajennus on olemassa tai että roolien oikeudet ja käytännöt toimivat. Suorita
reaaliaikainen testi omassa tietokannassasi näiden ominaisuuksien tarkistamiseksi.

## Ymmärrä vektorien tallennus ja indeksit

Esimerkissä käytetään `vector(1536)`, kosinietäisyyttä ja HNSW-indeksiä. Tämä on
nimenomainen skeemavalinta, ei väite kaikkien mallien tulosteista. Tietojen syötössä ja
kyselyssä käytettävien upotusten on käytettävä samaa käyttöönoton/mallimääritystä ja ulottuvuutta.
Tutustu [semanttiseen hakuun](../07-Semantic-Search/README.md) ennen vektorien luomista.
Kosinietäisyys vertaa vektorien suuntia. Hierarchical Navigable Small World
(HNSW) on indeksi läheisten vektorien tehokkaaseen löytämiseen.

Rajatussa myyntikyselyssä on `(store_id, sold_on)` indeksi. Tuotekuvauksissa
on Generalized Inverted Index (GIN) kokotekstihakua varten. Yksinkertainen
yhdistetyn hybridiluokituksen kysely ei ehkä
käytä kumpaakaan teksti-/tai vektori-indeksiä optimaalisesti; pidä tarkka luokitus pienissä harjoituksissa,
ja arvioi sitten ehdokashaun/yhdistämistä ja vuokralaisvalikoivia kyselysuunnitelmia oikealla datalla.

Käytä `EXPLAIN (ANALYZE, BUFFERS)` edustavissa vain luku -kyselyissä testi-
tietokannassa. Vertaa kyselysuunnitelmia ja tuloksia ennen ja/jälkeen indeksoinnin. Älä pakota
`enable_seqscan=off`, aseta etuoikeutettuja palvelinasetuksia tavallisiin poolin
yhteyksiin äläkä esitä läpimenolukuja ilman mittauksia.

## Varmuuskopiointi- ja palautusharjoitus

Käytä hyväksyttyjä `pg_dump`työkaluja ja varmuuskopioi vain erillinen harjoitustietokantasi custom-muodossa. Palauta se
toiseen **tyhjään kertakäyttöiseen tietokantaan** komennolla `pg_restore`
ja pysäytä virheisiin. Roolit ovat klusteritason objekteja; luo rajoitetun
roolin jäsenyys uudelleen harkitusti ja tarkista oikeudet palautuksen jälkeen.

Varmista rivimäärät, tunnetut tuottosummat, vektorien ulottuvuudet, RLS:n esto ilman
kontekstia ja valtuutetun kaupan tulokset palautetusta tietokannasta. Tiedoston
oleminen levyllä ei tarkoita onnistunutta palautustestiä. Suojaa varmuuskopiotiedostot
arkaluonteisina tietoina ja noudata organisaatiosi säilytyskäytäntöä.

Tarkista ymmärryksesi: ajonaikainen kirjautumisrooli ei saa omistaa tauluja eikä ohittaa
RLS:ää. Siemen sisältää Seattlen liikevaihdon `"160.00"` kahdesta sadetakista;
reaaliaikainen testi varmistaa tämän oikeassa tietokannassa.

## Mitä opit

Skeeman eheys, vähimmät oikeudet, RLS ja transaktion rajaus tukevat
toisiaan. [Edellinen: käyttöönotto](../03-Setup/README.md) |
[Seuraava: palvelimen toteutus](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->