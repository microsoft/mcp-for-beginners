# Inventar migracije MCP-a 2026-07-28

Ova lekcija odnosi se na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Datum inventara:** 2026-12-04.
**Osnovna verzija:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Stanje:** inventar s migracijom 1. sloja, uklanjanjem 2. sloja i ishodima uzoraka 3. sloja;
nije potvrda dovršenosti cijelog repozitorija.
Ishodi (migracije) 1. sloja zabilježeni su u
[Ishodi 1. sloja](#layer-1-outcomes-migration-pr). Stvarna brisanja zabilježena su
u [evidenciji uklanjanja](#removal-ledger) a
[ishodi 2. sloja](#layer-2-outcomes-removal-pr). Novi izvršivi primjeri i
preostale praznine zabilježeni su u [Ishodima 3. sloja](#layer-3-outcomes-feature-pr).

## Opseg i metoda

Prije uređivanja bilo koje datoteke u repozitoriju pobrojano je svih 13.887 praćenih putanja.
Tekstualne datoteke, uključujući svaki praćeni prijevod, pretražene su u potrazi za traženim
uzorcima verzija, životnog ciklusa, Roots, Sampling, Logging, transporta, Tasks i napretka.
Manifesti ovisnosti popisani su neovisno o podudaranjima s ključnim riječima.
Inventar je pronašao 77 manifesta, 160 engleskih unosa lekcija/uzoraka README-a ili modula
u Markdownu, 156 engleskih datoteka koje odgovaraju starim ili novim pojmovima protokola te
2.896 odgovarajućih prevedenih datoteka u 55 jezičnih direktorija.
To su brojevi datoteka, a ne broj neispravnih uzoraka.

Pretrage su obuhvatile `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, pohrane sesija,
ljepljivo usmjeravanje, `roots/list`, `list_roots`, `listRoots`, povratne pozive roots/promjena
obavijesti, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, pretplate na resurse, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, kao i napredak od klijenta prema poslužitelju.
Skup proširenja obuhvaćao je i bilježnice, skripte, manifeste i datoteke zaključavanja.

Većina uzoraka prenesena je u ranijim izmjenama. Podudaranje riječi nije
dokaz naslijeđenog ponašanja na žici. Primjerice, negativni testovi potvrđuju da uklonjeno
zaglavlje nije prisutno; lekcija Apps ima običan alat naziva `ping`; a Java
koristi `initialize` za generator ključeva. Nijedno od toga nije održavanje veze na razini protokola.

## Mjerodavni izvori i razlike u odnosu na zahtjev

Prije razvrstavanja uzoraka pročitajte:

- [Konačni dnevnik promjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Registar zastarjelih značajki](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Objava o izdanju kandidatu](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Zastarjele značajke Python SDK-a](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Postojeća lekcija o migraciji](../01-CoreConcepts/mcp-2026-07-28.md)
- [Konačna pravila verzioniranja](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Konačna pravila MRTR-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Proširenje Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Tražena skupina značajki | Provjereno stanje i posljedice za implementaciju |
| --- | --- |
| Uspostava veze, zaglavlje sesije protokola, održavanje veze protokola | Uklonjeno iz moderne jezgre; sačuvati negativne testove i namjernu dokumentaciju o kompatibilnosti, a ne aktivnu preporučenu upotrebu. |
| Mogućnosti Roots, Sampling, Logging | Zastarjele, ali nisu uklonjene; najranije dopušteno uklanjanje jest revizija od 2027-07-28 nadalje. Nemojte ih uvoditi u nove primjere. |
| Zamjena za Sampling | Normativni registar preporučuje izravne API-je pružatelja. MRTR mijenja isporuku zastarjelog sadržaja Sampling; ne pretvara Sampling u aktivnu značajku koja nije zastarjela. Prednost dajte postojećim primjerima s izravnim pružateljima. |
| Elicitation | Koristite MRTR. Konačne `inputRequests` vrijednosti sadrže `method` i `params`; nemojte kopirati zastarjeli oblik iz `type`/`schema` objave o izdanju kandidatu. |
| Zamjena za Roots | Koristite izričite argumente alata, URI-je resursa ili konfiguraciju poslužitelja. Ugrađeni zahtjev Roots služi za kompatibilnost, a ne kao poželjan novi dizajn. |
| Metapodaci zahtjeva | Verzija protokola i mogućnosti klijenta obavezni su; identitet klijenta je PREPORUČEN, a ne OBAVEZAN. U ovim primjerima šaljite identitet. To nije autentifikacija. |
| Otkrivanje i HTTP usmjeravanje | Implementirajte otkrivanje; zrcalite metodu i verziju protokola u HTTP zaglavljima. `Mcp-Name` odnosi se na imenovane operacije, a ne neselektivno na svaki RPC. |
| Rezultati i naznake predmemoriranja | Obični rezultati jezgre koriste `complete`; MRTR koristi `input_required`. Za dovršene rezultate otkrivanja koji se mogu predmemorirati/popis/rezultata čitanja zahtijeva `ttlMs` i `cacheScope`; ne može se svaki rezultat predmemorirati. |
| Tasks | Proširenje uvodi `resultType: "task"`. Sačuvajte ga umjesto da svaki odgovor prisilno pretvarate u `complete`dohvati/ažuriraj/otkaži; uklonjene operacije rezultata popisa/nisu zamjene. |
| Obavijesti i strujanje | Za promjene koristite pretplate na odgovore POST uz izričito uključivanje. Napredak ide od poslužitelja prema klijentu i vezan je uz zahtjev. Nema samostalnog GET-a ni ponovnog/nastavljanja reprodukcije događaja. |
| Zapisnici | Prednost dajte zapisivanju putem jezika na stderr i OpenTelemetryju. Zapisivanje protokola po zahtjevu i dalje je zastarjelo ponašanje kompatibilnosti, a ne novi primjer opažljivosti. |
| Autorizacija i sheme | Provjerite prisutnog izdavatelja prije iskorištavanja koda; vežite vjerodajnice uz izdavatelja; dajte prednost CIMD-u/u odnosu na DCR za prethodnu registraciju. Koristite stvarnu podršku za JSON Schema 2020-12, uključujući lokalne reference i ograničenu validaciju. |
| Revizija doslovnih nula podudaranja | Nije spojiva sa sačuvanim prijevodima, obaveznim povijesnim izvješćem o migraciji/i napomenama, negativnim testovima te valjanim ugrađenim sadržajima za kompatibilnost. Prijavite sirova podudaranja i razvrstajte svaku iznimku; nemojte brisati korisne testove ni prekrajati povijest kako biste umjetno postigli nulu. |

Izjava registra zastarjelih značajki da nijedna značajka nije uklonjena *prema
pravilima životnog ciklusa* ne poništava uklanjanja koja nisu kompatibilna s prethodnim verzijama, a navedena su u dnevniku promjena.
Mjerodavna je konačna specifikacija, a ne povijesna objava o izdanju kandidatu.

## Podrška SDK-a

Provjerene su napomene uz izdanje; podrška protokola nije zaključena samo na temelju glavne
verzije. Minimalna podržana verzija i testirana/ciljna verzija repozitorija odvojene su stavke.
Zadržite trenutačne ciljne verzije koje zahtijeva [AGENTS.md](../AGENTS.md), umjesto da
vraćate već migrirane uzorke na prvo izdanje s podrškom.
Nijedan uzorak nije NASLIJEĐEN samo zato što nedostaje lokalni prevoditelj ili zrcalo paketa.

| SDK | Prva stabilna podržana verzija potvrđena dokazima iz izdanja | Postojeća ciljna verzija repozitorija | Napomene |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Koristite `MCPServer` i moderne `Client`; pregledajte stvarni promet otkrivanja. |
| TypeScript/Modularni SDK za JavaScript | [jezgra 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) i odgovarajući modularni paketi | 2.4.0; adapter za Node 2.1.2 | Stari monolitni/naslijeđeni adapter nije ciljna verzija. Paketi imaju neovisne verzije adaptera. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Provjerite otkrivanje/pregovaranje po zahtjevu, a ne samo reference na pakete. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Koristite `io.modelcontextprotocol.modern`. Napomene uz izdanje izričito navode da moderna klijentska proširenja još nisu podržana. |
| Spring AI | [provjerena podržana verzija 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Izričiti `MODERN` prisutan je u konfiguracijama poslužitelja. Najranija podržana verzija nije neovisno utvrđena. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` sam i dalje odabire naslijeđeni životni ciklus; koristite izričiti životni ciklus otkrivanja. |
| Inspector | [2.17.0, trenutačna stabilna verzija](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Izdanje sadrži sigurnosne ispravke. Nemojte zamijeniti zadanu verziju starijeg zrcala. |

## Inventar uzoraka i odluke

Putanje sa zagradama nabrajaju susjedne mape, a ne dodatne neispitane projekte.
`ok` znači da u statičkom inventaru nije utvrđena zabranjena aktivna upotreba; izvršavanje
ostaje **NEPROVJERENO** dok se ne zabilježi u nastavku. Podržana verzija SDK-a ne znači
da je implementirano svako neobavezno proširenje. Zajednički testni manifesti nasljeđuju
SDK uzorka kojem pripadaju; primjeri koji koriste samo oblačni SDK nisu SDK-ovi poslužitelja MCP-a.

| datoteka/mapa | lekcija | jezik/SDK | korištene značajke | stanje (uklonjeno/zastarjelo/u redu) | podržava li SDK verziju 2026-07-28? (D/N + verzija) | odluka (MIGRIRATI / UKLONITI / NASLIJEĐENO / ZADRŽATI) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Sigurnost | Modularni SDK za TypeScript | Moderni HTTP, CIMD, provjere izdavatelja, izričita kompatibilnost s DCR-om | u redu | D, 2.4.0 | ZADRŽATI |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Prvi poslužitelj | C#, Spring AI, Python, Rust, TypeScript | Otkrivanje, alati, stdio/HTTP, metapodaci | u redu | D, 2.4.0 / 2.1.0 uz Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | ZADRŽATI |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klijent | C#, Java, Python, Rust, TypeScript | Moderno otkrivanje i pozivi kalkulatora | u redu | D, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | ZADRŽATI |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Popisi klijenata | C#, Java, Python, TypeScript | Moderni primjeri klijenata obuhvaćeni testnim paketima | u redu | D, ciljna verzija određena paketom koji ih sadrži | ZADRŽATI |
| `03-GettingStarted/02-client/client_example_rust.rs` | Osamljeni popis klijenata | Rust | Naslijeđeni `serve()` i nepostojeća putanja susjednog kalkulatora | uklonjeno | D, rmcp 3.12.1 podržava zamjenu | UKLONITI: dovršeno u 2. sloju; duplikat izvršivog rješenja u Rustu |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Klijent modela | C#, Java, Python, Rust, TypeScript | Izravna integracija pružatelja i usmjeravanje alata | u redu | D, manifesti koji ih sadrže koriste trenutačne ciljne verzije | ZADRŽATI |
| `03-GettingStarted/04-vscode/solution` | VS Code | Konfiguracija domaćina | Pokreni lokalni kalkulator | u redu | D, koristi moderne poslužitelje; podrška domaćina zasebna je stavka | ZADRŽATI |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Moderan lokalni transport | u redu | D, 2.4.0 / 2.3.0 | ZADRŽATI |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Trenutačni modularni poslužitelj, ali zastarjeli opis paketa | u redu | D, 2.4.0 | MIGRIRATI: ispraviti oznaku specifikacije i provjeriti izvršnu datoteku. **Dovršeno u 1. sloju:** `package.json` opis sada navodi 2026-07-28; provjereni su međuizgradnja, sirovi stdio promet na žici i Inspector 2.17.0 (pogledajte ishode) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Napredak vezan uz zahtjev i pozivi bez stanja | u redu | D, 2.4.0 / 2.3.0 | ZADRŽATI |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Moderan klijent, MODERAN poslužitelj, napredak | u redu | D, 2.2.0 / Spring AI 2.1.0 | ZADRŽATI |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Izričito otkrivanje, HTTP bez stanja | u redu | D, 3.12.1 | ZADRŽATI |
| `03-GettingStarted/07-aitk/solution` | Zadatak dodjele alata | Python popis | Alat za kvadratni korijen kalkulatora | u redu | D, koristi referentno rješenje Python 2.3.0 | ZADRŽATI |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Napredni poslužitelj | Python/TypeScript | Sheme i rukovatelji alatima niske razine | u redu | D, 2.3.0 / 2.4.0 | ZADRŽATI |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Lokalna autentifikacija bearer tokenom | Python/TypeScript | Zaštićena moderna krajnja točka | u redu | D, 2.3.0 / 2.4.0 | ZADRŽATI |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Vježba s JWT-om | Biblioteke JWT-a, bez SDK-a MCP-a | Vježbe provjere tokena | u redu | D preko pratećih modernih uzoraka za autentifikaciju; nema samostalne ovisnosti o MCP-u | ZADRŽATI |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Autentifikacija s ograničenim opsegom | Python/TypeScript | JWT pristupni tokeni i moderni alati | u redu | D, 2.3.0 / 2.4.0 | ZADRŽATI |
| `03-GettingStarted/14-sampling/code/python` | Zahtjevi za modele pod kontrolom klijenta | Python | Ugradnja zastarjelog Sampling u MRTR, povratni poziv pružatelja, usporedba s izravnim LLM-om | zastarjelo | D, 2.3.0; nije iznimka zbog nepodržanog SDK-a | UKLONITI: dovršeno u 2. sloju; povezane su zamjene s izravnim pružateljem i elicitationom |
| `03-GettingStarted/14-sampling/solution/python` | Dodjela zadatka za opis proizvoda | Python | Isti zastarjeli sadržaj Sampling putem MRTR-a | zastarjelo | Y, 2.3.0 | UKLONITI: riješeno u sloju 2; korisne pouke zadržane u zamjenskoj napomeni |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI resursi, izolirano okruženje hosta, pozivi alata aplikacije | u redu | Y, core 2.4.0; ext-apps 2.0.4 | ZADRŽATI; razlikovati naziv alata aplikacije od uklonjenog core RPC-a |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Pokretač aplikacija | npm omotač | Pokrenuti podređeni projekt | u redu | Y putem manifesta podređenog projekta | ZADRŽATI |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK pružatelja | Otkrivanje alata Toolboxa na vanjskoj usluzi | u redu | Y, MCP 2.3.0; aktivna usluga nije provjerena | ZADRŽATI |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Kalkulatori | Svih šest glavnih jezika | Alati, otkrivanje, moderni prijenosi | u redu | Y, trenutačne ciljne verzije | ZADRŽATI |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Zajedničke provjere | C#, Node, Python | Pozitivno moderno ponašanje i negativne provjere uklonjenih metoda | u redu | Y, verzije uzoraka koji ih koriste | MIGRIRATI samo testove povezane s promijenjenim/uklonjenim uzorcima; zadržati negativne provjere |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktična implementacija | C#/Aspire | Moderni HTTP i zadane postavke usluga | u redu | Y, MCP 2.4.0; infrastrukturni projekti nemaju ovisnost o MCP-u | ZADRŽATI |
| `04-PracticalImplementation/samples/java/containerapp` | Sigurnost sadržaja | Java/LangChain4j | Moderni pozivi alata i vanjski pružatelj sigurnosnih usluga | u redu | Y, konfiguriran je moderni klijent; za pružatelja su potrebne vjerodajnice | ZADRŽATI |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktični poslužitelji | JavaScript, TypeScript, Python | Moderni alati/resursi/upiti | u redu | Y, 2.4.0 / 2.3.0 | ZADRŽATI |
| `04-PracticalImplementation/pagination` | Straničenje | Python | Ograničeni popisi i pokazivači | u redu | Y, zajednički Pythonov skup 2.3.0 | ZADRŽATI |
| `05-AdvancedTopics/samples` i korijenske requirements | Zajednički napredni skup | Python | Izričite oznake, MRTR elicitation, napredak, izravni pružatelj, redni prijenos | u redu | Y, 2.3.0 | ZADRŽATI; podršku za druge jezike proširiti zasebno |
| `05-AdvancedTopics/mcp-root-contexts` | Izričiti kontekst | Zajednički Pythonov skup | Izričiti argumenti/resursi i ovlaštene oznake, a ne mogućnost Roots | u redu | Y, 2.3.0 | ZADRŽATI: već predstavlja korisnu zamjenu |
| `05-AdvancedTopics/mcp-sampling` | Izravno generiranje kod pružatelja | Zajednički Pythonov skup | Provider Responses API, a ne protokolarni Sampling | u redu | Y, 2.3.0 | ZADRŽATI: zamjena koju preporučuje registar |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERNI zaštićeni poslužitelj | u redu | Y, 2.2.0 / 2.1.0 | ZADRŽATI |
| `05-AdvancedTopics/web-search-mcp` | Pretraživanje weba | Zajednički Pythonov skup | Alati za pretraživanje i izravni pozivi pružatelju | u redu | Y, 2.3.0 | ZADRŽATI |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integracija agenata | Python/bilježnica | Lokalni MCP most i granica oblaka | u redu | Y, zajednička verzija 2.3.0; aktivna usluga nije provjerena | ZADRŽATI |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Ugošćeni agent | SDK-ovi pružatelja/agenata | Odobrenje vanjskog Toolboxa i pretraživanje alata | u redu | Nema izravnog MCP poslužiteljskog SDK-a; vanjski protokol nije provjeren | ZADRŽATI, izričito navesti upozorenja o verziji usluge |
| `06-CommunityContributions/samples/python` | Doprinos CSV-u | Python | Moderni alati i ograničeni CSV ulaz | u redu | Y, 2.3.0 | ZADRŽATI |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenariji ranog prihvaćanja | Python | Moderni alati i testovi izolirani od pružatelja | u redu | Y, 2.3.0 | ZADRŽATI |
| `08-BestPractices/samples/python` | Najbolje prakse | Python | Provjera alata, ograničeno ponašanje, moderni metapodaci | u redu | Y, 2.3.0 | ZADRŽATI |
| `08-BestPractices/reliability-sidecars/python` | Sporedni servis za pouzdanost | Python, bez ovisnosti o MCP-u | Ponovni pokušaji i idempotentnost na razini aplikacije | u redu | Nema wire SDK-a; može se koristiti uz moderne poslužitelje | ZADRŽATI |
| `09-CaseStudy/docs-mcp/solution/python` | Dohvaćanje dokumentacije | Python | Moderni alati za dokumentaciju i planovi učenja | u redu | Y, 2.3.0 | ZADRŽATI |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Dokumentacija za uređivač | Konfiguracija hosta | Vanjski poslužitelj u VS Codeu | u redu | Vanjski host/ponašanje poslužitelja nije provjereno | ZADRŽATI |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` i korijenski pyproject | Radionice tijekova rada | Python | Preglednik/vrijeme/GitHub alati, otkrivanje, izričita odobrenja | u redu | Y, 2.3.0 | ZADRŽATI |
| `11-MCPServerHandsOnLabs/solution` i requirements-test | Baza podataka/Radionice RAG-a | Python | Moderni alati, MRTR, zastarjeli poziv za bilježenje protokola | zastarjelo | Y, 2.3.0 | MIGRIRATI ispis zapisnika na stderr i ažurirati ovisne provjere/dokumentaciju. **Dovršeno u sloju 1:** `sales_summary` zapisnici na stderr putem `logging`; žičani test, pet README datoteka radionica i `VALIDATION.md` ažurirane (pogledajte ishode) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` nastavni tekst na engleskom | Nastavni plan | Dokumentacija i ugrađeni isječci | Trenutačna objašnjenja i povijesne/reference na zastarjele značajke | u redu | Na isječke primijeniti tablicu SDK-a koji ih koristi | MIGRIRATI preostale preporuke/samo navigaciju; sačuvati točna upozorenja |
| `01-CoreConcepts/mcp-2026-07-28.md` | Što se promijenilo | Povijesna usporedba | Namjerni primjeri prije/i poslije na žici | u redu | Nije izvršiv zastarjeli uzorak | ZADRŽATI; nikad ne brisati |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Povijesni dokazi | Dokumentacija | Ranije revizije i zabilježena ograničenja | u redu | Nisu izvršivi uzorci | ZADRŽATI povijest; dodati trenutačne ishode |
| `translations/**`, `translated_images/**` | Generirani nastavni sadržaj | Generirane kopije | Starije reference na protokol, uključujući već uklonjene lekcije na engleskom | zastarjele/uklonjene reference | Ne zaključivati o podršci SDK-a na temelju prevedenog teksta | OSTAVITI neizmijenjeno; ponovno generirati iz zahvaćenih izvora na engleskom |

U ovom početnom inventaru nema potvrđenih uzoraka LEGACY s nepodržanim SDK-ovima.
Nemojte dodavati lažnu oznaku LEGACY SDK-u koji podržava moderne značajke zato što izvršavanje ne uspijeva
na ovom računalu. Nedostatak podrške za značajku pripada tablici nedostataka.

## Evidencija uklanjanja

Sloj 2 briše sljedeće datoteke iz osnove sloja 1. Dolje navedene putanje su
povijesni zapisi, a ne poveznice na datoteke koje više ne postoje. Zaštićena
lekcija o tome što se promijenilo i generirani prijevodi ostaju neizmijenjeni.

| Stvarno uklonjeno ili zadržano područje | Razlog | Što ga zamjenjuje |
| --- | --- | --- |
| IZBRISATI `03-GettingStarted/02-client/client_example_rust.rs` | Zastarjeli životni ciklus; duplicira izvršivi moderni Rustov klijent i nema neovisan manifest/za testni unos; upućuje na nepostojeći susjedni poslužitelj | [Moderno Rustovo rješenje](../03-GettingStarted/02-client/solution/rust/README.md); lekcija o klijentu zadržava tu poveznicu i dodaje napomenu o zamjeni |
| IZBRISATI `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR prijenos je moderan, ali Sampling je i dalje zastario; usporedba izravnog pružatelja duplicira postojeće učenje o generiranju | [Klijenti modela s izravnim pružateljem](../03-GettingStarted/03-llm-client/README.md), [izravno generiranje](../05-AdvancedTopics/mcp-sampling/README.md), i [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| IZBRISATI `03-GettingStarted/14-sampling/solution/README.md` i `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Zadatak za opis proizvoda ponavlja istu zastarjelu mogućnost i ovisi o izbrisanom pomoćnom alatu pružatelja | [Napomena o zamjeni lekcije](../03-GettingStarted/14-sampling/README.md); nema dupliciranog zadatka ni neispravne poveznice na budući uzorak |
| UKLONITI odjeljke s uputama i isječke iz `03-GettingStarted/14-sampling/README.md` | Stari tekst pogrešno je tvrdio da Sampling postaje aktualan zahvaljujući MRTR-u | Kratka zamjenska napomena na postojećoj putanji, s poveznicama na izravnog pružatelja/trenutačni elicitation i normativno zastarijevanje/poveznice na zapis promjena |
| IZBRISATI `03-GettingStarted/tests/python/test_sampling.py`; zamijeniti samo provjere zaštite neovisne o mogućnostima | Katalog specifičan za uzorak/provjere pružatelja više nemaju uzorak koji ih koristi; brisanjem nepovezane zaštite nastavka došlo bi do nazadovanja pokrivenosti | [Testni elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR regresije](../../../03-GettingStarted/tests/python/test_mrtr.py), i postojeći [testovi izravnog pružatelja](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` zadržava povezivanje s autentificiranim subjektom |
| Samostalni Roots/Nazivi mapa lekcija o Samplingu u modulu 05 | Nisu kandidati za uklanjanje: sadržaj već podučava izričiti kontekst/izravni API-ji | Zadržati trenutačne zamjene i pojasniti napomene o zastarijevanju |
| Alat aplikacije Apps nazvan `ping` | Nije uklonjeni core RPC; uobičajeni `tools/call` nazivi definiraju se na razini aplikacije | Zadržati funkcionalnost Apps; pojasniti ili preimenovati samo ako je potrebno radi izbjegavanja zabune |

Ukupno je uklonjeno 15 datoteka: Rustov popis, 13 datoteka koda i/dokumentacije lekcije 14 te testna datoteka za Sampling. Putanja lekcije ostaje kratka napomena.
Nema promjena verzija SDK-a; uklanjanje dvaju zastarjelih manifesta nije promjena verzije.
Popravci dolazne navigacije obuhvaćaju root

i korijenski pyproject `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, lekcije o klijentu i naprednom poslužitelju, Apps
navigaciju, dokumentaciju zajedničkih Pythonovih testova i trenutačni `changelog.md`
unos. Spominjanja putanje revizije povijesnog zapisa/ostaju kao povijest, a ne aktivne
poveznice ili upute. `.github/samples.json` više ne registrira nijedan od
izbrisanih uzoraka; provjere isječaka dokumentacije više ne očekuju Pythonove ograde koda
u zamjenskoj napomeni, a regresije odabira CI-ja odbacuju umirovljene korijenske putanje.

Cjelovitost nastavka, istek, vezanje zahtjeva/uz pozivatelja i identična ponovna reprodukcija
i dalje su pokriveni stvarnim SDK elicitationom. Testni fixture nije novi uzorak s nedostatkom, proizvodni sustav odobravanja ni zamjena za sloj 3.
nije novi primjer nedostatka, proizvodni sustav odobravanja ni zamjena za sloj 3.

## Karta nastavnog plana

Jezici označavaju izvršivi izvorni kod ili prikazane isječke, a ne prijevode.
Modul 03 obično podržava Python, TypeScript, C#, Java i Rust; njegov kalkulator u JavaScriptu
također je punopravan primjer. Modul 05 uglavnom se sastoji od Pythona te primjera za Java
OAuth i Python/C# ugošćene agente. Izostanci jezika u nastavku ne znače da SDK-ovi nisu podržani.

| Modul/lekcija | Pojmovi | Jezici ili oblik |
| --- | --- | --- |
| 00 Uvod; pojmovnik | Hostovi, klijenti, poslužitelji, terminologija | Pojmovno |
| 01 Temeljni pojmovi; što se promijenilo | Alati/resursi/upiti, metapodaci, otkrivanje, povijesna razlika | Python, JavaScript, C#, Javaovi isječci; dijagrami migracije |
| 02 Sigurnost; sigurnosne kontrole; najbolje prakse i stranice s brzim pregledom | Granice ovlasti, ubrizgavanje upita, povjerenje, opsezi | Pojmovi, TypeScript CIMD primjer |
| 02 Azure Content Safety i vodič za implementaciju | Granica sigurnosti pružatelja | Pojmovi povezani s praktičnim uzorcima |
| 03.01 Prvi poslužitelj | Alati i prijenosi | Python, TypeScript, C#, Java, Rust |
| 03.02 Klijent | Otkrivanje, popis alata/pozivanje | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM-klijent | Izravna integracija pružatelja kojom upravlja klijent | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Konfiguracija hosta | JSON i poveznice na izvršive poslužitelje |
| 03.05 Stdio | Prijenos lokalnim procesom, pravila za stderr | Python, TypeScript, C# |
| 03.06 HTTP streaming | HTTP bez stanja, napredak ograničen na zahtjev | Python, C#, Java, Rust |
| 03.07 Alatni paket | Eksperimenti s hostom/i modelom | Pythonov zadatak i upute za host |
| 03.08 Testiranje | Tvrdnje na žici i lažni pružatelji | Zajednički skupovi za Python, Node, C#, Java, Rust |
| 03.09 Implementacija | Implementacija bez stanja i ovlaštenje | Pojmovno |
| 03.10 Napredno | Alati niske razine i provjera valjanosti | Python, TypeScript |
| 03.11 Jednostavna autentikacija | Bearer/JWT pristupni tokeni, opsezi | Python, TypeScript |
| 03.12 Hostovi | Konfiguracija specifična za host | JSON i upute |
| 03.13 Inspector | Otkrivanje alata, izvršavanje, otklanjanje pogrešaka | Naredbe Inspectora |
| 03.14 Napomena o zamjeni za Sampling | Izravni pružatelj i poveznice na elicitation; zastarjeli vodič uklonjen u sloju 2 | Samo referenca; nema izvršivog primjera za Sampling |
| 03.15 Apps | UI resurs, alati, izolirano okruženje hosta | Samo TypeScript |
| 03.16 Foundry Toolbox | Alati vanjskog Toolboxa | Python; potreban je oblak |
| 03.17 Jezgra bez stanja | Otkrivanje, metapodaci, izričite oznake, kružni redoslijed slušatelja, privatni savjeti za predmemoriju | Python, TypeScript, C# |
| 03.18 Višekružni unos | Elicitation, odluke korisnika, zaštićeno stanje, ID-jevi ponovnih pokušaja, ograničenja ponovne reprodukcije | Python, TypeScript, C# |
| 03 Kalkulatori | Implementacije alata, pogreške, moderne provjere na žici | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktična implementacija; straničenje | Alati/resursi/upiti, sigurnost sadržaja, implementacija, straničenje | Python, TypeScript, JavaScript, C#, Java; straničenje u Pythonu |
| 05.01 Integracija | Granice pružatelja | Zajednički Python |
| 05.02 Multimodalnost | Tipizirana slika/zvuk/tekstualni sadržaj | Zajednički Python |
| 05.03 OAuth | Moderni MCP zaštićen OAuthom | Java/Spring AI |
| 05.04 Izričiti kontekst | Dopustivi argumenti, URI-jevi resursa, oznake s istekom | Zajednički Python |
| 05.05 Usmjeravanje | Usmjeravanje aplikacije; upute za zaglavlja | Zajednički Python; nema izvršivog pristupnika zaglavlja |
| 05.06 Izravno generiranje | Izravni API pružatelja, proračuni, obrada pogrešaka | Zajednički Python |
| 05.07 Skaliranje | Replike i stanje aplikacije | Konceptualno; bez izvršivog primjera raspodjele po kružnom principu |
| 05.08 Sigurnost | Autorizacija po operaciji | Veze i smjernice za Python |
| 05.09 Pretraživanje weba | Alati koje omogućuje pružatelj | Python |
| 05.10 Strujanje u stvarnom vremenu | Ograničeni napredak/otkazivanje | Zajednički Python; bez izvršivog primjera pretplate |
| 05.11 Pretraživanje u stvarnom vremenu | Upiti svjesni konteksta | Zajednički Python |
| 05.12 Entra | Identitet i autorizacija | Smjernice; granica oblaka |
| 05.13 Integracija agenta Foundry | MCP most i izolacija pružatelja | Python/bilježnica |
| 05.14 Inženjering konteksta | Proračuni konteksta i dohvaćanje | Zajednički Python |
| 05.15 Prilagođeni transport | Red u procesu koji prenosi stvarne MCP poruke | Python |
| 05.16 Značajke protokola | Otkrivanje, elicitation MRTR, napredak, naznake predmemorije | Zajednički Python |
| 05.17 Adverzarni agenti | Zajednički alati, suprotstavljene uloge zaključivanja | Zajednički Python |
| 05.18 Hostani agent | Otkrivanje alatnog okvira, odobrenja, pretraživanje alata | Python, C#; potreban je oblak |
| 06 Zajednica | Dizajn doprinosa i ograničeni CSV alati | Python |
| 07 Rano usvajanje; Microsoftovi poslužitelji | Kompromisi scenarija i granice glavnog računala/usluge | Scenariji za Python i konceptualne smjernice |
| 08 Najbolji postupci; popratni alati za pouzdanost | Provjera valjanosti, ponovni pokušaji, idempotentnost, otkazivanje | Python |
| 09 Kazalo studija slučaja | Produkcijski obrasci i napomene | Konceptualno |
| 09 Azure DevOps/YouTube | Vanjska automatizacija i odobrenje pisanja | Konceptualno/vanjsko |
| 09 API Management | Pristupnik API-ja i alata | Vanjske/smjernice za oblak |
| 09 Docs MCP, scenariji 1–3 | Dohvaćanje, planovi učenja, integracija u uređivač | Python i konfiguracija glavnog računala |
| 09 Publora | Udaljeno objavljivanje i autorizacija | Smjernice za vanjsku uslugu |
| 09 Putnički agenti | Orkestracija agenata | Smjernice za vanjski primjer |
| 10 Vježba 1 | Modeli i glavna računala | Konfiguracija alatnog okvira |
| 10 Vježba 2 | Alati preglednika i klijent modela | Python |
| 10 Vježba 3 | Vremenski poslužitelj i Inspector | Python |
| 10 Vježba 4 | Autorizirani GitHub/Automatizacija VS Codea | Python |
| 11.00 Uvod | Integracija baze podataka | Zajedničko maloprodajno rješenje za Python |
| 11.01 Arhitektura | Repozitorij/granice pružatelja | Zajedničko maloprodajno rješenje za Python |
| 11.02 Sigurnost | Autorizacija trgovine i višestanarstvo | Zajedničko maloprodajno rješenje za Python |
| 11.03 Postavljanje | Ovisnosti i lokalne usluge | Python, SQL, spremnici |
| 11.04 Baza podataka | Shema, sigurnost redaka, vektori | SQL |
| 11.05 MCP poslužitelj | Suvremeni životni ciklus i MRTR | Python |
| 11.06 Alati | Ograničeni upiti za maloprodaju | Python |
| 11.07 Semantičko pretraživanje | Granica ugradnje i dohvaćanje | Python, PostgreSQL/pgvector |
| 11.08 Testiranje | Integracija protokola i baze podataka | Python |
| 11.09 VS Code | Konfiguracija lokalnog glavnog računala | JSON |
| 11.10 Implementacija | Zaštićena udaljena granica | Smjernice; lokalni primjer koristi stdio |
| 11.11 Nadzor | Dnevnici i metrike aplikacije | Python; bilježenje protokola treba migrirati |
| 11.12 Najbolji postupci | Autorizacija, obrada pogrešaka, operacije | Zajedničko rješenje za Python |
| 12 Alati; 12.01 Aplikacija Copilot | Postavljanje glavnog računala i odobrenje alata | Konfiguracija i smjernice |

## Analiza nedostataka

P1 obuhvaća osnovnu funkcionalnost poslužitelja/ispravnost klijenta i zamjenu uklonjenog edukativnog sadržaja.
P2 obuhvaća neobavezna proširenja, operativnu dubinu i dodatnu jezičnu ujednačenost.
P3 obuhvaća dopunsku pedagogiju. Predloženi putovi nisu poveznice dok ne postoje.
Pretraživanjem izvornog koda cijelog repozitorija nije pronađen izvršiv primjer `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, ni JSON sheme `2020-12` .
Implicitna podrška SDK-a nije isto što i lekcija koja koristi tu značajku.

| pojam | trenutačno obrađeno? (gdje) | nedostatak | predloženi primjer | ciljni modul | jezici | prioritet (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Bezdržavni zahtjevi i eksplicitni identifikatori | [03.17](../03-GettingStarted/17-stateless-core/README.md), dodani u sloju 3 | Riješeno za tri jezika; distribuirana trajna pohrana izvan je opsega | Zajednička pohrana aplikacije, eksplicitni identifikator košarice, dva slušatelja, bez afiniteta | 03 | Python, TypeScript, C# | P1 |
| Otkrivanje i odabir verzije | [03.17](../03-GettingStarted/17-stateless-core/README.md), dodano u sloju 3 | Riješeno za tri jezika; točne verzije Pythona provjerene u CI-ju | Stvarno otkrivanje putem STDIO-a, pogreške za nepodržane početne verzije, oporavak HTTP-a, samo suvremeni klijenti SDK-a | 03 | Python, TypeScript, C# | P1 |
| Elicitation MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), dodano u sloju 3 | Riješeno za tri jezika; točne verzije Pythona provjerene u CI-ju | Nenosjetljiv korisnički unos, prihvaćanje/odbijanje/otkazivanje, zaštićeno stanje, točan odjek i novi ID-jevi | 03 | Python, TypeScript, C# | P1 |
| Zamjena korijena | [03.17](../03-GettingStarted/17-stateless-core/README.md), dodano u sloju 3 | Riješeno za tri jezika | Dopušteni ključevi dokumenata kao obični argumenti; bez proizvoljnih putova ili mogućnosti Roots | 03 | Python, TypeScript, C# | P1 |
| Zamjena uzorkovanja | Izravni klijenti pružatelja u 03.03; generiranje u 05.06; [napomena o zamjeni](../03-GettingStarted/14-sampling/README.md) | Riješeno ponovnom uporabom i novim korisničkim unosom na više jezika/veze konteksta | Nema dvostrukog primjera sadržaja Sampling; MRTR ne ukida zastarjelost Samplinga | 03 i 05 | Postojeći klijenti za Python, TypeScript, C#, Java, Rust | P1 |
| Pretplate na promjene | Proza u lekcijama o/protokolu i strujanju | Nema izvršivog uključivog strujanja, potvrde, označavanja obavijesti ni čišćenja pri prekidu veze | `mcp-subscriptions` | 05 | Python, TypeScript, C# nakon provjere izvornog koda | P2 |
| Proširenje Tasks | Proza u lekcijama o osnovnim konceptima i migraciji | Nema izvršivog trajnog životnog ciklusa zadatka/dohvaćanja/ažuriranja/otkazivanja | `mcp-tasks` uz eksplicitno dogovaranje proširenja i terminalne pogreške | 05 | Python, TypeScript, C# nakon provjere izvornog koda; potvrđen nedostatak proširenja modernog klijenta za Java 2.2 | P2 |
| MCP Apps | Izvršivi poslužitelj TypeScript/host u 03.15 | Python/C# ujednačenost i matrica hostova | Proširiti postojeću lekciju, ne dodavati još jednu kopiju za TypeScript | 03.15 | Python, C# samo ako su API-ji SDK-a za proširenje provjereni | P2 |
| Opseg predmemorije i zaglavlja usmjeravanja | [03.17](../03-GettingStarted/17-stateless-core/README.md) provjere pristupnika i žice | Usklađenost zaglavlja/obuhvaćene su privatne naznake s TTL-om nula; izolacija pogodaka predmemorije i dalje je odgođena | Nema implementacije predmemorije ni tvrdnje o testiranoj ponovnoj uporabi predmemorije | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry i stderr | Zapisivači stderr-a i proza o nadzoru | Nema vježbe propagacije konteksta praćenja; maloprodajni primjer i dalje ispisuje zastarjele dnevnike protokola | `mcp-observability`, eksplicitan `_meta` kontekst i hvatanje stderr-a | 05 | Python, TypeScript, C# nakon provjere izvornog koda | P2 |
| Ojačavanje autorizacije | Primjer CIMD za TypeScript i testovi izdavatelja | Dodatna jezična ujednačenost; ne može se pretpostaviti da je vanjska usluga za autentifikaciju testirana | Proširiti postojeću lekciju o autentifikaciji, ne duplicirati je | 02 | Python, C# nakon provjere podrške SDK-a za autentifikaciju | P2 |
| Puna JSON Schema 2020-12 | Obične generirane sheme | Nema usmjerenog primjera `$defs`/`$ref`/sastavljanja i izlaza koji nije objekt | `mcp-json-schema` s lokalnim razrješavanjem referenci i ograničenjima provjere valjanosti | 05 | Python, TypeScript, C# nakon provjere izvornog koda | P2 |
| Prije/nakon migracije | Zaštićena lekcija 01 o promjenama | Nema izvršive usporedbe migracija | Dodati komentiranu razliku u postojeću lekciju nakon provjere primjera zamjene | 01 | Najprije Python; ne oživljavati zastarjele preporuke | P3 |

## Plan provjere i dokazi

**Inventar dovršen:** potpuno skeniranje praćenih datoteka, manifesti SDK-a, engleska tematska karta,
usporedba sa službenom specifikacijom i provjere podrške u bilješkama o izdanjima.
**Dokazi o izvršavanju sloja 1:** zabilježeni u
[Ishodi sloja 1](#layer-1-outcomes-migration-pr). Uzorci koje sloj 1 nije
izmijenio nisu ponovno izvršeni, a prethodne tvrdnje o testiranju repozitorija nisu novi
dokazi.

Početnim pregledom okruženja utvrđeno je da je dostupan samo pokretač Pythona iz Windows Storea, a da na PATH-u nema naredbi
Node/npm/Java/Maven/ni Rust, dok je pokretač .NET-a prijavio da nije instaliran nijedan
SDK. Pokušaj inventara za Python nije pokrenuo proces Pythona
te je prekinut; dovršeni inventar koristio je PowerShell/umjesto .NET-a.
Pokušajte izolirano instalirati alate nakon konkretnih pogrešaka zbog nedostajućih alata, bez
izmjene zajedničkih postavki računala. Nedostupan runtime nemojte pripisivati
sandboxu ni pogrešno označiti uzorak kao LEGACY.

Za svaki izmijenjeni/ili novi uzorak zabilježite: točan SDK/runtime, naredbu za izgradnju/i testiranje,
izlazni kod, pogreške verzije/protokola, metapodatke zahtjeva, `resultType`, naznake predmemorije,
izložene značajke i ishod Inspector 2.17.0. Ne prihvaćajte upozorenja o zastarjelosti.
Za neobrađeni HTTP provjerite obavezna zaglavlja i odsutnost stanja sesije protokola.
Granice pružatelja lažirajte samo u testovima; provjere pružatelja uživo prikažite zasebno.
Očistite svaki proces pokrenut radi provjere.

Pokrenite provjeru lokalnih odredišta poveznica i fragmenata za engleski i prijevode,
odvajajući postojeće pogreške u prijevodima od regresija. Datoteke prijevoda
ne mogu se popravljati ručno. Dostupnost vanjskih poveznica zasebna je mrežna
provjera; grep koji provjerava samo sintaksu Markdowna ne provjerava poveznice.
Nemojte tvrditi da nema neispravnih poveznica dok neka kategorija nije provjerena ili još uvijek ne prolazi provjeru.

## Ishodi sloja 1 (PR za migraciju)

Datum: 2026-12-04. Grana `leestott-migrate-samples-mcp-2026-07-28`.

### Izmjene

| Putanja | Izmjena | Razlog |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` dnevnike `sales_summary row_count=<n>` putem Pythona `logging` (stderr-a) umjesto `ctx.session.send_log_message` | Mogućnost bilježenja protokola zastarjela je od 2026-07-28; pomoćna funkcija SDK-a izazvala je `MCPDeprecationWarning` (4 upozorenja u početnom izvođenju) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Pozivi `logging.basicConfig(level=logging.INFO)` u ulaznoj točki testnog poslužitelja | Učiniti redak stderr-a vidljivim u testu žice |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fiksni primjer hvata stderr; `test_wire_mrtr_and_stderr_logging` provjerava da nema `notifications/message` čak i uz `io.modelcontextprotocol/logLevel: info`, provjerava redak stderr-a i potvrđuje da ponovni pokušaj ne šalje obavijest o zapisniku | Zamjenjuje provjeru da stiže obavijest o zapisniku protokola |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Tekst lekcije sada navodi da se zapisnici operatera šalju na stderr i da se ne emitiraju obavijesti o zapisnicima protokola; `08-Testing` prikazuje naredbu `-W error` pytest | Uskladiti lekcije na engleskom s kodom |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Ažurirani redci i pododjeljak „ponovna provjera 2026-12-04” | Zabilježiti odstupanje i dokaze |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` navodi 2026-07-28 (bio je 2025-11-25) | Zastarjela oznaka; kod je već koristio `serveStdio` s `legacy: "reject"` |
| `changelog.md` | Novi unos „4. prosinca 2026.” | Konvencija repozitorija za značajne izmjene |

### Nadogradnje verzija SDK-a

Nijedna. Svi manifesti već odgovaraju ciljanim verzijama iz AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 s adapterom Node 2.1.2, C# 2.4.0 na net10.0, Java SDK
2.2.0 sa Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Minimalne podržane verzije u gornjoj tablici SDK-a navedene su zasebno i nijedna verzija nije vraćena na stariju.
u gornjoj tablici SDK-a navedene su zasebno i nijedna verzija nije vraćena na stariju.

### Provjerene ulazne točke (statički pregled; izmjene nisu potrebne)

| Područje | Dokaz | Rezultat |
| --- | --- | --- |
| TypeScript/JavaScript klijenti | `versionNegotiation` prikvačeni na 2026-07-28 | Suvremeno; bez izmjena |
| TypeScript/JavaScript stdio poslužitelji | `serveStdio(..., { legacy: "reject" })` | Suvremeno; bez izmjena |
| TypeScript/JavaScript HTTP poslužitelji | `createMcpHandler` transport po zahtjevu | Suvremeno; bez izmjena |
| C# | Svaki klijent postavlja `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP poslužitelji koriste `WithHttpTransport(o => o.Stateless = true)` | Suvremeno; bez izmjena |
| Java | Svaki uvoz je `io.modelcontextprotocol.modern.*`; Spring AI poslužitelji odabiru `MODERN` | Suvremeno; bez izmjena |
| Rust stdio poslužitelji (`01-first-server/solution/rust`, `samples/rust`) | Pozivaju `.serve(stdio())` ali nadjačavaju `supported_protocol_versions()` na `[V_2026_07_28]` samo. U rmcp 3.12.1 `serve_server_with_ct_inner` odgovara `server/discover`, prihvaća prvi zahtjev s potpunim ugrađenim `_meta`, a odbacuje `initialize` jer `negotiate_protocol_version` ne pronalazi nijednu verziju s rukovanjem uspostavom veze. Napomena inventara o `serve()` odnosi se na stranu klijenta. | Suvremeno prema pregledu izvornog koda; **NIJE PROVJERENO izvođenjem** (nije instaliran Rust alatni lanac; nijedna Rust datoteka nije izmijenjena) |
| Python `docs_client.py` | Zadano je `PROTOCOL_VERSION` sa stvarnim `send_discover`; `--legacy-server` uključuje se samo uz izričito navedenu vanjsku krajnju točku, ispisuje obavijest na stderr i odbija se za uključenu demonstraciju | Namjerna mogućnost kompatibilnosti; bez promjena |
| Python `ClientSession(*streams)` u `05-AdvancedTopics/samples/queue_transport.py` | Pokrenuto s `python -W error`: otkrivanje navodi 2026-07-28, `tools/list` i `tools/call` uspješno završava, izlazni kod 0 | Moderno; bez promjena |
| Osirotjeli `client_example_rust.rs`, mape za uzorkovanje lekcije 14 | Nije dirano | Pripadaju sloju uklanjanja |

### Dokazi provjere

Okruženja izvođenja na hostu postavljena su u izoliranoj mapi sesije; nije promijenjeno nijedno zajedničko
okruženje. Python 3.13.17 (službeni paket NuGet), Node 26.14.0
(SHA-256 provjeren prema službenom `SHASUMS256.txt`) i npm 11.21.3.

| Provjera | Naredba (iz navedene mape) | Rezultat |
| --- | --- | --- |
| Osnovni rezultat Labs prije ispravka | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` u `11-MCPServerHandsOnLabs/solution` | 39 prolazaka, 1 preskočen, 4 `MCPDeprecationWarning` od `server.py:99` |
| Filtar hvata stari kod | Ista naredba s vraćenim `server.py` u izvorno stanje | 4 neuspjeha |
| Labs nakon ispravka | Ista naredba | 39 prolazaka, 1 preskočen, bez upozorenja (završno pokretanje 2026-12-04 16:42 UTC) |
| Instalacija i kompilacija Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Nema neispravnih zahtjeva; izlazni kod 0 |
| Međuprocesna izgradnja TypeScripta | `npm ci` zatim `npm run build` u `03-GettingStarted/05-stdio-server/solution/typescript` | Izlazni kod 0 |
| Međuprocesni protokol TypeScripta | Neobrađeni JSON-RPC preko međuprocesne komunikacije | `server/discover` vraća `resultType: "complete"` s `supportedVersions: ["2026-07-28"]`; `tools/list` i `tools/call` uspješno završavaju; `ping` i `initialize` vraća -32601; stdout sadrži samo JSON-RPC |
| Inspektor za TypeScript preko međuprocesne komunikacije | CLI Inspektora 2.17.0, `--protocol-era modern`, `tools/list` i `tools/call` | Uspješno |
| Primjer prijenosa reda čekanja | `python -W error queue_transport.py` u `05-AdvancedTopics/samples` | Izlazni kod 0 |
| Lint Markdowna | `markdownlint-cli2` za 7 promijenjenih Markdown datoteka, u usporedbi s osnovnom verzijom | 351 nalaz prije i nakon; nema novih nalaza (sve već postojeće, uglavnom MD013/MD022/MD032 u starim `changelog.md` stavkama) |
| Lokalne poveznice i fragmenti | Skripta za 7 promijenjenih Markdown datoteka | Provjereno 80 lokalnih poveznica, 0 nedostajućih, 0 neispravnih fragmenata |

### NEPROVJERENE stavke i prepreke

- **Testovi baze podataka Labs.** Jedan je test preskočen jer `TEST_DATABASE_URL` nije postavljen. PostgreSQL uživo/pgvector nije bio dostupan.
- **Lokalna `httpx2` zaključana verzija.** `requirements-test.txt` zaključava verziju 2.17.0; jedini dostupan indeks (zastarjeli Microsoftov proxy za pakete) doseže samo verziju 2.16.2 i `files.pythonhosted.org` ne uspijeva uspostaviti TLS rukovanje s ovog hosta. Lokalni paket testova Labs pokrenut je s verzijom 2.16.2. Nisu korištene zastavice za zaobilaženje TLS-a ni globalne instalacije. **Koordinator je prijavio ažuriranje uzvodnog CI-ja:** [posao Labs na Linuxu u sloju 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) instalirao je točno određenu verziju `mcp==2.3.0` i `httpx2==2.17.0`; `python -m pytest -q` vratio je `39 passed, 1 skipped in 3.00s` u `2026-12-04T16:51:34.6614726Z`. Time se rješava izvršavanje Labs u CI-ju bez mreže uz točnu zaključanu verziju, ali ne i ograničenje lokalnog zrcalnog poslužitelja.
- **Inspektor za poslužitelj Labs.** Nije ponovno pokrenut za ovu promjenu; ranije zabilježeno pokretanje nalazi se u `VALIDATION.md`. Test međuprocesnog protokola provjerava isto ponašanje.
- **Web-način rada Inspektora.** Inspektor 2.17.0 zadano koristi stariju eru protokola, pa se ad hoc CLI pokretanja prema poslužiteljima koji podržavaju samo moderne protokole odbijaju ako se ne proslijedi `--protocol-era modern` . Postojeće `npm run inspector` skripte i datoteke README nisu mijenjane; korisnici odabiru modernu eru u korisničkom sučelju. Zabilježeno samo kao opažanje.
- **Zaključavanje verzije međuprocesnog protokola TypeScripta.** `serveStdio` zaključava vezu na verziju iz prvog zahtjeva. Nevaljani `protocolVersion` kao prvi zahtjev vraća -32022, ali se druga verzija nakon valjanog prvog zahtjeva ne odbija. To je u skladu s bilješkom o migraciji za TypeScript SDK 2.4.0 i nije nedostatak primjera.
- **Nije izvršeno u sloju 1:** Java, C# i primjeri za Rust (nisu bili instalirani JDK/Maven, .NET SDK ni alatni lanac za Rust, a nijedan od tih izvora nije mijenjan), kao ni paketi testova primjera koje sloj 1 nije obuhvatio. Nemojte ovo tumačiti kao nedostatke podrške ni kao status LEGACY.
- **Osnovno stanje poveznica u repozitoriju (prema izvješću koordinatora).** Pregledano je 8 375 praćenih Markdown datoteka i 36 470 kandidata za lokalne ciljeve, uz filtriranje 56 lažno pozitivnih rezultata iz ugrađenog koda. Nedostajuće lokalne ciljeve: engleski 0, generirani prijevodi 2 413 (primjerice `translations/ar/01-CoreConcepts/README.md:71` na `./mcp-2026-07-28-release-candidate.md`, a `translations/ar/02-Security/README.md:492` na `./mcp-security-best-practices-2025.md`). Oni su postojali prije ovog rada i ne mogu se uređivati ručno. Vanjske HTTP poveznice (54 630 pojavljivanja) i 973 poveznice s fragmentima nisu provjerene, pa se ne tvrdi da u cijelom repozitoriju nema neispravnih poveznica.

### Klasificirane iznimke grep pretraživanja

Namjerno se ne prikazuje grep pretraživanje s doslovno nula podudaranja. Preostala podudaranja izvan
zaštićene lekcije o migraciji su:

- Negativne tvrdnje da `Mcp-Session-Id` ne postoji: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, kao i testovi za Javu i Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, čime se tvrdi da `ping` i `logging/setLevel` se odbijaju.
- Povijesni ili objašnjavajući `2025-11-25` tekst u `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` i `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lekcija 14 `sampling_callback` i `03-GettingStarted/tests/python/test_sampling.py` bili su prisutni u sloju 1; oboje se uklanja u sloju 2.
- Sav `translations/` sadržaj, koji se ponovno generira umjesto da se uređuje.

### Engleske datoteke kojima je potrebno ponovno generirati prijevod

Prevodi se samo Markdown. `translations/` nije mijenjan.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Promjene koje nisu u Markdownu (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) i ovo izvješće o radu ne treba ponovno generirati.

## Ishodi sloja 2 (PR za uklanjanje)

Datum: 2026-12-04. Grana `leestott-mcp-invalid-sample-removals`.
Osnova: `leestott-migrate-samples-mcp-2026-07-28` na
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

U [evidenciji uklanjanja](#removal-ledger) bilježi se svako stvarno brisanje i njegova
zamjena. Nema nadogradnje SDK-a, novog oglednog primjera za nastavni plan ni ručnog uređivanja prijevoda.

### Dokazi provjere uklanjanja

Lokalno okruženje izvođenja: izolirani CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, i httpx2 **2.16.2**.
Verzija pružatelja usluge služi kao dijagnostička zamjena, a ne kao verzija
OpenAI 3.61.0 zaključana u repozitoriju; pogledajte ograničenje u nastavku. Nijedan manifest nije vraćen na stariju verziju.
Node 26.14.0 izravno pokreće predmemorirani pokretač Inspektora 2.17.0, uz
`MCP_CATALOG_PATH` ograničeno na artefakte sesije umjesto na korisnikovu početnu mapu.
Sve naredbe u nastavku pokreću se iz korijena repozitorija, osim ako nije navedeno drukčije.

| Provjera | Naredba ili dokaz | Rezultat |
| --- | --- | --- |
| Ciljani nastavak/regresijskih testova za autentifikaciju | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 prolazaka za 4,20 s; bez upozorenja |
| Preostali paket testova Pythona za modul 03 | Iste zastavice upozorenja s `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 prolazaka za 39,72 s; stvarni SDK preko međuprocesnog protokola/HTTP, izravno sučelje pružatelja usluge simulirano, bez upozorenja |
| Prikupljanje testova, ovisnosti, sintaksa | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | Prikupljeno 47 testova; nema neispravnih zahtjeva; izlazni kod 0 |
| Odabir paketa testova i registar | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 prolazak; odabrano 30 izvršivih korijenskih direktorija paketa testova; nema korijenskog direktorija povučenog primjera |
| Postojeća zamjena MRTR-a za trenutačnu verziju | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Izlazni kod 0; `Protocol: 2026-07-28 complete`, sedam alata, resurs/rezultati upita, `beginner brief about weather`, tri opažanja |
| Inspektor, testni pribor za ispitivanje | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; ponoviti s `--method tools/call --tool-name list_records` | Navodi `record` i `list_records`; vraća prazan popis, `isError: false`; izlazni kod 0 |
| Inspektor, preostali poslužitelj MRTR-a | Ista `tools/list` naredba s `05-AdvancedTopics/samples/advanced_server.py` | Sedam trenutačnih alata; izlazni kod 0. Interaktivno traženje podataka ispitano je testovima klijenta SDK-a/a ne ovim pozivom CLI-ja |
| Sve lokalne engleske poveznice i sidra | Samo za čitanje `md_link_audit.py --english` iz sesije sloja 1, s JSON izvješćem u ovoj sesiji | 177 engleskih Markdown datoteka, 1 696 lokalnih poveznica, 0 nedostajućih ciljeva, 0 neispravnih fragmenata; 1 061 vanjska poveznica nije dohvaćena |
| Lokalni ciljevi cijelog repozitorija | Ugrađeno u koordinatorovo/referentno PowerShell izvješće, nakon pripreme brisanja | 8 372 Markdown datoteke, 36 370 kandidata za lokalna odredišta, engleski: 0 nedostajućih; generirani prijevodi: 2 468 nedostajućih |
| Zaštićene datoteke i brisanja | `git diff --cached --exit-code` prijevoda, prevedenih slika, lekcije o novostima i obje zamjenske lekcije modula 05; provjere postojanja datoteka za sve obrisane putanje | Zaštićeni sadržaj nepromijenjen; obrisani ciljevi više ne postoje |

Zadržana pokrivenost: privremeni `input_required` i dovršeni rezultati, otkrivanje,
naznake predmemorije, pogreške za nepodržane verzije, nedostajuća mogućnost traženja podataka,
izmijenjeno/stanje kojem je isteklo vrijeme valjanosti, promijenjeni argumenti, ponovna uporaba s pogrešnim alatom, vezivanje autentificiranog
subjekta, prihvaćeni/odbijeni/otkazani unos i identično ponovno slanje.
Neobrađeni ponovljeni pokušaji autorizacije sada koriste nove ID-jeve JSON-RPC-a. Postojeće negativne
tvrdnje protokola za uklonjena zaglavlja/i metode ostaju nepromijenjene.

### Preostala ograničenja za uklanjanja

- **Lint Markdowna nije čist.** Zadana naredba `markdownlint-cli2` za deset
  promijenjenih Markdown datoteka prijavljuje 757 nalaza u usporedbi sa 747 u osnovnoj verziji sloja 1
  Samo MD013 (duljina retka od 80 stupaca) pojavljuje se u dodanim retcima, uglavnom u
  obveznim tablicama/dokaza inventara; nema novih kršenja pravila koja se ne odnose na duljinu retka.
  Repozitorij traži razumnu duljinu, a ne strogo ograničenje. Postojeće
  oblikovanje nije prepravljano u sklopu ovog sloja uklanjanja.
- **Točan skup lokalnih ovisnosti: NEPROVJERENO.** Konfigurirani proxy za pakete
  sadrži OpenAI samo do verzije 3.60.0, pa instalacija nepromijenjenog
  `openai==3.61.0` zahtjeva ne uspijeva. Izravni PyPI ne uspijeva uspostaviti TLS rukovanje s
  `files.pythonhosted.org`. U testiranju s 47 testova korišten je dijagnostički OpenAI 3.60.0;
  time se ne potvrđuje točna verzija pružatelja usluge. Nije korišteno nesigurno zaobilaženje TLS-a,
  promjena postavki zajedničkog računala ni promjena zaključane verzije u repozitoriju.
- **Potrebno je ponovno generirati prijevode.** 2 468 nedostajućih lokalnih
  ciljeva obuhvaća osnovnih 2 413 ciljeva i **55 novih zastarjelih poveznica**:
  `translations/<language>/03-GettingStarted/02-client/README.md` i dalje vodi
  na `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Izvorni klijentski kod na engleskom sada upućuje na rješenje koje se može pokrenuti. Ponovno generirajte
  svih 55 odgovarajućih prijevoda umjesto ručnog uređivanja ili zadržavanja lažnog zamjenskog koda.
- **Opseg provjere poveznica.** Izraz audit cijelog repozitorija ne dohvaća svojih 54 491
  vanjskih poveznica niti provjerava svojih 981 poveznica s fragmentima.
  Zasebna provjera engleskog sadržaja potvrđuje lokalne Markdown fragmente, a ne sva
  sidra u prijevodima ni cijelu prikazanu web-stranicu. Broj kandidata razlikuje se od
  početne provjere jer se lažno pozitivni rezultati u ugrađenom kodu filtriraju ranije.
  Ovdje se radi o nula neispravnih lokalnih referenci na engleskom, a ne o nula neispravnih referenci u cijelom repozitoriju.
- **Nepromijenjena okruženja izvođenja primjera.** Rust, Java i C# nisu lokalno izvršeni;
  odgovarajući SDK nije instaliran, a njihov izvorni kod nije mijenjan.
  Pozivi pružatelju usluge uživo i autorizacija u oblaku ostaju **NEPROVJERENI** bez
  vjerodajnica. Novi pribor za ispitivanje namijenjen je samo testovima, a ne za objavljivanje kao nova lekcija.
- **Doslovno nulti broj grep podudaranja nije namjerno naveden.** Uklonjene riječi značajki
  i dalje se pojavljuju u negativnim testovima, povijesnim zapisima, objašnjenjima zastarjelosti,
  zaštićenoj lekciji what's-changed, nepromjenjivim prijevodima i nazivu alata
  Apps. Aktivne implementacije uzorkovanja u lekciji 14 izbrisane su; nazivi
  nisu prikriveni kako bi se umjetno postigao nulti broj podudaranja.

### Engleski izvori za regeneraciju 2. sloja

Regenerirajte ove izmijenjene engleske izvore na generiranim jezicima navedenima
u nastavku; nemojte ručno uređivati prevedene datoteke:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Uskladite zastarjele generirane ekvivalente ovih izbrisanih izvora ili ih uklonite
putem tijeka rada za prijevod:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Ovo izvješće o radu i konfiguracijske datoteke/fixturea/koje nisu Markdown te testne datoteke ne
trebaju regeneraciju prijevoda. Postojeće generirane poveznice mogu ostati zastarjele
dok se taj tijek rada ne pokrene; u ovom PR-u ne prikazuju se kao popravljene.

### Zahtjev za čišćenje prijevoda: blokiran

U naknadnom zahtjevu zatraženo je brisanje zastarjelih prijevoda. Provjera praćenih putanja
pronašla je **165 doista napuštenih prevedenih datoteka**: tri izbrisane engleske putanje
README imaju ekvivalente na svih 55 generiranih jezika.
55 prevedenih korijenskih README datoteka lekcije 14 i dalje imaju engleski izvor (koji je sada
zamjenska napomena), kao i 55 klijentskih lekcija koje sadrže zastarjele poveznice na Rust
. Tih 110 datoteka treba regenerirati, a ne izbrisati cijele.

Dokumentirani tijek rada Co-op Translator nije dostupan na ovoj grani:
`.github/workflows/` sadrži samo `samples-ci.yml`. Aktivni popis tijekova rada u repozitoriju
također nema tijek rada za čišćenje prijevoda. Stoga/nije bilo moguće pokrenuti automatizirano čišćenje.
Nisu ručno uređivane generirane datoteke niti je korištena zaobilazna skripta za brisanje.
Održavatelji repozitorija trebaju vratiti odobreni postupak prevođenja kako bi uskladili
165 napuštenih datoteka i regenerirali zahvaćene izvore; ovaj PR ne tvrdi da se to dogodilo.
ne tvrdi da se to dogodilo.

## Ishodi 3. sloja (PR značajke)

Datum: 2026-12-04. Novi uzorci koriste postojeće ciljne verzije repozitorija
umjesto da se vraćaju na najniže podržane verzije. Generirani prijevodi nisu uređivani.

### Uzorak bezstanjne jezgre

Dodani su [03.17](../03-GettingStarted/17-stateless-core/README.md) poslužitelji i klijenti SDK-a u Pythonu,
TypeScriptu i C.# Dva neovisna HTTP slušača
dijele ograničenu pohranu unutar procesa; treći slušač prosljeđuje zahtjeve kružno.
Time se dokazuje rad s identifikatorima kroz više slušača, a ne trajna pohrana u zasebnim procesima.
Svi slušači rade samo na loopback sučelju. Javno navedeni vjerodajnički podaci za poduku nisu stvarni
podaci za autentifikaciju, a `clientInfo` nikad ne navodi vlasnika.

| Implementacija | Nove fiksne verzije | Dokazi o izgradnji/i izvođenju | Inspector 2.17.0, moderni STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Pet testova prošlo je na Pythonu 3.13.17 s `-W error`; lokalni httpx2 bio je 2.16.2, pa je HTTP provjera s točno fiksiranom verzijom **NEPROVJERENA** | `tools/list` i `tools/call create_basket` prošla u istom dijagnostičkom okruženju |
| TypeScript | modularni klijent/poslužitelj/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; pet testova prošlo je na Nodeu 26.14.0 | `tools/list` i `tools/call create_basket` prošlo |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | Izgradnja SDK-a 10.0.404: nula upozorenja/pogrešaka; prošlo je pet testova | `tools/list` i `tools/call create_basket` prošlo |

Naredbe su navedene u README datoteci svakog jezika. Zajednički testni upravljački program koji koristi samo standardnu biblioteku
izvršava stvarne implementacije SDK-a i bilježi stvarni HTTP promet klijenata SDK-a.
Provjerava otkrivanje, metapodatke u svakom zahtjevu, podudarajuća zaglavlja
usmjeravanja, `complete`, privatne/savjete popisa alata s TTL-om nula, stabilan redoslijed alata,
nepodržanu verziju (`-32022`), nedostajuće metapodatke (`-32602`), nepodudaranje imenovanog zaglavlja
, nastavak preko replika, odbijanje pogrešnog vlasnika, nedopuštene (`-32020`)ključeve dokumenta, idempotentne dodatke i odbijanje zahtjeva izvan lokalne HTTP granice.
ključeve dokumenta, idempotentne dodatke i odbijanje zahtjeva izvan lokalne HTTP granice.
Novi STDIO procesi zasebno provjeravaju odbijanje verzije za otvaranje.

Pregledom je otkrivena pogreška u TypeScript pristupniku koju je prikrivala
normalizacija zaglavlja u testnom snimaču. Izravni segmentirani zahtjevi reproducirali su HTTP 500 prije
ispravka. Pristupnik sada uklanja ulazno `Transfer-Encoding` zaglavlje
zajedno s `Content-Length` prije prosljeđivanja međuspremnički pohranjenog tijela pomoću `fetch`.
Zajednički test rada kroz više replika šalje stvarne zahtjeve za stvaranje i nastavak u segmentima
izravno kroz sva tri pristupnika, bez snimača.

Vraćanje točno fiksirane verzije Pythona nije uspjelo preko konfiguriranog proxyja jer se zaustavlja
na httpx2 2.16.2. Siguran ponovni pokušaj prema PyPI-ju pronašao je 2.17.0, no TLS
rukovanje s files.pythonhosted.org nije uspjelo. Fiksirane verzije nisu snižene niti je isključena provjera TLS-a.
Naknadno je CI s točno fiksiranom verzijom prošao, kao što je zabilježeno u nastavku. C zapisnici gašenja Inspectora# uključuju otkazivanje njegove automatske pretplate; naredbe završavaju s izlaznim kodom nula.
To nije upozorenje o zastarjelosti niti lekcija o pretplatama koja je testirana.
To nije upozorenje o zastarjelosti niti lekcija o pretplatama koja je testirana.

### Uzorak s više kružnih putovanja

Dodani su [03.18](../03-GettingStarted/18-multi-round-trip/README.md) na istim trima
jezicima, uz iste fiksirane verzije SDK-a/i okruženja izvođenja. Alat samo za čitanje `preview_note` alat
traži odabir stila koji nije osjetljiv. Python/i TypeScript prikazuju izričite ponovne pokušaje;
C# koristi rukovatelj ulaza SDK-a. Svi klijenti čekaju odluku.

| Implementacija | Zaštita stanja i rukovanje mogućnostima | Dokazi o izgradnji/i izvođenju | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, nasumični ključ, vezanje uz pozivatelja/zahtjeva, TTL od deset minuta; izričita provjera pristupne mogućnosti obrasca | Pet testova prošlo je s `-W error`; lokalni httpx2 2.16.2 znači da je provjera točne verzije 2.17.0 **NEPROVJERENA** | Otkrivanje modernog STDIO-a i `tools/list` prošlo |
| TypeScript | potpisani kodek SDK-a, nasumični ključ, vezanje uz pozivatelja/i metodu, provjereni topic alata/i TTL; SDK provjerava svaku novu ulaznu poruku | Izgradnja je prošla; prošlo je pet testova | Otkrivanje modernog STDIO-a i `tools/list` prošlo |
| C# | privremena vremenski ograničena zaštita podataka, vezanje uz pozivatelja/i metodu/i topic/alata; izričita iznimka za pristupnu mogućnost | Izgradnja: nula upozorenja/pogrešaka; prošlo je pet testova | Otkrivanje modernog STDIO-a i `tools/list` prošlo |

Pokrivenost uključuje sirove `input_required` i `complete` rezultate, nedostajuću/pristupnu mogućnost obrasca samo putem URL-a, ponovne provjere pristupne mogućnosti pri ponovnom upitu, prihvaćanje
i/odbijanje,/otkazivanje, nevaljan
stil, nedostajući odgovor, izmijenjeno stanje, istek, drugi pozivatelj/topic i
sigurno ponovno izvođenje pregleda samo za čitanje. Testiraju se stvarni klijenti SDK-a preko
STDIO-a i HTTP-a, uključujući odbijanje/i otkazivanje/neprepoznatog unosa. Zabilježeni HTTP
promet dokazuje nove ID-jeve ponovnih pokušaja, točan odraz stanja, nepromijenjene argumente,
`inputResponses`, pristupne mogućnosti obrasca, metapodatke i zaglavlja usmjeravanja.
Pokretanja Inspectora dokazuju samo otkrivanje, **a ne** dovršetak interakcije.

Python i C# odbijaju pozive alata bez pristupne mogućnosti obrasca. TypeScript
provjerava novu ulaznu poruku; za potpuni rezultat nakon postojećeg odgovora nije
potrebna nova provjera pristupne mogućnosti unosa. Nijedan jezik ne tretira integritet stanja kao
provedbu jednokratne uporabe. Tokeni TypeScripta potpisani su, a ne šifrirani. Svi su ključevi
lokalni za proces; ne tvrdi se da su testirani identitet za produkciju, trajna pohrana nonceova, distribuirana
usluga ključeva ili vanjski pružatelj.

### Preostali nedostaci i granice provjere

- Implementacija P1 i paritet primarnih jezika su prisutni. Izvršavanje točno fiksiranih
  ovisnosti Pythona i dalje je lokalna prepreka okruženja, a ne nedostatak SDK-a;
  naknadno je prošao Linux CI s točno fiksiranim verzijama za oba nova uzorka Pythona.
  Linux CI 2. sloja zasebno je instalirao mcp 2.3.0 i prošao 47 zajedničkih testova
  ([pokreni 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  što nije dokaz za ove nove uzorke ni za httpx2 2.17.0.
- P2 pretplate, Tasks, širenje OpenTelemetryja, napredni testovi JSON Schema
  i izolacija pogodaka predmemorije te dodatni jezici za autentifikaciju aplikacija/odgođeni su.
  Postojeći primjeri TypeScripta za Apps/i CIMD ne dupliciraju se.
  Ograničenje modernog klijentskog proširenja Java 2.2 i dalje je zasebno
  utvrđeni nedostatak napomene o izdanju; nisu izvedene nove tvrdnje o nepodržanim SDK-ovima.
- Obje su obitelji registrirane u postojećem mehanizmu CI-ja za uzorke. Promjene zajedničkog
  upravljačkog programa odabiru svih šest uzoraka; testovi specifični za lekciju odabiru
  odgovarajuće tri jezične varijante. Skup testova odabira prolazi 53 testa.
- Svih osam novih README datoteka prolazi markdownlint-cli2 0.24.2 s isključenim MD013
  jer ovo spremište ne nameće strogo ograničenje duljine redaka. Dokumentacija ovisnosti
  `node_modules` je isključena.
- Lokalni ciljevi engleskih izvora i fragmenti naslova provjeravaju se odvojeno od
  vanjskih URL-ova i generiranih prijevoda. Revizija pripremljenih izvora provjerila je
  185 engleskih datoteka i 1.748 lokalnih poveznica: nijedan nedostajući cilj ni neispravan
  fragment; 1.087 vanjskih poveznica nije dohvaćeno. Dostupnost vanjskih HTTP poveznica i
  popravak generiranih prijevoda ovdje su **NEPROVJERENI** ; i dalje vrijedi blokada čišćenja 2. sloja.
  Ne tvrdi se da u cijelom repozitoriju nema nijedne neispravne poveznice.
- Ponovljena provjera uzoraka praćenih datoteka i dalje pronalazi povijesna objašnjenja,
  negativne testove, postojeći sadržaj za kompatibilnost i generirane prijevode.
  Novi poslužitelji ne implementiraju uklonjene operacije; tvrdnje o njihovu izostanku u
  zajedničkom upravljačkom programu namjerne su. Povijesni inventar nije izbrisan kako bi se
  umjetno postigao doslovan rezultat bez podudaranja.

### Sigurnosne naknadne radnje

Triage otvorenih problema nije pronašao nijedan uobičajeni otvoreni problem koji prijavljuje sigurnosni nedostatak.
Upozorenja Dependabota 1599/i 1601 identificiraju `python-dotenv==1.2.1` u Pythonovu
rješenju za model-klijenta i ograničenu autentifikaciju. Zaseban commit fiksira obje ovisnosti na 1.2.2,
prvo izdanje s ispravkom za
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Šest ciljanih testova za model-klijent/i autentifikaciju prošlo je uz upozorenja tretirana kao pogreške.
Ti uzorci učitavaju dotenv datoteke; nije pronađena uporaba API-ja za prepisivanje na koji se upozorenje odnosi,
pa se ne tvrdi da su uzorci podložni iskorištavanju.

Aktivne provjere GitHuba pokazuju da su 1599/i 1601 i dalje otvoreni dok ovaj ispravak ne dospije na zadanu
granu i ne obavi se ponovno skeniranje. Upozorenja 1602/i 1603 sada su ispravljena nakon što je uklanjanje lekcije 14
dospjelo u main; 1310 je već ispravljen. Nijedno upozorenje nije ručno zatvoreno.

Završno npm vraćanje ovisnosti otkrilo je i dva tranzitivna `cross-spawn` sigurnosna upozorenja u
obje nove TypeScript datoteke zaključavanja: kritično
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
i visoko [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Oba utječu na razriješenu verziju 7.0.6, a ispravljena su u 7.1.0. Klijenti uzoraka
pokreću fiksirane izvršne datoteke umjesto da prihvaćaju proizvoljne naredbe; nalaz o ovisnosti
ne znači da je dokazan način iskorištavanja uzorka.

Konfiguriranom npm zrcalu nedostaje 7.1.0, a TLS veza s izravnim npm registrom nije uspjela.
Prema postojećoj konvenciji lekcije 3.05, oba nova manifesta sada nadjačavaju verziju
`cross-spawn` upstream arhivom izdanja 7.1.0 na nepromjenjivom commitu
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Označeno izdanje provjereno je
putem GitHuba; oznaka nije GPG-verificirana. npm je generirao unose zaključavanja i
vrijednosti integriteta SHA-512, a `npm ci` provjerio je arhivu. `npm ls cross-spawn`
prikazuje samo 7.1.0 u svakom uzorku. Obje izgradnje i svih deset TypeScript testova
ponovno su prošli. Fiksirane verzije MCP SDK-a nisu promijenjene.

Naknadna provjera `npm audit --json` nije uspjela; vratila je HTTP 429 na konfiguriranom proxyju za
reviziju. Duplikat revizije drugog uzorka nije pokušan nakon dosezanja ograničenja
broja zahtjeva. Stoga je nova potpuna npm revizija **NEPROVJERENA**, ; ne tvrdi se da nema ranjivosti.
Dvije konkretne raspone obuhvaćene upozorenjima i ispravljena upstream verzija
neovisno su provjereni putem GitHuba.

### Dokazi CI-ja nakon otvaranja PR-a značajke

[Pokretanje 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
uspješno je dovršeno na reviziji `271314b463f09e460101b68ab10130c1373491f5`,
prije zasebne naknadne promjene za cross-spawn. Svih šest novih poslova za uzorke prošlo je.
Pythonov bezstanjni posao `145239511138` instalirao je `httpx2==2.17.0` i prošao
pet testova za 5.978 s; posao MRTR-a `145239511018` instalirao je istu točno fiksiranu verziju i
prošao pet testova za 9.536 s. Time je potvrđeno izvršavanje s točno fiksiranom verzijom za te
neizmijenjene izvore Pythona, bez prikrivanja ograničenja lokalnog zrcala.
Zajednički Pythonov posao `145239515462` instalirao je dotenv 1.2.2 i prošao 47 testova.
Naknadne promjene samo ovisnosti u TypeScriptu ponovno su izgrađene i testirane
lokalno; ovo ranije pokretanje CI-ja nije dokaz za njihove završne datoteke zaključavanja.

### Engleski izvori za regeneraciju 3. sloja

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

Radno izvješće i datoteke s kodom/konfiguracijom/testovima ne treba prevoditi.
Sloj uklanjanja već je spojen putem PR-a 1353; PR značajke cilja na main
bez ponovnog baziranja ili ponovnog uključivanja tih brisanja.

## Razdvajanje PR-ova i ponovno generiranje prijevoda

1. `chore(samples): migrate to MCP spec 2026-07-28`: ovaj inventar, preostale
   migracije, ovisni testovi/dokumentacija i stvarni dokazi validacije.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: odobreni opseg
   uklanjanja, napomene o zamjenama, poveznice i registracije testnih paketa; navedite razloge.
3. `feat(samples): add MCP 2026-07-28 samples`: najprije uzorci P1, jedan commit po
   novom uzorku, izvršiva jezična usklađenost, a zatim P2 samo ondje gdje je podržan i provjeren.

Svaki PR mora sadržavati relevantne tablice, stvarne promjene verzija (uključujući
„nijedna” ako se zaključane verzije već podudaraju), dokaze izvršavanja, neriješene nedostatke i
točne engleske datoteke za koje je potrebno ponovno generirati prijevode.
Kasniji PR-ovi ovise o prethodnom sloju; nemojte uvoditi novi sadržaj prije nego što se
pregleda sloj uklanjanja. Nemojte automatski spajati nijedan PR.

Stvarni popis izvornika na engleskom za 1. sloj nalazi se pod
[Ishodi 1. sloja](#english-files-needing-translation-regeneration); ishodi 2. sloja nalaze se pod
popisom u odjeljku [Ishodi 2. sloja](#english-sources-for-layer-2-regeneration).
3. sloj mora dodati vlastiti `git diff --name-only` popis. Odgovarajući generirani
jezici su: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Možda će biti potrebno ponovno generirati prijevode i za engleske migracije koje prethode ovom snimku stanja:
2.896 odgovarajućih prijevoda još uvijek sadrži terminologiju protokola. Taj broj predstavlja
oznaku u inventaru, a ne dokaz da su svi ti prijevodi netočni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->