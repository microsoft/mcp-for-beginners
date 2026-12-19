# MCP:n ydinkäsitteet: isännät, asiakkaat ja palvelimet

**Edellinen:** [MCP:n esittely](../00-Introduction/README.md) ·
**Seuraava:** [Vuoden 2026-07-28 versio](./mcp-2026-07-28.md)

Tämä oppitunti käsittelee versiota [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP:n ydinkäsitteet](../../../translated_images/fi/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Valitse yllä oleva kuva katsoaksesi oppitunnin vapaaehtoisen videon. Siinä voidaan esitellä
aiempi protokollaversio; käytä tätä oppituntia nykyisen pyyntömallin opiskeluun.

Protokolla [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
tarjoaa sovelluksille vakiotavan muodostaa yhteyksiä ulkoisiin työkaluihin ja
tietoihin. Laaja kielimalli (LLM) voi ehdottaa työkalun käyttöä, mutta
sovellus päättää, lähetetäänkö pyyntö ja mitä tietoja jaetaan.

**Esitiedot:** Lue [johdanto](../00-Introduction/README.md). Ohjelmointiympäristöä, tiliä tai aiempaa MCP-kokemusta
ei tarvita käsitteelliseen harjoitukseen.
käsitteelliseen harjoitukseen.

**Arvioitu kesto:** 20–40 minuuttia, asennusta ja latauksia lukuun ottamatta. Lue
arkkitehtuuri, palvelimen primitiivit, tiedonkulku ja tärkeimmät huomiot ja tee sen jälkeen
harjoitus. Protokollan yksityiskohdat ja kielikohtainen koodi ovat
valinnaista lisämateriaalia; palaa niihin ensimmäisen palvelinoppitunnin jälkeen.

## Tärkeitä käsitteitä

- **Protokolla:** sovitut säännöt viestien vaihtamiseen.
- **Isäntä:** käyttämäsi sovellus. Sen **asiakas** lähettää MCP-viestejä
  **palvelimelle**, ohjelmalle, joka tarjoaa toimintoja.
- **Siirtotapa:** miten viestit kulkevat. Vakiosyöte/-tuloste (stdio) yhdistää
  paikallisia prosesseja; Streamable HTTP lähettää viestejä HTTP:n kautta.
- **JSON-RPC:** JSON-muodossa kirjoitettujen pyyntöjen ja vastausten esitysmuoto.
  **Skeema** kuvaa tietojen, kuten työkalun syötteiden, rakennetta ja rajoitteita.
- **Ominaisuus:** tuettu toiminto. **Löytäminen** auttaa asiakasta selvittämään, mitä
  palvelin tukee; **URI** on resurssin tunniste.
- **Monen edestakaisen viestin pyyntö (MRTR):** pyyntö, jossa palvelin palauttaa
  syötettä vaativan tuloksen, minkä jälkeen asiakas voi yrittää uudelleen pyydetyllä syötteellä.

## Keskeiset oppimistavoitteet

Tämän oppitunnin lopussa osaat:

- ymmärtää MCP:n asiakas-palvelin-arkkitehtuurin.
- tunnistaa isäntien, asiakkaiden ja palvelimien roolit ja vastuut.
- analysoida keskeisiä ominaisuuksia, jotka tekevät MCP:stä joustavan integraatiokerroksen.
- oppia, miten tieto kulkee MCP-ekosysteemissä.
- kuvailla turvallisen työkalupyynnön ja testata ymmärrystäsi esimerkin avulla.

## MCP-arkkitehtuuria tarkemmin

MCP-ekosysteemi perustuu asiakas-palvelin-malliin. Tämä modulaarinen rakenne mahdollistaa tekoälysovellusten tehokkaan vuorovaikutuksen työkalujen, tietokantojen, APIen ja kontekstuaalisten resurssien kanssa. Tarkastellaan tämän arkkitehtuurin keskeisiä osia.

MCP perustuu pohjimmiltaan asiakas-palvelin-arkkitehtuuriin, jossa isäntäsovellus voi muodostaa yhteyden useisiin palvelimiin:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP-isännät**: Ohjelmat, kuten VSCode, Claude Desktop, IDE-ympäristöt tai tekoälytyökalut, jotka haluavat käyttää tietoja MCP:n kautta
- **MCP-asiakkaat**: Protokollakomponentit, jotka ylläpitävät yhtä loogista suhdetta
  palvelimeen; MCP:n `2026-07-28` pyynnöt eivät ole riippuvaisia yhdestä pysyvästä
  yhteydestä tai istunnosta
- **MCP-palvelimet**: Kevyet ohjelmat, joista kukin tarjoaa tiettyjä toimintoja standardoidun Model Context Protocol -protokollan kautta
- **Paikalliset tietolähteet**: Tietokoneesi tiedostot, tietokannat ja palvelut, joita MCP-palvelimet voivat käyttää turvallisesti
- **Etäpalvelut**: Internetin kautta saatavilla olevat ulkoiset järjestelmät, joihin MCP-palvelimet voivat muodostaa yhteyden APIen kautta.

MCP-määritys on kehittyvä standardi, jonka versioinnissa käytetään päivämääriä
(YYYY-MM-DD-muoto). Protokollan nykyinen vakaa versio on **2026-07-28**
(tarkistettu 3. joulukuuta 2026). Katso
[protokollamääritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Nykyinen julkaisu:** MCP `2026-07-28` tekee protokollasta tilattoman
> siirtokerroksessa poistamalla `initialize` kättelyn ja protokollatason
> istuntotunnisteet. Se myös virallistaa Extensions-kehyksen ja merkitsee Roots-, Sampling- ja Logging-toiminnot vanhentuneiksi
> uudempien käytäntöjen hyväksi. Katso
> [MCP:n muutokset: määritys 2026-07-28](./mcp-2026-07-28.md)
> selitystä ja siirtymisohjeita varten. Alla olevat valinnaiset koodiesimerkit
> koskevat versiota `2026-07-28`; julkaisua käsittelevässä oppitunnissa kuvataan sen historiallinen vertailu.

### 1. Isännät

Model Context Protocol -protokollassa (MCP), **isännät** ovat tekoälysovelluksia, jotka toimivat ensisijaisena käyttöliittymänä, jonka kautta käyttäjät ovat vuorovaikutuksessa protokollan kanssa. Isännät koordinoivat useita MCP-palvelimia erillisten asiakkaiden kautta siten, että kullakin palvelimella on yksi looginen asiakassuhde. Esimerkkejä isännistä:

- **Tekoälysovellukset**: Claude Desktop, Visual Studio Code, Claude Code
- **Kehitysympäristöt**: IDE-ympäristöt ja koodieditorit, joissa on MCP-integraatio  
- **Mukautetut sovellukset**: Tarkoitukseen rakennetut tekoälyagentit ja -työkalut

**Isännät** ovat sovelluksia, jotka koordinoivat tekoälymallien toimintaa. Ne:

- **Orkestroivat tekoälymalleja**: Suorittavat LLM-malleja tai ovat niiden kanssa vuorovaikutuksessa vastausten luomiseksi ja tekoälyn työnkulkujen koordinoimiseksi
- **Hallitsevat asiakassuhteita**: Luovat ja hallitsevat yhden MCP-asiakkaan jokaista käyttämäänsä MCP-
  palvelinta kohti
- **Hallitsevat käyttöliittymää**: Käsittelevät keskustelun kulkua, käyttäjän toimia ja vastausten esittämistä  
- **Valvovat tietoturvaa**: Hallitsevat käyttöoikeuksia, tietoturvarajoitteita ja todennusta
- **Käsittelevät käyttäjän suostumusta**: Hallitsevat käyttäjän hyväksyntää tietojen jakamiseen ja työkalujen suorittamiseen

### 2. Asiakkaat

**Asiakkaat** ovat isännän luomia protokollakomponentteja tiettyjä MCP-
palvelimia varten. Kyseessä on looginen yksi yhteen -suhde, ei vaatimus
pysyvästä verkkoyhteydestä. MCP:ssä `2026-07-28`jokainen pyyntö on
itsenäinen, ja mikä tahansa palvelininstanssi voi käsitellä sen.

**Asiakkaat** ovat isäntäsovelluksen sisäisiä yhdistinkomponentteja. Ne:

- **Protokollaviestintä**: Lähettävät JSON-RPC 2.0 -pyyntöjä, kuten `tools/call`, `resources/read`ja `prompts/get`; käyttäjän chat-viesti ei itsessään ole MCP-pyyntö
- **Ominaisuuksien löytäminen**: Käyttävät `server/discover` selvittääkseen palvelimen tukemat
  protokollaversiot, ominaisuudet ja laajennukset
- **Työkalujen suorittaminen**: Lähettävät isännän hyväksymiä työkalukutsuja ja palauttavat tulokset isännälle
- **Reaaliaikaiset päivitykset**: Ottavat tuetut muutosilmoitukset käyttöön halutessaan käyttämällä `subscriptions/listen`
- **Vastausten käsittely**: Purkaa protokollan tulokset; isäntä päättää, mitä välitetään mallille ja käyttöliittymään

### 3. Palvelimet

**Palvelimet** ovat ohjelmia, jotka tarjoavat kontekstia, työkaluja ja toimintoja MCP-asiakkaille. Ne voivat toimia paikallisesti (samalla koneella kuin isäntä) tai etänä (ulkoisilla alustoilla), ja niiden vastuulla on käsitellä asiakkaiden pyyntöjä ja tarjota jäsenneltyjä vastauksia. Palvelimet tarjoavat tiettyjä toimintoja standardoidun Model Context Protocol -protokollan kautta.

**Palvelimet** ovat palveluita, jotka tarjoavat kontekstia ja toimintoja. Ne:

- **Ominaisuuksien rekisteröinti**: Rekisteröivät ja tuovat saataville käytettävissä olevat primitiivit (resurssit, kehotteet, työkalut) asiakkaille
- **Pyyntöjen käsittely**: Vastaanottavat ja suorittavat asiakkaiden työkalukutsuja, resurssipyyntöjä ja kehotepyyntöjä
- **Kontekstin tarjoaminen**: Tarjoavat kontekstuaalista tietoa ja dataa mallin vastausten parantamiseksi
- **Tilanhallinta**: Ylläpitävät sovelluksen tilaa eksplisiittisillä kahvoilla, jotka välitetään
  pyynnöissä tarvittaessa; MCP:ssä `2026-07-28` ei ole protokollatason istuntoja
- **Reaaliaikaiset ilmoitukset**: Lähettävät muutosilmoituksia vain asiakkaille, jotka ovat ottaneet ne käyttöön käyttämällä `subscriptions/listen`; pyyntöön liittyvä etenemistieto pysyy alkuperäisen pyynnön vastausvirrassa

Kuka tahansa voi kehittää palvelimia mallien toimintojen laajentamiseksi erikoistuneilla ominaisuuksilla. Palvelimet tukevat sekä paikallista että etäkäyttöönottoa.

### 4. Palvelimen primitiivit

Model Context Protocol -protokollan palvelimet (MCP) tarjoavat kolme keskeistä **primitiiviä** jotka määrittävät asiakkaiden, isäntien ja kielimallien välisen monipuolisen vuorovaikutuksen perusrakennuspalikat. Nämä primitiivit määrittävät, millaisia kontekstuaalisia tietoja ja toimintoja protokollan kautta on saatavilla.

MCP-palvelimet voivat tarjota mitä tahansa seuraavien kolmen keskeisen primitiivin yhdistelmää:

#### Resurssit

**Resurssit** ovat tietolähteitä, jotka tarjoavat kontekstuaalista tietoa tekoälysovelluksille. Ne sisältävät staattista tai dynaamista sisältöä, joka voi parantaa mallin ymmärrystä ja päätöksentekoa:

- **Kontekstuaaliset tiedot**: Jäsenneltyä tietoa ja kontekstia tekoälymallin käyttöön
- **Tietämyskannat**: Asiakirjakokoelmat, artikkelit, käyttöoppaat ja tutkimusjulkaisut
- **Paikalliset tietolähteet**: Tiedostot, tietokannat ja paikallisen järjestelmän tiedot  
- **Ulkoiset tiedot**: API-vastaukset, verkkopalvelut ja etäjärjestelmien tiedot
- **Dynaaminen sisältö**: Reaaliaikaisia tietoja, jotka päivittyvät ulkoisten olosuhteiden mukaan

Resurssit tunnistetaan URI-tunnisteilla, ja niitä voi etsiä käyttämällä `resources/list` ja noutaa käyttämällä `resources/read` menetelmiä:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Nämä URI-tunnisteet ovat havainnollistavia tunnisteita, eivät pyyntöjä päästä kyseisiin järjestelmiin.
Parametrisoidut resurssit ilmoitetaan käyttämällä `resources/templates/list`.
Isäntä valitsee, minkä resurssisisällön se sisällyttää mallin kontekstiin.

#### Kehotteet

**Kehotteet** ovat uudelleenkäytettäviä malleja, jotka auttavat jäsentämään vuorovaikutusta kielimallien kanssa. Ne tarjoavat standardoituja vuorovaikutusmalleja ja mallipohjaisia työnkulkuja:

- **Mallipohjainen vuorovaikutus**: Valmiiksi jäsenneltyjä viestejä ja keskustelunaloituksia
- **Työnkulkumallit**: Standardoituja toimintasarjoja yleisiin tehtäviin ja vuorovaikutustilanteisiin
- **Muutaman esimerkin mallit**: Esimerkkeihin perustuvia mallipohjia mallin ohjaamiseen
- **Isännän valitsemat ohjeet**: Mallipohjia, jotka isäntä voi sisällyttää mallin kontekstiin; ne eivät ole keino, jolla palvelin voisi ohittaa isännän järjestelmäohjeet
- **Dynaamiset mallit**: Parametrisoituja kehotteita, jotka mukautuvat tiettyyn kontekstiin

Kehotteet tukevat muuttujien korvaamista, ja niitä voi etsiä käyttämällä `prompts/list` ja noutaa käyttämällä `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Tämä on havainnollistavaa mallitekstiä, ei MCP:n verkkoviesti eikä pakollinen
interpolointisyntaksi. Palvelin toteuttaa argumenttien korvaamisen; käyttäjä
valitsee tavallisesti kehotteen isännän kautta.

#### Työkalut

**Työkalut** ovat suoritettavia toimintoja, joiden käyttöä malli voi ehdottaa. Isäntä tarkistaa käytännöt ja suostumuksen, minkä jälkeen sen MCP-asiakas lähettää kutsun palvelimelle. Työkalut edustavat MCP-ekosysteemin ”verbejä”:

- **Suoritettavat toiminnot**: Erillisiä toimintoja, joita mallit voivat kutsua tietyillä parametreilla
- **Ulkoisten järjestelmien integrointi**: API-kutsut, tietokantakyselyt, tiedostotoiminnot ja laskutoimitukset
- **Yksilöllinen tunniste**: Jokaisella työkalulla on oma nimi, kuvaus ja parametriskeema
- **Jäsennelty syöte/tuloste/tuloste**: Työkalut hyväksyvät validoidut parametrit ja palauttavat jäsenneltyjä, tyypitettyjä vastauksia
- **Toimintamahdollisuudet**: Mahdollistavat mallien suorittaa todellisia toimintoja ja hakea ajantasaisia tietoja

Työkalut määritellään JSON Scheman avulla parametrien validointia varten, ja ne löydetään käyttämällä `tools/list` ja suoritetaan käyttämällä `tools/call`. Työkaluihin voi sisältyä myös **kuvakkeita** käyttöliittymän esitystavan parantamiseksi.

**Työkalujen annotaatiot**: Työkalut tukevat toimintaa kuvaavia annotaatioita (esim. `readOnlyHint`, `destructiveHint`) jotka kuvaavat aiottua toimintaa. Nämä ovat epäluotettavia vihjeitä, eivät käyttöoikeuksia tai turvallisuuden takeita.

Tämä käsitteellinen työkalumäärittely on protokolladataa, ei SDK:n rekisteröintikutsu:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Palvelin validoi argumentit ja käyttää toteutuksessaan oletusarvoja puuttuville argumenteille; sen
toteutuksessa JSON Schema - `default` annotaatio ei täytä arvoja.
Kun mukautat MCP-työkaluja mallipalveluntarjoajalle, säilytä koko
`inputSchema`skeema, mukaan lukien `$defs`viittaukset ja koostamisavainsanat. Älä
rakenna sitä uudelleen vain ominaisuuksien `properties` ja `required`pohjalta. Jos palveluntarjoaja ei
tue jotakin skeeman ominaisuutta, ilmoita rajoituksesta sen sijaan, että poistaisit
rajoitteita huomaamatta. Säilytä palvelinpuolen validointi, vaikka isäntäkin validoisi tiedot.
Katso lopuksi [työkalujen skeemasäännöt](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Asiakkaan primitiivit

Model Context Protocol -protokollassa (MCP), **asiakkaat** voivat tarjota primitiivejä, joiden avulla palvelimet voivat pyytää isäntäsovellukselta lisätoimintoja. Nämä asiakaspuolen primitiivit mahdollistavat monipuolisemmat ja vuorovaikutteisemmat palvelintoteutukset, jotka voivat käyttää tekoälymallien ominaisuuksia ja käyttäjän toimintoja.

### Sampling

> **Vanhentunut MCP:ssä `2026-07-28`:** Sampling on edelleen käytettävissä
> yhteensopivuuden vuoksi, mutta uusien toteutusten tulisi integroitua suoraan LLM-
> palveluntarjoajan APIin. Se voidaan poistaa ensimmäisessä määritysversiossa, joka
> julkaistaan 28. heinäkuuta 2027 tai sen jälkeen. Katso
> [MCP:n muutokset: määritys 2026-07-28](./mcp-2026-07-28.md).

**Sampling** mahdollistaa sen, että palvelimet voivat pyytää kielimallin täydennyksiä asiakkaan tekoälysovellukselta. Tämän primitiivin avulla palvelimet voivat käyttää LLM-mallien ominaisuuksia sisällyttämättä omia malliriippuvuuksiaan:

- **Mallista riippumaton käyttö**: Palvelimet voivat pyytää täydennyksiä sisällyttämättä LLM-SDK:ita tai hallinnoimatta mallin käyttöä
- **Pyyntökohtaista tekoälyä**: Palvelin voi pyytää täydennystä käsitellessään tuettua asiakaspyyntöä isännän käytäntöjen mukaisesti
- **Rekursiiviset LLM-vuorovaikutukset**: Tukee monimutkaisia tilanteita, joissa palvelimet tarvitsevat tekoälyn apua käsittelyyn
- **Dynaamisen sisällön luominen**: Mahdollistaa palvelimille kontekstuaalisten vastausten luomisen isännän mallia käyttäen
- **Työkalukutsujen tuki**: Palvelimet voivat sisällyttää `tools` ja `toolChoice` parametreja, joiden avulla asiakkaan malli voi kutsua työkaluja sampling-toiminnon aikana

Tässä versiossa yhteensopivuuden vuoksi sampling upottaa `sampling/createMessage` viestiin
ilmoituksen `InputRequiredResult`; kyseessä ei ole itsenäinen palvelimelta asiakkaalle suuntautuva RPC.

### Roots

> **Vanhentunut MCP:ssä `2026-07-28`:** Roots on edelleen käytettävissä
> yhteensopivuuden vuoksi, mutta uusissa toteutuksissa hakemistot tai tiedostot tulisi välittää seuraavien kautta
> työkalujen parametrit, resurssien URI:t tai palvelimen kokoonpano. Juuret voidaan poistaa
> ensimmäisessä määritysversiossa, joka julkaistaan 28. heinäkuuta
> 2027 tai sen jälkeen. Katso
> [Mitä MCP:ssä muuttui: määritys 2026-07-28](./mcp-2026-07-28.md).

**Juuret** tarjoavat standardoidun tavan, jolla asiakkaat voivat tunnistaa palvelimille merkitykselliset tiedostojärjestelmän
sijainnit:

- **Tiedostojärjestelmävihjeet**: Tunnista pyynnön kannalta merkitykselliset hakemistot ja tiedostot
- **Erillinen valtuutus**: Älä myönnä käyttöoikeuksia äläkä aseta tietoturvarajaa
- **Pyyntökohtaiset ominaisuudet**: Asiakkaat ilmoittavat juurten tuen pyyntömetatiedoissa
- **URI-pohjainen tunnistus**: Juuret käyttävät `file://` URI-tunnisteita käytettävissä olevien hakemistojen ja tiedostojen tunnistamiseen

MCP:ssä `2026-07-28`palvelin pyytää `roots/list` tuetun asiakaspyynnön käsittelyn aikana
`InputRequiredResult` kun se käsittelee tuettua asiakaspyyntöä. Asiakas
palauttaa juuret, kun se yrittää alkuperäistä pyyntöä uudelleen.

### Tiedon pyytäminen

**Tiedon pyytäminen** mahdollistaa sen, että palvelimet voivat pyytää käyttäjiltä lisätietoja tai vahvistusta asiakasrajapinnan kautta:

- **Käyttäjän syötepyynnöt**: Palvelimet voivat pyytää tarvittaessa lisätietoja työkalun suorittamista varten
- **Vahvistusikkunat**: Pyydä käyttäjän hyväksyntä arkaluonteisille tai merkittäville toimille
- **Vuorovaikutteiset työnkulut**: Mahdollista vaiheittaisten käyttäjätoimintojen luominen palvelimille
- **Dynaaminen parametrien kerääminen**: Kerää puuttuvat tai valinnaiset parametrit työkalun suorituksen aikana

Tiedon pyytämisessä käytetään `elicitation/create` menetelmää
`InputRequiredResult` käyttäjän syötteen keräämiseen asiakkaan käyttöliittymän kautta.
Isännän on ilmoitettava asiaankuuluvasta tiedonpyytämisen ominaisuudesta. Se voi kieltäytyä
tai peruuttaa, eikä palvelin saa olettaa, että pyyntöä yritetään uudelleen. Lomakemuotoinen tiedonpyytäminen
ei saa kerätä salasanoja, tunnuksia tai muita arkaluonteisia kirjautumistietoja.

**URL-tilan tiedonpyytäminen**: Palvelimet voivat pyytää vuorovaikutusta verkossa järjestelmän ulkopuolella.
Isäntä näyttää kohteen käyttäjän tarkasteltavaksi; vuorovaikutuksen suorittaminen
ei itsessään anna valtuutusta suorittaa siihen liittymätöntä työkalutoimintoa. Tässä
versiossa asiakas saa tuloksen yrittämällä alkuperäistä pyyntöä uudelleen, ei
kautta `notifications/elicitation/complete`.

### Lokikirjaus

> **Vanhentunut MCP:ssä `2026-07-28`:** Lokikirjaus on yhä käytettävissä
> yhteensopivuutta varten, mutta uusissa toteutuksissa tulisi käyttää `stderr` stdio:n kanssa sekä
> OpenTelemetryä rakenteiseen havainnointiin. Lokikirjaus voidaan poistaa
> ensimmäisessä määritysversiossa, joka julkaistaan 28. heinäkuuta 2027 tai sen jälkeen. Katso
> [Mitä MCP:ssä muuttui: määritys 2026-07-28](./mcp-2026-07-28.md).

**Lokikirjauksen** avulla palvelimet voivat lähettää asiakkaille rakenteisia lokiviestejä virheenkorjausta, valvontaa ja toiminnan näkyvyyttä varten:

- **Virheenkorjauksen tuki**: Palvelimet voivat antaa yksityiskohtaisia suorituslokeja ongelmien selvittämistä varten
- **Toiminnan valvonta**: Lähetä asiakkaille tilapäivityksiä ja suorituskykymittareita
- **Virheiden raportointi**: Anna yksityiskohtaisia virhetilanteen kontekstitietoja ja vianmääritystietoja
- **Tarkastusketjut**: Luo kattavat lokit palvelimen toiminnoista ja päätöksistä

Yhteensopiva lokikirjaus edellyttää `io.modelcontextprotocol/logLevel` käyttöä
alkuperäisen pyynnön `_meta`kentässä; ilman sitä palvelin ei saa lähettää
`notifications/message`. `logging/setLevel` on poistettu. Älä koskaan kirjoita diagnostiikka
stdio-palvelimen stdout-virtaan, joka on varattu protokollaviesteille.

## Tiedonkulku MCP:ssä

Model Context Protocol (MCP) määrittelee jäsennellyn tiedonkulun isäntien, asiakkaiden, palvelimien ja mallien välillä. Tämän kulun ymmärtäminen auttaa selventämään, miten käyttäjien pyyntöjä käsitellään ja miten ulkoiset työkalut ja tiedot liitetään mallin vastauksiin.

- **Isäntä luo asiakkaan**
  Isäntä luo palvelinta varten protokolla-asiakkaan käyttämällä stdio- tai Streamable HTTP -yhteystapaa, jotka ovat kaksi standardoitua siirtotapaa. Mukautetut siirtotavat edellyttävät nimenomaista sopimusta; WebSocket ei ole MCP:n standardoitu siirtotapa.

- **Version ja ominaisuuksien selvittäminen**
  Asiakas voi kutsua `server/discover` saadakseen selville palvelimen tukemat versiot ja ominaisuudet. Jokainen pyyntö sisältää versionsa ja asiakkaan ominaisuudet kentässä `_meta`; istuntoa ei muodosteta alustusvaiheen kättelyllä.

- **Käyttäjän pyyntö**  
  Käyttäjä käyttää isäntää (esimerkiksi kirjoittamalla kehotteen tai komennon). Isäntä koordinoi mallin keskustelua; MCP-asiakas ei korvaa isäntää eikä kutsu mallia sen puolesta.

- **Resurssin tai työkalun käyttö**  
  - Asiakas voi pyytää palvelimelta lisäkontekstia tai resursseja (kuten tiedostoja, tietokannan merkintöjä tai tietämyskannan artikkeleita) mallin ymmärryksen parantamiseksi.
  - Jos malli ehdottaa työkalua (esimerkiksi tietojen hakemiseen tai laskutoimituksen suorittamiseen), isäntä tarkistaa käyttöoikeudet ja mahdollisen vaaditun hyväksynnän ennen kuin sen asiakas lähettää palvelimelle nimen ja argumentit.

- **Palvelimen suoritus**  
  Palvelin vastaanottaa resurssi- tai työkalupyynnön, suorittaa tarvittavat toiminnot (kuten funktion suorittamisen, tietokannan kyselyn tai tiedoston hakemisen)ja palauttaa tulokset asiakkaalle jäsennellyssä muodossa.

- **Vastauksen muodostaminen**  
  Asiakas palauttaa protokollatuloksen isännälle. Isäntä käsittelee palvelimen sisällön epäluotettavana tietona ja päättää, mitä se sisällyttää mallin kanssa käytävään vuorovaikutukseen.

- **Tuloksen esittäminen**  
  Isäntä näyttää käyttäjälle mallin vastauksen sekä olennaiset työkalujen tai resurssien tulokset. MCP ei standardoi mallintarjoajan API:a eikä isännän käyttöliittymää.

Tämän kulun ansiosta MCP tukee edistyneitä, vuorovaikutteisia ja kontekstitietoisia tekoälysovelluksia yhdistämällä mallit saumattomasti ulkoisiin työkaluihin ja tietolähteisiin.

## Protokollan arkkitehtuuri ja kerrokset

MCP koostuu kahdesta erillisestä arkkitehtuurikerroksesta, jotka yhdessä muodostavat kattavan viitekehyksen viestintään:

### Tietokerros

MCP:n **tietokerros** toteuttaa MCP:n ydiprotokollan käyttämällä perustanaan **JSON-RPC 2.0:aa** . Tämä kerros määrittelee viestien rakenteen, semantiikan ja vuorovaikutusmallit:

#### Keskeiset osat

- **JSON-RPC 2.0 -protokolla**: Kaikessa viestinnässä käytetään standardoitua JSON-RPC 2.0 -viestimuotoa metodikutsuille, vastauksille ja ilmoituksille
- **Versiointi ja selvittäminen**: Ilmoittaa protokollaversion ja asiakkaan ominaisuudet kussakin pyynnössä; `server/discover` ilmoittaa palvelimen tuen
- **Palvelimen primitiivit**: Mahdollistaa sen, että palvelimet tarjoavat ydintoimintoja työkalujen, resurssien ja kehotteiden kautta
- **Asiakkaan syöte**: Käyttää MRTR:ää käyttäjän tietojen pyytämiseen (lisäsyötteen pyytäminen); Sampling ja Roots säilyvät vanhentuneina yhteensopivuusominaisuuksina
- **Ilmoitukset**: Erottaa valinnaiset muutosilmoitustilaukset pyyntöihin liittyvästä etenemisen seurannasta

#### Keskeiset ominaisuudet

- **Protokollaversion neuvottelu**: Käyttää päivämääräpohjaista versionhallintaa (YYYY-MM-DD-muodossa) yhteensopivuuden varmistamiseksi
- **Ominaisuuksien selvittäminen**: Asiakkaat voivat selvittää palvelimen ominaisuudet ja ilmoittaa omansa kussakin pyynnössä
- **Sovelluksen tila eksplisiittisesti**: Tila ilmaistaan tavallisten argumenttien, kuten palvelimen luoman ostoskoritunnisteen, avulla eikä piilotetuissa protokollaistunnoissa; tunniste ei koskaan korvaa valtuutusta

### Siirtokerros

MCP:n **siirtokerros** hallinnoi viestintäkanavia, viestien kehystystä ja todennusta MCP:n osallistujien välillä:

#### Tuetut siirtomekanismit

1. **STDIO-siirtotapa**:
   - Käyttää rivinvaihdoin eroteltua JSON-RPC:tä vakiosyötteessä/ja -tulosteessa prosessien suoraa viestintää varten
   - Soveltuu paikallisille prosesseille samalla koneella ilman HTTP-kuuntelijaa
   - Käytetään yleisesti paikallisten MCP-palvelinten toteutuksissa

2. **Streamable HTTP -siirtotapa**:
   - Käyttää HTTP POST -pyyntöjä asiakkaalta palvelimelle lähetettäviin viesteihin  
   - Palauttaa joko JSON-vastauksen tai pyyntökohtaisten palvelimen lähettämien tapahtumien (SSE-) vastauksen, eli HTTP:n kautta välitettävän tapahtumavirran; HTTP-asiakkaiden on tuettava molempia
   - Mahdollistaa etäpalvelimien kanssa viestimisen verkon yli
   - Käyttää MCP:n OAuth-valtuutusmääritystä suojattuja etäpalvelimia varten
   - Ei sisällä erillistä GET-tapahtumavirtaa; valinnaiset muutokset käyttävät POST-pyynnön `subscriptions/listen` vastausvirtaa

#### Siirtotapojen abstraktio

Siirtokerros abstrahoi viestinnän yksityiskohdat tietokerrokselta, joten samaa JSON-RPC 2.0 -viestimuotoa voidaan käyttää kaikissa siirtomekanismeissa. Tämän abstraktion ansiosta sovellukset voivat vaihtaa paikallisten ja etäpalvelimien välillä saumattomasti.

### Tietoturvaan liittyviä huomioita

MCP-toteutusten on noudatettava useita keskeisiä tietoturvaperiaatteita, jotta kaikki protokollan toiminnot ovat turvallisia ja luotettavia:

- **Käyttäjän suostumus ja hallinta**: Käyttäjien on annettava nimenomainen suostumus ennen tietojen käyttämistä tai toimintojen suorittamista. Heillä tulee olla selkeä määräysvalta siihen, mitä tietoja jaetaan ja mitkä toiminnot sallitaan, ja käyttöliittymän tulee helpottaa toimintojen tarkastelua ja hyväksymistä.

- **Tietosuoja**: Käyttäjätietoja saa tuoda esiin vain nimenomaisella suostumuksella, ja ne on suojattava asianmukaisin käyttöoikeuksien hallintakeinoin. MCP-toteutusten on estettävä tietojen luvaton siirtäminen ja varmistettava tietosuojan säilyminen kaikessa vuorovaikutuksessa.

- **Työkalujen turvallisuus**: Tee käytettävissä olevat työkalut ja niiden kutsut näkyviksi, anna käyttäjien kieltäytyä niistä ja pyydä vahvistus arkaluonteisille tai merkittäville toimille. MCP ei edellytä erillistä vahvistusikkunaa jokaiselle kutsulle. Palvelinpuolen valtuutus on silti pakollinen, vaikka isäntä olisi hyväksynyt kutsun.

Nämä ovat toteutukseen liittyviä vastuita, eivät pelkän
MCP:n käytön tarjoamia takuita. HTTP-yhteyksissä validoi `Origin`, sido paikalliset kehityskuuntelijat
loopback-osoitteeseen ja todenna suojatut pyynnöt. Katso
[siirtotavan tietoturvavaatimukset](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Koodiesimerkkejä: keskeiset osat

Nämä valmiit stdio-palvelimet tarjoavat `add` työkalun. Laskutoimitukset pitävät esimerkin
deterministisenä: sää-API:a, tunnistetietoja tai mallintarjoajan tiliä ei tarvita.
Kukin SDK huolehtii kehystyksestä, ominaisuuksien selvittämisestä, pyyntökohtaisista metatiedoista ja tuloskuorista.
Käytä MCP:tä varten määritettyä asiakasta `2026-07-28`, älä `initialize`pelkkää -asiakasta.
Nämä ovat viitetoteutuksia, eivät käsitteellisen
harjoituksen edellytyksiä. Ohjattua käyttöönottoa varten suorita
[ensimmäinen palvelinoppitunti](../03-GettingStarted/01-first-server/README.md) sen sijaan;
se sisältää ympäristön ja testauksen työnkulun.

### .NET: attribuutit ja riippuvuuksien injektointi

Luo .NET SDK 10:llä konsoliprojekti ja lisää lukitut paketit:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Korvaa `Program.cs` seuraavalla:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Käännä komennolla `dotnet build`. Määritä MCP-asiakas käynnistämään `dotnet` komennolla
käännettyä `ConceptsServer.dll` polkua argumenttina. Käytä käännettyä DLL-tiedostoa
sijasta `dotnet run` , jotta koontituloste ei voi sotkea stdout-virtaa.
Attribuutit kuvaavat työkalua; .NETin yleinen isäntä rekisteröi sen ja huolehtii
palvelinprosessin sulkemisesta. Tämä .NET-isännöinnin abstraktio ei ole oppitunnissa aiemmin kuvattu tekoälyisäntä.
Tässä kuvattu .NET-isännöinnin abstraktio ei ole oppitunnissa aiemmin kuvattu tekoälyisäntä.
Eksplisiittinen protokollaversio hylkää vanhan alustuksen.

Lähteet: [C# SDK v2.4.0:n pika-aloitusopas](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
ja [protokollaversion valinta](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: nykyaikaiset palvelinominaisuudet

Java-SDK erottaa nykyaikaisen protokollan osiin
`io.modelcontextprotocol.modern`. Työkaluominaisuus tarjoaa sekä luettelointitoiminnon
että nimellä haun; siirtotapa palvelee protokollaa ilman alustusvaiheen
kättelyä.

Luo JDK 25:llä ja Mavenilla tyhjä projektihakemisto ja sijoita sinne tämä
`pom.xml` tiedosto:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Luo `src/main/java` hakemistot projektin sisään ja tallenna tämä nimellä
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Käännä luokka ja kopioi sen ajonaikaiset riippuvuudet:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Määritä asiakas käynnistämään `java` argumenteilla `-cp`,
`target/classes;target/dependency/*`ja `AddServer`, käyttäen projektin
hakemistoa työhakemistona. Käytä Linuxissa ja macOS:ssä erotinmerkkiä `:` luokan polun erottimen
`;` sijasta. Ominaisuus validoi argumentit ennen kuin
käsittelijä suoritetaan. Pidä prosessi käynnissä komennolla `start().block()` stdin-virran sulkeutumiseen asti.

Käytä Java-projektia, joka perustuu kehykseen, sekä koontiohjeita varten
[ensimmäisen palvelimen Java-ratkaisua](../03-GettingStarted/01-first-server/solution/java/README.md).
Lähteet: [modernin stdio-palvelimen testikiinnite](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
ja [validoitu työkaluominaisuus](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: tyyppivihjeet ja koristelijat

Käytä Python 3.13.17:ää ja virallista `mcp` pakettia, älä erillistä
kolmannen osapuolen `fastmcp` pakettia:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Suorita asennuskomento uudehkolla pip-versiolla, joka tukee `--python`toimintoa, tai
ota käyttöympäristö `.venv` käyttöön ja suorita `python -m pip install "mcp==2.3.0"`.
Tallenna tämä nimellä `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Määritä asiakas käynnistämään virtuaaliympäristön Python-tulkki
käyttäen absoluuttista `server.py` polkua. Tyyppivihjeet muodostavat argumenttiskeeman;
koristelija rekisteröi funktion. Tämä palvelin tukee nykyaikaisia pyyntöjä;
SDK tukee myös vanhoja asiakkaita, joten määritä asiakkaasi käyttämään nimenomaisesti
`2026-07-28` tätä oppituntia tarkistaessasi.

Lähde: [Python SDK v2.3.0:n minimaalinen palvelin](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
ja [palvelimen toteutus](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: skeemat ja palvelintehdas

Käytä Node.js 26.14.0:aa. Asenna tyhjässä hakemistossa modulaarinen palvelinpaketti
ja Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Tallenna tämä nimellä `server.mjs` (tiedostopääte `.mjs` ottaa käyttöön ES-moduulit):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Määritä asiakkaasi käynnistämään `node` käyttäen absoluuttista `server.mjs` polkua.
`registerTool` liittää validoidun skeeman sen toteutukseen.
`serveStdio` valitsee nykyaikaisen palvelutoiminnan; palvelimen yhdistäminen suoraan
`StdioServerTransport` on tässä SDK:ssa vanha tapa, vaikka versio olisi
määritetty. `legacy: "reject"` estää tahattoman siirtymisen vanhaan toimintatapaan.

Lähteet: [TypeScript SDK v2.4.0:n rekisteröintiesimerkit](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
ja [moderni stdio-aloituspiste](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Kokeile samaa toimintoa eri kielillä

Jos olet jo määrittänyt modernin asiakkaan, lähetä `server/discover`ja sitten `tools/list`ja kutsu `add`
parametrilla `{"a": 2, "b": 3}`. Tuloksen pitäisi vastata `5`. SDK:t voivat kääriä
primitiivisen tuloksen eri tavoin, joten tarkista `content` ja tarvittaessa
`structuredContent` sen sijaan, että olettaisit kaikkien SDK:iden palauttavan identtistä tekstiä.
Lähetä myös ei-numeerinen argumentti ja varmista, että se epäonnistuu sen sijaan, että tuottaisi
onnistuneen summan. Tarkista tuettujen versioiden luettelo ja varsinaisen pyynnön
metatiedot: pelkkä käynnissä oleva prosessi ei todista, mitä protokollaa se palvelee.

Kaikki neljä sisäistä palvelinta käyttävät stdio-yhteyttä ja odottavat asiakkaan syötettä; niiden suorittaminen
tavallisessa päätteessä ei tulosta keskusteluvastausta. Pidä stdout varattuna yksinomaan
MCP-viesteille ja käytä stderr-tulostetta diagnostiikkaan. Jos asiakas ei pysty käynnistämään
palvelinta, tarkista suoritettava tiedosto ja komentosarjan tai DLL-tiedoston absoluuttinen polku, sen työhakemisto
ja asennetun SDK:n versio. Jos palveluiden luettelointi epäonnistuu, tarkista, että
asiakas käyttää `2026-07-28` vanhemman alustusmenettelyn sijaan.
Tarkista palvelimen stderr-tuloste sen sijaan, että olettaisit käynnissä olevan prosessin
vastaavan. Ohjattu asiakas löytyy
[asiakasoppitunnilta](../03-GettingStarted/02-client/README.md).

## Tietoturva ja valtuutus

MCP sisältää useita sisäänrakennettuja käsitteitä ja mekanismeja tietoturvan ja valtuutuksen hallintaan koko protokollassa:

1. **Työkalujen käyttöoikeuksien hallinta**:  
  Asiakkaat voivat määrittää, mitä työkaluja malli saa käyttää kussakin pyynnössä tai työnkulussa.
  Tämä vähentää mallin tahatonta altistumista työkaluille, mutta ei ole palvelinpuolen käyttöoikeuksien
  hallintaa. Palvelimen on valtuutettava kutsuja itsenäisesti jokaisessa pyynnössä.

2. **Todennus**:  
  Suojatut etäpalvelimet noudattavat MCP:n OAuth-valtuutusmääritystä.
  Vahvista bearer-tunnukset tarkoitetulle resurssille ja erota toisistaan
  todennus (kuka kutsun tekee) ja valtuutus (mitä hän saa tehdä).

3. **Validointi**:  
  Kukin työkalu määrittää odotetut tyypit ja rajoitteet, ja palvelimen on validoitava
  argumentit ennen suorittamista. Skeeman validointi ei yksin estä injektioita:
  käytä parametrisoituja tietokantakyselyitä, turvallisia aliprosessirajapintoja ja selkeitä polkujen
  rajoja toteutuksessa.

4. **Nopeusrajoitus**:  
  Väärinkäytön estämiseksi ja palvelinresurssien tasapuolisen käytön varmistamiseksi MCP-palvelimet voivat
  rajoittaa työkalukutsujen ja resurssien käytön nopeutta. Rajoituksia voidaan
  soveltaa käyttäjä-, tunniste-, toiminto- tai globaalilla tasolla.

Yhdistämällä nämä mekanismit MCP tarjoaa turvallisen perustan kielimallien integroimiseksi ulkoisiin työkaluihin ja tietolähteisiin sekä antaa käyttäjille ja kehittäjille tarkkarajaisen hallinnan käyttöoikeuksiin ja käyttöön.

## Protokollaviestit ja viestintävirta

MCP-viestinnässä käytetään rakenteisia **JSON-RPC 2.0 -** viestejä selkeän ja luotettavan vuorovaikutuksen mahdollistamiseksi isäntien, asiakkaiden ja palvelinten välillä. Protokolla määrittää erityiset viestimallit eri toimintotyypeille:

### Keskeiset viestityypit

#### Pyyntöjen metatiedot ja palveluiden luettelointi

- **Pyyntökohtaiset metatiedot**: Jokainen `2026-07-28` pyyntö on itsenäinen kokonaisuus.
  Protokollaversio ja asiakkaan ominaisuudet kohdassa `_meta` ovat pakollisia. Asiakkaan
  identiteetti (`clientInfo`) on SUOSITUS: tämän kurssin esimerkit lähettävät sen
  käytäntönä ja hyväksyvät pyynnöt ilman sitä. Kaikki kolme ovat asiakkaan itsensä ilmoittamia
  väitteitä, eivät todennusta; älä koskaan valtuuta pyyntöä niiden perusteella.
  Kohta `identity-is-optional` vaiheessa
  [3.17 olevan johdonsiirtolitteroinnin](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  testaa tämän.
- **`server/discover` Pyyntö**: Hakee tuetut protokollaversiot, palvelimen
  identiteetin, ominaisuudet ja laajennukset, kun asiakas tarvitsee niitä.
- **Streamable HTTP -otsakkeet**: HTTP-pyynnöt sisältävät `MCP-Protocol-Version` sekä
  `Mcp-Method`; `tools/call`, `resources/read`, ja niissä on myös `prompts/get` —
  `Mcp-Name`, joka vastaa rungon `name` tai resurssin `uri`arvoa. Protokollaotsakkeen
  on vastattava rungon versiometatietoja.

Protokollan aiempien versioiden `initialize`/`notifications/initialized` kättely ja protokollatason istuntotunnukset eivät kuulu
MCP:hen `2026-07-28`.

#### Palveluiden luettelointiviestit

- **`tools/list` Pyyntö**: Selvittää palvelimelta saatavilla olevat työkalut
- **`resources/list` Pyyntö**: Luettelee saatavilla olevat resurssit (tietolähteet)
- **`prompts/list` Pyyntö**: Hakee saatavilla olevat kehotesapluunat

#### Suoritusviestit

- **`tools/call` Pyyntö**: Suorittaa määritetyn työkalun annetuilla parametreilla
- **`resources/read` Pyyntö**: Hakee tietyn resurssin sisällön
- **`prompts/get` Pyyntö**: Hakee kehotemallin valinnaisilla parametreilla

#### Asiakkaan puolelta pyydettävät syötteet

- **`elicitation/create`**: Palvelin pyytää käyttäjältä syötettä asiakkaan
  käyttöliittymän kautta asiakkaan pyyntöä käsitellessään.
- **`sampling/createMessage`**: Vanhentunut palvelimen pyyntö LLM-täydennystä varten.
- **`roots/list`**: Vanhentunut palvelimen pyyntö asiakkaan tiedostojärjestelmän juurihakemistoja varten.

Protokollaversiossa `2026-07-28`, palvelimen asiakkaalle tekemät syötepyynnöt käyttävät usean edestakaisen viestin
`InputRequiredResult` mallia sen sijaan, että ne tukeutuisivat pysyvään istuntoon.

#### Ilmoitusviestit

Muutosilmoitukset edellyttävät tuettua `subscriptions/listen` pyyntöä, jossa on
vastaava valinnainen suodatin, sekä kuittausta. Niitä ei lähetetä
kaikille yhteydessä oleville asiakkaille:

- **`notifications/tools/list_changed`**: Palvelin ilmoittaa asiakkaalle työkalujen muutoksista
- **`notifications/resources/list_changed`**: Palvelin ilmoittaa asiakkaalle resurssien muutoksista  
- **`notifications/prompts/list_changed`**: Palvelin ilmoittaa asiakkaalle kehotteiden muutoksista

Pyyntökohtainen `notifications/progress` edellyttää asiakkaalta edistymistunnistetta ja pysyy sidottuna
alkuperäiseen pyyntöönsä, ei muutostilausvirtaan. Valmiit välimuistiin tallennettavat palveluiden luettelointi-, luettelo- ja
resurssinlukutulokset
edellyttävät `ttlMs` ja `cacheScope`-tietoja; käytä ilmoitettua
tuoreusaikaa ja eristä yksityiset välimuistit valtuutuskontekstin, ei pelkän
käyttäjän perusteella. Älä välimuistita MRTR-välituloksia tai uudelleenyritysten tuloksia, jos niissä on
`inputResponses` tai `requestState`-arvo. Katso
[tilaukset](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
ja [välimuistitus](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Viestin rakenne

Kaikki MCP-viestit noudattavat JSON-RPC 2.0 -muotoa ja sisältävät:

- **Pyyntöviestit**: Sisältävät `id` ja `method`; modernit MCP-pyynnöt edellyttävät myös `params._meta`, vaikka JSON-RPC:n perusmääritys tekee siitä `params` valinnaisen
- **Vastausviestit**: Sisältävät `id` sekä joko `result` tai `error`  
- **Ilmoitusviestit**: Sisältävät `method` ja valinnaisen `params` (arvon; `id` vastausta ei odoteta)

Myös onnistuneissa tulosobjekteissa on oltava `resultType`: `"complete"` lopullista
tulosta varten tai `"input_required"` MRTR-välitulosta varten. Puuttuvaa
`resultType` arvoa käsitellään `"complete"` vain, jos sen lähettää vanhemman protokollaversion palvelin
; vuoden 2026-07-28 palvelimen ON LÄHETETTÄVÄ se. Asiakkaan ON käsiteltävä
`resultType` arvoa, jota se ei tunnista, virheellisenä. Protokollavirheissä
käytetään JSON-RPC:n `error`arvoa; työkalun suoritusvirhe voi sen sijaan olla valmistunut
työkalutulos, jossa on `isError: true`-arvo. Älä käsittele kumpaakaan onnistuneena tulosteena.

Tämä rakenteinen viestintä varmistaa luotettavan, jäljitettävän ja laajennettavan vuorovaikutuksen sekä tukee edistyneitä käyttötapauksia, kuten reaaliaikaisia päivityksiä, työkalujen ketjuttamista ja vankkaa virheenkäsittelyä.

### Tasks-laajennus

MCP:ssä `2026-07-28`Tasks on virallinen laajennus, ei kokeellinen
ydinominaisuus. Se käyttää uudistettua `tasks/get`, `tasks/update`elinkaarta, ja
`tasks/cancel` poistettiin. Kokeellinen `tasks/list` Tasks-rajapinta ei ole taaksepäin yhteensopiva tämän laajennuksen kanssa. Katso
`2025-11-25` MCP:n muutokset: vuoden 2026-07-28 määritys
[Mikä muuttui MCP:ssä: vuoden 2026-07-28 määritys](./mcp-2026-07-28.md).

**Tasks** tarjoaa pysyviä suorituskuoria lykättyjen tulosten noutamiseen ja
tilan seurantaan:

- **Pitkäkestoiset toiminnot**: Seuraa raskaita laskutoimituksia, työnkulkujen automatisointia ja eräkäsittelyä
- **Lykätyt tulokset**: Tarkista tehtävän tila ja hae tulokset toimintojen valmistuttua
- **Tilan seuranta**: Seuraa tehtävän edistymistä määriteltyjen elinkaaritilojen avulla
- **Monivaiheiset toiminnot**: Tue monimutkaisia työnkulkuja, jotka kattavat useita vuorovaikutuksia

Tasks käärii tavalliset MCP-pyynnöt, jotta toimintoja, jotka eivät valmistu heti, voidaan suorittaa asynkronisesti.

## Keskeiset huomiot

- **Arkkitehtuuri**: MCP käyttää asiakas-palvelin-arkkitehtuuria, jossa isännät hallitsevat useita asiakasyhteyksiä palvelimiin
- **Osapuolet**: Ekosysteemiin kuuluvat isännät (tekoälysovellukset), asiakkaat (protokollayhdyskäytävät)ja palvelimet (ominaisuuksien tarjoajat)
- **Siirtomekanismit**: Viestintä tukee stdio-yhteyttä (paikallista) ja Streamable
  HTTP-yhteyttä (etäkäyttöä varten); `2026-07-28` poistaa erillisen GET-tapahtumavirran
- **Keskeiset primitiivit**: Palvelimet tarjoavat työkaluja (suoritettavia funktioita), resursseja (tietolähteitä)ja kehotteita (malleja)
- **Asiakasprimitiivit**: Elicitation mahdollistaa käyttäjän syötteen, kun taas Sampling ja
  Roots säilytetään vain vanhentuneina yhteensopivuusominaisuuksina
- **Laajennukset**: Virallinen Tasks-laajennus tarjoaa pysyvän suorituksen
  pitkäkestoisten toimintojen suorituskuorina
- **Protokollan perusta**: Perustuu JSON-RPC 2.0:aan ja päivämääräpohjaiseen versiointiin
  (nykyinen: `2026-07-28`)
- **Reaaliaikaiset ominaisuudet**: Tukee valinnaisia muutosilmoitustilauksia ja pyyntökohtaisia edistymisilmoituksia
- **Tietoturva etusijalla**: Käyttäjän nimenomainen suostumus, tietosuojan turvaaminen ja turvallinen siirtoyhteys ovat keskeisiä vaatimuksia

## Harjoitus

Harjoittele asentamatta mitään:

1. Käyttäjä pyytää avustajaa laskemaan yhteen luvut 2 ja 3. Tunnista tässä tilanteessa isäntä, asiakas, palvelin,
   työkalu, syöte ja tulos.
2. Nimeä yksi toimenpide, jonka isännän pitäisi tehdä ennen merkityksellistä työkalukutsua.
3. Suunnittele alallasi hyödyllinen työkalu. Kirjoita sen nimi, syöteparametrit,
   odotettu tuloste ja tilanne, jossa malli voisi ehdottaa sitä.

**Tarkista vastauksesi:** Avustajasovellus on isäntä, sen MCP-komponentti
on asiakas ja laskinohjelma palvelin. Sen `add` työkalu
vastaanottaa `2` ja `3` ja palauttaa `5`. Isännän pitäisi näyttää toiminto ja pyytää
vahvistus, kun se on arkaluonteinen tai merkityksellinen; palvelimen on silti
valtuutettava pyyntö. Oman työkalusi vastaus voi vaihdella.

---

## Seuraavaksi

Jatka tutustumalla [vuoden 2026-07-28 versioon](./mcp-2026-07-28.md) ymmärtääksesi
nykyisen pyyntömallin ja tunnistaaksesi vanhemmat esimerkit. Rakenna sen jälkeen
[ensimmäinen palvelimesi](../03-GettingStarted/01-first-server/README.md).
[Tietoturvaoppitunti](../02-Security/README.md) jatkaa johdannon käytännönläheistä oppimispolkua
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->