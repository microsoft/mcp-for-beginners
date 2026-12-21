# MCP algajate õpijuhend

Järgi viit etappi: MCP mõistmisest enda integratsiooni loomise, turvamise ja rakendamiseni
enda integratsioon. Alusta [põhi-README-st](./README.md), kasuta õppetundide
allolevat kaarti õpingute kavandamiseks ning hoia
[sõnastik](./00-Introduction/glossary.md) tundmatute terminite leidmiseks käepärast.

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spetsifikatsiooni ja lingitud õppekava sissepääsupunkte kontrolliti
3. detsembril 2026. Õppetunni sihtversioon ei taga, et iga
väline host või teenus seda toetab; järgi vastava õppetunni ühilduvusmärkusi.

## Vali oma õpitee

- **MCP on sulle uus:** Alusta etapist [Mõista](#stage-1-understand), seejärel läbi
  [Loo](#stage-2-build), [Turva](#stage-3-secure)ja
  [Rakenda](#stage-4-apply) enne, kui valid mõne [Süvitsi](#stage-5-go-further) teema.
- **Valikuline kiirtee:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Eeldatav aeg: 180–345 minutit (umbes 3–6 tundi), seadistamisele kuluvat aega arvestamata.** See tee
  jätab Loo etapi õppetunnid vahele; mine nende juurde tagasi [2. etapist](#stage-2-build) enne, kui hakkad
  tuginema LLM-klientidele, hosti integratsioonidele või kaugtranspordile.
- **Oled juba kohaliku serveri loonud:** Kontrolli Mõista ja Loo etapi vahe-eesmärke,
  seejärel alusta Turva etapist. Vali üks programmeerimiskeel, mitte kõik teostused.
- **Avastad võimalusi pilveühenduseta:** Läbi Mõista etapp ning Loo etapi kohaliku
  serveri/ja kliendi harjutused. Mudelipakkuja, identiteedipakkuja ja
  juurutamise harjutustel on eraldi eeltingimused; ära seadista teenuseid
  ainult selleks, et õppekava lugeda.

## Enne alustamist

Mõista etapp ei eelda MCP-kogemust ega pilvekontot. Loo etapi jaoks oska
muuta faili ja käivitada toetatud keeles terminalikäsku.
Kasuta [Alustamine](./03-GettingStarted/README.md) selle keele
käituskeskkonna, paketihalduri ja redaktori ettevalmistamiseks. Iga näite README sisaldab
vajalikke sõltuvusi ja käske.

Üks [host](./00-Introduction/glossary.md#host) haldab mudelile juurdepääsu ja õigusi;
selle [kliendid](./00-Introduction/glossary.md#client) suhtlevad
[serveritega](./00-Introduction/glossary.md#server). Mudel võib pakkuda välja
[tööriista](./00-Introduction/glossary.md#tool) väljakutse, kuid ta pole MCP-klient.
Alusta kohaliku kalkulaatoriga, enne kui ühendad pärisandmed või kirjutamisõigusega tööriistad.

**Tasemed kirjeldavad algteadmisi:** Algaja tähendab, et sul pole varasemat MCP-kogemust;
kesktase tähendab, et oskad luua ja uurida kohalikku tööriista; edasijõudnu tähendab, et
oskad seda ka testida ja selgitada selle autoriseerimise piire.

**Kõik ajad on kavandamiseks mõeldud hinnangud, mitte mõõdetud läbimisajad.** Arvesta
20–40 minutiga mõiste või juhtumiuuringu lugemiseks, 45–90 minutiga tavalise
praktilise õppetunni läbimiseks ja 60–120 minutiga edasijõudnute integratsiooni jaoks. Erandid on
allpool ära toodud. Ajad ei hõlma käituskeskkonna installimist, allalaadimisi, pilveressursside seadistamist
ega tõrkeotsingut. Navigeerimisindeksid ja alternatiivsed keelelahendused
ei ole täiendavad ajaliselt hinnastatud õppetunnid.

## Viie etapi õpitee

| Etapp | Eesmärk | Valmis edasi liikuma, kui oskad... |
| --- | --- | --- |
| [1. Mõista](#stage-1-understand) | Selgitada protokolli ja selle piire | Eristada hosti, klienti, serverit, tööriista, ressurssi ja prompti. |
| [2. Loo](#stage-2-build) | Käivitada ja uurida kohalikku serverit ja klienti | Kutsuda tööriista, uurida selle argumente ja tulemust ning selgitada transpordiviisi. |
| [3. Turva](#stage-3-secure) | Kaitsta juurdepääsu enne integratsiooni jagamist | Eristada autentimist autoriseerimisest ja tagasi lükata autoriseerimata toiming. |
| [4. Rakenda](#stage-4-apply) | Testida ja kasutada integratsiooni päris olukorras | Näidata edukat testi, selgitada tõrget ning põhjendada juurutamise kontrolle. |
| [5. Süvitsi](#stage-5-go-further) | Valida spetsialiseerumissuund või panustada | Läbida valitud haru ning dokumenteerida selle eeldused ja piirangud. |

Igal õppetunnil on allpool üks **põhietapp** . Kaustade numbrid jäävad samaks:
õppimisjärjekord ei ole lihtsalt kataloogide järjekord. Täiendavad näidiste ja lahenduste
README-failid kuuluvad vanemõppetunniga samasse etappi. Viiteid ja
sõnastikku võib kasutada uuesti igas etapis.

## 1. etapp: Mõista

**Eeltingimus:** MCP-kogemust pole vaja. **Tase:** Algaja.
Loe selles järjekorras; kasuta sõnastikku teatmematerjalina, mitte päheõppimiseks.

| Järjekord | Õppetund | Eeldatav aeg |
| --- | --- | --- |
| 1 | [00 Sissejuhatus](./00-Introduction/README.md) | 20–40 min |
| 2 | [01 Põhimõisted](./01-CoreConcepts/README.md) | 20–40 min |
| 3 | [2026-07-28 spetsifikatsioon](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min |

**Vahe-eesmärk:** Kirjelda, kuidas host kasutab klienti serveri väljakutse tegemiseks, ning too
üks näide igaühe kohta: [ressurss](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt)ja tööriist. Selgita, miks tööriista
kirjeldus ei anna luba selle käivitamiseks. Jätka Loo etapiga.

## 2. etapp: Loo

**Eeltingimus:** Mõista etapi vahe-eesmärk ja üks seadistatud programmeerimiskeskkond.
**Tase:** Algaja. Alusta
[keskkonna seadistamisest](./03-GettingStarted/README.md), seejärel järgi põhijärjekorda.
LLM-klient vajab selles õppetunnis kirjeldatud pakkuja konfiguratsiooni;
ära lisa mandaate lähtefailidesse.

| Järjekord | Õppetund | Eeldatav aeg |
| --- | --- | --- |
| 1 | [03.01 Sinu esimene server](./03-GettingStarted/01-first-server/README.md) | 45–90 min |
| 2 | [03.02 Klient](./03-GettingStarted/02-client/README.md) | 45–90 min |
| 3 | [03.03 LLM-iga klient](./03-GettingStarted/03-llm-client/README.md) | 45–90 min |
| 4 | [03.04 VS Code'i integratsioon](./03-GettingStarted/04-vscode/README.md) | 45–90 min |
| 5 | [03.05 stdio-transport](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min |
| Valikuline | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 min |
| Valikuline | [03.12 MCP-hostide seadistamine](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min |
| Valikuline – vajalik pilveühendus | [03.16 Mis on Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, tasulised ressursid) | 30–45 min |

Õppetunni 03.02 puhul on [täielikud kliendinäited](./03-GettingStarted/02-client/complete_examples.md)
valikuline lisamaterjal, mitte järjekordne ajaliselt hinnastatud põhietapp.

Valikulised õppetunnid harjutavad alternatiivsete hostide/tööriistade kasutamist, need pole eeltingimuseks
kõigile hilisematele õppetundidele. Järgi loetletud redaktori- ja kontonõudeid.
Kui sul pole mudelipakkuja kontot, tee esmalt läbi kohaliku serveri/ja kliendi
ning transpordi harjutused ja tule hiljem LLM-harjutuse juurde tagasi.

Inspectori jaoks kasuta parandatud versiooni 2.18.0 ja vali moodne protokoll.
Kui sinu registris seda versiooni pole, viitab
[Inspectori juhend](./03-GettingStarted/13-mcp-inspector/README.md) sellele
lähtekoodist koostatud CLI-alternatiivile. Ära kasuta selle asemel mõjutatud versiooni 2.17.0.

**Vahe-eesmärk:** Tee kliendi kaudu kalkulaatori väljakutse, uuri tulemust
ja selgita [stdio](./00-Introduction/glossary.md#stdio) võrreldes valikuga
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Soovi korral harjuta nüüd kohalikke kontrolle õppetunnist [03.08 Testimine](./03-GettingStarted/08-testing/README.md)
; selle põhietapp on Rakenda. Hoia autentimata näited kohalikuna
ning jätka enne tundlike andmete kasutamist või serveri jagamist Turva etapiga.

## 3. etapp: Turva

**Eeltingimus:** Loo etapi vahe-eesmärk. **Tase:** Praktiline töö on kesktasemel;
turvaülevaade sobib algajale. Täiendavate lugemismaterjalide
tasemed on allpool eraldi märgitud.
Enne rakendusse mandaatide lisamist loe turvaülevaade läbi.

| Järjekord | Õppetund | Eeldatav aeg |
| --- | --- | --- |
| 1 | [02 Turvaülevaade](./02-Security/README.md) | 20–40 min |
| 2 | [03.11 Lihtne autentimine](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min |
| 3 | [05 OAuthi autoriseerimine](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 min |

Entra harjutus vajab rentniku/rakenduse konfiguratsiooni, mida kirjeldatakse selle
README-s. Kui sul puudub vajalik juurdepääs, loe disain läbi ilma ressursse seadistamata.
Lihtne autentimine või eraldiseisev
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) näide ei asenda
MCP HTTP autoriseerimisvoogu.

Kasuta neid lisalugemisi vajaduse korral; kõik kuuluvad Turva etappi. Ettevõtetele mõeldud
kontrollnimekirjad on valikulised viited, mitte kohaliku serveri esmakordse käivitamise eeltingimused.

| Lugemine või harjutus | Tase | Eeldatav aeg |
| --- | --- | --- |
| [Turvalisuse head tavad](./02-Security/mcp-security-best-practices.md) | Kesktasemest edasijõudnuni | 30 min |
| [Turvakontrollid](./02-Security/mcp-security-controls.md) | Edasijõudnu | 40 min |
| [Heade tavade kiirjuhend](./02-Security/mcp-best-practices.md) | Kesktase | 30 min |
| [Azure Content Safety põhimõtted](./02-Security/azure-content-safety.md) | Algajast kesktasemeni | 20 min |
| [Azure Content Safety teostus](./02-Security/azure-content-safety-implementation.md) (disainiviide) | Kesktase | 20 min |
| [CIMD ja pärand-DCR-i võrdlus](./02-Security/samples/cimd-dcr-auth/README.md) | Edasijõudnu | 60–120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) kirjeldab
kliendi metaandmeid; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
on aegunud registreerimisalternatiiv.

**Vahe-eesmärk:** Selgita [autentimist](./00-Introduction/glossary.md#authentication)
ja [autoriseerimist](./00-Introduction/glossary.md#authorization), tee kindlaks,
millise teenuse jaoks juurdepääsutoken on mõeldud, ja näita kohalikus harjutuses, kuidas
autoriseerimata päring tagasi lükatakse. OAuthi ja Entra õppetunnid asuvad
siin, kuigi need on salvestatud moodulisse 05. Vaata need uuesti läbi enne
juurutamise õppetundi ning kõiki identiteedist sõltuvaid Süvitsi etapi integratsioone.

## 4. etapp: Rakenda

**Eeltingimus:** Turva etapi vahe-eesmärk. **Tase:** Kesktase.
Testimise ja juurutamise jaoks mine tagasi moodulisse 03, seejärel rakenda neid oskusi
moodulis 04, vaata töökindluse teemasid moodulis 08 ja vali juhtumiuuring moodulist 09.
Juurutamine eeldab õppetunnis nimetatud platvormipõhiseid eeltingimusi ja võib
tekitada kulusid; juurutamise kavandamine ei tõenda, et keskkond on selleks valmis.

| Järjekord | Õppetund | Eeldatav aeg |
| --- | --- | --- |
| 1 | [03.08 Testimine](./03-GettingStarted/08-testing/README.md) | 45–90 min |
| 2 | [03.09 Juurutamine](./03-GettingStarted/09-deployment/README.md) | 60–120 min |
| 3 | [04 Praktiline teostus](./04-PracticalImplementation/README.md) | 60–120 min |
| 4 | [04 Lehekülgede kaupa laadimine](./04-PracticalImplementation/pagination/README.md) | 45–90 min |
| Valikuline harjutus | [04 Puhverdamine](./04-PracticalImplementation/caching/README.md) | 30–45 min |
| 5 | [08 Head tavad](./08-BestPractices/README.md) | 20–40 min |
| Valikuline harjutus | [08 Töökindluse sidecar'id](./08-BestPractices/reliability-sidecars/README.md) | 60–120 min |
| Valikuline harjutus | [08 Tööriistade disain](./08-BestPractices/tool-design/README.md) | 60–90 min |
| 6 | [09 Juhtumiuuringute ülevaade](./09-CaseStudy/README.md) | 20–40 min |

Vali juhtumiuuring pärast põhiharjutusi. Need on alternatiivid, mitte
nõue juurutada kõiki viidatud teenuseid:

| Juhtumiuuring | Eeldatav aeg |
| --- | --- |
| [Reisibürood](./09-CaseStudy/travelagentsample.md) | 20–40 min |
| [Azure DevOps ja YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 min |
| [Dokumentatsiooniotsing, õppekavad ja redaktoriintegratsioon](./09-CaseStudy/docs-mcp/README.md) | 45–90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [GitHubi MCP register](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Sotsiaalmeedias avaldamine](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Kontrollpunkt:** Käivitage valitud näidise kontrollid, selgitage üht eeldatavat
tõrget ning määratlege selle välisteenuse ja õiguste nõuded.
Enne jagamist naaske jaotisse Secure ning korrake pärast konfiguratsiooni
muudatusi jaotise Testing toiminguid. Jätkake haruga Go further; kõiki harusid pole vaja läbida.

## 5. etapp: liigu edasi

**Alguspunkt:** Rakendage kontrollpunkti nõudeid ja allpool toodud haru eeltingimusi.
Valige oma eesmärki toetavad teemad, mitte ärge lugege kõiki edasijõudnute õppetunde
kataloogi järjekorras. Jaotised [edasijõudnute teemade register](./05-AdvancedTopics/README.md)
ja [näidiste register](./05-AdvancedTopics/samples/README.md) seovad lugemismaterjalid
nende teostustega. OAuth ja Entra jäävad jaotise Secure ülesannete hulka.

### Laiendage oma teostust

**Tase:** Edasijõudnutele. Alustage enda testitud kohalikust serverist.
Teenusepakkujal põhinevate teemade jaoks on vaja iga õppetunni juures nimetatud
mandaate ja ressursse; teenusepakkujalt otse genereerimine ei ole iganenud MCP Samplingu funktsioon.
Otsese genereerimise harjutuseks valige toetatud juurutus, mis ühildub
Responses API ja arutluse pingutuse sätetega. Kontrollige õppetunni
eeltingimusi ja kulusid; kohalikeks testideks pole pilvekontot vaja.

| Õppetund | Täiendav eeltingimus või fookus | Eeldatav aeg |
| --- | --- | --- |
| [03.10 Serveri kasutamise edasijõudnud võimalused](./03-GettingStarted/10-advanced/README.md) | Tööriistad, ressursid ja viibad | 60–120 min |
| [03.14 Kasutaja või mudeli küsimine (teisaldatud)](./03-GettingStarted/14-sampling/README.md) | Säilitatud vanade järjehoidjate jaoks; viib õppetunni 3.18 juurde (kasutajalt küsimine) ja õppetunni 5.6 või 3.3 juurde (mudelilt küsimine) | 5 min |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Apps-tuge toetav ühilduv host | 60–120 min |
| [03.16 Mis on Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (valikuline – nõuab pilveteenust) | Azure'i tellimus ja Toolboxiga Foundry projekt (tasulised ressursid) | 30–45 min |
| [03.17 Olekuta päringud ja selgesõnalised käepidemed](./03-GettingStarted/17-stateless-core/README.md) | Esimesed serveri-/ja kliendiõppetunnid; Python, TypeScript või C# (Java ja Rusti pordid hõlmavad ainult põhivahetust); pilveteenust pole vaja | 45–60 min |
| [03.18 Kasutaja sisend mitme päringuringi jooksul](./03-GettingStarted/18-multi-round-trip/README.md) | Olekuta päringud; Python, TypeScript või C#; mitte-tundlik kohalik sisend; Pythonis URL-režiim koos Java URL-režiimi ühilduvuskliendiga | 45–60 min |
| [03.19 Tellimused ja muutmissündmused](./03-GettingStarted/19-subscriptions/README.md) | Olekuta päringud ja vahemällu salvestamise labor; ainult Python; pilveteenust pole vaja | 30–45 min |
| [03.20 Novembri partneri migreerimine ja kasutatud protokolli tuvastamise tõendamine](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Olekuta päringud; Pythoni labor koos Pythoni, TypeScripti, C, Java#ja Rusti migreerimiskaartidega; pilveteenust pole vaja | 60–75 min |
| [05 Azure'i integratsioon](./05-AdvancedTopics/mcp-integration/README.md) | Azure'i konfigureerimine reaalseks tööks | 60–120 min |
| [05 Multimodaalsus](./05-AdvancedTopics/mcp-multi-modality/README.md) | Mudelite/valitud meediumite tugi teenusepakkuja poolt | 60–120 min |
| [05 OAuthi juurutusdisaini lisa](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (valikuline) | [Kohalik OAuthi õppetund](./05-AdvancedTopics/mcp-oauth2-demo/README.md) ja [juhtumiuuringud](./09-CaseStudy/README.md) | 60–120 min |
| [05 Selgesõnaline kontekst](./05-AdvancedTopics/mcp-root-contexts/README.md) | Ressursside URI-d ja autoriseerimine | 60–120 min |
| [05 Marsruutimine](./05-AdvancedTopics/mcp-routing/README.md) | Päringute töötlemine ja tööriistade skeemid | 60–120 min |
| [05 Mudeli otsekutsumine](./05-AdvancedTopics/mcp-sampling/README.md) | Selgesõnaline mudeliteenuse pakkuja konfiguratsioon, kulupiirangud ja nõusolek | 60–120 min |
| [05 Skaleerimine](./05-AdvancedTopics/mcp-scaling/README.md) | Rakendage töökindluse ja juurutamise õppetunde | 60–120 min |
| [05 Turvalisuse tugevdamine](./05-AdvancedTopics/mcp-security/README.md) | Vaadake kõigepealt uuesti jaotist Secure | 60–120 min |
| [05 Veebiotsingu tööriista näidis](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI mandaadid reaalajas otsinguks | 60–120 min |
| [05 Reaalajas voogedastus](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Voogedastusega HTTP ja tühistamine | 60–120 min |
| [05 Reaalajas otsing](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Otsingu töövoog ja tulemuste töötlemine | 60–120 min |
| [05 Foundry agendi integratsioon](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Foundry konfigureerimine reaalajas integratsiooniks | 60–120 min |
| [05 Konteksti kujundamine](./05-AdvancedTopics/mcp-contextengineering/README.md) | Selgesõnaline kontekst ja tööriistade tulemused | 60–120 min |
| [05 Kohandatud transpordid](./05-AdvancedTopics/mcp-transport/README.md) | Standardsed transpordid ja JSON-RPC | 60–120 min |
| [05 Protokolli funktsioonid](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avastamine, metaandmed ja vead | 60–120 min |
| [05 Võistlev mitme agendi arutlus](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Agentide orkestreerimine ja piiratud juurdepääs tööriistadele | 60–120 min |
| [05.18 Majutatud agent koos Foundry Toolboxiga](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (valikuline – nõuab pilveteenust) | Õppetund 03.16; Azure'i tellimus, Toolboxiga Foundry projekt ja juurutatud mudel (tasulised ressursid); ainult Python või .NET | 60–90 min |
| [05.19 Beetalaiendused: Skills, Server Cards ja Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (valikaine) | Protokolli funktsioonid; ainult Python; kohalik poll-režiimi Events-fixture | 45–60 min |
| [05.20 Tasks-laiendus: tagasta ülesanne, mitte lubadus](./05-AdvancedTopics/mcp-tasks/README.md) | Protokolli funktsioonid; Python või C#; kohalik ülesannete salvesti | 60–75 min |
| [05.21 Lüüsipoliitika: volita päring, mille lüüs tegelikult edasi saadab](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Olekuta päringud ja OAuthi põhialused; Python või TypeScript; kohalik väljastaja; valikulist APIM-i poliitikat ei rakendata | 75–90 min |
| [05.22 Ettevõtte autentimine: kes selle loa väljastas ja kellele?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuthi põhialused ja [turvalisuse õppetund](./02-Security/README.md); Python või TypeScript; ainult kohalikud väljastajad, Entra ega Okta rentnikku pole vaja | 60–90 min |

### Õppige kogukonnalt

**Tase:** Kesktase. Võtke kaasa konkreetne küsimus või väike muudatus, mida arutada.
Lugege kõigepealt 06 ja seejärel 07; kasutage serverijuhendit viitena, mitte kõigi loetletud integratsioonide
heakskiiduna.

| Õppetund | Eeldatav aeg |
| --- | --- |
| [06 Kogukonna panused](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Avastamine ei ole sama mis usaldamine](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Varase kasutuselevõtu õppetunnid](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Microsofti MCP-serverite juhend](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Koostage täielik töövoog

**Tase:** Kesktase. Järgige
[10. mooduli eeltingimusi](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
Pythoni, Giti, redaktori ja valitud brauseri/mudeliharjutuste jaoks.
Läbige need laborid järjekorras:

| Labor | Eeldatav aeg |
| --- | --- |
| [10.1 Tutvuge mudelite ja agentidega](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Ühendage brauseriagent](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Koostage ilmaserver](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Automatiseerige arenduse töövoog](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Lisage andmebaasist otsimine

**Tase:** Edasijõudnutele. Kasutage
[andmebaasi ja RAG-labori ülevaadet](./11-MCPServerHandsOnLabs/README.md)
võrguühenduseta harjutuste või konfigureeritud PostgreSQL-i/jaoks Azure'is.
Õppige tundma [RAG-i](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
ja [manuseid](./00-Introduction/glossary.md#embedding) rakenduse kontseptsioonidena,
mitte täiendavate MCP primitiividena. Läbige laborid järjekorras; nende abil koostate ühe rakenduse.

| Labor | Eeldatav aeg |
| --- | --- |
| [11.00 Sissejuhatus](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Arhitektuur](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Turvalisus](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Seadistamine](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Andmebaas](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 MCP-server](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Tööriistad](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Semantiline otsing](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Testimine](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Juurutamine](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Valikaine: kaks päriselt töötavat koopiat](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Seire](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Head tavad](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Tutvuge mõne teise hostiga

**Tase:** Kesktase. Kasutage
[tööriistade ülevaadet](./12-tooling/README.md) ja kontrollige enne serveri ühendamist hosti toetatud
protokolli versiooni ning õiguste mudelit.

| Õppetund | Eeldatav aeg |
| --- | --- |
| [12.01 MCP GitHub Copiloti rakenduses](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Kontrollpunkt:** Selgitage, mida teie valitud haru lisab, korrake selle kohalikku
harjutust, kui see on saadaval, ning eristage kohalikke fixture'eid teenusepakkuja
reaalsest käitumisest. Transpordi, mandaatide, andmetele juurdepääsu või kõrvalmõjude
muutmisel naaske jaotistesse Testing ja Secure.

## Jätkake õppimist

Kasutage [sõnastikku](./00-Introduction/glossary.md) mõistete selgitamiseks,
[MCP ametlikku dokumentatsiooni](https://modelcontextprotocol.io/) protokollijuhiste saamiseks
ning [MCP GitHubi organisatsiooni](https://github.com/modelcontextprotocol)
SDK-de ja spetsifikatsiooni arendamise jälgimiseks.

Väikese täiustuse tegemiseks järgige juhiseid
[Kogukonna panused](./06-CommunityContributions/README.md).
Õppekava sisaldab keelepõhiseid näidiseid, lähtekoodi illustratsioone ja
automaatselt loodud tõlkeid; kasutage lähtekoodi muutmise lähtekohana
ingliskeelset õppetundi ja selle näidise README-faili.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->