# Vähittäiskaupan tietokanta- ja hakuratkaisu

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä **CPython 3.13.17**, **mcp 2.3.0**, ja valinnaista **Inspector 2.18.0**.
Tämä on jaettu suoritettava sovellus kohteelle
[kaikki moduulin 11 13 harjoitusta](../README.md). Aloita
[johdannosta](../00-Introduction/README.md), käytä sitten tätä opasta käyttöönottoon.
Harjoitukset kestävät kukin 45–90 minuuttia, käyttöönottoa, latauksia ja resurssien valmistelua lukuun ottamatta.

## Mitä rakennat

Sovellus tarjoaa vain luku -muotoiset terveys-, skeema-, myyntiyhteenveto- ja semanttisen/hybridihakutyökalut,
ja suositustyökalut. Palvelin käyttää virallista `MCPServer` reititintä.
Asiakkaat etsivät työkalut nimenomaisesti komennolla `mode="2026-07-28"`. Puuttuva myymälävalinta
käyttää monen edestakaisen viestin pyyntöä (MRTR): palvelin pyytää syötettä, ja asiakas
yrittää uudelleen vastauksen kanssa. Testit tarkastelevat valmiita ja syötettä vaativia tuloksia
todellisella stdio-yhteydellä.

Tuotannossa käytetään PostgreSQL:ää/pgvectorin ja Azure OpenAI:n kanssa Microsoft Foundryssa.
Testit korvaavat vain nämä ulkoiset rajapinnat konstruktori-injektiolla.
Tuotannossa ei ole valekytkintä, keinotekoista vektorien vararatkaisua eikä mielivaltaista SQL-työkalua,
eikä todentamatonta HTTP-kuuntelijaa.

## Suorita ilman ulkoisia palveluita

Suorita PowerShellissä repositorion juuresta:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Varmista, että Python ilmoittaa version `3.13.17`. macOS:ssä/ja Linuxissa korvaa komennolla
`.venv/bin/python` ja vastaavan komentotulkin syntaksilla.

Testivaatimukset sisältävät ajonaikaiset vaatimukset. Kaikkien suoraan käytettyjen ajonaikaisten
versiot on lukittu tiedostossa [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Testivaatimukset
asentavat myös PostgreSQL-jäsentimen SQL-syntaksin tarkistusta varten. Pilveen kirjautumista, tietokantaa, Docker-daemonia, maksullista palvelua
tai työpöytäisäntää ei tarvita.

Puuttuva `TEST_DATABASE_URL` tuottaa yhden nimenomaisen reaaliaikaisen tietokannan testin ohituksen. Onnistunut
offline-ajo ei sisällä epäonnistuneita testejä; ohitus ei varmista RLS:ää.
Offline-väärennökset ovat vain testeissä käytettävää koodia tiedostoissa `tests/fakes.py` ja
`tests/stdio_server.py`; älä käynnistä niitä tuotantopalveliminasi.

## Määritä oikea sovellus

Tarkista tiedosto [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Kopioi se paikallisesti tarvittaessa, mutta huomaa, että
Python ei lataa sitä `.env` automaattisesti. Anna arvot komentotulkissa
tai isännässä. Älä koskaan tallenna täytettyjä yhteysmerkkijonoja tai tunnuksia versionhallintaan.

| Asetus | Merkitys |
| --- | --- |
| `DATABASE_URL` | Rajoitettu, salasanalla suojattu asyncpg PostgreSQL DSN; ei resurssien valmisteluun tarkoitettu/pääkäyttäjän kirjautuminen |
| `ALLOWED_STORES` | Luotetun paikallisen operaattorin valitsemat pilkuilla erotetut myymälätunnukset, esimerkiksi `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Valinnainen hakuun asti/syötteen lisääminen: HTTPS-resurssin päätepiste ilman projektipolkua |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Käyttämäsi yhteensopivan upotusmallin käyttöönoton nimi |
| `EMBEDDING_DIMENSIONS` | `1536`, joka vastaa skeemaa ja sovitinta |
| `INGEST_DATABASE_URL` | Vain operaattorille tarkoitettu syötteen lisäyksen DSN; sitä ei koskaan anneta MCP-isännälle |
| `TEST_DATABASE_URL` | Valinnaisesti käytettävä alustettu kertakäyttöinen tietokanta rajoitetulla ajonaikaisella kirjautumistunnuksella |

Tämä on **paikallinen stdio-luottamusraja**. Älä hyväksy arvoja `ALLOWED_STORES` työkalujen kutsujilta,
asiakkaan metatiedoista tai todentamattomista HTTP-otsakkeista. Etäkäyttöä varten/usean käyttäjän
palveluun viimeistele [lisävaltuutuksen suunnittelu](../02-Security/README.md)
ennen kuuntelijan avaamista.

## Ota PostgreSQL käyttöön

Käytä uutta erillistä kertakäyttöistä tietokantaa, jossa pgvector on käytettävissä, ja määritä asianmukaiset
salasana/TLS/verkkoasetukset. Käyttöönotto-operaattorina suorita
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) kerran ja sen jälkeen [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Seuraa [tietokantaharjoitusta](../04-Database/README.md) roolin/salasanan määritysvaiheita varten.

Skeema luo vain SELECT-oikeudet omaavan `mcp_reader` roolin ja pakottaa RLS:n kaikille vuokralais
tauluille. Anna sovellukselle erillinen ei-omistajan kirjautumistunnus, joka perii tämän roolin. Älä koskaan
anna sille pääkäyttäjän oikeuksia, `BYPASSRLS`kirjoitusoikeuksia tai mielivaltaista skeeman luontioikeutta.
Käynnistys estää ilmeiset ohitusroolit; tietokannan käyttöoikeuksien ja/omistajuuden tarkistaminen vaatii yhä
operaattorin tarkistuksen ja reaaliaikaisen varmennuksen.

Siemenarvot ovat synteettisiä, ja niiden summat ovat tiedossa: Seattlen sadetakkien myyntituotto on
`"160.00"` kahdelta yksiköltä; Redmondin puutarhakäsineiden myyntituotto on `"36.00"` kolmelta.
Siementiedosto ei luo upotuksia.

## Suorita oikeita riippuvuuksia vasten

Kun `DATABASE_URL` ja `ALLOWED_STORES=seattle` on määritetty, suorita:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Syötä koko ajonaikainen DSN peitetyssä kehotteessa, esimerkiksi
`postgresql://zava_app:<password>@<host>:5432/zava_lab` käyttäen todellista
salasanaasi ja isäntääsi. Koodaa salasanan varatut merkit prosenttimuodossa
PostgreSQL-yhteys-URIen vaatimusten mukaisesti. Älä liitä tunnistetietoja versionhallinnassa olevaan
tiedostoon tai tikettiin.
Tuloksena oleva ympäristömuuttuja on tämän prosessin ja sen
lapsiprosessien luettavissa; käytä luotettua päätettä ja tyhjennä se käytön jälkeen komennolla
`Remove-Item Env:DATABASE_URL`.

Asiakas käyttää tämän ympäristön Pythonia käynnistääkseen `server.py`sovelluksen ja nimenomaisesti
etsii työkalut ja pyytää Seattlen myyntiraportin. Itse palvelimen käynnistyskomento on
palvelimen käynnistyskomento on `python server.py` tässä virtuaaliympäristössä.
Se odottaa MCP:n stdio-syötettä; se ei ole selaimen URL-osoite.

Vain haku ja syötteen lisääminen vaativat Foundry-määrityksen. Käytä
[hakuharjoitusta](../07-Semantic-Search/README.md) myöntääksesi käyttöoikeuden erilliselle palveluntarjoajan
identiteetille, luodaksesi oikeita vektoreita komennolla `python ingest.py`ja vertaillaksesi
semanttisia/hybridi- ja/suositustuloksia. Mallin vaihtaminen edellyttää yhteensopivaa
uudelleensyöttöä sen sijaan, että vektoriavaruuksia sekoitettaisiin.

## Varmista oikea PostgreSQL-eristys

Aseta `TEST_DATABASE_URL` rajoitetun ajonaikaisen kirjautumistunnuksen arvoksi jo alustetun
erillisen tietokannan DSN. Suorita sitten komento hakemistosta `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Aseta ensin `DATABASE_URL` yllä olevassa peitetyssä kehotteessa. Reaaliaikainen testi tarvitsee
oikeudet käyttää molempia alustettuja myymälöitä, joten käytä rajoitettua tietokannan kirjautumistunnusta
laboratoriosta 04, älä käyttöönoton kirjautumistunnusta. Tyhjennä molemmat ympäristömuuttujat, kun
olet saanut reaaliaikaiset harjoitukset valmiiksi.

Testi ei valmistele tai/poista tietokantoja, luo rooleja eikä ota mitään käyttöön.
Se tarkistaa todellisen RLS-eston ilman kontekstia, molemmat myymälät uudelleenkäytetyssä yhteydessä, samanaikaiset toiminnot, palautuksen jälkeisen siivouksen ja kirjoitusten eston. Ilman DSN:ää
pytest ohittaa nämä tarkistukset; valeobjektit eivät osoita todellista RLS:n toimintaa.
pytest ohittaa nämä tarkistukset; valeobjektit eivät osoita todellista RLS:n toimintaa.

## Mitä opit

Yksi yhtenäinen sovellus voi havainnollistaa protokollan reititystä, turvallista tietokannan käyttöä, hakua
ja operatiivisia rajoja ilman puutteellisten katkelmien kopiointia.
Palaa [oppituntikarttaan](../README.md) tai aloita
[johdanto](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->