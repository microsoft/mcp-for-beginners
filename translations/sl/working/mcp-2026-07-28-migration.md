# Pregled migracije MCP 2026-07-28

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Datum pregleda:** 2026-12-04.
**Izhodišče:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Stanje:** pregled z migracijo na ravni 1, odstranitvijo na ravni 2 in rezultati vzorcev na ravni 3;
ne gre za potrdilo o dokončanju celotnega repozitorija.
Rezultati (migracije) na ravni 1 so zabeleženi v razdelku
[Rezultati ravni 1](#layer-1-outcomes-migration-pr). Dejanske odstranitve so zabeležene
v [evidenci odstranitev](#removal-ledger) in
[Rezultati ravni 2](#layer-2-outcomes-removal-pr). Novi izvedljivi primeri in
preostale vrzeli so zabeleženi v razdelku [Rezultati ravni 3](#layer-3-outcomes-feature-pr).

## Obseg in metodologija

Pred urejanjem katere koli datoteke v repozitoriju je bilo naštetih vseh 13.887 sledenih poti.
Besedilne datoteke, vključno z vsemi sledenimi prevodi, so bile pregledane glede zahtevanih
vzorcev za različico, življenjski cikel, Roots, Sampling, Logging, prenos, Tasks in napredek
Manifesti odvisnosti so bili popisani neodvisno od zadetkov ključnih besed.
Pregled je odkril 77 manifestov, 160 angleških datotek lekcij/z vzorčnim README-jem ali modulom
v formatu Markdown, 156 angleških datotek, ki ustrezajo starim ali novim izrazom protokola, ter
2.896 ustreznih prevedenih datotek v 55 jezikovnih mapah.
To so števila datotek, ne števila pokvarjenih vzorcev.

Iskanja so zajemala `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, shrambe sej,
lepljivo usmerjanje, `roots/list`, `list_roots`, `listRoots`, povratne klice roots/change
obvestila, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, naročnine na vire, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, in napredek od odjemalca do strežnika.
Nabor razširitev je vključeval tudi zvezke, skripte, manifeste in zaklepne datoteke.

Večina vzorcev je bila prenesena že v prejšnjih spremembah. Ujemanje besede ni
dokaz uporabe zastarelega vedenja v omrežnem protokolu. Negativni testi na primer preverjajo, da je odstranjena
glava odsotna; lekcija Apps vsebuje običajno orodje z imenom `ping`; Java
uporablja `initialize` za generator ključev. Nobeden od teh primerov ni ohranjanje povezave protokola.

## Verodostojni viri in razlike glede na zahtevo

Pred razvrščanjem vzorcev preberite:

- [Končni dnevnik sprememb](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Register opuščenih funkcij](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Objava ob izdaji kandidata](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Opustitve v Python SDK](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Obstoječa lekcija o migraciji](../01-CoreConcepts/mcp-2026-07-28.md)
- [Končna pravila za različice](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Končna pravila MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Razširitev Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Zahtevana skupina funkcij | Preverjeno stanje in posledice za izvedbo |
| --- | --- |
| Rokovanje, glava seje protokola, ohranjanje povezave protokola | Odstranjeno iz sodobnega jedra; ohranite negativne teste in namerno dokumentacijo o združljivosti, ne pa aktivne priporočene uporabe. |
| Zmogljivosti Roots, Sampling, Logging | Opuščeno, ne odstranjeno; najzgodnejša upravičena odstranitev je v reviziji 2027-07-28 ali poznejši. Ne uvajajte jih v novih primerih. |
| Zamenjava za Sampling | Normativni register priporoča neposredne API-je ponudnikov. MRTR spreminja dostavo še vedno opuščenega podatkovnega telesa Sampling; s tem Sampling ne postane aktivna, neopuščena funkcija. Prednost dajte obstoječim primerom z neposrednimi ponudniki. |
| Elicitation | Uporabite MRTR. Končne `inputRequests` vrednosti vsebujejo `method` in `params`; ne kopirajte zastarele oblike iz `type`/`schema` objave o izdaji kandidata. |
| Zamenjava za Roots | Uporabite izrecne argumente orodij, URI-je virov ali konfiguracijo strežnika. Vdelana zahteva Roots je podpora za združljivost, ne priporočena nova zasnova. |
| Metapodatki zahteve | Različica protokola in zmožnosti odjemalca so obvezne; identiteta odjemalca je PRIPOROČENA, ne pa OBVEZNA. V teh primerih pošljite identiteto. Ne gre za avtentikacijo. |
| Odkrivanje in usmerjanje HTTP | Izvedite odkrivanje; metodo in različico protokola ponovite v glavah HTTP. `Mcp-Name` velja za poimenovane operacije, ne pa brez razlikovanja za vsak klic RPC. |
| Rezultati in namigi za predpomnjenje | Običajni rezultati jedra uporabljajo `complete`; MRTR uporablja `input_required`. Za predpomnjenje primerni dokončani rezultati odkrivanja/seznamov/in branj zahtevajo `ttlMs` in `cacheScope`; predpomniti ni mogoče vsakega rezultata. |
| Tasks | Razširitev uvaja `resultType: "task"`. Ohranite to, namesto da bi vsak odgovor prisilili v `complete`pridobitev/posodobitev/preklic; odstranjene operacije rezultatov seznama/niso zamenjave. |
| Obvestila in pretočno pošiljanje | Za spremembe uporabite naročnine na odgovore POST, za katere se je odjemalec odločil. Napredek poteka od strežnika do odjemalca in je vezan na zahtevo. Ni samostojnega GET ali ponovitve dogodkov/ob nadaljevanju. |
| Dnevniki | Prednost dajte beleženju v stderr na ravni jezika in OpenTelemetry. Beleženje protokola za posamezno zahtevo ostaja opuščeno vedenje zaradi združljivosti, ne pa nov primer opazljivosti. |
| Avtorizacija in sheme | Pred unovčenjem kode preverite prisotnega izdajatelja; poverilnice povežite z izdajateljem; dajte prednost CIMD/predhodni registraciji namesto DCR. Uporabite dejansko podporo za JSON Schema 2020-12, vključno z lokalnimi sklici in omejenim preverjanjem. |
| Pregled dobesednih ničelnih zadetkov | Ni združljivo z ohranjenimi prevodi, zahtevanim zgodovinskim poročilom o migraciji/opombami v pozivih, negativnimi testi in veljavnimi vdelanimi podatkovnimi telesi za združljivost. Poročajte o surovih zadetkih in razvrstite vsako izjemo; ne brišite uporabnih testov ali prirejajte zgodovine, da bi ustvarili nič zadetkov. |

Izjava registra opuščenih funkcij, da ni bila odstranjena nobena funkcija, *v skladu z
pravilnikom življenjskega cikla* ne izniči prelomnih odstranitev v dnevniku sprememb.
Odločilna je končna specifikacija, ne zgodovinska objava o izdaji kandidata.

## Podpora SDK

Opombe ob izdaji so bile preverjene; podpora protokola ni bila sklepana zgolj na podlagi glavne
različice. Najnižja podprta različica in preizkušena/pripeta ciljna različica v repozitoriju sta ločeni.
Ohranite trenutne ciljne različice, ki jih zahteva [AGENTS.md](../AGENTS.md), namesto da bi
že prenesene vzorce znižali na prvo podprto izdajo.
Noben vzorec ni označen kot LEGACY zgolj zato, ker manjka lokalni prevajalnik ali zrcalni paket.

| SDK | Prva stabilna podprta različica, potrjena z dokazi iz izdaj | Obstoječa ciljna različica repozitorija | Opombe |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Uporabite `MCPServer` in sodobni `Client`; preverite dejanski promet odkrivanja. |
| TypeScript/modularni SDK JavaScript | [jedro 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) in ustrezne modularne pakete | 2.4.0; adapter Node 2.1.2 | Stari monolitni/zastareli adapter ni ciljna različica. Paketi imajo neodvisne različice adapterjev. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Preverite odkrivanje/in pogajanje za posamezno zahtevo, ne zgolj sklicev na pakete. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Uporabite `io.modelcontextprotocol.modern`. Opombe ob izdaji izrecno navajajo, da sodobne razširitve odjemalca še niso podprte. |
| Spring AI | [preverjena podprta izdaja 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Izrecni `MODERN` je prisoten v konfiguracijah strežnika. Najzgodnejša podprta izdaja ni bila neodvisno potrjena. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` sam še vedno izbere zastareli življenjski cikel; uporabite izrecni življenjski cikel odkrivanja. |
| Inspector | [trenutna stabilna različica 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Izdaja vključuje varnostne popravke. Ne uporabite starejše privzete različice zrcala. |

## Popis vzorcev in odločitve

Poti z zavitimi oklepaji označujejo sosednje mape, ne dodatnih nepregledanih projektov.
`ok` pomeni, da pri statičnem pregledu ni bila ugotovljena prepovedana aktivna uporaba; izvedba
pa ostaja **NEPREVERJENA** do zabeležitve spodaj. Podprta različica SDK ne pomeni
trditve, da je izvedena vsaka izbirna razširitev. Skupni testni manifesti podedujejo SDK vzorca, ki jim pripada; primeri, ki uporabljajo samo SDK oblaka, niso SDK-ji strežnika MCP.
Skupni testni manifesti podedujejo SDK vzorca, ki jim pripada; primeri, ki uporabljajo samo SDK oblaka, niso SDK-ji strežnika MCP.

| datoteka/mapa | lekcija | jezik/SDK | uporabljene funkcije | stanje (odstranjeno/opuščeno/v redu) | ali SDK podpira 2026-07-28? (D/N + različica) | odločitev (MIGRIRAJ / ODSTRANI / ZASTARELO / OHRANI) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Varnost | modularni SDK TypeScript | Sodoben HTTP, CIMD, preverjanje izdajatelja, izrecna združljivost z DCR | v redu | D, 2.4.0 | OHRANI |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Prvi strežnik | C#, Spring AI, Python, Rust, TypeScript | Odkrivanje, orodja, stdio/HTTP, metapodatki | v redu | D, 2.4.0 / 2.1.0 z Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | OHRANI |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Odjemalec | C#, Java, Python, Rust, TypeScript | Sodobno odkrivanje in klici kalkulatorja | v redu | D, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | OHRANI |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Seznami odjemalca | C#, Java, Python, TypeScript | Sodobni primeri odjemalca, zajeti v testnih zbirkah | v redu | D, ciljno različico določa pripadajoča testna zbirka | OHRANI |
| `03-GettingStarted/02-client/client_example_rust.rs` | Osiroteli seznam odjemalca | Rust | Zastareli `serve()` in neobstoječa sosednja pot kalkulatorja | odstranjeno | D, rmcp 3.12.1 podpira zamenjavo | ODSTRANI: zaključeno na ravni 2; podvojitev izvedljive rešitve za Rust |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Odjemalec modela | C#, Java, Python, Rust, TypeScript | Neposredna integracija ponudnika in usmerjanje orodij | v redu | D, ciljni različici v pripadajočih manifestih sta aktualni | OHRANI |
| `03-GettingStarted/04-vscode/solution` | VS Code | Konfiguracija gostitelja | Zagon lokalnega kalkulatorja | v redu | D, sklicuje se na sodobne strežnike; podpora gostitelja je ločena | OHRANI |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Sodoben lokalni prenos | v redu | D, 2.4.0 / 2.3.0 | OHRANI |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Trenutni modularni strežnik, vendar zastarel opis paketa | v redu | D, 2.4.0 | MIGRIRAJ: popravi oznako specifikacije in preveri izvedljivo datoteko. **Zaključeno na ravni 1:** `package.json` opis zdaj navaja 2026-07-28; preverjeni so bili gradnja, surovi promet stdio in Inspector 2.17.0 (glej rezultate) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Napredek, vezan na zahtevo, in klici brez stanja | v redu | D, 2.4.0 / 2.3.0 | OHRANI |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Sodoben odjemalec, sodoben strežnik, napredek | v redu | D, 2.2.0 / Spring AI 2.1.0 | OHRANI |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Izrecno odkrivanje, HTTP brez stanja | v redu | D, 3.12.1 | OHRANI |
| `03-GettingStarted/07-aitk/solution` | Dodelitev zbirke orodij | Seznam Python | Orodje kalkulatorja za kvadratni koren | v redu | D, sklicuje se na rešitev Python 2.3.0 | OHRANI |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Napredni strežnik | Python/TypeScript | Sheme in nizkonivojski obravnavalniki orodij | v redu | D, 2.3.0 / 2.4.0 | OHRANI |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Lokalna avtentikacija z bearer žetonom | Python/TypeScript | Zaščitena sodobna končna točka | v redu | D, 2.3.0 / 2.4.0 | OHRANI |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Laboratorijska vaja JWT | Knjižnice JWT, brez SDK MCP | Vaje preverjanja žetonov | v redu | D prek priloženih sodobnih primerov avtentikacije; brez samostojne odvisnosti MCP | OHRANI |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Avtentikacija z omejenim obsegom | Python/TypeScript | Dostopni žetoni JWT in sodobna orodja | v redu | D, 2.3.0 / 2.4.0 | OHRANI |
| `03-GettingStarted/14-sampling/code/python` | Zahteve za model, ki jih upravlja odjemalec | Python | Vdelava opuščenega Sampling v MRTR, povratni klic ponudnika, primerjava z neposrednim LLM | opuščeno | D, 2.3.0; ne gre za izjemo zaradi nepodprtega SDK | ODSTRANI: zaključeno na ravni 2; povezani sta zamenjavi z neposrednim ponudnikom in elicitation |
| `03-GettingStarted/14-sampling/solution/python` | Dodelitev opisa izdelka | Python | Isti zastareli payload Sampling prek MRTR | zastarelo | Da, 2.3.0 | ODSTRANI: opravljeno v 2. plasti; uporabne učne točke so ohranjene v nadomestnem obvestilu |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Viri uporabniškega vmesnika, izolirani gostitelj, klici orodij aplikacije | v redu | Da, jedro 2.4.0; ext-apps 2.0.4 | OHRANI; razlikuj med imenom orodja aplikacije in odstranjenim RPC-jem jedra |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Zaganjalnik aplikacij | ovoj npm | Zaženi podrejeni projekt | v redu | Da prek manifesta podrejenega projekta | OHRANI |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK ponudnika | Odkrivanje Toolboxa v zunanji storitvi | v redu | Da, MCP 2.3.0; storitev v živo ni preverjena | OHRANI |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Kalkulatorji | Vseh šest glavnih jezikov | Orodja, odkrivanje, sodobni prenosi | v redu | Da, trenutne ciljne različice | OHRANI |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Skupna preverjanja | C#, Node, Python | Pozitivno preverjanje sodobnega delovanja in negativne trditve o odstranjenih metodah | v redu | Da, različice vzorčnih projektov | PRENESI samo teste, povezane s spremenjenimi/odstranjenimi vzorčnimi projekti; ohrani negativne trditve |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktična uvedba | C#/Aspire | Sodobni HTTP in privzete nastavitve storitev | v redu | Da, MCP 2.4.0; infrastrukturni projekti nimajo odvisnosti od MCP | OHRANI |
| `04-PracticalImplementation/samples/java/containerapp` | Varnost vsebine | Java/LangChain4j | Sodobni klici orodij in zunanji ponudnik varnosti | v redu | Da, sodobni odjemalec je konfiguriran; ponudnik zahteva poverilnice | OHRANI |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktični strežniki | JavaScript, TypeScript, Python | Sodobna orodja/viri/pozivi | v redu | Da, 2.4.0 / 2.3.0 | OHRANI |
| `04-PracticalImplementation/pagination` | Ostranjevanje | Python | Omejeno izpisovanje in kazalci | v redu | Da, skupna zbirka testov za Python 2.3.0 | OHRANI |
| `05-AdvancedTopics/samples` in korenske zahteve | Skupna napredna zbirka testov | Python | Izrecni ročaji, pridobivanje od uporabnika prek MRTR, napredek, neposredni ponudnik, čakalniški prenos | v redu | Da, 2.3.0 | OHRANI; podporo za jezike razširi ločeno |
| `05-AdvancedTopics/mcp-root-contexts` | Izrecni kontekst | Skupna zbirka za Python | Izrecni argumenti/viri in pooblaščeni ročaji, ne zmožnost Roots | v redu | Da, 2.3.0 | OHRANI: že zdaj uporabna zamenjava |
| `05-AdvancedTopics/mcp-sampling` | Ustvarjanje prek neposrednega ponudnika | Skupna zbirka za Python | API Responses ponudnika, ne protokolarni Sampling | v redu | Da, 2.3.0 | OHRANI: zamenjava, ki jo priporoča register |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | SODOBNI zaščiteni strežnik | v redu | Da, 2.2.0 / 2.1.0 | OHRANI |
| `05-AdvancedTopics/web-search-mcp` | Iskanje po spletu | Skupna zbirka za Python | Orodja za iskanje in neposredni klici ponudnika | v redu | Da, 2.3.0 | OHRANI |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integracija agenta | Python/zvezek | Lokalni most MCP in meja oblaka | v redu | Da, skupna različica 2.3.0; storitev v živo ni preverjena | OHRANI |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Gostovani agent | SDK-ji ponudnikov/agentov | Odobritev zunanjega orodja in iskanje orodij | v redu | Brez neposrednega SDK-ja strežnika MCP; zunanji protokol ni preverjen | OHRANI, izrecno ohrani opozorila glede različic storitve |
| `06-CommunityContributions/samples/python` | Prispevek CSV | Python | Sodobna orodja in omejen vhod CSV | v redu | Da, 2.3.0 | OHRANI |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenariji zgodnje uporabe | Python | Sodobna orodja in testi, izolirani od ponudnika | v redu | Da, 2.3.0 | OHRANI |
| `08-BestPractices/samples/python` | Dobre prakse | Python | Preverjanje orodij, omejeno delovanje, sodobni metapodatki | v redu | Da, 2.3.0 | OHRANI |
| `08-BestPractices/reliability-sidecars/python` | Stranski modul za zanesljivost | Python, brez odvisnosti od MCP | Ponovni poskusi in idempotentnost na ravni aplikacije | v redu | Brez SDK-ja za žično komunikacijo; uporabno skupaj s sodobnimi strežniki | OHRANI |
| `09-CaseStudy/docs-mcp/solution/python` | Pridobivanje dokumentacije | Python | Sodobna orodja za dokumentacijo in učni načrti | v redu | Da, 2.3.0 | OHRANI |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Dokumentacija za urejevalnik | Konfiguracija gostitelja | Zunanji strežnik v VS Code | v redu | Zunanji gostitelj/delovanje strežnika ni preverjeno | OHRANI |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` in korenski pyproject | Delavnice o potekih dela | Python | Brskalnik/vreme/orodja GitHub, odkrivanje, izrecne odobritve | v redu | Da, 2.3.0 | OHRANI |
| `11-MCPServerHandsOnLabs/solution` in requirements-test | Podatkovna zbirka/delavnice RAG | Python | Sodobna orodja, MRTR, zastareli klic beleženja protokola | zastarelo | Da, 2.3.0 | PRENESI izpis dnevnikov na stderr in posodobi odvisna preverjanja/dokumentacija. **Opravljeno v 1. plasti:** `sales_summary` dnevnike na stderr prek `logging`; preizkus žične komunikacije, pet datotek README delavnic in `VALIDATION.md` posodobljeno (glej rezultate) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Učno besedilo v angleščini | Učni načrt | Dokumentacija in vdelani izseki kode | Trenutne razlage in zgodovinske/reference na zastaranje | v redu | Za izseke kode uporabi tabelo SDK-jev za posamezne projekte | PRENESI preostala priporočila/samo navigacijo; ohrani točna opozorila |
| `01-CoreConcepts/mcp-2026-07-28.md` | Kaj se je spremenilo | Zgodovinska primerjava | Namerni primeri pred/in po spremembi žične komunikacije | v redu | To ni izvedljiv zastarel vzorčni projekt | OHRANI; nikoli ne izbriši |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Zgodovinski dokazi | Dokumentacija | Prejšnje revizije in zabeležene omejitve | v redu | To niso vzorčni projekti, ki bi jih bilo mogoče zagnati | OHRANI zgodovino; dodaj trenutne rezultate |
| `translations/**`, `translated_images/**` | Ustvarjeni učni načrt | Ustvarjene kopije | Starejše reference na protokol, vključno z že odstranjenimi učnimi lekcijami v angleščini | zastarelo/odstranjene reference | Podpore SDK-ja ne sklepaj iz prevedenega besedila | OHRANI nespremenjeno; ponovno ustvari iz spremenjenih angleških virov |

V tem začetnem popisu ni potrjenih zastarelih vzorčnih projektov z nepodprtim SDK-jem.
Sodobno zmožnemu SDK-ju ne dodajaj napačne oznake za zastarelo, ker izvedba ne uspe
na tem računalniku. Manjkajoča podpora za funkcije sodi v tabelo vrzeli.

## Evidenca odstranitev

Druga plast iz osnovne različice prve plasti izbriše naslednje datoteke. Spodnje poti so
zgodovinski zapisi in ne povezave do datotek, ki ne obstajajo več. Zaščitena lekcija
o spremembah in ustvarjeni prevodi ostanejo nespremenjeni.

| Dejansko odstranjeno ali ohranjeno področje | Razlog | Kaj ga nadomesti |
| --- | --- | --- |
| IZBRIŠI `03-GettingStarted/02-client/client_example_rust.rs` | Zastarel življenjski cikel; podvaja delujočega sodobnega odjemalca Rust in nima neodvisnega manifesta/testni vnos; sklicuje se na neobstoječi sosednji strežnik | [Sodobna rešitev Rust](../03-GettingStarted/02-client/solution/rust/README.md); lekcija za odjemalce ohrani to povezavo in doda obvestilo o zamenjavi |
| IZBRIŠI `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Prenos MRTR je sodoben, vendar je Sampling še vedno zastarel; primerjava neposrednega ponudnika podvaja obstoječe učenje o ustvarjanju | [Odjemalci modelov z neposrednim ponudnikom](../03-GettingStarted/03-llm-client/README.md), [neposredno ustvarjanje](../05-AdvancedTopics/mcp-sampling/README.md), in [pridobivanje od uporabnika prek MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| IZBRIŠI `03-GettingStarted/14-sampling/solution/README.md` in `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Dodelitev opisa izdelka ponavlja isto zastarelo zmožnost in je odvisna od izbrisanega pripomočka ponudnika | [Obvestilo o zamenjavi lekcije](../03-GettingStarted/14-sampling/README.md); brez podvojene dodelitve ali nedelujoče povezave do prihodnjega vzorčnega projekta |
| ODSTRANI odseke in izseke učne vsebine iz `03-GettingStarted/14-sampling/README.md` | Staro besedilo je napačno navajalo, da MRTR posodablja Sampling | Kratko nadomestno obvestilo na obstoječi poti, s povezavami do neposrednega ponudnika/trenutnega pridobivanja od uporabnika in normativnega zastaranja/povezave do dnevnika sprememb |
| IZBRIŠI `03-GettingStarted/tests/python/test_sampling.py`; zamenjaj samo preverjanja zaščite, ki niso vezana na zmogljivosti | Katalog, specifičen za vzorčni projekt/preverjanja ponudnika nimajo več pripadajočega vzorčnega projekta; z izbrisom nepovezane zaščite za nadaljevanje bi se zmanjšala pokritost | [Preizkusni pripomoček za pridobivanje od uporabnika](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [regresijski testi MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), in obstoječi testi [neposrednega ponudnika](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` ohranja vezavo na overjeno identiteto subjekta |
| Samostojni Roots/imena map lekcij Sampling v modulu 05 | Niso kandidati za odstranitev: vsebina že uči izrecni kontekst/neposredne API-je | Ohrani trenutne zamenjave in pojasni opombe o zastarelosti |
| Orodje aplikacije Apps z imenom `ping` | Ni odstranjen RPC jedra; običajna `tools/call` imena določa aplikacija | Ohrani funkcionalnost Apps; pojasni ali preimenuj le, če je potrebno, da se prepreči zmeda |

Skupaj je bilo odstranjenih 15 datotek: Rustov izpis, 13 datotek kode/in dokumentacije za lekcijo 14 ter testna datoteka Sampling. Pot lekcije ostane kratko obvestilo.
Različice SDK-jev se niso spremenile; odstranitev dveh zastarelih manifestov ni nadgradnja različice.
Popravki vhodne navigacije zajemajo korensko

in vstopno točko pyproject, lekcije za odjemalca in napredni strežnik, Apps `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`ter navigacijo, dokumentacijo skupnih testov za Python in trenutno
vstopno točko. Revizijske omembe zgodovine dnevnika sprememb `changelog.md`
ostanejo kot zgodovina, ne kot aktivne/povezave ali navodila.
ne registrira več nobenega od obeh `.github/samples.json` izbrisanih vzorčnih projektov, preverjanja izsekov dokumentacije pa ne pričakujejo več blokov Python
v nadomestnem obvestilu; regresijski testi izbire CI zavračajo upokojene korenske poti.
Celovitost nadaljevanja, potek veljavnosti, vezava na

klicatelja ter ponovitev enake zahteve/ostanejo pokriti z uporabo dejanskega pridobivanja od uporabnika prek SDK-ja. Preizkusni pripomoček ni
nov vzorčni projekt za vrzel, produkcijski sistem odobritev ali zamenjava za tretjo plast.
Pregled učnega načrta

## Jeziki označujejo izvedljivo izvorno kodo ali prikazane izseke kode, ne prevodov.

Modul 03 običajno podpira Python, TypeScript, C
, Java in Rust; njegov kalkulator JavaScript#je tudi polnopravni primer. Modul 05 je večinoma Python ter Java
OAuth in Python
gostovani agenti. Spodaj navedene izpustitve jezikov niso napake SDK-jev./Modul# lekcija

| Pojmi/Jeziki ali oblika | 00 Uvod; glosar | Gostitelji, odjemalci, strežniki, terminologija |
| --- | --- | --- |
| Pojmovno | 01 Osnovni pojmi; kaj se je spremenilo | Orodja |
| viri | pozivi, metapodatki, odkrivanje, zgodovinska razlika/Python, JavaScript, C/, izseki Java; diagrami selitve | 02 Varnost; varnostni nadzor; dobre prakse in strani s hitrimi napotki#Meje pooblastil, vbrizgavanje pozivov, zaupanje, obsegi |
| Pojmi, vzorec CIMD v TypeScriptu | 02 Azure Content Safety in vodič za izvedbo | Varnostna meja ponudnika |
| Pojmi, povezani s praktičnimi vzorčnimi projekti | 03.01 Prvi strežnik | Orodja in prenosi |
| Python, TypeScript, C | , Java, Rust | 03.02 Odjemalec#Odkrivanje, izpis orodij |
| klicanje | Python, TypeScript, C/, Java, Rust | 03.03 Odjemalec LLM#Neposredna integracija ponudnika, ki jo upravlja odjemalec |
| Python, TypeScript, C | , Java, Rust | 03.04 VS Code#Konfiguracija gostitelja |
| JSON in povezave do delujočih strežnikov | 03.05 Stdio | Prenos lokalnega procesa, disciplina stderr |
| Python, TypeScript, C | 03.06 Pretakanje HTTP | HTTP brez stanja, napredek v okviru zahteve# |
| Python, C | , Java, Rust | 03.07 Komplet orodij#Gostiteljski |
| poskusi z modeli | Dodelitev Python in napotki za gostitelja/03.08 Testiranje | Trditve o žični komunikaciji in ponaredki ponudnika |
| Skupne zbirke Python, Node, C | , Java, Rust | 03.09 Uvedba#Uvedba brez stanja in pooblastila |
| Pojmovno | 03.10 Napredno | Orodja nižje ravni in preverjanje |
| Python, TypeScript | 03.11 Preprosta avtentikacija | Nosilni |
| žetoni JWT, obsegi | Python, TypeScript/03.12 Gostitelji | Konfiguracija za posameznega gostitelja |
| JSON in napotki | 03.13 Inspector | Odkrivanje orodij, izvajanje, odpravljanje napak |
| Ukazi Inspectorja | 03.14 Opomba o zamenjavi za Sampling | Napotki za neposrednega ponudnika in pridobivanje od uporabnika; zastarela učna vsebina je bila odstranjena v drugi plasti |
| Samo referenca; brez izvedljive predstavitve Sampling | 03.15 Apps | Vir uporabniškega vmesnika, orodja, izolirani gostitelj |
| Samo TypeScript | 03.16 Foundry Toolbox | Orodja zunanjega Toolboxa |
| Python; potreben je oblak | 03.17 Jedro brez stanja | Odkrivanje, metapodatki, izrecni ročaji, izmenjujoči se poslušalci, namigi za zasebni predpomnilnik |
| Python, TypeScript, C | 03.18 Vnos z več krogi | Pridobivanje od uporabnika, odločitve uporabnika, zaščiteno stanje, ID-ji ponovnih poskusov, omejitve ponovitev# |
| Python, TypeScript, C | 03 Kalkulatorji | Izvedbe orodij, napake, sodobna preverjanja žične komunikacije# |
| Python, TypeScript, JavaScript, C | , Java, Rust | 04 Praktična izvedba; ostranjevanje#Orodja |
| viri | pozivi, varnost vsebine, uvedba, ostranjevanje/Python, TypeScript, JavaScript, C/, Java; ostranjevanje v Pythonu | 05.01 Integracija#Meje ponudnika |
| Skupni Python | 05.02 Večmodalnost | Tipizirana slika |
| zvok | besedilna vsebina/Skupni Python/05.03 OAuth | Sodobni MCP, zaščiten z OAuth |
| Java | Spring AI | 05.04 Izrecni kontekst/Seznami dovoljenih argumentov, URI-ji virov, potečni ročaji |
| Skupni Python | 05.05 Usmerjanje | Usmerjanje aplikacije; napotki za glave |
| Skupni Python; brez izvedljivega prehoda za glave | 05.06 Neposredno ustvarjanje | Neposredni API ponudnika, proračuni, obravnava napak |
| Skupni Python | Skupni Python | Skupni Python |
| 05.07 Skaliranje | Replike in stanje aplikacije | Konceptualno; brez izvedljivega primera krožnega razporejanja |
| 05.08 Varnost | Avtorizacija za posamezne operacije | Povezave in smernice za Python |
| 05.09 Spletno iskanje | Orodja, ki jih zagotavljajo ponudniki | Python |
| 05.10 Pretakanje v realnem času | Omejen napredek/preklic | Skupna raba Pythona; brez izvedljivega primera naročnine |
| 05.11 Iskanje v realnem času | Poizvedbe, prilagojene kontekstu | Skupna raba Pythona |
| 05.12 Entra | Identiteta in avtorizacija | Smernice; meja oblaka |
| 05.13 Integracija agenta Foundry | Most MCP in izolacija ponudnika | Python/zvezek |
| 05.14 Inženiring konteksta | Proračuni konteksta in pridobivanje | Skupna raba Pythona |
| 05.15 Transport po meri | Čakalna vrsta v procesu, ki prenaša dejanska sporočila MCP | Python |
| 05.16 Funkcije protokola | Odkrivanje, pridobivanje podatkov MRTR, napredek, namigi predpomnilnika | Skupna raba Pythona |
| 05.17 Nasprotujoči si agenti | Skupna orodja, nasprotujoče si vloge sklepanja | Skupna raba Pythona |
| 05.18 Gostovani agent | Odkrivanje orodij, odobritve, iskanje orodij | Python, C#; potreben je oblak |
| 06 Skupnost | Zasnova prispevkov in omejena orodja CSV | Python |
| 07 Zgodnje uvajanje; strežniki Microsoft | Kompromisi pri scenarijih in meje gostitelja/storitev | Scenariji Python in konceptualne smernice |
| 08 Najboljše prakse; stranski procesi za zanesljivost | Preverjanje, ponovni poskusi, idempotentnost, preklic | Python |
| 09 Kazalo študij primerov | Vzorci v produkciji in opozorila | Konceptualno |
| 09 Azure DevOps/YouTube | Zunanja avtomatizacija in odobritev zapisovanja | Konceptualno/zunanji |
| 09 API Management | Prehod od API-ja do orodja | Zunanji/smernice za oblak |
| 09 Docs MCP, scenariji 1–3 | Pridobivanje, učni načrti, integracija z urejevalnikom | Python in konfiguracija gostitelja |
| 09 Publora | Oddaljeno objavljanje in avtorizacija | Smernice za zunanjo storitev |
| 09 Potovalni agenti | Orkestracija agentov | Smernice za zunanji primer |
| 10 Laboratorijska vaja 1 | Modeli in gostitelji | Konfiguracija orodij |
| 10 Laboratorijska vaja 2 | Orodja brskalnika in odjemalec modela | Python |
| 10 Laboratorijska vaja 3 | Vremenski strežnik in Inspector | Python |
| 10 Laboratorijska vaja 4 | Avtorizirani GitHub/Avtomatizacija VS Code | Python |
| 11.00 Uvod | Integracija podatkovne zbirke | Skupna rešitev za maloprodajo v Pythonu |
| 11.01 Arhitektura | Repozitorij/meje ponudnikov | Skupna rešitev za maloprodajo v Pythonu |
| 11.02 Varnost | Avtorizacija trgovin in večnajemništvo | Skupna rešitev za maloprodajo v Pythonu |
| 11.03 Nastavitev | Odvisnosti in lokalne storitve | Python, SQL, vsebniki |
| 11.04 Podatkovna zbirka | Shema, varnost vrstic, vektorji | SQL |
| 11.05 Strežnik MCP | Sodoben življenjski cikel in MRTR | Python |
| 11.06 Orodja | Omejene poizvedbe za maloprodajo | Python |
| 11.07 Semantično iskanje | Meja vdelav in pridobivanje | Python, PostgreSQL/pgvector |
| 11.08 Testiranje | Integracija protokola in podatkovne zbirke | Python |
| 11.09 VS Code | Konfiguracija lokalnega gostitelja | JSON |
| 11.10 Uvajanje | Zaščitena oddaljena meja | Smernice; lokalni primer uporablja stdio |
| 11.11 Nadzor | Dnevniki aplikacije in metrike | Python; beleženje protokola zahteva migracijo |
| 11.12 Najboljše prakse | Avtorizacija, obravnava napak, operacije | Skupna rešitev v Pythonu |
| 12 Orodja; 12.01 Aplikacija Copilot | Nastavitev gostitelja in odobritev orodij | Konfiguracija in smernice |

## Analiza vrzeli

P1 je osrednji strežnik/pravilnost odjemalca in nadomestitev odstranjenega učnega gradiva.
P2 so izbirne razširitve, operativna poglobitev in dodatna jezikovna enakovrednost.
P3 je dopolnilna pedagogika. Predlagane poti niso povezave, dokler ne obstajajo.
Iskanje po celotnem izvornem repozitoriju ni našlo izrecnega izvedljivega `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, ali vaje za JSON Schema `2020-12` .
Posredna podpora SDK-ja ni isto kot učna lekcija, ki to funkcijo uporablja.

| koncept | je trenutno zajeto? (kje) | vrzel | predlagani primer | ciljni modul | jeziki | prednostna naloga (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Brezstanja zahteve in izrecni ročaji | [03.17](../03-GettingStarted/17-stateless-core/README.md), dodano v 3. plasti | Za tri jezike zaključeno; porazdeljena obstojnost ni vključena v obseg | Skupna shramba aplikacije, izrecni ročaj košarice, dva poslušalca, brez afinitete | 03 | Python, TypeScript, C# | P1 |
| Odkrivanje in izbira različice | [03.17](../03-GettingStarted/17-stateless-core/README.md), dodano v 3. plasti | Za tri jezike zaključeno; točne različice Pythona preverjene v CI | Dejansko odkrivanje STDIO, napake pri nepodprtih začetnih različicah, obnovitev HTTP, samo sodobni odjemalci SDK | 03 | Python, TypeScript, C# | P1 |
| Pridobivanje podatkov MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), dodano v 3. plasti | Za tri jezike zaključeno; točne različice Pythona preverjene v CI | Neobčutljivi uporabniški vnos, sprejem/zavrnitev/preklic, zaščiteno stanje, natančen odmev in novi ID-ji | 03 | Python, TypeScript, C# | P1 |
| Zamenjava korenov | [03.17](../03-GettingStarted/17-stateless-core/README.md), dodano v 3. plasti | Za tri jezike zaključeno | Ključi dokumentov s seznama dovoljenih kot običajni argumenti; brez poljubnih poti ali zmožnosti Roots | 03 | Python, TypeScript, C# | P1 |
| Nadomestitev vzorčenja | Neposredni odjemalci ponudnikov v 03.03; generiranje v 05.06; [opomba o nadomestitvi](../03-GettingStarted/14-sampling/README.md) | Zaključeno z vnovično uporabo in novimi povezavami do uporabniškega vnosa v več jezikih/kontekstne povezave | Brez podvojenega vzorčnega tovora Sampling; MRTR ne odpravi zastarelosti Sampling | 03 in 05 | Obstoječi odjemalci Python, TypeScript, C#, Java, Rust | P1 |
| Naročnine na spremembe | Proza v protokolu/lekcije o pretakanju | Brez izvedljivega izbirnega pretakanja, potrditve, označevanja obvestil ali čiščenja ob prekinitvi povezave | `mcp-subscriptions` | 05 | Python, TypeScript, C# po preverjanju izvorne kode | P2 |
| Razširitev Tasks | Proza lekcij o osrednjih konceptih in migraciji | Brez izvedljivega trajnega opravila/pridobi/posodobi/življenjski cikel preklica | `mcp-tasks` z izrecnim dogovarjanjem o razširitvi in terminalnimi napakami | 05 | Python, TypeScript, C# po preverjanju izvorne kode; potrjena vrzel razširitve sodobnega odjemalca Java 2.2 | P2 |
| Aplikacije MCP | Izvedljiv strežnik TypeScript/gostitelj v 03.15 | Python/C# enakovrednost in matrika gostiteljev | Razširite obstoječo lekcijo, ne dodajajte še ene kopije za TypeScript | 03.15 | Python, C# samo če so API-ji SDK-ja za razširitev preverjeni | P2 |
| Obseg predpomnilnika in glave usmerjanja | [03.17](../03-GettingStarted/17-stateless-core/README.md) prehod in preverjanja žičnega protokola | Doslednost glav/zajeti so zasebni namigi z ničelnim TTL; izolacija zadetkov predpomnilnika je še odložena | Brez implementacije predpomnilnika ali trditve, da je bila ponovna uporaba predpomnilnika preizkušena | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry in stderr | Zapisovalniki stderr in proza o nadzoru | Brez vaje za širjenje konteksta sledi; maloprodaja še vedno oddaja zastarele dnevnike protokola | `mcp-observability`, izrecni `_meta` kontekst in zajem stderr | 05 | Python, TypeScript, C# po preverjanju izvorne kode | P2 |
| Okrepitev avtorizacije | Primer CIMD v TypeScriptu in testi izdajatelja | Dodatna jezikovna enakovrednost; ni mogoče predpostaviti, da je bila zunanja storitev za preverjanje pristnosti testirana | Razširite obstoječo lekcijo o preverjanju pristnosti, namesto da jo podvajate | 02 | Python, C# po preverjanju podpore SDK-ja za preverjanje pristnosti | P2 |
| Celotna različica JSON Schema 2020-12 | Običajne ustvarjene sheme | Brez osredotočene predstavitve `$defs`/`$ref`/sestavljanja in neobjektnega izhoda | `mcp-json-schema` z lokalnim razreševanjem referenc in omejitvami preverjanja | 05 | Python, TypeScript, C# po preverjanju izvorne kode | P2 |
| Pred/po migraciji | Zaščitena lekcija 01 o tem, kaj se je spremenilo | Brez izvedljive vzporedne primerjave razlik pri migraciji | Obstoječi lekciji dodajte komentirano primerjavo razlik, ko bodo primeri nadomestitve preverjeni | 01 | Najprej Python; ne oživljajte zastarelih priporočil | P3 |

## Načrt preverjanja in dokazi

**Popis je končan:** popoln pregled vseh sledenih datotek, manifestov SDK-jev, angleškega zemljevida tem,
primerjava z uradno specifikacijo in preverjanja podpore v opombah ob izdaji.
**Dokazi o izvajanju 1. plasti:** zabeleženi v
[rezultati 1. plasti](#layer-1-outcomes-migration-pr). Vzorci, ki jih 1. plast ni
spremenila, niso bili znova izvedeni, prejšnje trditve o testih repozitorija pa niso sveži
dokazi.

Začetno preverjanje okolja je odkrilo le zaganjalnik Python iz trgovine Windows, brez ukazov
Node/npm/Java/Maven/in Rust v PATH, ter zaganjalnik .NET brez nameščenega
SDK-ja, kot je bilo sporočeno. Poskus inventarja Pythona ni zagnal procesa Python in
je bil ustavljen; dokončani inventar je namesto tega uporabil PowerShell/in .NET.
Po konkretnih napakah zaradi manjkajočih orodij poskusite orodja zagotoviti ločeno, ne da bi
spreminjali skupne nastavitve računalnika. Nedostopnega izvajalnega okolja ne pripisujte
peskovniku in vzorca ne označujte napačno kot LEGACY.

Za vsak spremenjeni/novi primer zabeležite: natančno različico SDK-ja/in izvajalnega okolja, ukaz za gradnjo/in testiranje,
izhodno kodo, napake različice protokola, metapodatke zahtev,/namige protokola, `resultType`, namige predpomnilnika,
izpostavljene funkcije in rezultat Inspector 2.17.0. Ob opozorilih o zastarelosti naj preverjanje ne uspe.
Za surovi HTTP preverite zahtevane glave in odsotnost stanja seje protokola.
Meje ponudnikov posnemajte samo v testih; preverjanja pri dejanskih ponudnikih poročajte ločeno.
Po preverjanju počistite vse zagnane procese.

Izvedite lokalno preverjanje ciljnih povezav in fragmentov v angleščini in prevodih ter
ločite že obstoječe napake v prevodih od regresij. Datotek prevodov
ni mogoče ročno popravljati. Razpoložljivost zunanjih povezav je ločeno omrežno
preverjanje; iskanje po Markdownu, ki preverja samo sintakso, ne preverja povezav.
Ne trdite, da ni nedelujočih povezav, dokler katera koli kategorija ostaja nepreverjena ali neuspešna.

## Rezultati 1. plasti (migracijski PR)

Datum: 2026-12-04. Veja `leestott-migrate-samples-mcp-2026-07-28`.

### Izvedene spremembe

| Pot | Sprememba | Razlog |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` dnevniki `sales_summary row_count=<n>` prek Pythona `logging` (stderr) namesto `ctx.session.send_log_message` | Zmožnost beleženja protokola je 2026-07-28 zastarela; pomočnik SDK-ja je v osnovnem zagonu sprožil `MCPDeprecationWarning` (4 opozorila) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Klici `logging.basicConfig(level=logging.INFO)` v vstopni točki testnega strežnika | Omogočite, da je vrstica stderr vidna v preizkusu žičnega protokola |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` pripomoček zajame stderr; `test_wire_mrtr_and_stderr_logging` preveri, da ni `notifications/message` tudi ob `io.modelcontextprotocol/logLevel: info`, preveri vrstico stderr in potrdi, da ponovni poskus ne pošlje obvestila o dnevniku | Nadomesti preverjanje, da prispe obvestilo protokola o dnevniku |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Besedilo lekcije zdaj pravi, da se dnevniki za operaterje zapisujejo v stderr in da se obvestila protokola o dnevniku ne pošiljajo; `08-Testing` prikazuje `-W error` ukaz pytest | Uskladite angleške lekcije s kodo |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Posodobljene vrstice in podrazdelek »ponovno preverjanje 2026-12-04« | Zabeležite odstopanje in dokaze |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` navaja 2026-07-28 (je bil 2025-11-25) | Zastarela oznaka; koda je že uporabljala `serveStdio` z `legacy: "reject"` |
| `changelog.md` | Nov vnos »4. december 2026« | Dogovor v repozitoriju za pomembne spremembe |

### Nadgradnje različic SDK-jev

Nič. Vsi manifesti že ustrezajo ciljnim različicam iz AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 z adapterjem Node 2.1.2, C# 2.4.0 za net10.0, Java SDK
2.2.0 s Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Najnižje podprte različice v zgornji tabeli SDK-jev so navedene ločeno; nič ni bilo povrnjeno na starejšo različico.
v zgornji tabeli SDK-jev so navedene ločeno; nič ni bilo povrnjeno na starejšo različico.

### Preverjene vstopne točke (statični pregled, spremembe niso potrebne)

| Področje | Dokazi | Rezultat |
| --- | --- | --- |
| TypeScript/odjemalci JavaScript | `versionNegotiation` pripeti na 2026-07-28 | Sodobno; brez sprememb |
| TypeScript/strežniki stdio za JavaScript | `serveStdio(..., { legacy: "reject" })` | Sodobno; brez sprememb |
| TypeScript/strežniki HTTP za JavaScript | `createMcpHandler` transport na zahtevo | Sodobno; brez sprememb |
| C# | Vsak odjemalec nastavi `McpClientOptions { ProtocolVersion = "2026-07-28" }`; strežniki HTTP uporabljajo `WithHttpTransport(o => o.Stateless = true)` | Sodobno; brez sprememb |
| Java | Vsak uvoz je `io.modelcontextprotocol.modern.*`; strežniki Spring AI izberejo `MODERN` | Sodobno; brez sprememb |
| strežniki stdio za Rust (`01-first-server/solution/rust`, `samples/rust`) | Pokličejo `.serve(stdio())` vendar preglasijo `supported_protocol_versions()` na `[V_2026_07_28]` samo. V rmcp 3.12.1 `serve_server_with_ct_inner` odgovore `server/discover`, sprejme prvo zahtevo s celotno vsebino v vrstici `_meta`in zavrne `initialize` ker `negotiate_protocol_version` ne najde različice z rokovanjem. Opozorilo v inventarju glede `serve()` velja za odjemalsko stran. | Sodobno glede na pregled izvorne kode; **NI PREVERJENO z izvajanjem** (orodjarna Rust ni bila zagotovljena; nobena datoteka Rust ni bila spremenjena) |
| Python `docs_client.py` | Privzeto je `PROTOCOL_VERSION` z resničnim `send_discover`; `--legacy-server` je omogočena samo ob izrecni določitvi zunanje končne točke, izpiše obvestilo v stderr in je zavrnjena za priloženi predstavitveni primer | Namenska možnost združljivosti; brez sprememb |
| Python `ClientSession(*streams)` v `05-AdvancedTopics/samples/queue_transport.py` | Zagnano z `python -W error`: odkrivanje prikaže 2026-07-28, `tools/list` in `tools/call` uspejo, izhodna koda 0 | Sodobno; brez sprememb |
| Osirotela `client_example_rust.rs`, mape za vzorčenje lekcije 14 | Ni spremenjeno | Spadajo v plast odstranitve |

### Dokazi o preverjanju

Gostiteljska okolja izvajanja so bila pripravljena v izolirani seji; nobeno skupno
okolje ni bilo spremenjeno. Python 3.13.17 (uradni paket NuGet), Node 26.14.0
(preverjen s SHA-256 glede na uradni `SHASUMS256.txt`) in npm 11.21.3.

| Preverjanje | Ukaz (iz navedene mape) | Rezultat |
| --- | --- | --- |
| Izhodiščno stanje Labs pred popravkom | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` v `11-MCPServerHandsOnLabs/solution` | 39 uspešnih, 1 preskočen, 4 `MCPDeprecationWarning` iz `server.py:99` |
| Filter zazna staro kodo | Isti ukaz s staro `server.py` obnovljeno | 4 neuspešni |
| Labs po popravku | Isti ukaz | 39 uspešnih, 1 preskočen, brez opozoril (končni zagon 2026-12-04 16:42 UTC) |
| Namestitev in prevajanje Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Brez neveljavnih zahtev; izhodna koda 0 |
| Gradnja stdio za TypeScript | `npm ci` nato `npm run build` v `03-GettingStarted/05-stdio-server/solution/typescript` | Izhodna koda 0 |
| Žična povezava stdio za TypeScript | Surovi JSON-RPC prek stdio | `server/discover` vrne `resultType: "complete"` z `supportedVersions: ["2026-07-28"]`; `tools/list` in `tools/call` uspejo; `ping` in `initialize` vrnejo -32601; stdout vsebuje samo JSON-RPC |
| Inspector stdio za TypeScript | CLI Inspector 2.17.0, `--protocol-era modern`, `tools/list` in `tools/call` | Uspešno |
| Vzorec za transport čakalne vrste | `python -W error queue_transport.py` v `05-AdvancedTopics/samples` | Izhodna koda 0 |
| Preverjanje Markdowna | `markdownlint-cli2` v 7 spremenjenih datotekah Markdown v primerjavi z izhodiščem | 351 ugotovitev prej in potem; nobena nova ugotovitev (vse so bile že prisotne, predvsem MD013/MD022/MD032 v starih `changelog.md` vnosih) |
| Lokalne povezave in fragmenti | Skript nad 7 spremenjenimi datotekami Markdown | Preverjenih 80 lokalnih povezav, 0 manjkajočih, 0 neveljavnih fragmentov |

### Nepreverjene postavke in ovire

- **Preizkusi baze podatkov Labs.** En preizkus je preskočen, ker `TEST_DATABASE_URL` ni nastavljen. PostgreSQL v živo/pgvector ni bil na voljo.
- **Lokalni `httpx2` zaklep.** `requirements-test.txt` zaklene različico 2.17.0; edini dosegljivi indeks (je zastarel Microsoftov posredniški strežnik za pakete) seže le do različice 2.16.2 in `files.pythonhosted.org` s tega gostitelja ne uspe vzpostaviti rokovanja TLS. Lokalni nabor preizkusov Labs je tekel z različico 2.16.2. Uporabljene niso bile nobene zastavice za obid TLS ali globalne namestitve. **Koordinator je sporočil posodobitev CI navzgorvodno:** [opravilo Labs za Linux v plasti 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) namestilo točno določeno različico `mcp==2.3.0` in `httpx2==2.17.0`; `python -m pytest -q` vrnilo `39 passed, 1 skipped in 3.00s` pri `2026-12-04T16:51:34.6614726Z`. S tem je razrešeno izvajanje Labs brez povezave z natančno zaklenjeno različico v CI, ne pa omejitev lokalnega zrcalnega strežnika.
- **Inspector za strežnik Labs.** Za to spremembo ni bil znova zagnan; prejšnji zabeleženi zagon je v `VALIDATION.md`. Preizkus žične povezave stdio preverja enako delovanje.
- **Spletni način Inspector.** Inspector 2.17.0 privzeto uporablja obdobje starejšega protokola, zato so priložnostni zagoni CLI proti strežnikom, ki podpirajo samo sodobni protokol, zavrnjeni, razen če je podan `--protocol-era modern` . Obstoječi `npm run inspector` skripti in datoteke README niso bili spremenjeni; uporabniki v uporabniškem vmesniku izberejo sodobno obdobje. Zabeleženo samo kot opažanje.
- **Zaklepanje različice stdio za TypeScript.** `serveStdio` poveže različico s prvo zahtevo. Neveljavna `protocolVersion` kot prva zahteva vrne -32022, vendar drugačna različica po veljavni prvi zahtevi ni zavrnjena. To ustreza opombi o selitvi TypeScript SDK 2.4.0 in ni napaka v vzorcu.
- **Ni bilo izvedeno v plasti 1:** vzorci Java, C# in Rust (noben JDK/Maven, .NET SDK ali zbirka orodij Rust niso bili pripravljeni, nobena od teh kod pa ni bila spremenjena), poleg naborov preizkusov vzorcev, ki se jih plast 1 ni dotaknila. Tega ne razumite kot pomanjkljivosti podpore ali stanja LEGACY.
- **Izhodiščno stanje povezav v repozitoriju (po poročilu koordinatorja).** Pregledanih je bilo 8.375 sledenih datotek Markdown in 36.470 kandidatov za lokalne cilje, pri čemer je bilo izločenih 56 lažno pozitivnih zadetkov znotraj vrstične kode. Manjkajoči lokalni cilji: angleščina 0, ustvarjeni prevodi 2.413 (na primer `translations/ar/01-CoreConcepts/README.md:71` do `./mcp-2026-07-28-release-candidate.md`, in `translations/ar/02-Security/README.md:492` do `./mcp-security-best-practices-2025.md`). Ti primeri so nastali pred tem delom in jih ni mogoče urejati ročno. Zunanje povezave HTTP (54.630 pojavitev) in 973 povezav s fragmenti niso bile preverjene, zato ne trdimo, da v celotnem repozitoriju ni »nobenih nedelujočih povezav«.

### Izjeme pri klasificiranem grep-u

Namenoma nismo izvedli grep-a, ki bi vrnil dobesedno nič zadetkov. Preostali zadetki zunaj
zaščitene lekcije o migraciji so:

- Negativne trditve, da `Mcp-Session-Id` ni prisoten: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, ter preizkusi Java in Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, ki potrjuje, da sta `ping` in `logging/setLevel` zavrnjena.
- Zgodovinsko ali pojasnjevalno `2025-11-25` besedilo v `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` in `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lekcija 14 `sampling_callback` ter `03-GettingStarted/tests/python/test_sampling.py` sta bila prisotna v plasti 1; oboje je odstranjeno v plasti 2.
- Vsa `translations/` vsebina, ki se znova ustvari in ne ureja.

### Angleške datoteke, za katere je treba znova ustvariti prevode

Prevaja se samo Markdown. `translations/` ni bila spremenjena.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Spremembe datotek, ki niso Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) in tega poročila o delu ni treba znova ustvariti.

## Rezultati plasti 2 (PR za odstranitev)

Datum: 2026-12-04. Veja `leestott-mcp-invalid-sample-removals`.
Osnova: `leestott-migrate-samples-mcp-2026-07-28` pri
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

The [evidenca odstranitev](#removal-ledger) zabeleži vsako dejansko brisanje in njegovo
zamenjavo. Brez nadgradnje SDK-ja, novega vzorca učnega programa ali ročnega urejanja prevodov.

### Dokazi o preverjanju odstranitev

Lokalno okolje izvajanja: izolirani CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, in httpx2 **2.16.2**.
Različica ponudnika je diagnostični nadomestek in ne različica, ki jo določa repozitorij:
OpenAI 3.61.0; glejte spodnjo omejitev. Noben manifest ni bil znižan na starejšo različico.
Node 26.14.0 neposredno zažene predpomnjeni zaganjalnik Inspector 2.17.0, pri čemer je
`MCP_CATALOG_PATH` omejen na artefakte seje, ne na uporabnikovo domačo mapo.
Vsi spodnji ukazi se izvajajo iz korenske mape repozitorija, razen če je navedeno drugače.

| Preverjanje | Ukaz ali dokaz | Rezultat |
| --- | --- | --- |
| Ciljno nadaljevanje/regresije avtentikacije | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 uspešnih v 4,20 s; brez opozoril |
| Preživeli nabor preizkusov Python za modul 03 | Iste zastavice za opozorila z `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 uspešnih v 39,72 s; resnični SDK stdio/HTTP, meja neposrednega ponudnika je oponašana, brez opozoril |
| Zbiranje, odvisnosti, sintaksa | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | Zbranih 47; brez neveljavnih zahtev; izhodna koda 0 |
| Izbira nabora in register | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 uspešnih; izbranih 30 izvršljivih korenov naborov; korenov umaknjenih vzorcev ni |
| Obstoječa trenutna zamenjava MRTR | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Izhodna koda 0; `Protocol: 2026-07-28 complete`, sedem orodij, rezultati vira/pozivi, `beginner brief about weather`, tri opažanja |
| Inspector, preizkusna nadomestna implementacija | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; ponovite z `--method tools/call --tool-name list_records` | Izpiše `record` in `list_records`; vrne prazen seznam, `isError: false`; izhodna koda 0 |
| Inspector, preživeli strežnik MRTR | Isti `tools/list` ukaz z `05-AdvancedTopics/samples/advanced_server.py` | Sedem trenutnih orodij; izhodna koda 0. Interaktivno pridobivanje soglasja je bilo preizkušeno s preizkusi odjemalca SDK/in ne s tem klicem CLI |
| Vse angleške lokalne povezave in sidra | Samo za branje `md_link_audit.py --english` iz seje plasti 1, z JSON-poročilom v tej seji | 177 angleških datotek Markdown, 1.696 lokalnih povezav, 0 manjkajočih ciljev, 0 neveljavnih fragmentov; 1.061 zunanjih povezav ni bilo prenesenih |
| Lokalni cilji v celotnem repozitoriju | Koordinatorjeva vgrajena/referenčna revizija PowerShell po pripravi brisanj | 8.372 datotek Markdown, 36.370 kandidatov za lokalne cilje, angleščina: 0 manjkajočih; ustvarjeni prevodi: 2.468 manjkajočih |
| Zaščitene datoteke in brisanja | `git diff --cached --exit-code` za prevode, prevedene slike, lekcijo »kaj se je spremenilo« in obe nadomestni lekciji modula 05; preverjanja obstoja datotek za vse izbrisane poti | Zaščitena vsebina nespremenjena; izbrisani cilji niso prisotni |

Ohranjena pokritost: vmesni `input_required` in dokončani rezultati, odkrivanje,
namigi za predpomnilnik, napake zaradi nepodprte različice, manjkajoča zmožnost pridobivanja soglasja,
spremenjeno/poteklo stanje, spremenjeni argumenti, ponovna uporaba z napačnim orodjem, vezava overjenega
subjekta, sprejeti/zavrnjeni/preklicani vnosi in enaki ponovni poskusi.
Surovi ponovni poskusi avtorizacije zdaj uporabljajo sveže ID-je JSON-RPC. Obstoječe negativne
trditve žičnih preizkusov za odstranjene glave/metode ostajajo nespremenjene.

### Preostale omejitve pri odstranitvah

- **Preverjanje Markdowna ni čisto.** Privzeto preverjanje `markdownlint-cli2` za deset
  spremenjenih datotek Markdown poroča o 757 ugotovitvah v primerjavi s 747 v izhodiščni plasti 1
  Samo MD013 (dolžina vrstic 80 stolpcev) se pojavlja v dodanih vrsticah, predvsem v
  zahtevanih preglednicah/z dokazili; ni novih kršitev drugih pravil.
  Repozitorij priporoča razumne dolžine, ne pa stroge omejitve. Obstoječe
  oblikovanje v tej plasti odstranitve ni bilo preurejeno.
- **Natančen nabor lokalnih odvisnosti: NEPREVERJENO.** Konfigurirani posredniški strežnik za pakete
  ima OpenAI samo do različice 3.60.0, zato namestitev nespremenjene
  `openai==3.61.0` zahteve ne uspe. Neposredni PyPI ne uspe pri rokovanju TLS z
  `files.pythonhosted.org`. V 47 preizkusih je uporabljena diagnostična različica OpenAI 3.60.0;
  s tem ni potrjena natančno določena različica ponudnika. Ni bil uporabljen noben nevaren obid TLS,
  sprememba nastavitev skupnega računalnika ali sprememba različice v repozitoriju.
- **Ustvarjene prevode je treba znova ustvariti.** Od 2.468 manjkajočih lokalnih
  ciljev jih 2.413 izhaja iz izhodiščnega stanja, preostalih pa je **55 novih zastarelih povezav**:
  `translations/<language>/03-GettingStarted/02-client/README.md` še vedno kaže na
  do `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Izvorna angleška koda odjemalca zdaj kaže na delujočo rešitev. Znova ustvarite
  vseh 55 ustreznih prevodov, namesto da bi jih ročno urejali ali ohranili lažni nadomestni del kode.
- **Obseg povezav.** Regex-revizija celotnega repozitorija ne prenese svojih 54.491 kandidatov za
  zunanje povezave in ne preveri svojih 981 kandidatov s fragmenti.
  Ločena angleška revizija preveri lokalne fragmente Markdowna, ne pa vseh
  prevedenih sider ali celotnega izrisanega spletnega mesta. Števila kandidatov se razlikujejo od
  začetne revizije, ker se lažno pozitivni zadetki znotraj vrstične kode izločijo prej.
  To pomeni nič nedelujočih lokalnih sklicev v angleščini, ne pa nič nedelujočih povezav v celotnem repozitoriju.
- **Nespremenjena okolja izvajanja vzorcev.** Rust, Java in C# niso bili izvedeni lokalno;
  ustrezen SDK ni nameščen, njihova izvorna koda pa ni bila spremenjena.
  Klici ponudnikov v živo in avtorizacija v oblaku ostajajo **NEPREVERJENI** brez
  poverilnic. Nova nadomestna implementacija je namenjena samo preizkusom in ni nova lekcija, pripravljena za uvajanje.
- **Trditev o dobesedno nič zadetkih pri iskanju ni namenoma podana.** Odstranjene besede o funkciji
  se še vedno pojavljajo v negativnih testih, zgodovinskih zapisih, pojasnilih o opuščanju,
  zaščiteni lekciji »kaj se je spremenilo«, nespremenljivih prevodih in imenu orodja
  Apps. Aktivne implementacije vzorčenja v lekciji 14 so izbrisane; imena
  niso bila prikrita zgolj zato, da bi umetno dosegli nič zadetkov.

### Angleški izvorni viri za ponovno generiranje plasti 2

Te spremenjene angleške izvorne vire ponovno generirajte v spodaj navedenih
generiranih jezikih; prevedenih datotek ne urejajte ročno:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Zastarele generirane ustreznice izbrisanih izvornih datotek uskladite ali odstranite
prek prevajalskega postopka:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

To delovno poročilo in konfiguracijske/ter/testne datoteke Markdown ne
potrebujejo ponovnega generiranja prevodov. Obstoječe generirane povezave lahko ostanejo zastarele
do izvedbe tega postopka; v tem PR-ju niso prikazane, kot da bi bile popravljene.

### Zahteva za čiščenje prevodov: blokirana

V nadaljnji zahtevi je bilo predlagano brisanje zastarelih prevodov. Preverjanje sledenih poti
je našlo **165 zares osirotelih prevedenih datotek**: tri izbrisane angleške poti README
imajo ustreznice v vseh 55 generiranih jezikih.
55 prevedenih korenskih datotek README za lekcijo 14 ima še vedno angleški izvorni vir (zdaj
nadomestno obvestilo), prav tako pa tudi 55 odjemalskih lekcij z zastarelostjo povezav Rust
. Teh 110 datotek je treba ponovno generirati, ne pa izbrisati v celoti.

Dokumentirani potek dela Co-op Translator v tej veji ni na voljo:
`.github/workflows/` vsebuje samo `samples-ci.yml`. Aktivni
seznam potekov dela v repozitoriju prav tako nima poteka dela za/čiščenje prevodov. Zato
samodejnega čiščenja ni bilo mogoče izvesti. Generirane datoteke niso bile ročno urejene in ni bila uporabljena
nadomestna rešitev z brisalnim skriptom. Vzdrževalci repozitorija morajo obnoviti
odobreni prevajalski postopek, da uskladijo 165 osirotelih datotek in
ponovno generirajo prizadete izvorne vire; ta PR ne trdi, da se je to zgodilo.

## Rezultati plasti 3 (PR s funkcijo)

Datum: 2026-12-04. Novi primeri uporabljajo obstoječe ciljne različice repozitorija, ne pa znižanja na najnižje različice, pri katerih je bila podpora prvič uvedena. Generirani prevodi niso urejeni.
Generirani prevodi niso urejeni.

### Vzorčni primer brez stanja

Dodani so [03.17](../03-GettingStarted/17-stateless-core/README.md) strežniki in odjemalci SDK v Pythonu,
TypeScriptu in C.# Dva neodvisna poslušalnika HTTP uporabljata
skupno omejeno shrambo znotraj procesa; tretji poslušalnik posreduje zahteve krožno.
To dokazuje ročice med poslušalniki, ne pa trajne shrambe v ločenih procesih.
Vsi poslušalniki so omejeni na povratno zanko. Javni učni poverilni podatki niso prava
avtentikacija in `clientInfo` nikoli ne posreduje lastnika.

| Implementacija | Nove zaklenjene različice | Dokazi o gradnji/in zagonu | Inspector 2.17.0, sodobni STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Pet testov je uspešno opravilo izvajanje v Pythonu 3.13.17 z `-W error`; lokalni httpx2 je bil različice 2.16.2, zato je preverjanje HTTP z natančno zaklenjeno različico **NEPREVERJENO** | `tools/list` in `tools/call create_basket` je bilo uspešno v istem diagnostičnem okolju |
| TypeScript | modularni odjemalec/strežnik/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; pet testov je bilo uspešnih v Node 26.14.0 | `tools/list` in `tools/call create_basket` je bilo uspešno |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | gradnja SDK 10.0.404: nič opozoril/in napak; pet testov je bilo uspešnih | `tools/list` in `tools/call create_basket` uspešno |

Ukazi so navedeni v datoteki README vsakega jezika. Skupni testni gonilnik iz standardne knjižnice
izvaja dejanske implementacije SDK in beleži dejanski promet HTTP odjemalca SDK.
Preverja odkrivanje, metapodatke pri vsaki zahtevi, ujemajoče se usmerjevalne
glave, `complete`, zasebne/namige za seznam orodij z ničelno vrednostjo TTL, stabilno razvrščanje orodij,
nepodprto različico (`-32022`), manjkajoče metapodatke (`-32602`), neujemanje
imenovane glave (`-32020`), nadaljevanje med replikami, zavrnitev napačnega lastnika, prepovedane
ključe dokumentov, idempotentno dodajanje in zavrnitev na lokalni meji HTTP.
Sveži procesi STDIO ločeno preverijo zavrnitev različice ob odpiranju.

Pri pregledu je bila odkrita napaka v prehodu TypeScript, ki jo je prikrivala
normalizacija glav v zapisovalniku testov. Neposredne razsekane zahteve so pred
popravkom povzročile HTTP 500. Prehod zdaj odstrani dohodno `Transfer-Encoding` glavo
skupaj z `Content-Length` pred posredovanjem njenega medpomnjenega telesa z `fetch`.
Skupni test med replikami pošilja dejanske razsekane zahteve za ustvarjanje in nadaljevanje
neposredno skozi vse tri prehode, brez zapisovalnika.

Obnovitev natančno zaklenjene različice za Python ni uspela prek nastavljenega posredniškega strežnika, ker se ustavi
pri httpx2 2.16.2. Varni ponovni poskus proti PyPI je našel različico 2.17.0, vendar je spodletel TLS
rokovanje z files.pythonhosted.org. Zaklenjene različice niso bile znižane in preverjanje TLS
ni bilo onemogočeno. CI z natančno zaklenjeno različico je nato uspešno opravil preverjanje, kot je navedeno spodaj. Dnevniki za C v Inspectorju# ob zaustavitvi
vključujejo preklic samodejne naročnine; ukazi se zaključijo z izhodno kodo nič.
To ni opozorilo o opuščanju niti lekcija o naročninah, ki bi bila preizkušena.

### Vzorčni primer z večkratnimi izmenjavami

Dodan je [03.18](../03-GettingStarted/18-multi-round-trip/README.md) v istih treh
jezikih z enakimi zaklenjenimi različicami SDK/in izvajalnega okolja. Samo za branje `preview_note` orodje
zahteva izbiro sloga, ki ni občutljiva. Python/in TypeScript prikazujeta izrecne ponovne poskuse;
C# uporablja SDK-jev obravnavalnik vnosa. Vsi odjemalci počakajo na odločitev.

| Implementacija | Zaščita stanja in obravnava zmogljivosti | Dokazi o gradnji/in zagonu | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, naključni ključ, vezava klicatelja/na zahtevo, 10-minutni TTL; izrecna omejitev zmogljivosti obrazca | Pet testov je bilo uspešnih z `-W error`; lokalni httpx2 2.16.2 pomeni, da preverjanje natančne različice 2.17.0 ostaja **NEPREVERJENO** | Odkrivanje sodobnega STDIO in `tools/list` uspešno |
| TypeScript | podpisani kodek SDK, naključni ključ, vezava klicatelja/na metodo, preverjena tema orodja/, TTL; SDK omeji vsako novo zahtevo za vnos | Gradnja je uspela; pet testov je bilo uspešnih | Odkrivanje sodobnega STDIO in `tools/list` uspešno |
| C# | Začasna časovno omejena zaščita podatkov, klicatelja/metode/orodja/in teme; izrecna izjema za zmožnost | Gradnja: nič opozoril/napak; pet testov uspešnih | Sodobno odkrivanje prek STDIO in `tools/list` uspešno |

Pokritost vključuje surove `input_required` in `complete` rezultate, manjkajoči/samo URL
zmožnost obrazca, ponovno preverjanje zmožnosti pri pozivu, sprejmi/zavrni/prekliči, neveljaven
slog, manjkajoči odgovor, spremenjeno stanje, potek veljavnosti, drug klicatelj/temo in
varno ponovno predvajanje predogleda samo za branje. Dejanski odjemalci SDK so preizkušeni prek
STDIO in HTTP, vključno z zavrnitvijo/preklicem/neprepoznanim vnosom. Zabeleženi promet HTTP
dokazuje sveže ID-je ponovnih poskusov, natančen odmev stanja, nespremenjene argumente,
`inputResponses`zmožnosti obrazca, metapodatke in glave usmerjanja.
Preskusi Inspectorja dokazujejo samo odkrivanje, **ne** interaktivno dokončanje.

Python in C# zavrneta manjkajočo zmožnost obrazca pri vsakem klicu orodja. TypeScript
zahteva nov vhodni zahtevek; popoln rezultat po že podanem odgovoru ne
potrebuje dodatnega preverjanja zmožnosti vnosa. Noben jezik ne obravnava celovitosti stanja kot
uveljavljanje enkratne uporabe. Žetoni TypeScripta so podpisani, ne šifrirani. Vsi ključi
so lokalni za proces; ne trdimo, da smo preizkusili produkcijsko identiteto, trajno shrambo nonce-ov, porazdeljeno
storitev ključev ali zunanjega ponudnika.

### Preostale vrzeli in meje validacije

- Implementacija P1 in enakovrednost v primarnih jezikih sta zagotovljeni. Natančno izvajanje odvisnosti Python
  je še vedno blokada lokalnega okolja, ne vrzel SDK-ja;
  natančno določeni Linux CI za oba nova vzorca sta pozneje uspešno prestala teste.
  Linux CI sloja 2 je ločeno namestil mcp 2.3.0 in uspešno izvedel 47 skupnih testov
  ([izvajanja 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  kar ni dokaz za te nove vzorce ali httpx2 2.17.0.
- P2 naročnine, opravila, posredovanje OpenTelemetry, napredni JSON Schema
  preskusi, izolacija zadetkov predpomnilnika in dodatni Apps/jezikovna enakovrednost za avtentikacijo
  so odloženi. Obstoječi primeri TypeScript Apps/CIMD niso podvojeni.
  Omejitev razširitve sodobnega odjemalca v Java 2.2 ostaja ločeno
  potrjena vrzel v opombah ob izdaji; niso bile sklepane nove trditve o nepodprtih SDK-jih.
- Obe družini sta registrirani v obstoječem mehanizmu CI za vzorce. Skupne
  spremembe gonilnika izberejo vseh šest vzorcev; testi, specifični za lekcijo, izberejo
  ustrezne tri jezikovne različice. Zbirka izbirnikov uspešno prestane 53 testov.
- Vseh osem novih README-jev uspešno prestane markdownlint-cli2 0.24.2, MD013 pa je izklopljen
  ker ta repozitorij ne določa stroge omejitve dolžine vrstic. Dokumentacija odvisnosti je
  `node_modules` izključena.
- Lokalni angleški cilji in fragmenti naslovov se preverjajo ločeno od
  zunanjih URL-jev in ustvarjenih prevodov. Revizija pripravljenih izvornih datotek je preverila
  185 angleških datotek in 1.748 lokalnih povezav: nič manjkajočih ciljev in nič napačnih
  fragmentov; 1.087 zunanjih povezav ni bilo preverjenih. Razpoložljivost zunanjih HTTP-povezav in
  popravljanje ustvarjenih prevodov ostajata **NEPREVERJENO** tukaj; blokada čiščenja sloja 2
  še vedno velja. Ne trdimo, da v celotnem repozitoriju ni nobene nedelujoče povezave.
- Revizija ponavljajočih se vzorcev v sledljivih datotekah še vedno najde zgodovinska pojasnila,
  negativne teste, obstoječo vsebino za združljivost in ustvarjene prevode.
  Novi strežniki ne izvajajo odstranjenih operacij; trditve o odsotnosti v
  skupnem gonilniku so namerne. Zgodovinski inventar ni izbrisan, da bi
  umetno ustvarili rezultat z dobesedno nič zadetki.

### Varnostno nadaljnje ukrepanje

Triaža odprtih težav ni našla nobene običajne odprte težave, ki bi poročala o varnostni napaki.
Opozorili Dependabot 1599/in 1601 zadevata `python-dotenv==1.2.1` rešitve za
model-client in scoped-auth v Pythonu. Ločena objava zaveže obe na 1.2.2,
prvo popravljeno izdajo za
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Šest osredotočenih testov avtentikacije za/model-client je uspešno prestalo teste z opozorili kot napakami.
Ti vzorci naložijo datoteke dotenv; uporabe API-jev za prepisovanje, na katere se nanaša varnostno priporočilo,
nismo našli, zato ne trdimo, da je vzorce mogoče izkoristiti.

Preverjanja GitHub v živo poročajo, da sta opozorili 1599/in 1601 še vedno odprti, dokler ta popravek ne doseže privzete
veje in ni ponovno pregledan. Opozorili 1602/in 1603 sta zdaj odpravljeni, potem ko je bila odstranitev v lekciji 14
združena v main; 1310 je že odpravljeno. Nobeno opozorilo ni bilo ročno zavrnjeno.

Končna obnovitev npm je razkrila tudi dve prehodni `cross-spawn` varnostni opozorili v
obeh novih datotekah zaklepa TypeScript: kritično
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
in visoko [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Obe vplivata na razrešeno različico 7.0.6 in sta odpravljeni v 7.1.0. Vzorčni odjemalci
zaženejo fiksne izvedljive datoteke, namesto da bi sprejemali poljubne ukaze; ugotovitev o odvisnosti
ne pomeni trditve, da je bil dokazan izkoristek vzorca.

Konfigurirano zrcalo npm nima različice 7.1.0, neposredna TLS-povezava do registra npm pa ni uspela.
Po konvenciji iz obstoječe lekcije 3.05 oba nova manifesta zdaj preglasita
`cross-spawn` z arhivom izdaje 7.1.0 iz izvora pri nespremenljivi potrditvi
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Označeno izdajo smo preverili
prek GitHuba; oznaka ni preverjena z GPG. npm je ustvaril vnose zaklepa in
vrednosti integritete SHA-512 ter `npm ci` preveril arhiv. `npm ls cross-spawn`
poroča samo o različici 7.1.0 v vsakem vzorcu. Obe gradnji in vseh deset testov TypeScript
je bilo ponovno uspešnih. Zaklenjene različice MCP SDK so nespremenjene.

Naknadni `npm audit --json` poskus revizije ni uspel s HTTP 429 na konfiguriranem posredniku
za revizije. Podvojena revizija drugega vzorca po tej omejitvi hitrosti ni bila poskušana.
Zato je sveža celovita revizija npm **NEPREVERJENA**, ne pa trditev, da ni ranljivosti;
dve specifični območji različic opozoril in popravljena različica v upstreamu sta bili
neodvisno preverjeni z GitHubom.

### Dokazi CI po odprtju PR-ja funkcije

[Zagon 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
se je uspešno zaključil pri reviziji `271314b463f09e460101b68ab10130c1373491f5`,
pred ločenim nadaljnjim popravkom cross-spawn. Vseh šest novih opravil vzorcev je bilo uspešnih.
Opravilo Python stateless `145239511138` je namestilo `httpx2==2.17.0` in uspešno izvedlo
pet testov v 5.978 s; opravilo MRTR je `145239511018` namestilo isto natančno določeno različico in
uspešno izvedlo pet testov v 9.536 s. S tem je potrjeno izvajanje natančno določene različice za te
nespremenjene izvorne datoteke Python, ne da bi prikrivali omejitev lokalnega zrcala.
Skupno opravilo Python `145239515462` je namestilo dotenv 1.2.2 in uspešno izvedlo 47 testov.
Poznejše spremembe TypeScript, ki so zadevale samo odvisnosti, so bile lokalno znova zgrajene in preizkušene;
ta zgodnejši zagon CI ni dokaz za njihove končne datoteke zaklepa.

### Angleški viri za ponovno ustvarjanje sloja 3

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

Delovno poročilo in koda/konfiguracija/testne datoteke ne zahtevajo prevoda.
Plast odstranjevanja je bila že združena prek PR 1353; PR za funkcionalnost cilja na main
brez ponovnega rebaseanja ali ponovnega vključevanja teh izbrisov.

## Ločevanje PR-jev in ponovno ustvarjanje prevodov

1. `chore(samples): migrate to MCP spec 2026-07-28`: ta inventar, preostale
   migracije, odvisni testi/dokumentacija in dejanski dokazi o preverjanju.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: odstranitve v odobrenem obsegu
   opombe o zamenjavah, povezave in registracije testnih zbirk; navedite razloge.
3. `feat(samples): add MCP 2026-07-28 samples`: najprej vzorci P1, ena objava na
   nov vzorec, izvajljiva jezikovna enakovrednost, nato P2 samo tam, kjer je podprto in preverjeno.

Vsak PR mora vsebovati ustrezne tabele, dejanske spremembe različic (vključno z
»nič«, če se zaklenjene različice že ujemajo), dokaze o izvajanju, nerešene vrzeli in
natančne angleške datoteke, ki zahtevajo ponovno ustvarjanje prevodov.
Poznejši PR-ji so odvisni od predhodne plasti; ne združujte nove vsebine, preden je plast
odstranitev pregledana. Nobenega PR-ja ne združite samodejno.

Dejanski seznam angleških izvornih datotek za 1. plast je v razdelku
[Rezultati 1. plasti](#english-files-needing-translation-regeneration); 2. plasti
seznam je v razdelku [Rezultati 2. plasti](#english-sources-for-layer-2-regeneration).
3. plast mora dodati svoj `git diff --name-only` seznam. Ustrezno ustvarjeni jeziki so:
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Ponovno ustvarjanje prevodov bo morda potrebno tudi za angleške migracije pred tem posnetkom stanja:
2.896 ustreznih prevodov še vedno vsebuje protokolarno terminologijo. Ta številka
je opozorilo v inventarju, ne dokaz, da so vsi ti prevodi napačni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->