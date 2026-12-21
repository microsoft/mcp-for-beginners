# Mudeli konteksti protokoll (MCP) algajatele

![MCP algajatele](../../translated_images/et/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHubi kaasautorid](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHubi probleemid](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHubi tõmbetaotlused](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Tõmbetaotlused on teretulnud](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP edetabel](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHubi jälgijad](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHubi harud](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHubi tärnid](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

See avatud lähtekoodiga õppekava tutvustab mudeli konteksti protokolli põhialuseid (MCP) päriseluliste mitmekeelsete näidete kaudu &#46;NET&#45;is (C#), Java, TypeScripti, JavaScripti, Rusti ja Pythoniga&#46; See on mõeldud arendajatele ning keskendub praktilistele tehnikatele modulaarsete, skaleeritavate ja turvaliste tehisintellekti töövoogude loomiseks alates esimesest päringupõhisest serverist kuni avastamise, autoriseerimise, testimise, juurutamise, suunamise ja skaleerimiseni&#46;

## Mida õpite

- Selgitage MCP hoste, kliente, servereid ja nende võimalusi&#46;
- Selgitage, kuidas MCP olekuta päringupõhine mudel töötab&#58; seadistatavat seanssi pole ning serverid kirjeldavad end `server/discover`abil ja iga päring sisaldab oma metaandmeid&#46;
- Looge ja testige MCP server ning ühendage klient&#46;
- Rakendage MCP rakendustes turbetavasid&#46;
- Kasutage MCP&#45;d praktilistes projektides ja tutvuge täpsemate mustritega&#46;

## Alustamine

Teil on vaja programmeerimise algteadmisi, [Giti](https://git-scm.com/downloads), [Visual Studio Code&#39;i](https://code.visualstudio.com/)ja [Node&#46;js 26&#46;14&#46;0 LTS&#45;i](https://nodejs.org/dist/v26.14.0/), mis sisaldab npm&#45;i&#46;

1. Kloonige hoidla ja avage see VS Code&#39;is&#58;

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Tõlgeteta allalaadimiseks kasutage juhiseid [Mitmekeelne tugi](#multi-language-support).
2. Installige ja ehitage [TypeScripti esimese serveri näidis](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Käivitage `npm run inspector` näidise juhiste järgi&#46; Kasutage paigatud Inspector 2&#46;18&#46;0 väljalaset, valige kaasaegne protokoll, looge ühendus ja käivitage `add` koos `1` ja `2`; tulemuseks peaks olema `3`&#46; Tööriista ja 2&#46;17&#46;0 turvanõuannet selgitab [Inspectori juhend](./03-GettingStarted/13-mcp-inspector/README.md) &#46;

   Kui Inspectori pakett pole teie registris saadaval, järgige [lähtekoodist ehitamise juhiseid](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)ning käivitage see käsk näidise kataloogist, asendades `<inspector-cli-path>` ehitatud CLI tee asukohaga&#58;

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4&#46; Jätkake [esimese serveri õppetükiga](./03-GettingStarted/01-first-server/README.md) ja [õppeteekonnaga](#your-learning-journey)&#46; Teise keele kasutamiseks valige [kalkulaatori näidis](#basic-mcp-calculator-samples), näiteks [Pythoni kalkulaator](./03-GettingStarted/samples/python/README.md).

## MCP versioon

See õppekava põhineb [MCP spetsifikatsioonil 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28)&#46; MCP kasutab kuupäevapõhiseid protokolliversioone; vt [spetsifikatsiooni versioonimine](https://modelcontextprotocol.io/specification/versioning) ja [MCP muudatused](./01-CoreConcepts/mcp-2026-07-28.md) üksikasjade saamiseks&#46;

Versioon `2026-07-28` eemaldab `initialize` käepigistuse ja `Mcp-Session-Id` protokolliseansi&#46; Tööriista kutsumiseks ei avata seanssi&#58; iga päring sisaldab protokolli versiooni ja kliendi võimalusi ning klient võib esmalt kutsuda `server/discover` et teada saada, mida server toetab&#46; Rakendused võivad endiselt oma olekut säilitada; MCP lihtsalt ei nõua, et protokoll seda edastaks&#46; Õppetükid, milles kasutatakse teadlikult varasemat käitumist, märgivad selle pärandkäitumisena&#46;

## Praegune olek

4&#46; detsembri 2026 seisuga põhinevad moodulite 00–12 õppetükid ja esimese osapoole näidised MCP&#45;l `2026-07-28`&#46; Õppetükkides mainitud välised serverid, hostid ja teenusepakkujad võivad toetada teisi versioone&#46;

- **Automaattestid:** Töövoog [Näidiste valideerimine](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([määratluses](../../.github/workflows/samples-ci.yml)) läbis 60 tööd `main` versioonis `7977ad14`; üks tingimuslik töö jäeti vahele&#46; See hõlmab Rusti, Java, JavaScripti ja TypeScripti, &#46;NET&#45;i ning Pythonit&#46; Mõned tööd on jagatud testikomplektid, mis katavad mitu näidist&#46; Hilisemad muudatused valideeritakse nende enda tõmbetaotlustes&#46;
- **Mida kontrollid ei tõesta:** Kontrollid käivitavad võrguühenduseta ehitused ja testid&#46; Need ei käivita kõiki õppetükkide koodinäiteid ega testi reaalajas mudeli&#45; või pilveteenusepakkujaid, sisselogimisvooge ega graafilisi tööriistu&#46; Vaadake iga õppetüki eeltingimustest, millised sammud nõuavad teie enda kontosid või ressursse&#46;
- **Üksikasjad ja ajalugu:** Muudatuste logis [on õppekava muudatused loetletud kuupäeva järgi&#46; Paranduste](./changelog.md) aruanne [kirjeldab kontrollimise ulatust ja allesjäänud puudujääke ning](./REMEDIATION_REPORT.md) auditi [aruanne](./AUDIT_REPORT.md) on 2&#46; detsembri ajalooline lähteolukord&#46;
- **Tõlked:** Käsitsi uuendatakse ainult ingliskeelseid faile&#46; Tõlgitud koopiad luuakse automaatselt ja need võivad viimastest ingliskeelsetest muudatustest maha jääda&#46;

## Teie õppeteekond

Läbige need etapid järjest või valige teema õppekava tabelist&#46;

1. **Saage aru:** Alustage [sissejuhatusest](./00-Introduction/README.md) ja [põhimõistetest](./01-CoreConcepts/README.md).
2. **Looge:** looge [esimene server](./03-GettingStarted/01-first-server/README.md), [klient](./03-GettingStarted/02-client/README.md)ja [LLM&#45;klient](./03-GettingStarted/03-llm-client/README.md)&#46; Seejärel tutvuge teemadega [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [voogedastusega HTTP kaudu](./03-GettingStarted/06-http-streaming/README.md)ja [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)&#46; Soovi korral proovige [Foundry Toolkitit](./03-GettingStarted/07-aitk/README.md) ja teisi [MCP hoste](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Turvake:** uurige [turvalisust](./02-Security/README.md), [lihtsat autentimist](./03-GettingStarted/11-simple-auth/README.md), [OAuthi](./05-AdvancedTopics/mcp-oauth2-demo/README.md)ja [Microsoft Entra ID&#45;d](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Rakendage:** tutvuge [testimise](./03-GettingStarted/08-testing/README.md), [juurutamise](./03-GettingStarted/09-deployment/README.md), [praktilise teostuse](./04-PracticalImplementation/README.md), [parimate tavadega](./08-BestPractices/README.md)ja [juhtumiuuringutega](./09-CaseStudy/README.md).
5. **Minge kaugemale:** Valige ülejäänud teemade hulgast [täpsemad teemad](./05-AdvancedTopics/README.md), [kogukonna panused](./06-CommunityContributions/README.md), [varase kasutuselevõtu õppetunnid](./07-LessonsfromEarlyAdoption/README.md), [töötuba](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [andmebaasilaborid](./11-MCPServerHandsOnLabs/README.md)ja [tööriistad](./12-tooling/README.md)&#46; Soovi korral tutvuge teemadega [serverite täpsem kasutamine](./03-GettingStarted/10-advanced/README.md), [MRTR&#45;i esilekutsumine](./05-AdvancedTopics/mcp-protocol-features/README.md)ja [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Täielik õppekava

Ajad on ligikaudsed planeerimishinnangud, mitte mõõdetud kestused, ning need ei hõlma seadistamist, allalaadimist ega pilveressursside ettevalmistamist&#46; Indeksid on navigeerimiseks, mitte täiendavate ajastatud õppetükkidena&#46; **Algaja tase** eeldab, et teil puudub MCP&#45;kogemus; **kesktase** eeldab, et oskate luua kohaliku tööriista; **edasijõudnu tase** eeldab, et oskate tööriista turvata ja testida&#46; Iga lingitud õppetükk kirjeldab oma eeltingimusi&#46;

| Moodul | Teema | Kirjeldus | Link | Tase | Hinnanguline aeg |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP sissejuhatus | Ülevaade mudeli konteksti protokollist ja selle tähtsusest tehisintellekti töövoogudes | [Loe edasi](./00-Introduction/README.md) | Algaja | 20–40 min |
| 0.1 | MCP sõnastik | Hostide, klientide, serverite, avastamise, autoriseerimise ja muude põhimõistete lihtsad selgitused | [Sõnastik](./00-Introduction/glossary.md) | Algaja | Teatmik |
| 01 | Põhimõistete selgitus | MCP põhimõistete põhjalik käsitlus | [Loe edasi](./01-CoreConcepts/README.md) | Algaja | 20–40 min |
| 1.1 | MCP muudatused (2026-07-28) | Olekuta protokoll, laienduste raamistik ja funktsioonide aegumine praeguses spetsifikatsioonis | [Juhend](./01-CoreConcepts/mcp-2026-07-28.md) | Algaja | 20–40 min |
| 02 | MCP turvalisus | Turbeohud ja parimad tavad; ettevõtetele mõeldud kontrollnimekirjad on valikulised | [Loe edasi](./02-Security/README.md) | Algaja | 20–40 min |
| 2.1 | CIMD&#45; ja DCR&#45;autoriseerimine | Võrrelge eelistatud CIMD registreerimist aegunud DCR&#45;i varuvariandiga, kasutades kaitstud MCP serverit | [Näidis](./02-Security/samples/cimd-dcr-auth/README.md) | Edasijõudnu | 60–120 min |
| 03 | MCP&#45;ga alustamine | Keskkonna seadistamine, lihtsad serverid/kliendid, integratsioon | [Loe edasi](./03-GettingStarted/README.md) | Algaja | Navigeerimine |
| 3.1 | Esimene server | Looge oma esimene MCP server | [Juhend](./03-GettingStarted/01-first-server/README.md) | Algaja | 45–90 min |
| 3.2 | Esimene klient | Arendage lihtne MCP klient | [Juhend](./03-GettingStarted/02-client/README.md) | Algaja | 45–90 min |
| 3.3 | LLM&#45;iga klient | Integreerige suured keelemudelid | [Juhend](./03-GettingStarted/03-llm-client/README.md) | Algaja | 45–90 min |
| 3.4 | VS Code&#39;i integratsioon | Kasutage MCP servereid VS Code&#39;is | [Juhend](./03-GettingStarted/04-vscode/README.md) | Algaja | 45–90 min |
| 3.5 | stdio&#45;server | Looge stdio&#45;edastust kasutavaid servereid | [Juhend](./03-GettingStarted/05-stdio-server/README.md) | Algaja | 45–90 min |
| 3.6 | HTTP voogedastus | Rakendage MCP&#45;s HTTP voogedastus | [Juhend](./03-GettingStarted/06-http-streaming/README.md) | Algaja | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Kasutage Microsoft Foundry Toolkiti koos MCP&#45;ga | [Juhend](./03-GettingStarted/07-aitk/README.md) | Algaja | 45–90 min |
| 3.8 | Testimine | Testige oma MCP serveri teostust | [Juhend](./03-GettingStarted/08-testing/README.md) | Kesktase | 45–90 min |
| 3.9 | Juurutamine | Juurutage MCP serverid tootmiskeskkonda | [Juhend](./03-GettingStarted/09-deployment/README.md) | Kesktase | 60–120 min |
| 3.10 | Serverite täpsem kasutamine | Kasutage serverite täpsemaid võimalusi ja täiustage arhitektuuri | [Juhend](./03-GettingStarted/10-advanced/README.md) | Edasijõudnu | 60–120 min |
| 3.11 | Lihtne autentimine | Peatükk, mis tutvustab autentimist algusest peale ja RBAC&#45;i | [Juhend](./03-GettingStarted/11-simple-auth/README.md) | Kesktase | 60–120 min |
| 3.12 | MCP hostid | Seadistage Claude Desktop, Cursor, Cline ja teised MCP hostid | [Juhend](./03-GettingStarted/12-mcp-hosts/README.md) | Algaja | 45–90 min |
| 3.13 | MCP Inspector | Siluge ja testige MCP servereid Inspectori tööriistaga | [Juhend](./03-GettingStarted/13-mcp-inspector/README.md) | Algaja | 30–45 min |
| 3.14 | Küsige kasutajalt või mudelilt (teisaldatud) | Vanade järjehoidjate jaoks&#58; küsige kasutajalt jaotises 3&#46;18, mudelilt jaotises 5&#46;6 või 3&#46;3 | [Kuhu edasi](./03-GettingStarted/14-sampling/README.md) | Teatmik | 5 min |
| 3.15 | MCP Apps | Looge MCP Appse | [Juhend](./03-GettingStarted/15-mcp-apps/README.md) | Edasijõudnu | 60–120 min |
| 3.16 | Mis on Foundry Toolbox? | **Valikuline – nõuab pilve.** Loetlege Microsoft Foundry tööriistakasti tööriistad MCP Inspectori ja Pythoniga; vajalik on Azure (tasulised ressursid) | [Juhend](./03-GettingStarted/16-foundry-toolbox/README.md) | Kesktase | 30–45 min |
| 3.17 | Olekuta päringud ja selgesõnalised käepidemed | Avastamine, metaandmed, päringupõhised korvid ja kaks koopiat järjestikuse marsruutimise taga; Python, TypeScript, C#, lisaks Java ja Rusti teostused põhivahetusprotokollile | [Juhend](./03-GettingStarted/17-stateless-core/README.md) | Kesktase | 45–60 min |
| 3.18 | Mitme edasi-tagasi päringuga kasutajasisend | Kasutaja kaasamine, selgesõnaline nõusolek, kaitstud jätkuolek ja turvalised korduskatsed; URL-režiim küsib brauseris ilma mandaate avaldamata; Python, TypeScript, C#, lisaks Java URL-režiimi ühilduv klient | [Juhend](./03-GettingStarted/18-multi-round-trip/README.md) | Kesktase | 45–60 min |
| 3.19 | Tellimused ja muutmissündmused | Kuula muudatusi, kinnita nende kättesaamist, filtreeri, alusta katkenud voo järel uuesti kuulamist ja väldi korduskatsete dubleerimist toiminguvõtme abil; Python | [Juhend](./03-GettingStarted/19-subscriptions/README.md) | Kesktase | 30–45 min |
| 3.20 | Migreeri novembrikuu partner | Kontrolli vana ja uut partnerit, kasuta varuvarianti ainult siis, kui see on lubatud, ning ära kunagi kasuta seda autoriseerimisvea korral; tõenda võrgupäringu jäljega, milline versioon käivitati; Pythoni labor koos migratsioonikaartidega Pythonile, TypeScriptile ja C-le#, Java ja Rusti jaoks | [Juhend](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Edasijõudnutele | 60–75 min |
| 04 | Praktiline teostus | SDK-d, silumine, testimine, korduvkasutatavad prompt-mallid | [Loe edasi](./04-PracticalImplementation/README.md) | Kesktase | 60–120 min |
| 4.1 | Lehekülgede kaupa laadimine | Suurte tulemikogumite käsitlemine kursoripõhise lehekülgede kaupa laadimise abil | [Juhend](./04-PracticalImplementation/pagination/README.md) | Kesktase | 45–90 min |
| 4.2 | Puhverdamine | Kataloogi puhverdamine nii, et rentnike andmeid ei jagataks: `ttlMs`, `cacheScope`, autoriseerimiskonteksti põhised privaatsed puhvrid ja muudatuste korral kehtetuks tunnistamine | [Juhend](./04-PracticalImplementation/caching/README.md) | Kesktase | 30–45 min |
| 05 | MCP täpsemad teemad | Mitmemodaalne tehisintellekt, skaleerimine, ettevõttekasutus | [Loe edasi](./05-AdvancedTopics/README.md) | Edasijõudnutele | Navigeerimine |
| 5.1 | Azure'i integratsioon | MCP integreerimine Azure'iga | [Juhend](./05-AdvancedTopics/mcp-integration/README.md) | Edasijõudnutele | 60–120 min |
| 5.2 | Mitmemodaalsus | Mitme modaalsusega töötamine | [Juhend](./05-AdvancedTopics/mcp-multi-modality/README.md) | Edasijõudnutele | 60–120 min |
| 5.3 | OAuth2 demo | OAuth2 autentimise juurutamine | [Juhend](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Kesktase | 60–120 min |
| 5.4 | Selgesõnaline kontekst | Kasuta argumente, ressursi URI-sid ja serveri loodud käepidemeid; pärandfunktsioon Roots on MCP-s aegunud `2026-07-28` | [Juhend](./05-AdvancedTopics/mcp-root-contexts/README.md) | Edasijõudnutele | 60–120 min |
| 5.5 | Marsruutimine | MCP marsruutimisstrateegiad | [Juhend](./05-AdvancedTopics/mcp-routing/README.md) | Edasijõudnutele | 60–120 min |
| 5.6 | Kutsu mudelit otse | Loo vastus otse mudelipakkuja abil, seades kulupiirangud ja küsides eraldi nõusoleku; pärandfunktsioon Sampling on MCP-s aegunud `2026-07-28` | [Juhend](./05-AdvancedTopics/mcp-sampling/README.md) | Edasijõudnutele | 60–120 min |
| 5.7 | Skaleerimine | MCP teostuste skaleerimine | [Juhend](./05-AdvancedTopics/mcp-scaling/README.md) | Edasijõudnutele | 60–120 min |
| 5.8 | Turvalisus | Täpsemad turvalisusega seotud kaalutlused | [Juhend](./05-AdvancedTopics/mcp-security/README.md) | Edasijõudnutele | 60–120 min |
| 5.9 | Veebiotsing | Veebiotsingu võimaluste juurutamine | [Juhend](./05-AdvancedTopics/web-search-mcp/README.md) | Edasijõudnutele | 60–120 min |
| 5.10 | Reaalajas voogedastus | Reaalajas voogedastuse funktsionaalsuse loomine | [Juhend](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Edasijõudnutele | 60–120 min |
| 5.11 | Reaalajas otsing | Reaalajas otsingu juurutamine | [Juhend](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Edasijõudnutele | 60–120 min |
| 5.12 | Entra ID autentimine | Autentimine Microsoft Entra ID abil | [Juhend](./05-AdvancedTopics/mcp-security-entra/README.md) | Kesktase | 60–120 min |
| 5.13 | Foundry integratsioon | Integreerimine Microsoft Foundryga | [Juhend](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Edasijõudnutele | 60–120 min |
| 5.14 | Konteksti kujundamine | Tõhusa konteksti kujundamise võtted | [Juhend](./05-AdvancedTopics/mcp-contextengineering/README.md) | Edasijõudnutele | 60–120 min |
| 5.15 | MCP kohandatud transport | Kohandatud transpordi teostused | [Juhend](./05-AdvancedTopics/mcp-transport/README.md) | Edasijõudnutele | 60–120 min |
| 5.16 | Protokolli funktsioonid | Edenemisteavitused, tühistamine, ressursimallid | [Juhend](./05-AdvancedTopics/mcp-protocol-features/README.md) | Edasijõudnutele | 60–120 min |
| 5.17 | Vastandlik arutlus mitme agendiga | Kaks agenti vaidlevad ühiste MCP tööriistade abil vastandlike seisukohtade poolt; hindajaks on kohtunikagent | [Juhend](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Edasijõudnutele | 60–120 min |
| 5.18 | Foundry Toolboxi kasutav hostitud agent | **Valikuline – vajalik on pilv.** Pythoni või .NET-i hostitud agent, mis kasutab Foundry tööriistakasti koos kutsuja poolel tehtava kinnituskontrolli, versiooni fikseerimise ja tööriistaotsinguga; vajab Azure'it (tasulised ressursid) | [Juhend](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Edasijõudnutele | 60–90 min |
| 5.19 | Beet laiendused | **Valikaine.** Võrdle Skillsi, Server Cardsi ja Eventsi elutsükli etappide kaupa; käivita kohalik küsitlusrežiimi Eventsi testseadistus | [Juhend](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Edasijõudnutele | 45–60 min |
| 5.20 | Tasks-laiendus | Tagasta ülesanne, mitte lubadus: luba see, küsi olekut, anna sisend, tühista ja jätka pärast taaskäivitamist (Beet laiendus); Python, C# | [Juhend](./05-AdvancedTopics/mcp-tasks/README.md) | Edasijõudnutele | 60–75 min |
| 5.21 | Lüüsi poliitika | Autoriseeri päring, mille lüüs tegelikult edasi saadab: kontrolli marsruutimist ja `Mcp-Param-*` päiseid päringu sisu suhtes, autoriseeri tokeni alusel, nõua laiemaid skoobe, edasta W3C jälgimiskontekst ja korda kaotatud kirjutustoiminguid turvaliselt; Python, TypeScript; valikuline APIM-i poliitika | [Juhend](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Edasijõudnutele | 75–90 min |
| 5.22 | Ettevõtte autentimine (valikaine) | Kes selle tokeni väljastas ja kelle jaoks? Võrdle kasutaja delegeerimist, kliendi mandaate (M2M) ja Enterprise-Managed Authorizationi ID-JAG-i vahetust väljastaja ning sihtrühma järgi, kasutades ainult kohalikke väljastajaid; Python, TypeScript | [Juhend](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Edasijõudnutele | 60–90 min |
| 06 | Kogukonna panused | Kuidas panustada MCP ökosüsteemi | [Juhend](./06-CommunityContributions/README.md) | Kesktase | 20–40 min |
| 6.1 | Avastamine ei tähenda usaldust | Valideeri registrikirje, fikseeri tööriistade definitsioonid ning hoia avastamine õiguste andmisest lahus | [Juhend](./06-CommunityContributions/discover-vs-trust/README.md) | Kesktase | 45–60 min |
| 07 | Varajase kasutuselevõtu kogemused | Praktilised teostuslood | [Juhend](./07-LessonsfromEarlyAdoption/README.md) | Kesktase | 20–40 min |
| 7.1 | Microsofti MCP-serverid | Tutvu Microsofti MCP-serverite näidetega | [Juhend](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Kesktase | 20–40 min |
| 08 | MCP head tavad | Jõudlus, tõrketaluvus, vastupidavus | [Juhend](./08-BestPractices/README.md) | Kesktase | 20–40 min |
| 8.1 | Töökindluse kõrvalkomponendid | Tutvu töökindluse mustritega | [Juhend](./08-BestPractices/reliability-sidecars/README.md) | Kesktase | 60–120 min |
| 8.2 | Tööriista kujundamine | Kujunda tööriistu, mille mudel suudab valida ja mida klient saab usaldada: struktureeritud tulemused, skeemipiirangud, fikseeritud definitsioonid | [Juhend](./08-BestPractices/tool-design/README.md) | Kesktase | 60–90 min |
| 09 | MCP juhtumiuuringud | Praktilised teostusnäited | [Juhend](./09-CaseStudy/README.md) | Kesktase | 20–40 min |
| 9.1 | Dokumentatsiooni MCP juhtumiuuring | Tutvu dokumentatsiooniserveri kasutusjuhtumiga | [Juhend](./09-CaseStudy/docs-mcp/README.md) | Kesktase | 45–90 min |
| 10 | Praktiline töötuba | MCP-serveri loomine Microsoft Foundry tööriistakomplektiga | [Töötuba](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Kesktase | Navigeerimine |
| 10.1 | Mudelid ja agendid | Tutvu mudelite ja agentidega | [Labor 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Kesktase | 45–90 min |
| 10.2 | Brauseriagent | Ühenda brauseriagent | [Labor 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Kesktase | 45–90 min |
| 10.3 | Ilmaserver | Loo ilmaserver | [Labor 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Kesktase | 45–90 min |
| 10.4 | Arenduse töövoog | Automatiseeri Giti ja redaktori töövoog | [Labor 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Kesktase | 45–90 min |
| 11 | MCP-serveri andmebaasiintegratsioon | Põhjalik 13 laboriga praktiline õpperada PostgreSQL-i integreerimiseks | [Laborid](./11-MCPServerHandsOnLabs/README.md) | Edasijõudnutele | Navigeerimine |
| 11.1 | Sissejuhatus | MCP ja andmebaasiintegratsiooni ülevaade ning jaemüügi analüütika kasutusjuhtum | [Labor 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.2 | Põhiarhitektuur | MCP-serveri arhitektuuri, andmebaasikihtide ja turvamustrite mõistmine | [Labor 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.3 | Turvalisus ja mitme rentniku tugi | Reataseme turvalisus, autentimine ja mitme rentniku andmetele juurdepääs | [Labor 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.4 | Keskkonna seadistamine | Arenduskeskkonna, Dockeri ja Azure'i ressursside seadistamine | [Labor 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.5 | Andmebaasi kujundus | PostgreSQL-i seadistamine, jaemüügi skeemi kujundamine ja näidisandmed | [Labor 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.6 | MCP-serveri teostus | Andmebaasiintegratsiooniga serveri loomine | [Labor 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.7 | Tööriistade arendamine | Andmebaasipäringute tööriistade ja skeemi introspektsiooni loomine | [Labor 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.8 | Semantiline otsing | Vektormanustuste juurutamine Azure OpenAI ja pgvectoriga | [Labor 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.9 | Testimine ja silumine | Testimisstrateegiad, silumistööriistad ja valideerimisviisid | [Labor 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.10 | VS Code'i integratsioon | VS Code'i MCP-integratsiooni ja tehisintellekti vestluse kasutuse seadistamine | [Labor 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.11 | Juurutusstrateegiad | Dockeri juurutus, Azure Container Apps ja skaleerimisega seotud kaalutlused | [Labor 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.11a | Kaks päris koopiat | **Valikaine.** Käivita sama päring kahe jagatud salvestusruumiga koopiaprotsessi peal, taaskäivita üks, korda päringut turvaliselt ja seo jäljed omavahel; valikuline eelarvepiiranguga Azure'i mall | [Juhend](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Edasijõudnutele | 45–60 min |
| 11.12 | Seire | Application Insights, logimine, jõudluse seire | [Labor 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 11.13 | Head tavad | Jõudluse optimeerimine, turvalisuse tugevdamine ja tootmiskeskkonna näpunäited | [Labor 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Edasijõudnutele | 45–90 min iga labori kohta |
| 12 | Tööriistad | Ühenda MCP-serverid hostrakendustega | [Juhend](./12-tooling/README.md) | Kesktase | 20–40 min |
| 12.1 | Copiloti rakendus | Kasuta MCP-servereid Copiloti rakenduses | [Juhend](./12-tooling/01-copilot-app/README.md) | Kesktase | 45–90 min |

## Näidiskoodiprojektid

Alustamiseks vali kalkulaatori näidis ja tutvu seejärel praktiliste teostustega.

### MCP kalkulaatori põhinäidised

| Keel | Kirjeldus | Link |
|----------|-------------|------|
| C# | MCP-serveri näide | [Vaata koodi](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP kalkulaator | [Vaata koodi](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP demo | [Vaata koodi](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP-server | [Vaata koodi](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP näide | [Vaata koodi](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP näide | [Vaata koodi](./03-GettingStarted/samples/rust/README.md) |

### MCP täiustatud teostused

| Keel | Kirjeldus | Link |
|----------|-------------|------|
| C# | Täiustatud näide | [Vaata koodi](./04-PracticalImplementation/samples/csharp/README.md) |
| Java Springiga | Konteinerrakenduse näide | [Vaata koodi](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Täiustatud näide | [Vaata koodi](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Keerukas teostus | [Vaata koodi](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Konteineri näide | [Vaata koodi](./04-PracticalImplementation/samples/typescript/README.md) |

## Oluline taustteave

MCP on protokoll: ühine reeglistik teabe vahetamiseks. MCP **host** on rakendus, mis haldab mudeliga suhtlemist ja loob iga MCP **kliendi** iga MCP **serveri** jaoks, millega see ühenduse loob. Iga klient suhtleb täpselt ühe serveriga. Serverid pakuvad võimalusi, nagu tööriistad, ressursid ja viibad. Mudel ise ei ole MCP klient.

## Abi ja ressursid

- Kasuta [õppimisjuhendit](./study_guide.md) visuaalse ülevaate ja soovitatud õpiteede jaoks, [sõnastikku](./00-Introduction/glossary.md) tundmatute terminite jaoks ning [muudatuste logi](./changelog.md) õppekava uuenduste jälgimiseks.
- Liitu [Microsoft Foundry Discordi serveriga](https://discord.gg/nTYy5BXMWG) MCP üle arutlemiseks või külasta [Microsoft Foundry arendajate foorumit](https://aka.ms/foundry/forum) tootetagasiside andmiseks ja vigadest teatamiseks.
- Tutvu [MCP dokumentatsiooniga](https://modelcontextprotocol.io/) ja [MCP kogukonnaga](https://modelcontextprotocol.io/community/communication).

### Mitmekeelne tugi

#### Tõlkeid haldab [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[araabia keel](../ar/README.md) | [bengali keel](../bn/README.md) | [bulgaaria keel](../bg/README.md) | [birma keel (Myanmar)](../my/README.md) | [hiina keel (lihtsustatud)](../zh-CN/README.md) | [hiina keel (traditsiooniline, Hongkong)](../zh-HK/README.md) | [hiina keel (traditsiooniline, Macau)](../zh-MO/README.md) | [hiina keel (traditsiooniline, Taiwan)](../zh-TW/README.md) | [horvaadi keel](../hr/README.md) | [tšehhi keel](../cs/README.md) | [taani keel](../da/README.md) | [hollandi keel](../nl/README.md) | [eesti keel](./README.md) | [soome keel](../fi/README.md) | [prantsuse keel](../fr/README.md) | [saksa keel](../de/README.md) | [kreeka keel](../el/README.md) | [heebrea keel](../he/README.md) | [hindi keel](../hi/README.md) | [ungari keel](../hu/README.md) | [indoneesia keel](../id/README.md) | [itaalia keel](../it/README.md) | [jaapani keel](../ja/README.md) | [kannada keel](../kn/README.md) | [khmeeri keel](../km/README.md) | [korea keel](../ko/README.md) | [leedu keel](../lt/README.md) | [malai keel](../ms/README.md) | [malajalami keel](../ml/README.md) | [marathi keel](../mr/README.md) | [nepali keel](../ne/README.md) | [Nigeeria pidžin](../pcm/README.md) | [norra keel](../no/README.md) | [pärsia keel (farsi)](../fa/README.md) | [poola keel](../pl/README.md) | [portugali keel (Brasiilia)](../pt-BR/README.md) | [portugali keel (Portugal)](../pt-PT/README.md) | [pandžabi keel (gurmukhi kiri)](../pa/README.md) | [rumeenia keel](../ro/README.md) | [vene keel](../ru/README.md) | [serbia keel (kirillitsa)](../sr/README.md) | [slovaki keel](../sk/README.md) | [sloveeni keel](../sl/README.md) | [hispaania keel](../es/README.md) | [suahiili keel](../sw/README.md) | [rootsi keel](../sv/README.md) | [tagalogi keel (filipino keel)](../tl/README.md) | [tamili keel](../ta/README.md) | [telugu keel](../te/README.md) | [tai keel](../th/README.md) | [türgi keel](../tr/README.md) | [ukraina keel](../uk/README.md) | [urdu keel](../ur/README.md) | [vietnami keel](../vi/README.md)

> **Eelista kloonimist kohalikku arvutisse?**
>
> See hoidla sisaldab tõlkeid enam kui 50 keelde, mis suurendab allalaaditava sisu mahtu märkimisväärselt. Tõlgeteta kloonimiseks kasuta hõredat väljavõtet:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Nii saad kõik kursuse läbimiseks vajaliku palju kiirema allalaadimisega.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Panusta õppijate kogukonda

See õppekava muutub tugevamaks tänu sinusuguste õppijate panusele! Olenemata sellest, kas parandad kirjaviga, pakud välja selgema selgituse või lisad uue näite, aitavad sinu panused teistel algajatel edu saavutada.

Täname Microsofti tunnustatud spetsialisti [Shivam Goyalit](https://www.linkedin.com/in/shivam2003/) koodinäidete panustamise eest.

Panustamisprotsess on kujundatud sõbralikuks ja toetavaks. Enamiku panuste jaoks on vaja allkirjastada panustaja litsentsileping (CLA), kuid automatiseeritud tööriistad juhendavad sind sujuvalt kogu protsessi vältel.

## 📜 Avatud lähtekoodiga õppematerjal

Kogu õppekava on saadaval MIT [LITSENTSI](../../LICENSE)alusel, mis tähendab, et võid seda vabalt kasutada, muuta ja jagada. See toetab meie missiooni muuta MCP-alased teadmised arendajatele kõikjal kättesaadavaks.
## 🤝 Panustamisjuhised

See projekt ootab panuseid ja ettepanekuid. Enamiku panuste puhul tuleb sul nõustuda
panustaja litsentsilepinguga (CLA) millega kinnitad, et sul on õigus anda meile ning sa annadki meile
õiguse sinu panust kasutada. Lisateavet leiad aadressilt <https://cla.opensource.microsoft.com>.

Kui esitad tõmbetaotluse, teeb CLA-bot automaatselt kindlaks, kas pead esitama
CLA ja lisab tõmbetaotlusele vastava märke (nt olekukontrolli või kommentaari). Järgi lihtsalt juhiseid,
mille bot sulle annab. Seda tuleb teha kõigis meie hoidlates kokku ainult üks kord.

See projekt on vastu võtnud [Microsofti avatud lähtekoodi käitumisjuhendi](https://opensource.microsoft.com/codeofconduct/).
Lisateavet leiad [käitumisjuhendi KKK-st](https://opensource.microsoft.com/codeofconduct/faq/) või
võta ühendust aadressil [opencode@microsoft.com](mailto:opencode@microsoft.com) kui sul on lisaküsimusi või kommentaare.

---

*Kas oled valmis MCP-teekonda alustama? Alusta kursusega [Moodul 00 – Sissejuhatus MCP-sse](./00-Introduction/README.md) ja tee esimesed sammud Model Context Protocoli arendamise maailmas!*



## 🎒 Muud kursused
Meie meeskond koostab ka teisi kursusi! Tutvu nendega:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j algajatele](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js algajatele](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain algajatele](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / agendid
[![AZD algajatele](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Serva-AI algajatele](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP algajatele](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agendid algajatele](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatiivse tehisintellekti sari
[![Generatiivne tehisintellekt algajatele](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatiivne tehisintellekt (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatiivne tehisintellekt (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatiivne tehisintellekt (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Põhiõpe
[![Masinõpe algajatele](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Andmeteadus algajatele](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Tehisintellekt algajatele](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Küberturvalisus algajatele](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Veebiarendus algajatele](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Asjade internet algajatele](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-arendus algajatele](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copiloti sari
[![Copilot tehisintellekti toel paarisprogrammeerimiseks](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copiloti seiklus](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->