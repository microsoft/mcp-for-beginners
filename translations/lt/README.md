# Modelio konteksto protokolas (MCP) pradedantiesiems

![MCP pradedantiesiems](../../translated_images/lt/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub bendradarbiai](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub problemos](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub užklausos sujungti pakeitimus](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Kviečiame teikti PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP populiariausiųjų sąrašas](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub stebėtojai](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub šakos](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub žvaigždutės](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Šiame atvirojo kodo mokymo kurse pristatomi Model Context Protocol pagrindai (MCP) naudojant realaus pasaulio kelių kalbų pavyzdžius su .NET (C#), Java, TypeScript, JavaScript, Rust ir Python. Kursas skirtas kūrėjams ir jame daugiausia dėmesio skiriama praktiniams būdams kurti modulines, keičiamo mastelio ir saugias DI darbo eigas – nuo pirmojo užklausomis pagrįsto serverio iki aptikimo, autorizavimo, testavimo, diegimo, maršrutizavimo ir mastelio didinimo.

## Ko išmoksite

- Paaiškinti MCP prieglobas, klientus, serverius ir jų galimybes.
- Paaiškinti, kaip veikia MCP neseansinis, užklausomis pagrįstas modelis: nereikia nustatyti seanso, serveriai aprašo save naudodami `server/discover`, o kiekviena užklausa turi savo metaduomenis.
- Sukurti ir išbandyti MCP serverį bei prijungti klientą.
- Taikyti saugumo praktiką MCP programoms.
- Naudoti MCP praktiniuose projektuose ir nagrinėti pažangius šablonus.

## Greita pradžia

Jums reikės programavimo pagrindų, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)ir [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), į kurį įeina npm.

1. Klonuokite saugyklą ir atidarykite ją VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Norėdami atsisiųsti be vertimų, vadovaukitės dalinio išsiregistravimo instrukcijomis, pateiktomis skiltyje [Palaikymas keliomis kalbomis](#multi-language-support).
2. Įdiekite ir sukurkite [TypeScript pirmojo serverio pavyzdį](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Paleiskite `npm run inspector` kaip aprašyta pavyzdyje. Naudokite pataisytą Inspector 2.18.0 leidimą, pasirinkite šiuolaikinį protokolą, prisijunkite ir iškvieskite `add` su `1` ir `2`; rezultatas turėtų būti `3`. [Inspector vadove](./03-GettingStarted/13-mcp-inspector/README.md) paaiškinama, kaip naudoti įrankį, ir pateikiama 2.17.0 saugumo rekomendacija.

   Jei Inspector paketas nepasiekiamas jūsų registre, vadovaukitės [kūrimo iš šaltinio instrukcijomis](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), tada paleiskite šią komandą iš pavyzdžio katalogo, vietoje `<inspector-cli-path>` įrašydami sukurto CLI kelią:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Tęskite nuo [pirmojo serverio pamokos](./03-GettingStarted/01-first-server/README.md) ir [mokymosi kelio](#your-learning-journey). Norėdami naudoti kitą kalbą, pasirinkite [skaičiuotuvo pavyzdį](#basic-mcp-calculator-samples), pavyzdžiui, [Python skaičiuotuvą](./03-GettingStarted/samples/python/README.md).

## MCP versija

Šiame mokymo kurse naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP protokolo versijos žymimos datomis; žr. [specifikacijos versijų nustatymą](https://modelcontextprotocol.io/specification/versioning) ir [Kas pasikeitė MCP](./01-CoreConcepts/mcp-2026-07-28.md) daugiau informacijos.

Versijoje `2026-07-28` pašalintas `initialize` rankos paspaudimas ir `Mcp-Session-Id` protokolo seansas. Prieš iškviečiant įrankį seanso pradėti nereikia: kiekvienoje užklausoje pateikiama protokolo versija ir kliento galimybės, o klientas gali pirma iškviesti `server/discover` ir sužinoti, ką palaiko serveris. Programos vis tiek gali tvarkyti savo būseną; MCP tik nereikalauja jos perduoti protokolu. Pamokos, kuriose sąmoningai paliktas senesnis veikimas, pažymėtos kaip pasenusios.

## Dabartinė būsena

2026 m. gruodžio 4 d. duomenimis, pamokose ir pirmosios šalies pavyzdžiuose, esančiuose 00–12 moduliuose, naudojamas MCP `2026-07-28`. Išoriniai serveriai, prieglobos ir pamokose minimi teikėjai gali palaikyti kitas versijas.

- **Automatinės patikros:** Darbo eigos [Pavyzdžių patvirtinimo](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([apibrėžimas](../../.github/workflows/samples-ci.yml)) sėkmingai įvykdė 60 užduočių `main` versijoje `7977ad14`; viena sąlyginė užduotis buvo praleista. Įtraukti Rust, Java, JavaScript ir TypeScript, .NET bei Python. Kai kurios užduotys yra bendri testų rinkiniai, apimantys kelis pavyzdžius. Vėlesni pakeitimai tikrinami jų atskirose užklausose sujungti pakeitimus.
- **Ko patikros neįrodo:** Jos atlieka kompiliavimą ir testus neprisijungus. Jos nepaleidžia kiekvieno pamokose pateikto kodo fragmento ir netikrina veikimo su realiais modelių ar debesijos teikėjais, prisijungimo procesais ar grafiniais įrankiais. Veiksmams, kuriems reikia jūsų paskyrų ar išteklių, žr. kiekvienos pamokos būtinas sąlygas.
- **Išsami informacija ir istorija:** Pakeitimų žurnale [pateikiami mokymo kurso pakeitimai pagal datas. Ataskaitoje apie ištaisymus](./changelog.md) nurodoma tikrinimo apimtis ir likusios spragos, o [audito ataskaita](./REMEDIATION_REPORT.md) yra istorinė gruodžio 2 d. pradinė būklė. [Audito ataskaita](./AUDIT_REPORT.md) yra istorinė gruodžio 2 d. pradinė būklė.
- **Vertimai:** Rankiniu būdu atnaujinami tik angliški failai. Išverstos kopijos generuojamos automatiškai ir gali atsilikti nuo naujausių angliškų pakeitimų.

## Jūsų mokymosi kelias

Eikite šiuos etapus iš eilės arba pasirinkite temą mokymo kurso lentelėje.

1. **Suprasti:** Pradėkite nuo [įvado](./00-Introduction/README.md) ir [pagrindinių sąvokų](./01-CoreConcepts/README.md).
2. **Kurti:** Sukurkite [pirmąjį serverį](./03-GettingStarted/01-first-server/README.md), [klientą](./03-GettingStarted/02-client/README.md)ir [LLM klientą](./03-GettingStarted/03-llm-client/README.md). Tada išbandykite [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [srautiniu HTTP](./03-GettingStarted/06-http-streaming/README.md)ir [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Pasirinktinai išbandykite [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) ir kitas [MCP prieglobas](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Apsaugoti:** Išstudijuokite [saugumą](./02-Security/README.md), [paprastą autentifikavimą](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)ir [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Taikyti:** Išnagrinėkite [testavimą](./03-GettingStarted/08-testing/README.md), [diegimą](./03-GettingStarted/09-deployment/README.md), [praktinį įgyvendinimą](./04-PracticalImplementation/README.md), [geriausią praktiką](./08-BestPractices/README.md)ir [atvejų analizes](./09-CaseStudy/README.md).
5. **Gilintis:** Pasirinkite iš likusių [pažangių temų](./05-AdvancedTopics/README.md), [bendruomenės indėlio](./06-CommunityContributions/README.md), [ankstyvojo diegimo pamokų](./07-LessonsfromEarlyAdoption/README.md), [praktinių užsiėmimų](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [duomenų bazių laboratorinių darbų](./11-MCPServerHandsOnLabs/README.md)ir [įrankių](./12-tooling/README.md). Pasirinktinai išnagrinėkite [pažangų serverių naudojimą](./03-GettingStarted/10-advanced/README.md), [MRTR iškvietimą](./05-AdvancedTopics/mcp-protocol-features/README.md)ir [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Visas mokymo kursas

Trukmė yra apytiksliai planavimo įverčiai, o ne išmatuotas laikas; į juos neįtrauktas paruošimas, atsisiuntimai ir debesijos išteklių parengimas. Indeksai skirti navigacijai, o ne papildomoms laiko sąnaudoms. **Pradedančiųjų lygis** reiškia, kad MCP patirties nereikia; **vidutinis lygis** reiškia, kad galite kurti vietinį įrankį; **pažangus lygis** reiškia, kad galite jį apsaugoti ir išbandyti. Kiekvienoje susietoje pamokoje nurodytos jos pačios būtinos sąlygos.

| Modulis | Tema | Aprašas | Nuoroda | Lygis | Numatoma trukmė |
|--------|-------|-------------|------|-------|----------------|
| 00 | Įvadas į MCP | Model Context Protocol apžvalga ir jo reikšmė DI procesų grandinėse | [Skaityti daugiau](./00-Introduction/README.md) | Pradedančiųjų | 20–40 min. |
| 0.1 | MCP žodynėlis | Paprasti prieglobų, klientų, serverių, aptikimo, autorizavimo ir kitų pagrindinių terminų apibrėžimai | [Žodynėlis](./00-Introduction/glossary.md) | Pradedančiųjų | Nuoroda |
| 01 | Pagrindinių sąvokų paaiškinimas | Išsamus pagrindinių MCP sąvokų nagrinėjimas | [Skaityti daugiau](./01-CoreConcepts/README.md) | Pradedančiųjų | 20–40 min. |
| 1.1 | Kas pasikeitė MCP (2026-07-28) | Neseansinis protokolas, plėtinių sistema ir funkcijų atsisakymas dabartinėje specifikacijoje | [Vadovas](./01-CoreConcepts/mcp-2026-07-28.md) | Pradedančiųjų | 20–40 min. |
| 02 | MCP saugumas | Saugumo grėsmės ir geriausia praktika; įmonėms skirtus kontrolinius sąrašus galima praleisti | [Skaityti daugiau](./02-Security/README.md) | Pradedančiųjų | 20–40 min. |
| 2.1 | CIMD ir DCR autorizavimas | Palyginkite pageidaujamą CIMD registraciją su nebenaudojamu DCR atsarginiu būdu, naudodami apsaugotą MCP serverį | [Pavyzdys](./02-Security/samples/cimd-dcr-auth/README.md) | Pažengusiųjų | 60–120 min. |
| 03 | Darbo su MCP pradžia | Aplinkos paruošimas, pagrindiniai serveriai/klientai, integracija | [Skaityti daugiau](./03-GettingStarted/README.md) | Pradedančiųjų | Navigacija |
| 3.1 | Pirmasis serveris | Sukurkite savo pirmąjį MCP serverį | [Vadovas](./03-GettingStarted/01-first-server/README.md) | Pradedančiųjų | 45–90 min. |
| 3.2 | Pirmasis klientas | Sukurkite paprastą MCP klientą | [Vadovas](./03-GettingStarted/02-client/README.md) | Pradedančiųjų | 45–90 min. |
| 3.3 | Klientas su LLM | Integruokite didžiuosius kalbos modelius | [Vadovas](./03-GettingStarted/03-llm-client/README.md) | Pradedančiųjų | 45–90 min. |
| 3.4 | VS Code integracija | Naudokite MCP serverius programoje VS Code | [Vadovas](./03-GettingStarted/04-vscode/README.md) | Pradedančiųjų | 45–90 min. |
| 3.5 | stdio serveris | Kurkite serverius naudodami stdio perdavimą | [Vadovas](./03-GettingStarted/05-stdio-server/README.md) | Pradedančiųjų | 45–90 min. |
| 3.6 | HTTP srautinis perdavimas | Įgyvendinkite MCP HTTP srautinį perdavimą | [Vadovas](./03-GettingStarted/06-http-streaming/README.md) | Pradedančiųjų | 45–90 min. |
| 3.7 | Microsoft Foundry Toolkit | Naudokite Microsoft Foundry Toolkit su MCP | [Vadovas](./03-GettingStarted/07-aitk/README.md) | Pradedančiųjų | 45–90 min. |
| 3.8 | Testavimas | Išbandykite MCP serverio įgyvendinimą | [Vadovas](./03-GettingStarted/08-testing/README.md) | Vidutinio lygio | 45–90 min. |
| 3.9 | Diegimas | Įdiekite MCP serverius gamybinėje aplinkoje | [Vadovas](./03-GettingStarted/09-deployment/README.md) | Vidutinio lygio | 60–120 min. |
| 3.10 | Pažangus serverio naudojimas | Naudokite pažangius serverius sudėtingoms funkcijoms ir geresnei architektūrai | [Vadovas](./03-GettingStarted/10-advanced/README.md) | Pažengusiųjų | 60–120 min. |
| 3.11 | Paprastas autentifikavimas | Skyrius, kuriame nuo pradžių parodomas autentifikavimas ir RBAC | [Vadovas](./03-GettingStarted/11-simple-auth/README.md) | Vidutinio lygio | 60–120 min. |
| 3.12 | MCP prieglobos | Konfigūruokite Claude Desktop, Cursor, Cline ir kitas MCP prieglobas | [Vadovas](./03-GettingStarted/12-mcp-hosts/README.md) | Pradedančiųjų | 45–90 min. |
| 3.13 | MCP Inspector | Derinkite ir testuokite MCP serverius naudodami Inspector įrankį | [Vadovas](./03-GettingStarted/13-mcp-inspector/README.md) | Pradedančiųjų | 30–45 min. |
| 3.14 | Paklauskite naudotojo arba modelio (perkelta) | Palikta senoms žymėms: klauskite naudotojo 3.18 skiltyje, modelio – 5.6 arba 3.3 skiltyje | [Kur eiti toliau](./03-GettingStarted/14-sampling/README.md) | Nuoroda | 5 min. |
| 3.15 | MCP Apps | Kurkite MCP Apps | [Vadovas](./03-GettingStarted/15-mcp-apps/README.md) | Pažengusiųjų | 60–120 min. |
| 3.16 | Kas yra Foundry Toolbox? | **Pasirinktinai – būtina debesija.** Išvardykite Microsoft Foundry įrankių dėžės įrankius naudodami MCP Inspector ir Python; reikalinga Azure (mokami ištekliai) | [Vadovas](./03-GettingStarted/16-foundry-toolbox/README.md) | Vidutinio lygio | 30–45 min. |
| 3.17 | Būsenos neturinčios užklausos ir aiškios nuorodos | Atradimas, metaduomenys, skambintojo susieti krepšeliai ir dvi replikos, veikiančios užklausų paskirstymo režimu; Python, TypeScript, C#, taip pat pagrindinio apsikeitimo Java ir Rust realizacijos | [Vadovas](./03-GettingStarted/17-stateless-core/README.md) | Vidutinis | 45–60 min |
| 3.18 | Kelių etapų naudotojo įvestis | Prašymai pateikti informaciją, aiškus sutikimas, apsaugota tęsinio būsena ir saugūs pakartotiniai bandymai; URL režimu prašoma naršyklėje, neatskleidžiant prisijungimo duomenų; Python, TypeScript, C#, taip pat Java URL režimo atitikmens klientas | [Vadovas](./03-GettingStarted/18-multi-round-trip/README.md) | Vidutinis | 45–60 min |
| 3.19 | Prenumeratos ir pakeitimų įvykiai | Stebėkite pakeitimus, patvirtinkite gavimą, filtruokite, iš naujo prisijunkite nutrūkus srautui ir venkite pasikartojančių veiksmų pakartojus užklausą, naudodami operacijos raktą; Python | [Vadovas](./03-GettingStarted/19-subscriptions/README.md) | Vidutinis | 30–45 min |
| 3.20 | Perkelkite lapkričio mėnesio lygiavertį mazgą | Patikrinkite senus ir naujus lygiaverčius mazgus, naudokite atsarginį variantą tik kai tai leidžiama, niekada taip nedarykite gavę autorizavimo klaidą ir naudodami tinklo sekimo įrašą patvirtinkite, kuri versija buvo paleista; Python laboratorinis darbas su perkėlimo kortelėmis, skirtomis Python, TypeScript, C#, Java ir Rust | [Vadovas](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Pažengęs | 60–75 min |
| 04 | Praktinis įgyvendinimas | SDK, derinimas, testavimas, pakartotinai naudojami raginimų šablonai | [Skaityti daugiau](./04-PracticalImplementation/README.md) | Vidutinis | 60–120 min |
| 4.1 | Puslapiavimas | Tvarkykite didelius rezultatų rinkinius naudodami žymekliais pagrįstą puslapiavimą | [Vadovas](./04-PracticalImplementation/pagination/README.md) | Vidutinis | 45–90 min |
| 4.2 | Podėliavimas | Podėliuokite katalogą nesidalydami nuomininko duomenimis: `ttlMs`, `cacheScope`, privatūs podėliai kiekvienam autorizavimo kontekstui ir podėlio negaliojimas pasikeitus duomenims | [Vadovas](./04-PracticalImplementation/caching/README.md) | Vidutinis | 30–45 min |
| 05 | Pažangios MCP temos | Daugiamodalis DI, mastelio didinimas, naudojimas įmonėje | [Skaityti daugiau](./05-AdvancedTopics/README.md) | Pažengęs | Navigacija |
| 5.1 | Integravimas su Azure | MCP integravimas su Azure | [Vadovas](./05-AdvancedTopics/mcp-integration/README.md) | Pažengęs | 60–120 min |
| 5.2 | Daugiamodiškumas | Darbas su keliomis modalijomis | [Vadovas](./05-AdvancedTopics/mcp-multi-modality/README.md) | Pažengęs | 60–120 min |
| 5.3 | OAuth2 demonstracija | Įgyvendinkite OAuth2 autentifikavimą | [Vadovas](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Vidutinis | 60–120 min |
| 5.4 | Aiškus kontekstas | Naudokite argumentus, išteklių URI ir serverio sugeneruotas nuorodas; senoji Roots funkcija MCP yra nebenaudojama `2026-07-28` | [Vadovas](./05-AdvancedTopics/mcp-root-contexts/README.md) | Pažengęs | 60–120 min |
| 5.5 | Maršrutizavimas | MCP maršrutizavimo strategijos | [Vadovas](./05-AdvancedTopics/mcp-routing/README.md) | Pažengęs | 60–120 min |
| 5.6 | Tiesiogiai iškvieskite modelį | Generuokite tiesiogiai naudodami modelio teikėją, nustatydami išlaidų ribas ir atskirą sutikimą; senoji Sampling funkcija MCP yra nebenaudojama `2026-07-28` | [Vadovas](./05-AdvancedTopics/mcp-sampling/README.md) | Pažengęs | 60–120 min |
| 5.7 | Mastelio didinimas | Didinkite MCP realizacijų mastelį | [Vadovas](./05-AdvancedTopics/mcp-scaling/README.md) | Pažengęs | 60–120 min |
| 5.8 | Sauga | Pažangūs saugos aspektai | [Vadovas](./05-AdvancedTopics/mcp-security/README.md) | Pažengęs | 60–120 min |
| 5.9 | Paieška žiniatinklyje | Įgyvendinkite paieškos žiniatinklyje galimybes | [Vadovas](./05-AdvancedTopics/web-search-mcp/README.md) | Pažengęs | 60–120 min |
| 5.10 | Srautinės realiojo laiko transliacijos | Sukurkite realiojo laiko srautinio perdavimo funkciją | [Vadovas](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Pažengęs | 60–120 min |
| 5.11 | Paieška realiuoju laiku | Įgyvendinkite paiešką realiuoju laiku | [Vadovas](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Pažengęs | 60–120 min |
| 5.12 | Entra ID autentifikavimas | Autentifikavimas naudojant Microsoft Entra ID | [Vadovas](./05-AdvancedTopics/mcp-security-entra/README.md) | Vidutinis | 60–120 min |
| 5.13 | Integravimas su Foundry | Integruokite su Microsoft Foundry | [Vadovas](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Pažengęs | 60–120 min |
| 5.14 | Konteksto inžinerija | Veiksmingos konteksto inžinerijos metodai | [Vadovas](./05-AdvancedTopics/mcp-contextengineering/README.md) | Pažengęs | 60–120 min |
| 5.15 | Pasirinktinis MCP transportas | Pasirinktinio transporto realizacijos | [Vadovas](./05-AdvancedTopics/mcp-transport/README.md) | Pažengęs | 60–120 min |
| 5.16 | Protokolo funkcijos | Eigos pranešimai, atšaukimas, išteklių šablonai | [Vadovas](./05-AdvancedTopics/mcp-protocol-features/README.md) | Pažengęs | 60–120 min |
| 5.17 | Adversarinis kelių agentų samprotavimas | Du agentai, naudodami bendrinamus MCP įrankius, argumentuoja priešingas puses; jų darbą vertina teisėjo agentas | [Vadovas](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Pažengęs | 60–120 min |
| 5.18 | „Foundry Toolbox“ naudojantis talpinamas agentas | **Pasirenkama – reikalinga debesija.** Python arba .NET talpinamas agentas, naudojantis „Foundry toolbox“, su skambintojo pusės patvirtinimo patikra, versijos fiksavimu ir įrankių paieška; reikalinga Azure (mokami ištekliai) | [Vadovas](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Pažengęs | 60–90 min |
| 5.19 | Beta plėtiniai | **Pasirenkama.** Palyginkite Skills, Server Cards ir Events pagal gyvavimo ciklo etapą; paleiskite vietinį apklausos režimo Events pavyzdį | [Vadovas](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Pažengęs | 45–60 min |
| 5.20 | Tasks plėtinys | Grąžinkite užduotį, o ne pažadą: pasirinktinai įjunkite, apklauskite, pateikite įvestį, atšaukite ir tęskite po paleidimo iš naujo (Beta plėtinys); Python, C# | [Vadovas](./05-AdvancedTopics/mcp-tasks/README.md) | Pažengęs | 60–75 min |
| 5.21 | Šliuzo politika | Autorizuokite užklausą, kurią šliuzas iš tikrųjų persiunčia: patikrinkite maršrutizavimą ir `Mcp-Param-*` antraštes pagal turinį, autorizuokite pagal prieigos raktą, prireikus padidinkite apimtis, perduokite W3C sekimo kontekstą ir saugiai pakartokite prarastus rašymo veiksmus; Python, TypeScript; pasirenkama APIM politika | [Vadovas](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Pažengęs | 75–90 min |
| 5.22 | Įmonės autentifikavimas (pasirenkama) | Kas išdavė šį prieigos raktą ir kam? Palyginkite naudotojo delegavimą, kliento kredencialus (M2M) ir Enterprise-Managed Authorization ID-JAG apsikeitimą pagal išdavėją ir auditoriją, naudodami tik vietinius išdavėjus; Python, TypeScript | [Vadovas](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Pažengęs | 60–90 min |
| 06 | Bendruomenės indėlis | Kaip prisidėti prie MCP ekosistemos | [Vadovas](./06-CommunityContributions/README.md) | Vidutinis | 20–40 min |
| 6.1 | Atradimas nėra tas pats, kas pasitikėjimas | Patikrinkite registro įrašą, fiksuokite įrankių apibrėžtis ir atskirkite atradimą nuo leidimų | [Vadovas](./06-CommunityContributions/discover-vs-trust/README.md) | Vidutinis | 45–60 min |
| 07 | Ankstyvojo diegimo įžvalgos | Realios įgyvendinimo istorijos | [Vadovas](./07-LessonsfromEarlyAdoption/README.md) | Vidutinis | 20–40 min |
| 7.1 | Microsoft MCP serveriai | Peržiūrėkite Microsoft MCP serverių pavyzdžius | [Vadovas](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Vidutinis | 20–40 min |
| 08 | Geriausios MCP praktikos | Našumas, atsparumas gedimams, patikimumas | [Vadovas](./08-BestPractices/README.md) | Vidutinis | 20–40 min |
| 8.1 | Patikimumo pagalbiniai komponentai | Peržiūrėkite patikimumo šablonus | [Vadovas](./08-BestPractices/reliability-sidecars/README.md) | Vidutinis | 60–120 min |
| 8.2 | Įrankių kūrimas | Kurkite įrankius, kuriuos modelis gali pasirinkti, o klientas – patikimai naudoti: struktūrizuoti rezultatai, schemų apribojimai, fiksuotos apibrėžtys | [Vadovas](./08-BestPractices/tool-design/README.md) | Vidutinis | 60–90 min |
| 09 | MCP atvejų analizės | Praktinio įgyvendinimo pavyzdžiai | [Vadovas](./09-CaseStudy/README.md) | Vidutinis | 20–40 min |
| 9.1 | Dokumentacijos MCP atvejo analizė | Peržiūrėkite dokumentacijos serverio scenarijų | [Vadovas](./09-CaseStudy/docs-mcp/README.md) | Vidutinis | 45–90 min |
| 10 | Praktinės dirbtuvės | MCP serverio kūrimas naudojant Microsoft Foundry Toolkit | [Praktinis darbas](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Vidutinis | Navigacija |
| 10.1 | Modeliai ir agentai | Peržiūrėkite modelius ir agentus | [Laboratorinis darbas 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Vidutinis | 45–90 min |
| 10.2 | Naršyklės agentas | Prijunkite naršyklės agentą | [Laboratorinis darbas 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Vidutinis | 45–90 min |
| 10.3 | Orų serveris | Sukurkite orų serverį | [Laboratorinis darbas 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Vidutinis | 45–90 min |
| 10.4 | Kūrimo darbo eiga | Automatizuokite Git ir redaktoriaus darbo eigą | [Laboratorinis darbas 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Vidutinis | 45–90 min |
| 11 | MCP serverio integravimas su duomenų baze | Išsamus 13 praktinių laboratorinių darbų mokymosi kelias, skirtas integravimui su PostgreSQL | [Laboratoriniai darbai](./11-MCPServerHandsOnLabs/README.md) | Pažengęs | Navigacija |
| 11.1 | Įvadas | MCP integravimo su duomenų baze ir mažmeninės prekybos analitikos naudojimo atvejo apžvalga | [Laboratorinis darbas 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.2 | Pagrindinė architektūra | MCP serverio architektūros, duomenų bazės sluoksnių ir saugos šablonų supratimas | [Laboratorinis darbas 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.3 | Sauga ir kelių nuomininkų palaikymas | Eilučių lygmens sauga, autentifikavimas ir kelių nuomininkų prieiga prie duomenų | [Laboratorinis darbas 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.4 | Aplinkos paruošimas | Kūrimo aplinkos, Docker ir Azure išteklių paruošimas | [Laboratorinis darbas 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.5 | Duomenų bazės kūrimas | PostgreSQL paruošimas, mažmeninės prekybos schemos kūrimas ir pavyzdiniai duomenys | [Laboratorinis darbas 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.6 | MCP serverio įgyvendinimas | Serverio su duomenų bazės integravimu kūrimas | [Laboratorinis darbas 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.7 | Įrankių kūrimas | Duomenų bazės užklausų įrankių kūrimas ir schemos introspekcija | [Laboratorinis darbas 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.8 | Semantinė paieška | Vektorinių įterpinių įgyvendinimas naudojant Azure OpenAI ir pgvector | [Laboratorinis darbas 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.9 | Testavimas ir derinimas | Testavimo strategijos, derinimo įrankiai ir tikrinimo metodai | [Laboratorinis darbas 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.10 | Integravimas su VS Code | VS Code MCP integravimo ir AI Chat naudojimo konfigūravimas | [Laboratorinis darbas 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.11 | Diegimo strategijos | Diegimas naudojant Docker, Azure Container Apps ir mastelio didinimo aspektai | [Laboratorinis darbas 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.11a | Dvi tikros replikos | **Pasirenkama.** Paleiskite tą patį iškvietimą dviejuose replikos procesuose, naudodami bendrą saugyklą, iš naujo paleiskite vieną procesą, saugiai pakartokite užklausą ir susiekite sekimo įrašus; pasirenkamas Azure šablonas su biudžeto riba | [Vadovas](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Pažengęs | 45–60 min |
| 11.12 | Stebėsena | Application Insights, registravimas, našumo stebėsena | [Laboratorinis darbas 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Pažengęs | 45–90 min kiekvienam |
| 11.13 | Geriausios praktikos | Našumo optimizavimas, saugos stiprinimas ir patarimai darbui produkcinėje aplinkoje | [Laboratorinis darbas 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Pažengęs | 45–90 min kiekvienam |
| 12 | Įrankiai | Prijunkite MCP serverius prie pagrindinių programų | [Vadovas](./12-tooling/README.md) | Vidutinis | 20–40 min |
| 12.1 | Copilot programėlė | Naudokite MCP serverius Copilot programėlėje | [Vadovas](./12-tooling/01-copilot-app/README.md) | Vidutinis | 45–90 min |

## Pavyzdinio kodo projektai

Pradėkite nuo skaičiuotuvo pavyzdžio, tada peržiūrėkite praktinius įgyvendinimus.

### Pagrindiniai MCP skaičiuotuvo pavyzdžiai

| Kalba | Aprašas | Nuoroda |
|----------|-------------|------|
| C# | MCP serverio pavyzdys | [Peržiūrėti kodą](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP skaičiuotuvas | [Peržiūrėti kodą](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP demonstracija | [Peržiūrėti kodą](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP serveris | [Peržiūrėti kodą](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP pavyzdys | [Peržiūrėti kodą](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP pavyzdys | [Peržiūrėti kodą](./03-GettingStarted/samples/rust/README.md) |

### Pažangūs MCP įgyvendinimai

| Kalba | Aprašas | Nuoroda |
|----------|-------------|------|
| C# | Pažangus pavyzdys | [Peržiūrėti kodą](./04-PracticalImplementation/samples/csharp/README.md) |
| Java su Spring | Konteinerinės programos pavyzdys | [Peržiūrėti kodą](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Pažangus pavyzdys | [Peržiūrėti kodą](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Sudėtingas įgyvendinimas | [Peržiūrėti kodą](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Konteinerio pavyzdys | [Peržiūrėti kodą](./04-PracticalImplementation/samples/typescript/README.md) |

## Svarbiausia informacija

MCP yra protokolas: bendras taisyklių rinkinys, skirtas keistis informacija. MCP **pagrindinė programa** yra programa, valdanti sąveiką su modeliu ir kiekvienam MCP **klientui** sukurianti po vieną MCP **serverį** prie kurio ji prisijungia. Kiekvienas klientas bendrauja tik su vienu serveriu. Serveriai teikia tokias funkcijas kaip įrankiai, ištekliai ir raginimai. Pats modelis nėra MCP klientas.

## Pagalba ir ištekliai

- Naudokite [mokymosi vadovą](./study_guide.md) vaizdiniam žemėlapiui ir siūlomiems mokymosi keliams, [žodynėlį](./00-Introduction/glossary.md) nepažįstamiems terminams paaiškinti, o [pakeitimų žurnalą](./changelog.md) mokymo programos atnaujinimams peržiūrėti.
- Prisijunkite prie [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) ir aptarkite MCP arba apsilankykite [Microsoft Foundry kūrėjų forume](https://aka.ms/foundry/forum) ir pateikite atsiliepimų apie produktą ar praneškite apie klaidas.
- Peržiūrėkite [MCP dokumentaciją](https://modelcontextprotocol.io/) ir [MCP bendruomenę](https://modelcontextprotocol.io/community/communication).

### Palaikymas keliomis kalbomis

#### Vertimai, prižiūrimi naudojant [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabų](../ar/README.md) | [Bengalų](../bn/README.md) | [Bulgarų](../bg/README.md) | [Birmiečių (Mianmaro)](../my/README.md) | [Kinų (Supaprastinta)](../zh-CN/README.md) | [Kinų (Tradicinė, Honkongas)](../zh-HK/README.md) | [Kinų (Tradicinė, Makao)](../zh-MO/README.md) | [Kinų (Tradicinė, Taivanas)](../zh-TW/README.md) | [Kroatų](../hr/README.md) | [Čekų](../cs/README.md) | [Danų](../da/README.md) | [Olandų](../nl/README.md) | [Estų](../et/README.md) | [Suomių](../fi/README.md) | [Prancūzų](../fr/README.md) | [Vokiečių](../de/README.md) | [Graikų](../el/README.md) | [Hebrajų](../he/README.md) | [Hindi](../hi/README.md) | [Vengrų](../hu/README.md) | [Indoneziečių](../id/README.md) | [Italų](../it/README.md) | [Japonų](../ja/README.md) | [Kanadų](../kn/README.md) | [Khmerų](../km/README.md) | [Korėjiečių](../ko/README.md) | [Lietuvių](./README.md) | [Malajų](../ms/README.md) | [Malajalių](../ml/README.md) | [Maratų](../mr/README.md) | [Nepaliečių](../ne/README.md) | [Nigerijos pidžinų](../pcm/README.md) | [Norvegų](../no/README.md) | [Persų (Farsi)](../fa/README.md) | [Lenkų](../pl/README.md) | [Portugalų (Brazilija)](../pt-BR/README.md) | [Portugalų (Portugalija)](../pt-PT/README.md) | [Pandžabų (Gurmukhi)](../pa/README.md) | [Rumunų](../ro/README.md) | [Rusų](../ru/README.md) | [Serbų (Kirilica)](../sr/README.md) | [Slovakų](../sk/README.md) | [Slovėnų](../sl/README.md) | [Ispanų](../es/README.md) | [Suahilių](../sw/README.md) | [Švedų](../sv/README.md) | [Tagalų (Filipiniečių)](../tl/README.md) | [Tamilų](../ta/README.md) | [Telugų](../te/README.md) | [Tajų](../th/README.md) | [Turkų](../tr/README.md) | [Ukrainiečių](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamiečių](../vi/README.md)

> **Pageidaujate klonuoti vietoje??**
>
> Šioje saugykloje yra daugiau nei 50 vertimų į įvairias kalbas, todėl atsisiunčiamų duomenų kiekis gerokai padidėja. Norėdami klonuoti be vertimų, naudokite dalinį išsiėmimą:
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
> Taip gausite viską, ko reikia kursui užbaigti, o atsisiuntimas bus gerokai spartesnis.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Prisidėjimas prie mokymosi bendruomenės

Ši mokymo programa tampa vis geresnė dėl tokių besimokančiųjų kaip jūs indėlio! Nesvarbu, ar taisote rašybos klaidą, siūlote aiškesnį paaiškinimą, ar pridedate naują pavyzdį – jūsų indėlis padeda kitiems pradedantiesiems sėkmingai mokytis.

Dėkojame „Microsoft“ įvertintam profesionalui [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) už kodo pavyzdžių pateikimą.

Prisidėjimo procesas sukurtas taip, kad būtų draugiškas ir palaikantis. Daugumai indėlių reikia pasirašyti Prisidėtojo licencijos sutartį (CLA), tačiau automatiniai įrankiai padės sklandžiai atlikti visus veiksmus.

## 📜 Atvirasis mokymasis

Visa ši mokymo programa platinama pagal MIT licenciją [LICENCIJĄ](../../LICENSE), todėl ją galite laisvai naudoti, keisti ir bendrinti. Tai padeda siekti mūsų tikslo, kad MCP žinios būtų prieinamos viso pasaulio kūrėjams.
## 🤝 Prisidėjimo gairės

Šiame projekte laukiame jūsų indėlio ir pasiūlymų. Daugumai indėlių reikia sutikti su
Prisidėtojo licencijos sutartimi (CLA) ir patvirtinti, kad turite teisę suteikti mums šias teises ir iš tiesų jas suteikiate
naudoti jūsų indėlį. Išsamesnės informacijos rasite <https://cla.opensource.microsoft.com>.

Kai pateiksite ištraukimo užklausą, CLA robotas automatiškai nustatys, ar turite pateikti
CLA, ir atitinkamai pažymės PR (pvz., būsenos patikra ar komentaras). Tiesiog vykdykite
roboto pateiktas instrukcijas. Tai reikės atlikti tik vieną kartą visose saugyklose, kuriose naudojama mūsų CLA.

Šiame projekte taikomas [„Microsoft“ atvirojo kodo elgesio kodeksas](https://opensource.microsoft.com/codeofconduct/).
Daugiau informacijos rasite [elgesio kodekso DUK](https://opensource.microsoft.com/codeofconduct/faq/) arba
susisiekite [opencode@microsoft.com](mailto:opencode@microsoft.com) jei turite papildomų klausimų ar pastabų.

---

*Pasiruošę pradėti savo MCP kelionę? Pradėkite nuo kurso [00 modulis – įvadas į MCP](./00-Introduction/README.md) ir ženkite pirmuosius žingsnius į Model Context Protocol kūrimo pasaulį!*



## 🎒 Kiti kursai
Mūsų komanda rengia ir kitus kursus! Peržiūrėkite:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pradedantiesiems](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pradedantiesiems](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pradedantiesiems](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / agentai
[![AZD pradedantiesiems](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI pradedantiesiems](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pradedantiesiems](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![DI agentai pradedantiesiems](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatyvinio DI serija
[![Generatyvinis DI pradedantiesiems](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatyvinis DI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatyvinis DI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatyvinis DI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Pagrindiniai mokymosi kursai
[![Mašininis mokymasis pradedantiesiems](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Duomenų mokslas pradedantiesiems](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![DI pradedantiesiems](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetinis saugumas pradedantiesiems](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Žiniatinklio kūrimas pradedantiesiems](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Daiktų internetas pradedantiesiems](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR kūrimas pradedantiesiems](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot serija
[![Copilot dirbtinio intelekto poriniam programavimui](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot, skirtas C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot nuotykis](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->