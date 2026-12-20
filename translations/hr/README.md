# Protokol konteksta modela (MCP) za početnike

![MCP za početnike](../../translated_images/hr/mcp-beginners.2ce2b317996369ff.webp) 

[![suradnici na GitHubu](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![problemi na GitHubu](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![zahtjevi za povlačenje na GitHubu](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Dobrodošli doprinosi putem zahtjeva za povlačenje](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP Toplist](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![promatrači na GitHubu](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![račvanja na GitHubu](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![zvjezdice na GitHubu](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ovaj kurikulum otvorenog koda predstavlja osnove Protokola konteksta modela (MCP) kroz praktične primjere u više programskih jezika, u .NETu (C#), Javi, TypeScriptu, JavaScriptu, Rustu i Pythonu. Namijenjen je razvojnim inženjerima i usredotočen je na praktične tehnike za izgradnju modularnih, skalabilnih i sigurnih tijekova rada umjetne inteligencije, od vašeg prvog poslužitelja koji obrađuje zahtjeve do otkrivanja, autorizacije, testiranja, implementacije, usmjeravanja i skaliranja.

## Što ćete naučiti

- Objasniti MCP hostove, klijente, poslužitelje i njihove mogućnosti.
- Objasniti kako funkcionira MCP-ov model bez stanja, temeljen na zahtjevima: nema sesije koju treba postaviti, poslužitelji se opisuju pomoću `server/discover`, a svaki zahtjev sadrži vlastite metapodatke.
- Izraditi i testirati MCP poslužitelj te povezati klijent.
- Primijeniti sigurnosne prakse na MCP aplikacije.
- Koristiti MCP u praktičnim projektima i istražiti napredne obrasce.

## Brzi početak

Trebat će vam osnovno znanje programiranja, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)i [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), koji uključuje npm.

1. Klonirajte repozitorij i otvorite ga u VS Codeu:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Za preuzimanje bez prijevoda upotrijebite upute za sparse-checkout u [Podrška za više jezika](#multi-language-support).
2. Instalirajte i izgradite [primjer TypeScript prvog poslužitelja](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Pokrenite `npm run inspector` kako je opisano u primjeru. Upotrijebite zakrpano izdanje Inspectora 2.18.0, odaberite suvremeni protokol, povežite se i pozovite `add` s pomoću `1` i `2`; rezultat bi trebao biti `3`. [Vodič za Inspector](./03-GettingStarted/13-mcp-inspector/README.md) objašnjava alat i sigurnosno upozorenje za verziju 2.17.0.

   Ako paket Inspectora nije dostupan u vašem registru, slijedite [upute za izgradnju iz izvornog koda](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), a zatim pokrenite ovu naredbu iz direktorija primjera i zamijenite `<inspector-cli-path>` putanjom do izgrađenog CLI-ja:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Nastavite s lekcijom [o prvom poslužitelju](./03-GettingStarted/01-first-server/README.md) i [putem učenja](#your-learning-journey). Za korištenje drugog jezika odaberite [primjer kalkulatora](#basic-mcp-calculator-samples), primjerice [Python kalkulator](./03-GettingStarted/samples/python/README.md).

## Verzija MCP-a

Ovaj kurikulum temelji se na specifikaciji MCP-a [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP koristi verzije protokola temeljene na datumu; pojedinosti potražite u odjeljcima [Verzioniranje specifikacije](https://modelcontextprotocol.io/specification/versioning) i [Što se promijenilo u MCP-u](./01-CoreConcepts/mcp-2026-07-28.md) .

Verzija `2026-07-28` uklanja `initialize` rukovanje uspostavom veze i `Mcp-Session-Id` sesiju protokola. Ne otvarate sesiju prije pozivanja alata: svaki zahtjev sadrži verziju protokola i mogućnosti klijenta, a klijent može najprije pozvati `server/discover` kako bi saznao što poslužitelj podržava. Aplikacije i dalje mogu zadržati vlastito stanje; MCP jednostavno ne zahtijeva da ga protokol prenosi. Lekcije u kojima se namjerno zadržava starije ponašanje označene su kao naslijeđene.

## Trenutačno stanje

Od 4. prosinca 2026. lekcije i uzorci prve strane u modulima 00–12 temelje se na MCP-u `2026-07-28`. Vanjski poslužitelji, hostovi i pružatelji usluga spomenuti u lekcijama mogu podržavati druge revizije.

- **Automatizirane provjere:** Tijek rada za [provjeru uzoraka](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([s definicijom](../../.github/workflows/samples-ci.yml)) uspješno je prošao 60 zadataka na `main` uz predaju `7977ad14`; jedan uvjetni zadatak bio je preskočen. Obuhvaća Rust, Javu, JavaScript i TypeScript, .NET te Python. Neki su zadaci zajednički skupovi testova koji obuhvaćaju više uzoraka. Naknadne se promjene provjeravaju u vlastitim zahtjevima za povlačenje.
- **Što provjere ne potvrđuju:** Provode izgradnje i testove izvan mreže. Ne pokreću svaki isječak koda iz lekcija i ne testiraju aktivne pružatelje modela ili usluga u oblaku, tijekove prijave ni grafičke alate. Za korake koji zahtijevaju vlastite račune ili resurse provjerite preduvjete svake lekcije.
- **Pojedinosti i povijest:** U [dnevniku promjena](./changelog.md) navedene su promjene kurikuluma po datumu. U [izvješću o otklanjanju problema](./REMEDIATION_REPORT.md) zabilježeni su opseg provjere i preostale praznine, a [izvješće o reviziji](./AUDIT_REPORT.md) sadrži povijesno polazišno stanje od 2. prosinca.
- **Prijevodi:** Ručno se ažuriraju samo engleske datoteke. Prevedene se kopije generiraju i mogu zaostajati za nedavnim promjenama u engleskoj verziji.

## Vaš put učenja

Slijedite ove faze redom ili odaberite temu u tablici kurikuluma.

1. **Upoznajte se:** Započnite s [uvodom](./00-Introduction/README.md) i [temeljnim pojmovima](./01-CoreConcepts/README.md).
2. **Izradite:** Stvorite [prvi poslužitelj](./03-GettingStarted/01-first-server/README.md), [klijent](./03-GettingStarted/02-client/README.md)i [klijent za LLM](./03-GettingStarted/03-llm-client/README.md). Zatim istražite [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)i [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Po želji isprobajte [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) i druge [MCP hostove](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Zaštitite:** Proučite [sigurnost](./02-Security/README.md), [jednostavnu autentifikaciju](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)i [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Primijenite:** Istražite [testiranje](./03-GettingStarted/08-testing/README.md), [implementaciju](./03-GettingStarted/09-deployment/README.md), [praktičnu primjenu](./04-PracticalImplementation/README.md), [najbolje prakse](./08-BestPractices/README.md)i [studije slučaja](./09-CaseStudy/README.md).
5. **Idite dalje:** Odaberite među preostalim temama: [napredne teme](./05-AdvancedTopics/README.md), [doprinosi zajednice](./06-CommunityContributions/README.md), [lekcije o ranom usvajanju](./07-LessonsfromEarlyAdoption/README.md), [radionica](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [vježbe s bazama podataka](./11-MCPServerHandsOnLabs/README.md)i [alati](./12-tooling/README.md). Po želji istražite [napredno korištenje poslužitelja](./03-GettingStarted/10-advanced/README.md), [MRTR elicitation](./05-AdvancedTopics/mcp-protocol-features/README.md)i [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Cjelovit kurikulum

Trajanja su okvirne procjene za planiranje, a ne izmjerena vremena; ne uključuju postavljanje, preuzimanja ni dodjelu resursa u oblaku. Indeksi služe za navigaciju, a ne označuju dodatne vremenski ograničene lekcije. **Početna razina** podrazumijeva da nemate iskustva s MCP-om; **srednja razina** podrazumijeva da možete izraditi lokalni alat; **napredna razina** podrazumijeva da možete osigurati i testirati alat. Svaka povezana lekcija navodi vlastite preduvjete.

| Modul | Tema | Opis | Poveznica | Razina | Procijenjeno trajanje |
|--------|-------|-------------|------|-------|----------------|
| 00 | Uvod u MCP | Pregled Protokola konteksta modela i njegova značaja u cjevovodima umjetne inteligencije | [Saznajte više](./00-Introduction/README.md) | Početna razina | 20–40 min |
| 0.1 | Pojmovnik MCP-a | Definicije jednostavnim jezikom za hostove, klijente, poslužitelje, otkrivanje, autorizaciju i druge osnovne pojmove | [Pojmovnik](./00-Introduction/glossary.md) | Početna razina | Referenca |
| 01 | Objašnjenje temeljnih pojmova | Detaljno istraživanje temeljnih pojmova MCP-a | [Saznajte više](./01-CoreConcepts/README.md) | Početna razina | 20–40 min |
| 1.1 | Što se promijenilo u MCP-u (2026-07-28) | Protokol bez stanja, okvir proširenja i zastarjele značajke u trenutačnoj specifikaciji | [Vodič](./01-CoreConcepts/mcp-2026-07-28.md) | Početna razina | 20–40 min |
| 02 | Sigurnost u MCP-u | Sigurnosne prijetnje i najbolje prakse; kontrolni popisi za poduzeća nisu obavezni | [Saznajte više](./02-Security/README.md) | Početna razina | 20–40 min |
| 2.1 | Autorizacija CIMD-a i DCR-a | Usporedite preporučenu registraciju CIMD-a sa zastarjelom zamjenskom opcijom DCR-a uz zaštićeni MCP poslužitelj | [Primjer](./02-Security/samples/cimd-dcr-auth/README.md) | Napredna razina | 60–120 min |
| 03 | Početak rada s MCP-om | Postavljanje okruženja, osnovni poslužitelji/klijenti, integracija | [Saznajte više](./03-GettingStarted/README.md) | Početna razina | Navigacija |
| 3.1 | Prvi poslužitelj | Izradite svoj prvi MCP poslužitelj | [Vodič](./03-GettingStarted/01-first-server/README.md) | Početna razina | 45–90 min |
| 3.2 | Prvi klijent | Razvijte osnovni MCP klijent | [Vodič](./03-GettingStarted/02-client/README.md) | Početna razina | 45–90 min |
| 3.3 | Klijent s LLM-om | Integrirajte velike jezične modele | [Vodič](./03-GettingStarted/03-llm-client/README.md) | Početna razina | 45–90 min |
| 3.4 | Integracija s VS Codeom | Koristite MCP poslužitelje u VS Codeu | [Vodič](./03-GettingStarted/04-vscode/README.md) | Početna razina | 45–90 min |
| 3.5 | stdio poslužitelj | Izradite poslužitelje koji koriste prijenos stdio | [Vodič](./03-GettingStarted/05-stdio-server/README.md) | Početna razina | 45–90 min |
| 3.6 | HTTP strujanje | Implementirajte HTTP strujanje u MCP-u | [Vodič](./03-GettingStarted/06-http-streaming/README.md) | Početna razina | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Koristite Microsoft Foundry Toolkit s MCP-om | [Vodič](./03-GettingStarted/07-aitk/README.md) | Početna razina | 45–90 min |
| 3.8 | Testiranje | Testirajte svoju implementaciju MCP poslužitelja | [Vodič](./03-GettingStarted/08-testing/README.md) | Srednja razina | 45–90 min |
| 3.9 | Implementacija | Implementirajte MCP poslužitelje u produkcijsko okruženje | [Vodič](./03-GettingStarted/09-deployment/README.md) | Srednja razina | 60–120 min |
| 3.10 | Napredno korištenje poslužitelja | Koristite napredne poslužitelje za napredne značajke i poboljšanu arhitekturu | [Vodič](./03-GettingStarted/10-advanced/README.md) | Napredna razina | 60–120 min |
| 3.11 | Jednostavna autentifikacija | Poglavlje koje od početka upoznaje s autentifikacijom i RBAC-om | [Vodič](./03-GettingStarted/11-simple-auth/README.md) | Srednja razina | 60–120 min |
| 3.12 | MCP hostovi | Konfigurirajte Claude Desktop, Cursor, Cline i druge MCP hostove | [Vodič](./03-GettingStarted/12-mcp-hosts/README.md) | Početna razina | 45–90 min |
| 3.13 | MCP Inspector | Otklonite pogreške i testirajte MCP poslužitelje alatom Inspector | [Vodič](./03-GettingStarted/13-mcp-inspector/README.md) | Početna razina | 30–45 min |
| 3.14 | Pitajte korisnika ili model (premješteno) | Zadržano za stare oznake: pitajte korisnika u 3.18, a model u 5.6 ili 3.3 | [Kamo dalje](./03-GettingStarted/14-sampling/README.md) | Referenca | 5 min |
| 3.15 | MCP Apps | Izradite MCP Apps | [Vodič](./03-GettingStarted/15-mcp-apps/README.md) | Napredna razina | 60–120 min |
| 3.16 | Što je Foundry Toolbox? | **Neobavezno – potreban je oblak.** Navedite alate u Microsoft Foundry toolboxu pomoću MCP Inspectora i Pythona; potreban je Azure (plaćeni resursi) | [Vodič](./03-GettingStarted/16-foundry-toolbox/README.md) | Srednja razina | 30–45 min |
| 3.17 | Statelessni zahtjevi i eksplicitni rukovatelji | Otkrivanje, metapodaci, košarice vezane uz pozivatelja i dvije replike iza usmjeravanja po principu round-robin; Python, TypeScript, C#, uz priključke jezgre za Javu i Rust | [Vodič](./03-GettingStarted/17-stateless-core/README.md) | Srednja razina | 45–60 min |
| 3.18 | Višekružni unos korisnika | Elicitacija, izričita privola, zaštićeno stanje nastavka i sigurna ponovna pokušavanja; URL način rada postavlja pitanje u pregledniku bez izlaganja vjerodajnica; Python, TypeScript, C#, uz Java klijent s podrškom za URL način rada | [Vodič](./03-GettingStarted/18-multi-round-trip/README.md) | Srednja razina | 45–60 min |
| 3.19 | Pretplate i događaji promjena | Slušajte promjene, potvrdite primitak, filtrirajte, ponovno slušajte nakon prekida toka i uklonite duplikate ponovljenih pokušaja pomoću ključa operacije; Python | [Vodič](./03-GettingStarted/19-subscriptions/README.md) | Srednja razina | 30–45 min |
| 3.20 | Migracija listopadskog ravnopravnog čvora | Ispitajte stare i nove ravnopravne čvorove, vratite se na staru verziju samo kada je to dopušteno i nikada u slučaju pogreške autorizacije te pomoću traga na žici dokažite koja se revizija izvršila; Python laboratorijska vježba s karticama za migraciju za Python, TypeScript, C#, Javu i Rust | [Vodič](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Napredna razina | 60–75 min |
| 04 | Praktična implementacija | SDK-ovi, otklanjanje pogrešaka, testiranje, predlošci upita za ponovnu upotrebu | [Saznajte više](./04-PracticalImplementation/README.md) | Srednja razina | 60–120 min |
| 4.1 | Straničenje | Upravljajte velikim skupovima rezultata pomoću straničenja temeljenog na pokazivačima | [Vodič](./04-PracticalImplementation/pagination/README.md) | Srednja razina | 45–90 min |
| 4.2 | Predmemoriranje | Predmemorirajte katalog bez dijeljenja podataka klijenta: `ttlMs`, `cacheScope`, privatne predmemorije za svaki kontekst autorizacije i poništavanje valjanosti pri promjeni | [Vodič](./04-PracticalImplementation/caching/README.md) | Srednja razina | 30–45 min |
| 05 | Napredne teme u MCP-u | Višemodalna umjetna inteligencija, skaliranje, upotreba u poduzećima | [Saznajte više](./05-AdvancedTopics/README.md) | Napredna razina | Navigacija |
| 5.1 | Integracija s Azureom | Integracija MCP-a s Azureom | [Vodič](./05-AdvancedTopics/mcp-integration/README.md) | Napredna razina | 60–120 min |
| 5.2 | Višemodalnost | Rad s više modaliteta | [Vodič](./05-AdvancedTopics/mcp-multi-modality/README.md) | Napredna razina | 60–120 min |
| 5.3 | Demonstracija OAuth2 | Implementirajte autentifikaciju OAuth2 | [Vodič](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Srednja razina | 60–120 min |
| 5.4 | Izričiti kontekst | Upotrijebite argumente, URI-je resursa i rukovatelje koje je izdao poslužitelj; naslijeđeni Roots zastario je u MCP-u `2026-07-28` | [Vodič](./05-AdvancedTopics/mcp-root-contexts/README.md) | Napredna razina | 60–120 min |
| 5.5 | Usmjeravanje | Strategije usmjeravanja MCP-a | [Vodič](./05-AdvancedTopics/mcp-routing/README.md) | Napredna razina | 60–120 min |
| 5.6 | Izravno pozovite model | Generirajte sadržaj izravno pomoću pružatelja modela, uz ograničenja troškova i zasebnu privolu; naslijeđeni Sampling zastario je u MCP-u `2026-07-28` | [Vodič](./05-AdvancedTopics/mcp-sampling/README.md) | Napredna razina | 60–120 min |
| 5.7 | Skaliranje | Skalirajte implementacije MCP-a | [Vodič](./05-AdvancedTopics/mcp-scaling/README.md) | Napredna razina | 60–120 min |
| 5.8 | Sigurnost | Napredna sigurnosna razmatranja | [Vodič](./05-AdvancedTopics/mcp-security/README.md) | Napredna razina | 60–120 min |
| 5.9 | Pretraživanje weba | Implementirajte mogućnosti pretraživanja weba | [Vodič](./05-AdvancedTopics/web-search-mcp/README.md) | Napredna razina | 60–120 min |
| 5.10 | Strujanje u stvarnom vremenu | Izradite funkcionalnost strujanja u stvarnom vremenu | [Vodič](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Napredna razina | 60–120 min |
| 5.11 | Pretraživanje u stvarnom vremenu | Implementirajte pretraživanje u stvarnom vremenu | [Vodič](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Napredna razina | 60–120 min |
| 5.12 | Autentifikacija Entra ID | Autentifikacija pomoću Microsoft Entra ID-a | [Vodič](./05-AdvancedTopics/mcp-security-entra/README.md) | Srednja razina | 60–120 min |
| 5.13 | Integracija s Foundryjem | Integrirajte s Microsoft Foundryjem | [Vodič](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Napredna razina | 60–120 min |
| 5.14 | Inženjerstvo konteksta | Tehnike za učinkovito inženjerstvo konteksta | [Vodič](./05-AdvancedTopics/mcp-contextengineering/README.md) | Napredna razina | 60–120 min |
| 5.15 | Prilagođeni MCP prijenos | Implementacije prilagođenog prijenosa | [Vodič](./05-AdvancedTopics/mcp-transport/README.md) | Napredna razina | 60–120 min |
| 5.16 | Značajke protokola | Obavijesti o napretku, otkazivanje, predlošci resursa | [Vodič](./05-AdvancedTopics/mcp-protocol-features/README.md) | Napredna razina | 60–120 min |
| 5.17 | Kontradiktorno zaključivanje više agenata | Dva agenta zastupaju suprotne strane koristeći zajedničke MCP alate, a njihove argumente procjenjuje agent-sudac | [Vodič](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Napredna razina | 60–120 min |
| 5.18 | Agent na hostingu s alatom Foundry Toolbox | **Neobavezno – potreban je oblak.** Agent na hostingu u Pythonu ili .NET-u koji koristi Foundry toolbox, s provjerom odobrenja na strani pozivatelja, fiksiranjem verzije i pretraživanjem alata; potreban je Azure (resursi koji se plaćaju) | [Vodič](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Napredna razina | 60–90 min |
| 5.19 | Beta-proširenja | **Izborni sadržaj.** Usporedite Skills, Server Cards i Events prema fazi životnog ciklusa; pokrenite lokalni testni primjer Events u načinu rada s anketiranjem | [Vodič](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Napredna razina | 45–60 min |
| 5.20 | Proširenje Tasks | Vratite zadatak, a ne obećanje: uključite se, provjeravajte stanje, navedite unos, otkažite i nastavite nakon ponovnog pokretanja (Beta-proširenje); Python, C# | [Vodič](./05-AdvancedTopics/mcp-tasks/README.md) | Napredna razina | 60–75 min |
| 5.21 | Pravila pristupnika | Autorizirajte zahtjev koji pristupnik zaista prosljeđuje: provjerite usmjeravanje i `Mcp-Param-*` zaglavlja u odnosu na tijelo, autorizirajte na temelju tokena, zatražite dodatne opsege, prosljeđujte kontekst praćenja W3C i sigurno ponavljajte izgubljene zapise; Python, TypeScript; neobavezna pravila APIM-a | [Vodič](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Napredna razina | 75–90 min |
| 5.22 | Autentifikacija u poduzećima (izborni sadržaj) | Tko je izdao ovaj token i za koga? Usporedite delegiranje korisnika, vjerodajnice klijenta (M2M) i razmjenu Enterprise-Managed Authorization ID-JAG prema izdavatelju i publici, samo s lokalnim izdavateljima; Python, TypeScript | [Vodič](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Napredna razina | 60–90 min |
| 06 | Doprinosi zajednice | Kako doprinijeti ekosustavu MCP-a | [Vodič](./06-CommunityContributions/README.md) | Srednja razina | 20–40 min |
| 6.1 | Otkrivanje nije isto što i povjerenje | Provjerite unos u registru, fiksirajte definicije alata i odvojite otkrivanje od dozvola | [Vodič](./06-CommunityContributions/discover-vs-trust/README.md) | Srednja razina | 45–60 min |
| 07 | Uvidi iz rane primjene | Priče o implementaciji iz stvarnog svijeta | [Vodič](./07-LessonsfromEarlyAdoption/README.md) | Srednja razina | 20–40 min |
| 7.1 | Microsoftovi MCP poslužitelji | Istražite primjere Microsoftovih MCP poslužitelja | [Vodič](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Srednja razina | 20–40 min |
| 08 | Najbolje prakse za MCP | Performanse, tolerancija na pogreške, otpornost | [Vodič](./08-BestPractices/README.md) | Srednja razina | 20–40 min |
| 8.1 | Sporedni procesi za pouzdanost | Istražite obrasce pouzdanosti | [Vodič](./08-BestPractices/reliability-sidecars/README.md) | Srednja razina | 60–120 min |
| 8.2 | Dizajn alata | Dizajnirajte alate koje model može odabrati, a klijentima ulijevaju povjerenje: strukturirani rezultati, ograničenja sheme, fiksirane definicije | [Vodič](./08-BestPractices/tool-design/README.md) | Srednja razina | 60–90 min |
| 09 | Studije slučaja MCP-a | Primjeri praktične implementacije | [Vodič](./09-CaseStudy/README.md) | Srednja razina | 20–40 min |
| 9.1 | Studija slučaja MCP-a za dokumentaciju | Istražite scenarij poslužitelja dokumentacije | [Vodič](./09-CaseStudy/docs-mcp/README.md) | Srednja razina | 45–90 min |
| 10 | Praktična radionica | Izrada MCP poslužitelja pomoću kompleta alata Microsoft Foundry | [Radionica](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Srednja razina | Navigacija |
| 10.1 | Modeli i agenti | Istražite modele i agente | [Laboratorijska vježba 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Srednja razina | 45–90 min |
| 10.2 | Agent preglednika | Povežite agenta preglednika | [Laboratorijska vježba 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Srednja razina | 45–90 min |
| 10.3 | Vremenski poslužitelj | Izradite vremenski poslužitelj | [Laboratorijska vježba 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Srednja razina | 45–90 min |
| 10.4 | Tijek razvoja | Automatizirajte tijek rada u Gitu i uređivaču | [Laboratorijska vježba 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Srednja razina | 45–90 min |
| 11 | Integracija MCP poslužitelja s bazom podataka | Sveobuhvatan praktični put učenja s 13 laboratorijskih vježbi za integraciju s PostgreSQL-om | [Laboratorijske vježbe](./11-MCPServerHandsOnLabs/README.md) | Napredna razina | Navigacija |
| 11.1 | Uvod | Pregled MCP-a s integracijom baze podataka i slučajem upotrebe za maloprodajnu analitiku | [Laboratorijska vježba 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Napredna razina | Po 45–90 min |
| 11.2 | Osnovna arhitektura | Razumijevanje arhitekture MCP poslužitelja, slojeva baze podataka i sigurnosnih obrazaca | [Laboratorijska vježba 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Napredna razina | Po 45–90 min |
| 11.3 | Sigurnost i više klijenata | Sigurnost na razini retka, autentifikacija i pristup podacima za više klijenata | [Laboratorijska vježba 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Napredna razina | Po 45–90 min |
| 11.4 | Postavljanje okruženja | Postavljanje razvojnog okruženja, Dockera i Azure resursa | [Laboratorijska vježba 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Napredna razina | Po 45–90 min |
| 11.5 | Dizajn baze podataka | Postavljanje PostgreSQL-a, dizajn sheme za maloprodaju i ogledni podaci | [Laboratorijska vježba 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Napredna razina | Po 45–90 min |
| 11.6 | Implementacija MCP poslužitelja | Izrada poslužitelja s integracijom baze podataka | [Laboratorijska vježba 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Napredna razina | Po 45–90 min |
| 11.7 | Razvoj alata | Izrada alata za upite baze podataka i introspekciju sheme | [Laboratorijska vježba 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Napredna razina | Po 45–90 min |
| 11.8 | Semantičko pretraživanje | Implementacija vektorskih ugradnji pomoću Azure OpenAI i pgvectora | [Laboratorijska vježba 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Napredna razina | Po 45–90 min |
| 11.9 | Testiranje i otklanjanje pogrešaka | Strategije testiranja, alati za otklanjanje pogrešaka i pristupi provjeri valjanosti | [Laboratorijska vježba 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Napredna razina | Po 45–90 min |
| 11.10 | Integracija s VS Codeom | Konfiguriranje integracije VS Codea s MCP-om i upotrebe AI Chata | [Laboratorijska vježba 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Napredna razina | Po 45–90 min |
| 11.11 | Strategije implementacije | Implementacija Dockera, Azure Container Apps i razmatranja skaliranja | [Laboratorijska vježba 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Napredna razina | Po 45–90 min |
| 11.11a | Dvije stvarne replike | **Izborni sadržaj.** Izvršite isti poziv na dva procesa replika sa zajedničkom pohranom, ponovno pokrenite jedan, sigurno ponovite poziv i povežite tragove; neobvezni predložak za Azure s ograničenim proračunom | [Vodič](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Napredna razina | 45–60 min |
| 11.12 | Nadzor | Application Insights, zapisivanje, nadzor performansi | [Laboratorijska vježba 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Napredna razina | Po 45–90 min |
| 11.13 | Najbolje prakse | Optimizacija performansi, jačanje sigurnosti i savjeti za produkciju | [Laboratorijska vježba 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Napredna razina | Po 45–90 min |
| 12 | Alati | Povežite MCP poslužitelje s aplikacijama domaćinima | [Vodič](./12-tooling/README.md) | Srednja razina | 20–40 min |
| 12.1 | Aplikacija Copilot | Upotrebljavajte MCP poslužitelje u aplikaciji Copilot | [Vodič](./12-tooling/01-copilot-app/README.md) | Srednja razina | 45–90 min |

## Primjeri projekata koda

Za početak odaberite ogledni primjer kalkulatora, a zatim istražite praktične implementacije.

### Osnovni ogledni primjeri MCP kalkulatora

| Jezik | Opis | Veza |
|----------|-------------|------|
| C# | Primjer MCP poslužitelja | [Prikaži kod](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP kalkulator | [Prikaži kod](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP demonstracija | [Prikaži kod](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP poslužitelj | [Prikaži kod](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP primjer | [Prikaži kod](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP primjer | [Prikaži kod](./03-GettingStarted/samples/rust/README.md) |

### Napredne implementacije MCP-a

| Jezik | Opis | Poveznica |
|----------|-------------|------|
| C# | Napredni primjer | [Prikaži kod](./04-PracticalImplementation/samples/csharp/README.md) |
| Java sa Springom | Primjer aplikacije u spremniku | [Prikaži kod](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Napredni primjer | [Prikaži kod](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Složena implementacija | [Prikaži kod](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Primjer spremnika | [Prikaži kod](./04-PracticalImplementation/samples/typescript/README.md) |

## Osnovne informacije

MCP je protokol: zajednički skup pravila za razmjenu informacija. MCP **domaćin** je aplikacija koja upravlja interakcijama s modelom i stvara MCP **klijenta** za svaki MCP **poslužitelj** s kojim se povezuje. Svaki klijent komunicira s točno jednim poslužiteljem. Poslužitelji izlažu mogućnosti kao što su alati, resursi i upiti. Sam model nije MCP klijent.

## Pomoć i resursi

- Upotrijebite [vodič za učenje](./study_guide.md) za vizualni prikaz i predložene putove učenja, [pojmovnik](./00-Introduction/glossary.md) za nepoznate pojmove i [zapis promjena](./changelog.md) za novosti o kurikulumu.
- Pridružite se poslužitelju Discord [Microsoft Foundry](https://discord.gg/nTYy5BXMWG) kako biste razgovarali o MCP-u ili posjetite [forum za razvojne inženjere Microsoft Foundry](https://aka.ms/foundry/forum) za povratne informacije o proizvodu i prijavu pogrešaka.
- Istražite [dokumentaciju za MCP](https://modelcontextprotocol.io/) i [zajednicu MCP-a](https://modelcontextprotocol.io/community/communication).

### Podrška za više jezika

#### Prijevodi koje održava [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arapski](../ar/README.md) | [bengalski](../bn/README.md) | [bugarski](../bg/README.md) | [burmanski (Mjanmar)](../my/README.md) | [kineski (pojednostavljeni)](../zh-CN/README.md) | [kineski (tradicionalni, Hong Kong)](../zh-HK/README.md) | [kineski (tradicionalni, Makao)](../zh-MO/README.md) | [kineski (tradicionalni, Tajvan)](../zh-TW/README.md) | [hrvatski](./README.md) | [češki](../cs/README.md) | [danski](../da/README.md) | [nizozemski](../nl/README.md) | [estonski](../et/README.md) | [finski](../fi/README.md) | [francuski](../fr/README.md) | [njemački](../de/README.md) | [grčki](../el/README.md) | [hebrejski](../he/README.md) | [hindski](../hi/README.md) | [mađarski](../hu/README.md) | [indonezijski](../id/README.md) | [talijanski](../it/README.md) | [japanski](../ja/README.md) | [kanada](../kn/README.md) | [kmerski](../km/README.md) | [korejski](../ko/README.md) | [litavski](../lt/README.md) | [malajski](../ms/README.md) | [malajalamski](../ml/README.md) | [marati](../mr/README.md) | [nepalski](../ne/README.md) | [nigerijski pidžin](../pcm/README.md) | [norveški](../no/README.md) | [perzijski (farsi)](../fa/README.md) | [poljski](../pl/README.md) | [portugalski (Brazil)](../pt-BR/README.md) | [portugalski (Portugal)](../pt-PT/README.md) | [pandžapski (gurmuki)](../pa/README.md) | [rumunjski](../ro/README.md) | [ruski](../ru/README.md) | [srpski (ćirilica)](../sr/README.md) | [slovački](../sk/README.md) | [slovenski](../sl/README.md) | [španjolski](../es/README.md) | [svahili](../sw/README.md) | [švedski](../sv/README.md) | [tagalog (filipinski)](../tl/README.md) | [tamilski](../ta/README.md) | [telugu](../te/README.md) | [tajlandski](../th/README.md) | [turski](../tr/README.md) | [ukrajinski](../uk/README.md) | [urdu](../ur/README.md) | [vijetnamski](../vi/README.md)

> **Radije klonirate lokalno??**
>
> Ovo spremište sadrži prijevode na više od 50 jezika, što znatno povećava veličinu preuzimanja. Da biste klonirali spremište bez prijevoda, upotrijebite rijetku odjavu:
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
> Tako ćete dobiti sve što vam je potrebno za završetak tečaja, uz mnogo brže preuzimanje.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Doprinos zajednici za učenje

Ovaj kurikulum postaje bolji zahvaljujući doprinosima polaznika poput vas! Bilo da ispravljate tipfeler, predlažete jasnije objašnjenje ili dodajete novi primjer, vaši doprinosi pomažu drugim početnicima da uspiju.

Zahvaljujemo Microsoftovu stručnjaku [Shivamu Goyalu](https://www.linkedin.com/in/shivam2003/) na doprinosu s primjerima koda.

Postupak doprinosa osmišljen je tako da bude pristupačan i pruža podršku. Za većinu doprinosa potrebno je potpisati Ugovor o licenci za suradnike (CLA), no automatizirani će vas alati jednostavno voditi kroz postupak.

## 📜 Učenje otvorenog koda

Cijeli je ovaj kurikulum dostupan pod licencom MIT [LICENCA](../../LICENSE), što znači da ga možete slobodno upotrebljavati, mijenjati i dijeliti. Time podupiremo svoju misiju da znanje o MCP-u učinimo dostupnim razvojnim inženjerima posvuda.
## 🤝 Smjernice za doprinos

Ovaj projekt prihvaća doprinose i prijedloge. Za većinu doprinosa potrebno je prihvatiti
Ugovor o licenci za suradnike (CLA) kojim izjavljujete da imate pravo dodijeliti nam i da nam doista dodjeljujete
prava na upotrebu vašeg doprinosa. Pojedinosti potražite na <https://cla.opensource.microsoft.com>.

Kada pošaljete zahtjev za povlačenjem, CLA bot automatski će utvrditi trebate li dostaviti
CLA i na odgovarajući način označiti zahtjev za povlačenjem (npr. provjerom statusa, komentarom). Jednostavno slijedite upute
koje bot pruži. To ćete morati učiniti samo jednom za sva spremišta koja upotrebljavaju naš CLA.

Ovaj je projekt prihvatio [Microsoftov kodeks ponašanja za otvoreni kod](https://opensource.microsoft.com/codeofconduct/).
Za više informacija pogledajte [česta pitanja o Kodeksu ponašanja](https://opensource.microsoft.com/codeofconduct/faq/) ili
pošaljite poruku na [opencode@microsoft.com](mailto:opencode@microsoft.com) ako imate dodatnih pitanja ili komentara.

---

*Spremni započeti svoje putovanje kroz MCP? Započnite s modulom [00 – Uvod u MCP](./00-Introduction/README.md) i napravite prve korake u svijetu razvoja s protokolom Model Context Protocol!*



## 🎒 Ostali tečajevi
Naš tim izrađuje i druge tečajeve! Pogledajte:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j za početnike](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js za početnike](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain za početnike](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD za početnike](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Rubno računalstvo s umjetnom inteligencijom za početnike](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP za početnike](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti umjetne inteligencije za početnike](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o generativnoj umjetnoj inteligenciji
[![Generativna umjetna inteligencija za početnike](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Temeljno učenje
[![Strojno učenje za početnike](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Znanost o podacima za početnike](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Umjetna inteligencija za početnike](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetička sigurnost za početnike](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Razvoj weba za početnike](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Internet stvari za početnike](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Razvoj proširene stvarnosti za početnike](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o Copilotu
[![Copilot za programiranje u paru uz umjetnu inteligenciju](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot za C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot avantura](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->