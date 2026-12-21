# Luettelon välimuistitus jakamatta vuokralaisen tietoja

Tämä oppitunti käyttää versiota [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Arvioitu aika:** 45–60 minuuttia, käyttöönottoa
ja latauksia lukuun ottamatta. Käytä CPythonia `3.13.17` ja virallista `mcp` SDK:ta `2.3.0`.

Suorita ennen aloittamista [sivutusoppitunti](../pagination/README.md).
Siinä käytetään samaa luetteloideaa ja samoja komentoja.

Opit, miten palvelin ilmoittaa asiakkaille, kuinka kauan tulos säilyy tuoreena ja kuka voi
käyttää sitä uudelleen. Sen jälkeen näet, miten SDK-asiakas tarjoaa toistuvat haut välimuististaan. Suoritettavat
palvelin [ja](../../../../04-PracticalImplementation/caching/server.py) asiakas [käyttävät virallista SDK:ta.](../../../../04-PracticalImplementation/caching/client.py) TypeScript-versio
suorittaa samat tilanteet käyttäen [TypeScript SDK:ta.](typescript/README.md) Oppimistavoitteet
Aseta

## ja

- tulokselle tai täytä ne palvelimen yleisillä vihjeillä. `ttlMs` Ennusta, mitkä asiakkaan kutsut päätyvät palvelimelle ja mitkä hoidetaan välimuistista, `cacheScope` ja todista se laskemalla pyynnöt.
- Valitse
  arvot yksittäiselle kutsulle:
- tai `cache_mode` Pidä yksityiset tulokset yhden valtuutuskontekstin sisällä, kun välimuistia `use`, `refresh`käyttävät useat tahot. `bypass`.
- Mitätöi tuore merkintä, kun muutosilmoitus saapuu, äläkä koskaan välimuistita
  usean edestakaisen pyynnön
- MRTR
  uudelleenyritystä. (Mittaa kehotteen etuliitteen vakaus erillään luettelovälimuistin osumaprosentista.) Miksi välimuistittaa?
- Asiakas pyytää usein samaa luetteloa tai resurssia monta kertaa: ennen jokaista

## mallivuoroa, yhteyden uudelleenmuodostamisen jälkeen tai kun käyttäjä avaa paneelin. Jos vastaus

ei ole muuttunut, jokainen pyyntö tuhlaa aikaa ja palvelimen kapasiteettia. Määritys
välimuistitukselle
SEP-2549
[sallii palvelimen liittää valmiiseen tulokseen kaksi vihjettä:](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(Kenttä) Merkitys

| Esimerkki tässä oppitunnissa | Kuinka monta millisekuntia asiakas voi pitää tulosta tuoreena. | tarkoittaa, että tulos vanhenee heti. |
| --- | --- | --- |
| `ttlMs` | Luettelon kohteet: `0` . Live-tila: | jos tuloksessa ei ole käyttäjäkohtaisia tietoja, `60000`jos niitä on. `0`. |
| `cacheScope` | `"public"` Profiili: `"private"` Palvelinten | on `public`lisättävä nämä vihjeet kaikkien valmiiden tulosten yhteyteen seuraavista: `private`. |

, neljästä luettelomenetelmästä ja **. Tulos, joka saadaan** usean edestakaisen pyynnön vaihdosta
`server/discover`ei ole välimuistitettavissa. `resources/read`TTL ei ole kyselyväli
`input_required` Ajattele
[parasta ennen -päiväyksenä, älä herätyskellona. Asiakas tarkistaa](../../03-GettingStarted/18-multi-round-trip/README.md)
tuoreuden, kun se tarvitsee tietoja, ja hakee ne uudelleen vain, jos kopio on vanhentunut.

### Määrityksen mukaan asiakkaiden

EI PITÄISI `ttlMs` käsitellä TTL:ää kyselyvälinä
joka käynnistää automaattisen taustapäivityksen. Toteutusten, jotka päättävät
tehdä kyselyitä **ON** käytettävä satunnaistusta ja viiveen kasvattamista.
Kylmän, lämpimän ja vanhentuneen välimuistin testi tarkistaa tämän: kun merkintä vanhenee,
pyyntöjen määrä ei muutu ennen kuin koodisi lukee merkinnän uudelleen. **Suorita koko esimerkki** Käytä tästä hakemistosta Pythonia

Asiakas käynnistää palvelimen aliprosessina, lukee joitakin resursseja useammin kuin
kerran ja tulostaa saamansa tiedot. Jokaisessa palvelimen vastauksessa on luku, joka

## kasvaa jokaisella palvelimelle päätyvällä lukukerralla. Sama luku tarkoittaa, että

asiakas tarjosi kyseisen lukukerran välimuististaan: `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Todellinen tuloste on sisennetty usealle riville. Lue se näin:
Toinen kohteen lukukerta on välimuistiosuma, joten siinä toistuu vastaus 1.
Live-tilan
arvo on

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

, joten molemmat lukukerrat päätyvät palvelimelle.

- Kolmas profiilin lukukerta käyttää
- . Se noutaa vastauksen 5 `ttlMs: 0`ja tallentaa sen, joten neljäs lukukerta käyttää vastausta 5 uudelleen.
- Jos PowerShell estää aktivoinnin, suorita `cache_mode="refresh"`sen sijaan
  jokaisen komennon

kohdalla. `.\.venv\Scripts\python.exe` Tutustu palvelimeen
server.py `python` käyttää matalan tason SDK:ta

## ja asettaa vihjeet kahdella

[tavalla:](../../../../04-PracticalImplementation/caching/server.py) Palvelimen yleinen vihje `Server` täyttää molemmat kentät jokaisella
sivulla. Määritys edellyttää, että

- **luettelon jokaisella sivulla on sama.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  , ja palvelimen yleinen vihje `resources/list` varmistaa tämän.
  Tuloskohtaiset arvot `cacheScope`Käsittelijä palauttaa
  ja
- **jokaisella.** , koska kullakin URI:lla on oltava `resources/read` eri arvot. Käsittelijän asettama kenttä ohittaa aina palvelimen yleisen `ttl_ms` vihjeen.
  `cache_scope` Resurssi `ReadResourceResult`Miksi
  Sama kaikille, ja muuttuu harvoin.
  Sisältö riippuu pyynnön esittäjästä.

| Muuttuu jokaisella lukukerralla. | `ttlMs` | `cacheScope` | Pyytää muotoa ensin usean edestakaisen pyynnön vaihdon kautta. Asiakas ei koskaan välimuistita sitä, vihjeistä riippumatta. |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | palauttaa nämä kuusi resurssia kolmen erissä, joten toisella |
| `account://profile` | `30000` | `private` | sivulla on kohdistin |
| `status://live` | `0` | `private` | . Profiili- ja raporttitekstissä mainitaan |
| `report://export` | `30000` | `private` | kutsuja, joka |

`resources/list` saa tuloksen. Tämä argumentti edustaa
identiteettiä, jonka todennusväliohjelmistosi selvittää; oletusarvo on "kirjautunut `catalog-v1:3`käyttäjä".
Valitse `build_server(caller=...)` vain silloin, kun tulos ei sisällä mitään kutsujakohtaista.
Jaettu yhdyskäytävä tai välityspalvelin voi tarjota julkisen tuloksen mille tahansa käyttäjälle, vaikka
alkuperäinen pyyntö olisi todennettu.

Tutustu asiakkaaseen `public` SDK
välimuistittaa oletusarvoisesti.
käyttää kyseiselle asiakkaalle yksityistä

## muistissa olevaa tallennustilaa ja noudattaa palvelimen vihjeitä. Pidä

sen valtuutuskonteksti muuttumattomana asiakkaan koko käyttöiän ajan, myös ilman `Client` jaettua tallennustilaa. Poista välimuistitus käytöstä välittämällä `Client(server, mode="2026-07-28")` .
Asiakas välimuistittaa vain:
luettelon ensimmäisen sivun
osoitteesta `cache=None` , sekä

. Jatkosivut, joilla on kohdistin, päätyvät aina

- palvelimelle. Tyhjä merkkijono kohdistimena lasketaan kohdistimeksi, ei ensimmäiseksi **sivuksi.** tulokset URI-avaimella. `tools/list`, `prompts/list`, `resources/list`Kutsu, jossa välitetään
  `resources/templates/list`päätyy aina palvelimelle ja korvaa sen jälkeen välimuistissa olevan
  merkinnän.
  Älä koskaan välimuistita MRTR-uudelleenyritystä
- `resources/read` Usean edestakaisen pyynnön vaihto

vastaa pyyntöön tuloksella `meta` , jonka jälkeen asiakas yrittää uudelleen
arvolla

### ja

. Määrityksen mukaan välitulokset, joissa on [, eivät ole välimuistitettavissa eikä niissä ole](../../03-GettingStarted/18-multi-round-trip/README.md)
välimuistivihjeitä. Siinä sanotaan myös, ettei pyyntöä uudelleen yrittämällä saatuja tuloksia saa `resultType: "input_required"`välimuistittaa usean edestakaisen pyynnön mekanismin kautta eli pyyntöjä, joissa on
tai `inputResponses` EI SAA `requestState`välimuistittaa, koska ne riippuvat
syötteistä, jotka eivät sisälly välimuistiavaimeen. `resultType: "input_required"` näyttää syyn. Sen lopullisessa tuloksessa on
ja
, mutta teksti riippuu käyttäjän valitsemasta muodosta.
`inputResponses` Jos asiakas välimuistittaisi tuloksen pelkän URI:n perusteella, seuraava lukukerta käyttäisi uudelleen `requestState`—**edellistä vastausta kysymättä sitä uudelleen.** Python SDK -asiakas noudattaa sääntöä puolestasi. Se ei koskaan välimuistita tulosta, joka saadaan
arvon kautta, ja kutsu, jolle annat alustavasti arvon

`report://export` tai `ttlMs: 30000` , päätyy aina palvelimelle välimuistia lukematta tai kirjoittamatta.
`cacheScope: "private"`Jokainen kierros lasketaan oikeaksi pyynnöksi: kaksi
lukukertaa
päätyy palvelimelle neljä kertaa.

Valitse välimuistitila
Jokainen välimuistikelpoinen kutsu hyväksyy arvon `input_required`Lukeeko välimuistista?
`input_responses` Kirjoittaako välimuistiin? `request_state` Käytä, kun
oletusarvo
Kyllä `report://export` Kyllä

### Tavalliset lukukerrat.

Ei `cache_mode`:

| `cache_mode` | Kyllä | Tiedät, että tiedot ovat muuttuneet, esimerkiksi oman kirjoitustoimintosi jälkeen. | Ei |
| --- | --- | --- | --- |
| `"use"` (Ei) | Tarvitset kertaluonteisen tuoreen vastauksen häiritsemättä välimuistia. | Kun merkinnät poistetaan | TTL ei ole ainoa tapa, jolla merkintä vanhenee. Asiakas poistaa myös seuraavia merkintöjä: |
| `"refresh"` | Luettelon ensimmäinen sivu, kun jatkokohdistin palauttaa arvon | . Määrityksen mukaan jos kohdistin | mitätöityy, asiakkaan |
| `"bypass"` | PITÄISI | hylätä kaikki välimuistissa olevat sivut ja noutaa tiedot uudelleen | alusta alkaen. |

### Luettelo tai resurssi, kun vastaava muutostapahtuma saapuu

virran kautta. Tapahtumavirta itsessään esitellään

- tilausoppitunnissa `-32602`
  (`Invalid Params`).
  Mitätöi muutoksen ilmoituksen yhteydessä **Määrityksen mukaan, kun asiaankuuluva ilmoitus vastaanotetaan välimuistissa olevan vastauksen ollessa vielä** tuore, ilmoitus
  mitätöi
- välimuistissa olevan
  `subscriptions/listen` vastauksen, ja se on käsiteltävä välittömästi vanhentuneena. Arvossa
  [, muutosilmoitukset saapuvat](../../03-GettingStarted/19-subscriptions/README.md)
  virran kautta, joten saat niitä vain

### silloin, kun

lohko on avoinna.
Python SDK:ssa tämä mitätöinti tapahtuu **automaattisesti** Et kirjoita mitään
poistokoodia. Kun kuunteluvirta on avoinna, asiakas poistaa vastaavat `2026-07-28`merkinnät ennen kuin silmukkasi vastaanottaa tapahtuman:
Tapahtuma `subscriptions/listen` SDK:n poistamat merkinnät
Työkaluluettelo muuttui `client.listen(...)` Välimuistissa oleva

ensimmäinen sivu. **Kehoteluettelo muuttui**. Välimuistissa oleva
ensimmäinen sivu.
Resurssiluettelo muuttui

| Välimuistissa olevat | ja |
| --- | --- |
| ensimmäiset sivut. Luettelon muutos ei poista | merkintöjä. `tools/list` Resurssi päivitettiin |
| Välimuistissa oleva | vain kyseisen URI:n merkintä. `prompts/list` Tapahtuman jälkeinen lukukerta päätyy siis palvelimelle täsmälleen kerran, ja |
| sitä seuraava lukukerta osuu taas lämpimään välimuistiin. Jos saat tiedon muutoksesta jollakin muulla tavalla, | esimerkiksi webhookilla, välitä `resources/list` seuraavassa lukukerrassa itse. `resources/templates/list` liittää `resources/read` käsittelijän muistissa olevaan tapahtumaväylään, jotta testeissä voidaan julkaista muutos merkinnän ollessa |
| vielä tuore. | Jaa välimuistin tallennustila turvallisesti `resources/read` Yhdyskäytävän tai usean käyttäjän palvelimen, joka jakaa tallennustilan, on erotettava toisistaan |

valtuutus
kontekstit
eikä vain käyttäjiä. Samalla subjektilla voi olla eri käyttöoikeusalueita, `cache_mode="refresh"` vuokralaisia, tunnistetietoja tai tosiasiallisia käyttöoikeuksia. Määrityksen mukaan yksityisiä

`build_server(bus=...)` välimuisteja `subscriptions/listen` ei saa
jakaa valtuutuskontekstien kesken, ei myöskään
eri käyttöoikeustunnusten välillä.

## Aputoiminto

tiedostossa **client.py
luo osion myöntäjän, subjektin, vuokralaisen, kohdeyleisön, tosiasiallisten käyttöoikeusalueiden, tunnistetietojen**, identiteetin ja valtuutuskäytännön version perusteella. Se järjestää käyttöoikeusalueet ennen kenttien tiivistämistä,
joten niiden järjestys ei muuta osiota.
Tässä suoritettavassa määritysesimerkissä käytetään **testitietoja** oikeiden
todennustietojen sijaan. Sovelluksessa täytä kaikki kentät luotetusta

todennus- ja valtuutusväliohjelmistosta sen jälkeen, kun se on tarkistanut tunnistetiedon `AuthorizationContext` ja selvittänyt tosiasialliset käyttöoikeudet: [vaaditaan mukautetun tallennustilan yhteydessä. Älä koskaan käytä pelkkää pääkäyttäjän](../../../../04-PracticalImplementation/caching/client.py) tunnusta äläkä luota arvoon
, työkalun argumenttiin tai vahvistamattomiin tunnistetietojen väittämiin sen
valitsemiseksi. Kenttien tiivistäminen ei tarkista tunnistetietoja eikä anna käyttöoikeuksia.
on luotetun väliohjelmiston yhdelle vahvistetulle tunnistetiedolle antama

läpinäkymätön tunniste. Vaihda se tunnisteen kierrätyksen yhteydessä, vaikka subjekti **ja käyttöoikeusalueet eivät muuttuisi. Älä lisää haltijakohtaisia tunnuksia välimuistiavaimiin tai lokeihin.**, muuttuu, kun tosiasialliset valtuutukset muuttuvat, esimerkiksi
kun käyttöoikeus perutaan ilman uutta tunnistetta. Tässä esimerkissä käytetään käyttöoikeusalueisiin perustuvaa
käytäntöä; lisää kaikki muut roolit tai väittämät, joista käytäntösi riippuu, tai
poista välimuistin uudelleenkäyttö käytöstä, jos et pysty luotettavasti tunnistamaan vastaavia konteksteja.

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` Luo uusi
  uudella osiolla aina, kun jokin `clientInfo`näistä
  kontekstikentistä muuttuu, myös silloin, kun saman subjektin käyttöoikeusalueita vähennetään.
- `credential_id` Älä käytä vanhaa asiakasta uudelleen valtuutusmuutoksen jälkeen.
  PITÄISI
  EI PITÄISI
- `policy_revision` ON
  EI SAA
  SHA-256
  server.py
- client.py `Client` uri **ttl** audience
  scopes
  partition
- `target_id` yksilöi palvelimen. Sitä tarvitaan mukautetun tallennuksen yhteydessä, kun
  palvelin ei ole URL-osoite, esimerkiksi stdio-aliprosessi.

Todenna käyttäjä ja tarkista käyttöoikeudet ennen välimuistiin tallennettujen yksityisten tietojen hakua. TTL
ei pidennä tunnistetiedon voimassaoloa, eikä `cacheScope` korvaa
resurssikohtaisia käyttöoikeuksien tarkistuksia. Tämän harjoituksen profiiliteksti ja kontekstiarvot ovat
testiaineistoa; harjoitus ei toteuta tunnisteen vahvistusta eikä käyttöoikeuspalvelua.

> [!WARNING]
> `share_public=True` toimittaa merkinnät, jotka palvelin on merkinnyt `"public"` kaikille
> osioille, jotka ottavat sen myös käyttöön. Ota tämä käyttöön vain palvelimilla, joiden voit luottaa
> merkitsevän tuloksensa oikein. Väärin yksityiseksi merkitty tulos vuotaisi
> käyttäjien välillä. Yksityisiä merkintöjä ei koskaan jaeta tämän asetuksen arvosta riippumatta.

## Laske palvelimelle saapuvat pyynnöt

Välimuistitesti, joka tarkastelee vain asiakkaan tilaa, voi läpäistä testin, vaikka asiakas edelleen
kutsuu palvelinta tai tarjoilee yhden kutsujan tietoja toiselle. Harjoituksen
palvelin tallentaa jokaisen käsittelijöidensä vastaanottaman pyynnön `(method, cursor or
URI)` pareina tiedostoon `Counters.requests`. TypeScript-portti pitää saman tietueen
tiedostossa `RequestLog`. Jokainen testi tarkistaa tämän tietueen ja käyttää testikelloa
TTL:n umpeutumisen odottamisen sijaan.

| Skenaario | Palvelimelle saapuvat pyynnöt | Python-testi | TypeScript-testi |
| --- | --- | --- | --- |
| Kylmä luku | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Lämmin luku TTL:n aikana | 0 lisää | Sama testi | Sama testi |
| Vanhentunut luku | 1 lisää seuraavalla lukukerralla. Pelkkä vanheneminen ei lähetä mitään. | Sama testi | Sama testi |
| Erilliset kursorit | 1 ensimmäiselle sivulle ja sen jälkeen 1 jokaiselle jatkokutsulle, myös toistetulle kursorille | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Tyhjä kursori `""` | 1, joka lähetetään kursorina. Välimuistiin tallennettua ensimmäistä sivua ei tarjoilla. | Sama Python-testi sekä [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Kutsujan vaihto jaetussa tallennuksessa | 1 kutakin yksityisen profiilin valtuutuskontekstia kohden, eli 2 kahdelle kutsujalle. Kumpikaan kutsuja ei koskaan näe toisen merkintää. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Resurssiluettelo muuttui luettelon ollessa tuore | 1 lisää, kerran. Myöhemmät luvut ovat taas lämpimiä, ja luetut merkinnät pysyvät välimuistissa. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Resurssi päivitetty | 1 lisää vain kyseiselle URI:lle | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR-vaihto tai alustettu uudelleenyritys | Jokaisella kierroksella joka kerta: 2 kutakin suoritettua lukua kohden, 1 kutakin alustettua uudelleenyritystä kohden | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

TypeScript-portissa [on muutamia eroja, jotka voit](typescript/README.md) nähdä laskelmista. Sen asiakas käy läpi kaikki sivut kursorittomassa
kutsussa ja tallentaa yhdistetyn luettelon välimuistiin, joten kylmä luettelohaku lähettää kaksi
`listResources()` pyyntöä tässä. Se ei poista välimuistiin tallennettuja sivuja, kun
tapahtuu, joten harjoitus päivittää `-32602`ne itse. Sen
myös tallentaa välimuistiin tuloksen, joka saadaan `readResource()` kautta, joten TypeScript-harjoitus suorittaa MRTR-kierrokset välimuistin ulkopuolella.
`input_required`Mittaa kehotteen etuliitteen vakaus erikseen

### Luettelovälimuistin osuma säästää MCP-pyynnön. Mallipalveluntarjoajan kehotevälimuisti

säästää jotain muuta: se käyttää työn uudelleen vain, kun kehotteen alku on
tavutasolla täsmälleen sama kuin edellisellä kerralla. Nämä ovat kaksi eri lukua, joten
mittaa ne erikseen.
client.py

[muodostaa mallikehotetta varten luettelon, jossa on](../../../../04-PracticalImplementation/caching/client.py) . Se säilyttää palvelimen järjestyksen ja jättää pois
`catalog_prompt_prefix()`kaiken, mikä muuttuu noutokertojen välillä. Viiden mallivuoron aikana
(kylmä, lämmin, vanhentunut, (luettelomuutoksen jälkeen ja sitten taas lämmin)
tallennetaan molemmat luvut:),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
Mitta

| Tulos viiden vuoron aikana | Miksi | Luettelovälimuistin osumaprosentti |
| --- | --- | --- |
| 2 viidestä ensimmäisen sivun lukukerrasta | Vanheneminen ja luettelon muutos pakottavat molemmat noutamaan tiedot uudelleen. | Vakaa kehotteen etuliite |
| 1 yksilöllinen etuliite | Luettelon sisältö ei muuttunut, joten uudelleenhaku muodostaa samat tavut. | Etuliite, jossa on noutoaikaleima |
| 5 yksilöllistä etuliitettä | Yksi muuttuva arvo estää kehotteen välimuistin uudelleenkäytön, jopa välimuistiosuman yhteydessä. | Luettelovälimuistin vähäinen osumaprosentti ei välttämättä estä kehotteen välimuistin uudelleenkäyttöä, eikä |

suuri osumaprosentti takaa sitä. Harjoittele: muodosta mallille näkyvä teksti
vain luettelon sisällöstä ja vakaassa järjestyksessä sekä pidä aikaleimat ja pyyntöjen
tunnukset poissa kehotteen etuliitteestä. Kehotevälimuisti kuuluu mallipalveluntarjoajalle,
ei MCP:lle, eikä tämä harjoitus kutsu mallia tai mittaa palveluntarjoajan välimuistia.
Osoita, että eristystesti voi epäonnistua

### Harjoittele: kirjoitettuasi eristystestin riko sen suojaama koodi ja

tarkista, että testi epäonnistuu odottamastasi syystä. Muokkaa tiedostossa
client.py
[,](../../../../04-PracticalImplementation/caching/client.py)palauttamaan `cache_partition()` sama merkkijono jokaiselle
kontekstille ja suorita sitten:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob saa nyt välimuistista Alicen profiilin, ja testi epäonnistuu. Tuloste
sisältää:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Peru muutos ja suorita testi uudelleen ennen kuin jatkat. Testi, joka edelleen
läpäisee testin vakiolla osiolla, ei osoita, että kutsujat pidetään erillään.

## Vahvista toiminta

Välimuistitestit [suorittavat oikeita SDK:n](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) asiakkaita tätä palvelinta vasten. Ne käyttävät odottamisen sijaan testikelloa. Ne
varmistavat, että:
Luettelovihjettä noudatetaan, kunnes täsmälleen

- on kulunut; sen jälkeen tiedot haetaan uudelleen. `ttlMs` Jatkosivut tavoittavat aina palvelimen, ja vanhentunut kursori poistaa
- välimuistiin tallennetun ensimmäisen sivun.
  ja
- `ttlMs: 0`, `refresh`toimivat yllä olevan taulukon mukaisesti. `bypass` Jaetussa tallennuksessa toinen käyttäjätunnus noutaa yksityiset tulokset uudelleen. Kun
- on käytössä molemmilla asiakkailla, julkisia tuloksia käytetään uudelleen, mutta
  `share_public` yksityisiä ei.
  Sama aihe käyttää yksityistä merkintää uudelleen vain samalla valtuutuskontekstilla. Suppeammat käyttöoikeudet, tunnistetiedon vaihtuminen, käytäntöversion muuttuminen
- tai eri vuokralainen pakottavat kukin lukemaan tiedot uudelleen, vaikka
  Kylmät, lämpimät ja vanhentuneet lukukerrat, erilliset kursorit, kutsujan vaihto, luettelon
  muutos, resurssin päivitys ja MRTR-kierrokset lähettävät täsmälleen pyyntömäärätaulukossa esitetyt pyynnöt. `share_public=True`.
- Kehotteen etuliitteen vakaus mitataan luettelovälimuistin osumaprosentista erillään:
  yksi etuliite viidellä vuorolla, joista vain kahdessa välimuisti osuu.
  [Dokumentoitu asiakas tulostaa aiemmin esitetyn tuloksen.](#count-the-requests-that-reach-the-server).
- Sivutustestit
  varmistavat, että
- tyhjä kursori ja pois jätetty kursori käsitellään erikseen.

Suorita Python-testit tästä hakemistosta: [Jos haluat suorittaa samat skenaariot TypeScriptillä, noudata](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) TypeScript-portin
ohjeita.

Jatka oppimista

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Tarkista
[Palvelin palauttaa](typescript/README.md).

## joka

**. Pitäisikö asiakkaasi kutsua palvelinta:** viiden minuutin välein? Ei. TTL kertoo asiakkaalle, kuinka `ttlMs: 300000` kauan sen kopio pysyy tuoreena. Nouda luettelo uudelleen, kun tarvitset sitä seuraavan kerran ja `tools/list`kopio on vanhentunut.
Seuraavaksi opi, miten muutostapahtumat korvaavat kyselyn `tools/list` tilausoppitunnissa
, tai
palaa

käytännön toteutukseen
[Lähteiden alkuperä](../../03-GettingStarted/19-subscriptions/README.md)ja
sekä [TypeScript-portin](../README.md).

## sivutusmäärittely

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`ja `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` sekä `@modelcontextprotocol/server@2.4.0`
  2026-07-28-muutosloki [sivutusmäärittelyyn.](typescript/README.md).
- [Kopiointimääritys](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  ja [2026-07-28-muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Sivutusmääritys](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->