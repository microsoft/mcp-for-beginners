# Tarkista moduulin 03 Python-esimerkit

Tämä oppitunti kohdistuu versioon [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä CPythonia **3.13.17** ja MCP Python SDK:ta. **2.3.0**.

## Mitä opit

Käytä tätä valinnaisena, keskitason viitteenä yhdessä oppitunnin
[Testaus ja virheenkorjaus](../../08-testing/README.md).
Se sisältyy kyseisen oppitunnin 45–90 minuutin arvioon, valmisteluaikaa lukuun ottamatta.
Suoritat Python-esimerkkien tarkistukset ja erotat todellisen MCP-liikenteen
simuloiduista palveluntarjoajan vastauksista.

## Edellytykset

Suorita [Pythonin ensimmäinen palvelin](../../01-first-server/solution/python/README.md)
ja lue [Moduuli 02](../../../02-Security/README.md) ennen valtuutusta käsitteleviä
esimerkkejä. Kertaa asiakkaat, työkalut ja siirtotavat kohdasta
[Peruskäsitteet](../../../01-CoreConcepts/README.md). Aloita repositorion
juuresta, kun ensimmäisen palvelimen oppitunnin virtuaaliympäristö on aktiivisena. Suorita
`python --version` varmistaaksesi tulkin.

## Näin tarkistukset toimivat

Testifixture *valmistelee testin ja siivoaa jäljet sen jälkeen. Nämä fixturet käynnistävät* palvelimia paikallisella koneella ja luovat tilapäisiä allekirjoitusavaimia. Mallipalveluntarjoaja
on simuloitu; MCP-palvelimille lähetettävät pyynnöt ovat todellisia. Et tarvitse
pilvitiliä tai käyttöoikeustunnusta.
Suorita testikokoelma

## Vaihe 1: Asenna testipaketit

### Suorita aktiivisessa ympäristössäsi:

Vaihe 2: Suorita molemmat testijoukot

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Anna molemmat hakemistot pytestille, jotta tarkistat esimerkit ja laskimen:

Onnistunut ajo päättyy pytestin

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

tulokseen eikä virheitä esiinny. Jos `passed` pytest ei voi tuoda pakettia, suorita
tarkistaaksesi `python -m pip --version` ympäristön ennen vaiheen 1 toistamista. Jos testi epäonnistuu, suorita vaihe 2 uudelleen komennolla
pysähtyäksesi ensimmäiseen epäonnistumiseen ja nähdäksesi sen nimen.
`-x` Esimerkkijuurten kattavuus

## Kaikki alla olevat polut ovat suhteessa kohteeseen

. Tokenien terminologiasta `03-GettingStarted`JWT:stä ja sen tarkistamiseen käytetyistä julkisista avaimista
(, katso)Yksinkertainen todennus
[MRTR tarkoittaa](../../11-simple-auth/README.md).
monikierroksista pyyntöä [: palvelin][mrtr]voi pyytää asiakkaaltaan lisäsyötettä.
Esimerkin juuri

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Kattavuus | Löytäminen, molemmat työkalut ja malli |
| --- | --- |
| `01-first-server/solution/python` | Asiakas käynnistetään oman hakemistonsa ulkopuolelta; valinnainen koodihaku stdion kautta |
| `02-client/solution/python` | Työkalun tulos palautetaan simuloidulle mallille |
| `03-llm-client/solution/python` | Neljä työkalua ja virheelliset argumentit |
| `05-stdio-server/solution/python` | Edistyminen, reititys ja HTTP-otsakkeet |
| `06-http-streaming/solution/python` | Työkalumäärittelyt, validointi ja asiakas |
| `10-advanced/code/python` | Tokenin tarkistus ja |
| `11-simple-auth/code/basic/python` | Tokenin allekirjoitus; ei MCP-palvelinta `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Tokenin tarkistus ja |
| `11-simple-auth/solution/python` | Bearer-otsake, työkaluluettelo ja hyväksyntämetatiedot paikallista korviketta vasten; ei Azurea `Admin.Write` |
| `16-foundry-toolbox/python` | Laskimen työkalut, nollalla jako ja asiakas |
| `samples/python` | Jotkin esimerkit käyttävät yhteisiä apufunktioita: molemmat todennusesimerkit käyttävät samoja |

tokenitarkistuksia.
Suorita molemmat polut vaiheessa 2, jotta testaat jaetun koodin sekä
laskimen. Testikokoelma myös kääntää valittujen oppituntien Python-koodinpätkiä
ja suorittaa testausesimerkin ja Toolkit-laskimen offline-tilassa.
Protokolla- ja tietoturvatarkistukset

## Löytäminen kysyy palvelimelta, mitä se tukee. Asiakkaat lukitsevat

lähettävät todellisen `mode="2026-07-28"`,
kanssa `server/discover` , validoivat
`client.session.send_discover("2026-07-28")`, ja `DiscoverResult`ottavat sen käyttöön. Tässä SDK:ssa
yksin palauttaa synteettisen `session.discover()` välimuistituloksen, jonka lukitustila asentaa. Automaattinen vanhan mallin vararatkaisu ja
synteettinen tulos eivät osoita nykyaikaista tukea.
Muut testit tarkastelevat viestejä suoraan. Niissä tarkistetaan tuloksen tyyppi,
voidaanko tuloksia käyttää uudelleen, pysyvätkö toistuvat työkaluluettelot samassa
järjestyksessä ja palauttaako tukematon versio
Testit käyttävät työkaluja, resursseja ja resurssimalleja. Nämä `-32022`.
palvelimet eivät tarjoa kehotteita.
HTTP-tarkistukset edellyttävät POST-pyyntöjä, joissa on vastaavat versio

menetelmä/nimi-metatiedot eikä/vanhaa alustusta, istunto-otsakkeita tai itsenäistä GET-virtaa.
Valtuutustesteissä erotetaan puuttuvat tai virheelliset tunnistetiedot
tunnistetiedoista, joilla ei ole oikeutta kyseiseen toimintoon (401)
. Ne myös (403)tarkistavat allekirjoitukset, vanhenemisen sekä tokenin myöntäjän ja aiotun vastaanottajan.
MRTR-testit käyttävät
, testikäyttöön tarkoitettua [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py)lisätietopyyntöpalvelinta poistettujen Sampling-esimerkkien sijaan. Ne testaavat
todellisia stdio- ja HTTP-kutsuja, hyväksyntää
hylkäämistä/peruutusta, väärentämistä, vanhenemista,/muuttuneita argumentteja, työkalujen välistä ja kutsujien välistä jatkamisen hylkäämistä sekä
identtisen toiston. Tunnistetun subjektin testi käyttää edelleen todennusratkaisun todellista JWT
tarkistajaa.
Rajoitukset

## Testikokoelma ei tarkista todellista mallipalveluntarjoajaa, kirjautumista tai käyttöönottoa.

Testifixture säilyttää tietueet muistissa; uudelleenkäynnistys hävittää tiedot.
Suljettu tila ei estä identtistä toistoa luomasta uutta
tietuetta. Tuotantoon tehtävät muutokset edellyttävät pysyvää, kutsujaan sidottua idempotenssia ja
toimintokohtaista valtuutusta. Fixture ei ole käyttöönottoesimerkki.
Lisätietoja:

virallinen SDK:n testaus [MRTR](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[ja](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
valtuutus [Testaa ymmärryksesi](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Jos malliasiakkaan testi menee läpi, mitä polkua se tarkisti? Simuloitu malli

voi pyytää työkalua ja saada sen tuloksen todellisen MCP-asiakkaan ja
palvelimen kautta. Testissä ei käytetty tuotantopalveluntarjoajatilisi.
Yhteenveto ja seuraava vaihe

## Voit käyttää paikallisia tarkistuksia työkalujen, siirtotapojen ja valtuutuksen testaamiseen

lähettämättä tietoja palveluntarjoajalle. Palaa kohtaan
Testaus ja virheenkorjaus
[suunnitellaksesi oman tarkistuksesi.](../../08-testing/README.md) Tarkistus

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->