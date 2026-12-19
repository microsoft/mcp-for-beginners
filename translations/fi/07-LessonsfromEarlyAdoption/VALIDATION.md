# Moduulin 07 validointinäyttö

**Tarkistettu:** 2026-12-03. **Kohde:** englanninkielinen lähde ja uusi paikallinen Python
esimerkin alla `07-LessonsfromEarlyAdoption` vain. Tämä tietue ei vahvista
muita moduuleja, käännettyjä kopioita, ulkoisia palvelimia tai tuotantokäyttöönottoja.

## Tulos

Korvaava Python-palvelin ja asiakasohjelma toimivat virallisen
`mcp==2.3.0` paketin **Yhdeksän integraatiotestiä läpäistiin** palauttamisen jälkeen
lukitut suorat riippuvuudet uuteen ympäristöön. Testeissä käytetään todellisia
stdio-aliprosesseja ja raakoja nykyisiä pyyntöjä, ei jäljiteltyä SDK:ta.

Kolme liiketoimintaskenaariota ovat havainnollistavia. Aiemmin esitettyjä asiakastuloksia
ja vaatimustenmukaisuuteen liittyviä vakuutteluja ei tuettu artikkeleissa esitetyllä näytöllä, ja ne on poistettu.
Todelliset asiakastulokset ovat edelleen **VAHVISTAMATTA**.

## Löydösten ja korvausten näyttö

Alla olevat alkuperäislähteiden linkit on kiinnitetty tarkistettuun lähtöversioon,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`eivät liikkuvaan haaraan.

| Löydös | Alkuperäinen näyttö | Ratkaisu ja näyttö |
| --- | --- | --- |
| 07-01: Lähteettömät käyttäjät ja numeeriset tulokset | [Tukitulos](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) väitetään kustannusten laskeneen 30 % ja yhdenmukaisuuden parantuneen 45 %; [rahoitustulos](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) väitetään käyttöönottojen nopeutuneen 40 %. Lukujen yhteydessä ei esitetä tutkimusta, asiakaskytköstä, aineistoa eikä mittausmenetelmää. | **VAHVISTAMATTA**, ei mitattuja tuloksia. [README.md](README.md) tunnistaa nyt keksityt skenaariot, säilyttää niiden toimialakohtaiset opit ja määrittelee, miten tuloksia voitaisiin mitata. Korvaavia suorituskykylukuja ei esitetä. |
| 07-02: Python-koodikatkelma ei ole suoritettava virallisen SDK:n esimerkki | [Alkuperäiset tuonnit ja käsittelijät](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) käyttävät `modelcontextprotocol.create_server`, `ServerConfig`, ja sovelluksen käsittelijöitä ei ole määritelty. Virallisen SDK:n puhtaassa ympäristössä `find_spec("modelcontextprotocol")` tuotiin `None`; `mcp.server.mcpserver.MCPServer` onnistuneesti. | Korvattu tiedostoilla [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) ja [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), jotka perustuvat [viralliseen rekisteröintiesimerkkiin](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), sekä todellisilla stdio-testeillä. |
| 07-03: Terveydenhuollon katkelmalta ja vaatimustenmukaisuusvakuutukselta puuttuu suoritettava perusta | [Alkuperäinen C# katkelma](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) käyttää `MCPHostClient`, `EncryptionLevel.Medical`, sekä `HIPAACompliantAuthProvider` ilman paketin/projektitoteutusta väittää HIPAA-vaatimustenmukaisuuden olevan täydellinen. | Korvattu suoritetulla synteettisellä terveydenhuollon viitetyökalulla. Kliininen hyödyllisyys ja vaatimustenmukaisuus ovat edelleen **VAHVISTAMATTA**; kliinistä tai oikeudellista arviointia ei tehty. Poistetun katkelman kääntämisestä ei esitetä väitettä. |
| 07-04: Talouskatkelmalta puuttuu suoritettava toteutus | [Alkuperäinen Java-katkelma](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) viittaa `org.mcp`, `SOCCompliantAccessControl`, ja sovelluskohtaisiin tarjoajiin, joille ei ole lähdekoodia tai koontimanifestia. | Korvattu rajatulla desimaaliaritmetiikalla MCP:n kautta. Testit kattavat tunnetun tuloksen, nollan/täydet todennäköisyydet ja palautumisen, enimmäisvastuun, puolen sentin pyöristyksen ja virheellisen syötteen. Vanhan katkelman Java-käännös on **VAHVISTAMATTA**; tässä moduulissa ei ollut täydellistä Java-projektia. |
| 07-05: Rekonstruoidut Playwright- ja Azure-esimerkit eivät ole suoritettavia julkaisijan toteutuksia | [Alkuperäinen selainkoodi](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) käyttää `createServer` kohteesta `modelcontextprotocol`; [Azure-osiossa](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) esitetään hallittu isännöinti ja `mcp.microsoft.com/v1` mukautettu resurssi ilman toteutusta. | Korvattu julkaisijoiden lähdelinkeillä ja konkreettisilla kokeilurajauksilla. [Playwright-lähde](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) ilmoittaa sen varsinaisen paketin. The [Azure-lähde](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) erottaa palvelutyökalut etäisännöinnistä. Kumpaakaan ulkoista toteutusta ei suoritettu. |
| 07-06: Asennusohjeissa on ristiriitaisia paketteja ja vanhentuneita isäntäohjeita | [Alkuperäinen toimittajan opas](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) ohjaa VS Code -määritykset kohteeseen `settings.json`; riveillä 278, 319 ja 338 on vanhoja MarkItDown-, Playwright- ja Dev Box -pakettien nimiä. | [Uudistettu opas](microsoft-mcp-servers.md) linkittää ajantasaisiin isäntäohjeisiin ja kiinnitettyyn julkaisijan näyttöön. Oikeat dokumentoidut tunnisteet ovat Python `markitdown-mcp`, npm `@playwright/mcp`ja hakemistossa lueteltu `@microsoft/devbox-mcp`. Asennus on **VAHVISTAMATTA**; kiinnittämättömät yhden napsautuksen komennot poistettiin sen sijaan, että ne olisi hiljaisesti korvattu. |
| 07-07: Vanha Foundry-komento ei ole nykyisen palvelun ohjeistus | [Alkuperäinen Foundry-asennus](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) asentaa kokeellisen Git-pohjaisen toteutuksen. | Julkaisijan [ilmoituksessa](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) merkitään nämä tiedot nimenomaisesti vanhentuneiksi ja ohjataan lukija etäesikatseluun. Opas säilyttää nyt tämän eron. Esikatselun saatavuus ja protokollatuki ovat edelleen **VAHVISTAMATTA**. |
| 07-08: Ulkoisten palvelinten kuvaukset liioittelevat yhteensopivuutta ja tuloksia | [Alkuperäinen yleiskuvaus](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) väittää todellista vaikutusta ilman mittauksia; [selainanekdootissa](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) väitetään, että luotu testi läpäistiin heti ensimmäisellä ajolla, vaikka suoritettavaa artefaktia ei ole. | Jokaisella ulkoisella integraatiolla on nyt nimenomainen **VAHVISTAMATTA** protokollan/suoritusraja. Lähdekuvaukset eivät ole löytämistuloksia, tietoturvasertifikaatteja eivätkä mitattua tuottavuusnäyttöä. Saatavilla olematon SQL-blogin lähdemaininta ja tukemattomat anekdootit poistettiin. |

Nämä ovat dokumentaatioon ja esimerkkien toistettavuuteen liittyviä löydöksiä. Tämä tietue
ei julkaise yksityisiä haavoittuvuustietoja eikä väitä olevansa kattava
tietoturva-arviointi.

## Lähteet ja versiotarkistukset

Tarkastelun aikana [uusimman määrityksen URL-osoite](https://modelcontextprotocol.io/specification/latest)
uudelleenohjautui kohteeseen `2026-07-28.md` .
[Versioitu muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
määrittelee testeissä käytetyt tilattomat pyynnöt, löytämisen, tulosten metatiedot, välimuistikentät ja
virhekoodien muutokset.

Virallisen Python SDK:n tagi `v2.3.0` selvisi GitHubin Git-viite-API:n kautta
commitiin `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Asennetun paketin versio oli `2.3.0`. Rekisteröinti-, kehote-,
löytämis- ja käyttöönottolähteiden linkit ovat [esimerkin README-tiedostossa](samples/python/README.md).
. Toimialakohtaiset testiaineistot ja kaava ovat alkuperäistä opetusmateriaalia.

Ulkoisten ominaisuuksien kuvaukset tarkistettiin seuraavista julkaisijoiden lähteistä:

| Julkaisijan repositorio | Tarkistettu versio | Lähde |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Hakemisto](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) ja [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Käytöstäpoistoilmoitus](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box-, SQL- ja Microsoft 365 Agents Toolkit -kuvaukset perustuvat
Microsoftin hakemistoon, eivät niiden toteutusten tarkasteluun.
Väitteitä minkään kymmenestä ulkoisesta integraatiosta suorittamisesta ei esitetä.

## Paikallisten tarkistusten toistaminen

Tietovaraston juuresta PowerShellissä:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Kirjatulla ajokerralla virtuaaliympäristö sijoitettiin istunnon artefaktien
tallennustilaan eikä sitä lisätty tietovarastoon. Komennoissa käytettiin kyseisen
ympäristön Python-suoritettavan tiedoston absoluuttista polkua; yllä oleva suhteellisten polkujen versio on
vastaava osallistujan työnkulku.

| Tarkistus | Havaittu tulos |
| --- | --- |
| Suoritusaika | Windows x64, CPython `3.13.17` |
| Riippuvuuksien palautus puhtaaseen ympäristöön | Poistumiskoodi 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Poistumiskoodi 0; `No broken requirements found.` |
| Python-käännös | Poistumiskoodi 0 |
| Pytest | Poistumiskoodi 0; `9 passed` |
| Dokumentoitu asiakasohjelma | Poistumiskoodi 0; alla havaitut kentät |
| Markdown-lint | Poistumiskoodi 0; CLI `0.24.2`, moottori `0.42.2` |

Havaitut asiakasohjelman kentät (ote, ei koko tuloste):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Nämä [integraatiotestit](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) osoittavat:

- Palvelimen todellinen löytämistoiminto välimuisti poistettuna sekä sen jälkeen tyypitetyt
  ominaisuustarkistukset, työkalut, resurssit ja kehotteet.
- Molemmat tukiaiheet ja ihmisen tarkistusmerkinnät, kiinteä terveydenhuollon testitietue
  ja `"12.00"` odotettu tappiotulos.
- Viisi talouden rajatapausta, mukaan lukien nolla/ja täyden tappion rajat, enimmäisvastuu
  sekä puolen sentin kohdalla puolikas ylöspäin -pyöristys.
- Virheilmoitukset tuntemattomista/puuttuvista testitietueen argumenteista ja neljästätoista virheellisestä
  talousarvosta, mukaan lukien ei-äärelliset, negatiiviset, sallitun alueen ulkopuoliset,
  liian tarkat, vääräntyyppiset, tieteellisessä merkintätavassa esitetyt ja rivinvaihtoon päättyvät syötteet.
- Puuttuvan resurssin JSON-RPC `-32602`.
- Koko dokumentoitu asiakasohjelma erillisenä prosessina.
- Raaka stdio-löytäminen ja luettelot **ilman alustusta**, vaaditut tulos-
  ja välimuistikentät, palvelimen identiteetin metatiedot ja tukemattoman version `-32022`.

Raakapyyntöjen sarjallistus ei riipu korkean tason asiakasohjelmasta.
Tämä ei ole tyhjentävä protokollan vaatimustenmukaisuuden testaus.

## Riippumaton Inspector CLI -tarkistus

3.12.2026 virallinen Inspector CLI ilmoitti versioksi `2.17.0` ja
luetteli ja kutsui uuden palvelimen työkaluja onnistuneesti **nykyaikaisessa** tilassa.
Vain luku -tilassa oleva lähdekoodin työkopio varmistettiin versioon
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js ilmoitti versioksi `v26.14.0`. Tämä on näyttöä kyseisestä **lähteestä käännetystä CLI:stä,**,
ei julkaistusta npm-paketista, selainkäyttöliittymästä eikä Inspector-puun auditoinnista.

Molempien kutsujen poistumiskoodi oli nolla. `tools/list` palautti kolme työkalua:
`lookup_support_article`, `get_training_case`, ja `estimate_demo_expected_loss`.
Kutsu `estimate_demo_expected_loss` palautti `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, ja `formula_version="demo-el-v1"`.

Alla olevissa komennoissa käytetään samaa Python-ympäristöä kuin yllä. Aseta `$node` arvoksi
Node-suoritettavan tiedoston polku, `$inspector` lähdekoonnin
`clients\cli\build\index.js`arvoksi, ja `$artifacts` olemassa olevan yksityisen väliaikaishakemiston
arvoksi, joka sisältää tiedoston `inspector-client.json` arvolla `{}`. Määritykset ja tila pysyvät
kyseisessä väliaikaishakemistossa, eivät toisen käyttäjän Inspector-määrityksissä.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` säilyttää desimaalit syötemerkkijonoina sen sijaan, että luottaisi
avaimen/arvon tyypinmuunnokseen. Kukin komento käynnistää oman stdio-palvelinprosessinsa.
Kirjattu ajokerta tallensi täydelliset tulosten JSON-tiedostot ja niitä vastaavat
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`sekä
`module07-inspector-loss.stderr.log` istunnon artefaktien tallennustilaan. Jäsennetyt
tulokset tarkistettiin: työkaluja oli täsmälleen kolme ja synteettinen
odotetun tappion tulos oli `"12.00"`.

Tämä lisää paikallista palvelinta koskevaa näyttöä toisesta asiakasohjelmasta. Se ei tarkista
ulkoisia integraatioita, HTTP:tä, käyttöliittymän työnkulkuja eikä protokollan täydellistä vaatimustenmukaisuutta.

## Rajoitukset ja jatkuva validointi

**VAHVISTAMATTA:** HTTP-siirto ja otsakkeet, etä-OAuth/valtuutus, pilvi-
käyttöönotto, selaimen työnkulut, EHR-/tietokantaintegraatiot, tarjoajakutsut,
kliininen vaikuttavuus, riskimallin kelpoisuus, vaatimustenmukaisuus, ulkoisen palvelimen
versiot, muu kuin Windows-suoritus ja muut suoritusaikaversiot kuin CPython
`3.13.17`. Mitään näistä ei vaadittu paikallisen testitietueen testeissä eikä niissä testattu.

Riippuvuudet on kiinnitetty suoriin versioihin, mutta täydellistä transitiivisten riippuvuuksien lukitustiedostoa ei ole.
Pakettien tuleva saatavuus ja tulevat palautukset puhtaaseen ympäristöön vaativat uutta näyttöä.
Näiden tarkistusten läpäiseminen ei osoita tulevaa ajantasaisuutta tai turvallisuutta.

Validointisopimus koostuu komennosta `requirements-test.txt`, yllä olevasta pytest-
komennosta ja dokumentoidusta asiakasohjelman komennosta. Se toimitettiin
koordinoivalle juuritason CI-vastuuhenkilölle; tämä vain moduulia koskeva muutos ei muokkaa juuritason työnkulkuja
eikä väitä, että niitä olisi suoritettu.

Englanninkieliset muutokset, jotka edellyttävät normaalia automaattista uudelleenkäännöstä:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, ja
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Hakemiston `translations/` eikä `translated_images/` tiedostoja muutettu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->