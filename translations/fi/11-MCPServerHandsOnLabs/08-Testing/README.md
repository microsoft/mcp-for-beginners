# Testaus ja virheenkorjaus

Tämä oppitunti kohdistuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPythonia **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspectoria **2.18.0**.
Hakemisto [testihakemisto](../../../../11-MCPServerHandsOnLabs/solution/tests) on suoritettavaa lähdekoodia, ei pseudokoodia.
Varaa 45–90 minuuttia asennusta lukuun ottamatta. Suorita
[työkalujen kehittäminen](../06-Tools/README.md) ja
[offline-asennus](../solution/README.md#run-without-external-services).
Reaaliaikainen tietokanta- ja palveluntarjoajatarkistus edellyttävät harjoituksissa 04
ja 07 kuvattuja valinnaisia palveluita; voit silti suorittaa offline-polun ilman niitä.

## Oppimistavoitteet

- Toteuta yksikkö- ja integraatiotestisarjat.
- Valitse sopivat työkalu-/ja tietokantatestien rajat.
- Selvitä protokolla-, sovellus-, tietokanta- ja palveluntarjoajavirheet.
- Varmista suorituskyky realistisessa kuormituksessa.
- Seuraa tuloksia käytännöllisen telemetrian avulla.
- Automatisoi deterministiset tarkistukset CI:ssä.

## Suorita offline-testisarja

Suorita komento `solution`asennettuasi `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testitiedosto | Näyttö | Ei osoita |
| --- | --- | --- |
| `test_protocol.py` | Todellinen virallinen asiakas/palvelimen reititystä, kaikkia työkaluja, determinististä luettelon järjestystä, MRTR:ää, validointia, estettyjä tallennuspaikkoja tai riippuvuusvirheitä | Tietokantakäytännön suoritus |
| `test_stdio.py` | Todellinen JSON-RPC-aliprosessikuljetus, löydettävyys, `resultType`versiovirhe, puuttuvan resurssin virhe, MRTR, stderr-lokitus ilman protokollan loki-ilmoituksia | HTTP-valtuutusta tai isäntien välistä yhteentoimivuutta |
| `test_database.py` | Transaktion paikalliset asetukset, parametrien sidonta, peruutus/julkaisusopimus | PostgreSQL:n toteuttamaa RLS-valvontaa |
| `test_embeddings.py` | Todellinen HTTP-asiakas injektoidulla siirtokerroksella, käyttöönoton/runko/yleisösopimus, palveluntarjoajavirheet | Reaaliaikainen Foundry-pyyntö |
| `test_documents.py` | Nykyiset kohdelausekkeet, Python/SQL-syntaksia, JSON-muotoja, lähdeotteita, paikallisia linkkejä | Pilvi/asetusten toiminta ajonaikana |
| `test_live_database.py` | Todellinen rajoitetun roolin RLS ja yhteyspoolin uudelleenkäyttö, kun ne on määritetty | Pilven HA:ta tai tuotantomittakaavaa |

Testifaket toteuttavat ulkoiset repository-/ja palveluntarjoajarajapinnat. Sovellus
ei sisällä mock-tilaa tai ohituslippua. Wire-testi käyttää vain testeissä käytettävää
koostamisen juurta, jossa on samat työkalurekisteröinnit ja oikea SDK.

## Tarkastele usean edestakaisen viestin toimintaa

Manuaalinen MRTR-testi tarkastelee välivaiheen `InputRequiredResult`, vahvistaa
metodin/skeeman muodon ja yrittää uudelleen käyttäen `ElicitResult`. Se kokeilee myös
yhtä/luvattoman tallennuspaikan vastausta sekä hylkäys- ja peruutustuloksia. JSON-RPC-testi
tarkastelee samaa työnkulkua oikean stdio-putken kautta.

Testiasiakas käyttää nykyistä tilaa ja lähettää nimenomaisesti `server/discover`,
validoi vastauksen ja ottaa sen käyttöön sekä tarkistaa valitun protokollaversion.
Regressiotesti suorittaa esimerkkiasiakkaan käynnistyspisteen oikean SDK-reitityksen kautta
ja edellyttää löydettävyyspyyntöä, vaikka kiinteän tilan synteettinen löydettävyysvälimuisti olisi käytössä.
Se ei alusta vanhaa istuntoa eikä päättele protokollatukea pelkän paketin
version perusteella.
`input_required` on välitulos, ei onnistuneesti valmistunut raportti.

## Varmista PostgreSQL erikseen

Valmistele ja täytä erillinen tietokanta kohdassa
[lab 04](../04-Database/README.md). Aseta `TEST_DATABASE_URL` rajoitetun
ajonaikaisen kirjautumisen tunnistetiedot ja suorita:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Testi ei koskaan luo tai poista tietokantaa. Se ei hyväksy pääkäyttäjän tai
`BYPASSRLS` tunnistetietoja kelvolliseksi näytöksi. Se käyttää yhden yhteyden poolia
kontekstin uudelleenkäytön testaamiseen, varmistaa tunnetut Seattlen/ja Redmondin summat, tarkistaa ilman kontekstia tapahtuvan
eston, pakottaa peruutuksen ja yrittää kiellettyä kirjoitusta.

Ilman tätä DSN:ää pytest ohittaa reaaliaikaisen tarkistuksen. Muu testisarja ei
osoita, että PostgreSQL valvoi RLS:ää. Käytä kertakäyttöistä esitäytettyä tietokantaa, älä
tuotantotunnistetietoja.

## Virheenkorjaus rajapintarajoilla

Aloita `test_protocol.py` liiketoiminnan toiminnan osalta ja käytä sitten `test_stdio.py` serialisointiin
kehystystä varten. Reaaliaikaisten virheiden tapauksessa tarkista tietokantayhteys/rajoitetulla kirjautumisella ennen MCP-isännän käynnistämistä. Tarkista palveluntarjoajan asetukset
erikseen hyväksytyillä työkaluilla ja siivotuilla lokeilla.
Käytä hyväksyttyjä työkaluja ja siivottuja lokeja palveluntarjoajan asetusten tarkistamiseen erikseen.

Käytä keskeytyskohtia tiedostossa `operation`, repositorion transaktiossa ja palveluntarjoajan
sovittimessa. Kirjaa työkalun nimi, tulos ja kesto, älä syötearvoja tai käyttöoikeustunnuksia.
Pidä stderr näkyvissä operaattorille; älä koskaan lisää diagnostisia `print` kutsuja
stdio-palvelimen stdout-virtaan.

Palvelin kirjaa Pythonin `logging` moduulin kautta stderr-virtaan. MCP-protokollan
lokitus on vanhentunut versiossa 2026-07-28, joten esimerkki ei kutsu SDK:n
lokitusilmoituksen apufunktiota. Wire-testi tarkistaa, että pyynnöstä, joka antaa
metadata- `io.modelcontextprotocol/logLevel` avaimen, ei silti tule
`notifications/message`-ilmoitusta, että operaattorin lokirivi näkyy stderr-virrassa ja
että stdout pysyy puhtaana JSON-RPC:nä. Testi ei kutsu poistettua pysyvää
lokitasomenetelmää. Suorita testisarja siten, että varoitukset käsitellään virheinä, jotta voit varmistaa sovelluksen käyttävän
mitään vanhentunutta SDK-apufunktiota:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Suunnittele mielekkäitä kuormitustestejä

Viive on aika, jonka pyynnön käsittely kestää. p95-viive on arvo, jonka alapuolelle
95 % havaituista pyyntöviiveistä sijoittuu. Jatkuvan integraation (CI)
työ suorittaa tarkistukset automaattisesti muutosten yhteydessä.

Käytä synteettistä dataa ja erillisiä kuormitusidentiteettejä. Kasvata rinnakkaisuutta vaiheittain,
pitäen kyselyjen/relevanssiaineiston kiinteänä. Mittaa p50-/p95-/ja p99-viivettä, aikakatkaisujen
määrää, poolin odotusaikaa, tietokannan suorittimen käyttöä ja/I/O:ta, palveluntarjoajan rajoituksia ja tallennuspaikkojen välistä
oikeellisuutta. Sisällytä peruutukset, palveluntarjoajan 429-/ja 5xx-virheet, kylmät välimuistit sekä yksi hidas
kysely toisen tallennuspaikan ollessa aktiivinen.

Ilmoita aineiston koko, poolin rajat, indeksin asetukset, laitteisto-/palvelutaso,
pyyntöjakauma ja mitattu kesto. Nopea mockattu työkalusilmukka on reitityksen
mikrovertailutesti, ei tuotannon läpäisykykyä tai tenant-eristystä osoittava tulos.

## CI-sopimus

CI:n tulee käyttää CPython 3.13.17:ää, asentaa `solution/requirements-test.txt`ja suorittaa
`python -m pytest -q` komennolla `solution`. Keskeytä työ nollasta poikkeavalla paluukoodilla.
Oletustarkistuksiin ei tarvita reaaliaikaisia tunnistetietoja. Rajaa integraatiotunnistetiedot
valinnaiseen suojattuun työhön; älä anna niitä epäluotetun koodin käyttöön.

Säilökuvien koonnit, pilvikäyttöönotto ja käyttöliittymävuorovaikutus ovat erillisiä tarkistuksia
eivätkä vihreän yksikkötestin yhteydessä tehtäviä oletuksia.

## Kokeile

Lisää testikäyttöiseen pyyntöön väärä tallennuspaikka ja mock-kuljetukseen virheellinen palveluntarjoajan
vastaus. Varmista, että kumpikin epäonnistuu odotetulla rajalla.
Poista sitten muutokset ja suorita testit uudelleen. Kirjaa, mitä näyttöä tarvittaisiin
kunkin ulkoisen riippuvuuden tarkistamiseen todellisessa ympäristössä.

Tarkista ymmärryksesi: onnistunut `test_database.py` osoittaa mockatun
transaktiosopimuksen, ei todellista RLS-valvontaa. Itse käytännön tarkistamiseen tarvitaan määritetty reaaliaikaisen tietokannan
testi.

## Mitä opit

Testit osoittavat ominaisuuksia vain niillä rajapinnoilla, jotka ne suorittavat.
[Edellinen: semanttinen haku](../07-Semantic-Search/README.md) |
[Seuraava: VS Code -integraatio](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->