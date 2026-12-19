# Sivutus ja suuret tulosjoukot

Tämä oppitunti perustuu versioon [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Arvioitu kesto:** 45–90 minuuttia, käyttöönottoa lukuun ottamatta
ja latauksia. Käytä CPythonia `3.13.17` ja virallista `mcp` SDK:ta `2.3.0`.

Suorita ennen aloittamista [käytännön toteutus](../README.md) tai ole
tottunut käyttämään Python-asiakasta ja -palvelinta vakiosyötteen/ja vakiotulosteen kautta
(`stdio`). Kursori on palvelimen antama kirjanmerkki seuraavalle sivulle;
läpinäkymätön kursori on sellainen, jota asiakas käsittelee tulkitsemattomana arvona.

Opi palauttamaan rajattuja sivuja, välittämään läpinäkymätön kursori, säilyttämään vakaa järjestys
ja hylkäämään virheelliset kursorit. Suoritettava
[palvelin](../../../../04-PracticalImplementation/pagination/server.py) ja [asiakas](../../../../04-PracticalImplementation/pagination/client.py) käyttävät virallista SDK:ta.

## Miksi sivuttaa?

Koko tietokannan tai hakemiston palauttaminen voi kuluttaa muistin loppuun, viivästyttää ensimmäistä
hyödyllistä vastausta ja ylittää asiakkaan konteksti- tai pyyntöbudjetin. Nouda ja
käsittele rajattu sivu kerrallaan.

MCP tukee kursorisivutusta kohteissa `tools/list`, `resources/list`,
`prompts/list`, ja `resources/templates/list`. Sivu sisältää merkintöjä ja,
jos sivuja on lisää, `nextCursor`. Asiakas lähettää täsmälleen tämän arvon
`cursor` seuraavassa pyynnössä. Puuttuva tai null-arvoinen `nextCursor` päättää läpikäynnin.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Suorita koko esimerkki

Käytä tästä hakemistosta Pythonia `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Asiakas käynnistää oman aliprosessinsa ja tulostaa kaikkien kahdentoista kohteen nimet JSON-muodossa.
Testikokonaisuus kattaa tämän luettelon, tyhjän kursorin testifixturen, välimuistilaboratorion
ja käytännön Python-esimerkin.
Etsi `"items": ["Item 001", ... "Item 012"]` ja
`"supported_versions"` joissa on `2026-07-28`. Tarkka JSON tulostetaan
yhdelle riville. Lopeta aikaisin painamalla Ctrl+C.

Jos PowerShell estää aktivoinnin, käytä sen sijaan tulkkia suoraan:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
sitten `.\.venv\Scripts\python.exe client.py` ja
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` asennuksen jälkeen
. Jos tuonti epäonnistuu, tarkista, että asennuskomento onnistui
aktiivisessa ympäristössä.

**Windowsin vianmääritys:** Palvelun etsintä voi aikakatkaista, vaikka käytössä olisi
`PYTHONUNBUFFERED=1`. Jos asiakas tai testit aikakatkaisevat odottaessaan kohdetta
`server/discover`, tarkista Python- ja `mcp` versiot ja kirjaa virhe muistiin;
äläkä oleta, että luettelo käytiin läpi.

Luettelo on julkinen, muuttumaton ja tarkoituksella pieni: siinä on kaksitoista resurssia,
joita tarjotaan neljän kohteen sivuina. Se ei havainnollista tietokannan suorituskykyä tai
käyttöoikeuksien hallintaa. Molemmat päätepisteet ovat paikallisia stdio-prosesseja, eivät etäpalveluita.

## Toteutuksen ymmärtäminen

### Palvelimen takaisinkutsut

[server.py](../../../../04-PracticalImplementation/pagination/server.py) käyttää SDK:n matalan tason `on_list_resources` takaisinkutsua
koska sen täytyy hallita sivutusta nimenomaisesti. Takaisinkutsu on funktio, jota
SDK kutsuu pyynnön saapuessa. Tämä takaisinkutsu saa sivutusparametrit
ja palauttaa arvon `ListResourcesResult`. SDK lisää palvelimen
tiedot ja välimuistivihjeet: private tarkoittaa, ettei tulos ole jaetun välimuistin käyttöön,
ja nollakesto tarkoittaa, ettei tulosta pidä käyttää uudelleen tuoreena tuloksena.

Palvelin tunnistaa vain täsmälleen ne kirjanmerkit, jotka se voi antaa luetteloversion
mukaan `v1`. Se ei muunna mielivaltaista syötettä tarkistamattomaksi luetteloindeksiksi.
Tyhjä, virheellinen, sallitun alueen ulkopuolinen tai vanhentunut kursori palauttaa `-32602`
(`Invalid Params`)-arvon sen sijaan, että sivutus aloitettaisiin hiljaisesti uudelleen ensimmäiseltä sivulta. Tämä
palvelin ei koskaan anna `""`-arvoa, joten tässä tyhjä kursori on yksinkertaisesti sellainen, jota se ei
antanut. Toinen palvelin voi antaa `""` arvon kelvollisena kursorina; katso
[Tyhjän kursorin erottaminen puuttuvasta](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` ratkaisee vain samassa luettelossa olevat URI:t; tuntematon
kohde palauttaa myös `-32602`.

Näiden kirjanmerkkien merkkijonoesitys ei ole asiakkaan rajapinta. Asiakkaat
eivät saa jäsentää sitä, kasvattaa sen arvoa tai luoda omia kirjanmerkkejään.

### Asiakkaan sivutus

[client.py](../../../../04-PracticalImplementation/pagination/client.py) valitsee nykyisen protokollan ja lähettää
`server/discover` pyynnön kysyäkseen, mitä palvelin tukee. SDK sisältää myös
valmiiksi täytetyn etsintätuloksen, kun versio valitaan. Pelkkä paikallinen tulos
ei todista, että palvelin vastaanotti pyynnön, joten asiakas tarkistaa ja
käyttää todellista vastausta.

Tämän jälkeen sivutus:

1. Pyytää ensimmäistä sivua ilman kursoria.
2. Käsittelee palautetut merkinnät ja lukee niiden resurssit.
3. Välittää arvon `next_cursor` sellaisenaan takaisin.
4. Pysähtyy vain, kun seuraavaa kursoria ei ole. Tarkistus on `cursor is None`-muotoinen, joten
   tyhjä merkkijono kursorina jatkaa sivutusta.
5. Hylkää toistuvan kursorin loputtoman silmukan sijaan.

Kohdassa `iter_pages(client)` oleva apufunktio [client.py](../../../../04-PracticalImplementation/pagination/client.py) toteuttaa vaiheet 1,
3, 4 ja 5 ja tuottaa yhden sivun kerrallaan.

Tämä pieni esimerkki kerää kahdentoista kohteen nimet helposti luettavaan tulosteeseen.
Suurissa tietojoukoissa käsittele tai tuota kukin sivu silmukan sisällä sen sijaan, että
säilyttäisit kaikki merkinnät. Rajoita myös sivujen kokonaismäärää, kulunutta aikaa ja jatkokäsittelyä varten tehtäviä
resurssilukuja sovelluksesi budjetin mukaisesti.

## Tyhjän kursorin erottaminen puuttuvasta

Pyyntö ilman arvoa `cursor` pyytää ensimmäistä sivua. Pyyntö, jossa on
`cursor: ""` arvo, pyytää palvelimen tyhjällä merkkijonolla nimeämää sivua.
Nämä ovat eri pyyntöjä, joten käsittele niitä eri tavoin.

Sivutusmääritys [sivutusmääritys](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
sanoo:

- Asiakkaiden **TÄYTYY** käsitellä kursoreita läpinäkymättöminä tunnisteina.
- Tyhjä merkkijono on kelvollinen kursori, joten sitä **EI SAA** käsitellä tulosten
  loppuna.
- Asiakkaiden **PITÄISI** käsitellä puuttuvaa arvoa `nextCursor` tulosten loppuna.
- Virheellisten kursorien **PITÄISI** johtaa virhekoodin sisältävään virheeseen `-32602`.
- Asiakkaiden **EI SAA** olettaa sivukoon olevan kiinteä.

Välimuistimääritys [välimuistimääritys](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
lisää, että palvelinten **TÄYTYY** käyttää samaa arvoa `cacheScope` kaikilla tietyn luettelopyynnön vastaussivuilla
.

Harjoitus: vertaa Pythonissa kursoria arvoon `None`. `if not cursor` ja
`if cursor:` käsittelevät molemmat arvon `""` merkityksessä ”ei enää sivuja”, jolloin sivutus pysähtyy ennenaikaisesti
ja luettelon loppu jää huomaamatta. TypeScriptissä vertaa arvoon
`undefined` sen sijaan, että tarkistaisit totuusarvon.

Sivutustestit [sivutustestit](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) käyttävät pientä
testipalvelinta, jonka ensimmäisen sivun `nextCursor` arvo on `""`. Testit tarkistavat jokaisen tapauksen
erikseen:

| Testi | Pyyntö | Mitä se osoittaa |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Ei kursoria | Palvelin palauttaa ensimmäisen sivun, jonka `nextCursor` arvo on `""`, mikä tarkoittaa, että tuloksia on lisää. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Palvelin palauttaa toisen sivun ensimmäisen sijaan. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Sivutus ei lähetä kursoria, sitten `""`, sitten `page-3`, palauttaa kaikki viisi kohdetta, ja jokaisella sivulla on sama `ttlMs` ja `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Välimuistissa oleva ensimmäinen sivu, sitten `cursor: ""` | SDK-asiakas tallensi välimuistiin vain sivun, jossa ei ollut kursoria. Silti `""` pyyntö saapui palvelimelle. |

Voit tarkistaa testit itse muuttamalla arvon `if cursor is None` tiedostossa `iter_pages` arvoksi
`if not cursor` ja suorittamalla testit. Sivutustesti epäonnistuu, koska vain ensimmäinen
sivu haetaan. Palauta muutos sen jälkeen.

## Valitse kursoristrategia

| Tiedot | Sopiva lähestymistapa | Tärkeä rajoitus |
| --- | --- | --- |
| Muuttumaton luettelo | Täsmälliset versioidut kirjanmerkit | Hylkää vanhentuneet versiot |
| Muuttuva taulukko | Vakaa avain ja tasatilanteen ratkaiseva lisäavain | Määritä lisäys- ja/poistokäyttäytyminen |
| Tilannekuvaraportti, joka on kiinnitetty yhteen ajankohtaan | Tilannekuvan tunniste ja viimeinen avain | Vanhennuta säilytetyt tilannekuvat |
| Yksityinen kysely | Tila suojataan ja sidotaan kutsujaan | Tarkista käyttöoikeudet uudelleen jokaisella sivulla |

Kun riveillä on sama lajitteluarvo, tasatilanteen ratkaiseva lisäavain on toinen yksilöllinen arvo,
kuten kohteen tunniste, joka antaa niille vakaan järjestyksen.

Läpinäkymätön ei tarkoita salattua tai vaikeasti arvattavaa. Kursori ei ole tunnistautumistapa
eikä oikeus lukea kohdetta. Base64 esittää tiedot tekstinä, ja se on helppo
purkaa; se ei ole salausta. Pelkkä Base64 ei takaa eheyttä eikä
luottamuksellisuutta. Jos tiedot ovat arkaluonteisia, sido kursorin tila varmennettuun
kutsujaan, kyselyyn, lajittelujärjestykseen, tietojoukon versioon ja vanhenemisaikaan. Hylkää muokattu tai
vanhentunut tila äläkä lisää kursoreihin salaisuuksia.

Käytä tietokantojen kohdalla lajittelua, suodatusta ja sivurajoituksia tietolähteessä.
Kaikkien rivien lataaminen ja niiden leikkaaminen sen jälkeen ei ratkaise muistipainetta.
Älä oleta, että hakemiston läpikäyntijärjestys pysyy samana sivutuspyyntöjen välillä.

## Käyttäytymisen tarkistaminen

Protokollatestit [protokollatestit](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) käyttävät todellisia SDK:n
asiakkaita ja aliprosesseja. Ne varmistavat seuraavat asiat:

- Kaikki kolme sivua ovat rajattuja, järjestyksessä, täydellisiä eivätkä mene päällekkäin.
- Viimeisellä sivulla ei ole jatkokursoria.
- Ensimmäisen sivun toistuva pyyntö antaa deterministisen tuloksen.
- Virheelliset ja vanhentuneet kursorit epäonnistuvat sen sijaan, että ne palauttaisivat onnistuneelta näyttävän sivun.
- Luetellut resurssit voidaan lukea; tuntemattomien resurssien lukeminen epäonnistuu.
- Nykyiset tulostyypit ja välimuistikentät ovat mukana.

Sivutustestit [sivutustestit](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) tarkistavat
puuttuvat ja tyhjät merkkijonokursorit erikseen, kuten kuvataan kohdassa
[Tyhjän kursorin erottaminen puuttuvasta](#tell-an-empty-cursor-from-an-omitted-one).
Suorita tästä hakemistosta molemmat tiedostot:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Kun olet tehnyt [Inspector CLI:n käyttöönoton](../README.md#inspector-cli-setup), suorita:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspectorin listauskomento voi seurata kursoreita automaattisesti ja näyttää kaikki
kaksitoista kohdetta. Käytä SDK-testejä yksittäisten neljän kohteen sivujen tarkasteluun.

## Jatka oppimista

**Tarkista:** Miksi asiakkaan on välitettävä arvo `nextCursor` takaisin muuttamatta? Palvelin
määrittää kirjanmerkin merkityksen; sen luominen tai muuttaminen voi valita
väärän sivun tai aiheuttaa virheellistä kursoria koskevan virheen.

Olet käynyt läpi kolme rajattua sivua ja oppinut, ettei kursori ole
käyttöoikeuksien myöntö. Palaa kohtaan [käytännön toteutus](../README.md)tai
jatka aiheeseen [parhaat käytännöt](../../08-BestPractices/README.md) ja
[tapaustutkimukset](../../09-CaseStudy/README.md). Saat lisätietoja kontekstinhallinnasta
valinnaisesta oppitunnista [kontekstin suunnittelu](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->