# Semanttisen haun integrointi

Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPython-versiota **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspectoria **2.18.0**.
Tämän vaiheen [palveluntarjoaja- ja tietovarastosovittimet](../../../../11-MCPServerHandsOnLabs/solution/retail.py) ja
[ingestointikomento](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) ovat suoritettavissa oleva lähdekoodi.
Varaa aikaa 45–90 minuuttia ilman asennuksia ja pilvipalvelujen käyttöönottoa. Suorita ensin
[työkalujen kehitys](../06-Tools/README.md). Reaaliaikainen ingestointi ja haku edellyttävät
labran 04 tietokantaa ja labran 03 valinnaista palveluntarjoajan määritystä;
sovittimen testit eivät edellytä kumpaakaan palvelua.

## Oppimistavoitteet

- Integroi Azure OpenAI -upotukset Microsoft Foundryssa.
- Käytä pgvectorin kosinietäisyyttä.
- Rakenna luonnollisen kielen tuotehaku.
- Yhdistä kokoteksti- ja vektorisignaalit.
- Mittaa ja optimoi vektorikyselyjä.
- Luo suosituksia tuotteiden samankaltaisuuden perusteella.

## Pidä ingestointi ja haku yhteensopivina

Upotus on numeerinen esitys, ei dokumentin tunniste tai
käyttöoikeus. Vertaa vektoreita vain, jos ne on tuotettu yhteensopivilla
malli//käyttöönottoasetuksilla ja dimensioilla. Tämä esimerkki pyytää 1536 dimensiota
ja tallentaa ne `vector(1536)`. Valitse käyttöönotto, joka tukee tätä pyyntöä;
älä päättele yhteensopivuutta käyttäjän valitsemasta käyttöönoton nimestä.

Sovelluksen palveluntarjoajasovitin käyttää resurssin päätepistettä sekä
`/openai/v1/embeddings`. Pyynnön `model` on varsinainen käyttöönoton nimi.
Se hakee palveluntarjoajaa varten erillisen Entra-käyttöoikeustunnuksen eikä välitä
MCP-tunnusta eteenpäin. Katso [virallinen upotusten opas](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Satunnaisiin vektoreihin tai tekaistuihin järjestyksiin ei turvauduta. HTTP-virheet
näytetään virheinä; virheelliset, äärellisyydeltään kelpaamattomat, nollavektorit tai vääränpituiset vektorit hylätään.
Palveluntarjoajan injektointitesti tarkistaa lähtevän pyynnön ja vastauksen rakenteen,
mutta todellisen käyttöönoton ja identiteetin tarkistaminen edellyttää reaaliaikaista kutsua
asianmukaisilla tunnistetiedoilla.

## Luo tuotevektorit

Suorita [tietokannan määritys](../04-Database/README.md) ja
[palveluntarjoajan määritys](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Tarkista kuvaukset ennen niiden lähettämistä millekään ulkoiselle palveluntarjoajalle. Mukana
olevat tietueet ovat synteettisiä; todellisiin tuoteluetteloiden/asiakastietoihin voi liittyä muita
tietojen sijaintia ja luottamuksellisuutta koskevia vaatimuksia.

Anna `INGEST_DATABASE_URL` vain ingestointiprosessin ylläpitäjälle, käytä
erillistä rajoitettua kirjautumistunnusta, joka perii oikeudet `mcp_ingest` labran 04 määrityksestä. Se voi lukea
tuotekuvauksia ja lisätä upotuksia kauppakohtaisten käytäntöjen mukaisesti, mutta ei
muokata myynti- tai asiakastietoja. Tämä kirjautumistunnus on erillinen ajonaikaisesta tunnuksesta. Ingestointi
ei vastaanota mielivaltaista tekstiä MCP-kutsujalta, eikä sitä tuoda työkaluna saataville.

Suorita `solution`:ssa komento:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Anna myös `DATABASE_URL` ja `ALLOWED_STORES` kuten
[ratkaisun määrityksessä](../solution/README.md#run-against-real-dependencies), sekä
palveluntarjoajan asetukset labrasta 03. Ingestointiohjelma ei näytä onnistumisilmoitusta:
normaali poistuminen tarkoittaa, että suoritus valmistui; virheen ilmetessä se tulostetaan. Tyhjennä
ingestoinnin DSN pääteikkunasta sen jälkeen komennolla `Remove-Item Env:INGEST_DATABASE_URL`.

Ingestointi rajaa jokaisen tapahtuman kaupan mukaan, kutsuu varsinaista palveluntarjoajaa tapahtuman ulkopuolella
ja sitoo palautetun vektorin SQL-arvoksi. Se ei
pidä tietokantatapahtumaa avoinna ulkoisen upotuspyynnön odottamisen ajan.
Uudelleen suorittaminen päivittää olemassa olevat `(store_id, product_id)` upotukset.

Pienessä laboratoriossa käytetään yhtä määritettyä käyttöönottoa eikä upotusvälimuistia. Jos
mallia vaihdetaan, luo vektorikorpus uudelleen versioituun tauluun/ja
indeksiin ja/vaihda kyselyt atomisesti; älä yhdistä vanhoja
ja uusia vektoreita. Tuotantokäytössä välimuistiavaimen/on sisällettävä vuokralainen,
tietojen luokittelu, malliversio, dimensiot ja normalisoitu teksti, ja välimuistin koon, vanhenemisen ja mitätöinnin on oltava rajattuja.

## Vertaa semanttista hakua ja hybridihakua

Kutsu `search_products` yhteensopivan isännän kautta, esimerkiksi valinnaisella
[VS Code -määrityksellä](../09-VS-Code/README.md):

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Tämä on työkalun argumenttiobjekti. Työkalu tarkistaa käyttöoikeudet **ennen**
palveluntarjoajan kutsumista, joten pääsy estetyille kaupoille ei kuluta palveluntarjoajan resursseja eikä
tee tietokantahakuja. Annettu `client.py` havainnollistaa `sales_summary` vain;
se ei suorita tätä hakua. Jos käytössä ei ole yhteensopivaa isäntää, käytä sen sijaan offline-
palveluntarjoaja- ja protokollatestejä; niissä ei testata reaaliaikaista hakua.

Semanttisessa tilassa tulokset järjestetään arvon `1 - cosine_distance`mukaan. Hybriditila yhdistää tämän pistemäärän
PostgreSQL:n kokotekstihakupisteeseen käyttäen esimerkin eksplisiittisiä painoja 0,7 ja 0,3.
Pisteet eivät ole kalibroituja relevanssitodennäköisyyksiä, eivätkä painot perustu
todisteisiin optimaalisesta ratkaisusta. Tuotteen tunnisteen deterministinen tasatilanteiden ratkaisu vakauttaa
järjestyksen, kun pisteet ovat samat.

Kiinteä hybridikysely painottaa selkeyttä ja täsmällistä arviointia pienellä tietojoukolla.
Se ei väitä käyttävänsä tehokasta HNSW-ehdokashakua. Suuremmilla tietomäärillä vertaile
kauppasuodatettuja ehdokasjoukkoja, vastavuoroista sijalukujen yhdistämistä ja tarkkoja vertailutasoja
ennen hakukäyttäytymisen muuttamista. Vastavuoroinen sijalukujen yhdistäminen yhdistää järjestykset
kohteiden sijan perusteella listoissa; saanti mittaa, kuinka monta relevanttia
kohdetta haku löytää. Arvioi saanti RLS-suodatuksen jälkeen.

## Suosittele samankaltaisia tuotteita

`recommend_products(store_id, product_id, limit)` lukee aloitustuotteen vektorin
samassa kauppakontekstissa, hakee samankaltaisia tuotteita ja sulkee aloitustuotteen pois.
Toisen kaupan tuotetunniste ei ohita RLS:ää tai sovelluksen kauppatarkistusta.
Puuttuvista upotuksista ilmoitetaan virheenä.

Haku palauttaa lähdetuotteiden tunnisteet, nimet, kuvaukset ja samankaltaisuuden. Isäntä
voi käyttää näitä tietoja hakua hyödyntävän generoinnin kontekstina ja lisätä niihin viitteet
sekä ohjeiden ja datan/erottelun. Tässä esimerkissä ei keksitä chat-mallin
käyttöönottoa eikä hakutuloksia lähetetä huomaamatta toiselle palveluntarjoajalle.

## Harjoittele

Laadi pieni relevanssijoukko: kyselyteksti, käyttöoikeutettu kauppa, odotetut tuotteet
ja tarkoituksella epäolennaiset kohteet. Vertaa semanttisen haun ja hybridihakujen saantia
kiinteällä tulosrajalla sekä viivettä ja palveluntarjoajan kustannuksia. Sisällytä tyhjät tulokset ja kauppa, jossa ei ole
vektoreita. Älä koskaan esitä näitä mittauksia valevastauksia palauttavien palveluntarjoajavastausten pohjalta.

Suorita palveluntarjoajasovittimen testit `solution` ensin:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testien pitäisi valmistua virheittä; niissä käytetään injektoitua palveluntarjoajaa.
Tarkista reaaliaikaisen ingestoinnin jälkeen vektorien määrä/ja dimensiot kussakin kaupassa sekä suorita haku
ajonaikaisella roolilla. Kirjaa käytetyn mallin/käyttöönoton/versio ja päivämäärät
mittaustesi yhteyteen.

Tarkista ymmärryksesi: jos palveluntarjoajan upotukset epäonnistuvat, haku palauttaa
virheen keksittyjen tulosten sijaan. Reaaliaikainen relevanssivertailu edellyttää
todellisia vektoreita, jotka on luotu yhteensopivilla malli- ja dimensioasetuksilla.

## Mitä opit

Hyödyllinen haku edellyttää yhteensopivia vektoreita, vuokralaisten eristämistä ja mitattua
relevanssia. [Edellinen: työkalujen kehitys](../06-Tools/README.md) |
[Seuraava: testaus ja virheenkorjaus](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->