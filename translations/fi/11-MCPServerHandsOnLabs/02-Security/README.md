# Tietoturva ja monivuokraus

Tässä oppitunnissa käytetään versiota [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPython-versiota **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspectoria **2.18.0**.
Lue ajantasaiset [valtuutusvaatimukset](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [tietoturvan parhaat käytännöt](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
sekä [suoritettava sovellus](../solution/README.md).
Varaa 45–90 minuuttia asennukseen ja latauksiin kuluvan ajan lisäksi. Lue ensin
[arkkitehtuurilaboratorio](../01-Architecture/README.md) ; eristämisen käytännön tarkistus edellyttää myös erillistä tietokantaa
tarkistuksen lisäksi tarvitset dedikoidun tietokannan kohteesta [laboratorio 04](../04-Database/README.md).

## Oppimistavoitteet

- Toteuta ja varmista RLS monivuokraajaisen datan eristämiseksi.
- Suunnittele todennus ja valtuutus Microsoft Entra ID:n avulla.
- Määritä auditointilokitus asianmukaisella tietosuojalla.
- Sovella syvyyssuuntaista puolustusta sovelluksessa ja tietokannassa.
- Vahvista kontrollit järjestelmällisillä testeillä.
- Seuraa tietoturvatapahtumia ja määritä toimintamenettely.

## Määritä luottamusraja

Toimitettava sovellus on **vain stdio-käyttöinen**. Sen luotettu paikallinen käyttäjä antaa
`DATABASE_URL` ja `ALLOWED_STORES`. Työkalujen argumentit, ehdotuspyyntöjen vastaukset, asiakasmetadata ja haettu tuoteteksti ovat epäluotettavia. Mikään niistä ei voi lisätä myymälää käyttäjän sallittujen luetteloon. Käytä erillistä prosessia ja rajoitettua tietokantatunnistetietoa kutakin paikallista tietoturvarajaa varten.
asiakasmetadata ja haettu tuoteteksti ovat epäluotettavia. Mikään niistä ei voi lisätä myymälää käyttäjän sallittujen luetteloon. Käytä erillistä prosessia ja rajoitettua tietokanta
tunnistetietoa kutakin paikallista tietoturvarajaa varten.
tunnistetietoa kutakin paikallista tietoturvarajaa varten.

`Principal.authorize` suoritetaan jokaisen työkalutoiminnon yhteydessä ennen tietokannan/palveluntarjoajan
käyttöä. MRTR hankkii puuttuvan myymälävalinnan, mutta ei koskaan myönnä käyttöoikeutta.
Kutsuja voi lähettää mielivaltaisen ehdotuspyynnön vastauksen, joten valtuutus tarkistetaan
uudelleen valinnan jälkeen. Aiempi työkalukutsu, etsintävastaus, yhteys
tai läpinäkymätön jatkotila ei todista henkilöllisyyttä.

## Kerrosta tietokannan kontrollit

Tarkista [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) ja
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Käytä ei-omistajaa ja ei-superkäyttäjää olevaa ajonaikaista kirjautumistunnusta, joka perii `mcp_reader`,
   ei ole `BYPASSRLS`eikä sillä ole kirjoitus- tai skeemanluontioikeuksia.
1. Ota RLS käyttöön ja pakota se kaikissa vuokraajakohtaisissa tauluissa, myös upotuksissa
   ja rivikohdissa. Yhdistelmäviiteavaimet sisältävät vuokraaja-avaimen.
1. Käytä SELECT-käytäntöjä, joissa puuttuva/tyhjä myymäläasetus aiheuttaa eston.
1. Aloita vain luku -transaktio ennen kontekstin asettamista komennolla
   `set_config('app.store_id', $1, true)`.
1. Sido kaikki kyselyarvot. Tarjoa nimettyjä toimintoja, älä kutsujan SQL:ää tai mielivaltaisia
   taulu-/saraketunnisteita.
1. Rajoita päivämääräväliä, tulosten määrää, yhteyspoolin kokoa ja suoritusaikaa.

Mukautettu PostgreSQL-asetus **ei ole todennusmekanismi**. Jokainen
tietokannan kirjautumistunnuksen haltija voi ehkä asettaa sen. Sovelluksen on pidettävä
tietokantatunnistetietonsa salassa, hylättävä luvattomat myymälät ja oltava tarjoamatta mielivaltaista
SQL-reittiä. Vahvempaa suojaa varten, jos sovellus vaarantuu, käytä
erillisiä vuokraajakohtaisia tunnistetietoja/tietokantoja tai tietokannan valvomaa henkilöllisyyden määritystä.

`FORCE ROW LEVEL SECURITY` ei rajoita superkäyttäjiä eikä `BYPASSRLS` rooleja.
Käyttöönotossa ja tietojen syötössä käytetään erillistä operaattorin käyttöoikeutta. Älä koskaan lisää näitä
tunnistetietoja MCP-isännän määritykseen. Esimerkki lukee vain synteettisiä asiakkaiden
nimiä; henkilötietojen lisääminen edellyttää tietojen luokittelu- ja säilytyskäytäntöjen tarkistamista.

## Suunnittele etäkäytön HTTP-valtuutusraja

Paikallinen käyttäjä ei yksin riitä Azure Container Appsille tai jaetulle HTTP
palvelimelle. OAuth välittää käyttöoikeuden tunnisteiden avulla; **myöntäjä** luo tunnisteen ja
sen **yleisö** määrittää tarkoitetun vastaanottajan. Proof Key for Code
Exchange (PKCE) sitoo valtuutuskoodin sen pyytäneeseen asiakkaaseen.
Sivustojen välinen pyyntöväärennös (CSRF) huijaa selaimen lähettämään ei-toivotun pyynnön;
palvelinpuolen pyyntöväärennös (SSRF) huijaa palvelimen hakemaan ei-toivotun
kohteen. DNS-uudelleensidonta muuttaa nimenselvityksen tuloksia ja ohjaa pyynnön tahattomaan osoitteeseen. Transport Layer Security
Pyyntö (TLS) suojaa
verkkoliikennettä. Toteuta nämä kontrollit ennen päätepisteen avaamista:

| Osa-alue | Vaadittu suunnittelu |
| --- | --- |
| Suojatun resurssin etsintä | Julkaise RFC 9728 -metadata ja hyödyllinen `WWW-Authenticate` haaste; asiakkaat löytävät luotetun valtuutuspalvelimen metadatan RFC 8414:n tai OpenID Connect -etsinnän avulla. |
| Valtuutuskoodivirta | Käytä OAuth 2.1:tä, PKCE:tä S256:lla, täsmällistä uudelleenohjaus-URI:n vastaavuutta, CSRF-suojausta sekä kertakäyttöistä, lyhytikäistä tilaa. |
| Resurssi-ilmaisimet | Sisällytä RFC 8707:n mukainen resurssi-ilmaisin `resource` sekä valtuutus- että tunnistepyyntöihin ja määritä siinä MCP-palvelimen kanoninen URI. |
| Tunnisteen vahvistaminen | Vahvista jokaisessa pyynnössä allekirjoitus/algoritmi, luotettu myöntäjä, MCP-palvelimen yleisö, vanhenemisaika/sekä not-before-aika ja toimintokohtaiset käyttöoikeusalueet; yhdistä vahvistettu henkilöllisyys myymälöihin palvelinpuolella. |
| Myöntäjän vastauksen vahvistaminen | Tallenna vahvistettu odotettu myöntäjä PKCE-pyynnön yhteyteen. Vertaa mahdollisesti annettua myöntäjää `iss` täsmällisesti, myös virhevastauksissa, ennen koodin lähettämistä tunnistepäätepisteeseen. Hylkää puuttuva myöntäjä `iss` jos metadata ilmoittaa sen `authorization_response_iss_parameter_supported=true`; jos sitä ei ilmoiteta ja se puuttuu, määritys sallii jatkamisen. Älä normalisoi myöntäjän merkkijonoa. |
| Asiakkaan rekisteröinti | Suosi Client ID Metadata Documents -määrityksiä (CIMD) tai ennalta rekisteröintiä, jos niitä tuetaan. Dynaaminen asiakasrekisteröinti on vanhentunut, eikä se ole uuden esimerkin oletus. Käsittele haettua metadataa epäluotettavana ja suojaudu SSRF:ltä ja DNS-uudelleensidonnalta. |
| Alavirran tunnistetiedot | Älä koskaan välitä asiakkaan MCP-käyttöoikeustunnistetta PostgreSQL:lle tai Foundrylle. Hanki erillinen, asianmukaisesti rajatun käyttöoikeuden alavirran tunniste/tunnistetieto. |
| Verkkoraja | Käytä TLS:ää, vahvista Host ja Origin nimenomaisia sallittujen luetteloita vasten, hylkää virheelliset Origin-arvot, suojaa DNS-selvitys ja pidä paikalliset kuuntelijat loopback-osoitteessa. Origin-arvon puuttuminen ei ole todennus. |
| Suostumus ja käyttöoikeusalue | Pyydä vähiten tarvittavat oikeudet ja laajenna niitä vain nykyistä toimintoa varten. Välityspalvelin tarvitsee käyttäjän asiakaskohtaisen suostumuksen ennen kolmannen osapuolen valtuutusta. |

Käytä SDK:n ajantasaista tilatonta Streamable HTTP -tukea ja nykyisen protokollan
asiakkaita. Raakatason HTTP-pyynnöt edellyttävät yhteensopivia reititysotsakkeita (`Mcp-Method`,
ja `Mcp-Name` nimettyjen toimintojen osalta), versiometadataa sekä Authorization-otsaketta
jokaisessa pyynnössä. Älä palauta käyttöön kättelyä, istuntotunnusta, vanhaa SSE-päätepistettä
tai pysyvää `logging/setLevel` asetusta.

Tässä oppitunnissa käsitellään etäkäytön rajaa; sovellus ei sisällä tunnisteen
vahvistinta eikä pilvipäätepistettä. Testaa valtuutuspalvelimen, yhdyskäytävän ja Entra
yhteentoimivuutta todellisessa käyttöönotossa, myös kielteisillä testeillä.

## Auditoi ja validoi

Säilytä operaattorin auditointitapahtumat valtuutuksen epäämisistä, työkalun tuloksesta, kestosta
ja ei-arkaluonteisesta korrelaatiotunnisteesta. Rajoita käyttöoikeuksia ja säilytysaikaa.
Älä kirjaa lokiin haltijatunnisteita, yhteysmerkkijonoja, täydellisiä argumentteja, tuotteen
upotuksia tai asiakastietoja. Lokiviesti on tutkinnan todiste
eikä todiste siitä, että PostgreSQL esti käyttöoikeuden.

Suorita [offline-testit](../solution/README.md#run-without-external-services)
estettyjen myymälöiden ja MRTR-peruutuksen varalta. Suorita
[reaaliaikainen tietokantatesti](../solution/README.md#verify-real-postgresql-isolation)
todellisen RLS:n, yhteyspoolin uudelleenkäytön, peruutuksen ja vain luku -oikeuksien testaamiseksi. Mockit testaavat vain sovelluksen sopimusta; SQL-jäsennystestit testaavat vain syntaksia.
sovelluksen sopimusta; SQL-jäsennystestit testaavat vain syntaksia.

## Harjoittele

Laadi uhkataulukko, jossa ovat epäluotettava työkalun kutsuja, vaarantunut isäntä, haitallinen
tuotekuvaus, vuotanut tietokantatunnistetieto ja virheellinen operaattorirooli.
Tunnista kunkin kohdalla ehkäisy, havaitseminen, jäännösriski ja vastuuhenkilö.

Lisää etävaltuutusta varten kielteisten testien suunnitelmat väärälle yleisölle, vanhentuneelle
tunnisteelle, väärälle myöntäjälle, annettuun mutta täsmäämättömään `iss`arvoon, puuttuvalle ilmoitetulle `iss`,
epäluotetulle Origin-arvolle, perutulle myymälän käyttöoikeudelle ja vuokraajien väliselle kahvatunnisteen uudelleenkäytölle. Kirjaa
odotettu HTTP-protokollan/virhe ja varmista, ettei alavirran kutsua tehty.

Tarkista uhkataulukko: vuotanut ajonaikainen tietokantatunnistetieto on jäännösriski,
koska pelkkä tietokanta-asetus ei todenna myymälää. Estetty
työkalukutsu ei saa päästä tietovarastoon tai palveluntarjoajaan.

Rajoita tapahtuman yhteydessä käyttöoikeuksia, säilytä puhdistettu todistusaineisto ja peruuta vaikutuksen kohteena olevat
tunnistetiedot/ja tunnisteet hyväksytyn menettelyn mukaisesti, varmista vuokraajarajat
ja noudata repositorion [tietoturvakäytäntöä](../../SECURITY.md). Älä julkaise
julkisesti haavoittuvuuden tietoja, joita ei ole vielä julkistettu.

## Mitä opit

Todennus selvittää, kuka kutsuu; valtuutus rajoittaa toimintoja;
RLS tarjoaa tietokantaan lisäkontrollin.
[Edellinen: arkkitehtuuri](../01-Architecture/README.md) |
[Seuraava: ympäristön määritys](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->