# Protokol konteksta modela (MCP) za začetnike

![MCP za začetnike](../../translated_images/sl/mcp-beginners.2ce2b317996369ff.webp) 

[![Sodelavci GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Težave GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Zahteve za združitev GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Dobrodošli prispevki](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Seznam najboljših projektov MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Opazovalci GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Razcepi GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Zvezdice GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ta učni načrt z odprto kodo predstavlja osnove protokola konteksta modela (MCP) s primeri iz resničnega sveta v različnih jezikih: .NET, (C#), Java, TypeScript, JavaScript, Rust in Python. Namenjen je razvijalcem ter se osredotoča na praktične tehnike za gradnjo modularnih, razširljivih in varnih delovnih tokov umetne inteligence – od prvega strežnika, ki temelji na zahtevah, do odkrivanja, avtorizacije, testiranja, uvajanja, usmerjanja in prilagajanja obremenitvi.

## Kaj se boste naučili

- Razložiti gostitelje, odjemalce in strežnike MCP ter njihove zmožnosti.
- Razložiti delovanje brezstanjskega modela MCP, ki temelji na zahtevah: seje ni treba vzpostaviti, strežniki se opišejo z `server/discover`, vsak zahtevek pa vsebuje lastne metapodatke.
- Ustvariti in preizkusiti strežnik MCP ter povezati odjemalca.
- Uporabljati varnostne prakse v aplikacijah MCP.
- Uporabljati MCP v praktičnih projektih in raziskati napredne vzorce.

## Hitri začetek

Potrebujete osnovno znanje programiranja, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)in [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), ki vključuje npm.

1. Klonirajte skladišče in ga odprite v VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Če želite prenesti različico brez prevodov, uporabite navodila za sparse-checkout v razdelku [Podpora za več jezikov](#multi-language-support).
2. Namestite in zgradite vzorec [TypeScript first-server](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Zaženite `npm run inspector` kot je opisano v vzorcu. Uporabite popravljeno izdajo Inspector 2.18.0, izberite sodobni protokol, vzpostavite povezavo in prikličite `add` z `1` in `2`; rezultat bi moral biti `3`. [Vodnik za Inspector](./03-GettingStarted/13-mcp-inspector/README.md) pojasnjuje orodje in varnostno obvestilo za različico 2.17.0.

   Če paket Inspector ni na voljo v vašem registru, upoštevajte [navodila za gradnjo iz izvorne kode](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), nato pa iz imenika vzorca zaženite ta ukaz in zamenjajte `<inspector-cli-path>` s potjo do zgrajenega CLI-ja:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Nadaljujte z lekcijo [prvega strežnika](./03-GettingStarted/01-first-server/README.md) in [učne poti](#your-learning-journey). Če želite uporabiti drug jezik, izberite vzorec za [kalkulator](#basic-mcp-calculator-samples), na primer [kalkulator v Pythonu](./03-GettingStarted/samples/python/README.md).

## Različica MCP

Ta učni načrt temelji na [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP uporablja različice protokola, določene z datumom; glejte [različice specifikacije](https://modelcontextprotocol.io/specification/versioning) in [Kaj se je spremenilo v MCP](./01-CoreConcepts/mcp-2026-07-28.md) za podrobnosti.

Različica `2026-07-28` odstrani `initialize` rokovanje `Mcp-Session-Id` sejo protokola. Pred klicem orodja ne odprete seje: vsak zahtevek vključuje različico protokola in zmožnosti odjemalca, odjemalec pa lahko najprej pokliče `server/discover` in ugotovi, kaj strežnik podpira. Aplikacije lahko še vedno ohranjajo lastno stanje; MCP preprosto ne zahteva, da ga prenaša protokol. Lekcije, ki namenoma ohranjajo starejše vedenje, ga označujejo kot zastarelo.

## Trenutno stanje

Od 4. decembra 2026 lekcije in vzorci prve strani v modulih 00–12 temeljijo na MCP `2026-07-28`. Zunanji strežniki, gostitelji in ponudniki, omenjeni v lekcijah, morda podpirajo druge revizije.

- **Samodejna preverjanja:** Potek dela za [preverjanje vzorcev](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([je](../../.github/workflows/samples-ci.yml)) uspešno prestal 60 opravil `main` pri potrditvi `7977ad14`; eno pogojno opravilo je bilo preskočeno. Vključuje Rust, Java, JavaScript in TypeScript, .NET ter Python. Nekatera opravila so skupni testni nabori, ki zajemajo več vzorcev. Poznejše spremembe se preverjajo v lastnih zahtevah za združitev.
- **Česa preverjanja ne dokazujejo:** Izvajajo gradnje in teste brez povezave. Ne zaženejo vsakega odlomka kode v lekcijah in ne preverjajo delovanja živih modelov ali ponudnikov oblaka, postopkov prijave ali grafičnih orodij. Za korake, ki zahtevajo vaše račune ali vire, preverite predpogoje posamezne lekcije.
- **Podrobnosti in zgodovina:** Dnevnik sprememb [navaja spremembe učnega načrta po datumu.](./changelog.md) Poročilo o odpravi pomanjkljivosti [beleži obseg preverjanja in preostale vrzeli,](./REMEDIATION_REPORT.md) poročilo o reviziji [pa predstavlja zgodovinsko izhodišče z dne 2. decembra.](./AUDIT_REPORT.md) je zgodovinsko izhodišče z dne 2. decembra.
- **Prevodi:** Ročno se posodabljajo samo angleške datoteke. Prevedene kopije se ustvarijo samodejno in lahko zaostajajo za nedavnimi spremembami angleške različice.

## Vaša učna pot

Sledite tem stopnjam po vrsti ali pa v tabeli učnega načrta izberite temo.

1. **Razumevanje:** Začnite z lekcijama [uvod](./00-Introduction/README.md) in [osnovni pojmi](./01-CoreConcepts/README.md).
2. **Gradnja:** Ustvarite [prvi strežnik](./03-GettingStarted/01-first-server/README.md), [odjemalca](./03-GettingStarted/02-client/README.md)in [odjemalca LLM](./03-GettingStarted/03-llm-client/README.md). Nato raziščite [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)in [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Po želji preizkusite še [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) in druge [gostitelje MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Zaščita:** Preučite [varnost](./02-Security/README.md), [preprosto avtentikacijo](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)in [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Uporaba:** Raziščite [testiranje](./03-GettingStarted/08-testing/README.md), [uvajanje](./03-GettingStarted/09-deployment/README.md), [praktično izvedbo](./04-PracticalImplementation/README.md), [dobre prakse](./08-BestPractices/README.md)in [študije primerov](./09-CaseStudy/README.md).
5. **Nadaljnje raziskovanje:** Izbirate lahko med preostalimi [naprednimi temami](./05-AdvancedTopics/README.md), [prispevki skupnosti](./06-CommunityContributions/README.md), [lekcijami za zgodnje uporabnike](./07-LessonsfromEarlyAdoption/README.md), [delavnico](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [vajami za podatkovne zbirke](./11-MCPServerHandsOnLabs/README.md)in [orodji](./12-tooling/README.md). Po želji raziščite še [napredno uporabo strežnika](./03-GettingStarted/10-advanced/README.md), [poizvedovanje MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)in [aplikacije MCP](./03-GettingStarted/15-mcp-apps/README.md).

## Celoten učni načrt

Časi so približne ocene za načrtovanje, ne izmerjena trajanja; ne vključujejo priprave, prenosov in zagotavljanja virov v oblaku. Indeksi so namenjeni navigaciji in ne predstavljajo dodatnih časovno omejenih lekcij. **Začetni** ne predpostavlja izkušenj z MCP; **srednji** predpostavlja, da znate zgraditi lokalno orodje; **napredni** predpostavlja, da znate orodje zaščititi in preizkusiti. Vsaka povezana lekcija navaja svoje predpogoje.

| Modul | Tema | Opis | Povezava | Raven | Ocenjeni čas |
|--------|-------|-------------|------|-------|----------------|
| 00 | Uvod v MCP | Pregled protokola konteksta modela in njegovega pomena v cevovodih umetne inteligence | [Preberite več](./00-Introduction/README.md) | Začetna | 20–40 min |
| 0.1 | Slovar MCP | Razlage gostiteljev, odjemalcev, strežnikov, odkrivanja, avtorizacije in drugih osnovnih izrazov v preprostem jeziku | [Slovar](./00-Introduction/glossary.md) | Začetna | Referenca |
| 01 | Razlaga osnovnih pojmov | Poglobljen pregled osnovnih pojmov MCP | [Preberite več](./01-CoreConcepts/README.md) | Začetna | 20–40 min |
| 1.1 | Kaj se je spremenilo v MCP (2026-07-28) | Brezstanjejski protokol, ogrodje Extensions in opuščanje funkcij v trenutni specifikaciji | [Vodnik](./01-CoreConcepts/mcp-2026-07-28.md) | Začetna | 20–40 min |
| 02 | Varnost v MCP | Varnostne grožnje in dobre prakse; kontrolni seznami za podjetja so neobvezni | [Preberite več](./02-Security/README.md) | Začetna | 20–40 min |
| 2.1 | Avtorizacija CIMD in DCR | Primerjava prednostne registracije CIMD z nadomestno možnostjo DCR, ki je označena kot zastarela, ob uporabi zaščitenega strežnika MCP | [Vzorec](./02-Security/samples/cimd-dcr-auth/README.md) | Napredna | 60–120 min |
| 03 | Uvod v MCP | Priprava okolja, osnovni strežniki/odjemalci, integracija | [Preberite več](./03-GettingStarted/README.md) | Začetna | Navigacija |
| 3.1 | Prvi strežnik | Ustvarite svoj prvi strežnik MCP | [Vodnik](./03-GettingStarted/01-first-server/README.md) | Začetna | 45–90 min |
| 3.2 | Prvi odjemalec | Razvijte osnovnega odjemalca MCP | [Vodnik](./03-GettingStarted/02-client/README.md) | Začetna | 45–90 min |
| 3.3 | Odjemalec z LLM | Integrirajte velike jezikovne modele | [Vodnik](./03-GettingStarted/03-llm-client/README.md) | Začetna | 45–90 min |
| 3.4 | Integracija z VS Code | Uporabite strežnike MCP v VS Code | [Vodnik](./03-GettingStarted/04-vscode/README.md) | Začetna | 45–90 min |
| 3.5 | Strežnik stdio | Ustvarite strežnike, ki uporabljajo prenos stdio | [Vodnik](./03-GettingStarted/05-stdio-server/README.md) | Začetna | 45–90 min |
| 3.6 | Pretakanje HTTP | Izvedite pretakanje HTTP v MCP | [Vodnik](./03-GettingStarted/06-http-streaming/README.md) | Začetna | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Uporabite Microsoft Foundry Toolkit z MCP | [Vodnik](./03-GettingStarted/07-aitk/README.md) | Začetna | 45–90 min |
| 3.8 | Testiranje | Preizkusite izvedbo strežnika MCP | [Vodnik](./03-GettingStarted/08-testing/README.md) | Srednja | 45–90 min |
| 3.9 | Uvajanje | Uvedite strežnike MCP v produkcijsko okolje | [Vodnik](./03-GettingStarted/09-deployment/README.md) | Srednja | 60–120 min |
| 3.10 | Napredna uporaba strežnika | Uporabite napredne strežnike za napredne funkcije in izboljšano arhitekturo | [Vodnik](./03-GettingStarted/10-advanced/README.md) | Napredna | 60–120 min |
| 3.11 | Preprosta avtentikacija | Poglavje, ki vas od začetka seznani z avtentikacijo in RBAC | [Vodnik](./03-GettingStarted/11-simple-auth/README.md) | Srednja | 60–120 min |
| 3.12 | Gostitelji MCP | Konfigurirajte Claude Desktop, Cursor, Cline in druge gostitelje MCP | [Vodnik](./03-GettingStarted/12-mcp-hosts/README.md) | Začetna | 45–90 min |
| 3.13 | MCP Inspector | Odpravljajte napake in preizkušajte strežnike MCP z orodjem Inspector | [Vodnik](./03-GettingStarted/13-mcp-inspector/README.md) | Začetna | 30–45 min |
| 3.14 | Vprašajte uporabnika ali model (premaknjeno) | Ohranjeno za stare zaznamke: vprašajte uporabnika v 3.18, model pa v 5.6 ali 3.3 | [Kam naprej](./03-GettingStarted/14-sampling/README.md) | Referenca | 5 min |
| 3.15 | Aplikacije MCP | Ustvarite aplikacije MCP | [Vodnik](./03-GettingStarted/15-mcp-apps/README.md) | Napredna | 60–120 min |
| 3.16 | Kaj je Foundry Toolbox? | **Neobvezno – zahteva oblak.** Z orodjema MCP Inspector in Python naštejte orodja v zbirki orodij Microsoft Foundry; potrebujete Azure (plačljiva sredstva) | [Vodnik](./03-GettingStarted/16-foundry-toolbox/README.md) | Srednja | 30–45 min |
| 3.17 | Brezstanjskie zahteve in eksplicitni ročaji | Odkrivanje, metapodatki, košarice, vezane na klicatelja, in dve repliki za usmerjanjem z izmeničnim kroženjem; Python, TypeScript, C#, poleg vrat jedrne izmenjave za Javo in Rust | [Vodnik](./03-GettingStarted/17-stateless-core/README.md) | Srednje | 45–60 min |
| 3.18 | Uporabniški vnos v več korakih | Pridobivanje podatkov, izrecna privolitev, zaščiteno stanje nadaljevanja in varni ponovni poskusi; način URL poizveduje v brskalniku, ne da bi razkril poverilnice; Python, TypeScript, C#, poleg odjemalca za enakovredno podporo načina URL v Javi | [Vodnik](./03-GettingStarted/18-multi-round-trip/README.md) | Srednje | 45–60 min |
| 3.19 | Naročnine in dogodki sprememb | Poslušajte spremembe, potrdite jih, filtrirajte, po prekinitvi toka znova poslušajte in podvojene ponovne poskuse preprečite s ključem operacije; Python | [Vodnik](./03-GettingStarted/19-subscriptions/README.md) | Srednje | 30–45 min |
| 3.20 | Selitev starejšega vrstnika iz novembra | Preizkusite stare in nove vrstnike, uporabite nadomestno možnost samo, kadar je dovoljena, nikoli pa ob napaki pri avtorizaciji, ter z omrežnim sledenjem dokažite, katera revizija se je izvedla; praktična vaja v Pythonu z migracijskimi karticami za Python, TypeScript, C#, Javo in Rust | [Vodnik](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Napredno | 60–75 min |
| 04 | Praktična izvedba | SDK-ji, odpravljanje napak, testiranje, predloge pozivov za ponovno uporabo | [Preberite več](./04-PracticalImplementation/README.md) | Srednje | 60–120 min |
| 4.1 | Ostranjevanje | Obravnavajte velike nabore rezultatov z ostranjevanjem na podlagi kazalca | [Vodnik](./04-PracticalImplementation/pagination/README.md) | Srednje | 45–90 min |
| 4.2 | Predpomnjenje | Predpomnite katalog, ne da bi delili podatke najemnikov: `ttlMs`, `cacheScope`, zasebni predpomnilniki za vsak kontekst avtorizacije in razveljavitev ob spremembi | [Vodnik](./04-PracticalImplementation/caching/README.md) | Srednje | 30–45 min |
| 05 | Napredne teme v MCP | Večmodalna umetna inteligenca, prilagajanje obsega, uporaba v podjetjih | [Preberite več](./05-AdvancedTopics/README.md) | Napredno | Krmarjenje |
| 5.1 | Integracija z Azure | Integracija MCP z Azure | [Vodnik](./05-AdvancedTopics/mcp-integration/README.md) | Napredno | 60–120 min |
| 5.2 | Večmodalnost | Delo z več modalnostmi | [Vodnik](./05-AdvancedTopics/mcp-multi-modality/README.md) | Napredno | 60–120 min |
| 5.3 | Predstavitev OAuth2 | Izvedba preverjanja pristnosti OAuth2 | [Vodnik](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Srednje | 60–120 min |
| 5.4 | Izrecni kontekst | Uporabite argumente, URI-je virov in ročaje, ki jih ustvari strežnik; zastareli Roots je v MCP opuščen `2026-07-28` | [Vodnik](./05-AdvancedTopics/mcp-root-contexts/README.md) | Napredno | 60–120 min |
| 5.5 | Usmerjanje | Strategije usmerjanja MCP | [Vodnik](./05-AdvancedTopics/mcp-routing/README.md) | Napredno | 60–120 min |
| 5.6 | Neposreden klic modela | Ustvarjajte neposredno pri ponudniku modela, z omejitvami stroškov in ločeno privolitvijo; zastarelo vzorčenje Sampling je v MCP opuščeno `2026-07-28` | [Vodnik](./05-AdvancedTopics/mcp-sampling/README.md) | Napredno | 60–120 min |
| 5.7 | Prilagajanje obsega | Prilagodite obseg izvedb MCP | [Vodnik](./05-AdvancedTopics/mcp-scaling/README.md) | Napredno | 60–120 min |
| 5.8 | Varnost | Napredni varnostni vidiki | [Vodnik](./05-AdvancedTopics/mcp-security/README.md) | Napredno | 60–120 min |
| 5.9 | Spletno iskanje | Izvedba zmožnosti spletnega iskanja | [Vodnik](./05-AdvancedTopics/web-search-mcp/README.md) | Napredno | 60–120 min |
| 5.10 | Pretakanje v realnem času | Izdelava funkcionalnosti za pretakanje v realnem času | [Vodnik](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Napredno | 60–120 min |
| 5.11 | Iskanje v realnem času | Izvedba iskanja v realnem času | [Vodnik](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Napredno | 60–120 min |
| 5.12 | Preverjanje pristnosti Entra ID | Preverjanje pristnosti z Microsoft Entra ID | [Vodnik](./05-AdvancedTopics/mcp-security-entra/README.md) | Srednje | 60–120 min |
| 5.13 | Integracija s Foundry | Integracija z Microsoft Foundry | [Vodnik](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Napredno | 60–120 min |
| 5.14 | Inženiring konteksta | Tehnike za učinkovit inženiring konteksta | [Vodnik](./05-AdvancedTopics/mcp-contextengineering/README.md) | Napredno | 60–120 min |
| 5.15 | MCP: prenos po meri | Izvedbe prenosov po meri | [Vodnik](./05-AdvancedTopics/mcp-transport/README.md) | Napredno | 60–120 min |
| 5.16 | Funkcije protokola | Obvestila o napredku, preklic, predloge virov | [Vodnik](./05-AdvancedTopics/mcp-protocol-features/README.md) | Napredno | 60–120 min |
| 5.17 | Nasprotovalno sklepanje več agentov | Dva agenta z uporabo skupnih orodij MCP zagovarjata nasprotni stališči, njuno delo pa oceni sodniški agent | [Vodnik](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Napredno | 60–120 min |
| 5.18 | Gostovani agent s Foundry Toolbox | **Izbirno – potrebujete oblak.** Gostovani agent v Pythonu ali .NET, ki uporablja orodjarno Foundry, s preverjanjem odobritve na strani klicatelja, fiksiranjem različice in iskanjem orodij; potreben je Azure (plačljivi viri) | [Vodnik](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Napredno | 60–90 min |
| 5.19 | Razširitve beta | **Izbirni predmet.** Primerjajte Skills, Server Cards in Events po fazah življenjskega cikla; zaženite lokalni preizkusni primerek Events v načinu anketiranja | [Vodnik](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Napredno | 45–60 min |
| 5.20 | Razširitev Tasks | Vrni opravilo, ne obljube: omogoči prijavo, anketiraj, posreduj vhodne podatke, prekliči in nadaljuj po ponovnem zagonu (Razširitev beta); Python, C# | [Vodnik](./05-AdvancedTopics/mcp-tasks/README.md) | Napredno | 60–75 min |
| 5.21 | Politika prehoda | Avtorizirajte zahtevo, ki jo prehod dejansko posreduje: preverite usmerjanje in `Mcp-Param-*` glave glede na telo, avtorizirajte na podlagi žetona, zahtevajte dodatne obsege, propagirajte kontekst sledenja W3C in varno ponovite izgubljene zapise; Python, TypeScript; neobvezna politika APIM | [Vodnik](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Napredno | 75–90 min |
| 5.22 | Preverjanje pristnosti za podjetja (izbirni predmet) | Kdo je izdal ta žeton in komu je namenjen? Primerjajte uporabniško delegiranje, poverilnice odjemalca (M2M) in izmenjavo Enterprise-Managed Authorization ID-JAG glede na izdajatelja in ciljno občinstvo, samo z lokalnimi izdajatelji; Python, TypeScript | [Vodnik](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Napredno | 60–90 min |
| 06 | Prispevki skupnosti | Kako prispevati k ekosistemu MCP | [Vodnik](./06-CommunityContributions/README.md) | Srednje | 20–40 min |
| 6.1 | Odkrivanje ni isto kot zaupanje | Preverite vnos v registru, fiksirajte definicije orodij in ločite odkrivanje od dovoljenj | [Vodnik](./06-CommunityContributions/discover-vs-trust/README.md) | Srednje | 45–60 min |
| 07 | Spoznanja iz zgodnje uporabe | Zgodbe o izvedbah iz resničnega sveta | [Vodnik](./07-LessonsfromEarlyAdoption/README.md) | Srednje | 20–40 min |
| 7.1 | Strežniki MCP za Microsoft | Raziščite primere strežnikov MCP za Microsoft | [Vodnik](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Srednje | 20–40 min |
| 08 | Najboljše prakse za MCP | Zmogljivost, odpornost na napake, vzdržljivost | [Vodnik](./08-BestPractices/README.md) | Srednje | 20–40 min |
| 8.1 | Stranski procesi za zanesljivost | Raziščite vzorce za zanesljivost | [Vodnik](./08-BestPractices/reliability-sidecars/README.md) | Srednje | 60–120 min |
| 8.2 | Oblikovanje orodij | Oblikujte orodja, ki jih model lahko izbere in jim odjemalec lahko zaupa: strukturirani rezultati, omejitve shem, fiksirane definicije | [Vodnik](./08-BestPractices/tool-design/README.md) | Srednje | 60–90 min |
| 09 | Študije primerov MCP | Primeri praktične izvedbe | [Vodnik](./09-CaseStudy/README.md) | Srednje | 20–40 min |
| 9.1 | Študija primera MCP za dokumentacijo | Raziščite scenarij strežnika za dokumentacijo | [Vodnik](./09-CaseStudy/docs-mcp/README.md) | Srednje | 45–90 min |
| 10 | Praktična delavnica | Izdelava strežnika MCP z Microsoft Foundry Toolkit | [Delavnica](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Srednje | Krmarjenje |
| 10.1 | Modeli in agenti | Raziščite modele in agente | [Praktična vaja 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Srednje | 45–90 min |
| 10.2 | Agent brskalnika | Povežite agenta brskalnika | [Praktična vaja 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Srednje | 45–90 min |
| 10.3 | Vremenski strežnik | Izdelajte vremenski strežnik | [Praktična vaja 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Srednje | 45–90 min |
| 10.4 | Razvojni potek dela | Avtomatizirajte potek dela za Git in urejevalnik | [Praktična vaja 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Srednje | 45–90 min |
| 11 | Integracija baze podatkov s strežnikom MCP | Celovita učna pot s 13 praktičnimi vajami za integracijo s PostgreSQL | [Praktične vaje](./11-MCPServerHandsOnLabs/README.md) | Napredno | Krmarjenje |
| 11.1 | Uvod | Pregled MCP z integracijo baze podatkov in primerom uporabe za maloprodajno analitiko | [Praktična vaja 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Napredno | 45–90 min vsaka |
| 11.2 | Jedrna arhitektura | Razumevanje arhitekture strežnika MCP, plasti baze podatkov in varnostnih vzorcev | [Praktična vaja 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Napredno | 45–90 min vsaka |
| 11.3 | Varnost in večnajemništvo | Varnost na ravni vrstic, preverjanje pristnosti in dostop do podatkov za več najemnikov | [Praktična vaja 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Napredno | 45–90 min vsaka |
| 11.4 | Nastavitev okolja | Nastavitev razvojnega okolja, Dockerja in virov Azure | [Praktična vaja 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Napredno | 45–90 min vsaka |
| 11.5 | Zasnova baze podatkov | Nastavitev PostgreSQL, zasnova maloprodajne sheme in vzorčni podatki | [Praktična vaja 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Napredno | 45–90 min vsaka |
| 11.6 | Izvedba strežnika MCP | Izdelava strežnika z integracijo baze podatkov | [Praktična vaja 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Napredno | 45–90 min vsaka |
| 11.7 | Razvoj orodij | Ustvarjanje orodij za poizvedbe v bazi podatkov in pregled sheme | [Praktična vaja 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Napredno | 45–90 min vsaka |
| 11.8 | Semantično iskanje | Izvedba vektorskih vdelav z Azure OpenAI in pgvector | [Praktična vaja 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Napredno | 45–90 min vsaka |
| 11.9 | Testiranje in odpravljanje napak | Strategije testiranja, orodja za odpravljanje napak in pristopi preverjanja | [Praktična vaja 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Napredno | 45–90 min vsaka |
| 11.10 | Integracija z VS Code | Konfiguriranje integracije VS Code MCP in uporabe klepeta z umetno inteligenco | [Praktična vaja 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Napredno | 45–90 min vsaka |
| 11.11 | Strategije uvajanja | Uvajanje z Dockerjem, Azure Container Apps in vidiki prilagajanja obsega | [Praktična vaja 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Napredno | 45–90 min vsaka |
| 11.11a | Dve dejanski repliki | **Izbirni predmet.** Isti klic izvedite v dveh procesih replik s skupno shrambo, znova zaženite enega, varno ponovite klic in povežite sledi; neobvezna predloga za Azure z omejitvijo proračuna | [Vodnik](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Napredno | 45–60 min |
| 11.12 | Spremljanje | Application Insights, beleženje, spremljanje zmogljivosti | [Praktična vaja 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Napredno | 45–90 min vsaka |
| 11.13 | Najboljše prakse | Optimizacija zmogljivosti, utrjevanje varnosti in nasveti za produkcijsko okolje | [Praktična vaja 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Napredno | 45–90 min vsaka |
| 12 | Orodja | Povežite strežnike MCP z gostiteljskimi aplikacijami | [Vodnik](./12-tooling/README.md) | Srednje | 20–40 min |
| 12.1 | Aplikacija Copilot | Uporabljajte strežnike MCP v aplikaciji Copilot | [Vodnik](./12-tooling/01-copilot-app/README.md) | Srednje | 45–90 min |

## Projekti z vzorčno kodo

Za začetek izberite vzorec kalkulatorja, nato pa raziščite praktične izvedbe.

### Osnovni vzorci kalkulatorja MCP

| Jezik | Opis | Povezava |
|----------|-------------|------|
| C# | Primer strežnika MCP | [Ogled kode](./03-GettingStarted/samples/csharp/README.md) |
| Java | Kalkulator MCP | [Ogled kode](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Predstavitev MCP | [Ogled kode](./03-GettingStarted/samples/javascript/README.md) |
| Python | Strežnik MCP | [Ogled kode](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Primer MCP | [Ogled kode](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Primer MCP | [Ogled kode](./03-GettingStarted/samples/rust/README.md) |

### Napredne izvedbe MCP

| Jezik | Opis | Povezava |
|----------|-------------|------|
| C# | Napredni primer | [Ogled kode](./04-PracticalImplementation/samples/csharp/README.md) |
| Java s Springom | Primer aplikacije v vsebniku | [Ogled kode](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Napredni primer | [Ogled kode](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Kompleksna izvedba | [Ogled kode](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Primer vsebnika | [Ogled kode](./04-PracticalImplementation/samples/typescript/README.md) |

## Osnovno znanje

MCP je protokol: skupen nabor pravil za izmenjavo informacij. Gostitelj MCP **gostitelj** je aplikacija, ki upravlja interakcije z modelom in za vsak strežnik MCP ustvari **odjemalca** MCP za vsak **strežnik** s katerim se poveže. Vsak odjemalec komunicira natanko z enim strežnikom. Strežniki ponujajo zmogljivosti, kot so orodja, viri in pozivi. Sam model ni odjemalec MCP.

## Pomoč in viri

- Uporabite [študijski priročnik](./study_guide.md) za vizualni prikaz in priporočene učne poti, [glosar](./00-Introduction/glossary.md) za neznane izraze in [dnevnik sprememb](./changelog.md) za posodobitve učnega načrta.
- Pridružite se strežniku Discord [Microsoft Foundry](https://discord.gg/nTYy5BXMWG) za pogovor o MCP ali obiščite [forum za razvijalce Microsoft Foundry](https://aka.ms/foundry/forum) za povratne informacije o izdelkih in prijavo napak.
- Raziščite [dokumentacijo MCP](https://modelcontextprotocol.io/) in [skupnost MCP](https://modelcontextprotocol.io/community/communication).

### Večjezična podpora

#### Prevodi, ki jih vzdržuje [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabščina](../ar/README.md) | [bengalščina](../bn/README.md) | [bolgarščina](../bg/README.md) | [burmanščina (Mjanmar)](../my/README.md) | [kitajščina (poenostavljena)](../zh-CN/README.md) | [kitajščina (tradicionalna, Hongkong)](../zh-HK/README.md) | [kitajščina (tradicionalna, Makav)](../zh-MO/README.md) | [kitajščina (tradicionalna, Tajvan)](../zh-TW/README.md) | [hrvaščina](../hr/README.md) | [češčina](../cs/README.md) | [danščina](../da/README.md) | [nizozemščina](../nl/README.md) | [estonščina](../et/README.md) | [finščina](../fi/README.md) | [francoščina](../fr/README.md) | [nemščina](../de/README.md) | [grščina](../el/README.md) | [hebrejščina](../he/README.md) | [hindijščina](../hi/README.md) | [madžarščina](../hu/README.md) | [indonezijščina](../id/README.md) | [italijanščina](../it/README.md) | [japonščina](../ja/README.md) | [kanada](../kn/README.md) | [kmerščina](../km/README.md) | [korejščina](../ko/README.md) | [litovščina](../lt/README.md) | [malajščina](../ms/README.md) | [malajalamščina](../ml/README.md) | [maratščina](../mr/README.md) | [nepalščina](../ne/README.md) | [nigerijska pidžinščina](../pcm/README.md) | [norveščina](../no/README.md) | [perzijščina (farsi)](../fa/README.md) | [poljščina](../pl/README.md) | [portugalščina (Brazilija)](../pt-BR/README.md) | [portugalščina (Portugalska)](../pt-PT/README.md) | [pandžabščina (gurmuki)](../pa/README.md) | [romunščina](../ro/README.md) | [ruščina](../ru/README.md) | [srbščina (cirilica)](../sr/README.md) | [slovaščina](../sk/README.md) | [slovenščina](./README.md) | [španščina](../es/README.md) | [svahilščina](../sw/README.md) | [švedščina](../sv/README.md) | [tagalogščina (filipinščina)](../tl/README.md) | [tamilščina](../ta/README.md) | [telugujščina](../te/README.md) | [tajščina](../th/README.md) | [turščina](../tr/README.md) | [ukrajinščina](../uk/README.md) | [urdujščina](../ur/README.md) | [vietnamščina](../vi/README.md)

> **Raje klonirate lokalno?**
>
> To skladišče vsebuje prevode v več kot 50 jezikov, kar znatno poveča velikost prenosa. Če želite klonirati brez prevodov, uporabite delni prevzem:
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
> Tako dobite vse, kar potrebujete za dokončanje tečaja, prenos pa je precej hitrejši.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Prispevanje k učni skupnosti

Ta učni načrt je še boljši, kadar k njemu prispevajo udeleženci, kot ste vi! Ne glede na to, ali popravljate tipkarsko napako, predlagate jasnejšo razlago ali dodajate nov primer, s svojimi prispevki pomagate drugim začetnikom do uspeha.

Zahvala Microsoftovemu priznanemu strokovnjaku [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) za prispevke z vzorčnimi kodami.

Postopek prispevanja je zasnovan tako, da je prijazen in v podporo. Za večino prispevkov je potrebna pogodba o licenci za prispevke (CLA), vendar vas bodo samodejna orodja brez težav vodila skozi postopek.

## 📜 Odprtokodno učenje

Celoten učni načrt je na voljo pod licenco MIT [LICENCA](../../LICENSE), kar pomeni, da ga lahko prosto uporabljate, spreminjate in delite. S tem podpiramo svoje poslanstvo, da znanje o MCP omogočimo razvijalcem povsod.
## 🤝 Smernice za prispevke

Ta projekt z veseljem sprejema prispevke in predloge. Za večino prispevkov se morate strinjati s
pogodbo o licenci za prispevke (CLA) s katero izjavljate, da imate pravico, da nam podelite, in nam dejansko podeljujete
pravice do uporabe vašega prispevka. Podrobnosti so na voljo na <https://cla.opensource.microsoft.com>.

Ko oddate zahtevo za združitev, bo bot CLA samodejno ugotovil, ali morate predložiti
CLA, in ustrezno označil zahtevo za združitev (npr. s preverjanjem stanja ali komentarjem). Preprosto upoštevajte navodila,
ki jih posreduje bot. To boste morali storiti samo enkrat za vsa skladišča, ki uporabljajo naš CLA.

Ta projekt je sprejel [Microsoftov kodeks ravnanja za odprtokodne projekte](https://opensource.microsoft.com/codeofconduct/).
Za več informacij si oglejte [pogosta vprašanja o kodeksu ravnanja](https://opensource.microsoft.com/codeofconduct/faq/) ali
pišite na [opencode@microsoft.com](mailto:opencode@microsoft.com) z morebitnimi dodatnimi vprašanji ali komentarji.

---

*Ste pripravljeni začeti svojo pot z MCP? Začnite z [Modul 00 – Uvod v MCP](./00-Introduction/README.md) in naredite prve korake v svetu razvoja s protokolom Model Context Protocol!*



## 🎒 Drugi tečaji
Naša ekipa pripravlja tudi druge tečaje! Oglejte si:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j za začetnike](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js za začetnike](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain za začetnike](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD za začetnike](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Umetna inteligenca na robu za začetnike](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP za začetnike](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti umetne inteligence za začetnike](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o generativni umetni inteligenci
[![Generativna umetna inteligenca za začetnike](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Temeljno učenje
[![Strojno učenje za začetnike](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Podatkovna znanost za začetnike](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Umetna inteligenca za začetnike](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetska varnost za začetnike](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Spletni razvoj za začetnike](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Internet stvari za začetnike](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Razvoj XR za začetnike](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija Copilot
[![Copilot za programiranje v paru z umetno inteligenco](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot za C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilotova pustolovščina](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->