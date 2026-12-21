# Parhaat käytännöt ja optimointi

Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPythonia **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspectoria **2.18.0**.
Suorita [jaettu ratkaisu](../solution/README.md) ennen huipennusta.
Varaa 45–90 minuuttia, käyttöönottoon ja valmisteluun kuluvaa aikaa lukuun ottamatta. Käy ensin läpi edeltävät
laboratoriotyöt. Reaaliaikaiset haku-, tietokanta-, paketointi- ja pilvitehtävät edellyttävät
niihin liittyviä valinnaisia riippuvuuksia.

## Oppimistavoitteet

- Sovella mittauksiin perustuvia suorituskyvyn optimointeja.
- Vahvista sovelluksen, identiteetin, verkon ja tietokannan suojarajoja.
- Suunnittele skaalautuvia käyttöönottomalleja.
- Luo valvonta-, ylläpito- ja palautusmenettelyt.
- Hallitse kustannuksia peittelemättä virheitä.
- Osallistu MCP-yhteisön toistettavien parannusten tekemiseen.

## Optimoi näyttöön perustuen

Säilytä nimetyn kyselyn ja tenantin rajat virityksen aikana. Aloita
kyselysuunnitelmista, yhteyspoolin odotusajoista ja palveluntarjoajan viiveistä tunnetulla aineistolla. Säilytä tulosten tarkkuus
ja tenanttien eristys, kun vertaat indeksi-, välimuisti- tai luokittelumuutosta.

Älä poista peräkkäistä skannausta käytöstä yleisesti, määritä etuoikeutettuja palvelinasetuksia
tavallisissa yhteyspoolin yhteydenotoissa tai kasvata poolin rajoja pelkän suoritinmäärän perusteella. Ota huomioon
jokainen replika, sisäänottoprosessi, ylläpitotehtävä ja alavirran kiintiö.
Aikakatkaisujen ja peruutusten on tehtävä palautus ja vapautettava yhteydet.

Välimuisti luo uuden tietorajan. Avaimita tulokset tenantin, valtuutuksen kannalta olennaisen
identiteetin/käytäntöversion, kyselyn argumenttien ja mallin/korpuksen version mukaan, soveltuvin osin.
Rajaa välimuistin koko ja säilytysaika. Käyttöoikeuksien peruutukset ja tietojen päivitykset edellyttävät välimuistin mitätöintiä.
Opetussovellus välttää tarkoituksella prosessikohtaista, yleistä tulosten/upotusten välimuistia,
joten mikään piilotettu välimuisti ei voi vuotaa yhden tietovaraston tuloksia toiseen.

## Säilytä tietoturvamalli

Tutustu [tietoturvalaboratorioon](../02-Security/README.md) ennen minkään verkon kautta käytettävän
päätepisteen avaamista. Tuotantotarkistuslistaan kuuluvat ajantasaiset OAuth-metatiedot,/PKCE/resurssi-
indikaattorit, liikkeeseenlaskijan vastauksen tarkka validointi, kohdeyleisön tarkistukset, tunnuksen
välittämisen estäminen, Host- ja/Origin-otsakkeiden/DNS-suojaus, vähimmät käyttöoikeudet, parametroidut SQL-kyselyt,
tenant-turvalliset avaimet ja todelliset RLS:n negatiiviset testit.

Mikään mallin/työkalun argumentti ei anna pääsyä tietovarastoon. Jatkokäsittelyn tunnisteen on oltava
eksplisiittinen, kutsujakohtainen, rajattu, vanheneva ja peruutettavissa, ja valtuutus on
tarkistettava uudelleen jokaisella käyttökerralla. Älä koskaan muuta requestStatea, etsintää, tietokanta-asetusta
tai pysyvää yhteyttä identiteettitunnisteeksi.

Pidä suoritusympäristön, sisäänoton, migraation, varmuuskopioinnin ja käyttöönoton identiteetit erillään.
Kierrätä tunnistetiedot hyväksyttyä ylläpitäjän työnkulkua käyttäen ja varmista, etteivät vanhat
tunnistetiedot/tai tunnisteet enää toimi. Älä kierrätä oikeita tunnistetietoja tai heikennä
tietoturva-asetuksia opetusohjelman oletustestikomennossa.

## Suunnittele luotettavaa operointia

Ota käyttöön muuttumattomia artefakteja, joihin liittyvät lähderevisio, riippuvuuksien ratkaisu,
suoritettujen testien näyttö ja tunnetut puutteet. Tarkista protokollan toiminta uudelleen SDK-päivitysten jälkeen:
etsintä, vaaditut tulostyypit, versio-ongelmat, MRTR ja pyyntömetatiedot
ovat havaittavaa toimintaa, eivät pelkkä pakettiversion tarkistusruutu.

Ylläpidä testattua varmuuskopion/palautusohjetta, vikasietosuunnitelmaa ja palautettavaa artefaktia; määritä
päivystysvastuullinen, säilytyskäytäntö ja rajattu uudelleenyrityskäytäntö. Budjetoi lokit,
tietokannan tallennustila,/indeksit, upotukset, verkkoyhteydet ja joutokäyntikapasiteetti. Palveluntarjoajan
virhe ei oikeuta palauttamaan keksittyjä upotuksia tai väittämään tulosta onnistuneesti tyhjäksi.
tulokseksi.

Pilvikäyttöönotto, isäntien yhteentoimivuus ja palvelutasotavoitteet edellyttävät
tarkistuksia vastaavassa ympäristössä.

## Huipennuksen arviointi

| Tehtävä | Hyväksymisen näyttö |
| --- | --- |
| Käynnistä virallinen asiakasohjelma | Ajantasainen etsintä ja jäsennelty raportti, jossa näkyvät odotetut siemenmäärät |
| Esittele MRTR | Kyselykierros ilman tietokantatyötä; hyväksy ja peruuta -tulokset |
| Hylkää luvaton tietovarasto | Ei tietovaraston/palveluntarjoajakutsua ja selkeä virhe |
| Varmista SQL-parametrien sidonta/konteksti | Offline-sopimustestit sekä todellinen yhden yhteyden poolin RLS-testi |
| Vertaa hakutuloksia | Valtuutetut semanttiset/yhdistelmätulokset ja mitattu relevanssijoukko oikeilla upotuksilla |
| Viritä kyselyä | Ennen- ja/jälkeen-suunnitelmat, sama oikeellisuus ja realistiset viivetiedot |
| Paketoi sovellus | Tarkistetun levykuvan sisältö, ei-root-suoritusympäristö, ei upotettuja tunnistetietoja |
| Suunnittele etäkäyttöönotto | Testattu tunnisteen/Origin-/tenant-raja ennen sisääntulon avaamista |
| Harjoittele operointia | Palautuksen tulos, palautuskriteerit, hälytyksestä vastaava ja tunnistetiedot poistava telemetria |

Tee kaikki soveltuvat tarkistukset ennen kuin katsot huipennuksen valmiiksi.
Pelkkä offline-testikokonaisuuden läpäiseminen ei osoita reaaliaikaisen tietokannan/tai pilven toimintaa
eikä tuotantovalmiutta.

## Osallistu vastuullisesti

Avaa muutoksia, joissa on minimaalinen toistettava esimerkki, nykyinen SDK-/määrityksen versio ja selkeät
testikomennot sekä kunkin esimerkin lähde. Käytä repositorion
[osallistumisohjetta](../../CONTRIBUTING.md) ja
[tietoturvakäytäntöä](../../SECURITY.md) sopivan ilmoituskanavan valitsemiseen.

Jatkotyönä voit lisätä yhden rajatun liiketoimintaraportin tai arvioida toista
hakustrategiaa. Älä laajenna palvelinta mielivaltaisiin SQL-kyselyihin vain
tehdäksesi demosta joustavamman.

## Mitä opit

Kokonaisuus yhdistää ajantasaiset MCP-mekanismit, eksplisiittisen toimivallan, yhtenäisen
tietokantamallin, todelliset hakusovittimet ja näyttöön perustuvan operoinnin.
[Edellinen: valvonta](../11-Monitoring/README.md) |
[Seuraava: moduuli 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->