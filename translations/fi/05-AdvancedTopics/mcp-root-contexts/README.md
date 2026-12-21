# Eksplisiittinen konteksti ja palvelimen myöntämät kahvat

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Esimerkissä käytetään Pythonia **3.13.17** ja virallista `mcp` SDK:ta **2.3.0**.

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, ilman käyttöönottoa, latauksia
ja pilvipalvelun käyttöönottoa. Suorita [Moduuli 09](../../09-CaseStudy/README.md)
ja valmistele [paikallinen testiympäristö](../README.md#run-and-validate).
Kahva on läpinäkymätön tunniste, jolla viitataan palvelimen hallitsemaan tilaan. OS tarkoittaa
käyttöjärjestelmää.

## Oppimistavoitteet

- Välitä konteksti eksplisiittisesti työkalujen argumenteissa ja resurssien URI-osoitteissa.
- Erota kontekstin valinta datan käyttöoikeudesta.
- Luo, käytä, vanhenna ja mitätöi läpinäkymätön kontekstikahva.
- Suunnittele useiden kutsujen yli ulottuva tila ilman protokollaistuntoja.

## Miksi tämä korvaa Roots-ominaisuuden

Sovellus saattaa tarvita useita kutsuja, jotka viittaavat samaan asiakirjaan. Se
ei edellytä, että asiakas ilmoittaa tiedostojärjestelmän juurihakemistot tai että palvelin muistaa
alustetun yhteyden. Valitse jokin kolmesta nykyisestä mallista:

| Vaatimus | Malli |
| --- | --- |
| Pieni konteksti | Välitä sallittujen arvojen luetteloon kuuluva asiakirjan nimi argumenttina |
| Osoitteellinen sisältö | Lue `lesson://documents/weather` |
| Useiden kutsujen yli ulottuva tila | Välitä palvelimen myöntämä läpinäkymätön kahva argumenttina |

URI-osoite tai kahva ei itsessään anna käyttöoikeutta. Annettu tiedostojärjestelmän
polku ei anna lupaa lukea kyseistä polkua.

## Suorita esimerkki

Asenna `05-AdvancedTopics`-hakemistosta [lukitut riippuvuudet](../../../../05-AdvancedTopics/requirements.txt)
virtuaaliympäristöön ja suorita sitten:

```powershell
python samples\advanced_client.py
```

Tämä [palvelin](../../../../05-AdvancedTopics/samples/advanced_server.py) käyttää pientä julkista luetteloa sallituista asiakirjoista
sen sijaan, että se hyväksyisi mielivaltaisia tiedostojärjestelmän polkuja.
[Asiakas](../../../../05-AdvancedTopics/samples/advanced_client.py) avaa `weather`, välittää saamansa
kahvan parametrina `read_context`ja sulkee sen `finally` lohkon sisällä. Se käyttää
`Client(..., mode="2026-07-28")`; alustuskättelyä ei ole.

Koodi `ContextStore` sitoo kunkin kahvan paikalliseen käyttöjärjestelmän käyttäjään, vanhentaa sen
60 sekunnin kuluttua ja tarkistaa asiakirjojen sallittujen luettelon uudelleen jokaisen lukukerran yhteydessä. Mitätöinti
poistaa kahvan. Tuntemattomista, vanhentuneista, väärän omistajan kahvoista ja mitätöidyistä kahvoista annetaan
sama virhe, jotta kutsuja ei voi päätellä, että kahva kuuluu toiselle käyttäjälle.

Tämä on **vain stdio-pohjainen kontekstiesimerkki**. Sen käyttöjärjestelmäkäyttäjään sitominen sopii
paikallisesti käynnistetylle alipalvelimelle, ei jaetulle etä-HTTP-palvelimelle. Käyttöönotetun
version on saatava käyttäjän identiteetti validoidulta todennusväliohjelmistolta,
ei työkalun argumentista, asiakkaan metatiedoista tai mielivaltaisesta pyyntöotsakkeesta.
Tallenna kahvat valtuutettuun jaettuun taustajärjestelmään, jos niitä tarvitaan useissa replikoissa.
Säilytä vanheneminen ja toimintokohtaiset käyttöoikeustarkistukset, vaikka kahva olisi
kryptografisesti arvaamaton.

## Osoita, että soittajan A kahva evätään soittajalta B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` tiedostossa
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) suoritetaan kaksi saman prosessin
asiakasta yhtä jaettua `ContextStore`vastaan käyttäjätunnuksilla `alice` ja `bob`,
ja neuvottelee `2026-07-28`. Alice avaa kontekstin ja saa kahvan. Bob
toistaa täsmälleen saman kahvan ja saa saman `Context unavailable` virheen kuin
väärennetyllä kahvalla, joten virhe ei paljasta kahvan olemassaoloa. Bobin
`close_context` pyyntökin epäonnistuu, ja Alice voi silti lukea sen jälkeen. Poista
`entry.principal != principal` tarkistus tiedostosta `ContextStore.read` ja tämä testi
epäonnistuu. Kahva nimeää tilan; se ei koskaan anna kutsujalle käyttöoikeutta.

## MRTR ei ole istunto

Kun työkalu tarvitsee lisää ei-arkaluonteista syötettä, palauta `InputRequiredResult`
ja anna asiakkaan yrittää alkuperäistä toimintoa uudelleen sen avulla. `inputResponses`.
Tämä [protokollaa käsittelevä oppitunti](../mcp-protocol-features/README.md) harjoittelee tätä työnkulkua.
Jos käytät `requestState`, sido eheydeltään suojattu tila käyttäjään,
toimintoon, parametreihin ja lyhyeen voimassaoloaikaan; valvo palvelimella kertakäyttöisyyttä, kun
toiminto sitä edellyttää. Tämä esimerkki ei tarvitse `requestState` koska sen
kohdeyleisön valinta vaikuttaa vain vain luku -muotoiseen tiivistelmään.

## Harjoitus

Suorita kontekstitestit ja lisää sitten palvelimen sallittujen luetteloon kolmas asiakirja.
Varmista, että tuntematon nimi, polunhakumerkkijono, väärä omistaja, vanhentunut kahva
ja suljettu kahva aiheuttavat virheen. Selitä, mistä todennus saa identiteetin
etäkäyttöönotossa.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Historia: miten Roots toimi aiemmin

> [!NOTE]
> Ennen `2026-07-28`palvelin saattoi lähettää oma-aloitteisen `roots/list` pyynnön
> saadakseen selville, mitkä hakemistot asiakas oli tuonut näkyviin. Roots-ominaisuus on vanhentunut
> `2026-07-28` ja voidaan poistaa aikaisintaan 2027-07-28; tämä
> päivämäärä ei ole lupaus poistamisesta. Palvelin, joka tarvitsee edelleen juurihakemistoja
> yhteensopivuussyistä, pyytää niitä MRTR- `input_required` tuloksen sisällä, ei
> palvelimen aloittamana pyyntönä. Roots ei koskaan ollut käyttöoikeuksien valvontaraja:
> asiakas ei valvo niitä, joten palvelimen on silti tarkistettava jokaisen polun käyttöoikeus.
> Opeta sen sijaan käyttämään eksplisiittisiä argumentteja, resurssien URI-osoitteita ja palvelimen myöntämiä kahvoja,
> kuten tässä oppitunnissa tehdään.

## Tarkista ja kertaa

Todistaako kahvan hallussapito, että kutsuja saa lukea asiakirjan? Ei. Palvelimen
on tarkistettava kutsuja ja vanheneminen jokaisella lukukerralla. Tämä paikallinen esimerkki sitoo
kahvat käyttöjärjestelmän käyttäjään; jaettu palvelu tarvitsee todennetun
käyttäjän identiteetin ja asianmukaisen jaetun tallennuksen.

## Viitteet

- [Vanhentuneet ominaisuudet ja korvaavat vaihtoehdot](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Tilaton elinkaari](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Usean edestakaisen viestinvaihdon pyynnöt](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Mitä seuraavaksi

**Edellinen:** [multimodaalinen sisältö](../mcp-multi-modality/README.md) ·
**Seuraava:** [reititys](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->