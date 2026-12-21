# MCP 2026-07-28 -siirtymäinventaario

Tämä oppitunti kohdistuu versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Inventoinnin päivämäärä:** 2026-12-04.
**Lähtötilanne:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Tila:** inventaario, jossa kerros 1 on siirtymä, kerros 2 poistaminen ja kerros 3 esimerkkien tulokset;
ei koko tietovaraston valmistumistodistus.
Kerroksen 1 (siirtymän) tulokset on kirjattu kohtaan
[Kerroksen 1 tulokset](#layer-1-outcomes-migration-pr). Varsinaiset poistot on kirjattu
kohtaan [poistorekisteri](#removal-ledger) ja
[Kerroksen 2 tulokset](#layer-2-outcomes-removal-pr). Uudet suoritettavat esimerkit ja
jäljellä olevat puutteet on kirjattu kohtaan [Kerroksen 3 tulokset](#layer-3-outcomes-feature-pr).

## Laajuus ja menetelmä

Ennen minkään tietovaraston tiedoston muokkaamista luetteloitiin kaikki 13 887 seurattua polkua.
Tekstitiedostoista, mukaan lukien kaikista seuratuista käännöksistä, etsittiin pyydettyjä
versio-, elinkaari-, Roots-, Sampling-, Logging-, siirto-, Tasks- ja edistymismalleja.
Riippuvuusluettelot inventoitiin avainsumaosumista riippumatta.
Inventoinnissa löytyi 77 riippuvuusluetteloa, 160 englanninkielistä oppitunnin/esimerkin README- tai moduuli-
Markdown-tiedostoa, 156 englanninkielistä tiedostoa, joissa esiintyy vanhoja tai uusia protokollatermejä, sekä
2 896 vastaavaa käännettyä tiedostoa 55 kielihakemistossa.
Nämä ovat tiedostomääriä, eivät rikkinäisten esimerkkien lukumääriä.

Hauissa olivat mukana `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, istuntotietovarastot,
tahmea reititys, `roots/list`, `list_roots`, `listRoots`, Roots-takaisinkutsut/muutos-
ilmoitukset, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, resurssitilaukset, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, sekä asiakkaalta palvelimelle suuntautuva edistymistieto.
Laajennusjoukkoon sisältyivät myös muistikirjat, skriptit, riippuvuusluettelot ja lukitustiedostot.

Useimmat esimerkit on jo siirretty aiemmissa muutoksissa. Osuva sana ei ole
todiste vanhasta wire-protokollakäytöksestä. Esimerkiksi kielteiset testit varmistavat, että poistettu
otsake puuttuu; Apps-oppitunnilla on tavallinen työkalu nimeltä `ping`; ja Java
käyttää `initialize` avaingeneraattorina. Mikään näistä ei ole protokollan keep-alive.

## Viralliset lähteet ja erot pyyntöön nähden

Lue ennen esimerkkien luokittelua:

- [Lopullinen muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Vanhentuneiden ominaisuuksien rekisteri](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Julkaisuehdokasblogi](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK:n vanhentuneet ominaisuudet](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Nykyinen siirtymäoppitunti](../01-CoreConcepts/mcp-2026-07-28.md)
- [Lopulliset versiointisäännöt](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Lopulliset MRTR-säännöt](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks-laajennus](https://modelcontextprotocol.io/extensions/tasks)

| Pyydetty ominaisuusryhmä | Vahvistettu tila ja toteutusvaikutus |
| --- | --- |
| Kättely, protokollan istunto-otsake, protokollan keep-alive | Poistettu nykyisestä ytimestä; säilytä kielteiset testit ja tarkoituksellinen yhteensopivuusdokumentaatio, älä aktiivista suositeltua käyttöä. |
| Roots-, Sampling- ja Logging-ominaisuudet | Vanhentuneita, ei poistettuja; aikaisin mahdollinen poisto on versio 2027-07-28 tai sitä uudempi. Älä tuo niitä uusiin esimerkkeihin. |
| Sampling-korvaaja | Normatiivinen rekisteri suosittelee suoria tarjoajan rajapintoja. MRTR muuttaa yhä vanhentuneen Sampling-hyötykuorman toimitusta; se ei tee Samplingista aktiivista, ei-vanhentunutta ominaisuutta. Suosi olemassa olevia suoran tarjoajan esimerkkejä. |
| Elicitation | Käytä MRTR:ää. Lopulliset `inputRequests` arvot sisältävät `method` ja `params`; älä kopioi RC-blogin vanhentunutta `type`/`schema` muotoa. |
| Roots-korvaaja | Käytä eksplisiittisiä työkalun argumentteja, resurssi-URI-tunnisteita tai palvelimen määrityksiä. Upotettu Roots-pyyntö on yhteensopivuustuki, ei suositeltu uusi ratkaisu. |
| Pyynnön metatiedot | Protokollaversio ja asiakkaan ominaisuudet vaaditaan; asiakkaan tunnistetietoa SUOSITELLAAN, mutta sitä EI VAADITA. Lähetä tunnistetieto näissä esimerkeissä. Se ei ole todennus. |
| Löytö ja HTTP-reititys | Toteuta löytö; peilaa metodi ja protokollaversio HTTP-otsakkeisiin. `Mcp-Name` koskee nimettyjä toimintoja, ei summittaisesti jokaista RPC-kutsua. |
| Tulokset ja välimuistivihjeet | Tavalliset ytimen tulokset käyttävät `complete`; MRTR käyttää `input_required`. Välimuistikelpoiset valmistuneet löytö-/listaus-/ja lukutulokset edellyttävät `ttlMs` ja `cacheScope`; kaikki tulokset eivät ole välimuistikelpoisia. |
| Tasks | Laajennus tuo mukanaan `resultType: "task"`. Säilytä se sen sijaan, että pakottaisit jokaisen vastauksen muotoon `complete`Hae-/päivitä-/peruuta-toiminnot; poistettuja luettelon/tulosoperaatioita ei voi käyttää korvaajina. |
| Ilmoitukset ja suoratoisto | Käytä muutoksille tilauksen valinneita POST-vastaustilauksia. Edistymistieto kulkee palvelimelta asiakkaalle ja on pyyntökohtaista. Ei erillistä GET-pyyntöä eikä tapahtumien toiston/jatkamista. |
| Lokit | Suosi kielen omaa lokitusta stderr-virtaan ja OpenTelemetryä. Pyyntökohtainen protokollalokitustoiminto on edelleen vanhentunutta yhteensopivuuskäyttäytymistä, ei uusi havainnollistamisesimerkki. |
| Valtuutus ja skeemat | Vahvista mukana olevan myöntäjän kelpoisuus ennen koodin lunastamista; sido tunnistetiedot myöntäjään; suosi CIMD:tä/ennakkorekisteröinnin sijaan DCR:ää. Käytä todellista JSON Schema 2020-12 -tukea, mukaan lukien paikalliset viittaukset ja rajattu validointi. |
| Kirjaimellinen nollaosumien tarkastus | Ei sovi yhteen säilytettävien käännösten, vaaditun historiallisen siirtymäraportin/huomautusten, kielteisten testien eikä kelvollisten upotettujen yhteensopivuushyötykuormien kanssa. Raportoi raakamuotoiset osumat ja luokittele jokainen poikkeus; älä poista hyödyllisiä testejä tai kirjoita historiaa uudelleen nollan saavuttamiseksi. |

Vanhentuneiden ominaisuuksien rekisterin väite, ettei ominaisuuksia ole poistettu, *elinkaarikäytännön
mukaisesti* ei kumoa muutoslokissa kuvattuja rikkovia poistoja.
Ratkaiseva on lopullinen spesifikaatio, ei historiallinen julkaisuehdokasblogi.

## SDK-tuki

Julkaisutiedot tarkistettiin sen sijaan, että protokollatuesta olisi päätelty suuren
version perusteella. Tuen vähimmäisversio ja tietovaraston testattu/kiinnitetty kohde ovat eri asioita.
Säilytä kohteet, joita nykyiset [AGENTS.md](../AGENTS.md)edellyttää, äläkä
palauta jo siirrettyjä esimerkkejä ensimmäiseen tukevaan julkaisuun.
Mikään esimerkki ei ole LEGACY vain siksi, että paikallinen kääntäjä tai pakettiv peili puuttuu.

| SDK | Julkaisutodisteilla vahvistettu ensimmäinen vakaa tukiversio | Tietovaraston nykyinen kohde | Huomautukset |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Käytä `MCPServer` ja nykyaikaista `Client`; tarkista todellinen löytöliikenne. |
| TypeScript/JavaScriptin modulaarinen SDK | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) ja vastaavat modulaariset paketit | 2.4.0; Node-sovitin 2.1.2 | Vanha monoliittinen/vanha sovitin ei ole kohde. Paketeilla on erilliset sovitinversiot. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Vahvista löytö/pyyntökohtainen neuvottelu, ei vain pakettiviittaukset. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Käytä `io.modelcontextprotocol.modern`. Julkaisutiedoissa sanotaan nimenomaisesti, etteivät nykyaikaiset asiakaslaajennukset ole vielä tuettuja. |
| Spring AI | [2.1.0, vahvistettu tukeva julkaisu](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Eksplisiittinen `MODERN` on palvelinmäärityksissä. Aikaisinta tukevaa julkaisua ei ole vahvistettu erikseen. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` valitsee yksinään edelleen vanhan elinkaaren; käytä eksplisiittistä löytöelinkaarta. |
| Inspector | [2.17.0, nykyinen vakaa versio](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Julkaisu sisältää tietoturvakorjauksia. Älä korvaa sitä peilin vanhemmalla oletusversiolla. |

## Esimerkkien inventaario ja päätökset

Aaltosulkeita sisältävät polut luettelevat rinnakkaiskansioita, eivät muita tutkimatta jääneitä projekteja.
`ok` tarkoittaa, ettei staattisessa inventaariossa havaittu aktiivista kiellettyä käyttöä; suoritus
on edelleen **VAHVISTAMATON** kunnes se kirjataan alla. Tukeva SDK-versio ei tarkoita, että jokainen valinnainen laajennus olisi toteutettu. Jaetut testiriippuvuusluettelot perivät SDK:n omistavalta esimerkiltä; pelkät pilvipalvelun SDK-esimerkit eivät ole MCP-palvelimen SDK-esimerkkejä.
claim that every optional extension is implemented. Shared test manifests inherit
their owning sample's SDK; cloud SDK-only examples are not MCP server SDKs.

| tiedosto/kansio | oppitunti | kieli/SDK | käytetyt ominaisuudet | tila (poistettu/vanhentunut/ok) | tukeeko SDK versiota 2026-07-28? (K/E + versio) | päätös (SIIRRÄ / POISTA / VANHA / SÄILYTÄ) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Tietoturva | TypeScriptin modulaarinen SDK | Nykyaikainen HTTP, CIMD, myöntäjän tarkistukset, eksplisiittinen DCR-yhteensopivuus | ok | K, 2.4.0 | SÄILYTÄ |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Ensimmäinen palvelin | C#, Spring AI, Python, Rust, TypeScript | Löytö, työkalut, stdio/HTTP, metatiedot | ok | K, 2.4.0 / 2.1.0, Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | SÄILYTÄ |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Asiakas | C#, Java, Python, Rust, TypeScript | Nykyaikainen löytö ja laskinkutsut | ok | K, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | SÄILYTÄ |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Asiakasluettelot | C#, Java, Python, TypeScript | Testisarjat kattavat nykyaikaiset asiakasesimerkit | ok | K, omistavan testisarjan kiinnittämät versiot | SÄILYTÄ |
| `03-GettingStarted/02-client/client_example_rust.rs` | Orpo asiakasluettelo | Rust | Vanha `serve()` ja olematon rinnakkainen laskinpolku | poistettu | K, rmcp 3.12.1 tukee korvaavaa ratkaisua | POISTA: tehty kerroksessa 2; suoritettavan Rust-ratkaisun kaksoiskappale |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Malliasiakas | C#, Java, Python, Rust, TypeScript | Suora tarjoajaintegraatio ja työkalun lähetys | ok | K, omistavissa riippuvuusluetteloissa käytetään nykyisiä kohteita | SÄILYTÄ |
| `03-GettingStarted/04-vscode/solution` | VS Code | Isännän määritys | Käynnistä paikallinen laskin | ok | K, viitatut nykyaikaiset palvelimet; isännän tuki erillinen | SÄILYTÄ |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Nykyaikainen paikallinen siirtotapa | ok | K, 2.4.0 / 2.3.0 | SÄILYTÄ |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Nykyinen modulaarinen palvelin, mutta vanhentunut paketin kuvaus | ok | K, 2.4.0 | SIIRRÄ: korjaa spesifikaation nimike ja varmista suoritettava tiedosto. **Tehty kerroksessa 1:** `package.json` kuvauksessa lukee nyt 2026-07-28; koonti, raaka stdio-wire-liikenne ja Inspector 2.17.0 vahvistettu (katso tulokset) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Pyyntökohtainen edistymistieto ja tilattomat kutsut | ok | K, 2.4.0 / 2.3.0 | SÄILYTÄ |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Nykyaikainen asiakas, MODERN-palvelin, edistymistieto | ok | K, 2.2.0 / Spring AI 2.1.0 | SÄILYTÄ |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Eksplisiittinen löytö, tilaton HTTP | ok | K, 3.12.1 | SÄILYTÄ |
| `03-GettingStarted/07-aitk/solution` | Työkalupakin tehtävä | Python-luettelo | Laskimen neliöjuurityökalu | ok | K, viitattu Python 2.3.0 -ratkaisu | SÄILYTÄ |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Edistynyt palvelin | Python/TypeScript | Skeemat ja matalan tason työkalunkäsittelijät | ok | K, 2.3.0 / 2.4.0 | SÄILYTÄ |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Paikallinen bearer-todennus | Python/TypeScript | Suojattu nykyaikainen päätepiste | ok | K, 2.3.0 / 2.4.0 | SÄILYTÄ |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT-harjoitus | JWT-kirjastot, ei MCP SDK:ta | Tunnisteen vahvistusharjoitukset | ok | K mukana tulevien nykyaikaisten todennusesimerkkien kautta; ei erillistä MCP-riippuvuutta | SÄILYTÄ |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Rajattu todennus | Python/TypeScript | JWT-käyttöoikeustunnisteet ja nykyaikaiset työkalut | ok | K, 2.3.0 / 2.4.0 | SÄILYTÄ |
| `03-GettingStarted/14-sampling/code/python` | Asiakkaan omistamat mallipyynnöt | Python | MRTR upottaa vanhentuneen Sampling-toiminnon, tarjoajan takaisinkutsu, suoran LLM:n vertailu | vanhentunut | K, 2.3.0; ei poikkeus tukemattoman SDK:n vuoksi | POISTA: tehty kerroksessa 2; suoran tarjoajan ja elicitationin korvaajat linkitetty |
| `03-GettingStarted/14-sampling/solution/python` | Tuotekuvauksen määrittäminen | Python | Sama vanhentunut Sampling-hyötykuorma MRTR:n kautta | vanhentunut | Y, 2.3.0 | POISTA: tehty tasolla 2; hyödylliset opit säilytetty korvaavassa huomautuksessa |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Käyttöliittymäresurssit, hiekkalaatikossa toimiva isäntä, sovellustyökalukutsut | ok | Y, core 2.4.0; ext-apps 2.0.4 | SÄILYTÄ; erota sovellustyökalun nimi poistetusta coren RPC-kutsusta |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps-käynnistin | npm-kääre | Käynnistä aliprojekti | ok | Y aliprojektin manifestin kautta | SÄILYTÄ |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | Toolboxin etsintä ulkoisesta palvelusta | ok | Y, MCP 2.3.0; käytössä olevaa palvelua ei ole vahvistettu | SÄILYTÄ |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Laskimet | Kaikki kuusi pääkieltä | Työkalut, etsintä, nykyaikaiset siirtoyhteydet | ok | Y, nykyiset kohdeversiot | SÄILYTÄ |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Yhteiset tarkistukset | C#, Node, Python | Positiiviset nykyaikaista toimintaa koskevat tarkistukset ja negatiiviset poistetun menetelmän tarkistukset | ok | Y, esimerkin omat versiot | SIIRRÄ vain testit, jotka ovat sidoksissa muutettuihin/poistettuihin esimerkkeihin; säilytä negatiiviset tarkistukset |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Käytännön käyttöönotto | C#/Aspire | Nykyaikainen HTTP ja palvelun oletusasetukset | ok | Y, MCP 2.4.0; infrastruktuuriprojekteilla ei ole MCP-riippuvuutta | SÄILYTÄ |
| `04-PracticalImplementation/samples/java/containerapp` | Sisällön turvallisuus | Java/LangChain4j | Nykyaikaiset työkalukutsut ja ulkoinen turvallisuuspalvelu | ok | Y, nykyaikainen asiakas määritetty; palveluntarjoaja vaatii tunnistetiedot | SÄILYTÄ |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Käytännön palvelimet | JavaScript, TypeScript, Python | Nykyaikaiset työkalut/resurssit/kehotteet | ok | Y, 2.4.0 / 2.3.0 | SÄILYTÄ |
| `04-PracticalImplementation/pagination` | Sivutus | Python | Rajattu luettelointi ja kohdistimet | ok | Y, yhteinen Python 2.3.0 -testikokonaisuus | SÄILYTÄ |
| `05-AdvancedTopics/samples` ja juuren requirements | Yhteinen edistynyt testikokonaisuus | Python | Eksplisiittiset kahvat, MRTR-elicitation, edistyminen, suora palveluntarjoaja, jonosiirtoyhteys | ok | Y, 2.3.0 | SÄILYTÄ; laajenna kielikattavuutta erikseen |
| `05-AdvancedTopics/mcp-root-contexts` | Eksplisiittinen konteksti | Pythonin yhteinen testikokonaisuus | Eksplisiittiset argumentit/resurssit ja valtuutetut kahvat, eivät Roots-ominaisuus | ok | Y, 2.3.0 | SÄILYTÄ: jo hyödyllinen korvaaja |
| `05-AdvancedTopics/mcp-sampling` | Suora generointi palveluntarjoajalla | Pythonin yhteinen testikokonaisuus | Palveluntarjoajan Responses API, ei protokollan Sampling | ok | Y, 2.3.0 | SÄILYTÄ: rekisterin suosittelema korvaaja |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | NYKYAIKAINEN suojattu palvelin | ok | Y, 2.2.0 / 2.1.0 | SÄILYTÄ |
| `05-AdvancedTopics/web-search-mcp` | Verkkohaku | Pythonin yhteinen testikokonaisuus | Hakutyökalut ja suorat kutsut palveluntarjoajalle | ok | Y, 2.3.0 | SÄILYTÄ |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agentti-integraatio | Python/notebook | Paikallinen MCP-silta ja pilviraja | ok | Y, yhteinen 2.3.0-versiolukitus; käytössä olevaa palvelua ei ole vahvistettu | SÄILYTÄ |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Isännöity agentti | Palveluntarjoajan/agent SDK:t | Ulkoisen toolboxin hyväksyntä ja työkaluhaku | ok | Ei suoraa MCP-palvelimen SDK:ta; ulkoista protokollaa ei ole vahvistettu | SÄILYTÄ, säilytä nimenomaisesti palveluversion varaukset |
| `06-CommunityContributions/samples/python` | CSV-osallistuminen | Python | Nykyaikaiset työkalut ja rajattu CSV-syöte | ok | Y, 2.3.0 | SÄILYTÄ |
| `07-LessonsfromEarlyAdoption/samples/python` | Varhaisen käyttöönoton tilanteet | Python | Nykyaikaiset työkalut ja palveluntarjoajasta eristetyt testit | ok | Y, 2.3.0 | SÄILYTÄ |
| `08-BestPractices/samples/python` | Parhaat käytännöt | Python | Työkalujen validointi, rajattu toiminta, nykyaikaiset metatiedot | ok | Y, 2.3.0 | SÄILYTÄ |
| `08-BestPractices/reliability-sidecars/python` | Luotettavuuden sivupalvelu | Python, ei MCP-riippuvuutta | Sovellustason uudelleenyritykset ja idempotenssi | ok | Ei siirtoyhteyden SDK:ta; käytettävissä nykyaikaisten palvelinten rinnalla | SÄILYTÄ |
| `09-CaseStudy/docs-mcp/solution/python` | Dokumentaation haku | Python | Nykyaikaiset dokumentaatiotyökalut ja opiskelusuunnitelmat | ok | Y, 2.3.0 | SÄILYTÄ |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Editorin dokumentaatio | Isännän määritys | Ulkoinen palvelin VS Codessa | ok | Ulkoinen isäntä/palvelimen toimintaa ei ole vahvistettu | SÄILYTÄ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` ja juuren pyproject | Työnkulun harjoitukset | Python | Selain/sää/GitHub-työkalut, etsintä, eksplisiittiset hyväksynnät | ok | Y, 2.3.0 | SÄILYTÄ |
| `11-MCPServerHandsOnLabs/solution` ja requirements-test | Tietokanta/RAG-harjoitukset | Python | Nykyaikaiset työkalut, MRTR, vanhentunut protokollan lokituskutsu | vanhentunut | Y, 2.3.0 | SIIRRÄ lokien tulostus stderr-virtaan ja päivitä siitä riippuvat tarkistukset/docs. **Tehty tasolla 1:** `sales_summary` lokit stderr-virtaan käyttäen `logging`; siirtotason testi, viisi harjoituksen README-tiedostoa ja `VALIDATION.md` päivitetty (katso tulokset) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Englanninkielinen oppimateriaali | Opetussuunnitelma | Dokumentaatio ja tekstinsisäiset katkelmat | Nykyiset selitykset sekä historialliset/vanhentumiseen liittyvät viittaukset | ok | Käytä katkelmissa omistavan SDK:n taulukkoa | SIIRRÄ jäljellä olevat suositukset/vain navigoinnin osalta; säilytä paikkansapitävät varoitukset |
| `01-CoreConcepts/mcp-2026-07-28.md` | Mitä on muuttunut | Historiallinen vertailu | Tarkoituksella säilytetyt aiemmat/ja jälkikäteen lisätyt siirtoyhteysesimerkit | ok | Ei suoritettava vanha esimerkki | SÄILYTÄ; älä koskaan poista |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Historiallinen näyttö | Dokumentaatio | Aiemmat versiot ja kirjatut rajoitukset | ok | Ei suoritettavia esimerkkejä | SÄILYTÄ historia; lisää nykyiset tulokset |
| `translations/**`, `translated_images/**` | Luotu opetussuunnitelma | Luodut kopiot | Vanhemmat protokollaviittaukset, mukaan lukien jo poistetut englanninkieliset oppitunnit | vanhentunut/poistetut viittaukset | Älä päättele SDK-tukea käännetystä tekstistä | Jätä ennalleen; luo uudelleen muutetuista englanninkielisistä lähteistä |

Tässä alkuperäisessä kartoituksessa ei ole vahvistettuja näytteitä, joiden SDK olisi tueton.
Älä lisää virheellisesti vanhaa esimerkkiä osoittavaa tunnistetta nykyaikaisesti yhteensopivaan SDK:hon vain siksi, että suoritus epäonnistuu
tällä koneella. Puuttuva ominaisuustuki kuuluu puutetaulukkoon.

## Poistoluettelo

Tasolla 2 poistetaan seuraavat tiedostot tason 1 pohjasta. Alla olevat polut ovat
historiallisia tietoja, eivät linkkejä tiedostoihin, joita ei enää ole. Suojattu
Mitä on muuttunut -oppitunti ja luodut käännökset pysyvät ennallaan.

| Todellinen poisto tai säilytetty osa | Syy | Mikä korvaa sen |
| --- | --- | --- |
| POISTA `03-GettingStarted/02-client/client_example_rust.rs` | Vanha elinkaari; päällekkäinen suoritettavan, nykyaikaisen Rust-asiakkaan kanssa, eikä sillä ole omaa manifestia/testimerkintää; viittaa olemattomaan rinnakkaiseen palvelimeen | [Nykyaikainen Rust-ratkaisu](../03-GettingStarted/02-client/solution/rust/README.md); asiakasoppitunti säilyttää tämän linkin ja lisää korvaavan huomautuksen |
| POISTA `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR-siirtoyhteys on nykyaikainen, mutta Sampling on edelleen vanhentunut; suoran palveluntarjoajan vertailu toistaa jo olemassa olevan generoinnin opetuksen | [Suorat palveluntarjoajan malliasiakkaat](../03-GettingStarted/03-llm-client/README.md), [suora generointi](../05-AdvancedTopics/mcp-sampling/README.md), ja [MRTR-elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| POISTA `03-GettingStarted/14-sampling/solution/README.md` ja `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Tuotetehtävä toistaa saman vanhentuneen ominaisuuden ja riippuu poistetusta palveluntarjoajan apufunktiosta | [Oppitunnin korvaava huomautus](../03-GettingStarted/14-sampling/README.md); ei päällekkäistä tehtävää tai rikkinäistä linkkiä tulevaan esimerkkiin |
| POISTA opastusosiot ja koodikatkelmat kohteesta `03-GettingStarted/14-sampling/README.md` | Vanha teksti esitti virheellisesti, että MRTR tekisi Samplingista ajantasaisen | Lyhyt korvaava huomautus nykyiseen osoitteeseen, jossa on linkit suoraan palveluntarjoajan/nykyiseen elicitation-toimintoon ja normatiiviseen vanhentumisilmoitukseen/muutoslokiin |
| POISTA `03-GettingStarted/tests/python/test_sampling.py`; korvaa vain ominaisuuksista riippumattomat suojauksen tarkistukset | Esimerkkikohtainen luettelo/palveluntarjoajan tarkistuksilla ei enää ole omistavaa esimerkkiä; asiaan liittymättömän jatkamisominaisuuden suojauksen poistaminen heikentäisi kattavuutta | [Vain testeissä käytettävä elicitation-fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR-regressiot](../../../03-GettingStarted/tests/python/test_mrtr.py), ja olemassa olevat [suoran palveluntarjoajan testit](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` säilyttävät todennetun subjektin sidonnan |
| Erilliset Roots-/ja Sampling-oppituntien kansioiden nimet moduulissa 05 | Ei poistoehdokkaita: sisältö opettaa jo eksplisiittistä kontekstia/suorat API:t | Säilytä nykyiset korvaajat ja selvennä vanhentumista koskevia huomautuksia |
| Apps-sovellustyökalu nimeltä `ping` | Ei poistettu core-RPC; tavalliset `tools/call` nimet määritellään sovelluksessa | Säilytä Apps-toiminnot; selvennä tai nimeä uudelleen vain tarvittaessa sekaannusten välttämiseksi |

Poistettu yhteensä 15 tiedostoa: Rust-luettelo, 13 oppitunnin 14 koodi- ja/dokumentaatiotiedostoa
sekä Sampling-testitiedosto. Oppitunnin osoitteeseen jää lyhyt huomautus.
SDK-versioita ei muutettu; kahden vanhentuneen manifestin poistaminen ei ole versionumeron päivitys.

Saapuvan navigoinnin korjaukset kattavat juuren `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, asiakas- ja edistyneen palvelimen oppitunnit, Apps-
navigoinnin, Python-testauksen yhteisen dokumentaation ja nykyisen `changelog.md`
merkinnän. Historiallisen muutoslokin/auditointipolkuviittaukset säilyvät historiatietoina, eivät aktiivisina
linkkeinä tai ohjeina. `.github/samples.json` ei enää rekisteröi kumpaakaan
poistettua esimerkkiä, dokumentaatiokatkelmien tarkistukset eivät enää odota Python-koodilohkoja
korvaavassa huomautuksessa, ja CI-valinnan regressiotestit hylkäävät käytöstä poistetut juurihakemistot.

Jatkamisominaisuuden eheys, vanheneminen, pyynnön/kutsujan sidonta ja identtisen pyynnön toisto
katetaan edelleen oikealla SDK-elicitationilla. Vain testeissä käytettävä fixture ei ole
uusi puute-esimerkki, tuotannon hyväksyntäjärjestelmä eikä tason 3 korvaaja.

## Opetussuunnitelman kartta

Kielet kuvaavat suoritettavaa lähdekoodia tai esiteltyjä koodikatkelmia, eivät käännöksiä.
Moduuli 03 tukee yleensä Pythonia, TypeScriptiä, C:tä#, Javaa ja Rustia; sen JavaScript-
laskin on myös ensiluokkainen esimerkki. Moduuli 05 on enimmäkseen Pythonia sekä Java-
OAuthia ja Python-/C-# isännöityjä agentteja. Alla mainitut kielipuutteet eivät tarkoita SDK-virheitä.

| Moduuli/oppitunti | Käsitteet | Kielet tai muoto |
| --- | --- | --- |
| 00 Johdanto; sanasto | Isännät, asiakkaat, palvelimet, terminologia | Käsitteellinen |
| 01 Keskeiset käsitteet; mitä on muuttunut | Työkalut/resurssit/kehotteet, metatiedot, etsintä, historiallinen vertailu | Python, JavaScript, C#, Java-katkelmat; siirtymäkaaviot |
| 02 Tietoturva; tietoturvakontrollit; parhaat käytännöt ja pikaopassivut | Valtuutusrajat, kehoteruiskutus, luottamus, rajaukset | Käsitteet, TypeScriptin CIMD-esimerkki |
| 02 Azure Content Safety ja toteutusopas | Palveluntarjoajan turvallisuusraja | Käsitteet, joihin liittyy käytännön esimerkkejä |
| 03.01 Ensimmäinen palvelin | Työkalut ja siirtoyhteydet | Python, TypeScript, C#, Java, Rust |
| 03.02 Asiakas | Etsintä, työkalujen luettelointi/kutsuminen | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM-asiakas | Asiakkaan suora integraatio palveluntarjoajaan | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Isännän määritys | JSON ja linkit suoritettaviin palvelimiin |
| 03.05 Stdio | Paikallisen prosessin siirtoyhteys, stderr-käytännöt | Python, TypeScript, C# |
| 03.06 HTTP-virtautus | Tilaton HTTP, pyyntökohtainen edistyminen | Python, C#, Java, Rust |
| 03.07 Työkalupakki | Isännän/mallikokeilut | Python-tehtävä ja isäntää koskevat ohjeet |
| 03.08 Testaus | Siirtotason väittämät ja palveluntarjoajan valeobjektit | Yhteiset Python-, Node- ja C-testikokonaisuudet#, Java- ja Rust-testikokonaisuudet |
| 03.09 Käyttöönotto | Tilaton käyttöönotto ja valtuutus | Käsitteellinen |
| 03.10 Edistynyt | Matalan tason työkalut ja validointi | Python, TypeScript |
| 03.11 Yksinkertainen todennus | Bearer-/JWT-käyttöoikeustunnukset, rajaukset | Python, TypeScript |
| 03.12 Isännät | Isäntäkohtainen määritys | JSON ja ohjeet |
| 03.13 Inspector | Työkalujen etsintä, suoritus, virheenjäljitys | Inspector-komennot |
| 03.14 Samplingin korvaava huomautus | Suoran palveluntarjoajan ja elicitationin ohjeet; vanhentunut opastus poistettu tasolla 2 | Vain viite; ei suoritettavaa Sampling-esittelyä |
| 03.15 Apps | Käyttöliittymäresurssi, työkalut, hiekkalaatikossa toimiva isäntä | Vain TypeScript |
| 03.16 Foundry Toolbox | Ulkoisen toolboxin työkalut | Python; pilvi vaaditaan |
| 03.17 Tilaton ydin | Etsintä, metatiedot, eksplisiittiset kahvat, vuorottelevat kuuntelijat, yksityisen välimuistin vihjeet | Python, TypeScript, C# |
| 03.18 Useita edestakaisia kierroksia vaativa syöte | Elicitation, käyttäjän päätökset, suojattu tila, uudelleenyritystunnukset, toiston rajat | Python, TypeScript, C# |
| 03 Laskimet | Työkalujen toteutukset, virheet, nykyaikaiset siirtotason tarkistukset | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Käytännön toteutus; sivutus | Työkalut/resurssit/kehotteet, sisällön turvallisuus, käyttöönotto, sivutus | Python, TypeScript, JavaScript, C#, Java; sivutus Pythonissa |
| 05.01 Integraatio | Palveluntarjoajan rajat | Yhteinen Python |
| 05.02 Multimodaalisuus | Tyypitetty kuva-/ääni-/tekstisisältö | Yhteinen Python |
| 05.03 OAuth | OAuth-suojattu nykyaikainen MCP | Java/Spring AI |
| 05.04 Eksplisiittinen konteksti | Sallittujen argumenttien luettelo, resurssien URI:t, vanhenevat kahvat | Yhteinen Python |
| 05.05 Reititys | Sovellustason reititys; otsakkeita koskevat ohjeet | Yhteinen Python; ei suoritettavaa otsakeyhdyskäytävää |
| 05.06 Suora generointi | Suora palveluntarjoajan API, budjetit, virheiden käsittely | Yhteinen Python |
| 05.07 Skaalaus | Replikat ja sovelluksen tila | Käsitteellinen; ei suoritettavaa vuorotteluesimerkkiä |
| 05.08 Tietoturva | Toimintokohtainen valtuutus | Python-linkit ja ohjeistus |
| 05.09 Verkkohaku | Palveluntarjoajan tarjoamat työkalut | Python |
| 05.10 Reaaliaikainen suoratoisto | Rajattu edistymisen seuranta/peruutus | Jaettu Python; ei suoritettavaa tilausesimerkkiä |
| 05.11 Reaaliaikainen haku | Kontekstitietoiset kyselyt | Jaettu Python |
| 05.12 Entra | Identiteetti ja valtuutus | Ohjeistus; pilviraja |
| 05.13 Foundry-agentin integrointi | MCP-silta ja palveluntarjoajan eristäminen | Python/muistikirja |
| 05.14 Kontekstin suunnittelu | Kontekstibudjetit ja haku | Jaettu Python |
| 05.15 Mukautettu siirtotapa | Prosessin sisäinen jono, joka kuljettaa todellisia MCP-viestejä | Python |
| 05.16 Protokollan ominaisuudet | Löytäminen, MRTR:n tietojen pyytäminen, edistyminen, välimuistivihjeet | Jaettu Python |
| 05.17 Vastakkaiset agentit | Jaetut työkalut, vastakkaiset päättelyroolit | Jaettu Python |
| 05.18 Isännöity agentti | Työkalujen löytäminen, hyväksynnät, työkaluhaku | Python, C#; pilvi vaaditaan |
| 06 Yhteisö | Osallistumisen suunnittelu ja rajatut CSV-työkalut | Python |
| 07 Varhainen käyttöönotto; Microsoft-palvelimet | Käyttötapausten kompromissit ja isäntä/palvelurajat | Python-käyttötapaukset ja käsitteellinen ohjeistus |
| 08 Parhaat käytännöt; luotettavuuden tukipalvelut | Validointi, uudelleenyritykset, idempotenssi, peruutus | Python |
| 09 Tapaustutkimusten hakemisto | Tuotantokäytännöt ja huomioitavat seikat | Käsitteellinen |
| 09 Azure DevOps/YouTube | Ulkoinen automaatio ja kirjoitustoiminnon hyväksyntä | Käsitteellinen/ulkoinen |
| 09 API Management | API–työkalu-yhdyskäytävä | Ulkoinen/pilviohjeistus |
| 09 Docs MCP, käyttötapaukset 1–3 | Haku, opintosuunnitelmat, editoriin integrointi | Python ja isännän määritys |
| 09 Publora | Etäjulkaisu ja valtuutus | Ulkoisen palvelun ohjeistus |
| 09 Matka-agentit | Agenttien orkestrointi | Ulkoisen esimerkin ohjeistus |
| 10 Harjoitus 1 | Mallit ja isännät | Työkalupakin määritys |
| 10 Harjoitus 2 | Selainkäyttökalut ja malliasiakas | Python |
| 10 Harjoitus 3 | Sääpalvelin ja Inspector | Python |
| 10 Harjoitus 4 | Valtuutettu GitHub/VS Code -automaatio | Python |
| 11.00 Johdanto | Tietokantaintegraatio | Pythonin jaettu vähittäiskaupparatkaisu |
| 11.01 Arkkitehtuuri | Tietovarasto/palveluntarjoajarajat | Pythonin jaettu vähittäiskaupparatkaisu |
| 11.02 Tietoturva | Myymälän valtuutus ja vuokraajat | Pythonin jaettu vähittäiskaupparatkaisu |
| 11.03 Määritys | Riippuvuudet ja paikalliset palvelut | Python, SQL, säiliöt |
| 11.04 Tietokanta | Skeema, rivitason tietoturva, vektorit | SQL |
| 11.05 MCP-palvelin | Moderni elinkaari ja MRTR | Python |
| 11.06 Työkalut | Rajatut vähittäiskaupan kyselyt | Python |
| 11.07 Semanttinen haku | Upotusraja ja haku | Python, PostgreSQL/pgvector |
| 11.08 Testaus | Protokolla- ja tietokantaintegraatio | Python |
| 11.09 VS Code | Paikallisen isännän määritys | JSON |
| 11.10 Käyttöönotto | Suojattu etäraja | Ohjeistus; paikallinen esimerkki käyttää stdioa |
| 11.11 Valvonta | Sovelluslokit ja metriikat | Python; protokollalokit vaativat migraation |
| 11.12 Parhaat käytännöt | Valtuutus, virhetilanteiden käsittely, käyttötoiminnot | Pythonin jaettu ratkaisu |
| 12 Työkalut; 12.01 Copilot-sovellus | Isännän määritys ja työkalujen hyväksyntä | Määritys ja ohjeistus |

## Puuteanalyysi

P1 on palvelimen ydin/asiakkaan oikeellisuus ja poistettujen opetusmateriaalien korvaaminen.
P2 sisältää valinnaiset laajennukset, operatiivisen syvyyden ja lisäkielien vastaavuuden.
P3 on täydentävää pedagogiikkaa. Ehdotetut polut eivät ole linkkejä ennen niiden olemassaoloa.
Koko tietovaraston lähdekoodihaku ei löytänyt suoritettavaa `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, eikä JSON Schema -esimerkkiä `2020-12` harjoitusta.
SDK:n implisiittinen tuki ei tarkoita, että ominaisuutta käsitellään oppitunnilla.

| käsite | katettu tällä hetkellä? (missä) | puute | ehdotettu esimerkki | kohdemoduuli | kielet | prioriteetti (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Tilattomat pyynnöt ja eksplisiittiset kahvat | [03.17](../03-GettingStarted/17-stateless-core/README.md), lisätty kerrokseen 3 | Suljettu kolmen kielen osalta; hajautettu pysyvyys ei kuulu laajuuteen | Jaettu sovelluskauppa, eksplisiittinen ostoskorin kahva, kaksi kuuntelijaa, ei affiniteettia | 03 | Python, TypeScript, C# | P1 |
| Löytäminen ja version valinta | [03.17](../03-GettingStarted/17-stateless-core/README.md), lisätty kerrokseen 3 | Suljettu kolmen kielen osalta; Pythonin tarkat versiolukitukset varmennettu CI:ssä | Todellinen STDIO-löytäminen, tuetaan avausversion virheet, HTTP-palautuminen, vain modernit SDK-asiakkaat | 03 | Python, TypeScript, C# | P1 |
| MRTR-tietojen pyytäminen | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), lisätty kerrokseen 3 | Suljettu kolmen kielen osalta; Pythonin tarkat versiolukitukset varmennettu CI:ssä | Ei-arkaluonteinen käyttäjän syöte, hyväksy/hylkää/peruuta, suojattu tila, tarkka kaiku ja uudet tunnisteet | 03 | Python, TypeScript, C# | P1 |
| Roots-korvaaja | [03.17](../03-GettingStarted/17-stateless-core/README.md), lisätty kerrokseen 3 | Suljettu kolmen kielen osalta | Sallittujen dokumenttiavainten käyttö tavallisina argumentteina; ei mielivaltaisia polkuja eikä Roots-ominaisuutta | 03 | Python, TypeScript, C# | P1 |
| Sampling-korvaaja | Suorat palveluntarjoaja-asiakkaat kohdassa 03.03; generointi kohdassa 05.06; [korvaushuomautus](../03-GettingStarted/14-sampling/README.md) | Suljettu uudelleenkäytöllä ja uusilla, eri kielille yhteisillä käyttäjän syötteen/kontekstilinkeillä | Ei päällekkäistä Sampling-kuormaesimerkkiä; MRTR ei poista Samplingin vanhentuneisuutta | 03 ja 05 | Olemassa olevat Python-, TypeScript- ja C-#sekä Java- ja Rust-asiakkaat | P1 |
| Muutosilmoitusten tilaukset | Proosaa protokollan/suoratoisto-oppitunneilla | Ei suoritettavaa valinnaista suoratoistoa, kuittausta, ilmoitusten merkitsemistä eikä yhteyden katkaisun siivousta | `mcp-subscriptions` | 05 | Python, TypeScript, C# lähdekoodin tarkistuksen jälkeen | P2 |
| Tasks-laajennus | Keskeisten käsitteiden ja migraatio-oppitunnin proosa | Ei suoritettavan kestävän tehtävän/nouto-/päivitys-/peruutuselinkaarta | `mcp-tasks` eksplisiittisellä laajennuksen neuvottelulla ja päätetilan virheillä | 05 | Python, TypeScript, C# lähdekoodin tarkistuksen jälkeen; Java 2.2:n modernin asiakaslaajennuksen puute vahvistettu | P2 |
| MCP Apps | Suoritettava TypeScript-palvelin/isäntä kohdassa 03.15 | Python/C# vastaavuus ja isäntämatriisi | Laajenna olemassa olevaa oppituntia, älä tee toista TypeScript-kopiota | 03.15 | Python, C# vain jos laajennuksen SDK-rajapinnat on varmennettu | P2 |
| Välimuistin rajaus ja reititysotsakkeet | [03.17](../03-GettingStarted/17-stateless-core/README.md) yhdyskäytävä- ja siirtotietarkistukset | Otsakkeiden yhdenmukaisuus/yksityiset nollan TTL:n vihjeet katettu; välimuistiosumien eristäminen yhä siirretty | Ei välimuistitoteutusta eikä väitettä testatusta välimuistin uudelleenkäytöstä | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry ja stderr | stderr-kirjaajat ja valvontaa käsittelevä proosa | Ei jäljityskontekstin välitysharjoitusta; vähittäiskaupparatkaisu tuottaa yhä vanhentuneita protokollalokeja | `mcp-observability`, eksplisiittinen `_meta` konteksti ja stderr-tallennus | 05 | Python, TypeScript, C# lähdekoodin tarkistuksen jälkeen | P2 |
| Valtuutuksen vahvistaminen | TypeScriptin CIMD-esimerkki ja myöntäjän testit | Lisäkielten vastaavuus; ulkoisen todennuspalvelun testausta ei voida olettaa | Laajenna olemassa olevaa todennusoppituntia sen sijaan, että tekisit siitä kopion | 02 | Python, C# todennetun todennus-SDK-tuen jälkeen | P2 |
| Täysi JSON Schema 2020-12 | Tavalliset generoidut skeemat | Ei kohdennettua `$defs`/`$ref`/koostamisen ja ei-objektimuotoisen tuloksen esittelyä | `mcp-json-schema` paikallisella viiteratkaisulla ja validointirajoilla | 05 | Python, TypeScript, C# lähdekoodin tarkistuksen jälkeen | P2 |
| Ennen/migraation jälkeen | Suojattu oppitunti 01 muutoksista | Ei suoritettavaa rinnakkaista migraatiovertailua | Lisää kommentoitu ero olemassa olevaan oppituntiin, kun korvaavat esimerkit on todistettu toimiviksi | 01 | Ensin Python; älä palauta vanhoja suosituksia | P3 |

## Varmennussuunnitelma ja näyttö

**Kartoitus valmis:** koko seurattujen tiedostojen tarkistus, SDK-luettelot, englanninkielinen aihekartta,
virallisen määrityksen vertailu ja julkaisutietojen tukitarkistukset.
**Kerroksen 1 suoritusnäyttö:** kirjattu kohtaan
[Kerroksen 1 tulokset](#layer-1-outcomes-migration-pr). Kerroksessa 1 muuttamattomia esimerkkejä
ei suoritettu uudelleen, eivätkä aiemmat tietovaraston testiväitteet ole tuoretta
näyttöä.

Alkuympäristön kartoituksessa löytyi vain Windows Storen Python-käynnistin, ei
Node-/npm-/Java-/Maven-/eikä Rust-komentoja PATH-muuttujasta; .NET-käynnistin löytyi, mutta asennettua
SDK:ta ei ilmoitettu. Python-kartoitusyritys ei käynnistänyt Python-prosessia, ja
se keskeytettiin; valmis kartoitus tehtiin PowerShellin/.NETin sijaan.
Yritä työkalujen eristettyä käyttöönottoa konkreettisten puuttuvien työkalujen virheiden jälkeen muuttamatta
jaetun koneen asetuksia. Älä syytä puuttuvasta suoritusympäristöstä
hiekkalaatikkoa tai merkitse esimerkkiä virheellisesti LEGACYksi.

Kirjaa kustakin muutetusta/tai uudesta esimerkistä tarkka SDK:n/suoritusympäristö, koonti-/ja testikomento,
poistumiskoodi, protokolla-/versiovirheet, pyyntöjen metatiedot, `resultType`, välimuistivihjeet,
sen tarjoamat ominaisuudet ja Inspector 2.17.0:n tulos. Epäonnistu vanhentumista koskeviin varoituksiin.
Tarkista raakaa HTTP:tä varten vaaditut otsakkeet ja se, ettei protokollassa ole istunnon tilaa.
Käytä valepalveluntarjoajien rajoja vain testeissä; raportoi live-palveluntarjoajien tarkistukset erikseen.
Siivoa kaikki varmennusta varten käynnistetyt prosessit.

Suorita paikallisten linkkikohteiden ja ankkurien validointi englanninkielisille ja käännetyille tiedostoille,
ja erottele aiemmin käännetyissä tiedostoissa esiintyneet virheet regressioista. Käännöstiedostoja
ei voi korjata manuaalisesti. Ulkoisten linkkien saatavuus on erillinen verkkotarkistus;
pelkkä syntaksin tarkistava Markdown-haku ei tarkista linkkejä.
Älä väitä, ettei rikkinäisiä linkkejä ole, jos jokin luokka on yhä tarkistamatta tai epäonnistuu.

## Kerroksen 1 tulokset (migraation PR)

Päivämäärä: 2026-12-04. Haara `leestott-migrate-samples-mcp-2026-07-28`.

### Tehdyt muutokset

| Polku | Muutos | Syy |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` lokit `sales_summary row_count=<n>` Pythonin kautta `logging` (stderr) sen sijaan, että käytettäisiin `ctx.session.send_log_message` | Protokollan Logging-ominaisuus on vanhentunut 2026-07-28; SDK:n apufunktio tuotti `MCPDeprecationWarning` (perusajossa 4 varoitusta) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Kutsut `logging.basicConfig(level=logging.INFO)` testipalvelimen käynnistyskohdassa | Tee stderr-rivistä havaittava johtotestin avulla |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` testi tallentaa stderrin; `test_wire_mrtr_and_stderr_logging` varmistaa, ettei ole `notifications/message` edes kun `io.modelcontextprotocol/logLevel: info`, vahvistaa stderr-rivin ja sen, ettei uudelleenyritys lähetä loki-ilmoitusta | Korvaa väitteen, jonka mukaan protokollan loki-ilmoitus saapuu |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Oppitunnin tekstissä sanotaan nyt, että ylläpitolokit kirjoitetaan stderriin eikä protokollan loki-ilmoituksia lähetetä; `08-Testing` näyttää `-W error` pytest-komennon | Pidä englanninkieliset oppitunnit yhdenmukaisina koodin kanssa |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Päivitetyt rivit sekä alakohta ”uudelleenvalidointi 2026-12-04” | Kirjaa poikkeama ja näyttö |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` ilmoittaa 2026-07-28 (oli 2025-11-25) | Vanhentunut merkintä; koodi käytti jo `serveStdio` kanssa `legacy: "reject"` |
| `changelog.md` | Uusi ”4. joulukuuta 2026” -merkintä | Tietovaraston käytäntö merkittäville muutoksille |

### SDK-versiopäivitykset

Ei mitään. Kaikki luettelot vastaavat jo AGENTS.md:n tavoiteversiolukituksia (Python `mcp`
2.3.0, TypeScript 2.4.0 Node-sovittimella 2.1.2, C# 2.4.0 net10.0:ssa, Java SDK
2.2.0 Spring AI 2.1.0:lla, `rmcp` 3.12.1, Inspector 2.17.0). Tuen vähimmäisversiot yllä olevassa SDK-taulukossa raportoidaan erikseen, eikä mitään palautettu aiempaan versioon.
SDK-taulukossa yllä raportoidaan erikseen, eikä mitään palautettu aiempaan versioon.

### Varmennetut aloituskohdat (staattinen tarkastelu, muutoksia ei tarvita)

| Alue | Näyttö | Tulos |
| --- | --- | --- |
| TypeScript/JavaScript-asiakkaat | `versionNegotiation` versiolukittu päivämäärään 2026-07-28 | Moderni; ei muutoksia |
| TypeScript/JavaScriptin stdio-palvelimet | `serveStdio(..., { legacy: "reject" })` | Moderni; ei muutoksia |
| TypeScript/JavaScriptin HTTP-palvelimet | `createMcpHandler` pyyntökohtainen siirtotapa | Moderni; ei muutoksia |
| C# | Jokainen asiakas asettaa `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP-palvelimet käyttävät `WithHttpTransport(o => o.Stateless = true)` | Moderni; ei muutoksia |
| Java | Jokainen tuonti on muotoa `io.modelcontextprotocol.modern.*`; Spring AI -palvelimet valitsevat `MODERN` | Moderni; ei muutoksia |
| Rustin stdio-palvelimet (`01-first-server/solution/rust`, `samples/rust`) | Ne kutsuvat `.serve(stdio())` mutta ohittavat `supported_protocol_versions()` arvolla `[V_2026_07_28]` vain. rmcp 3.12.1:ssä `serve_server_with_ct_inner` vastaa `server/discover`, hyväksyy ensimmäisen pyynnön, jossa on täydellinen upotettu `_meta`, ja hylkää `initialize` koska `negotiate_protocol_version` ei löydä kättelyä sisältävää versiota. Kartoituksen huomio koskee `serve()` asiakaspuolta. | Lähdekoodin perusteella moderni; **SUORITUSTA EI OLE VARMENNETTU** (Rust-työkaluketjua ei ole asennettu; Rust-tiedostoja ei muutettu) |
| Python `docs_client.py` | Oletusarvo on `PROTOCOL_VERSION` todellisen `send_discover`; `--legacy-server` on valinnainen vain erikseen määritetylle ulkoiselle päätepisteelle, tulostaa ilmoituksen stderr-virtaan ja hylätään mukana toimitetussa demossa | Tarkoituksellinen yhteensopivuusvalinta; ei muutosta |
| Python `ClientSession(*streams)` versiolla `05-AdvancedTopics/samples/queue_transport.py` | Ajettiin versiolla `python -W error`: löytöluettelo näyttää päivämäärän 2026-07-28, `tools/list` ja `tools/call` onnistuvat, poistumiskoodi 0 | Moderni; ei muutosta |
| Irrallinen `client_example_rust.rs`, oppitunnin 14 näytekansiot | Ei koskettu | Kuuluvat poistokerrokseen |

### Validoinnin todisteet

Isäntäruntimet otettiin käyttöön eristetyssä istuntokansiossa; jaettua
ympäristöä ei muutettu. Python 3.13.17:n (virallinen NuGet-paketti), Node 26.14.0:n
(SHA-256 tarkistettiin viralliseen `SHASUMS256.txt`) ja npm 11.21.3:een.

| Tarkistus | Komento (ilmoitetusta hakemistosta) | Tulos |
| --- | --- | --- |
| Labs-lähtötilanne ennen korjausta | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` kohteessa `11-MCPServerHandsOnLabs/solution` | 39 läpäistyä, 1 ohitettu, 4 `MCPDeprecationWarning` kohteesta `server.py:99` |
| Suodatin tunnistaa vanhan koodin | Sama komento vanhan `server.py` palautettuna | 4 epäonnistui |
| Labs korjauksen jälkeen | Sama komento | 39 läpäistyä, 1 ohitettu, ei varoituksia (viimeinen ajo 2026-12-04 16:42 UTC) |
| Labs-asennus ja käännös (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Ei rikkinäisiä vaatimuksia; poistumiskoodi 0 |
| TypeScriptin stdio-käännös | `npm ci` ja sitten `npm run build` kohteessa `03-GettingStarted/05-stdio-server/solution/typescript` | Poistumiskoodi 0 |
| TypeScriptin stdio-protokolla | Raaka JSON-RPC stdio-yhteyden kautta | `server/discover` palauttaa `resultType: "complete"` kanssa `supportedVersions: ["2026-07-28"]`; `tools/list` ja `tools/call` onnistuvat; `ping` ja `initialize` palauttavat arvon -32601; stdout sisältää vain JSON-RPC:tä |
| TypeScriptin stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` ja `tools/call` | Onnistuu |
| Jonon siirtämisen esimerkki | `python -W error queue_transport.py` kohteessa `05-AdvancedTopics/samples` | Poistumiskoodi 0 |
| Markdown-linttaus | `markdownlint-cli2` seitsemään muutettuun Markdown-tiedostoon, verrattuna lähtötilanteeseen | 351 huomautusta ennen ja jälkeen; ei uusia huomautuksia (kaikki ennestään olemassa olevia, pääosin MD013/MD022/MD032 vanhoissa `changelog.md` merkinnöissä) |
| Paikalliset linkit ja fragmentit | Skripti seitsemään muutettuun Markdown-tiedostoon | 80 paikallista linkkiä tarkistettu, 0 puuttuvaa, 0 virheellistä fragmenttia |

### VARMISTAMATTOMAT kohdat ja estävät tekijät

- **Labs-tietokantatestit.** Yksi testi ohitetaan, koska `TEST_DATABASE_URL` ei ole asetettu. Käytettävissä ei ollut toimivaa PostgreSQL:ää/eikä pgvectoria.
- **Paikallinen `httpx2` kiinnitys.** `requirements-test.txt` kiinnittää version 2.17.0; ainoa saavutettavissa oleva pakettihakemisto (on vanhentunut Microsoftin pakettivälityspalvelin) jonka uusin versio on 2.16.2 ja joka `files.pythonhosted.org` ei läpäise TLS-kättelyä tästä isännästä. Paikallinen labs-testijoukko ajettiin versiolla 2.16.2. TLS-ohituksen lippuja tai yleisiä asennuksia ei käytetty. **Koordinaattorin ilmoittama ylävirran CI-päivitys:** [tason 1 Linux labs -työ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) asensi täsmälleen version `mcp==2.3.0` ja `httpx2==2.17.0`; `python -m pytest -q` palautti tuloksen `39 passed, 1 skipped in 3.00s` kohteessa `2026-12-04T16:51:34.6614726Z`. Tämä ratkaisee täsmällisen version offline-suorituksen labs-testeille CI:ssä, ei paikallisen peilin rajoitusta.
- **Labs-palvelimen Inspector.** Ei ajettu uudelleen tätä muutosta varten; aiempi kirjattu ajo löytyy tiedostosta `VALIDATION.md`. stdio-protokollatesti kattaa saman toiminnan.
- **Inspectorin verkkotila.** Inspector 2.17.0 käyttää oletusarvoisesti vanhan protokollokauden asetuksia, joten tilapäiset CLI-ajot vain modernia protokollaa tukevia palvelimia vastaan hylätään, ellei `--protocol-era modern` välitetä. Olemassa olevia `npm run inspector` skriptejä ja README-tiedostoja ei muutettu; käyttäjät valitsevat modernin aikakauden käyttöliittymässä. Kirjattu vain havaintona.
- **TypeScriptin stdio-version kiinnitys.** `serveStdio` kiinnittää yhteyden ensimmäisen pyynnön versioon. Virheellinen `protocolVersion` ensimmäisenä pyyntönä palauttaa arvon -32022, mutta eri versiota ei hylätä kelvollisen ensimmäisen pyynnön jälkeen. Tämä vastaa TypeScript SDK 2.4.0:n siirtymähuomautusta eikä ole esimerkin virhe.
- **Ei suoritettu tasolla 1:** Java-, C-# ja Rust-esimerkit (JDK:ta,/Mavenia, .NET SDK:ta tai Rust-työkaluketjua ei otettu käyttöön, eikä mitään näistä koodeista muutettu), samoin kuin esimerkkitestijoukkoja, joihin taso 1 ei koskenut. Älä tulkitse näitä tuen puutteiksi tai LEGACY-tilaksi.
- **Tietovaraston linkkien lähtötilanne (koordinaattorin ilmoittamana).** Tarkasteltiin 8 375:ää seurattua Markdown-tiedostoa ja 36 470:tä paikallisen kohteen ehdokasta, ja suodatettiin pois 56 koodinsisäistä väärää osumaa. Puuttuvat paikalliset kohteet: englanninkieliset 0, luodut käännökset 2 413 (esimerkiksi `translations/ar/01-CoreConcepts/README.md:71` määrän `./mcp-2026-07-28-release-candidate.md`ja `translations/ar/02-Security/README.md:492` määrän `./mcp-security-best-practices-2025.md`). Nämä ovat peräisin tätä työtä edeltävältä ajalta, eikä niitä voi muokata käsin. Ulkoisia HTTP-linkkejä (54 630 esiintymää) ja 973:a fragmentin sisältävää linkkiä ei tarkistettu, joten väitettä koko tietovaraston "rikkinäisiä linkkejä ei ole" ei esitetä.

### Luokitellut grep-poikkeukset

Kirjaimellisesti nollaan osumaan päätyvää grep-hakua ei tarkoituksella tuoteta. Suojatun siirtymäoppitunnin ulkopuolelle jäävät osumat ovat:
seuraavat:

- Kielteiset väitteet siitä, että `Mcp-Session-Id` puuttuu: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, sekä Java- ja Rust-testit.
- `05-AdvancedTopics/tests/test_advanced.py:195`, joka väittää, että `ping` ja `logging/setLevel` hylätään.
- Historiallinen tai selittävä `2025-11-25` teksti tiedostossa `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` ja `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Oppitunnin 14 `sampling_callback` ja `03-GettingStarted/tests/python/test_sampling.py` olivat mukana tasolla 1; molemmat poistetaan tasolla 2.
- Kaikki `translations/` sisältö, joka luodaan uudelleen sen sijaan, että sitä muokattaisiin.

### Englanninkieliset tiedostot, joiden käännökset on luotava uudelleen

Vain Markdown käännetään. `translations/` ei muutettu.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Muut kuin Markdown-muutokset (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) ja tämä työraportti eivät vaadi uudelleenluontia.

## Tason 2 tulokset (poistamis-PR)

Päivämäärä: 2026-12-04. Haara `leestott-mcp-invalid-sample-removals`.
Perusta: `leestott-migrate-samples-mcp-2026-07-28` kohdassa
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Tiedosto [poistorekisteri](#removal-ledger) kirjaa jokaisen todellisen poiston ja sen
korvaavan tiedoston. Ei SDK-päivitystä, uutta opetussuunnitelman esimerkkiä tai manuaalista käännösmuutosta.

### Poistojen validointitodisteet

Paikallinen suoritusympäristö: eristetty CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, ja httpx2 **2.16.2**.
Palveluntarjoajan versiota käytetään diagnostiikan korvikkeena, ei tietovaraston
OpenAI 3.61.0 -kiinnityksenä; katso alla oleva rajoitus. Yhtäkään manifestia ei alennettu.
Node 26.14.0 ajaa välimuistissa olevan Inspector 2.17.0 -käynnistimen suoraan, ja
`MCP_CATALOG_PATH` on rajattu istunnon artefakteihin käyttäjän kotihakemiston sijaan.
Kaikki alla olevat komennot suoritetaan tietovaraston juuresta, ellei toisin mainita.

| Tarkistus | Komento tai todiste | Tulos |
| --- | --- | --- |
| Kohdennettu jatkotesti/autentikoinnin regressiot | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 läpäistyä 4,20 sekunnissa; ei varoituksia |
| Säilyvän moduulin 03 Python-testijoukko | Samat varoitusliput, ja mukana `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 läpäistyä 39,72 sekunnissa; SDK:n todellinen stdio/HTTP, suoran palveluntarjoajan rajapinta jäljitelty, ei varoituksia |
| Testien keruu, riippuvuudet, syntaksi | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 testiä kerättiin; ei rikkinäisiä vaatimuksia; poistumiskoodi 0 |
| Testijoukon valinta ja rekisteri | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 läpäistyä; valittiin 30 suoritettavaa testijoukon juurta; ei käytöstä poistettua esimerkkijuurta |
| Olemassa oleva nykyinen MRTR-korvaaja | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Poistumiskoodi 0; `Protocol: 2026-07-28 complete`, seitsemän työkalua, resurssin/kehotteen tulokset, `beginner brief about weather`, kolme havaintoa |
| Inspector, vain testeissä käytettävä fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; toista komennolla `--method tools/call --tool-name list_records` | Luettelee `record` ja `list_records`; palauttaa tyhjän luettelon, `isError: false`; poistumiskoodi 0 |
| Inspector, säilyvä MRTR-palvelin | Sama `tools/list` komento käyttäen `05-AdvancedTopics/samples/advanced_server.py` | Seitsemän nykyistä työkalua; poistumiskoodi 0. SDK-asiakasohjelman testit kokeilivat vuorovaikutteista kyselyä/eivätkä tämä CLI-kutsu |
| Kaikki englanninkieliset paikalliset linkit ja ankkurit | Vain luku -tilassa `md_link_audit.py --english` tason 1 istunnosta, JSON-raportti tässä istunnossa | 177 englanninkielistä Markdown-tiedostoa, 1 696 paikallista linkkiä, 0 puuttuvaa kohdetta, 0 virheellistä fragmenttia; 1 061 ulkoista linkkiä ei haettu |
| Koko tietovaraston paikalliset kohteet | Koordinaattorin koodinsisäinen/PowerShell-viittaustarkastus poistojen vaiheistamisen jälkeen | 8 372 Markdown-tiedostoa, 36 370 paikallisen kohteen ehdokasta, englanninkielisiä puuttuvia 0; luoduista käännöksistä puuttuu 2 468 |
| Suojatut tiedostot ja poistot | `git diff --cached --exit-code` käännöksille, käännetyille kuville, what's-changed-oppitunnille ja molemmille moduulin 05 korvaaville oppitunneille; tiedostojärjestelmän olemassaolotarkistukset kaikille poistetuille poluille | Suojattu sisältö ennallaan; poistetut kohteet puuttuvat |

Säilytetty kattavuus: väliaikaiset `input_required` ja valmiit tulokset, löytötoiminnot,
välimuistivihjeet, ei-tuettujen versioiden virheet, puuttuva kyselykyky,
muokattu/vanhentunut tila, muuttuneet argumentit, väärän työkalun uudelleenkäyttö, autentikoitu
aiheen sidonta, hyväksytty/hylätty/peruutettu syöte ja identtinen toisto.
Raakavalvonnan uudelleenyrityksissä käytetään nyt uusia JSON-RPC-tunnisteita. Olemassa olevat kielteiset
poistettujen otsakkeiden/menetelmiä koskevat verkkotason tarkistukset säilyvät ennallaan.

### Poistojen jäljellä olevat rajoitukset

- **Markdown-linttaus ei ole puhdas.** Oletusarvoinen `markdownlint-cli2` kymmenessä
  muutetussa Markdown-tiedostossa antaa 757 huomautusta, kun tason 1
  lähtötilanteessa niitä oli 747. Vain MD013 (80 merkin rivinpituus) esiintyy lisätyillä riveillä, pääasiassa
  vaadituissa inventaarion/todistetaulukoissa; uusia muun rivinpituuden kuin pituuden sääntörikkomuksia ei ole.
  Tietovarasto suosittelee kohtuullista rivinpituutta, ei ehdotonta rajaa. Olemassa olevaa
  muotoilua ei kirjoitettu uudelleen tässä poistokerroksessa.
- **Täsmällinen paikallinen riippuvuusjoukko: VARMISTAMATON.** Määritetty pakettivälityspalvelin
  tarjoaa OpenAI-paketin vain versioon 3.60.0 asti, joten muuttumattoman
  `openai==3.61.0` vaatimuksen asentaminen epäonnistuu. Suora yhteys PyPI:hin ei läpäise TLS-kättelyä kohteeseen
  `files.pythonhosted.org`. 47 testin ajossa käytetään diagnostista OpenAI 3.60.0 -versiota;
  se ei vahvista täsmällistä palveluntarjoajan kiinnitettyä versiota. TLS:n turvatonta ohitusta,
  jaetun koneen asetusten muutosta tai tietovaraston versionumeron muutosta ei tehty.
- **Luodut käännökset on luotava uudelleen.** 2 468 puuttuvaa paikallista
  kohdetta koostuvat 2 413 kohteen lähtötilanteesta sekä **55 uudesta vanhentuneesta linkistä**:
  `translations/<language>/03-GettingStarted/02-client/README.md` osoittaa edelleen kohteeseen
  kohteeseen `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Englanninkielisen asiakkaan lähde osoittaa nyt suoritettavaan ratkaisuun. Luo uudelleen
  kaikki 55 vastinetta sen sijaan, että muokkaisit niitä käsin tai säilyttäisit virheellisen koodin sovituskerroksen.
- **Linkkien kattavuus.** Koko tietovaraston säännöllisiin lausekkeisiin perustuva tarkastus ei hae 54 491:tä
  ulkoisen linkin ehdokasta eikä validoi 981:tä fragmentin sisältävää ehdokasta.
  Erillinen englanninkielinen tarkastus validoi paikalliset Markdown-fragmentit, ei kaikkia
  käännettyjä ankkureita tai koko renderöityä sivustoa. Ehdokasmäärät poikkeavat
  alkuperäisestä tarkastuksesta, koska koodinsisäiset väärät osumat suodatetaan pois aiemmin.
  Kyse on rikkinäisten englanninkielisten paikallisviittausten puuttumisesta, ei rikkinäisten viittausten puuttumisesta koko tietovarastossa.
- **Muuttumattomat esimerkkien suoritusympäristöt.** Rust-, Java- ja C-esimerkkejä# ei suoritettu paikallisesti;
  vastaavia SDK:ita ei ole asennettu eikä niiden lähdekoodia muutettu.
  Palveluntarjoajan reaaliaikaiset kutsut ja pilvipalvelun valtuutus ovat edelleen **VARMISTAMATTOMIA** ilman
  tunnistetietoja. Uusi fixture on vain testikäyttöön, ei käyttöönotettava uusi oppitunti.
- **Kirjaimellista nollaa grep-osumissa ei tarkoituksella väitetä.** Poistettujen ominaisuuksien sanat
  esiintyvät edelleen negatiivisissa testeissä, historiatiedoissa, käytöstäpoiston selityksissä,
  suojatussa what's-changed-opetuksessa, muuttumattomissa käännöksissä ja Apps
  -työkalun nimessä. Aktiiviset lesson-14 Sampling -toteutukset on poistettu; nimiä
  ei peitelty nollatuloksen keinotekoiseksi saavuttamiseksi.

### Layer 2:n uudelleenluotavat englanninkieliset lähdetiedostot

Luo alla luetelluilla generoiduilla kielillä nämä muuttuneet englanninkieliset lähdetiedostot uudelleen
älä muokkaa käännettyjä tiedostoja käsin:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Täsmäytä tai poista näiden poistettujen lähdetiedostojen vanhentuneet generoidut vastineet
käännöstyönkulun kautta:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Tätä työraporttia ja ei-Markdown-muotoista/kokoonpano-/ja testitiedostoa ei
tarvitse käännösten uudelleenluontia. Olemassa olevat generoidut linkit voivat jäädä vanhentuneiksi
kunnes työnkulku suoritetaan; tässä PR:ssä niitä ei väitetä korjatuiksi.

### Käännösten siivouspyyntö: estynyt

Jatkotoimena pyydettiin vanhentuneiden käännösten poistamista. Seurattujen polkujen tarkistus
löysi **165 aidosti orvoksi jäänyttä käännettyä tiedostoa**: kolmella yllä poistetulla englanninkielisellä README-polulla
on kullakin vastine kaikilla 55 generoidulla kielellä.
Kaikilla 55 käännetyllä lesson-14-juuritason README-tiedostolla on nyt englanninkielinen lähde (eli
korvaava huomautus), samoin 55 asiakasoppitunnilla, joissa on vanhentuneita Rust
-linkkejä. Nämä 110 tiedostoa on luotava uudelleen, ei poistettava kokonaan.

Dokumentoitu Co-op Translator -työnkulku ei ole tässä haarassa käytettävissä:
`.github/workflows/` sisältää vain `samples-ci.yml`. Tietovaraston aktiivisessa
työnkulkuluettelossa ei myöskään ole käännösten/siivoustyönkulkua. Siksi
automaattista siivousta ei voitu suorittaa. Generoituja tiedostoja ei muokattu käsin eikä käytetty
poistoskriptikiertotietä. Tietovaraston ylläpitäjien on palautettava
hyväksytty käännösprosessi, jotta 165 orvoksi jäänyttä tiedostoa voidaan täsmäyttää ja
vaikutuksen alaiset lähteet luoda uudelleen; tässä PR:ssä ei väitetä, että näin olisi tehty.

## Layer 3:n tulokset (ominaisuus-PR)

Päivämäärä: 2026-12-04. Uusissa esimerkeissä käytetään tietovaraston nykyisiä kohdeversiolukituksia
ensimmäisen tuen vähimmäisversioihin alentamisen sijaan. Generoituja käännöksiä ei muokata.

### Tilaton ydinesimerkki

Lisätty [03.17](../03-GettingStarted/17-stateless-core/README.md) Pythonilla,
TypeScriptillä ja C:llä# palvelimia ja SDK-asiakasohjelmia. Kaksi toisistaan riippumatonta HTTP-kuuntelijaa
käyttää rajattua prosessinsisäistä tallennustilaa; kolmas kuuntelija välittää pyynnöt vuorotellen.
Tämä osoittaa kuuntelijoiden välisten kahvojen toiminnan, ei erillisten prosessien pysyvää tallennustilaa.
Kaikki kuuntelijat käyttävät vain loopback-osoitetta. Julkiset opetustunnistetiedot eivät ole oikeita
todennustietoja, eikä `clientInfo` koskaan anna omistajaa.

| Toteutus | Uudet versiolukitukset | Koonti/ja ajon todisteet | Inspector 2.17.0, moderni STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Viisi testiä läpäisty Python 3.13.17:llä, käyttäen `-W error`; paikallinen httpx2 oli versio 2.16.2, joten täsmällisen versiolukituksen HTTP-validointi on **VAHVISTAMATTA** | `tools/list` ja `tools/call create_basket` läpäisi samassa diagnostiikkaympäristössä |
| TypeScript | modulaarinen asiakas/palvelin/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; viisi testiä läpäisty Node 26.14.0:llä | `tools/list` ja `tools/call create_basket` läpäisi |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 -koonti: nolla varoitusta/virhettä; viisi testiä läpäisty | `tools/list` ja `tools/call create_basket` läpäisi |

Komennot ovat kunkin kielen README-tiedostossa. Yhteinen vakiokirjastoon perustuva testiajuri
suorittaa todellisia SDK-toteutuksia ja tallentaa SDK-asiakasohjelmien todellista HTTP
-liikennettä. Se varmistaa löytämisen, metatiedot jokaisessa pyynnössä, täsmäävät reititys
otsakkeet, `complete`, yksityiset/nollan TTL:n työkaluluettelovihjeet ja vakaan työkalujärjestyksen,
tukematon versio (`-32022`), puuttuvat metatiedot (`-32602`), nimetyn otsakkeen
ristiriidan (`-32020`), replikoiden välisen jatkamisen, väärän omistajan estämisen, kielletyt
dokumenttiavaimet, idempotentit lisäykset ja paikallisen HTTP-rajan hylkäykset.
Uudet STDIO-prosessit testaavat avausversion hylkäämisen erikseen.

Katselmoinnissa havaittiin TypeScript-yhdyskäytävän virhe, jonka testitallentimen
otsakkeiden normalisointi peitti. Suorat paloittaiset pyynnöt toistivat HTTP 500 -virheen ennen
korjausta. Yhdyskäytävä poistaa nyt saapuvan `Transfer-Encoding` otsakkeen
yhdessä `Content-Length` kanssa ennen puskuroitua runkoa välittäessään `fetch`.
Yhteinen replikoiden välinen testi lähettää oikeita paloittaisia luonti- ja jatkamispyyntöjä
suoraan kaikkien kolmen yhdyskäytävän kautta ilman tallenninta.

Pythonin täsmällisen versiolukituksen palautus epäonnistui määritetyn välityspalvelimen kautta, koska se pysähtyy
versioon httpx2 2.16.2. Suojattu uudelleenyritys PyPI:hin löysi version 2.17.0, mutta epäonnistui TLS
-kättelyssä files.pythonhosted.org-palvelimeen. Versiolukituksia ei alennettu eikä TLS-varmennusta
poistettu käytöstä. Täsmällisten versiolukitusten CI meni myöhemmin läpi, kuten alla on kirjattu. C:n Inspectorin# sammutuksen lokit
sisältävät sen automaattisen tilauksen peruutuksen; komennot päättyvät koodiin nolla.
Tämä ei ole käytöstäpoistovaroitus eikä testattu tilaukset-oppitunti.

### Usean edestakaisen viestin esimerkki

Lisätty [03.18](../03-GettingStarted/18-multi-round-trip/README.md) samoilla kolmella
kielellä ja samoilla SDK:n/suoritusympäristön versiolukituksilla. Vain luku - `preview_note` työkalu
pyytää ei-arkaluonteista tyylivalintaa. Python-/ja TypeScript-esimerkeissä näytetään eksplisiittiset uudelleenyritykset;
C# käyttää SDK:n syötteenkäsittelijää. Kaikki asiakkaat odottavat valintaa.

| Toteutus | Tilasuojaus ja ominaisuuksien käsittely | Koonti/ja ajon todisteet | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, satunnainen avain, kutsujan/pyyntöön sidonta, kymmenen minuutin TTL; eksplisiittinen lomakeominaisuuden tarkistus | Viisi testiä läpäisty käyttäen `-W error`; paikallinen httpx2 2.16.2 tarkoittaa, että täsmällisen version 2.17.0 validointi on **VAHVISTAMATTA** | Modernin STDIO:n löytäminen ja `tools/list` läpäisi |
| TypeScript | SDK:n allekirjoitettu koodaus, satunnainen avain, kutsujan/metodiin sidonta, tarkistettu työkalun/aihe, TTL; SDK tarkistaa jokaisen uuden syötepyynnön | Koonti läpäisty; viisi testiä läpäisty | Modernin STDIO:n löytäminen ja `tools/list` läpäisi |
| C# | Väliaikainen, aikarajattu tietosuojaus, kutsujan/metodin/työkalun/aiheeseen sidonta; eksplisiittinen ominaisuuspoikkeus | Koonti: nolla varoitusta/virhettä; viisi testiä läpäisty | Modernin STDIO:n löytäminen ja `tools/list` läpäisi |

Kattavuuteen kuuluu raaka `input_required` ja `complete` tulos, puuttuva/vain URL:n sisältävä
lomakeominaisuus, kehotuksen uudelleen näyttämisen ominaisuustarkistukset, hyväksyminen/hylkääminen/peruuttaminen, virheellinen
tyyli, puuttuva vastaus, muokattu tila, vanheneminen, eri kutsuja/aihe ja
vain luku -esikatselun turvallinen toistaminen. Todellisia SDK-asiakasohjelmia testataan
STDIO:n ja HTTP:n kautta, mukaan lukien hylkääminen/peruuttaminen/ja tunnistamaton syöte. Tallennettu HTTP
-liikenne todistaa, että uudelleenyrityksissä käytetään uusia tunnisteita, tilan tarkka kaiku ja argumentit pysyvät muuttumattomina sekä että
`inputResponses`, lomakeominaisuudet, metatiedot ja reititysotsakkeet välittyvät.
Inspector-ajot osoittavat löytämisen, **eivät** vuorovaikutteisen suorituksen loppuun saattamista.

Python ja C# hylkäävät puuttuvan lomakeominaisuuden jokaisella työkalukutsulla. TypeScript
tarkistaa uuden syötepyynnön; aiemman vastauksen jälkeen saatu valmis tulos ei
vaadi uutta syöteominaisuuden tarkistusta. Mikään kieli ei käsittele tilan eheyttä
kertakäyttöisyyden valvontana. TypeScriptin tunnisteet allekirjoitetaan, niitä ei salata. Kaikki avaimet
ovat prosessikohtaisia; tuotantotason identiteettiä, pysyvää nonce-tallennusta, hajautettua
avainpalvelua tai ulkoista palveluntarjoajaa ei väitetä testatuksi.

### Jäljellä olevat puutteet ja validoinnin rajat

- P1-toteutus ja tuki ensisijaisille kielille ovat kunnossa. Pythonin täsmällisten
  riippuvuusversioiden suorittaminen on edelleen paikallisen ympäristön este, ei SDK:n puute;
  täsmällisten versiolukitusten Linux-CI molemmille uusille Python-esimerkeille läpäistiin myöhemmin.
  Layer 2:n Linux-CI asensi erikseen mcp 2.3.0:n ja läpäisi 47 yhteistä testiä
  ([ajon 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  mikä ei ole näyttöä näistä uusista esimerkeistä eikä httpx2 2.17.0:sta.
- P2-tilaukset, Tasks, OpenTelemetry-välitys, edistyneet JSON Schema
  -harjoitukset, välimuistiosumien eristys ja lisä-Appsien/todennuskielten yhtenäisyys
  on siirretty myöhemmäksi. Olemassa olevia TypeScriptin Apps-/ja CIMD-esimerkkejä ei ole kopioitu.
  Java 2.2:n modernin asiakasohjelman laajennusrajoite on edelleen erikseen
  todettu julkaisutiedotteen puute; uusia tukemattomia SDK-väitteitä ei päätelty.
- Molemmat esimerkkiperheet on rekisteröity olemassa olevaan esimerkkien CI-mekanismiin. Yhteisen
  ajurin muutokset valitsevat kaikki kuusi esimerkkiä; oppituntikohtaiset testit valitsevat
  vastaavat kolme kieliversiota. Valitsintestisarja läpäisee 53 testiä.
- Kaikki kahdeksan uutta README-tiedostoa läpäisevät markdownlint-cli2 0.24.2:n MD013-asetus poistettuna käytöstä,
  koska tämä tietovarasto ei aseta tiukkaa rivipituusrajaa. Riippuvuuksien
  `node_modules` dokumentaatio on jätetty pois.
- Englanninkieliset paikalliset kohteet ja otsakefragmentit tarkistetaan erillään
  ulkoisista URL-osoitteista ja generoiduista käännöksistä. Vaiheistettujen lähteiden auditointi tarkisti
  185 englanninkielistä tiedostoa ja 1 748 paikallista linkkiä: ei puuttuvia kohteita eikä virheellisiä
  fragmentteja; 1 087 ulkoista linkkiä ei noudettu. Ulkoisten HTTP-osoitteiden saatavuus ja
  generoitujen käännösten korjaaminen ovat edelleen **VAHVISTAMATTA** tässä; layer 2:n siivouksen
  esto on yhä voimassa. Koko tietovarastosta ei väitetä, ettei rikkinäisiä linkkejä olisi.
- Toistuva seurattujen tiedostojen mallin tarkistus löytää edelleen historiallisia selityksiä,
  negatiivisia testejä, olemassa olevaa yhteensopivuussisältöä ja generoituja käännöksiä.
  Uudet palvelimet eivät toteuta poistettuja toimintoja; yhteisen ajurin poissaolovarmistukset ovat
  tarkoituksellisia. Historiallista luetteloa ei poistettu
  kirjaimellisen nollaosumien tuloksen aikaansaamiseksi.

### Tietoturvan jatkotoimet

Avoimien ongelmien triagessa ei löytynyt tavallista avointa tietoturvavirheestä raportoivaa ongelmaa.
Dependabot-hälytykset 1599/1601 koskevat `python-dotenv==1.2.1` Pythonin
model-client- ja scoped-auth-ratkaisuja. Erillisessä commitissa molemmat lukitaan versioon 1.2.2,
joka on ensimmäinen korjauksen sisältävä julkaisu seuraaville haavoittuvuuksille:
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Kuusi kohdennettua model-client- ja/auth-testiä läpäisi varoitukset virheinä käsitellen.
Nämä esimerkit lataavat dotenv-tiedostoja; neuvoa-antavan tiedotteen koskettamien uudelleenkirjoitus-APIen
käyttöä ei löytynyt, joten esimerkkien haavoittuvuutta ei väitetä.

GitHubin reaaliaikaiset tarkistukset näyttävät hälytykset 1599/ja 1601 edelleen avoimina, kunnes tämä korjaus saavuttaa oletushaaran
ja tarkistus suoritetaan uudelleen. Hälytykset 1602/ja 1603 on nyt korjattu, kun lesson-14:n
poisto saavutti main-haaran; 1310 on jo korjattu. Hälytyksiä ei suljettu käsin.

Lopullinen npm-palautus paljasti lisäksi kaksi transitiivista `cross-spawn` neuvoa-antavaa tiedotetta
molemmissa uusissa TypeScriptin lukitustiedostoissa: kriittinen
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
ja vakava [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Molemmat koskevat ratkaistua versiota 7.0.6 ja ne on korjattu versiossa 7.1.0. Esimerkkien asiakasohjelmat
käynnistävät kiinteitä suoritettavia tiedostoja eivätkä hyväksy mielivaltaisia komentoja;
riippuvuuslöydös ei tarkoita, että esimerkkien hyväksikäyttö olisi osoitettu.

Määritetystä npm-peilistä puuttuu versio 7.1.0, ja suora TLS-yhteys npm-rekisteriin epäonnistui.
lesson-3.05:n nykyistä käytäntöä noudattaen molemmat uudet manifestit ohittavat nyt riippuvuuden
`cross-spawn` alkuperäisellä 7.1.0-julkaisuarkistolla, joka on sidottu muuttumattomaan commitiin
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Merkitty julkaisutunniste tarkistettiin
GitHubin kautta; tunnisteen GPG-allekirjoitusta ei ole varmennettu. npm loi lukitustiedostojen merkinnät ja
SHA-512-eheysarvot, ja `npm ci` arkisto varmennettiin. `npm ls cross-spawn`
raportoi kummassakin esimerkissä vain version 7.1.0. Molemmat koonnit ja kaikki kymmenen TypeScript-testiä
läpäistiin uudelleen. MCP SDK:n versiolukitukset pysyvät ennallaan.

Myöhempi `npm audit --json` epäonnistui HTTP 429 -virheeseen määritetyssä auditointivälityspalvelimessa.
Toisen esimerkin päällekkäistä auditointia ei yritetty tuon pyyntörajan jälkeen.
Siksi tuore täydellinen npm audit on **VAHVISTAMATTA**, eikä tämä ole nollahaavoittuvuuksien
väite; kyseisten kahden neuvoa-antavan tiedotteen versioalueet ja korjattu alkuperäinen versio
varmistettiin erikseen GitHubista.

### CI-näyttöä ominaisuus-PR:n avaamisen jälkeen

[Ajo 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
päättyi onnistuneesti revisiossa `271314b463f09e460101b68ab10130c1373491f5`,
ennen erillistä cross-spawn-jatkotoimea. Kaikki kuusi uuden esimerkin työpaikkaa läpäisivät.
Pythonin tilattoman esimerkin työpaikka `145239511138` asensi `httpx2==2.17.0` ja läpäisi
viisi testiä 5,978 sekunnissa; MRTR-työpaikka `145239511018` asensi saman täsmällisen versiolukituksen ja
läpäisi viisi testiä 9,536 sekunnissa. Tämä vahvistaa täsmällisten versioiden suorituksen näille
muuttumattomille Python-lähteille peittämättä paikallisen peilin rajoitetta.
Yhteisen Python-työpaikan `145239515462` dotenv 1.2.2 -asennus onnistui, ja 47 testiä läpäistiin.
Myöhemmät, pelkästään TypeScript-riippuvuuksiin liittyvät muutokset koottiin ja testattiin
uudelleen paikallisesti; tämä aiempi CI-ajo ei todista lopullisten lukitustiedostojen toimivuutta.

### Layer 3:n uudelleenluotavat englanninkieliset lähdetiedostot

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

Työraportti ja koodi/määritys/testitiedostot eivät vaadi kääntämistä.
Poistokerros on jo yhdistetty PR:llä 1353; ominaisuus-PR kohdistuu main-haaraan
ilman uudelleenpohjaamista tai kyseisten poistojen sisällyttämistä uudelleen.

## PR:ien erottelu ja käännösten uudelleenluonti

1. `chore(samples): migrate to MCP spec 2026-07-28`: tämä luettelo, jäljelle jäävät
   migraatiot, riippuvaiset testit/dokumentaatio ja todellinen validointinäyttö.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: hyväksytyn laajuuden
   poistot, korvaavia koskevat huomautukset, linkit ja testikokonaisuuden rekisteröinnit; luettele syyt.
3. `feat(samples): add MCP 2026-07-28 samples`: ensin P1-esimerkit, yksi commit kutakin
   uutta esimerkkiä kohti, ajettava kielipariteetti ja vasta sitten P2, jos se on tuettu ja varmennettu.

Jokaisessa PR:ssä on oltava siihen liittyvät taulukot ja todelliset versiomuutokset (mukaan lukien
”ei mitään”, jos lukitut versiot ovat jo samat), suoritusnäyttö, ratkaisemattomat puutteet ja
tarkat englanninkieliset tiedostot, joiden käännökset on luotava uudelleen.
Myöhemmät PR:t riippuvat edeltävästä kerroksesta; älä vie uutta sisältöä eteenpäin ennen kuin
poistokerros on tarkastettu. Älä yhdistä mitään PR:ää automaattisesti.

Kerroksen 1 todellinen englanninkielisten lähteiden luettelo löytyy kohdasta
[Kerroksen 1 tulokset](#english-files-needing-translation-regeneration); kerroksen 2
luettelo löytyy kohdasta [Kerroksen 2 tulokset](#english-sources-for-layer-2-regeneration).
Kerroksen 3 on lisättävä oma `git diff --name-only` luettelo. Vastaavat luodut
kielet ovat: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Myös tätä tilannekuvaa edeltävien englanninkielisten migraatioiden käännökset saattavat vaatia uudelleenluontia:
2 896 vastaavaa käännöstä sisältää edelleen protokollaterminologiaa. Tämä luku on
luettelointia koskeva merkintä, ei todiste siitä, että kaikki kyseiset käännökset olisivat virheellisiä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->