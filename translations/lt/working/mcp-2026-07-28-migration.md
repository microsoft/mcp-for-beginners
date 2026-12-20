# MCP 2026-07-28 migravimo inventorius

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Inventoriaus data:** 2026-12-04.
**Pagrindas:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Būsena:** inventorius su 1 sluoksnio migravimo, 2 sluoksnio pašalinimo ir 3 sluoksnio pavyzdžių rezultatais;
tai nėra visos saugyklos užbaigimo pažyma.
1 sluoksnio (migravimo) rezultatai užfiksuoti
[1 sluoksnio rezultatuose](#layer-1-outcomes-migration-pr). Faktinis pašalinimas užfiksuotas
pašalinimo [žurnale](#removal-ledger) o
[2 sluoksnio rezultatai](#layer-2-outcomes-removal-pr). Nauji vykdomi pavyzdžiai ir
likę trūkumai užfiksuoti [3 sluoksnio rezultatuose](#layer-3-outcomes-feature-pr).

## Apimtis ir metodas

Prieš redaguojant bet kurį saugyklos failą, buvo išvardyti visi 13 887 sekami keliai.
Teksto failuose, įskaitant visus sekamus vertimus, ieškota prašomų
versijos, gyvavimo ciklo, Roots, Sampling, Logging, transporto, Tasks ir eigos
šablonų. Priklausomybių manifestai buvo inventorizuoti nepriklausomai nuo raktažodžių atitikčių.
Inventorius aptiko 77 manifestus, 160 angliškų pamokų/pavyzdžių README arba modulių
Markdown įrašų, 156 angliškus failus, atitinkančius senus arba naujus protokolo terminus, ir
2 896 atitinkančius išverstus failus 55 kalbų kataloguose.
Tai failų, o ne netinkamų pavyzdžių skaičiai.

Atliekant paieškas buvo ieškoma `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, seansų saugyklų,
pastovaus maršrutizavimo, `roots/list`, `list_roots`, `listRoots`, roots atgalinių iškvietimų/keitimo
pranešimų, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, išteklių prenumeratų, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`ir eigos iš kliento į serverį.
Į plėtinių rinkinį taip pat įtraukti bloknotai, scenarijai, manifestai ir užrakinimo failai.

Dauguma pavyzdžių perkelti ankstesniais pakeitimais. Žodžio atitikmuo nėra
senosios laidinės elgsenos įrodymas. Pavyzdžiui, neigiami testai tikrina, ar pašalintos
antraštės nėra; Apps pamokoje yra įprastas įrankis, pavadintas `ping`; Java
naudoja `initialize` raktų generatoriui. Nė vienas iš jų nėra protokolo palaikymo signalas.

## Autoritetingi šaltiniai ir skirtumai nuo prašymo

Perskaitykite prieš klasifikuodami pavyzdžius:

- [Galutinis pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Nebenaudojamų funkcijų registras](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Išleidimo kandidato tinklaraščio įrašas](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK nebenaudojamos funkcijos](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Esama migravimo pamoka](../01-CoreConcepts/mcp-2026-07-28.md)
- [Galutinės versijavimo taisyklės](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Galutinės MRTR taisyklės](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks plėtinys](https://modelcontextprotocol.io/extensions/tasks)

| Prašoma funkcijų grupė | Patikrinta būsena ir įgyvendinimo pasekmė |
| --- | --- |
| Ryšio užmezgimas, protokolo seanso antraštė, protokolo palaikymo signalas | Pašalinta iš šiuolaikinio branduolio; išsaugokite neigiamus testus ir tikslingą suderinamumo dokumentaciją, o ne aktyvų rekomenduojamą naudojimą. |
| Roots, Sampling, Logging galimybės | Nebenaudojamos, bet nepašalintos; anksčiausiai jas galima pašalinti pakeitime 2027-07-28 arba vėliau. Nenaudokite jų naujuose pavyzdžiuose. |
| Sampling pakaitalas | Normatyviniame registre rekomenduojamos tiesioginės teikėjų API. MRTR pakeičia vis dar nebenaudojamo Sampling turinio pristatymą; dėl to Sampling netampa aktyvia, nebenaudojama nelaikoma funkcija. Pirmenybę teikite esamiems tiesioginio teikėjo pavyzdžiams. |
| Elicitation | Naudokite MRTR. Galutinėse `inputRequests` reikšmėse yra `method` ir `params`; nekopijuokite pasenusios RC tinklaraščio įrašo `type`/`schema` struktūros. |
| Roots pakaitalas | Naudokite aiškius įrankio argumentus, išteklių URI arba serverio konfigūraciją. Įterptoji Roots užklausa yra suderinamumo palaikymas, o ne pageidautinas naujas sprendimas. |
| Užklausos metaduomenys | Protokolo versija ir kliento galimybės yra privalomos; kliento tapatybė yra REKOMENDUOJAMA, bet NEPRIVALOMA. Šiuose pavyzdžiuose siųskite tapatybę. Tai nėra autentifikavimas. |
| Aptikimas ir HTTP maršrutizavimas | Įgyvendinkite aptikimą; HTTP antraštėse nurodykite tą patį metodą ir protokolo versiją. `Mcp-Name` taikoma įvardytoms operacijoms, o ne neatskiriamai kiekvienam RPC. |
| Rezultatai ir podėlio užuominos | Įprastuose branduolio rezultatuose naudojama `complete`; MRTR naudoja `input_required`. Podėlyje saugotiniems užbaigtiems aptikimo/sąrašo/ir skaitymo rezultatams reikia `ttlMs` ir `cacheScope`; ne kiekvieną rezultatą galima podėliuoti. |
| Tasks | Plėtinys įveda `resultType: "task"`. Išsaugokite tai, o ne priverskite kiekvieną atsakymą naudoti `complete`gauti/atnaujinti/atšaukti; pašalintos sąrašo/rezultatų operacijos nėra pakaitalai. |
| Pranešimai ir srautinis perdavimas | Pakeitimams naudokite prenumeratas su pasirenkamu POST atsakymu. Eiga perduodama iš serverio klientui ir yra susieta su užklausa. Nėra atskiro GET ar įvykių atkūrimo/tęsimo galimybės. |
| Žurnalai | Pirmenybę teikite kalbos žurnalų rašymui į stderr ir OpenTelemetry. Protokolo žurnalų rašymas pagal užklausą tebėra nebenaudojama suderinamumo funkcija, o ne naujas stebimumo pavyzdys. |
| Autorizavimas ir schemos | Prieš iškeisdami kodą patikrinkite, ar nurodytas leidėjas; susiekite kredencialus su leidėju; pirmenybę teikite CIMD/išankstinei registracijai, o ne DCR. Naudokite tikrą JSON Schema 2020-12 palaikymą, įskaitant vietines nuorodas ir apribotą validavimą. |
| Pažodinis nulinio atitikmenų skaičiaus auditas | Nesuderinama su išsaugotais vertimais, privalomomis istorinės migracijos ataskaitos/pastabomis, neigiamais testais ir galiojančiais įterptais suderinamumo duomenimis. Pateikite neapdorotus atitikmenis ir klasifikuokite kiekvieną išimtį; netrinkite naudingų testų ir neperrašykite istorijos, kad dirbtinai gautumėte nulį. |

Nebenaudojamų funkcijų registro teiginys, kad nebuvo pašalinta jokių funkcijų, *pagal
gyvavimo ciklo politiką* nepanaikina pakeitimų žurnale nurodytų nesuderinamų pašalinimų.
Vadovaukitės galutine specifikacija, o ne istoriniu išleidimo kandidato tinklaraščio įrašu.

## SDK palaikymas

Buvo tikrinamos išleidimo pastabos, o ne protokolo palaikymas nustatomas pagal pagrindinės versijos
numerį. Palaikymo riba ir saugyklos patikrintas/prisegtas tikslas yra atskiri dalykai.
Palikite dabartinius tikslus, kurių reikalaujama pagal [AGENTS.md](../AGENTS.md), užuot
grąžinę jau perkeltus pavyzdžius prie pirmojo palaikomo leidimo.
Joks pavyzdys nėra LEGACY vien dėl to, kad trūksta vietinio kompiliatoriaus ar paketų veidrodžio.

| SDK | Pirmasis stabilus palaikymas, patvirtintas leidimo įrodymais | Esamas saugyklos tikslas | Pastabos |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Naudokite `MCPServer` ir šiuolaikinį `Client`; patikrinkite realų aptikimo srautą. |
| TypeScript/JavaScript modulinis SDK | [2.0.0 pagrindinis paketas](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) ir atitinkami moduliniai paketai | 2.4.0; Node adapteris 2.1.2 | Senas monolitinis/pasenęs adapteris nėra tikslas. Paketų adapterių versijos nepriklausomos. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Patikrinkite aptikimą/ir derybas pagal kiekvieną užklausą, o ne tik paketų nuorodas. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Naudokite `io.modelcontextprotocol.modern`. Išleidimo pastabose aiškiai nurodyta, kad šiuolaikiniai kliento plėtiniai dar nepalaikomi. |
| Spring AI | [Patikrintas palaikantis 2.1.0 leidimas](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Aiškus `MODERN` nustatymas yra serverio konfigūracijose. Ankstyviausias palaikantis leidimas nepriklausomai nenustatytas. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` pats savaime vis dar pasirenka senąjį gyvavimo ciklą; aiškiai nurodykite aptikimo gyvavimo ciklą. |
| Inspector | [2.17.0 – dabartinis stabilus leidimas](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Šiame leidime yra saugos pataisų. Nepakeiskite jo senesne numatytąja veidrodžio versija. |

## Pavyzdžių inventorius ir sprendimai

Keliai su riestiniais skliaustais nurodo gretimus aplankus, o ne papildomus neišnagrinėtus projektus.
`ok` reiškia, kad statiniame inventoriuje nenustatyta aktyvaus draudžiamo naudojimo; vykdymas
lieka **NEPATVIRTINTA** iki įrašo toliau. Palaikanti SDK versija nereiškia
teiginio, kad įgyvendinti visi pasirenkami plėtiniai. Bendri testų manifestai paveldi
juos turinčio pavyzdžio SDK; pavyzdžiai, kuriuose naudojami tik debesijos SDK, nėra MCP serverių SDK.

| failas/aplankas | pamoka | kalba/SDK | naudojamos funkcijos | būsena (pašalinta/nebenaudojama/tinka) | ar SDK palaiko 2026-07-28? (TAIP/NE + versija) | sprendimas (MIGRUOTI / PAŠALINTI / LEGACY / PALIKTI) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Sauga | TypeScript modulinis SDK | Šiuolaikinis HTTP, CIMD, leidėjo patikros, aiškus DCR suderinamumas | tinka | TAIP, 2.4.0 | PALIKTI |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Pirmasis serveris | C#, Spring AI, Python, Rust, TypeScript | Aptikimas, įrankiai, stdio/HTTP, metaduomenys | tinka | TAIP, 2.4.0 / 2.1.0 su Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | PALIKTI |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klientas | C#, Java, Python, Rust, TypeScript | Šiuolaikinis aptikimas ir skaičiuotuvo iškvietimai | tinka | TAIP, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | PALIKTI |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Kliento sąrašai | C#, Java, Python, TypeScript | Šiuolaikiniai kliento pavyzdžiai, kuriuos apima testų rinkiniai | tinka | TAIP, tikslus nustato susijęs testų rinkinys | PALIKTI |
| `03-GettingStarted/02-client/client_example_rust.rs` | Našlaičiu tapęs kliento sąrašas | Rust | Pasenęs `serve()` ir neegzistuojantis gretimo skaičiuotuvo kelias | pašalinta | TAIP, rmcp 3.12.1 palaiko pakaitalą | PAŠALINTI: atlikta 2 sluoksnyje; tai yra vykdomo Rust sprendimo dublikatas |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Modelio klientas | C#, Java, Python, Rust, TypeScript | Tiesioginė teikėjo integracija ir įrankių iškvietimas | tinka | TAIP, susijusiuose manifestuose naudojami dabartiniai tikslai | PALIKTI |
| `03-GettingStarted/04-vscode/solution` | VS Code | Prieglobos konfigūracija | Paleisti vietinį skaičiuotuvą | tinka | TAIP, nurodyti šiuolaikiniai serveriai; prieglobos palaikymas atskiras | PALIKTI |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Šiuolaikinis vietinis transportas | tinka | TAIP, 2.4.0 / 2.3.0 | PALIKTI |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Dabartinis modulinis serveris, bet pasenęs paketo aprašas | tinka | TAIP, 2.4.0 | MIGRUOTI: pataisyti specifikacijos žymą ir patikrinti vykdomąjį failą. **Atlikta 1 sluoksnyje:** `package.json` aprašyme dabar nurodyta 2026-07-28; patikrintas surinkimas, neapdorotas stdio srautas ir Inspector 2.17.0 (žr. rezultatus) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Srautinis HTTP | C#, Python | Su užklausa susieta eiga ir būsenos nelaikančios iškvietos | tinka | TAIP, 2.4.0 / 2.3.0 | PALIKTI |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Srautinis HTTP | Java/Spring AI | Šiuolaikinis klientas, MODERN serveris, eiga | tinka | TAIP, 2.2.0 / Spring AI 2.1.0 | PALIKTI |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Srautinis HTTP | Rust | Aiškus aptikimas, būsenos nelaikantis HTTP | tinka | TAIP, 3.12.1 | PALIKTI |
| `03-GettingStarted/07-aitk/solution` | Įrankių rinkinio užduotis | Python sąrašas | Skaičiuotuvo kvadratinės šaknies įrankis | tinka | TAIP, nurodytas Python 2.3.0 sprendimas | PALIKTI |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Išplėstinis serveris | Python/TypeScript | Schemos ir žemo lygio įrankių apdorojimo funkcijos | tinka | TAIP, 2.3.0 / 2.4.0 | PALIKTI |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Vietinis prieigos raktų autentifikavimas | Python/TypeScript | Apsaugotas šiuolaikinis galinis punktas | tinka | TAIP, 2.3.0 / 2.4.0 | PALIKTI |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT laboratorinis darbas | JWT bibliotekos, nėra MCP SDK | Prieigos raktų tikrinimo pratimai | tinka | TAIP per susijusius šiuolaikinius autentifikavimo pavyzdžius; atskiros MCP priklausomybės nėra | PALIKTI |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Aprėptį ribojantis autentifikavimas | Python/TypeScript | JWT prieigos raktai ir šiuolaikiniai įrankiai | tinka | TAIP, 2.3.0 / 2.4.0 | PALIKTI |
| `03-GettingStarted/14-sampling/code/python` | Kliento valdomos modelio užklausos | Python | MRTR įterpimas į nebenaudojamą Sampling, teikėjo atgalinis iškvietimas, tiesioginio LLM palyginimas | nebenaudojama | TAIP, 2.3.0; tai nėra nepalaikomo SDK išimtis | PAŠALINTI: atlikta 2 sluoksnyje; susieta tiesioginio teikėjo ir elicitation pakaitalų |
| `03-GettingStarted/14-sampling/solution/python` | Produkto aprašo užduotis | Python | Tas pats nebenaudojamas Sampling duomenų turinys per MRTR | nebenaudojama | Y, 2.3.0 | PAŠALINTI: atlikta 2 sluoksnyje; naudingi mokymosi aspektai išsaugoti pakeitimo pastaboje |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI ištekliai, izoliuota pagrindinė aplinka, programos įrankių iškvietimai | gerai | Y, core 2.4.0; ext-apps 2.0.4 | PALIKTI; atskirti programos įrankio pavadinimą nuo pašalinto pagrindinio RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps paleidimo priemonė | npm apvalkalas | Paleisti antrinį projektą | gerai | Y per antrinį manifestą | PALIKTI |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/teikėjo SDK | Toolbox aptikimas išorinėje tarnyboje | gerai | Y, MCP 2.3.0; tiesioginė tarnyba nepatikrinta | PALIKTI |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Skaičiuotuvai | Visos šešios pagrindinės kalbos | Įrankiai, aptikimas, šiuolaikiniai transportai | gerai | Y, dabartinės tikslinės versijos | PALIKTI |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Bendrieji patikrinimai | C#, Node, Python | Teigiamo šiuolaikinio veikimo ir neigiamų pašalintų metodų patvirtinimai | gerai | Y, pavyzdžio priklausomybių versijos | MIGRUOTI tik testus, susietus su pasikeitusiais/pašalintais pavyzdžiais; išsaugoti neigiamus patvirtinimus |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktinis diegimas | C#/Aspire | Šiuolaikiniai HTTP ir tarnybų numatytieji nustatymai | gerai | Y, MCP 2.4.0; infrastruktūros projektai neturi MCP priklausomybės | PALIKTI |
| `04-PracticalImplementation/samples/java/containerapp` | Turinio sauga | Java/LangChain4j | Šiuolaikiniai įrankių iškvietimai ir išorinis saugos teikėjas | gerai | Y, sukonfigūruotas šiuolaikinis klientas; teikėjui reikia kredencialų | PALIKTI |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktiniai serveriai | JavaScript, TypeScript, Python | Šiuolaikiniai įrankiai/ištekliai/raginimai | gerai | Y, 2.4.0 / 2.3.0 | PALIKTI |
| `04-PracticalImplementation/pagination` | Puslapiavimas | Python | Apribotas sąrašų pateikimas ir žymekliai | gerai | Y, bendra Python 2.3.0 testų seka | PALIKTI |
| `05-AdvancedTopics/samples` ir pagrindiniai requirements | Bendras išplėstinis testų rinkinys | Python | Aiškios rankenos, MRTR iškvietimas informacijos, eigos pranešimai, tiesioginis teikėjas, eilės transportas | gerai | Y, 2.3.0 | PALIKTI; kalbų aprėptį plėsti atskirai |
| `05-AdvancedTopics/mcp-root-contexts` | Aiškus kontekstas | Bendras Python testų rinkinys | Aiškūs argumentai/ištekliai ir leidžiamos rankenos, o ne Roots galimybė | gerai | Y, 2.3.0 | PALIKTI: jau yra naudingas pakaitalas |
| `05-AdvancedTopics/mcp-sampling` | Tiesioginis teikėjo generavimas | Bendras Python testų rinkinys | Teikėjo Responses API, o ne protokolo Sampling | gerai | Y, 2.3.0 | PALIKTI: registro rekomenduojamas pakaitalas |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | ŠIUOLAIKINIS apsaugotas serveris | gerai | Y, 2.2.0 / 2.1.0 | PALIKTI |
| `05-AdvancedTopics/web-search-mcp` | Paieška žiniatinklyje | Bendras Python testų rinkinys | Paieškos įrankiai ir tiesioginiai teikėjo iškvietimai | gerai | Y, 2.3.0 | PALIKTI |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agento integravimas | Python/užrašinė | Vietinis MCP tiltas ir debesies riba | gerai | Y, bendra 2.3.0 versija; tiesioginė tarnyba nepatikrinta | PALIKTI |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Priglobtas agentas | Teikėjo/agento SDK | Išorinio Toolbox patvirtinimas ir įrankių paieška | gerai | Nėra tiesioginio MCP serverio SDK; išorinis protokolas nepatikrintas | PALIKTI, aiškiai išsaugoti pastabas apie tarnybos versijos neapibrėžtumą |
| `06-CommunityContributions/samples/python` | CSV indėlis | Python | Šiuolaikiniai įrankiai ir apribota CSV įvestis | gerai | Y, 2.3.0 | PALIKTI |
| `07-LessonsfromEarlyAdoption/samples/python` | Ankstyvojo pritaikymo scenarijai | Python | Šiuolaikiniai įrankiai ir nuo teikėjo izoliuoti testai | gerai | Y, 2.3.0 | PALIKTI |
| `08-BestPractices/samples/python` | Geriausia praktika | Python | Įrankių tikrinimas, apribotas veikimas, šiuolaikiniai metaduomenys | gerai | Y, 2.3.0 | PALIKTI |
| `08-BestPractices/reliability-sidecars/python` | Patikimumo papildomas modulis | Python, be MCP priklausomybės | Programos lygmens pakartotiniai bandymai ir idempotentiškumas | gerai | Nėra protokolo SDK; galima naudoti kartu su šiuolaikiniais serveriais | PALIKTI |
| `09-CaseStudy/docs-mcp/solution/python` | Dokumentacijos gavimas | Python | Šiuolaikiniai dokumentacijos įrankiai ir mokymosi planai | gerai | Y, 2.3.0 | PALIKTI |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Redaktoriaus dokumentacija | Pagrindinės aplinkos konfigūracija | Išorinis serveris VS Code aplinkoje | gerai | Išorinė pagrindinė aplinka/serverio veikimas nepatikrintas | PALIKTI |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` ir pagrindinis pyproject | Darbo eigos laboratoriniai darbai | Python | Naršyklė/orai/GitHub įrankiai, aptikimas, aiškūs patvirtinimai | gerai | Y, 2.3.0 | PALIKTI |
| `11-MCPServerHandsOnLabs/solution` ir requirements-test | Duomenų bazė/RAG laboratoriniai darbai | Python | Šiuolaikiniai įrankiai, MRTR, nebenaudojamas protokolo žurnalinimo iškvietimas | nebenaudojamas | Y, 2.3.0 | MIGRUOTI žurnalo įrašų siuntimą į stderr ir atnaujinti priklausomus patikrinimus/docs. **Atlikta 1 sluoksnyje:** `sales_summary` žurnalai į stderr per `logging`; laidų testas, penki laboratorinių darbų README failai ir `VALIDATION.md` atnaujinta (žr. rezultatus) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Mokomoji anglų kalbos proza | Mokymo programa | Dokumentacija ir įterpti fragmentai | Dabartiniai paaiškinimai ir istorinės/nebenaudojimo nuorodos | gerai | Fragmentams taikyti atitinkamą SDK lentelę | MIGRUOTI likusias rekomendacijas/tik navigaciją; išsaugoti tikslius įspėjimus |
| `01-CoreConcepts/mcp-2026-07-28.md` | Kas pasikeitė | Istorinis palyginimas | Sąmoningai pateikti pavyzdžiai prieš/ir po pakeitimo | gerai | Tai nėra vykdomas senasis pavyzdys | PALIKTI; niekada neištrinti |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Istoriniai įrodymai | Dokumentacija | Ankstesnės versijos ir užfiksuoti apribojimai | gerai | Ne vykdomi pavyzdžiai | PALIKTI istoriją; pridėti dabartinius rezultatus |
| `translations/**`, `translated_images/**` | Sugeneruota mokymo medžiaga | Sugeneruotos kopijos | Senesnės protokolo nuorodos, įskaitant jau pašalintas anglų kalbos pamokas | nebenaudojama/pašalintos nuorodos | Iš išverstos prozos nedaryti išvadų apie SDK palaikymą | PALIKTI nepakeistą; iš naujo generuoti iš paveiktų anglų kalbos šaltinių |

Šiame pradiniame sąraše nėra patvirtintų nepalaikomo SDK LEGACY pavyzdžių.
Nepridėkite klaidingos senosios versijos žymos šiuolaikinėms SDK, jei vykdymas nepavyksta
šiame kompiuteryje. Trūkstamų funkcijų palaikymą reikia nurodyti spragų lentelėje.

## Pašalinimų žurnalas

2 sluoksnis pašalina toliau nurodytus failus iš 1 sluoksnio bazinės versijos. Toliau pateikti keliai yra
istoriniai įrašai, o ne nuorodos į nebeegzistuojančius failus. Apsaugota
pamoka „Kas pasikeitė“ ir sugeneruoti vertimai nekeičiami.

| Faktiškai pašalinta arba palikta sritis | Priežastis | Kas ją pakeičia |
| --- | --- | --- |
| IŠTRINTI `03-GettingStarted/02-client/client_example_rust.rs` | Senoji gyvavimo ciklo pamoka; dubliuoja vykdomą šiuolaikinį Rust klientą ir neturi atskiro manifesto/testų įrašo; nurodo neegzistuojantį gretimą serverį | [Šiuolaikinis Rust sprendimas](../03-GettingStarted/02-client/solution/rust/README.md); kliento pamokoje ši nuoroda palikta ir pridėta pakeitimo pastaba |
| IŠTRINTI `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR transportas šiuolaikiškas, tačiau Sampling tebėra nebenaudojamas; tiesioginio teikėjo palyginimas dubliuoja esamą generavimo mokymą | [Tiesioginiai teikėjo modelio klientai](../03-GettingStarted/03-llm-client/README.md), [tiesioginis generavimas](../05-AdvancedTopics/mcp-sampling/README.md), ir [MRTR informacijos užklausa](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| IŠTRINTI `03-GettingStarted/14-sampling/solution/README.md` ir `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Produkto priskyrimas pakartoja tą pačią nebenaudojamą galimybę ir priklauso nuo pašalinto teikėjo pagalbinio įrankio | [Pamokos pakeitimo pastaba](../03-GettingStarted/14-sampling/README.md); nėra dubliuojamos užduoties ar neveikiančios nuorodos į būsimą pavyzdį |
| PAŠALINTI mokomosios medžiagos skyrius ir fragmentus iš `03-GettingStarted/14-sampling/README.md` | Senajame tekste klaidingai teigta, kad MRTR daro Sampling šiuolaikišku | Trumpa pakeitimo pastaba esamame kelyje, su tiesioginiu teikėju/šiuolaikiniu informacijos užklausimu ir normatyvinėmis nebenaudojimo/pakeitimų žurnalo nuorodomis |
| IŠTRINTI `03-GettingStarted/tests/python/test_sampling.py`; pakeisti tik nuo galimybių nepriklausančius apsaugos patikrinimus | Pavyzdžiui būdingas katalogas/teikėjo patikrinimai nebeturi susieto pavyzdžio; nesusijusios tęsinio apsaugos ištrynimas sumažintų aprėptį | [Tik testams skirtas informacijos užklausimo įtaisas](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR regresijos](../../../03-GettingStarted/tests/python/test_mrtr.py), ir esami [tiesioginio teikėjo testai](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` išsaugo autentifikuoto subjekto susiejimą |
| Atskiri Roots/Sampling pamokų aplankų pavadinimai 05 modulyje | Ne kandidatai pašalinti: turinyje jau mokoma apie aiškų kontekstą/tiesiogines API | Palikti dabartinius pakaitalus ir patikslinti pastabas apie nebenaudojimą |
| Apps programos įrankis pavadinimu `ping` | Tai nėra pašalintas pagrindinis RPC; įprasti `tools/call` pavadinimai apibrėžiami programoje | Palikti Apps funkcijas; patikslinti arba pervadinti tik jei reikia, kad nekiltų painiavos |

Iš viso pašalinta 15 failų: Rust sąrašo failas, 13 14 pamokos kodo/ir dokumentacijos failų
bei Sampling testo failas. Pamokos maršrutas paliktas kaip trumpa pastaba.
SDK versijos nepakeistos; dviejų pasenusių manifestų pašalinimas nėra versijos atnaujinimas.

Įeinančios navigacijos pataisos apima pagrindinį puslapį `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, kliento ir išplėstinio serverio pamokas, Apps
navigaciją, bendrą Python testų dokumentaciją ir dabartinį `changelog.md`
įrašą. Istorinio pakeitimų žurnalo/audito kelio paminėjimai lieka kaip istorija, o ne aktyvios
nuorodos ar instrukcijos. `.github/samples.json` neberegistruoja nė vieno iš
ištrintų pavyzdžių, dokumentacijos fragmentų patikrinimai nebesitiki Python kodo blokų
pakeitimo pastaboje, o CI pasirinkimo regresijos testai atmeta nebegaliojančius šakinius kelius.

Tęsinio vientisumas, galiojimo pabaiga, užklausos/iškvietėjo susiejimas ir identiškas pakartojimas
ir toliau tikrinami naudojant tikrą SDK informacijos užklausą. Tik testams skirtas įtaisas nėra
naujas spragų pavyzdys, gamybinė patvirtinimo sistema ar 3 sluoksnio pakaitalas.

## Mokymo programos žemėlapis

Kalbos nurodo vykdomą šaltinio kodą arba demonstruojamus fragmentus, o ne vertimus.
03 modulis paprastai apima Python, TypeScript, C#, Java ir Rust; jo JavaScript
skaičiuotuvas taip pat yra pagrindinis pavyzdys. 05 modulis daugiausia apima Python ir Java
OAuth bei Python/C# priglobtus agentus. Toliau nurodytos kalbų spragos nereiškia SDK trūkumų.

| Modulis/pamoka | Sąvokos | Kalbos arba forma |
| --- | --- | --- |
| 00 Įvadas; terminų žodynėlis | Pagrindinės aplinkos, klientai, serveriai, terminija | Sąvokos |
| 01 Pagrindinės sąvokos; kas pasikeitė | Įrankiai/ištekliai/raginimai, metaduomenys, aptikimas, istorinių skirtumų apžvalga | Python, JavaScript, C#, Java fragmentai; migravimo diagramos |
| 02 Sauga; saugos valdikliai; geriausios praktikos ir trumpų nuorodų puslapiai | Autorizavimo ribos, raginimų injekcija, pasitikėjimas, apimtys | Sąvokos, TypeScript CIMD pavyzdys |
| 02 Azure Content Safety ir įgyvendinimo vadovas | Teikėjo saugos riba | Su praktiniais pavyzdžiais susietos sąvokos |
| 03.01 Pirmasis serveris | Įrankiai ir transportai | Python, TypeScript, C#, Java, Rust |
| 03.02 Klientas | Aptikimas, įrankių sąrašas/iškvietimas | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM klientas | Kliento valdoma tiesioginė teikėjo integracija | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Pagrindinės aplinkos konfigūracija | JSON ir vykdomo serverio nuorodos |
| 03.05 Stdio | Vietinio proceso transportas, stderr naudojimo taisyklės | Python, TypeScript, C# |
| 03.06 HTTP srautinis perdavimas | Būsenos neturintis HTTP, užklausos apimties eigos pranešimai | Python, C#, Java, Rust |
| 03.07 Įrankių rinkinys | Pagrindinė aplinka/modelio eksperimentai | Python užduotis ir pagrindinės aplinkos gairės |
| 03.08 Testavimas | Protokolo patvirtinimai ir teikėjų imitacijos | Bendri Python, Node, C#, Java, Rust testų rinkiniai |
| 03.09 Diegimas | Būsenos neturintis diegimas ir autorizavimas | Sąvokos |
| 03.10 Išplėstinis | Žemo lygmens įrankiai ir tikrinimas | Python, TypeScript |
| 03.11 Paprastas autentifikavimas | Bearer/JWT prieigos žetonai, apimtys | Python, TypeScript |
| 03.12 Pagrindinės aplinkos | Konkrečiai pagrindinei aplinkai skirta konfigūracija | JSON ir gairės |
| 03.13 Inspector | Įrankių aptikimas, vykdymas, derinimas | Inspector komandos |
| 03.14 Sampling pakaitalo pastaba | Tiesioginio teikėjo ir informacijos užklausimo nuorodos; nebenaudojama mokomoji medžiaga pašalinta 2 sluoksnyje | Tik informacija; nėra vykdomos Sampling demonstracijos |
| 03.15 Apps | UI išteklius, įrankiai, izoliuota pagrindinė aplinka | Tik TypeScript |
| 03.16 Foundry Toolbox | Išorinio Toolbox įrankiai | Python; reikalingas debesis |
| 03.17 Būsenos neturintis pagrindas | Aptikimas, metaduomenys, aiškios rankenos, cikliniai klausytojai, privačios talpyklos užuominos | Python, TypeScript, C# |
| 03.18 Kelių užklausų įvestis | Informacijos užklausimas, naudotojo sprendimai, apsaugota būsena, pakartojimo ID, pakartojimo apribojimai | Python, TypeScript, C# |
| 03 Skaičiuotuvai | Įrankių įgyvendinimai, klaidos, šiuolaikiniai protokolo patikrinimai | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktinis įgyvendinimas; puslapiavimas | Įrankiai/ištekliai/raginimai, turinio sauga, diegimas, puslapiavimas | Python, TypeScript, JavaScript, C#, Java; puslapiavimas naudojant Python |
| 05.01 Integravimas | Teikėjų ribos | Bendras Python |
| 05.02 Daugiarūšis turinys | Tipizuotas vaizdo/garso/teksto turinys | Bendras Python |
| 05.03 OAuth | Šiuolaikinis MCP, apsaugotas OAuth | Java/Spring AI |
| 05.04 Aiškus kontekstas | Leidžiamų argumentų sąrašas, išteklių URI, galiojančios rankenos | Bendras Python |
| 05.05 Maršrutizavimas | Programos maršrutizavimas; antraščių gairės | Bendras Python; nėra vykdomo antraščių šliuzo |
| 05.06 Tiesioginis generavimas | Tiesioginė teikėjo API, biudžetai, nesėkmių valdymas | Bendras Python |
| 05.07 Mastelio keitimas | Replikos ir programos būsena | Koncepcinis; nėra veikiančio apkrovos paskirstymo ciklu pavyzdžio |
| 05.08 Sauga | Autorizavimas kiekvienai operacijai | Python nuorodos ir rekomendacijos |
| 05.09 Paieška žiniatinklyje | Teikėjo valdomi įrankiai | Python |
| 05.10 Srautinis duomenų perdavimas realiuoju laiku | Apribota eiga/atšaukimas | Bendras Python; nėra veikiančio prenumeratos pavyzdžio |
| 05.11 Paieška realiuoju laiku | Kontekstą atitinkančios užklausos | Bendras Python |
| 05.12 Entra | Tapatybė ir autorizavimas | Rekomendacijos; debesijos ribos |
| 05.13 Foundry agentų integravimas | MCP tiltas ir teikėjų izoliavimas | Python/užrašinė |
| 05.14 Konteksto inžinerija | Konteksto biudžetai ir gavimas | Bendras Python |
| 05.15 Pasirinktinis transportas | Proceso eilė, perduodanti tikrus MCP pranešimus | Python |
| 05.16 Protokolo funkcijos | Aptikimas, MRTR iškvietimas duomenims gauti, eiga, podėlio užuominos | Bendras Python |
| 05.17 Priešiški agentai | Bendri įrankiai, priešingos samprotavimo rolės | Bendras Python |
| 05.18 Nuomojamas agentas | Įrankių rinkinio aptikimas, patvirtinimai, įrankių paieška | Python, C#; būtina debesija |
| 06 Bendruomenė | Prisidėjimo projektavimas ir apriboti CSV įrankiai | Python |
| 07 Ankstyvas diegimas; Microsoft serveriai | Scenarijų kompromisai ir pagrindinė programa/paslaugų ribos | Python scenarijai ir koncepcinės rekomendacijos |
| 08 Geriausios praktikos; patikimumo šalutiniai komponentai | Tikrinimas, pakartotiniai bandymai, idempotentiškumas, atšaukimas | Python |
| 09 Atvejų analizės rodyklė | Gamybiniai šablonai ir išlygos | Koncepcinis |
| 09 Azure DevOps/YouTube | Išorinė automatizacija ir rašymo patvirtinimas | Koncepcinis/išorinis |
| 09 API Management | API ir įrankių sąsaja | Išorinės/debesijos rekomendacijos |
| 09 Docs MCP, 1–3 scenarijai | Gavimas, mokymosi planai, integravimas į redaktorių | Python ir pagrindinės programos konfigūracija |
| 09 Publora | Nuotolinis publikavimas ir autorizavimas | Išorinės paslaugos rekomendacijos |
| 09 Kelionių agentai | Agentų orkestravimas | Išorinio pavyzdžio rekomendacijos |
| 10 Praktinis darbas 1 | Modeliai ir pagrindinės programos | Įrankių rinkinio konfigūracija |
| 10 Praktinis darbas 2 | Naršyklės įrankiai ir modelio klientas | Python |
| 10 Praktinis darbas 3 | Orų serveris ir Inspector | Python |
| 10 Praktinis darbas 4 | Autorizuotas GitHub/VS Code automatizavimas | Python |
| 11.00 Įvadas | Duomenų bazės integravimas | Bendras Python mažmeninės prekybos sprendimas |
| 11.01 Architektūra | Saugykla/teikėjų ribos | Bendras Python mažmeninės prekybos sprendimas |
| 11.02 Sauga | Parduotuvių autorizavimas ir nuomininkų atskyrimas | Bendras Python mažmeninės prekybos sprendimas |
| 11.03 Sąranka | Priklausomybės ir vietinės paslaugos | Python, SQL, konteineriai |
| 11.04 Duomenų bazė | Schema, eilučių sauga, vektoriai | SQL |
| 11.05 MCP serveris | Šiuolaikinis gyvavimo ciklas ir MRTR | Python |
| 11.06 Įrankiai | Apribotos mažmeninės prekybos užklausos | Python |
| 11.07 Semantinė paieška | Įterpinių riba ir gavimas | Python, PostgreSQL/pgvector |
| 11.08 Testavimas | Protokolo ir duomenų bazės integravimas | Python |
| 11.09 VS Code | Vietinės pagrindinės programos konfigūracija | JSON |
| 11.10 Diegimas | Apsaugota nuotolinė riba | Rekomendacijos; vietinis pavyzdys naudoja stdio |
| 11.11 Stebėsena | Programos žurnalai ir metrikos | Python; protokolo žurnalavimą reikia perkelti |
| 11.12 Geriausios praktikos | Autorizavimas, klaidų tvarkymas, operacijos | Bendras Python sprendimas |
| 12 Įrankiai; 12.01 Copilot programa | Pagrindinės programos sąranka ir įrankio patvirtinimas | Konfigūracija ir rekomendacijos |

## Spragų analizė

P1 – pagrindinis serveris/kliento korektiškumas ir pašalintos mokomosios medžiagos pakeitimas.
P2 – pasirenkami plėtiniai, operacinis išsamumas ir papildomas kalbų atitikmuo.
P3 – papildoma pedagoginė medžiaga. Siūlomi keliai nėra nuorodos, kol jie neegzistuoja.
Atlikus visos saugyklos šaltinio paiešką, nerasta aiškiai veikiančio `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, arba JSON Schema `2020-12` pratimo.
Numanomas SDK palaikymas nėra tas pats, kas pamoka, kurioje ši funkcija praktiškai naudojama.

| koncepcija | šiuo metu aptarta? (kur) | spraga | siūlomas pavyzdys | tikslinis modulis | kalbos | prioritetas (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Būsenos neturinčios užklausos ir aiškios rankenos | [03.17](../03-GettingStarted/17-stateless-core/README.md), pridėta 3 sluoksnyje | Užbaigta trimis kalbomis; paskirstytas išsaugojimas nepatenka į apimtį | Bendra programos saugykla, aiški krepšelio rankena, du klausytojai, nereikia afiniteto | 03 | Python, TypeScript, C# | P1 |
| Aptikimas ir versijos pasirinkimas | [03.17](../03-GettingStarted/17-stateless-core/README.md), pridėta 3 sluoksnyje | Užbaigta trimis kalbomis; tikslūs Python versijų apribojimai patikrinti CI | Tikras STDIO aptikimas, nepalaikomos pradinės versijos klaidos, HTTP atkūrimas, tik šiuolaikiniai SDK klientai | 03 | Python, TypeScript, C# | P1 |
| MRTR iškvietimas duomenims gauti | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), pridėta 3 sluoksnyje | Užbaigta trimis kalbomis; tikslūs Python versijų apribojimai patikrinti CI | Neskelbtini naudotojo įvesties duomenys, patvirtinimas/atmetimas/atšaukimas, apsaugota būsena, tikslus pakartojimas ir nauji ID | 03 | Python, TypeScript, C# | P1 |
| Roots pakeitimas | [03.17](../03-GettingStarted/17-stateless-core/README.md), pridėta 3 sluoksnyje | Užbaigta trimis kalbomis | Leidžiamų dokumentų raktai kaip įprasti argumentai; jokių savavališkų kelių ar Roots galimybės | 03 | Python, TypeScript, C# | P1 |
| Sampling pakeitimas | Tiesioginiai teikėjų klientai 03.03; generavimas 05.06; [pakeitimo pastaba](../03-GettingStarted/14-sampling/README.md) | Užbaigta pakartotinai panaudojus ir pridėjus naujas kelių kalbų naudotojo įvesties/konteksto nuorodas | Nėra dubliuoto Sampling naudingosios apkrovos pavyzdžio; MRTR nepanaikina Sampling nebenaudojimo | 03 ir 05 | Esami Python, TypeScript, C#, Java, Rust klientai | P1 |
| Pakeitimų prenumeratos | Proza protokolo/srautinio perdavimo pamokose | Nėra veikiančio pasirenkamo srauto, patvirtinimo, pranešimų žymėjimo, atsijungimo valymo | `mcp-subscriptions` | 05 | Python, TypeScript, C# patikrinus šaltinį | P2 |
| Tasks plėtinys | Pagrindinių koncepcijų ir migravimo pamokos proza | Nėra veikiančio ilgalaikio užduoties/gavimas/atnaujinimas/atšaukimo gyvavimo ciklo | `mcp-tasks` su aiškiu plėtinio derinimu ir galutinėmis klaidomis | 05 | Python, TypeScript, C# patikrinus šaltinį; patvirtinta Java 2.2 šiuolaikinio kliento plėtinio spraga | P2 |
| MCP Apps | Veikiantis TypeScript serveris/pagrindinė programa 03.15 | Python/C# atitikmuo ir pagrindinių programų matrica | Išplėsti esamą pamoką, o ne kurti dar vieną TypeScript kopiją | 03.15 | Python, C# tik jei patikrintos plėtinio SDK API | P2 |
| Podėlio apimtis ir maršrutizavimo antraštės | [03.17](../03-GettingStarted/17-stateless-core/README.md) sąsajos ir perdavimo patikros | Antraščių nuoseklumas/aptariamos privačios nulinio TTL užuominos; podėlio įrašo izoliavimas atidėtas | Nėra podėlio realizacijos ar teiginio apie išbandytą podėlio pakartotinį naudojimą | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry ir stderr | stderr registratoriai ir stebėsenos proza | Nėra sekimo konteksto sklaidos pratimo; mažmeninės prekybos pavyzdys vis dar generuoja nebenaudojamus protokolo žurnalus | `mcp-observability`, aiškus `_meta` kontekstas ir stderr fiksavimas | 05 | Python, TypeScript, C# patikrinus šaltinį | P2 |
| Autorizavimo sustiprinimas | TypeScript CIMD pavyzdys ir išdavėjo testai | Papildomas kitų kalbų atitikmuo; negalima manyti, kad išorinė autentifikavimo paslauga buvo išbandyta | Išplėsti esamą autentifikavimo pamoką, o ne ją dubliuoti | 02 | Python, C# patikrinus autentifikavimo SDK palaikymą | P2 |
| Visa JSON Schema 2020-12 | Įprastos generuojamos schemos | Nėra tikslinio `$defs`/`$ref`/komponavimo ir neobjektinės išvesties demonstravimo | `mcp-json-schema` su tik vietiniu nuorodų sprendimu ir tikrinimo ribomis | 05 | Python, TypeScript, C# patikrinus šaltinį | P2 |
| Prieš/po migravimo | Apsaugota 01 pamoka „kas pasikeitė“ | Nėra veikiančio migravimo skirtumo palyginimo | Pridėti komentuotą skirtumą prie esamos pamokos, kai pakeitimo pavyzdžiai bus patvirtinti | 01 | Pirmiausia Python; neatgaivinti pasenusių rekomendacijų | P3 |

## Tikrinimo planas ir įrodymai

**Inventorizacija baigta:** visų sekamų failų peržiūra, SDK manifestai, anglų kalbos temų žemėlapis,
oficialios specifikacijos palyginimas ir palaikymo patikros pagal leidimo pastabas.
**1 sluoksnio vykdymo įrodymai:** užfiksuoti
[1 sluoksnio rezultatai](#layer-1-outcomes-migration-pr). 1 sluoksnyje nepakeisti pavyzdžiai
nebuvo vykdomi iš naujo, o ankstesni saugyklos testų teiginiai nėra nauji
įrodymai.

Pradinėje aplinkos patikroje rasta tik Windows Store Python paleidimo priemonė, o PATH nerasta
Node/npm/Java/Maven/Rust komandų; .NET paleidimo priemonė nurodė, kad neįdiegtas
SDK. Python inventorizacijos bandymas nepaleido Python proceso ir
buvo sustabdytas; inventorizacija užbaigta naudojant PowerShell/vietoj .NET.
Pabandykite izoliuotai parengti įrankius tik po konkrečių trūkstamų įrankių klaidų, nekeisdami
bendrų kompiuterio nustatymų. Nekaltinkite nepasiekiamos vykdymo aplinkos dėl
smėlio dėžės ir nežymėkite pavyzdžio kaip LEGACY.

Kiekvienam pakeistam/naujam pavyzdžiui užfiksuokite: tikslius SDK/vykdymo aplinkos, kūrimo/testavimo komandą,
išėjimo kodą, protokolo/versijos klaidas, užklausos metaduomenis, `resultType`, podėlio užuominas,
atskleidžiamas funkcijas ir Inspector 2.17.0 rezultatą. Jei yra įspėjimų apie nebenaudojamas funkcijas, laikykite patikrą nesėkminga.
Neapdorotam HTTP patikrinkite privalomas antraštes ir tai, kad nėra protokolo sesijos būsenos.
Imituokite teikėjų ribas tik testuose; tiesioginių teikėjų patikras pateikite atskirai.
Išvalykite kiekvieną tikrinimui paleistą procesą.

Vietoje patikrinkite nuorodų paskirties vietas ir fragmentus anglų kalba bei vertimuose,
atskirdami anksčiau buvusias vertimų klaidas nuo regresijų. Vertimo failų
negalima taisyti rankiniu būdu. Išorinių nuorodų pasiekiamumo patikra yra atskira tinklo
patikra; vien sintaksę tikrinanti Markdown paieška nėra nuorodų tikrintuvas.
Netvirtinkite, kad nėra nė vienos neveikiančios nuorodos, kol kuri nors kategorija nepatikrinta arba joje randama klaidų.

## 1 sluoksnio rezultatai (migravimo PR)

Data: 2026-12-04. Šaka `leestott-migrate-samples-mcp-2026-07-28`.

### Atlikti pakeitimai

| Kelias | Pakeitimas | Priežastis |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` žurnalus `sales_summary row_count=<n>` per Python `logging` (stderr) o ne `ctx.session.send_log_message` | Protokolo Logging galimybė nuo 2026-07-28 nebenaudojama; SDK pagalbinė funkcija bazinio vykdymo metu pateikė `MCPDeprecationWarning` (4 įspėjimus) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Iškvietimai `logging.basicConfig(level=logging.INFO)` testo serverio įvesties taške | Padaryti stderr eilutę matomą perdavimo teste |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fiksatorius užfiksuoja stderr; `test_wire_mrtr_and_stderr_logging` patvirtina, kad nėra `notifications/message` net ir esant `io.modelcontextprotocol/logLevel: info`, patvirtina stderr eilutę ir patvirtina, kad pakartotinis bandymas nesiunčia žurnalo pranešimo | Pakeičia patvirtinimą, kad gaunamas protokolo žurnalo pranešimas |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Pamokos tekste dabar teigiama, kad operatoriaus žurnalai siunčiami į stderr ir kad protokolo žurnalo pranešimai nesiunčiami; `08-Testing` parodoma `-W error` pytest komanda | Suderinti anglų kalbos pamokas su kodu |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Atnaujintos eilutės ir poskyris „2026-12-04 pakartotinis patvirtinimas“ | Užfiksuoti nukrypimą ir įrodymus |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` nurodo 2026-07-28 (buvo 2025-11-25) | Pasenusi žyma; kode jau buvo naudojama `serveStdio` su `legacy: "reject"` |
| `changelog.md` | Naujas įrašas „2026 m. gruodžio 4 d.“ | Saugyklos reikšmingų pakeitimų konvencija |

### SDK versijų atnaujinimai

Jokių. Visi manifestai jau atitinka AGENTS.md tikslines versijas (Python `mcp`
2.3.0, TypeScript 2.4.0 su Node adapteriu 2.1.2, C# 2.4.0 sistemoje net10.0, Java SDK
2.2.0 su Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Palaikymo žemiausios ribos
aukščiau esančioje SDK lentelėje pateikiamos atskirai, o versijos nebuvo grąžintos į senesnes.

### Patikrinti įvesties taškai (statinė peržiūra, pakeitimų nereikia)

| Sritis | Įrodymai | Rezultatas |
| --- | --- | --- |
| TypeScript/JavaScript klientai | `versionNegotiation` prisegti prie 2026-07-28 | Šiuolaikinis; pakeitimų nėra |
| TypeScript/JavaScript stdio serveriai | `serveStdio(..., { legacy: "reject" })` | Šiuolaikinis; pakeitimų nėra |
| TypeScript/JavaScript HTTP serveriai | `createMcpHandler` transportas kiekvienai užklausai | Šiuolaikinis; pakeitimų nėra |
| C# | Kiekvienas klientas nustato `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP serveriai naudoja `WithHttpTransport(o => o.Stateless = true)` | Šiuolaikinis; pakeitimų nėra |
| Java | Kiekvienas importas yra `io.modelcontextprotocol.modern.*`; Spring AI serveriai pasirenka `MODERN` | Šiuolaikinis; pakeitimų nėra |
| Rust stdio serveriai (`01-first-server/solution/rust`, `samples/rust`) | Jie iškviečia `.serve(stdio())` bet perrašo `supported_protocol_versions()` į `[V_2026_07_28]` tik. rmcp 3.12.1 versijoje `serve_server_with_ct_inner` atsakymus `server/discover`, priima pirmą užklausą su visa įterpta `_meta`ir atmeta `initialize` nes `negotiate_protocol_version` neranda versijos, kuri atliktų rankos paspaudimą. Inventorizacijos įspėjimas apie `serve()` taikomas kliento pusei. | Pagal šaltinio skaitymą – šiuolaikinis; **NEPATVIRTINTA vykdymu** (Rust įrankių grandinė neparengta; Rust failai nepakeisti) |
| Python `docs_client.py` | Numatytoji reikšmė yra `PROTOCOL_VERSION` su tikru `send_discover`; `--legacy-server` yra pasirenkamas, kai aiškiai nurodomas išorinis galinis taškas, išveda pranešimą į stderr ir yra atmetamas integruotoje demonstracijoje | Sąmoningai palikta suderinamumo parinktis; pakeitimų nėra |
| Python `ClientSession(*streams)` su `05-AdvancedTopics/samples/queue_transport.py` | Vykdyta su `python -W error`: aptikimo metu pateikiama 2026-07-28, `tools/list` ir `tools/call` pavyksta, išėjimo kodas 0 | Šiuolaikinė versija; pakeitimų nėra |
| Atskiras `client_example_rust.rs`, 14-oji pamoka „Sampling folders“ | Nepaliesta | Priklauso pašalinimo etapui |

### Patvirtinimo įrodymai

Pagrindinės vykdymo aplinkos buvo parengtos izoliuotame seanso aplanke; jokia bendra
aplinka nebuvo pakeista. Python 3.13.17 (oficialus NuGet paketas), Node 26.14.0
(SHA-256 patikrinta pagal oficialų `SHASUMS256.txt`) ir npm 11.21.3.

| Patikra | Komanda (nurodytame kataloge) | Rezultatas |
| --- | --- | --- |
| Labs pradinė būsena prieš pataisymą | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` su `11-MCPServerHandsOnLabs/solution` | 39 pavyko, 1 praleistas, 4 `MCPDeprecationWarning` iš `server.py:99` |
| Filtras aptinka seną kodą | Ta pati komanda su atkurta `server.py` versija | 4 nepavyko |
| Labs po pataisymo | Ta pati komanda | 39 pavyko, 1 praleistas, įspėjimų nėra (galutinis vykdymas 2026-12-04 16:42 UTC) |
| Labs diegimas ir kompiliavimas (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Netinkamų reikalavimų nėra; išėjimo kodas 0 |
| TypeScript stdio komponavimas | `npm ci` tada `npm run build` su `03-GettingStarted/05-stdio-server/solution/typescript` | Išėjimo kodas 0 |
| TypeScript stdio protokolas | Neapdorotas JSON-RPC per stdio | `server/discover` grąžina `resultType: "complete"` su `supportedVersions: ["2026-07-28"]`; `tools/list` ir `tools/call` pavyksta; `ping` ir `initialize` grąžina -32601; stdout yra tik JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` ir `tools/call` | Pavyksta |
| Eilės transporto pavyzdys | `python -W error queue_transport.py` su `05-AdvancedTopics/samples` | Išėjimo kodas 0 |
| Markdown lint | `markdownlint-cli2` 7 pakeistiems Markdown failams, palyginti su bazine versija | 351 radinys prieš ir po; naujų radinių nėra (visi buvo jau anksčiau, daugiausia MD013/MD022/MD032 senose `changelog.md` įrašuose) |
| Vietinės nuorodos ir fragmentai | Skriptas 7 pakeistiems Markdown failams | Patikrinta 80 vietinių nuorodų, 0 trūkstamų, 0 netinkamų fragmentų |

### NEPATVIRTINTI elementai ir kliūtys

- **Labs duomenų bazės testai.** Vienas testas praleistas, nes `TEST_DATABASE_URL` nenustatytas. Tiesioginė PostgreSQL/pgvector aplinka nebuvo pasiekiama.
- **Vietinis `httpx2` prisegimas.** `requirements-test.txt` prisega 2.17.0; vienintelis pasiekiamas indeksas (pasenęs „Microsoft“ paketų tarpinis serveris) palaiko daugiausia 2.16.2 ir `files.pythonhosted.org` iš šio pagrindinio kompiuterio nepavyksta užmegzti TLS ryšio. Vietinis labs rinkinys vykdytas su 2.16.2. Nenaudotos nei TLS apėjimo vėliavėlės, nei visuotiniai diegimai. **Koordinatoriaus praneštas naujinimas apie aukštesnio lygio CI:** [1 sluoksnio Linux labs užduotis](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) įdiegė tiksliai `mcp==2.3.0` ir `httpx2==2.17.0`; `python -m pytest -q` grąžino `39 passed, 1 skipped in 3.00s` ties `2026-12-04T16:51:34.6614726Z`. Taip CI aplinkoje išspręstas tikslaus prisegto paketo naudojimas labs vykdymui neprisijungus, bet vietinio veidrodžio apribojimas lieka.
- **Labs serverio Inspector.** Šiam pakeitimui nevykdytas iš naujo; ankstesnis užfiksuotas vykdymas pateiktas `VALIDATION.md`. Stdio protokolo testas tikrina tą pačią elgseną.
- **Inspector žiniatinklio režimas.** Inspector 2.17.0 pagal numatytuosius nustatymus naudoja senosios protokolo versijos laikotarpį, todėl ad hoc CLI vykdymai su tik šiuolaikinį protokolą palaikančiais serveriais atmetami, nebent `--protocol-era modern` perduodamas. Esami `npm run inspector` skriptai ir README failai nebuvo pakeisti; naudotojai šiuolaikinį laikotarpį pasirenka sąsajoje. Tai užfiksuota tik kaip pastaba.
- **TypeScript stdio versijos prisegimas.** `serveStdio` prisega ryšį prie pirmosios užklausos versijos. Netinkama `protocolVersion` kaip pirmoji užklausa grąžina -32022, tačiau kita versija po tinkamos pirmosios užklausos neatmetama. Tai atitinka TypeScript SDK 2.4.0 perkėlimo pastabą ir nėra pavyzdžio trūkumas.
- **1 sluoksnyje nevykdyta:** Java, C# ir Rust pavyzdžiai (nebuvo parengta nei JDK,/Maven, .NET SDK, nei Rust įrankių grandinė, be to, tas kodas nebuvo keistas), taip pat pavyzdžių rinkiniai, kurių 1 sluoksnis nelietė. Nelaikykite to palaikymo spragomis ar LEGACY būsena.
- **Saugyklos nuorodų bazinė ataskaita (koordinatoriaus pateikta).** Buvo patikrinta 8 375 sekami Markdown failai ir 36 470 vietinių paskirties vietų kandidatų, atmetus 56 klaidingus radinius, susijusius su įterptuoju kodu. Trūkstamos vietinės paskirties vietos: anglų kalba – 0, sugeneruoti vertimai – 2 413 (pavyzdžiui `translations/ar/01-CoreConcepts/README.md:71` iki `./mcp-2026-07-28-release-candidate.md`, ir `translations/ar/02-Security/README.md:492` iki `./mcp-security-best-practices-2025.md`). Tai buvo ir anksčiau, jų negalima taisyti rankiniu būdu. Išorinės HTTP nuorodos (54 630 atvejų) ir 973 nuorodos su fragmentais nebuvo patikrintos, todėl neteigiama, kad „sugedusių nuorodų visoje saugykloje nėra“.

### Klasifikuotos grep išimtys

Sąmoningai nevykdomas grep, kurio rezultatas būtų nulis atitikmenų. Likę radiniai už
saugomos perkėlimo pamokos ribų:

- Neigiami teiginiai, kad `Mcp-Session-Id` nėra: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, ir Java bei Rust testai.
- `05-AdvancedTopics/tests/test_advanced.py:195`, kuriame teigiama, kad `ping` ir `logging/setLevel` yra atmetami.
- Istorinis arba aiškinamasis `2025-11-25` tekstas faile `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` ir `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- 14-oji pamoka `sampling_callback` ir `03-GettingStarted/tests/python/test_sampling.py` buvo 1 sluoksnyje; abu pašalinti 2 sluoksnyje.
- Visas `translations/` turinys, kuris generuojamas iš naujo, o ne redaguojamas.

### Angliški failai, kurių vertimus reikia sugeneruoti iš naujo

Verčiamas tik Markdown turinys. `translations/` nebuvo pakeistas.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Ne Markdown pakeitimai (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) ir ši darbo ataskaita iš naujo generuojami nebus.

## 2 sluoksnio rezultatai (pašalinimo PR)

Data: 2026-12-04. Šaka `leestott-mcp-invalid-sample-removals`.
Bazinė versija: `leestott-migrate-samples-mcp-2026-07-28` ties
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Pašalinimų [žurnale](#removal-ledger) užfiksuotas kiekvienas iš tikrųjų pašalintas elementas ir jo
pakaitalas. SDK versija neatnaujinta, naujų mokymo programos pavyzdžių nepridėta, vertimai rankiniu būdu neredaguoti.

### Pašalinimų patvirtinimo įrodymai

Vietinė vykdymo aplinka: izoliuota CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, ir httpx2 **2.16.2**.
Teikėjo versija yra diagnostinis pakaitalas, o ne saugyklos
OpenAI 3.61.0 prisegta versija; žr. toliau pateiktą apribojimą. Joks manifestas nebuvo grąžintas į senesnę versiją.
Node 26.14.0 tiesiogiai paleidžia podėlyje esantį Inspector 2.17.0 paleidimo įrankį, o
`MCP_CATALOG_PATH` apribotas seanso artefaktais, o ne naudotojo namų katalogu.
Jei nenurodyta kitaip, visos toliau pateiktos komandos vykdomos iš saugyklos šakninio katalogo.

| Patikra | Komanda arba įrodymas | Rezultatas |
| --- | --- | --- |
| Tiksliniai tęstinumo/autentifikavimo regresijų testai | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 pavyko per 4,20 s; įspėjimų nėra |
| Išlikęs 03 modulio Python testų rinkinys | Tos pačios įspėjimų vėliavėlės su `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 pavyko per 39,72 s; tikras SDK stdio/HTTP, tiesioginio teikėjo ribos imitacija, įspėjimų nėra |
| Testų surinkimas, priklausomybės, sintaksė | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | Surinkti 47 testai; netinkamų reikalavimų nėra; išėjimo kodas 0 |
| Testų rinkinio parinkimas ir registras | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 pavyko; pasirinkta 30 vykdomų testų rinkinio šaknų; pasenusių pavyzdžių šaknų nėra |
| Esamas dabartinis MRTR pakaitalas | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Išėjimo kodas 0; `Protocol: 2026-07-28 complete`, septyni įrankiai, ištekliaus/užklausos rezultatai, `beginner brief about weather`, trys stebėjimai |
| Inspector, tik testams skirtas fikstūros objektas | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; pakartota su `--method tools/call --tool-name list_records` | Pateikia sąrašą `record` ir `list_records`; grąžina tuščią sąrašą, `isError: false`; išėjimo kodas 0 |
| Inspector, išlikęs MRTR serveris | Ta pati `tools/list` komanda su `05-AdvancedTopics/samples/advanced_server.py` | Septyni dabartiniai įrankiai; išėjimo kodas 0. Interaktyvų iškvietimą išbandė SDK kliento/testai, o ne šis CLI iškvietimas |
| Visos vietinės nuorodos ir inkarai anglų kalba | Tik skaitymo `md_link_audit.py --english` iš 1 sluoksnio seanso, su JSON ataskaita šiame seanse | 177 angliški Markdown failai, 1 696 vietinės nuorodos, 0 trūkstamų paskirties vietų, 0 netinkamų fragmentų; 1 061 išorinė nuoroda nebuvo gauta |
| Visos saugyklos vietinės paskirties vietos | Koordinatoriaus įterptinis/PowerShell nuorodų auditas po pakeitimų parengimo | 8 372 Markdown failai, 36 370 vietinių paskirties vietų kandidatų, anglų kalba – 0 trūkstamų; sugeneruotuose vertimuose – 2 468 trūkstamos paskirties vietos |
| Saugomi failai ir šalinimai | `git diff --cached --exit-code` vertimams, verčiamiems paveikslėliams, pamokai „Kas pasikeitė“ ir abiem 05 modulio pakaitinėms pamokoms; patikrinta, ar egzistuoja visi pašalinti keliai | Saugomas turinys nepakeistas; pašalintų paskirties vietų nėra |

Išsaugota aprėptis: tarpiniai `input_required` ir užbaigti rezultatai, aptikimas,
podėlio užuominos, nepalaikomos versijos klaidos, trūkstama iškvietimo galimybė,
sugadinta/pasibaigusio galiojimo būsena, pakeisti argumentai, pakartotinis naudojimas su netinkamu įrankiu, autentifikuotas
subjekto susiejimas, priimta/atmesta/atšaukta įvestis ir identiškas pakartojimas.
Neapdorotos autorizavimo pakartotinės užklausos dabar naudoja naujus JSON-RPC ID. Esami neigiami
pašalintų antraščių protokolo/metodų tikrinimai išlieka.

### Likusieji pašalinimų apribojimai

- **Markdown lint patikra nešvari.** Numatytasis `markdownlint-cli2` dešimčiai
  pakeistų Markdown failų aptinka 757 radinius, palyginti su 747 1 sluoksnio
  bazine versija. Tik MD013 (80 stulpelių eilutės ilgis) aptinkamas pridėtose eilutėse, daugiausia
  reikalaujamose inventoriaus/įrodymų lentelėse; naujų ne su ilgiu susijusių taisyklių pažeidimų nėra.
  Saugykloje prašoma laikytis pagrįsto eilučių ilgio, o ne griežtos ribos. Esamas
  formatavimas šiame pašalinimo etape nebuvo perrašytas.
- **Tikslus vietinių priklausomybių rinkinys: NEPATVIRTINTA.** Sukonfigūruotas paketų tarpinis serveris
  turi tik OpenAI 3.60.0 versiją, todėl nepakeisto
  `openai==3.61.0` reikalavimo įdiegti nepavyksta. Tiesioginis PyPI ryšys nepavyksta dėl TLS rankos paspaudimo su
  `files.pythonhosted.org`. 47 testų vykdymui naudota diagnostinė OpenAI 3.60.0;
  tai nepatvirtina tikslios teikėjo prisegtos versijos. Nenaudotas nesaugus TLS apėjimas,
  bendro kompiuterio nustatymai nepakeisti, saugyklos prisegta versija nepakeista.
- **Sugeneruotus vertimus reikia sugeneruoti iš naujo.** 2 468 trūkstamos vietinės
  paskirties vietos apima 2 413 pradinių paskirties vietų ir **55 naujas pasenusias nuorodas**:
  `translations/<language>/03-GettingStarted/02-client/README.md` vis dar nukreipia
  į `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Angliškas kliento šaltinis dabar nukreipia į vykdomą sprendimą. Sugeneruokite iš naujo
  visus 55 atitinkamus vertimus, o ne redaguokite rankiniu būdu ir nepalikite netikro kodo apvalkalo.
- **Nuorodų aprėptis.** Visos saugyklos regex auditas negauna 54 491
  išorinės nuorodos kandidatų ir nepatikrina 981 kandidatų su fragmentais.
  Atskiras anglų kalbos auditas patikrina vietinius Markdown fragmentus, bet ne visus
  išverstus inkarus ar visą sugeneruotą svetainę. Kandidatų skaičius skiriasi nuo
  pradinio audito, nes klaidingi radiniai, susiję su įterptuoju kodu, atmetami anksčiau.
  Tai reiškia, kad nėra neveikiančių vietinių nuorodų anglų kalba, o ne kad jų nėra visoje saugykloje.
- **Nepakeistos pavyzdžių vykdymo aplinkos.** Rust, Java ir C# vietoje nebuvo vykdyti;
  atitinkamas SDK neįdiegtas, o jų šaltinio kodas nepakeistas.
  Tiesioginiai teikėjo iškvietimai ir autorizavimas debesijoje lieka **NEPATVIRTINTI** neturint
  prisijungimo duomenų. Nauja fikstūra skirta tik testams, tai nėra diegiama nauja pamoka.
- **Teiginys, kad „grep“ nieko neranda, sąmoningai neteikiamas.** Pašalintų funkcijų pavadinimai
  lieka neigiamuose testuose, istoriniuose įrašuose, pasenusios funkcijos paaiškinimuose,
  apsaugotoje „kas pasikeitė“ pamokoje, nekintamuose vertimuose ir Apps
  įrankio pavadinime. Aktyvūs 14 pamokos „Sampling“ pavyzdžiai pašalinti; pavadinimai
  nebuvo maskuojami siekiant dirbtinai gauti nulį atitikmenų.

### Angliški 2 sluoksnio šaltiniai, kuriuos reikia iš naujo sugeneruoti

Iš naujo sugeneruokite šiuos pakeistus angliškus šaltinius toliau nurodytomis
generuojamomis kalbomis; neredaguokite vertimų failų rankiniu būdu:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Vertimo darbo eiga suderinkite arba pašalinkite pasenusius sugeneruotus šių ištrintų šaltinių atitikmenis
:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Šios darbinės ataskaitos ir ne Markdown fikstūrų/konfigūracijos/testų failų versti iš naujo
nereikia. Esamos sugeneruotos nuorodos gali likti pasenusios
iki tos darbo eigos paleidimo; šiame PR neteigiama, kad jos jau sutvarkytos.

### Vertimų tvarkymo užklausa: užblokuota

Vėlesnėje užklausoje prašyta ištrinti pasenusius vertimus. Stebimų kelių patikra
aptiko **165 tikrai našlaičiais tapusius išverstus failus**: visų trijų ištrintų angliškų
README kelių atitikmenys yra visomis 55 sugeneruotomis kalbomis.
55 išversti 14 pamokos šakniniai README failai vis dar turi anglišką šaltinį (—
pakaitinę pastabą)— kaip ir 55 klientų pamokos, kuriose yra pasenusių Rust
nuorodų. Šiuos 110 failų reikia sugeneruoti iš naujo, o ne ištrinti visus.

Šakoje nėra dokumentuotos „Co-op Translator“ darbo eigos:
`.github/workflows/` yra tik `samples-ci.yml`. Aktyviame saugyklos
darbo eigų sąraše taip pat nėra vertimų/tvarkymo darbo eigos. Todėl
automatizuoto tvarkymo atlikti nepavyko. Sugeneruoti failai nebuvo redaguojami ar
ištrinami rankiniu būdu naudojant pakaitinį scenarijų. Saugyklos prižiūrėtojai turi atkurti
patvirtintą vertimo procesą, kad suderintų 165 našlaičiais tapusius failus ir
iš naujo sugeneruotų paveiktus šaltinius; šiame PR neteigiama, kad tai atlikta.

## 3 sluoksnio rezultatai (funkcijų PR)

Data: 2026-12-04. Naujuose pavyzdžiuose naudojamos esamos saugyklos tikslinės versijos, o ne
grįžtama prie minimalių versijų, nuo kurių palaikymas prasidėjo. Sugeneruoti vertimai neredaguojami.

### Be būsenos veikiantis pagrindinis pavyzdys

Pridėti [03.17](../03-GettingStarted/17-stateless-core/README.md) Python,
TypeScript ir C# serveriai bei SDK klientai. Du nepriklausomi HTTP klausytojai
naudoja bendrą ribotos talpos procesinę saugyklą; trečiasis klausytojas persiunčia užklausas paeiliui.
Tai įrodo galimybę naudoti rankenas keliuose klausytojuose, bet ne patvarią atskirų procesų saugyklą.
Visi klausytojai pasiekiami tik per loopback. Vieši mokomieji kredencialai nėra tikra
autentifikacija, o `clientInfo` niekada nepateikia savininko.

| Įgyvendinimas | Naujos versijos | Kompiliavimo/ir vykdymo įrodymai | Inspector 2.17.0, modernus STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Penki testai sėkmingai įvykdyti su Python 3.13.17 ir `-W error`; vietinė httpx2 versija buvo 2.16.2, todėl HTTP patikra su tikslia versija yra **NEPATVIRTINTA** | `tools/list` ir `tools/call create_basket` sėkmingai įvykdyta toje pačioje diagnostikos aplinkoje |
| TypeScript | modulinis klientas/serveris/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; penki testai sėkmingai įvykdyti su Node 26.14.0 | `tools/list` ir `tools/call create_basket` sėkmingai įvykdyta |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 kompiliavimas: nulio įspėjimų ir/klaidų; penki testai sėkmingai įvykdyti | `tools/list` ir `tools/call create_basket` sėkmingai įvykdyta |

Komandos pateiktos kiekvienos kalbos README. Bendras standartinės bibliotekos testų tvarkyklės scenarijus
vykdo tikras SDK realizacijas ir fiksuoja tikrą SDK klientų HTTP
srautą. Jis tikrina aptikimą, kiekvienos užklausos metaduomenis, sutampančias maršruto parinkimo
antraštes, `complete`, privačius/nulinės TTL trukmės įrankių sąrašo užuominų duomenis, stabilią įrankių tvarką,
nepalaikomą versiją (`-32022`), trūkstamus metaduomenis (`-32602`), pavadintos antraštės
neatitiktį (`-32020`), tęsimą kitoje replikoje, neleidimą netinkamam savininkui, neleistinus
dokumento raktus, idempotentinius papildymus ir vietinės HTTP ribos atmetimą.
Atskiri nauji STDIO procesai nepriklausomai patikrina atidaromos versijos atmetimą.

Peržiūros metu aptikta TypeScript šliuzo klaida, kurią slėpė testų registratoriaus
antraščių normalizavimas. Tiesioginės skaidytos į dalis užklausos iki pataisymo grąžino HTTP 500.
Dabar šliuzas pašalina gaunamą `Transfer-Encoding` antraštę
kartu su `Content-Length` prieš persiųsdamas buferinį turinį su `fetch`.
Bendras kelių replikų testas visais trimis šliuzais siunčia tikras skaidytas į dalis kūrimo ir tęsimo
užklausas tiesiogiai, nenaudodamas registratoriaus.

Python tikslių versijų atkūrimas nepavyko dėl sukonfigūruoto tarpinio serverio, nes jis sustoja
ties httpx2 2.16.2 versija. Saugiai pakartojus bandymą su PyPI rasta 2.17.0 versija, tačiau nepavyko užmegzti TLS
ryšio su files.pythonhosted.org. Versijos nebuvo pažemintos ir TLS tikrinimas
nebuvo išjungtas. Vėliau tikslių versijų CI patikra buvo sėkminga, kaip nurodyta toliau. Inspector C# išjungimo žurnaluose
pateikiamas automatinės prenumeratos atšaukimas; komandos baigiasi nuliniu kodu.
Tai nėra pasenusios funkcijos įspėjimas ar išbandyta prenumeratų pamoka.

### Kelių apėjimų pavyzdys

Pridėtas [03.18](../03-GettingStarted/18-multi-round-trip/README.md) tomis pačiomis trimis
kalbomis ir tomis pačiomis SDK/vykdymo aplinkos versijomis. Tik skaitomas `preview_note` įrankis
prašo pasirinkti neskelbtiną stiliaus parinktį. Python/ir TypeScript aiškiai kartoja užklausas;
C# naudoja SDK įvesties apdorojimo tvarkyklę. Visi klientai laukia sprendimo.

| Įgyvendinimas | Būsenos apsauga ir galimybių tvarkymas | Kompiliavimo/ir vykdymo įrodymai | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, atsitiktinis raktas, skambinančiojo/užklausos susiejimas, dešimties minučių TTL; aiškus formos galimybės patikrinimas | Penki testai sėkmingai įvykdyti su `-W error`; vietinė httpx2 2.16.2 versija reiškia, kad tikslios 2.17.0 versijos patikra yra **NEPATVIRTINTA** | Šiuolaikinio STDIO aptikimas ir `tools/list` sėkmingai įvykdyta |
| TypeScript | SDK pasirašytas kodekas, atsitiktinis raktas, skambinančiojo/metodo susiejimas, patikrinta įrankio/tema, TTL; SDK tikrina kiekvieną naują įvesties užklausą | Kompiliavimas ir penki testai sėkmingai įvykdyti | Šiuolaikinio STDIO aptikimas ir `tools/list` sėkmingai įvykdyta |
| C# | Laikina, terminuota duomenų apsauga, skambinančiojo/metodo/įrankio/temos susiejimas; aiški galimybės išimtis | Kompiliavimas: nulio įspėjimų ir/klaidų; penki testai sėkmingai įvykdyti | Šiuolaikinio STDIO aptikimas ir `tools/list` sėkmingai įvykdyta |

Aprėptis apima neapdorotus `input_required` ir `complete` rezultatus, trūkstamą/tik URL nurodančią
formos galimybę, pakartotinio raginimo galimybių patikras, patvirtinimą/atmetimą/atšaukimą, netinkamą
stilių, trūkstamą atsakymą, pakeistą būseną, galiojimo pabaigą, kitą skambinantįjį/temą ir
saugų tik skaitomos peržiūros pakartojimą. Tikri SDK klientai išbandomi per
STDIO ir HTTP, įskaitant atmetimą/atšaukimą/ir neatpažintą įvestį. Užfiksuotas HTTP
srautas patvirtina naujus bandymo ID, tikslų būsenos atkartojimą, nepakeistus argumentus,
`inputResponses`, formos galimybes, metaduomenis ir maršruto parinkimo antraštes.
Inspector vykdymai patvirtina tik aptikimą, **o ne** interaktyvų užbaigimą.

Python ir C# atmeta trūkstamą formos galimybę kiekvieno įrankio iškvietimo metu. TypeScript
tikrina naują įvesties užklausą; užbaigtam rezultatui po jau pateikto atsakymo
nereikia dar kartą tikrinti įvesties galimybės. Nė viena kalba nelaiko būsenos vientisumo
vienkartinio naudojimo užtikrinimu. TypeScript žetonai pasirašyti, o ne užšifruoti. Visi raktai
galioja tik proceso viduje; neteigiama, kad išbandyta produkcinė tapatybė, patvari vienkartinių reikšmių saugykla, paskirstyta
raktų tarnyba ar išorinis teikėjas.

### Likę trūkumai ir patikros ribos

- P1 įgyvendinimas ir lygiavertiškumas pagrindinėse kalbose užtikrinti. Tikslių Python
  priklausomybių vykdymą vis dar blokuoja vietinė aplinka, o ne SDK trūkumas;
  vėliau tikslių versijų Linux CI abiem naujiems Python pavyzdžiams buvo sėkminga.
  Atskirai 2 sluoksnio Linux CI įdiegė mcp 2.3.0 versiją ir sėkmingai įvykdė 47 bendrus testus,
  ([vykdyti 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  tačiau tai nėra šių naujų pavyzdžių ar httpx2 2.17.0 versijos įrodymas.
- P2 prenumeratos, Tasks, OpenTelemetry platinimas, išplėstiniai JSON Schema
  pratimai, talpyklos pataikymų izoliavimas ir papildomas Apps/autentifikavimo kalbų lygiavertiškumas
  atidėti. Esami TypeScript Apps/CIMD pavyzdžiai nedubliuojami.
  Java 2.2 šiuolaikinio kliento plėtinio apribojimas išlieka atskirai
  nustatytu leidimo pastabos trūkumu; jokių naujų teiginių apie nepalaikomas SDK versijas nedaroma.
- Abi pavyzdžių grupės registruotos esamame pavyzdžių CI mechanizme. Bendros
  tvarkyklės pakeitimai atrenka visus šešis pavyzdžius; konkrečios pamokos testai atrenka
  atitinkamus trijų kalbų variantus. Atrankos testų rinkinys sėkmingai įvykdo 53 testus.
- Visi aštuoni nauji README failai sėkmingai tikrinami su markdownlint-cli2 0.24.2, išjungus MD013,
  nes ši saugykla nenustato griežto eilučių ilgio apribojimo. Priklausomybių
  `node_modules` dokumentacija neįtraukiama.
- Angliški vietiniai taikiniai ir antraščių fragmentai tikrinami atskirai nuo
  išorinių URL ir sugeneruotų vertimų. Paruoštų šaltinių audito metu patikrinta
  185 angliški failai ir 1 748 vietinės nuorodos: nerasta trūkstamų taikinių ar netinkamų
  fragmentų; 1 087 išorinės nuorodos nebuvo tikrintos. Išorinių HTTP išteklių pasiekiamumas ir
  sugeneruotų vertimų taisymas čia lieka **NEPATVIRTINTA** ; vis dar galioja 2 sluoksnio tvarkymo
  blokavimas. Neteigiama, kad visoje saugykloje nėra neveikiančių nuorodų.
- Pakartotinis stebimų failų šablonų auditas vis dar randa istorinius paaiškinimus,
  neigiamus testus, esamą suderinamumo turinį ir sugeneruotus vertimus.
  Nauji serveriai neįgyvendina pašalintų operacijų; jų nebuvimo patvirtinimai
  bendroje tvarkyklėje yra tyčiniai. Istorinis sąrašas neištrinamas siekiant
  dirbtinai sukurti pažodinį nulio atitikmenų rezultatą.

### Saugumo tęsinys

Atvirų problemų peržiūra neaptiko nė vienos įprastos atviros problemos, kurioje būtų pranešama apie saugumo spragą.
Dependabot įspėjimai 1599/ir 1601 nurodo pažeidžiamumus `python-dotenv==1.2.1` Python
model-client ir scoped-auth sprendimuose. Atskiras pakeitimas prisega abiejų versiją prie 1.2.2,
pirmosios pataisytos versijos, skirtos
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Šeši tiksliniai model-client/autentifikavimo testai sėkmingai įvykdyti, įspėjimus laikant klaidomis.
Šie pavyzdžiai įkelia dotenv failus; nerasta įrodymų, kad būtų naudojamos įspėjime nurodytos paveiktos perrašymo API,
todėl neteigiama, kad pavyzdžius galima išnaudoti.

Tiesioginės GitHub patikros rodo, kad įspėjimai 1599/ir 1601 tebėra atviri, kol pataisa nepasieks numatytosios
šakos ir nebus atliktas pakartotinis patikrinimas. Įspėjimai 1602/ir 1603 dabar sutvarkyti, nes 14 pamokos
pašalinimas pasiekė main; 1310 jau sutvarkytas. Įspėjimai nebuvo atmesti rankiniu būdu.

Galutinis npm atkūrimas taip pat atskleidė du tranzityviuosius `cross-spawn` pažeidžiamumus
abiejuose naujuose TypeScript užrakinimo failuose: kritinį
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
ir didelį [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Abu susiję su išspręsta 7.0.6 versija ir pataisyti 7.1.0 versijoje. Pavyzdžių klientai
paleidžia pataisytus vykdomuosius failus, o ne priima savavališkas komandas;
priklausomybės radinys nereiškia, kad įrodytas pavyzdžio išnaudojamumas.

Sukonfigūruotame npm veidrodyje nėra 7.1.0 versijos, o tiesioginis TLS ryšys su npm registru nepavyko.
Vadovaujantis esama 3.05 pamokos praktika, abiejuose naujuose manifestuose dabar naudojamas
`cross-spawn` oficialus 7.1.0 leidimo archyvas, nurodytas nekintamu įrašu
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Anotuota leidimo žyma patikrinta
per GitHub; jos GPG parašas nepatikrintas. npm sugeneravo užrakto įrašus ir
SHA-512 vientisumo reikšmes, o `npm ci` patikrino archyvą. `npm ls cross-spawn`
kiekviename pavyzdyje nurodoma tik 7.1.0 versija. Abu kompiliavimai ir visi dešimt TypeScript testų
vėl sėkmingai įvykdyti. MCP SDK versijos nepakeistos.

Vėlesnis `npm audit --json` bandymas baigėsi HTTP 429 klaida sukonfigūruotame audito
tarpiniame serveryje. Antrojo pavyzdžio dubliuotas auditas nebuvo vykdomas pasiekus
užklausų dažnio ribą. Todėl naujas visas npm auditas yra **NEPATVIRTINTAS**, ir tai nėra teiginys, kad pažeidžiamumų nėra
; dvi konkrečios įspėjimų versijų ribos ir pataisyta oficialioji versija buvo
nepriklausomai patikrintos per GitHub.

### CI įrodymai po funkcijų PR atidarymo

[Vykdymas 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
sėkmingai užbaigtas ties revizija `271314b463f09e460101b68ab10130c1373491f5`,
iki atskiro cross-spawn tęsinio. Visos šešios naujų pavyzdžių užduotys CI sistemoje buvo sėkmingos.
Be būsenos veikianti Python užduotis `145239511138` įdiegė `httpx2==2.17.0` ir sėkmingai įvykdė
penkis testus per 5.978s; MRTR užduotis `145239511018` įdiegė tą pačią tikslią versiją ir
sėkmingai įvykdė penkis testus per 9.536s. Taip patvirtintas tų
nepakeistų Python šaltinių vykdymas su tiksliomis versijomis, nemaskuojant vietinio veidrodžio apribojimo.
Bendra Python užduotis `145239515462` įdiegė dotenv 1.2.2 ir sėkmingai įvykdė 47 testus.
Vėlesni, tik priklausomybes keičiantys TypeScript pakeitimai buvo perkompiliuoti ir išbandyti
vietoje; šis ankstesnis CI vykdymas nėra jų galutinių užrakinimo failų įrodymas.

### Angliški 3 sluoksnio šaltiniai, kuriuos reikia iš naujo sugeneruoti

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

Darbinės ataskaitos ir kodo/konfigūracijos/testų failų versti nereikia.
Pašalinimų sluoksnis jau sujungtas per PR 1353; funkcijos PR skirtas main
neatliekant rebase ir dar kartą neįtraukiant tų pašalinimų.

## PR atskyrimas ir vertimų generavimas iš naujo

1. `chore(samples): migrate to MCP spec 2026-07-28`: šis sąrašas, likusios
   migracijos, nuo jų priklausantys testai/dokumentacija ir faktiniai patvirtinimo įrodymai.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: patvirtintos apimties
   pašalinimai, pakeitimų pastabos, nuorodos ir testų rinkinių registracijos; išvardykite priežastis.
3. `feat(samples): add MCP 2026-07-28 samples`: pirmiausia P1 pavyzdžiai, po vieną įrašą
   naujam pavyzdžiui, vykdoma kalbų pariteto patikra, tada P2 tik ten, kur palaikoma ir patikrinta.

Kiekviename PR turi būti pateiktos atitinkamos lentelės, faktiniai versijų pakeitimai (įskaitant
„nėra“, jei versijų fiksacijos jau sutampa), vykdymo įrodymai, neišspręstos spragos ir
tikslūs angliški failai, kuriems reikia iš naujo sugeneruoti vertimus.
Vėlesni PR priklauso nuo ankstesnio sluoksnio; neįtraukite naujo turinio, kol
pašalinimų sluoksnis nebus peržiūrėtas. Nesujunkite jokio PR automatiškai.

Faktinių 1 sluoksnio angliškų šaltinių sąrašas pateiktas skiltyje
[1 sluoksnio rezultatai](#english-files-needing-translation-regeneration); 2 sluoksnio
sąrašas pateiktas skiltyje [2 sluoksnio rezultatai](#english-sources-for-layer-2-regeneration).
3 sluoksnis turi pridėti savo `git diff --name-only` sąrašą. Atitinkamos sugeneruotos kalbos yra:
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Taip pat gali reikėti iš naujo generuoti vertimus angliškoms migracijoms, sukurtoms iki šios momentinės kopijos:
2 896 atitinkamuose vertimuose vis dar yra protokolo terminijos. Šis skaičius yra
inventorizacijos žyma, o ne įrodymas, kad visi tie vertimai yra neteisingi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->