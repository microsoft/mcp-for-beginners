# Tuotantopuutteita koskeva katsaus: toteutusraportti

Tässä oppitunnissa käsitellään [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raportin päivämäärä:** 2026-12-05.
**Katsauksen nimi:** ”MCP aloittelijoille: missä nykyinen kurssi jää tuotantokäytön vaatimuksista”,
tarkastettu `063e064` vakaata versiota 2026-07-28 vasten.
**Haaran pohja:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Laajuus:** englanninkieliset lähteet moduuleissa 00–12, juuritason dokumentit ja CI. Yhtäkään tiedostoa hakemistoissa
`translations/` tai `translated_images/` ei muokattu.

> [!NOTE]
> Tämä raportti korvaa avoimia puutteita koskevat lausumat dokumentissa
> [siirtymäinventaario 2026-07-28](mcp-2026-07-28-migration.md) siltä osin kuin nämä kaksi
> ovat ristiriidassa. Inventaario säilytetään muuttamattomana päivättyinä auditointitietoina.

## Tulosten lukeminen

**Puuttuva asiakas/palvelinportti on nyt toteutettu.** Suunnitelman täsmäytys
joulukuun 5. päivänä osoitti, että alkuperäinen portti testasi vain palvelimia. Jatkotoimena
lisättiin kaikki 32 vaadittua upstream-asiakasskenaariota ja negatiivinen asiakas;
todisteet säilytettiin. Matriisin 36 riviä ovat OK opetusympäristön/kriteerien
mukaisesti, mutta tämä ei ole sertifiointi tuotantovalmiudesta. Viisi kanonista
palvelinvirhettä korjattiin; **29 on edelleen nimenomaisesti merkitty tilaan
ei toteutettu oppitunnin laajuudessa**.

- **Testattu** tarkoittaa, että versionhallintaan lisätty testi harjoittaa toimintaa ja läpäisi testin
  alla kuvatussa ympäristössä.
- **Opetettu** tarkoittaa, että oppitunnilla selitetään sääntö, mutta kurssiesimerkissä ei ole
  suoritettavaa toteutusta sille. Syy ilmoitetaan.
- **VARMENTAMATON** tarkoittaa tarkistusta, jota ei suoritettu, sekä ilmoitettua syytä.
- Puutematriisin OK-tila tarkoittaa, että katsauksessa suositeltu toimenpide
  tehtiin ja sen fixture tai testi läpäistiin. Se ei sertifioi kurssin jokaista
  toteutusta.

## Ympäristö

| Työkalu | Käytetty versio | Tietovaraston tavoiteversio |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ei ollut saatavilla koontikoneessa; tarkka korjausversio VARMENTAMATON) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream-yhteensopivuus | `@modelcontextprotocol/conformance@0.2.0-alpha.12` versiossa `c37eec8` | Katso [yhteensopivuusversio](#open-decisions-and-defaults) |

Kaikki paikalliset ajot suoritettiin Windows 11:ssä. Pakettien palautuksissa käytettiin sisäistä peiliä, joten
julkisten npm- tai PyPI-pakettien palautusta EI OLE VARMENNETTU.

Edellä kuvattu paikallinen ympäristö eroaa
[havaituista GitHub Actions -ajoista](#observed-github-actions).
[Päivätyissä etähavainnoissa](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
käytettiin samaa Python-asiakasta ilman tunnistetietoja tai työkalukutsuja.

## Luvun 10 toisto

| Komento | Tulos |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 testiä OK, mukaan lukien localhostin/127.0.0.1 Origin -otsakkeen hyväksyntä ja ulkoisen Origin-otsakkeen hylkäys |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 testiä OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 läpäistyä |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 läpäistyä |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 läpäistyä |

Kaikki viisi komentoa suoritettiin uudelleen joulukuun 5. päivänä etähavaintomuutosten jälkeen.
Loopback-Origin-muutoksen jälkeen protokollatestit 3.17:lle ja molemmat upstream-
palvelinajot suoritettiin uudelleen: oppitunnin palvelimella on 29 tunnettua, 0 odottamatonta ja 0 vanhentunutta
lähtötasotarkistusta, ja referenssifixture läpäisee kaikki 37 vaadittua skenaariota
ilman lähtötasoa. Laajennettu siirtymätestijoukko läpäisi erikseen **25 testiä,
21 alitestiä**; ja sen viisi havaintotestiä käyttävät vain loopbackia tai jäädytettyjä kehyksiä.

3.18:n HTTP-valmiuskoetin ei enää aikakatkaise ensimmäisellä kylmällä ajolla. Korjaus
on tiedostossa [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
yhtäkään väitettä ei heikennetty.

### Esimerkkien CI- ja kielitestijoukot

Esimerkkien suorittaja on [`samples_ci.py`](../../../.github/scripts/samples_ci.py), ja sen ohjaa
tiedosto [`samples.json`](../../../.github/samples.json). Sen omat yksikkötestit läpäisevät (55 OK,
mukaan lukien offline-siirtymätestijoukon valinta etäkaappauksen muuttuessa).
Nämä ovat testijoukkokohtaisia tuloksia, eivät koko kurssin läpäisyprosentti.

| Ekosysteemi | Tulos | Ei suoritettu, syy |
| --- | --- | --- |
| npm (TypeScript) | Läpäisty | Ei mitään |
| pip (Python) | Läpäisty | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` VARMENTAMATON (vaatii AI Toolkit -isännän). Moduulin 05 testijoukon komento läpäisee (33 läpäistyä), mutta sen CI-asennusta EI OLE VARMENNETTU, koska peili on jäljessä `openai==3.61.0`, upstreamin Dependabot-versiolukitus |
| NuGet (.NET) | Läpäisty | Ei mitään |
| Maven (Java) | Läpäisty | Ei mitään |
| Cargo (Rust) | Läpäisty | `03-llm-client` ja `06-http-streaming` HTTP-palvelin tarvitsee C-kääntäjän kohdetta varten `ring`/`aws-lc-sys`; ei varmennettu tällä koneella |
| Upstream-yhteensopivuus | Paikalliset jatkoajot: kaikki 32 vaadittua asiakasskenaariota läpäisevät (402 tarkistusta); 37 vaadittua fixture-palvelinskenaariota läpäisevät; molemmat negatiiviset kontrollit epäonnistuvat täsmälleen odotetusti; kanonisessa palvelimessa on 29 tunnettua, 0 odottamatonta ja 0 vanhentunutta virhettä | Aiemmat GitHub Actions -ajot versiossa `def2bac38` kattoivat vain palvelimet ja 34 kanonista virhettä; ne eivät vahvista jatkotoimia |

Pelkkä `pytest` komento `05-AdvancedTopics` keräsi aiemmin laboratorion kansiot
rekursiivisesti, jolloin `client.py` ja `server.py` nimet törmäävät.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) rajaa keruun nyt
moduulin testijoukkoon CI-komennon mukaisesti. Laboratorioilla on omat
`unittest` komentonsa.

### Havaitut GitHub Actions -ajot

Yhteensopivuusajo [suoritettiin](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
onnistuneesti **2026-12-05 klo 01.58.02 UTC** versiolle
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Sen lokit osoittavat seuraavaa:

- Kanoninen palvelin: 34 lähtötasoon kirjattua tunnettua virhettä, 0 odottamatonta, 0 vanhentunutta.
- Fixture-palvelin: ei epäonnistuneita vaadittuja tarkistuksia.
- Negatiivinen fixture: poistumiskoodi 1 täsmälleen kolmesta odotetusta versiota koskevasta tarkistuksesta.

Esimerkkien CI-ajo [samalle versiolle](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
suoritettiin onnistuneesti **2026-12-05 klo 02.08.12 UTC**:
kaikki **58 työvaihetta** onnistuivat (valinta sekä 57 esimerkkityövaihetta). Tähän sisältyvät
TypeScriptin todennustestit, wire-ajurit, Pythonin/.NET-sopimukset ja Javan/Rust-testijoukot.
Työnkulku suoritettiin ympäristössä `ubuntu-24.04`; viisi oppitunnin 3.20 kielityötä, mukaan lukien
uudet offline-etähavaintotestit, läpäisivät. Nämä ovat työnkulun työvaiheiden
tuloksia, eivät koko kurssin testitapausten läpäisyprosentti.

Nämä ajot korvaavat aiemmat todisteet, jotka on esitetty `da9ffd081`, mukaan lukien raportin
aiemman huomautuksen Linux-varmennuksen odottamisesta. Ne koskevat vain ilmoitettua versiota;
jonossa oleva työ tai aiemman version läpäisy ei varmista uudempaa toimitusta.

### Yhteensopivuuden jatkotoimet, joulukuun 5. päivä

Uudessa [asiakasportissa](../.github/conformance/README.md#sdk-client-and-negative-client)
ei ole virheiden lähtötasoa. Kaikki 32 vaadittua skenaariota läpäisevät, mukaan lukien
myöntäjän negatiiviset tapaukset, käyttöoikeusalueen korotus, metadata, otsakkeiden peilaus ja MRTR.
Seitsemän muuta, tiedoksi tarkoitettua skenaariota ei ole nimenomaisesti tuettu tässä
ajurissa, ja niiden upstream-virheet säilytetään erillään.

Puuttuvan metadatan asiakas epäonnistuu vain tilanteessa
`request-metadata:sep-2575-client-populates-meta`. Seitsemän suorittajatestiä kattaa
puuttuvat tulokset, odottamattomat onnistumiset ja väärät virheet. Kaksi oikean yhdyskäytävän testiä
kattaa korjatun tilausvirran ja identiteettimetadatan. Kaikkien viiden §10:n
komennon kirjatut läpäisymäärät säilyvät muutosten jälkeen.

Kanoninen lähtötaso pieneni 34:stä 29:ään, kun puskuroitujen kuunteluvastausten ongelmat korjattiin,
replikaan lisättiin versiometadata ja loopback-käyttöön rajatut Origin-otsakkeet sallittiin
3.17:n HTTP-kieliversioissa.
Jokainen jäljelle jäävä kohta on merkitty `not implemented in lesson scope`;
kahden työkalun koriesimerkki ei tarjoa näitä upstream-fixturen ominaisuuksia.
Erikseen koko referenssifixture läpäisee kaikki 37 vaadittua palvelinskenaariota
ilman lähtötasoa. Fixturen tulos ei sertifioi oppitunnin esimerkkiä.

Lukitun `json-schema-ref-no-deref` asiakasmockin käyttö edellyttää nimenomaisesti
valittua vanhempaa elinkaarta. Sen läpäisy osoittaa turvallisen `$ref` käsittelyn, ei heinäkuun wire-tukea
. Ajuri kirjaa tämän poikkeuksen muiden wire-tietojen rinnalle.

## Päivitetty puutematriisi

Kullakin rivillä säilytetään katsauksen sanamuoto kyseiselle alueelle. Katsauksen rivinumerot viittaavat
auditoituun toimitukseen.

| Määrityksen alue | Aiemmin | Nyt | Todisteet | Jäljellä oleva puute tai este |
| --- | --- | --- | --- | --- |
| Moderni pyyntökuori ja versiovirheet | OK | OK | Kommentoitu pyyntökuori kohteessa [ensimmäinen palvelin](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) tarkistuksineen `-32022` ja `supported`/`requested` | Ei mitään |
| Pitääkö asiakkaan ensin tehdä löytö? | VIRHEELLINEN | OK | [Tarkastaja](../03-GettingStarted/13-mcp-inspector/README.md) sanoo nyt ”tämä asiakas tekee löydön ensin” ja näyttää kaksi kelvollista ensimmäistä pyyntöä; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) lähettää `tools/list` ensimmäisenä modernina pyyntönä viidessä kielessä | Ei mitään |
| Identiteettikentät ja todennus | RISTIRIITAINEN | OK | [Tietoturva](../02-Security/README.md) ja [Ydinkäsitteet](../01-CoreConcepts/README.md) ovat yhtä mieltä: identiteetti on SHOULD-vaatimus ja esimerkin käytäntö. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Ei mitään |
| Stdio-yhteensopivuus ja varamenettely | PINTAPUOLINEN | OK | Jäädytetyt vertaispalvelimet kohteessa [oppitunti 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 testiä, mukaan lukien etähavaintojen suojaukset) sekä TypeScript-, C-,#Rust- ja Java-portit. Käyttöoikeusvirheet pidetään erillään varamenettelystä | Etähavainnot eivät vahvista isännöityä heinäkuun tukea |
| Ei istuntoja; palvelimen myöntämät kahvat | OK | OK | ”Vaatimuslippu”-sanamuoto kohteessa [3.17](../03-GettingStarted/17-stateless-core/README.md); kutsujan A kahva evätään kutsujalta B kohteessa [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Ei mitään |
| Vaaditut HTTP-otsakkeet ja vanhentunut GET | OK | OK | Negatiiviset otsaketapaukset käytetty uudelleen kohteessa [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), mukaan lukien `test_tools_list_without_mcp_name_passes` | Ei mitään |
| Mukautettujen parametrien peilaus ja yhdyskäytävän käytäntö | PINTAPUOLINEN | OK | [Yhdyskäytävälaboratorio](../05-AdvancedTopics/mcp-gateway-policy/README.md): kommentoitu, ei-salainen `region`, kelvolliset/ja virheelliset annotaatiot, rungon ristiriita; Python (44 testiä) ja [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Valinnaista APIM-käytäntöä ei sovelleta käytössä olevaan yhdyskäytävään (VARMENTAMATON; maksullisia resursseja ei ole) |
| Pudonnut SSE-vastaus, uudelleenyritykset | PINTAPUOLINEN | OK | Yhdyskäytävän pudonneen vastauksen testit (uusi pyyntötunnus ei toista kirjoitusta); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [reaaliaikaiset jäljet](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Reaaliaikaisissa jäljissä käytetään muistissa olevia siirtoyhteyksiä |
| Tilaukset ja pyyntöilmoitukset | PINTAPUOLINEN | OK | [Oppitunti 3.19](../03-GettingStarted/19-subscriptions/README.md): kuittaus, suodatin, tilaustunnus, keskeytys ja uudelleenkuuntelu, `test_graceful_close_then_relisten_and_refetch`; [wire-tallennin](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | vain Python |
| Välimuistikentät ja työkalujen vakaa järjestys | OK | OK | 3.17:n tarkistukset; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Ei mitään |
| Yksityinen välimuisti, sivutus, kehotteiden välimuistitalous | PINTAPUOLINEN | OK | [Välimuistilaboratorio](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: kylmä/lämmin/vanhentuneiden osumien määrät, erilliset kohdistimet, kutsujan vaihto, yksi `listChanged` mitätöinti; MRTR:ää ei koskaan välimuistita; kehotteen etuliitteen vakaus mitataan erikseen); [TypeScript-portti](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Kehotteen etuliitteen vakautta mitataan tavuina, ei palveluntarjoajan välimuistiosumina |
| Resurssi- ja varatut virheet | OK | OK | Virheiden pikaopas [28.7.2026 oppaassa](../01-CoreConcepts/mcp-2026-07-28.md) kattaa `-32021`, vanhan palvelimen `-32002` ja varatun alueen | Ei mitään |
| Poistetut menetelmät ja vanhentunut lokitus | OK | OK | Lokitason huomautus viitekortissa; `ping` ja `logging/setLevel` palauttaa `404` kanssa `-32601` kohdassa [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Ei mitään |
| Jäljityksen välitys MCP-hypyllä | PINTAPUOLINEN | OK | W3C `traceparent`/`tracestate`/`baggage` väitteet yhdyskäytävän testeissä; korreloidut jäljet kahden prosessin välillä [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Vientitaustajärjestelmää ei ajeta |
| MRTR ja `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) hylkää tuntemattoman arvon ja rajaa merkityksen ”puuttuva tarkoittaa täydellistä” aiempiin vertaisiin | Ei mitään |
| URL-tilan pyytäminen | PINTAPUOLINEN | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): täsmällinen kohde, suostumus, ei ennakkohakua, ei salaisuuksia kehyksissä, tuloksen uudelleenyritys, ei `elicitation/complete`; Java-vastaavuus [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Selainta ei käynnistetä; kohde on loopback-testikohde |
| Roots/Sampling yhteensopivuuskäsitteinä | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) säilyttää URL-osoitteensa ja uudelleenohjauksensa; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) aloittaa eksplisiittisillä argumenteilla; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) on ”Kutsu mallia suoraan” | Ei mitään |
| Yleinen laajennusten neuvottelu | PINTAPUOLINEN | OK | Sama pyyntö laajennuksen kanssa ja ilman sitä kohdassa [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) ja [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA:n tuen puuttumisen vararatkaisu | Ei mitään |
| Laajennusten julkaisukäytäntö | VANHENTUNUT | OK | Experimental, Beta ja Stable sekä paketin, johdon ja isäntäsovelluksen tuki kohdassa [28.7.2026 oppaassa](../01-CoreConcepts/mcp-2026-07-28.md) | Ei mitään |
| Async Tasks | PINTAPUOLINEN | OK | [Tasks-laboratorio](../05-AdvancedTopics/mcp-tasks/README.md): valinnainen käyttöönotto, välitön suoritus vai tehtävä, uudelleenkäynnistys, kysely viiveen satunnaistuksella, `tasks/update`, lopputulos, peruutusaikomus, väärä kutsuja; Python (21 testiä) ja C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks-määritys lukittu versioon `ext-tasks@cc9aaac`; TypeScript- tai Rust-Tasks-laboratoriota ei ole |
| MCP Apps | OK | OK | Vertailu käyttöliittymättömään isäntään kohdassa [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Ei mitään |
| Yrityskäyttöön hallittu todennus ja M2M-laajennus | PUUTTUU | OK | [Yrityskäyttöön valinnainen osio](../05-AdvancedTopics/mcp-enterprise-auth/README.md): seitsemän HTTP-transkriptiota, Python (33 testiä) ja TypeScript (13); kolme erillistä kohdeyleisöä, väärän kohdeyleisön hylkäys ja tuen puuttumisen vararatkaisu | Vain paikalliset myöntäjät: oikeat Entra ja Okta, SAML-väitteet ja testikohteen `server/discover` EI VARMENNETTU |
| Skills, Server Cards, Events | PUUTTUU | OK | [Vertailusivu](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) vaiheen ja päivämäärän kera; yksi rajattu valinnainen osio kohdassa [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 testiä); kortti- ja taitotarkistukset kohdassa [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Taitoja testataan vain isäntäpuolella |
| OAuth, resurssin metatiedot, CIMD/DCR | OK | OK | Rekisteröintijärjestys ilmaistu kohdassa [Tietoturva](../02-Security/README.md); DCR:n varatestitapaus säilytetään | Ei mitään |
| RFC 9207:n sekoittumistarkistukset | OK | OK | Oppitunti linkittää `flow.test.ts` tapaukseen ja nimeää kolme myöntäjää | Ei mitään |
| Laajuudet ja korotettu todennus | PINTAPUOLINEN | OK | Laajuuksien yhdistelmä, rajatut uudelleenyritykset, kieltäytyminen säilyttää nykyisen käyttöoikeuden: yhdyskäytävän korotetun todennuksen testit | Ei PKCE-selainvirtaa (EI VARMENNETTU) |
| Päivitystunnukset ja polkupohjainen myöntäjän etsiminen | PINTAPUOLINEN | OK | Polkupohjaisen myöntäjän etsimisjärjestys ja hylätty päivitystunnus yritystesteissä; kumpikaan ei laajenna käyttöoikeuksia | Ei mitään |
| Tunnuksen välitys, sijaiskäyttöoikeudet, SSRF, kahvan varastaminen | OK | OK | ”Tilakahvan kaappaus” nykyaikaisille päätepisteille kohdassa [Tietoturva](../02-Security/README.md) | Ei mitään |
| Työkalumyrkytys, syötetty työkalutuloste, toimitusketju | PINTAPUOLINEN | OK | Offline-portti kohdassa [löydä vastaan luota](../06-CommunityContributions/discover-vs-trust/README.md): muutettu kuvaus edellyttää uutta hyväksyntää, tuloste pysyy datana; työkalusuunnittelun tarkistukset | Ei mitään |
| Rekisteri/löytäminen/julkaiseminen | PINTAPUOLINEN | OK | Paikallinen `server.json` validoitu kiinnitettyä skeemaa vasten; paketin identiteetti ja nimiavaruus täsmäytetty; ei julkista lähettämistä | Ei mitään |
| Inspector, sopimukset ja regressio | PINTAPUOLINEN | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) sisältää nyt 32 pakollista SDK-asiakasskenaariota ja 37 pakollista testipalvelinskenaariota, säilytetyt johtotason tallenteet ja molempien roolien tarkat virhetilanteet kattavat negatiiviset kontrollit; [seurantatulokset](#conformance-follow-up-december-5) | Kanonisessa palvelimessa on edelleen 29 tarkistusta, jotka on merkitty `not implemented in lesson scope`; testikohteen puhdas tulos ei sertifioi sitä. Yksi ylävirran asiakasmock on nimenomaisesti vanha; tämä ajuri ei tue seitsemää informatiivista skenaariota. Inspector 2.17.0 on edelleen TODENTAMATON |
| Skaalaus, palvelimeton arkkitehtuuri ja kustannukset/viive | PINTAPUOLINEN | OK | [Kahden replikan laboratorio](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): erilliset prosessit, jaettu tallennustila, uudelleenkäynnistetty replika, viive ja korreloidut jäljet (7 testiä) | ACA-käyttöönotto on valinnainen osio, jota ei ajeta (TODENTAMATON; maksullinen) |
| Työkalujen suunnittelu ja rakenteiset tulokset | PINTAPUOLINEN | OK | [Työkalujen suunnittelu](../08-BestPractices/tool-design/README.md) (37 testiä): taulukko- ja skalaaritulosteet, skeemavirhe, rajattu koostaminen, vain paikallinen `$ref` | Mallin työkalunvalinta käyttää determinististä tynkää, ei käytössä olevaa mallia |
| Tyhjä sivutuskohdistin | OK | OK | Tyhjät ja pois jätetyt kohdistimet testattu erikseen kohdassa [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Ei mitään |
| Siirtyminen kielten välillä | RISTIRIITAINEN | OK | Yksi [jaettu johtotason transkriptio](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [korttia](../../../03-GettingStarted/20-migrate-legacy-peer/cards) kieltä kohti; [ominaisuusmatriisi](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) sekä [päivätyt Learn-tallenteet](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ja odotettu tuen puuttumista osoittava moderni koetin | Go ja Ruby ovat vain viitemuistiinpanoja; Foundryn isännöidyt revisiot ovat edelleen TODENTAMATTA |
| Avustajien ohjeistus ja näytön ajantasaisuus | VANHENTUNUT | OK | [AGENTS.md](../AGENTS.md) käyttää osia 00–12, C:n# 2.4.1-riviä ja eksplisiittistä korvaussääntöä | Ei mitään |

## Normatiivisen tarkistuslistan kattavuus

| Tarkistuslistan kohta | Oppitunti | Testi | Tulos |
| --- | --- | --- | --- |
| M1 Ei istuntoja; kahvat eivät ole valtuutuksia | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Tietoturva](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (kutsuja B:ltä evättiin kutsuja A:n kahvan käyttö); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testattu |
| M2 Ei alustusta; pyyntökohtainen `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ensimmäinen palvelin](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testattu |
| M3 `server/discover`; stdio-koettimen säännöt | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ja portit | Testattu |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testattu (Python) |
| M5 Ei `ping`/`logging/setLevel`; pyyntökohtainen `logLevel` | [28.7.2026 opas](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testattu |
| M6 Tehtävät valinnaisia; hae/päivitys/peruuta | [Tasks-laboratorio](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testattu |
| M7 MRTR `input_required`, uusi tunnus, läpinäkymätön sidottu tila | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testattu |
| M8 `resultType`; tuntematon hylätään; puuttuva sallitaan vain vanhemmille vertaisille | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testattu |
| M9 Ei SSE:n jatkamista; uusi tunnus; sovellustason toiston turvallisuus | [Yhdyskäytävälaboratorio](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sivupalvelimet](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testattu |
| m1 Laajennusten neuvottelu | [Tasks-laboratorio](../05-AdvancedTopics/mcp-tasks/README.md), [Beta-valinnainen osio](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testattu |
| m2 W3C-jäljitysavaimet kohdassa `_meta` | [Yhdyskäytävälaboratorio](../05-AdvancedTopics/mcp-gateway-policy/README.md), [kaksi replikaa](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testattu |
| m3 Deterministinen `tools/list` järjestys | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testattu |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ei tunnistetietoja | [Yhdyskäytävälaboratorio](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testattu |
| m5 `ttlMs`/`cacheScope`; yksityiset välimuistit; TTL ei ole kyselyväli | [Välimuistilaboratorio](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testattu |
| m6 Puuttuva resurssi `-32602`; hyväksy vanha `-32002` | [28.7.2026 opas](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testattu; hyväksyminen `-32002` opetetaan (vanhan resurssipalvelimen testikohdetta ei ole) |
| m7 RFC 9207 `iss` | [Tietoturva](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; yritystestit | Testattu |
| m8 DCR `application_type` | [Tietoturva](../02-Security/README.md), [yritystranskriptio 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR-testi; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testattu |
| m9 Myöntäjäkohtaiset tunnistetiedot | [Tietoturva](../02-Security/README.md) | `flow.test.ts`; yrityskäyttöön tarkoitetut Python- ja TypeScript-testit | Testattu |
| m10 JSON Schema 2020-12; mikä tahansa JSON-arvo; ei verkkoyhteyttä `$ref`; rajattu koostaminen | [Työkalujen suunnittelu](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20-tulosteskeematestit | Testattu |
| m11 Ei `elicitation/complete`; URL-tila arkaluonteiselle syötteelle | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testattu |
| m12 Virheiden kohdentaminen | [Opas 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Testattu; ”älä koskaan lähetä `-32002` tai `-32042`” opetetaan |
| D1 Roots, Sampling, protokollan kirjaaminen | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Korvaavat toteutukset testattu: nimenomainen käsittelykiellon ilmoitus kohdassa `test_advanced.py`; pyyntökohtainen `logLevel` kohdassa [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Korvaavat toteutukset testattu; päivämäärä 2027-07-28 opetetaan kelpoisuuspäivänä, ei lupauksena poistosta |
| D2 Vanha HTTP+SSE | [Opas 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Vanha paljas `404` kohdassa `05-AdvancedTopics/tests/conftest.py` | Testattu |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Ei mitään | Opetetaan: mikään nykyinen esimerkki ei lähetä Samplingia |
| D4 DCR, vain yhteensopivuuden vuoksi | [Tietoturva](../02-Security/README.md) | DCR-varatesti säilytetty | Testattu |
| PR 2710:n numeeriset rajat | [Opas 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ei mitään | Opetetaan: skeemageneraattorin korjaus, jolla ei ole ajonaikaista vaikutusta |
| SEP-2596:n elinkaari, SEP-1850:n prosessi | [Opas 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ei mitään | Opetetaan prosessina, ei RPC-kutsuina |
| SEP-2207:n päivitystunnukset | [Yritysasiakkaille valinnainen](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Päivitystunnuksen hylkäystesti | Testattu |
| SEP-2350:n laajuuksien kertyminen | [Yhdyskäytävän laboratoriotyö](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Korotustestit | Testattu |
| SEP-2351:n AS-metatietojen järjestys | [Yritysasiakkaille valinnainen](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Polun sisältävän myöntäjän testi | Testattu |
| PR 2463: luettelo = valtuutettu joukko, voi olla tyhjä | [Opas 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [välimuistin laboratoriotyö](../04-PracticalImplementation/caching/README.md) | Kutsujan vaihto kohdassa `test_caching.py` | Opetetaan; kutsujakohtaisia luetteloita harjoitellaan, tyhjää valtuutettua luetteloa ei |
| Sivutus: tyhjä kohdistin, yksi laajuus, satunnainen/viive | [Sivutus](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testattu |
| Peruutus ja HTTP-kehystys | [Protokollaominaisuudet](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` tyhjä) | Testattu |
| SSE-ylläpitoviestit, `X-Accel-Buffering: no` | [Protokollaominaisuudet](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testattu |
| stdio-elinkaari, sammutus, pyyntötunnisteiden yksikäsitteisyys | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [reaaliaikainen](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin-sulkemistestit; pyyntötunnistetesti kohdassa [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testattu |
| Ei salaisuuksia lomakkeissa; Roots ei valvo; täydennyksiä enintään 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Kehyksen sisäisten salaisuuksien testit kohdassa `test_url_mode.py` | Lomakkeet testattu; 100:n yläraja opetetaan (mikään kurssin esimerkki ei toteuta täydennystä) |
| SEP-2484 on SEP-portti | [Vaatimustenmukaisuuden README](../.github/conformance/README.md) | Ei mitään | Opetetaan |
| Laajennus: Apps (Vakaa) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Olemassa oleva Apps-isäntäprojekti | Opetetaan vertaamalla isäntää ilman käyttöliittymää |
| Laajennus: EMA, Client Credentials (Vakaa) | [Yritysasiakkaille valinnainen](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testattu (paikalliset myöntäjät) |
| Laajennus: Tasks (Beeta) | [Tasks-laboratoriotyö](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` on tehtävätunnus; peruutus ei ole suoritus | Testattu |
| Laajennus: Skills, Server Cards, Events (Beeta) | [Vertailusivu](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testattu (valinnainen) |
| Laajennus: kokeellinen | [Vertailusivu](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Ei mitään | Opetetaan: versiot lukitaan, vain valinnaiset osiot |

## Muutosten yhteenveto

| Lyhyt osio | Kohde | Mitä muuttui | Tiedostot | Testit | Tulos |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Puute 1: yksityinen välimuisti | Kahden pääkäyttäjän välimuistiasiakas; yksi `listChanged` mitätöinti; MRTR:ää ei koskaan tallenneta välimuistiin | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Läpäisty |
| §1, §6.2 | Puute 2: kuuntelu ja palautuminen | Oppitunti 3.19, jossa on kaksi tallennettua virtaa, uudelleenkuuntelu ja operaatioavain | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Läpäisty |
| §1, §6.3 | Puute 3: pysyvät Tasks-tehtävät | Tasks-laboratoriotyö Pythonilla ja C:llä# (Tasks-paketti 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Läpäisty |
| §1, §6.5 | Puute 4: yhdyskäytävä | `x-mcp-header` peilaus, todennettu käytäntö, käyttöoikeuden korotus ja W3C-jäljitys | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Läpäisty |
| §1, §6.7 | Puute 5: siirtymäportti | Oppitunti 3.20, jossa on jäädytetyt vertaiset viidellä kielellä | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Läpäisty |
| §2 | SDK-siirtymäkortit | TypeScript-, Python- ja C-kortit#, Rust- ja Java-kortit; Go/Ruby-viitemuistio; taso- ja työkaluhuomiot | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Oppitunnin 3.20 testikokoelmat | Läpäisty |
| §2, §4 | C# 2.4.1 | Lukitukset vaihdettiin versiosta 2.4.0 regressioajojen jälkeen; Tasks-paketti lisättiin | `.csproj` tiedostot moduuleissa 03–05 | NuGet-testikokoelmat | Läpäisty |
| §3 | Puutematriisin rivit | Kaikki 36 riviä ovat nyt kunnossa, jäljelle jääneet huomiot mukaan lukien | Katso [puutematriisi](#updated-gap-matrix) | Luetellun mukaisesti | Läpäisty |
| §4 | 3.18-valmiustarkistus | Tarkistus odottaa todellista vastausta; väitteitä ei ole lievennetty | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10:n ajo | Läpäisty |
| §4 | Java- ja Rust-vastaavuus | Vain ydintoiminnot sisältävä Java 3.17/3.18-fixturet ja Java 3.20:n vanhan vertaisen siirto; Rust 3.17 Discover-valinnalla | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven- ja Cargo-testikokoelmat | Läpäisty |
| §4 | Palveluympäristöä koskevat varaukset | Foundry-sivuilla todetaan, ettei isännöidyn päätepisteen versiota ole varmennettu | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Ei mitään (teksti) | Valmis |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Vanhat navigointitunnisteet poistettu, URL-osoitteet säilytetty; elinkaarta koskevat lauseet kirjoitettu uudelleen | Oppituntien README-tiedostot | Ei mitään (teksti) | Valmis |
| §5 | Reaaliaikainen toiminta ja sivuprosessit | ”Kysy myöhemmin uudelleen”, ”kerro, kun se muuttuu” ja ”kerro, miten se etenee” rinnakkain, yksi virhejälki kullekin | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Läpäisty |
| §6.4 | URL-tilan suostumus | Lomake- ja URL-tila, täsmällinen kohde, suostumus, ei ennakkohakua, uudelleenyritys tulosta varten | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Läpäisty |
| §6.6 | Discover ei ole luottamusta | Rekisteri, Server Cards `server/discover` ja `tools/list` vertailtu; paikallinen `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Läpäisty |
| §6.8 | Yritysasiakkaille valinnainen | Käyttäjän delegointi, M2M, EMA ID-JAG, kolme kohdeyleisöä, varamenettely | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Läpäisty |
| §6.9 | Kaksi replikaa | Erilliset prosessit, jaettu tallennus, uudelleenkäynnistetty replika, viive ja jäljet | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Läpäisty; ACA EI VARMENNETTU |
| §3 | Työkalujen suunnittelu | Rakenteiset tulokset ja skeeman turvallisuus | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Läpäisty |
| §3 | Beetalaajennukset | Vaiheittain merkitty vertailu ja yksi valinnainen Events-osio | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Läpäisty |
| §3, §7 | Vaatimustenmukaisuusportti | Kiinnitetyt asiakas- ja palvelintestikokoelmat; negatiiviset kontrollit; suoratoisto/identiteetin/alkuperän korjaus kanonisessa palvelimessa | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [yhdyskäytävä](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 asiakasskenaariota, 37 fixture-palvelinskenaariota, molemmat negatiiviset kontrollit ja yhdyskäytävän regressiotestit | Fixture-testit läpäisty puhtaasti; oppitunnin esimerkissä on edelleen 29 nimenomaisesti rajattua perustason tarkistusta |
| §7 Myöhemmin | Päivätyt etähavainnot | Tallennettiin heinäkuun hylätty Discover-koetin ja itsenäisesti valittu vanha yhteys, joka neuvotteli version 2025-06-18; ei tunnistetietoja tai työkalukutsuja | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Viisi `RemoteObservationTests` 25 testin siirtymätestikokoelmassa; vain paikalliset vertaiset ja säilytetyt kehykset | Läpäisty; etätuen alkamisesta heinäkuussa ei esitetä väitettä |
| §8 | Kattavuus | Jokainen tarkistuslistan kohta yhdistetty | Katso [kattavuus](#coverage-of-the-normative-checklist) | Luetellun mukaisesti | Valmis |
| §0.7 | Avustajaohjeet | 00–12:n laajuus, päivätty SDK-taulukko, korvaamissääntö | [AGENTS.md](../AGENTS.md), [muutosloki](../changelog.md) | Ei mitään (teksti) | Valmis |
| §10 | Kokoelman korjaus | Pelkkä `pytest` moduulissa 05 suorittaa vain moduulin testikokoelman | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 läpäistyä | Läpäisty |

## Tiekartan valmiin määritelmät

| Vaihe | Valmis määritelmällä | Tila |
| --- | --- | --- |
| Nyt | Oppijan polulla ei esitetä yleispätevää kättely- tai ensimmäisen kutsun väitettä | Täytetty: Inspector- ja asiakasoppitunnit kirjoitettu uudelleen; jaettu litteraatti lähettää `tools/list` ensimmäisen |
| Nyt | Välimuistitesti epäonnistuu, jos avaimet sekoittuvat eri pääkäyttäjien välillä | Täytetty: `test_caching.py` osiointi- ja kutsujanvaihtotestit |
| Nyt | CI yksilöi tarkan upstream-version, revisioin ja skenaarion; negatiivinen fixture saa työn epäonnistumaan | Täytetty: `conformance.yml` versio, revisio ja vaatimusjoukko lukitaan; `broken_server.py` epäonnistuu `sep-2575`. [GitHub Actions -todisteet](#observed-github-actions) ilmoitetussa revisiossa |
| Nyt | .NET-korjauspäivitys arvioitu | Täyttyy: 2.4.1 tarkistettu ja kiinnitykset päivitetty |
| Seuraavaksi | Kaksi erillistä virtaa tallennettu | Täyttyy: 3.19:n wire-tallennin |
| Seuraavaksi | Tehtävä säilyy asiakasohjelman uudelleenkäynnistyksen yli; tehtäviä ei käytetä ilman erillistä käyttöönottoa | Täyttyy: `test_tasks.py` |
| Seuraavaksi | Otsakkeen/rungon yhdenmukaisuus ja identiteetti varmistettu | Täyttyy: yhdyskäytävätestit |
| Seuraavaksi | Yksikään testi ei tarvitse tuotantotunnistetietoja | Täyttyy: vain paikalliset myöntäjät, loopback-vertaiset ja jäädytetty data |
| Myöhemmin | Ominaisuusmatriisi, jossa on näyttö tai VAHVISTAMATON-syy jokaiselle solulle | Täyttyy: [ominaisuusmatriisi](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Myöhemmin | Päivätyt etähavainnot | Täyttyy julkisen Learn-päätepisteen osalta: [UTC-aikaleimalliset kehykset ja toistaminen](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) erottavat odotetun, tukemattoman heinäkuun kokeilun vuoden 2025-06-18 luettelosta. Foundry- ja interaktiiviset isännät ovat edelleen VAHVISTAMATTOMIA |
| Myöhemmin | Tarkista Beta-laajennukset ja maaliskuun 2027 tavoite julkaisun jälkeen | Siirretty, kunnes merkitty vakaa versio on saatavilla, kuten toimeksianto edellyttää |

### Toteutuksen hyväksynnän yhteensovitus

Nyt-vaiheen palvelimen savutestiportti ei ollut koko §3:ssa suositeltu kokonaisuus. Jatko
sisältää skenaarioita huomioivan SDK-asiakasohjelman, kaikki 32 vaadittua asiakasohjelman
skenaariota, erillisen asiakasohjelman CI-työn ja säilytetyt tulokset. Vaatimustenmukaisuuden
[rajoitukset](../.github/conformance/README.md#read-the-results-with-care)
erottavat edelleen täyden testitapausten kattavuuden kanonisesta kori-palvelimesta sekä
tukemattomat informatiiviset skenaariot vaadituista virheistä.

Aiemmin avoinna olleet toteutuskohdat tarkistettiin niiden commitien
ja suoritusnäytön perusteella. Käännösten seuranta jätetään pois käyttäjän pyynnöstä,
koska käännökset luodaan automaattisesti.

## Avoimet päätökset ja oletukset

Ylläpitäjien tulisi vahvistaa nämä oletukset.

1. **Vaadittu yhteentoimivuusportti:** Python ja TypeScript. Kanoninen
   vaatimustenmukaisuuden kohde on oppitunnin 3.17 Python-palvelin.
2. **Taattuja laajennuksia:** Apps (vakaa) ja Tasks (beta). Kaikki muu on
   valinnaista.
3. **Maksullinen pilvijulkaisu:** valinnainen lisätehtävä, ei arvioitava tulos.
4. **Ei lupausta jokaisesta solusta:** Javan laajennusrajoitukset, kaksi isännöityä
   varausta ja puuttuva Go-moduuli on ilmoitettu ominaisuusmatriisissa.
5. **Vaatimustenmukaisuusversio:** toimeksiannossa mainittiin v0.1.16, joka edeltää heinäkuun
   vaatimusjoukkoa. Portissa kiinnitetään versio `0.2.0-alpha.12` versioon `c37eec8` joka sisältää
   `--requirements 2026-07-28`. Korvaa se ensimmäisellä vakaalla julkaisulla, joka
   sisältää heinäkuun vaatimusjoukon.

### Ylläpitäjän huomautukset

- TypeScript, C# ja Rust `Auto` siirtyvät käyttämään `initialize` stdio-yhteyden jälkeen
  `-32010`. Laboratoriot estävät tämän heikennyksen; tämä suojaus on käytäntöä, ei spesifikaation sääntö. Ylävirran ongelmaa ei ole vielä ilmoitettu.
  Ylävirran ongelmaa ei ole vielä ilmoitettu.
- Sisäinen npm-välityspalvelin esiintyy joidenkin lukitustiedostojen `resolved` URL-osoitteissa.
- Aspire- ja Foundry-esimerkit hakevat edelleen vanhempia MCP-paketteja riippuvuuksina.
- `openai==3.61.0` (ylävirran Dependabot-kiinnitys) ei ollut koontikoneen
  peilissä; moduulin 05 CI-asennusta ei voitu toistaa paikallisesti.
- markdownlintin (oletussäännöt) eivät tuo uusia sääntöosumia perusversioon verrattuna, paitsi rivinpituuden
  MD013, joka kuuluu olemassa olevaan lähtötasoon, (ja yhden MD034-osuman) kohdassa
  `08-BestPractices/tool-design/README.md`. Tämä pelkkä sähköpostiosoite on jätetty tarkoituksella:
  `test_lesson_readme_lists_every_fixture_request` tarkistuksilla varmistetaan, että README
  sisältää jokaisen testitapauspyynnön sanatarkasti.

## VAHVISTAMATTOMAT kohdat

| Kohta | Syy |
| --- | --- |
| Paikalliset Windows-ajot Python 3.13.17:llä | Paikallisesti oli saatavilla vain versio 3.13.14; havaittu Linux-työnkulku on määritetty versiolle 3.13.17 |
| Julkiset npm- ja PyPI-palautukset | Palautuksissa käytettiin sisäistä peilipalvelinta |
| Asiakasportin informatiiviset skenaariot | Seitsemän toteuttamatonta laajennuksen/julkaisun jälkeistä tapausta säilytetään tuettomina, eikä niitä pisteytetä heinäkuun osalta. Vaaditut skenaariot testataan |
| Inspector 2.17.0 | Edellyttää interaktiivista selainistuntoa |
| APIM-käytäntö | Ei otettu käyttöön; vaatisi maksullisen yhdyskäytävän |
| ACA-kahden replikan käyttöönotto | Valinnainen maksullinen lisätehtävä |
| Oikea Entra tai Okta, SAML, PKCE-selainvirta | Suunnitelman mukaan vain paikalliset myöntäjät |
| Paikalliset Windowsin Rust-esimerkit, jotka tarvitsevat C-kääntäjän | Paikallisella koneella ei ollut kääntäjää; niiden esimerkkien CI-työt onnistuivat Linuxissa ilmoitetulla versiolla |
| Moduulin 10 AI Toolkit -isäntäintegraatio | Sen offline-esimerkin CI-työ onnistui; se ei testaa oikeaa AI Toolkit -isäntää |
| Foundryn isännöidyt versiot ja yhteentoimivuus interaktiivisen isännän kanssa | Päivätty etähavainto kattaa vain julkisen Learn-päätepisteen ja Pythonin SDK-asiakasohjelman; tenant-päätepistettä, oikeita tunnistetietoja, Inspectoria tai VS Codea ei käytetty |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` oikealta vertaiselta | Testikokoelma käyttää SDK:ta suoraan; mikään jäädytetty vertainen ei lähetä näitä virheitä, joten ne katetaan telinekuljetuksella |
| Tasks-määritys version `ext-tasks@cc9aaac` | ylittävältä osin |
| TypeScriptin tai Rustin Tasks, Rust 3.18, muut kuin Python-tilaukset | Toimeksiannon vaadittujen kielten ulkopuolelta |

## Käännösten jatkotoimet

Jätetty pois käyttäjän pyynnöstä: käännökset luodaan automaattisesti.
Käännettyihin tiedostoihin tai käännösmäärityksiin ei tehty muutoksia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->