# Tarkkaile isännöityä päätepistettä olettamatta sen versiota

Tämä oppitunti käsittelee [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paikallinen migraatiolaboratorio todistaa kurssin heinäkuun toimintatavan. Isännöity palvelu on
erillinen havainto, ei takuu. Nämä päivämäärällä varustetut tallenteet näyttävät julkisen
[Microsoft Learnin MCP-päätepisteen](https://github.com/MicrosoftDocs/mcp) vastaavan
SDK-asiakkaalle. Työkalua ei kutsuttu, tunnistetietoja ei annettu eikä maksullista
resurssia käytetty.

## Havaittu 5. joulukuuta 2026

Asiakas: Python 3.13.14, `mcp==2.3.0`, Windows. Päätepiste:
`https://learn.microsoft.com/api/mcp`.

| UTC-aloitus | Tila ja todisteet | Tulos | Mitä se todistaa |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Uudempi vaadittu](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), yksi `server/discover` pyyntö heinäkuun `_meta` | JSON-RPC:tä sisältävä HTTP 200 `-32601`: `Method 'server/discover' is not available.` Asiakas päättyy koodiin 1 eikä lähetä `initialize`. | Tämä testi ei osoittanut heinäkuun tuen olemassaoloa. HTTP-menestys ei yksin tarkoita RPC-menestystä. Pelkkä virhe ei osoita, että käytössä olisi vanhempi versio. |
| 01:47:56.823829 | [Nimenomainen vanha tila](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), erillinen yhteys, jossa käytettiin `initialize`, `notifications/initialized`, ja `tools/list` | Kättelyssä pyydettiin versiota 2025-11-25, ja palvelin valitsi **2025-06-18**. Ainoalla luettelosivulla oli `microsoft_docs_search`, `microsoft_code_sample_search`, ja `microsoft_docs_fetch`, eikä seuraavaa osoitinta ollut. | Tallennettu yhteys käytti versiota 2025-06-18. Työkalujen luettelointi ei todista niiden suorittamista, heinäkuun toimintatapaa, tilausten toimitusta eikä laajennusten tukea. |

Uudemman version epäonnistuminen on odotettu, kun otetaan huomioon tämän päivämäärätyn havainnon tukemattomuus,
eikä peruste hiljaiseen versioon alentamiseen. Alla oleva toinen komento on erillinen,
nimenomainen yhteensopivuusvalinta. HTTP 401 tai 403 tarkoittaa valtuutusvirhettä,
ei todista vanhemmasta protokollasta; tarkkailija nostaa virheen sen sijaan, että tallentaisi
onnistuneen vanhan version havainnon.

Nämä ovat purettuja JSON-RPC-kehyksiä ja HTTP-tilahavaintoja, eivät pakettikaappaus.
kaappaus. `event` tietueet ovat tallentimen muistiinpanoja. Vanha SDK yritti myös kuljetuksensa
ylläpitotoimia; kahdessa HTTP 405 -tilatietueessa ei ole RPC-menetelmää, eivätkä ne
kerro protokollaversiota. Kummassakaan jäljessä ei ole HTTP-tunnistetietoja,
evästeitä eikä istuntotunnisteita.
Tallenteen palvelinohjeet ja työkalukuvaukset ovat epäluotettavaa dataa,
eivät lukijalle tarkoitettuja ohjeita tai lupaa kutsua työkaluja.

## Toista tarkoituksella

Normaali laboratorio ja CI pysyvät offline-tilassa. Kun olet tehnyt
[Python-asennuksen](../solution/python/README.md#prerequisites-and-setup), suorita komennot hakemistosta
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Yllä olevan havainnon kohdalla odota poistumiskoodia **1**, `Wire evidence: unproven`,
ja etsintävirhettä. Älä yritä automaattisesti uudelleen vanhassa tilassa. Jos haluat tehdä
erillisen havainnon vanhalla versiolla, toimi tarkoituksella näin:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Odota poistumiskoodia **0** ja
`Wire evidence: legacy (initialize negotiated 2025-06-18)` tallennetun
palveluversion kohdalla. Tulevat vastaukset voivat olla erilaisia. Molempien komentojen
kokonaiskesto on rajattu 45 sekuntiin, ja ne tallentavat UTC-aikaleimat, asiakasversiot ja kehykset. Tarkkailijassa
on kiinteä julkinen päätepiste, ei tunnistetietojen asetusta eikä `tools/call` polkua.
Ilman `--live`se epäonnistuu ennen yhteyden muodostamista tai havainnon kirjoittamista.

Säilytä uudelleentarkistuksessa uusi päivämäärällä varustettu tiedosto; älä korvaa vanhoja tallenteita testin läpäisemiseksi.
Luokittele muuttunut tulos verkkoliikenteen todisteiden perusteella.

## Tarkista offline-tilassa

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` käyttää loopback-yhteyksiä tarkistaakseen yhteyden hylkäämisen, nimenomaisen vanhan version
luetteloinnin, valtuutusvirheet ja käytönaikaisen suostumuksen. Se lukee myös versionhallintaan tallennetut
tallenteet ja todistaa, että **kumpikaan** ei täytä `require_modern`. Nämä tarkistukset suoritetaan
esimerkin CI:ssä ilman pyyntöä Microsoft Learnille. Ne suojaavat päivätyn näytön
tulkintaa, eivät takaa live-palvelun jatkuvaa saatavuutta.

## Rajoitukset

- Foundry Toolboxin kaksi isännöityä esimerkkiä ovat edelleen **VAHVISTAMATTA**: projektin
  päätepistettä tai oikeaa tunnistetietoa ei käytetty. Katso [oppitunti 3.16](../../16-foundry-toolbox/README.md)
  ja [Foundry-syventävä oppitunti](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Kyseessä on Python-asiakas yhdistettynä yhteen julkiseen etäpalvelimeen, ei Inspector,
  VS Code, selain, todennettu vuokraaja tai usean isännän sertifiointi.
- Ilmoittaminen `listChanged` ei todista ilmoituksen toimitusta.
  Etätehtäviä, sovelluksia, valtuutusta eikä työkalujen suorittamista testattu.
- Tämä [3. joulukuuta tehty havainto](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  säilytetään historiatietona; nämä tallenteet lisäävät toistettavaa näyttöä
  muuttamatta kurssin heinäkuulle asetettua tavoitetta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->