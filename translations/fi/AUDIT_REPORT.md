# MCP-opetussuunnitelman validointiauditointi

> **Historiallinen lähtötaso, 2. joulukuuta 2026:** Tämä osittainen raportti säilyttää
> alkuperäiset auditointitilannekuvat ja esimerkkitulokset; se ei ole ajantasainen migraatio-
> tilanneraportti eikä tietoturvahyväksyntä. Katso
> [korjausraportti](./REMEDIATION_REPORT.md) myöhemmät muutokset, nykyinen
> varmennuskattavuus ja jäljellä olevat esteet. Erillinen liite toimitetaan
> erikseen [PR:ssä #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> sen suhteellinen linkki toimii vasta, kun kyseinen PR on yhdistetty.
>
> **Oikaisu, 3. joulukuuta 2026:** koordinoivan auditoinnin tarkastuksessa, jossa selvitettiin
> kunkin tietueen todellinen tila, havaittiin, että molemmissa 185 tietueen viennissä oli
> **184 avointa hälytystä** (21 kriittistä, 45 vakavaa, 96 keskitasoista ja 22 vähäistä) sekä yksi keskitasoinen
> hälytys, joka oli jo korjattu 23. lokakuuta ennen tätä auditointia. Riippumaton
> sivutettu kysely vahvisti nämä tilat. Push-ilmoituksen 184 hälytyksen määrä oli
> oikein; 185 palautunutta tietuetta ei tarkoittanut 185 avointa hälytystä. Yhtäkään aktiivista sulkemista
> ei lueta ehdotettujen korjausten ansioksi. Alla olevat alkuperäiset määrät säilytetään
> historiallisena raportointina, eivät ajantasaisina korjattuina kokonaistilanteina; katso
> [korjausraportista](./REMEDIATION_REPORT.md) lopullinen täsmäytys.
> Hylätyt Dependabot-
> hälytykset, avoimet koodin skannauksen hälytykset ja repositorion tietoturvatiedotteet palauttivat kukin
> nollan; nämä määrät eivät osoita skannerin kattavuutta. Salaisuuksien skannaus
> palautti HTTP 404:n, ja tietoturva-asetukset HTTP 403:n/ja 404:n, joten ne
> jäävät **VARMENTAMATTA**. Avoimissa PR:issä olevat korjaukset eivät ole aktiivisten hälytysten sulkemisia.

## Yhteenveto

**Tila: osittainen; ei tietoturvahyväksyntä.** Tämä auditointi alkoi
`main` klo `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2. joulukuuta
2026. Luodut käännökset ja käännetyt kuvat jätettiin pois.
Korjausten kuvaukset koskevat valmisteltuja pull requesteja, eivät muutoksia, jotka olisi jo
yhdistetty `main`.

Nykyinen määritys on edelleen **2026-07-28**. Useissa testatuissa esimerkeissä
käytetään tätä versiota; kahdeksan testattua JavaScript-/TypeScript-palvelinta neuvottelee edelleen
päiväyksen 2025-11-25 versiota. Ne ovat vanhan yhteensopivuuden esimerkkejä, eivät nykyisen protokollan
toteutuksia.

Molemmat GitHubin sivutetut tilannekuvat sisältävät **185 avointa Dependabot-hälytystä**.
Hälytyksiä ei hylätty, pull requesteja ei yhdistetty eikä salaisuuksia
kierrätetty. Salaisuuksien skannaus ei ollut käytettävissä; tyhjä koodin skannauksen hälytys
vastaus ei osoita, että CodeQL kattaa repositorion.

| Vakavuusaste | Aktiivisia ennen | Aktiivisia jälkeen | Uusia, paikallisesti alkuperäisen vaikutusalueen ulkopuolella | Jo korjattu auditoidussa main-haarassa | Edelleen vaikutuksen alaisia tai paikallisesti päivittämättä |
|---|---:|---:|---:|---:|---:|
| Kriittinen | 21 | 21 | 4 | 2 | 15 |
| Vakava | 45 | 45 | 36 | 0 | 9 |
| Keskitasoinen | 97 | 97 | 89 | 1 | 7 |
| Vähäinen | 22 | 22 | 20 | 0 | 2 |
| Yhteensä | 185 | 185 | 149 | 3 | 33 |

Nämä ovat **hälytystapausten määriä,**, eivät yksilöllisten haavoittuvuuksien määriä. Paikalliset
versioalueiden vertailut eivät ole GitHubin ratkaisuja, uusi kattava tietoturvatiedotteiden
skannaus tai todiste hyväksikäytettävyydestä. GitHubin määrät eivät muutu, ennen kuin
ylläpitäjät yhdistävät soveltuvat muutokset ja GitHub laskee hälytykset uudelleen.

Rajoitettu oheisraportti sisältää 185-rivisen hälytysrekisterin, alkuperäiset
ja lopulliset versiov vertailut, tietoturvatiedotteiden tunnisteet, korjausryhmät, yksittäiset
esteet ja täydellisen inventaarion. Todentamattomat hälytysviennit ja
peitetyt salaisuuksien skannauksen ehdokkaat jätetään tarkoituksella **julkaisematta tässä
julkisessa repositoriossa**, tiedoston [SECURITY.md](./SECURITY.md).
mukaisesti. Oheisraportti ja komentojen todisteet säilytetään auditointi-istunnon yhteydessä.

## Lähtötaso

Viralliset lähteet tarkistettiin **2.12.2026 UTC**. Pakettiversio ei ole
protokollaversio, eikä julkaisutiedote todista, että esimerkki rakentuu.

| Komponentti | Havaittu uusin vakaa versio | Lähde ja rajaukset |
|---|---|---|
| MCP-määritys | 2026-07-28 | [Määrityksen](https://modelcontextprotocol.io/specification), [julkaisutiedot](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Koko sivutettu julkaisuhistoria ei sisältänyt uudempaa julkaisua tai RC-versiota; 2026-07-28-RC edeltää lopullista julkaisua. |
| Python `mcp` | 2.3.0 | [Virallinen julkaisu](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 tai uudempi. |
| TypeScriptin jaettu SDK | 2.4.0 | [Virallinen julkaisu](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client-, server-, core- ja server-legacy-paketeilla on erilliset paketit. Node-sovittimen julkaisu on 2.1.2. |
| TypeScriptin monoliittinen SDK `@modelcontextprotocol/sdk` | 1.32.2 | [Virallinen julkaisu](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Älä asenna olematonta monoliittista SDK-versiota 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Virallinen julkaisu](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Suorituksenaikaista toimintaa ei ole tässä varmennettu. |
| Java SDK | 2.2.0 | [Virallinen julkaisu](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Virallinen julkaisu](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI:n ja pohjana olevan Java SDK:n versionumerot ovat erilaiset. |
| Rust `rmcp` | 3.12.1 | [Virallinen julkaisu](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Ei löydy | Auditoiduista englanninkielisistä moduuleista ei löytynyt seurattuja Go-riippuvuusluettelotiedostoja. |
| MCP Inspector | 2.17.0-julkaisu | [Virallinen julkaisu](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Määritetty npm-peili ilmoitti versioksi 2.16.0; julkaisujen vastaavuus ja Inspector 2.17.0:n suoritus ovat **VARMENTAMATTA**. |
| Valtuutus | 2026-07-28 | [Viralliset valtuutusvaatimukset](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Tietoturvan parhaat käytännöt | 2026-07-28 | [Viralliset tietoturvaohjeet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Hälytysrekisteri

Rajoitettu rekisteri sisältää yhden rivin jokaista aktiivista hälytystä kohden, mukaan lukien lähteen,
määrän, GHSA:n,/CVE:n, vakavuuden ja ilmoitetun CVSS-pistemäärän, paketin, ekosysteemin ja manifestin,
moduulin, vaikutuksen alaisen versioalueen, korjatun version, riippuvuussuhteen ja laajuuden,
Dependabot-PR:n, iän UTC-päivinä, lähtötason versiot, lopulliset versiot ja käsittelypäätöksen.
Puuttuvat kentät on merkitty **VARMENTAMATTA**, eikä niitä ole päätelty.

Vienti sisältää kaikki avoimien ja hylättyjen Dependabot-hälytysten sivut, avoimet
koodin skannauksen hälytykset ja repositorion tietoturvatiedotteet. Molemmat tilannekuvat palauttivat:

| Lähde | Havaittu tulos |
|---|---|
| Avoimet Dependabot-hälytykset | 185: 179 npm, 2 pip, 4 Rust |
| Hylätyt Dependabot-hälytykset | 0 |
| Avoimet koodin skannauksen hälytykset | 0; skannerin käyttöönottoa ja kielikattavuutta ei ole varmennettu |
| Avoimet salaisuuksien skannauksen hälytykset | **VARMENTAMATTA: HTTP 404**, poistettu käytöstä tai ei käytettävissä |
| Repon tietoturvatiedotteet | 0 |
| Avoimet Dependabot-PR:t | 0; tarkastettavia tai yhdistettäviä Dependabot-PR:iä ei ole |

Kolme aktiivista hälytystä ovat vanhentuneita auditoituihin `main` lukitustiedostoihin nähden. Rajoitettu
liite kirjaa täsmälliset todisteet ja suosittelee uudelleenlaskentaa ennen
hylkäämisen `inaccurate` harkitsemista. Niitä ei lueta näiden korjausten ansioksi.
Muilla ratkaisemattomilla ryhmillä on nimetty omistajarooli, nimenomainen este ja
väliaikainen lievennys; repositorio ei ole määrittänyt yksittäistä omistajaa.

### Valmistellut pull requestit

| Laajuus | Pull request | Alkuperäisiä hälytystapauksia, joihin puututtiin | Rajoitukset |
|---|---|---:|---|
| Moduulin 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Kaikki 12 auth-testiä läpäisevät; tämä ei ole väite puhtaasta npm audit -tuloksesta. |
| Moduulin 03 npm ja laskimet | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Kaksi paikkamerkin testikomentoa epäonnistuu; basic-hostin puhdas asennus on estynyt; vanhan SDK:n migraatio on kesken. |
| Moduulin 10 laboratorion lukitustiedostot | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Kaksi jo korjattua irrallista lukitustiedoston merkintää poistettiin myös; ulkoisia Git/desktop-toimintoja ei suoritettu. |

Käytettiin alkuperäisiä paketinhallinnan ratkaisuja. Muuttumattomien npm-artefaktien SHA512-eheysarvot
säilytettiin. Pythonin lukitustiedostot säilyttävät alkuperäiset
julkisten artefaktien URL-osoitteet ja tiivisteet; niiden riippuvuusgraafit vastaavat natiivia `uv`
uudelleenluontia. Peilikohtaisia rekisterin URL-osoitteita ei tarkoituksella lisätty.
Moduulissa 04 ei ole nettomuutosta riippuvuuksissa: yritetty päivitys ei ratkaissut
sen jäljellä olevia hälytyksiä.

## Inventaario

Staattinen inventaario sisältää **77 mahdollista esimerkki-/laboratorion juurihakemistoa** ja **46
riippuvuusmanifestia** moduuleissa 00–12. Jotkin juurihakemistot ovat kattavia
oppitunteja tai upotetun koodin laboratorioita; tämä ei tarkoita, että kyseessä olisi 77 itsenäisesti suoritettavaa
sovellusta tai jokaisen koodilohkon tyhjentävä luettelointi.

<!-- audit:inventory-summary -->

| Havaittu tyyppi | Mahdolliset juurihakemistot |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/upotetut koodinpätkät | 16 |
| Muistikirja | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Rajoitettu inventaario sisältää pyydetyt juurikohtaiset kentät: moduulin, polun,
kielen, ilmoitetun suoritusympäristön, MCP SDK -määrityksen ja saatavilla olevan ratkaistun version,
mainitut ja havaitut protokollaversiot, siirtokerroinsignaalit, valtuutuksen
tarkistustilan, testien tunnistuksen, README-tiedoston/suoritusvaiheiden tarkistustilan ja hälytysmäärät
vakavuusasteittain. Avainsanaosumat eivät yksinään todista valtuutuksen
tai siirtokerroinkäyttäytymisen oikeellisuutta.

### Versiokiinnitykset ja yhteensopivuuspäätökset

- Auth-esimerkin nykyiset TypeScriptin modulaariset paketit ratkeavat SDK-versioon 2.4.0;
  sen manifestin versioalueet ovat yhteensopivia tämän vakaan julkaisulinjan kanssa.
- Testatut monoliittisen SDK:n 1.x-esimerkit ovat vanhaa versiota. Säilytä niiden merkinnät, kunnes
  tuonnit, API:t, manifestit, asiakkaat ja protokollatarkistukset siirretään yhdessä; pelkkä
  onnistunut TypeScript-koonti ei riitä.
- Tapaustutkimuksen Python- `<2` rajaus suojaa Chainlitin/Semantic Kernel -
  yhteensopivuutta. Uusi rajattu ratkaisu läpäisi `pip-audit`. Raja-arvon
  poistaminen ilman integraation testaamista on **VARMENTAMATTA**.
- Rustin `rmcp` 2.1.0-määritykset ovat jäljessä vakaasta versiosta 3.12.1. Spring
  AI 2.0.2:ta käyttävät Java-esimerkit ovat jäljessä versiosta 2.1.0. Yhteensopivuus ja korjaukset näissä
  rajoituksissa edellyttävät puuttuvia työkaluketjuja; testaamattomia pääversion päivityksiä ei tehty.
- C-kielen# määritykset versiossa 2.4.0 vastaavat havaittua SDK:n lähtötasoa, mutta paketin palautus,
  koonnit, testit ja protokollan suoritus ovat edelleen **VARMENTAMATTA**.
- Inspectorin riippuvuuksiin sisältyy vanhempia ja esijulkaistuja SDK-komponentteja. Peilin
  ristiriita estää väittämästä, että uusin Inspector olisi asennettu.

Rajoitettu liite sisältää lähdekoodirivikohtaisen versiokiinnityshakemiston ja päätökset.
Tekstissä mainittuja versioita ei automaattisesti käsitellä pakotettuina riippuvuusrajoina.

## Määrityksenmukaisuus

Alla olevat tilat koskevat **viitattua näyttöä**, eivät jokaista esiintymää
repositoriossa. Oikea dokumentaatio on eri asia kuin suorituksenaikainen vaatimustenmukaisuus.

<!-- audit:conformance -->

| Vaatimus | Arvio | Tiedosto- ja/riviviitteet | Rajaus |
|---|---|---|---|
| Tilaton ydin ja pyyntömetatiedot | Oppaassa oikein; vanha koodi on yhä jäljellä | `01-CoreConcepts/mcp-2026-07-28.md:73` | Seitsemän modernia Pythonin löytämistarkistusta läpäisi; kahdeksan testattua JS-/TS-kohdetta käyttää yhä vanhaa kättelyä. |
| Löytö ja versiovirheet | Oppaassa ja testatussa modernissa osajoukossa oikein | `01-CoreConcepts/mcp-2026-07-28.md:73` | Seitsemän kohdetta hylkäsi tukemattoman version virheellä -32022. |
| Reititysotsakkeet ja poistettu GET-/jatkettavuus | Oppaassa oikein; muut HTTP-esimerkit VARMENTAMATTA | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Auth-HTTP-testit läpäisevät; koko repositorion kattavaa HTTP-vaatimustenmukaisuustarkistusta ei ole. |
| MRTR-syötepyynnöt ja vastaukset | Virheellinen esimerkki korjattu | `01-CoreConcepts/mcp-2026-07-28.md:106` | Esimerkissä käytetään nyt metodia/params ja objektiskeemaa; InputRequiredResult validoitiin MCP 2.3.0:n tyyppejä vasten. |
| Pakollinen resultType | Puuttuva selitys lisätty; testattu osajoukko oikein | `01-CoreConcepts/mcp-2026-07-28.md:135` | Kaikissa havaituissa onnistuneissa modernin savutestin vastauksissa on complete. |
| Poistettu ping- ja lokituksen/setLevel-metodi | Puuttuva selitys lisätty | `01-CoreConcepts/mcp-2026-07-28.md:151` | Pyyntökohtainen lokitaso on dokumentoitu; näiden metodien puuttumista ei testattu tyhjentävästi. |
| Tehtävät ja laajennukset | Oppaassa oikein; opinto-oppaan merkinnät korjattu | `01-CoreConcepts/mcp-2026-07-28.md:170` | Kokeellisia Tasks-integraatioita ei suoritettu kokonaan. |
| Välimuistikentät ja deterministiset luettelot | Puutteellinen selitys korjattu; testattu osajoukko havaittu | `01-CoreConcepts/mcp-2026-07-28.md:144` | Modernit välimuistitettavat savutestivastaukset tarkastettiin; toistuvat työkaluluettelot säilyttivät järjestyksensä prosessin sisällä. |
| Puuttuvan resurssin virhe -32602 | Oppaassa oikein; suorituksenaikainen virheiden kattavuus VARMENTAMATTA | `01-CoreConcepts/mcp-2026-07-28.md:225` | Ei väitetä, että jokaisen palvelimen puuttuvan resurssin haaraa olisi testattu. |
| 3.14 Otanta | Oikea käytöstäpoistoilmoitus ja korvaava ratkaisu | `03-GettingStarted/14-sampling/README.md:4` | Palveluntarjoajapohjaiset korvaavat kutsut ovat UNVERIFIED ilman tunnistetietoja. |
| 5.4 Roots | Oikea käytöstäpoistoilmoitus ja korvaava ratkaisu | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Roots-toimintoa ei ole tarkoitettu käyttöoikeuksien valvontamekanismiksi. |
| 5.6 Otanta | Oikea käytöstäpoistoilmoitus ja korvaava ratkaisu | `05-AdvancedTopics/mcp-sampling/README.md:4` | Säätäminen/palveluntarjoajaesimerkkejä ei suoritettu kattavasti. |
| Nimenomaiset kutsujen väliset kahvat | Oikein oppaassa; valtuutusta koskeva täsmennys lisätty | `01-CoreConcepts/mcp-2026-07-28.md:93` | Kutsujan sidonta, toimintokohtainen valtuutus sekä vanheneminen ja peruutus on dokumentoitu. |
| Isännän/asiakkaan/palvelimen/mallin terminologia | Oikein otoksen keskeisissä määritelmissä; yleiskatsaus UNVERIFIED | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Isäntä luo asiakaskomponentteja; mallin tarkoitus ei itsessään tarkoita MCP-siirtototeutusta. |

<!-- /audit:conformance -->

Seitsemän Python-kohdetta hyväksyi 2026-07-28 löydön ja hylkäsi tukemattoman
version, jossa oli `-32022`; kahdeksan JavaScript-/TypeScript-kohdetta neuvotteli sen sijaan vanhan
vastaavan. Toistuvilla `tools/list` pyynnöillä oli vakaa järjestys
kussakin testatussa prosessissa. Tämä ei todista eri instanssien välistä järjestystä eikä kaikkia
vaatimustenmukaisuustestin tilanteita.

## Otoksen tulokset

**PASS** alla tarkoittaa, että nimetty tarkistus läpäistiin, ei sitä, että kaikki pyydetyt
päästä päähän -tilanteet läpäistiin. **FIXED** tarkoittaa, että toistettu ja korjattu
virhe. **FAIL** tarkoittaa, että suoritettu tarkistus epäonnistui. **BLOCKED** tarkoittaa, että vaadittu
kattavuus on puutteellinen. Täydellinen juurikohtainen matriisi on alla.

<!-- audit:sample-results -->

| Juuri | Suoritetut tarkistukset | Tila | Tarkennus |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm-paketti PASS | BLOCKED | Koonti- ja/asennustarkistukset läpäistiin; koko esimerkin/integraatiokattavuus on edelleen puutteellinen |
| `03-GettingStarted/01-first-server/solution/dotnet` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/01-first-server/solution/java` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | stdio-savukoe läpäistiin; kyseessä ei ollut täydellinen README-tiedoston/pilvi-/HTTP-validointi |
| `03-GettingStarted/01-first-server/solution/rust` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/01-first-server/solution/typescript` | npm-paketti PASS; stdio PASS (2025-11-25) | BLOCKED | stdio-savukoe läpäistiin; kyseessä ei ollut täydellinen README-tiedoston/pilvi-/HTTP-validointi |
| `03-GettingStarted/02-client` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/02-client/solution/dotnet` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/02-client/solution/java` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/02-client/solution/python` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/02-client/solution/rust` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/02-client/solution/server` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/02-client/solution/typescript` | npm-paketti PASS; stdio PASS (2025-11-25) | BLOCKED | stdio-savukoe läpäistiin; kyseessä ei ollut täydellinen README-tiedoston/pilvi-/HTTP-validointi |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/03-llm-client/solution/java` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/03-llm-client/solution/python` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/03-llm-client/solution/rust` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm-paketti PASS; stdio PASS (2025-11-25) | BLOCKED | stdio-savukoe läpäistiin; kyseessä ei ollut täydellinen README-tiedoston/pilvi-/HTTP-validointi |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | stdio-savukoe läpäistiin; kyseessä ei ollut täydellinen README-tiedoston/pilvi-/HTTP-validointi |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm-paketti PASS; stdio PASS (2025-11-25) | BLOCKED | stdio-savukoe läpäistiin; kyseessä ei ollut täydellinen README-tiedoston/pilvi-/HTTP-validointi |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/06-http-streaming/solution/python` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | stdio-savukoe läpäistiin; kyseessä ei ollut täydellinen README-tiedoston/pilvi-/HTTP-validointi |
| `03-GettingStarted/10-advanced/code/typescript` | npm-paketti FAIL | FAIL | Koonti onnistui; ilmoitettu testi on epäonnistuva paikkamerkki |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm-paketti PASS | BLOCKED | Koonti- ja/asennustarkistukset läpäistiin; koko esimerkin/integraatiokattavuus on edelleen puutteellinen |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm-paketti PASS | BLOCKED | Koonti- ja/asennustarkistukset läpäistiin; koko esimerkin/integraatiokattavuus on edelleen puutteellinen |
| `03-GettingStarted/11-simple-auth/solution/python` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm-paketti PASS | BLOCKED | Koonti- ja/asennustarkistukset läpäistiin; koko esimerkin/integraatiokattavuus on edelleen puutteellinen |
| `03-GettingStarted/14-sampling/code/python` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/14-sampling/solution/python` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm-paketti FAIL | FAIL | Koonti onnistui; ilmoitettu testi on epäonnistuva paikkamerkki |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm-paketti FAIL | BLOCKED | Puhdas asennus estyi, koska vaadittu peilivaraston artefakti ei ollut saatavilla |
| `03-GettingStarted/samples/csharp/src` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/samples/java/calculator` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/samples/javascript` | npm-paketti PASS; stdio PASS (2025-11-25) | FIXED | Toistettu stdout-protokollavirhe korjattiin; aritmetiikka- ja nollalla jakamisen regressiotesti läpäistiin |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28); 2 pytest-testiä ja suorat protokolla-/toimintotarkistukset PASS | PASS | Laskimen stdio-tarkistukset läpäistiin; tämä ei ole yleinen vaatimustenmukaisuustodistus |
| `03-GettingStarted/samples/rust` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `03-GettingStarted/samples/typescript` | npm-paketti PASS; stdio PASS (2025-11-25) | FIXED | Toistettu stdout-protokollavirhe korjattiin; aritmetiikka- ja nollalla jakamisen regressiotesti läpäistiin |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `04-PracticalImplementation/samples/java/containerapp` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `04-PracticalImplementation/samples/javascript` | npm-paketti PASS; stdio PASS (2025-11-25) | BLOCKED | stdio-savukoe läpäistiin; kyseessä ei ollut täydellinen README-tiedoston/pilvi-/HTTP-validointi |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | stdio-savukoe läpäistiin; kyseessä ei ollut täydellinen README-tiedoston/pilvi-/HTTP-validointi |
| `04-PracticalImplementation/samples/typescript` | npm-paketti PASS; stdio PASS (2025-11-25) | BLOCKED | stdio-savukoe läpäistiin; kyseessä ei ollut täydellinen README-tiedoston/pilvi-/HTTP-validointi |
| `05-AdvancedTopics` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `05-AdvancedTopics/mcp-oauth2-demo` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `05-AdvancedTopics/web-search-mcp` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest-tapausta PASS | PASS | Dokumentoitu paikallinen luotettavuustesti suoritettiin; isännöityjen palveluiden integraatiota ei väitetä |
| `09-CaseStudy/docs-mcp/solution/python` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | stdio-savukoe läpäistiin; kyseessä ei ollut täydellinen README-tiedoston/pilvi-/HTTP-validointi |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm-paketti PASS | BLOCKED | Koonti- ja/asennustarkistukset läpäistiin; koko esimerkin/integraatiokattavuus on edelleen puutteellinen |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | Löytö/valesäätilatesti läpäistiin; ulkoisia Git- ja VS Code -työkaluja ei tarkoituksella kutsuttu |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm-paketti PASS | BLOCKED | Koonti- ja/asennustarkistukset läpäistiin; koko esimerkin/integraatiokattavuus on edelleen puutteellinen |
| `11-MCPServerHandsOnLabs/00-Introduction` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `11-MCPServerHandsOnLabs/01-Architecture` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `11-MCPServerHandsOnLabs/02-Security` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `11-MCPServerHandsOnLabs/03-Setup` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `11-MCPServerHandsOnLabs/04-Database` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa, suoritusaikaa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Suoritusaikaa ei ole vahvistettu; vain staattinen luettelo | BLOCKED | Vaadittua puhdasta, vain README-tiedostoon perustuvaa käyttöönottoa,/työkalukutsuja tai integraatioita ei testattu täysin |
| `11-MCPServerHandsOnLabs/06-Tools` | SUORITUSTA EI VARMENNETTU; vain staattinen inventaario | ESTETTY | Puhdasta README-ohjeiden mukaista asennusta, suorituksen/työkalukutsuja tai integraatioita ei testattu kokonaisuudessaan |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | SUORITUSTA EI VARMENNETTU; vain staattinen inventaario | ESTETTY | Puhdasta README-ohjeiden mukaista asennusta, suorituksen/työkalukutsuja tai integraatioita ei testattu kokonaisuudessaan |
| `11-MCPServerHandsOnLabs/08-Testing` | SUORITUSTA EI VARMENNETTU; vain staattinen inventaario | ESTETTY | Puhdasta README-ohjeiden mukaista asennusta, suorituksen/työkalukutsuja tai integraatioita ei testattu kokonaisuudessaan |
| `11-MCPServerHandsOnLabs/09-VS-Code` | SUORITUSTA EI VARMENNETTU; vain staattinen inventaario | ESTETTY | Puhdasta README-ohjeiden mukaista asennusta, suorituksen/työkalukutsuja tai integraatioita ei testattu kokonaisuudessaan |
| `11-MCPServerHandsOnLabs/10-Deployment` | SUORITUSTA EI VARMENNETTU; vain staattinen inventaario | ESTETTY | Puhdasta README-ohjeiden mukaista asennusta, suorituksen/työkalukutsuja tai integraatioita ei testattu kokonaisuudessaan |
| `11-MCPServerHandsOnLabs/11-Monitoring` | SUORITUSTA EI VARMENNETTU; vain staattinen inventaario | ESTETTY | Puhdasta README-ohjeiden mukaista asennusta, suorituksen/työkalukutsuja tai integraatioita ei testattu kokonaisuudessaan |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | SUORITUSTA EI VARMENNETTU; vain staattinen inventaario | ESTETTY | Puhdasta README-ohjeiden mukaista asennusta, suorituksen/työkalukutsuja tai integraatioita ei testattu kokonaisuudessaan |

<!-- /audit:sample-results -->

### Komennot ja havaittu tuloste

| Tarkistus | Komennot | Havaittu näyttö |
|---|---|---|
| npm-projektien tarkistukset | Kussakin 17 projektissa: `npm ci --ignore-scripts --no-audit --no-fund`, määritetyt koontiversiot ja määritetyt testit, jos niitä oli | 14 komentokokonaisuutta onnistui, 3 epäonnistui. Useimmissa projekteissa ei ole testejä. Elinkaariskriptit poistettiin tarkoituksella käytöstä, joten kyse ei ole kaikkien README-asennusohjeiden kirjaimellisesta suorittamisesta. |
| Laskimen regressiotestaus | JavaScript- `npm test`ja TypeScript- `npm test` koontiversiot jaetun testin suorittamisen jälkeen | Molemmat onnistuivat. Ennen korjausta käynnistyksen yhteydessä tulosteeseen kirjoitettu teksti aiheutti JSON-jäsennyksen epäonnistumisen. Kaikki neljä aritmeettista työkalua sekä nollalla jakaminen tarkistetaan. |
| TypeScript-todennus | `npm run build` ja `npm test` | Koontiversio ja 12 testiä onnistuivat. Ulkoisen valtuutuspalvelun kautta kirjautumista ei testattu. |
| Python-laskin | `python -m pytest -q`; olemassa olevat `test_calculator.py` | kaksi pytest-testiä ja suorat protokollan/toimintotarkistukset onnistuivat. |
| Luotettavuuden sivupalvelu | `python -m unittest discover` sen esimerkkihakemistossa | Kuusi testiä onnistui, mukaan lukien virhetilanteen/uudelleenkäynnistys- ja/samanaikaisuustapaukset. |
| Stdio-protokollan savutesti | Istuntokohtainen `smoke-stdio.py` käynnistää kunkin palvelimen ja lähettää JSON-RPC- | 14 HYVÄKSYTTY, 1 ESTETTY. Löytötoiminto tai vanha alustus, työkalujen listaus toistamiseen, tarkistetut turvalliset työkalukutsut, tarjolla olevat resurssit,/mallit ja kehotteet testattiin. Vaaditut nykyiset `resultType` ja välimuistikentät tarkastettiin. |
| Python-syntaksi | Jäsennä kaikki jäljitetyt englanninkieliset Python-tiedostot komennolla `ast.parse` | 39 tiedostoa jäsennettiin. Tämä ei osoita suorituksenaikaista oikeellisuutta. |
| Laboratorion lukitusten palautus | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Molemmat lopulliset kanoniset lukitustiedostot palautettiin; kummassakin 38 pakettia. Savutestit käyttivät täsmälleen näitä laboratorioympäristöjä. |

Edistyneet TypeScript- ja MCP Apps my-app -projektit kääntyvät, mutta niiden määritetyt
testiskriptit ovat epäonnistuvia paikkamerkkejä. Basic-host ei pysty suorittamaan puhdasta
asennusta, koska määritetty peili palauttaa vaaditulle artefaktille 404-virheen.
Älä poista näitä epäonnistumisia huomaamatta tai väitä esimerkkejä täysin testatuiksi.

Eristetyssä auditointityökalussa käytettiin Node 24.23.0:aa ja Python 3.13.14:ää. Isäntäkoneessa
oli .NET-suoritusaikaympäristö mutta ei .NET SDK:ta, eikä Java-/Maven- tai Rust-/Cargo-työkaluketjua ollut.
Näiden koontiversioita, testejä, natiiveja skannereita ja live-protokollatarkistuksia ei ole **VARMENNETTU**.
Jaetun koneen globaaleihin suoritusaikaympäristöihin ei tehty muutoksia.

Pilvipohjainen koodi, mallien käytöstä poistaminen,/käyttöönottojen saatavuus, Azure-
määritys, live OAuth -palveluntarjoajien työnkulut, tietokannan RLS-eristys, VS Code -
vuorovaikutus ja HTTP-käyttäytyminen todennustestien ulkopuolella ovat edelleen **VARMENTAMATTA**.
Tunnistetietoja ei annettu. Käyttöönottoaliaksia ei pidä olettaa
kanonisiksi mallitunnisteiksi. Kaikkia README-esimerkkejä ei käännetty tai verrattu
niiden toteutuksiin, eikä kaikkiin laboratorioihin lisätty puuttuvia savutestejä.

## Tietoturvahavainnot

### Sisällön tarkastelu

Lähteen [tietoturvaopas](./02-Security/mcp-security-best-practices.md)
kattaa jo tunnuksen yleisön validoinnin, välityksen eston, kutsujaan sidotut tunnisteet,
vähimmät oikeudet, syöterajat, työkalumääritysten muutokset ja välityspalvelimen suostumuksen.
Todennus- [esimerkki](./02-Security/samples/cimd-dcr-auth/README.md) erottelee
resurssipalvelimen validoinnin asiakkaan/valtuutuspalvelimen vastuista,
suosii CIMD:tä, dokumentoi PKCE- ja SSRF-suojaukset sekä sisältää testit JWT:lle ja
käyttöoikeusalueille. Nämä havainnot eivät ole kaikkien tietoturvaesimerkkien täydellinen katselmointi.

<!-- audit:security-coverage -->

| Aihe | Arvio | Tiedosto/rivin näyttö |
|---|---|---|
| OAuth 2.1 / PKCE | Sisältyy todennuksen määritykseen; live-palveluntarjoajan työnkulkua EI VARMENNETTU | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Suojattujen resurssien metatiedot ja resurssi-indikaattorit | Sisältyy todennusohjeisiin; palveluntarjoajien välistä yhteentoimivuutta EI VARMENNETTU | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Yleisön validointi / välityksen esto | Sisältyy; JWT-/käyttöoikeusaluetestit läpäisty todennusesimerkissä | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 -myöntäjän validointi | Ehdollista puuttuvan myöntäjän sääntöä korjattu; asiakkaan selainvirtaa EI VARMENNETTU | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD:tä suositaan / DCR vanhentunut | Sisältyy; mekanismien luokittelu testattu | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Hämmentynyt sijainen | Sisältyy; välityspalvelimen täydellistä toteutusta EI VARMENNETTU | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Dokumentoitu valtuutuspalvelimen vastuuksi; toteutuksen kattavuutta EI VARMENNETTU | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Istuntojen ja tunnisteiden kaappaus | Sisältyy tunnisteiden osalta; kaikkia säilytettyjä vanhoja istuntoja EI VARMENNETTU | `02-Security/mcp-security-best-practices.md:56` |
| Kehoteruiskutus, tietojen myrkytys ja rug pull -hyökkäykset | Rajaukset/metatietojen muutosten hallinta sisältyy; tehokkuutta EI VARMENNETTU | `02-Security/mcp-security-best-practices.md:76` |
| Vähimmät oikeudet ja syötteen validointi | Sisältyy; ei osoita, että jokainen upotettu esimerkki toteuttaa ne | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS-uudelleensidonta | EI VARMENNETTU kaikissa HTTP-esimerkeissä | `03-GettingStarted/11-simple-auth/README.md:235` |
| Salaisuuksien käsittely ja tunnuksen/PII-lokitus | Skannerin kattavuus osittainen; historiaa ja kaikkia lokituspolkuja EI VARMENNETTU | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID ja tietokannan RLS | Valittua tekstiä tarkasteltu; vuokraajaisolointia ja live-identiteettivirtaa EI VARMENNETTU | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Korjattu opastusteksti selittää ehdollisen puuttuvan`iss` hylkäyksen,
eheydeltä suojatun MRTR-tilan ja jokaisen tunnistetoiminnon valtuutuksen.
Tietokanta, edistynyt OAuth, Entra ID ja muut suuret upotetut esimerkit
edellyttävät edelleen suorituksenaikaista ja rivi riviltä tehtävää semanttista tarkastelua. Emme väitä, että
kaikki valtuutus-, komentotulkki-, SQL-, tiedostopolku-, Origin-, tunnusten lokitus- tai PII-käsittely
olisi turvallista.

### Koodikatselmoinnin kattavuus

Tässä ympäristössä käytettävissä oleva tietoturvakatselmoinnin apuri hyväksyi vain muutetut
tiedostot ja kieltäytyi lähtötilanteen tarkastelusta, koska alkuperäinen diff oli tyhjä. Siksi
sen tyhjän diff-tuloksen perusteella ei voida tehdä **lähtötilanteen** haavoittuvuusarviointia.
Tässä ei väitetä, että lähtötilanteen lähdekoodista olisi riippumattomasti vahvistettu uusi haavoittuvuus.

| # | Vakavuus | Tiedosto | Rivit | Haavoittuvuus | Luottamus |
|---|----------|------|-------|---------------|------------|

Tyhjä taulukko tarkoittaa, että **lähtötilanteen tarkastelu on kesken,**, ei sitä, ettei repositoriossa olisi riskejä.
Tunnetut riippuvuushälytykset on lueteltu kokonaisuudessaan rajoitetussa hälytysrekisterissä.
Mahdollisista arkaluonteisen lähdekoodin havainnoista on ilmoitettava MSRC:lle, ei julkisissa ongelmaraporteissa.

### Riippuvuus- ja salaisuusskannerit

| Skanneri | Tulos | Kattavuuden rajoitukset |
|---|---|---|
| `npm audit --package-lock-only --json` | Yritettiin kaikkien 17 npm-manifestin osalta; HTTP 429 esti toiminnan laajalti määritetyssä auditointipalvelussa | Myöhemmin onnistunut auth-projektin auditointi ilmoittaa silti ratkaisemattomasta tunnetusta tietoturvatiedotteesta. Suora yhteys rekisteriin epäonnistui TLS-virheeseen. Epäonnistuminen ei tarkoita, ettei haavoittuvuuksia olisi; uusien tietoturvatiedotteiden kattavuutta ei ole varmennettu. |
| `pip-audit` | Kaikissa viidessä Python-manifestin/riippuvuusratkaisukohteessa ei tunnettuja haavoittuvuuksia | Laskimen ympäristö, edistyneet vaatimukset, rajatut tapaustutkimusvaatimukset ja molemmat täsmälleen lukitut laboratorioympäristöt. Työkalujen alun perin vanhentunut pip päivitettiin eristetyssä ympäristössä ja tarkistettiin uudelleen. Kyse on tässä mainituista uusista riippuvuusratkaisuista tai täsmällisten ympäristöjen tarkistuksista, ei kaikkien historiallisten lukitustiedostojen skannauksesta. |
| NuGetin natiiviskannaus | **EI VARMENNETTU** | `dotnet list package --vulnerable --include-transitive` edellyttää puuttuvaa SDK:ta. |
| OWASP dependency-check | **EI VARMENNETTU** | Java-/Maven-työkalut puuttuvat. |
| `cargo audit` | **EI VARMENNETTU** | Rust-/Cargo-työkalut puuttuvat. Neljä Rust-hälytystä on edelleen dokumentoitu. |
| `govulncheck` | Ei sovellu | Go-manifesteja ei havaittu. |
| Gitleaks 8.30.1 | Kolme peitettyä työhakemistosta löytynyttä ehdokasta | Yksityisessä arvioinnissa tunnistettiin yksi salaisuudeton komentotulkin sijoitus ja kaksi vanhentunutta dokumentaation JWT:tä. Allekirjoituksen kelpoisuutta ja sitä, hyväksytäänkö näitä tunnuksia edelleen, ei ole varmennettu; mitään niistä ei ole vahvistettu aktiiviseksi tunnistetiedoksi. Luodut käännökset, riippuvuudet ja koontiversiot jätettiin pois. Git-historiaa ei skannattu. |

Täydentävissä skannauksissa ei vahvistettu uusia sovelluksiin liittyviä tietoturvatiedotteita
valmiin lisäskannauksen lisäksi. Natiiviskannausten puutteellisuus tarkoittaa, ettei tämä ole
todiste siitä, että GitHub löysi kaikki ongelmat. Jos ehdokas on todellinen tunnistetieto, käsittele
sitä vaarantuneena: omistajan on vaihdettava se välittömästi ja päätettävä historian
uudelleenkirjoittamisesta. Älä kopioi tunnusarvoja ongelmaraportteihin, PR-pyyntöihin tai tähän raporttiin.

### Repositorion tietoturva-asetukset

Asetukset tarkastettiin, mutta niitä ei muutettu.

| Asetus | Havainto | Suositeltu toimenpide |
|---|---|---|
| Dependabot-hälytykset | Lukuoikeus 185 aktiiviseen hälytykseen toimi; asetuspäätepiste palautti HTTP 404 -virheen | Ylläpitäjän tulee vahvistaa asetukset ja sallia uudelleenlaskenta yhdistämisten jälkeen. |
| Tietoturvapäivitykset | **EI VARMENNETTU: HTTP 404** | Ylläpitäjän vahvistus vaaditaan; avoimien Dependabot PR -pyyntöjen puuttuminen ei osoita, että päivitykset olisi poistettu käytöstä. |
| Versiopäivitykset | Ei jäljitettyjä `.github/dependabot.yml` tai `.yaml` löydettyjä | Lisää kattavuus jokaiselle manifestihakemistolle ja ekosysteemille ylläpitäjän tarkastelun jälkeen. |
| CodeQL:n oletusmääritys/kielet | **EI VARMENNETTU: HTTP 403**, edellyttää ylläpitäjän valtuutusta; CodeQL-työnkulkua ei löydetty | Vahvista käytössä oleva määritys ja kattavuus löydetyille kielille. |
| Salaisuuksien skannaus/push-suojaus | **EI VARMENNETTU**: hälytyspäätepiste 404; repositorion tietoturva-asetukset puuttuvat vastauksesta | Ylläpitäjän on erotettava käytöstä poistetut ominaisuudet riittämättömistä käyttöoikeuksista. |
| Yksityinen haavoittuvuuksista ilmoittaminen | API palautti nimenomaisesti `enabled: false` | Vahvista käytäntö ylläpitäjien kanssa; dokumentoitu ilmoituskanava on MSRC. Älä ota kilpailevaa ilmoituskanavaa käyttöön ilman hyväksyntää. |

## Dokumentaation ongelmat

Linkkitarkistin jäsensi **158 englanninkielistä Markdown-tiedostoa**, ja löysi **599 paikallista
linkkiesiintymää** sekä **601 yksilöllistä ulkoista kohdetta** ennen uutta raporttia.
Se löysi 583 olemassa olevaa paikallista polkua ja 16 puuttuvan polun esiintymää. Ulkoisista
kohteista 530 oli tavoitettavissa, 34 palautti HTTP 404 - tai/410-virheen, jotka vahvistettiin GET-pyynnöllä,
27 HTTP-vastausta jäi varmentamatta, 9 verkkopyyntöä epäonnistui ja 1 esimerkin/paikallinen URL ohitettiin.
Todennusta tai tiettyä kontekstia edellyttävä 404-virhe ei välttämättä tarkoita, että resurssi olisi poistettu käytöstä.

<!-- audit:links -->

| Lähde | Kohde | Havainto |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Polku puuttuu (4 esiintymää) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Polku puuttuu (2 esiintymää) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Polku puuttuu (2 esiintymää) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Polku puuttuu (4 esiintymää) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Polku puuttuu (2 esiintymää) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Polku puuttuu (2 esiintymää) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET palautti 404; korvaavaa kohdetta EI VARMENNETTU |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; korvaavaa ei ole vahvistettu |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; korvaavaa ei ole vahvistettu |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; korvaavaa ei ole vahvistettu |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; korvaavaa ei ole vahvistettu |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; korvaavaa ei ole vahvistettu |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; korvaavaa ei ole vahvistettu |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; korvaavaa ei ole vahvistettu |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; korvaavaa ei ole vahvistettu |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; korvaavaa ei ole vahvistettu |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; korvaavaa ei ole vahvistettu |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; korvaavaa ei ole vahvistettu |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; korvaavaa ei ole vahvistettu |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; korvaavaa ei ole vahvistettu |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; korvaavaa ei ole vahvistettu |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; korvaavaa ei ole vahvistettu |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; korvaavaa ei ole vahvistettu |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; korvaavaa ei ole vahvistettu |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; korvaavaa ei ole vahvistettu |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; korvaavaa ei ole vahvistettu |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; korvaavaa ei ole vahvistettu |

<!-- /audit:links -->

Raakamuotoisia HTML-linkkejä, otsikkoankkureita, dynaamisesti luotuja URL-osoitteita ja osoitteita
koodiesimerkkien sisältä ei tarkistettu kattavasti. Rajattuun aineistoon on koottu
kaikki URL-osoitteiden/lähdekartoitukset. Korvaavaa URL-osoitetta ei arvattu vain tarkistuksen hiljentämiseksi
.

Juurihakemiston README ja opas linkittävät nyt tähän auditointiin ja erottelevat vanhat
esimerkit nykyisestä SDK-saatavuudesta. Muutosloki kirjaa nämä korjaukset.
Kahden laskinohjelman README-tiedostot dokumentoivat niiden tosiasiallisen vanhan protokollan, testauksen ja
stderr-vaatimukset. Muita katkelmia ja koko opetussuunnitelmataulukkoa ei ole
verrattu kattavasti kaikkiin muuttuneisiin riippuvuuksiin.

PR #1279 nostaa ensimmäisen palvelimen, asiakkaan ja LLM-asiakkaan TypeScript-README-tiedostojen
vähimmäisvaatimukset Node.js 20:een, jotta ne vastaavat lukittua Hono-sovitinta eivätkä lupaa
Node.js 18 -yhteensopivuutta. Kaikki näiden projektien lukitut Node-versiovälit
hyväksyvät version 20.0.0; tämä on metatietojen tarkistus, ei suoritus Node.js 20:llä.

## Korjausten tärkeysjärjestys

| Prioriteetti | Toimenpide | Vastuussa oleva moduuli/rooli | Työmäärä |
|---|---|---|---|
| Kriittinen | Tarkista ja yhdistä kolme rajattua PR:ää ja hae sitten hälytykset uudelleen; älä oleta niiden sulkeutuvan automaattisesti | Moduulien 02, 03 ja 10 ylläpitäjät | M |
| Kriittinen | Selvitä jäljellä olevat haavoittuvuusryhmät ja tarkista kaikki vaikutuksen alaiset polut; esteet on lueteltu rajoitetussa rekisterissä | Moduulien 03, 04 ja 10 sekä Rust-esimerkin ylläpitäjät | L |
| Korkea | Selvitä salaisuusehdokkaat ja salaisuuksien skannauksen saavuttamattomat hälytykset yksityisesti; kierrätä tunnistetiedot vain, jos kyseessä on todellinen tunnistetieto | Tietovaraston tietoturvavastaava, tunnistetietojen omistajat | M |
| Korkea | Tee perustason lähdekoodin tietoturvatarkastus, ekosysteemien omat skannaukset, HTTP-tarkistukset, pilvi-/ja tietokantatarkistukset sekä README-tiedostoihin perustuvat puhtaat asennukset | Kaikkien esimerkkien omistajat | L |
| Korkea | Siirrä vanhat SDK-esimerkit käyttämään uusia SDK:ita ja lisää protokollatason regressiotestit; säilytä selkeät vanhan version merkinnät, kunnes ne on vahvistettu | Moduulit 03, 04, 09 ja 10 | L |
| Keskitaso | Korvaa epäonnistuvat paikkamerkkitestit ja lisää puuttuvat savutestit; kokoa kunkin esimerkin suorittamista koskeva näyttö | Moduuli 03 ja jäljellä olevat harjoitustyöt | L |
| Keskitaso | Vertaa kolme vanhentunutta hälytystä oletushaaran riippuvuusgraafeihin ennen kuin harkitset niiden perusteltua kuittaamista | Tietovaraston tietoturvan ylläpitäjä | S |
| Keskitaso | Vahvista tietoturva-asetukset ja lisää versioiden päivitysten kattavuus ylläpitäjien valvonnassa | Tietovaraston ylläpitäjät | M |
| Matala | Korjaa vahvistetut paikalliset linkit ja tarkista korvaavat osoitteet ulkoisille 404-ehdokkaille | Moduulit 02–12 ja juurihakemiston navigointi | M |
| Matala | Luo käännökset uudelleen, kun hyväksytyt englanninkieliset lähdemuutokset on yhdistetty | Käännösautomaation omistajat | S |

## Ihmisten tekemät päätökset

- Nimeä vastuuhenkilöt ratkaisemattomille hälytysryhmille ja keskeneräiselle esimerkkien
  suoritukselle; tässä raportissa roolit eivät tarkoita nimettyjä henkilöitä.
- Päätä, säilytetäänkö vanhat oppitunnit vai rahoitetaanko täysin validoidut SDK-siirrot.
- Palauta pääsy saatavilla olemattomiin korjattuihin artefakteihin tai valitse tuetut
  korvaavat vaihtoehdot yhteensopivuustarkistuksen jälkeen. Älä ohita varmenteiden tarkistuksia.
- Päätä hälytysten kuittaamisesta vasta tarkasteltuasi rajoitettua soveltuvuutta koskevaa
  näyttöä; tässä ei kuitattu hälytyksiä.
- Jos jokin salaisuusehdokkaista on aito, kierrätä se ja päätä, onko historia kirjoitettava
  uudelleen. Tunnistetietoja ei kierrätetty eikä historiaan tehty tuhoavia muutoksia.
- Pyydä ylläpitäjää vahvistamaan saavuttamattomien skanneriasetusten tila ja päättämään, onko
  yksityisten raporttien poistaminen käytöstä tarkoituksellista MSRC-käytännön mukaisesti.
- Järjestä hyväksytyt pilvi-/ja tietokantojen testiympäristöt sekä tunnistetiedot
  turvallisia kanavia pitkin jäljellä olevia reaaliaikaisia validointeja varten.

## Näyttö ja johtopäätös

Auditointi-istunto sisältää aikaleimatut hälytysviennit ennen muutoksia ja niiden jälkeen,/API-virheet,
viralliset julkaisutiedot, inventaario- ja pin-JSON-tiedostot, npm-komentojen lokit,
`pip-audit` tulosteet, tarkkojen stdio-pyyntöjen tarkistustulokset, linkkitulokset sekä
muokatun Gitleaks-raportin. Rajoitetussa oheisraportissa viitataan näihin artefakteihin
tallentamatta tunnistetietoja tai raakamuotoisia todennettuja tietoturvatietueita.

**Ajantasainen uusimman MCP-määrityksen kanssa: osittain. Kaikki esimerkit toimivat:
ei ole varmistettu. Turvallisuutta ei ole varmistettu.** Perustaso on ajantasainen, ja
tietyt opetus- ja laskinohjelmien puutteet on korjattu, mutta kahdeksan havaittua
palvelinta käyttää edelleen vanhaa protokollaa, ja suorittamiseen liittyvän tietoturvan/kattavuus on huomattavilta osin
varmistamatta. Viimeisimmässä reaaliaikaisessa kyselyssä on yhä **185 avointa Dependabot-hälytystä:
21 kriittistä, 45 vakavaa, 97 keskitasoista ja 22 vähäistä**. Kolme PR:ää siirtää nyt paikallisesti 149 alkuperäistä
hälytystapausta ilmoitettujen versiovälien ulkopuolelle; kolme muuta reaaliaikaista hälytystä
oli jo poistunut auditoidusta main-haarasta, ja 33 tapausta on yhä vaikutuksen alaisia tai korjaamatta
paikallisesti. Salaisuuksien skannauksen lukumäärät ovat tuntemattomia, eivät nollia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->