# AGENTS.md

## Projektin yleiskuva

**MCP aloittelijoille** on avoimen lähdekoodin opetussuunnitelma Model Context Protocolin oppimiseen (MCP) – standardoitu kehys tekoälymallien ja asiakassovellusten väliseen vuorovaikutukseen. Tämä repositorio tarjoaa kattavia oppimateriaaleja ja käytännön koodiesimerkkejä useilla ohjelmointikielillä.

### Keskeiset teknologiat

- **Ohjelmointikielet**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Kehykset ja SDK:t**: 
  - Modulaarinen MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, aiemmin FastMCP) Pythonille
  - LangChain4j (Java)
- **Tietokannat**: PostgreSQL ja pgvector-laajennus
- **Pilvialustat**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Koontityökalut**: npm, Maven, pip, Cargo
- **Dokumentaatio**: Markdown ja automatisoitu monikielinen käännös (yli 48 kieltä)

### Arkkitehtuuri

- **13 opetusmoduulia (00-12)**: Etenevä oppimispolku perusteista edistyneisiin aiheisiin
- **Käytännön harjoitukset**: Käytännön tehtäviä ja täydellinen ratkaisukoodi useilla kielillä
- **Esimerkkiprojektit**: Toimivia MCP-palvelin- ja asiakastoteutuksia
- **Käännösjärjestelmä**: Automatisoitu GitHub Actions -työnkulku monikielistä tukea varten
- **Kuvatiedostot**: Keskitetty kuvahakemisto käännettyine versioineen

## Nykyiset MCP-versiot

Tarkistettu **2026-12-04 (UTC)** alla olevista virallisista lähteistä. Nämä ovat
siirtymisen kohdeversioita, eivät väite siitä, että kaikki esimerkit olisi jo siirretty.
Määrittelyn aloitussivu ja koko julkaistujen versioiden historia
määrittävät uusimmaksi vakaaksi versioksi **2026-07-28** . Älä kohdista toteutusta
luonnokseen tai julkaisuehdokkaaseen.

| Komponentti | Kohdeversio | Protokollatuki tai ajonaikainen käytäntö | Virallinen lähde |
|---|---|---|---|
| MCP-määrittely | `2026-07-28` | Nykyinen vakaa versio | [Määrittely](https://modelcontextprotocol.io/specification/2026-07-28), [julkaisut](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Käytä nykyistä `MCPServer` API:a ja varmista kohdeprotokolla | [Julkaisu](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Käytä modulaarisia asiakas-, palvelin- ja ydinkirjastoja; älä käytä vanhaa sovitinta uusissa esimerkeissä | [Julkaisu](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScriptin Node-sovitin | `2.1.2` | Sovittimilla on oma versiointijärjestyksensä | [SDK-pakettien versiot](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Varmista nykyaikainen etsintä ja pyyntökohtainen neuvottelu, älä pelkkää pakettiversiota; versio 2.4.1 (2026-12-04) korjaa annotaatiot sisältävän sisällön sarjallistamisen, kirjoittaa käyttäjän määrittämät ominaisuudet null-arvoisina ja korjaa näytteenotossa tapahtuvan kaksinkertaisen base64-koodauksen; Tasks-laajennus on erillinen `ModelContextProtocol.Extensions.Tasks` 2.4.1-paketti (täsmällisen version riippuvuus) | [Julkaisu](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Käytä `io.modelcontextprotocol.modern`; vanha API ei ole tavoite | [Julkaisu](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Valitse `MODERN` nimenomaisesti; vanha oletusarvo ei osoita vaatimustenmukaisuutta | [Julkaisu](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Varmista kohdeprotokollan toiminta API:n siirron jälkeen | [Julkaisu](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, jos korvaava toteutus tarvitsee Go-kieltä | `1.9.0` | Tukee kohdeversiota; älä lisää uutta kieltä ilman oppituntikohtaista perustetta | [Julkaisu](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Käytä tätä vakaata versiota, älä vanhempaa pakettivaraston oletusversiota | [Julkaisu](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Ylemmän tason vaatimustenmukaisuustestisarja | `0.2.0-alpha.12` (sitoumus `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Kiinnitetty kohteessa [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); odotetut virheet on kirjattu vertailutuloksiin kohteessa [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Kyseessä on ennakkoversio: npm:n `latest` tunniste (`0.1.16`) on vanhempi kuin `2026-07-28` eikä sille ole määritetty vaatimuksia. Kiinnitä versio uudelleen vakaaseen julkaisuun, kun sellainen kattaa `2026-07-28` | [Vaatimustenmukaisuusrepositorio](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Tarkistettu uusin LTS-julkaisu; käytä samaa kohdeversiota esimerkkiohjeissa ja CI:ssä | [Julkaisuhakemisto](https://nodejs.org/dist/index.json) |
| .NET SDK / ajonaikainen ympäristö | `10.0.404` / `10.0.15` | Nykyinen aktiivinen LTS-kanava; kohdista versioon `net10.0` | [Julkaisun metatiedot](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Uusin LTS-Java-versioperhe on 25 | [LTS-versioperheet](https://api.adoptium.net/v3/info/available_releases), [julkaisu](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Tuettu CPython-julkaisu, joka on valittu esimerkkien toistettavaa validointia varten; tämä ei tarkoita, että 3.13 olisi uusin aliversio | [Windows-julkaisut](https://www.python.org/downloads/windows/), [julkaisu](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Nykyinen vakaa kääntäjä tarkistettu | [Vakaan kanavan luettelo](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Jokaisessa nykyisessä oppitunnissa ja esimerkin README-tiedostossa on ilmoitettava:

> Tämä oppitunti on tarkoitettu [MCP-määrittelyn versiolle 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä [version muutoslokia](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
siirtymisen tarkistuslistana. Pelkkä SDK:n päivitys ei riitä: testaa
`server/discover`, pyynnön metatiedot, `resultType`, versiovirheet ja kaikki
esimerkin tarjoamat ominaisuudet. Päivitä tai korvaa esimerkit sen sijaan, että esittäisit
vanhan protokollan toiminnan nykyisenä. Pidä väistämättömät esteet näkyvissä ja
merkitse suorittamattomat tarkistukset **VARMENTAMATTOMIKSI** ja ilmoita syy.

Onnistunut kutsu MCP Inspectorissa, pakettien onnistunut palautus ja
ylemmän tason vaatimustenmukaisuustestitapauksen läpäisy vastaavat kolmeen eri kysymykseen: ”vastaako tämä
vertaisosapuoli tähän kutsuun?”, ”ratkeavatko nämä paketit?” ja ”täyttääkö tämä
toteutus tämän testitapauksen tarkistukset?”. Älä esitä yhtä niistä näyttönä
toisesta.

**Tarkastushistoria:** Aiemmat päivätyt tarkastukset ja puuteanalyysit säilytetään historiassa
jäljitettävyyden vuoksi. Jos uudempi tarkastus tai tämä taulukko on ristiriidassa vanhemman
kanssa, uudempi päivätty lähde syrjäyttää sen. Kerro tämä nimenomaisesti, kun päivität
sivua, jossa viitataan vanhempaan tarkastukseen, äläkä poista aiempaa merkintää.

## Asennuskomennot

Tämä repositorio keskittyy dokumentaatioon. Suurin osa asennuksesta tehdään yksittäisten esimerkkiprojektien ja harjoitusten sisällä.

### Repositorion asennus

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Esimerkkiprojektien käyttäminen

Esimerkkiprojektit sijaitsevat seuraavissa hakemistoissa:
- `03-GettingStarted/samples/` - Kielikohtaiset esimerkit
- `03-GettingStarted/01-first-server/solution/` - Ensimmäiset palvelintoteutukset
- `03-GettingStarted/02-client/solution/` - Asiakastoteutukset
- `11-MCPServerHandsOnLabs/` - Kattavat tietokantaintegraation harjoitukset

Jokaisessa esimerkkiprojektissa on omat asennusohjeet:

#### TypeScript- ja/JavaScript-projektit
```bash
cd <project-directory>
npm install
npm start
```

#### Python-projektit
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java-projektit
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Kehitystyönkulku

### MCP 7-28 -valmius

#### Repositorion valmiuden tarkistuslista

- [x] **Uusien osallistujien selkeä perehdytys**: Tässä tiedostossa määritellään repositorion tarkoitus,
  rakenne, osallistumissäännöt ja esimerkkien asennuspolut.
- [x] **Koonti-,/testaus- ja/lint-komennot täsmällisine lippuineen**:
  - Repositorion dokumentaation lint-tarkistus:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Repositorion dokumentaation linkkien mallien tarkistus:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - TypeScript-esimerkkien validointi:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Python-esimerkkien validointi:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Java-esimerkkien validointi:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Yksi realistinen työnkulku, josta voi tehdä MCP-työkalun**:
  `validate_curriculum_change`
- [x] **Syötteet ja/tulosteet on määritelty selkeästi** (katso alla oleva määrittely).
- [x] **Käyttöoikeudet ja virhetilanteet on dokumentoitu** (katso alla oleva määrittely).
- [x] **CI-testattavuus on määritelty selkeästi** (deterministiset komennot, selkeät
  palautuskoodit ja koneellisesti luettavat tulosteet).

#### Ehdokas MCP-työkalun työnkuluksi: `validate_curriculum_change`

##### Tavoite

Validoi opetussuunnitelman dokumentaatiomuutokset ja edustavan esimerkkikoodin
toimivuus ennen yhdistämistä.

##### Syötteet

- `changed_paths: string[]` (pakollinen) - PR:ssä muuttuneet suhteelliset polut.
- `run_docs_lint: boolean` (oletusarvo `true`)
- `run_links_audit: boolean` (oletusarvo `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (oletusarvo on kaikki `false`)

##### Tulosteet

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Käyttöoikeudet

- Työtilan tiedostojen lukeminen ja työkalun luomien artefaktien kirjoittaminen (esim. lint-
  raportit ja testilokit) vain; ei kirjoituksia kohteeseen `translations/` tai
  `translated_images/`.
- Paikallisten komentotulkkikomentojen suorittaminen.
- Verkon käyttö vain pakettien palautusta varten on valinnaista (`npm ci`,
  `python -m pip install`, `mvn` riippuvuuksien ratkaisua).
- Ei oikeutta työntää muutoksia, yhdistää muutoksia tai muokata kohteita `translations/` tai
  `translated_images/`.

##### Virhetilanteet

- `E_NO_INPUT_PATHS`: `changed_paths` tyhjä.
- `E_INVALID_PATH`: syötepolku poistuu repositorion juuresta.
- `E_LINT_FAILED`: Markdown-lint-komento palauttaa nollasta poikkeavan koodin.
- `E_LINK_AUDIT_FAILED`: linkkien tarkistuskomento palauttaa nollasta poikkeavan koodin.
- `E_SAMPLE_TEST_FAILED`: esimerkin testin/koonti palauttaa nollasta poikkeavan koodin.
- `E_TIMEOUT`: komento ylitti määritetyn aikarajan.

##### Suositeltu CI-sopimus

Määritä validointia automatisoiva CI-työ, joka:

- Käynnistyy, kun pull request koskee kohdetta `*.md`, esimerkkikoodia tai tätä tiedostoa.
- Suorittaa yllä luetellut täsmälliset komennot.
- Säilyttää lokit artefakteina.
- Epäonnistuu, jos jonkin komennon palautuskoodi on nollasta poikkeava.

#### Jos julkaiset MCP-palvelimen tästä repositoriosta

- [ ] Lue MCP:n lopullinen `2026-07-28` muutosloki:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Varmista, että valittu SDK-julkaisu tukee MCP:tä `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Poista istuntoon ja kättelyyn liittyvät oletukset; käsittele jokaista pyyntöä
  itsenäisenä:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Lähetä `Mcp-Method` ja `Mcp-Name` otsakkeet raakamuotoisille HTTP-pyynnöille:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Palauta Invalid Params (`-32602`) jos resurssi puuttuu.
- [ ] Siirrä vanhentuneet Roots-, Sampling-, Logging- ja Dynamic Client
  Registration -toiminnot:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Käytä Tasks-laajennusta aiemman kokeellisen ydinsovellusliittymän sijaan:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Tarkista OAuthin ja OpenID Connectin kovennuksen valtuutuskäytännöt:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Dokumentaation rakenne

- **Moduulit 00–12**: Opetussuunnitelman ydinsisältö järjestyksessä (moduuli 12 on `12-tooling`)
- **käännökset/**: Kielikohtaiset versiot (luodaan automaattisesti, älä muokkaa suoraan)
- **translated_images/**: Kuvien lokalisoidut versiot (luodaan automaattisesti)
- **images/**: Lähdekuvat ja kaaviot

### Dokumentaatiomuutosten tekeminen

1. Muokkaa vain juuren moduulihakemistojen englanninkielisiä Markdown-tiedostoja (00-12)
2. Päivitä kuvat hakemistossa `images/` tarvittaessa
3. co-op-translator GitHub Action luo käännökset automaattisesti
4. Käännökset luodaan uudelleen, kun muutokset työnnetään main-haaraan

### Käännösten käsittely

- **Automaattinen käännös**: GitHub Actions -työnkulku käsittelee kaikki käännökset
- **ÄLÄ muokkaa käsin** hakemiston `translations/` tiedostoja
- Käännösten metatiedot on upotettu kuhunkin käännettyyn tiedostoon
- Tuetut kielet: yli 48 kieltä, mukaan lukien arabia, kiina, ranska, saksa, hindi, japani, korea, portugali, venäjä, espanja ja monet muut

## Testausohjeet

### Dokumentaation validointi

Koska kyseessä on ensisijaisesti dokumentaatiorepositorio, testauksessa keskitytään seuraaviin:

1. **Linkkien mallien tarkistus**: Luettele Markdown-linkit tarkistusta varten

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Koodiesimerkkien validointi**: Varmista, että koodiesimerkit kääntyvät/ja suorita

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown-linttaus**: Tarkista muotoilun yhdenmukaisuus

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Esimerkkiprojektien testaus

Jokaisella kielikohtaisella esimerkillä on oma testausmenetelmänsä:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## Koodityyliohjeet

### Dokumentaation tyyli

- Käytä selkeää ja aloittelijaystävällistä kieltä
- Sisällytä tarvittaessa koodiesimerkkejä useilla kielillä
- Noudata Markdownin parhaita käytäntöjä:
  - Käytä ATX-tyylisiä otsikoita (`#` syntaksia)
  - Käytä koodilohkoja, joissa on kielitunnisteet
  - Lisää kuville kuvaavat vaihtoehtoiset tekstit
  - Pidä rivien pituudet kohtuullisina (ei tiukkaa rajaa, mutta käytä harkintaa)

### Koodiesimerkkien tyyli

#### TypeScript/JavaScript
- Käytä ES-moduuleja (`import`/`export`)
- Noudata TypeScriptin strict mode -käytäntöjä
- Lisää tyyppimääritykset
- Kohdista ES2022:een

#### Python
- Noudata PEP 8 -tyyliohjeita
- Käytä tyyppivihjeitä tarvittaessa
- Lisää funktioille ja luokille docstring-kuvaukset
- Käytä Pythonin moderneja ominaisuuksia (3.10+, vähimmäisversio, jota tukee `mcp` SDK)

#### Java
- Noudata Spring Boot -käytäntöjä
- Käytä Java 21:n ominaisuuksia
- Noudata Maven-projektien vakiomuotoista rakennetta
- Lisää Javadoc-kommentteja

### Tiedostojen järjestely

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## Koonti ja käyttöönotto

### Dokumentaation käyttöönotto

Repositoriossa käytetään dokumentaation isännöintiin GitHub Pagesia tai vastaavaa palvelua (tarvittaessa). Päähaaraan tehdyt muutokset käynnistävät:

1. Käännöstyönkulun (`.github/workflows/co-op-translator.yml`)
2. Kaikkien englanninkielisten Markdown-tiedostojen automaattisen kääntämisen
3. Kuvien lokalisoinnin tarpeen mukaan

### Koontiprosessia ei tarvita

Tämä repositorio sisältää pääasiassa Markdown-dokumentaatiota. Opetussuunnitelman ydinsisältö ei vaadi käännös- tai koontivaihetta.

### Esimerkkiprojektien käyttöönotto

Yksittäisillä esimerkkiprojekteilla voi olla käyttöönotto-ohjeita:
- Katso `03-GettingStarted/09-deployment/` MCP-palvelimen käyttöönotto-ohjeet
- Azure Container Apps -käyttöönottoesimerkkejä kohteessa `11-MCPServerHandsOnLabs/`

## Osallistumisohjeet

### Pull request -prosessi

1. **Forkkaa ja kloonaa**: Forkkaa repositorio ja kloonaa fork paikallisesti
2. **Luo haara**: Käytä kuvaavia haarojen nimiä (esim. `fix/typo-module-3`, `add/python-example`)
3. **Tee muutokset**: Muokkaa vain englanninkielisiä Markdown-tiedostoja (ei käännöksiä)
4. **Testaa paikallisesti**: Varmista, että Markdown renderöityy oikein
5. **Lähetä pull request**: Käytä selkeitä pull request -otsikoita ja kuvauksia
6. **CLA**: Allekirjoita Microsoft Contributor License Agreement pyydettäessä

### Pull request -otsikkomuoto

Käytä selkeitä ja kuvaavia otsikoita:
- `[Module XX] Brief description` moduulikohtaisille muutoksille
- `[Samples] Description` esimerkkikoodin muutoksille
- `[Docs] Description` yleisille dokumentaation päivityksille

### Mitä kannattaa tehdä

- Dokumentaation tai koodiesimerkkien virheiden korjaaminen
- Uusien koodiesimerkkien lisääminen muilla kielillä
- Olemassa olevan sisällön selventäminen ja parantaminen
- Uusien tapaustutkimusten tai käytännön esimerkkien lisääminen
- Epäselvää tai virheellistä sisältöä koskevien ongelmaraporttien tekeminen

### Mitä ei pidä tehdä

- Älä muokkaa suoraan tiedostoja hakemistossa `translations/` hakemistossa
- Älä muokkaa `translated_images/` hakemistoa
- Älä lisää suuria binääritiedostoja keskustelematta ensin
- Älä muuta käännöstyönkulun tiedostoja koordinoimatta muutosta

## Lisätietoja

### Repositorion ylläpito

- **Muutosloki**: Kaikki merkittävät muutokset dokumentoidaan tiedostossa `changelog.md`
- **Opinto-opas**: Käytä `study_guide.md` opetussuunnitelman yleiskatsauksen navigointiin
- **Ongelmaraporttien mallit**: Käytä GitHubin ongelmamalleja virheraportteihin ja ominaisuuspyyntöihin
- **Toimintaohjeet**: Kaikkien osallistujien on noudatettava Microsoftin avoimen lähdekoodin toimintaohjeita

### Oppimispolku

Käy moduulit läpi järjestyksessä (00-12) parhaan oppimistuloksen saavuttamiseksi:
1. **00-02**: Perusteet (Johdanto, keskeiset käsitteet, tietoturva)
2. **03**: Aloittaminen käytännön toteutuksen parissa
3. **04-05**: Käytännön toteutus ja edistyneet aiheet
4. **06-10**: Yhteisö, parhaat käytännöt ja todelliset käyttökohteet
5. **11**: Kattavat tietokantaintegraation harjoitukset (13 peräkkäistä harjoitusta)
6. **12**: MCP-kehityksen työkalut

### Tukiresurssit

- **Dokumentaatio**: https://modelcontextprotocol.io/
- **Määrittely**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Yhteisö ja keskustelu**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Aiheeseen liittyvät kurssit**: Katso README.md-tiedostosta muut Microsoftin oppimispolut

### Yleisiä vianmääritysohjeita

**K: Käännöstarkistus hylkää pull requestini**
V: Varmista, että muokkasit vain englanninkielisiä Markdown-tiedostoja juurihakemiston moduulihakemistoissa, et käännettyjä versioita.

**K: Miten lisään uuden kielen?**
V: Kielitukea hallitaan co-op-translator-työnkulun kautta. Avaa ongelma uuden kielen lisäämisestä keskustelemista varten.

**K: Koodiesimerkit eivät toimi**
V: Varmista, että olet noudattanut kyseisen esimerkin README-tiedoston asennusohjeita. Tarkista, että riippuvuuksista on asennettu oikeat versiot.

**K: Kuvat eivät näy**
V: Varmista, että kuvapolut ovat suhteellisia ja niissä käytetään kauttaviivoja. Kuvien tulisi olla hakemistossa `images/` tai `translated_images/` lokalisoituja versioita varten.

### Suorituskykyyn liittyviä huomioita

- Käännöstyönkulun suorittaminen voi kestää useita minuutteja
- Suuret kuvat kannattaa optimoida ennen niiden lisäämistä versionhallintaan
- Pidä yksittäiset Markdown-tiedostot rajattuina ja kohtuullisen kokoisina
- Käytä suhteellisia linkkejä, jotta sisältö on helpommin siirrettävissä

### Projektin hallinnointi

Tässä projektissa noudatetaan Microsoftin avoimen lähdekoodin käytäntöjä:
- MIT-lisenssi koodille ja dokumentaatiolle
- Microsoftin avoimen lähdekoodin toimintaohjeet
- Osallistuminen edellyttää CLA-sopimusta
- Tietoturvaongelmat: noudata SECURITY.md-tiedoston ohjeita
- Tuki: katso ohjeresurssit SUPPORT.md-tiedostosta

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->