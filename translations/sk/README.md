# Protokol kontextu modelu (MCP) pre začiatočníkov

![MCP pre začiatočníkov](../../translated_images/sk/mcp-beginners.2ce2b317996369ff.webp) 

[![Prispievatelia na GitHube](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Problémy na GitHube](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Žiadosti o stiahnutie na GitHube](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Uvítame príspevky](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Rebríček MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Pozorovatelia na GitHube](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Rozvetvenia na GitHube](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Hviezdičky na GitHube](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Tento učebný program s otvoreným zdrojovým kódom predstavuje základy Protokolu kontextu modelu (MCP) prostredníctvom praktických príkladov vo viacerých jazykoch .NET (C#), Java, TypeScript, JavaScript, Rust a Python. Je určený vývojárom a zameriava sa na praktické techniky vytvárania modulárnych, škálovateľných a zabezpečených pracovných postupov AI – od prvého servera založeného na požiadavkách až po zisťovanie, autorizáciu, testovanie, nasadzovanie, smerovanie a škálovanie.

## Čo sa naučíte

- Vysvetliť hostiteľov, klientov, servery MCP a ich možnosti.
- Vysvetliť, ako funguje bezstavový model MCP založený na požiadavkách: reláciu netreba nastavovať, servery sa opisujú pomocou `server/discover`a každá požiadavka obsahuje vlastné metadáta.
- Vytvoriť a otestovať server MCP a pripojiť klienta.
- Uplatňovať bezpečnostné postupy v aplikáciách MCP.
- Používať MCP v praktických projektoch a skúmať pokročilé vzory.

## Rýchly začiatok

Budete potrebovať základné znalosti programovania, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)a [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), ktorý obsahuje npm.

1. Naklonujte úložisko a otvorte ho vo VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Ak chcete stiahnuť verziu bez prekladov, použite pokyny pre sparse-checkout v časti [Podpora viacerých jazykov](#multi-language-support).
2. Nainštalujte a zostavte ukážku [prvého servera v TypeScripte](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Spustite `npm run inspector` podľa pokynov v ukážke. Použite opravené vydanie Inspector 2.18.0, vyberte moderný protokol, pripojte sa a zavolajte `add` pomocou `1` a `2`; výsledkom by malo byť `3`. V [sprievodcovi Inspectorom](./03-GettingStarted/13-mcp-inspector/README.md) nájdete vysvetlenie nástroja a bezpečnostného upozornenia pre verziu 2.17.0.

   Ak balík Inspector nie je dostupný vo vašom registri, postupujte podľa [pokynov na zostavenie zo zdrojového kódu](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), potom spustite tento príkaz z adresára ukážky a nahraďte `<inspector-cli-path>` cestou k zostavenému rozhraniu CLI:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Pokračujte [lekciou o prvom serveri](./03-GettingStarted/01-first-server/README.md) a [učebnou cestou](#your-learning-journey). Ak chcete použiť iný jazyk, vyberte si ukážku [kalkulačky](#basic-mcp-calculator-samples), napríklad [kalkulačku v Pythone](./03-GettingStarted/samples/python/README.md).

## Verzia MCP

Tento učebný program sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP používa verzie protokolu založené na dátumoch; pozrite si [verziovanie špecifikácie](https://modelcontextprotocol.io/specification/versioning) a [Čo sa zmenilo v MCP](./01-CoreConcepts/mcp-2026-07-28.md) kde nájdete podrobnosti.

Verzia `2026-07-28` odstraňuje `initialize` potriasanie rukou a `Mcp-Session-Id` reláciu protokolu. Pred zavolaním nástroja netreba otvárať reláciu: každá požiadavka obsahuje verziu protokolu a možnosti klienta a klient môže najskôr zavolať `server/discover` a zistiť, čo server podporuje. Aplikácie si naďalej môžu uchovávať vlastný stav; MCP jednoducho nevyžaduje, aby ho prenášal protokol. Lekcie, ktoré zámerne zachovávajú staršie správanie, sú označené ako zastarané.

## Aktuálny stav

K 4. decembru 2026 sa lekcie a ukážky prvej strany v moduloch 00–12 zameriavajú na MCP `2026-07-28`. Externé servery, hostitelia a poskytovatelia uvedení v lekciách môžu podporovať iné revízie.

- **Automatizované kontroly:** Definícia pracovného postupu [overovania ukážok](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([pracovného postupu](../../.github/workflows/samples-ci.yml)) úspešne dokončila 60 úloh `main` pri odovzdaní `7977ad14`; jedna podmienená úloha bola preskočená. Zahŕňa Rust, Java, JavaScript a TypeScript, .NET a Python. Niektoré úlohy sú zdieľané testovacie sady, ktoré pokrývajú viacero ukážok. Neskoršie zmeny sa overujú v rámci vlastných žiadostí o stiahnutie.
- **Čo kontroly nedokazujú:** Spúšťajú zostavenia a testy v režime offline. Nespúšťajú každý úryvok kódu v lekciách a netestujú živých poskytovateľov modelov ani cloudových služieb, prihlasovacie postupy či grafické nástroje. Kroky, ktoré vyžadujú vaše vlastné účty alebo zdroje, nájdete v predpokladoch každej lekcie.
- **Podrobnosti a história:** Zoznam zmien [uvádza zmeny učebného programu podľa dátumu. Správa o](./changelog.md) nápravných opatreniach [zaznamenáva rozsah overovania a zostávajúce nedostatky a](./REMEDIATION_REPORT.md) správa z auditu [predstavuje historický východiskový stav k 2. decembru.](./AUDIT_REPORT.md) je historickým východiskovým stavom z 2. decembra.
- **Preklady:** Ručne sa aktualizujú iba anglické súbory. Preklady sa generujú a môžu zaostávať za najnovšími zmenami v angličtine.

## Vaša učebná cesta

Postupujte podľa týchto fáz v uvedenom poradí alebo si vyberte tému v tabuľke učebného programu.

1. **Porozumieť:** Začnite [úvodom](./00-Introduction/README.md) a [základnými pojmami](./01-CoreConcepts/README.md).
2. **Tvoriť:** Vytvorte [prvý server](./03-GettingStarted/01-first-server/README.md), [klienta](./03-GettingStarted/02-client/README.md)a [klienta LLM](./03-GettingStarted/03-llm-client/README.md). Potom preskúmajte [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [prúdové HTTP](./03-GettingStarted/06-http-streaming/README.md)a [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Ak chcete, vyskúšajte [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) a ďalších [hostiteľov MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Zabezpečiť:** Preštudujte si [bezpečnosť](./02-Security/README.md), [jednoduché overovanie](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)a [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Uplatniť:** Preskúmajte [testovanie](./03-GettingStarted/08-testing/README.md), [nasadzovanie](./03-GettingStarted/09-deployment/README.md), [praktickú implementáciu](./04-PracticalImplementation/README.md), [osvedčené postupy](./08-BestPractices/README.md)a [prípadové štúdie](./09-CaseStudy/README.md).
5. **Pokračovať ďalej:** Vyberte si zo zvyšných tém [pokročilé témy](./05-AdvancedTopics/README.md), [príspevky komunity](./06-CommunityContributions/README.md), [lekcie z včasného prijatia](./07-LessonsfromEarlyAdoption/README.md), [workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [laboratóriá s databázami](./11-MCPServerHandsOnLabs/README.md)a [nástroje](./12-tooling/README.md). Ak chcete, preskúmajte [pokročilé používanie serverov](./03-GettingStarted/10-advanced/README.md), [vyžiadanie informácií MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)a [aplikácie MCP](./03-GettingStarted/15-mcp-apps/README.md).

## Úplný učebný program

Časy sú približné odhady potrebné na plánovanie, nie namerané trvania; nezahŕňajú nastavenie, sťahovanie ani prípravu cloudových zdrojov. Číslovanie slúži na navigáciu, nejde o ďalšie časovo odhadované lekcie. **Začiatočník** predpokladá, že nemáte skúsenosti s MCP; **mierne pokročilý** predpokladá, že dokážete vytvoriť lokálny nástroj; **pokročilý** predpokladá, že dokážete nástroj zabezpečiť a otestovať. Každá prepojená lekcia uvádza vlastné predpoklady.

| Modul | Téma | Opis | Odkaz | Úroveň | Odhadovaný čas |
|--------|-------|-------------|------|-------|----------------|
| 00 | Úvod do MCP | Prehľad Protokolu kontextu modelu a jeho významu v postupoch AI | [Čítať viac](./00-Introduction/README.md) | Začiatočník | 20–40 min |
| 0.1 | Slovník MCP | Zrozumiteľné definície hostiteľov, klientov, serverov, zisťovania, autorizácie a ďalších základných pojmov | [Slovník](./00-Introduction/glossary.md) | Začiatočník | Referencia |
| 01 | Vysvetlenie základných pojmov | Podrobné preskúmanie základných pojmov MCP | [Čítať viac](./01-CoreConcepts/README.md) | Začiatočník | 20–40 min |
| 1.1 | Čo sa zmenilo v MCP (2026-07-28) | Bezstavový protokol, rámec rozšírení a zastarávanie funkcií v aktuálnej špecifikácii | [Sprievodca](./01-CoreConcepts/mcp-2026-07-28.md) | Začiatočník | 20–40 min |
| 02 | Bezpečnosť v MCP | Bezpečnostné hrozby a osvedčené postupy; kontrolné zoznamy pre podniky sú voliteľné | [Čítať viac](./02-Security/README.md) | Začiatočník | 20–40 min |
| 2.1 | Autorizácia CIMD a DCR | Porovnanie uprednostňovanej registrácie CIMD so zastaranou náhradnou možnosťou DCR pomocou chráneného servera MCP | [Ukážka](./02-Security/samples/cimd-dcr-auth/README.md) | Pokročilý | 60–120 min |
| 03 | Začíname s MCP | Nastavenie prostredia, základné servery/klienti, integrácia | [Čítať viac](./03-GettingStarted/README.md) | Začiatočník | Navigácia |
| 3.1 | Prvý server | Vytvorte svoj prvý server MCP | [Sprievodca](./03-GettingStarted/01-first-server/README.md) | Začiatočník | 45–90 min |
| 3.2 | Prvý klient | Vyvíjajte základného klienta MCP | [Sprievodca](./03-GettingStarted/02-client/README.md) | Začiatočník | 45–90 min |
| 3.3 | Klient s LLM | Integrujte veľké jazykové modely | [Sprievodca](./03-GettingStarted/03-llm-client/README.md) | Začiatočník | 45–90 min |
| 3.4 | Integrácia s VS Code | Používajte servery MCP vo VS Code | [Sprievodca](./03-GettingStarted/04-vscode/README.md) | Začiatočník | 45–90 min |
| 3.5 | Server stdio | Vytvárajte servery s prenosom stdio | [Sprievodca](./03-GettingStarted/05-stdio-server/README.md) | Začiatočník | 45–90 min |
| 3.6 | Prúdové HTTP | Implementujte prúdové HTTP v MCP | [Sprievodca](./03-GettingStarted/06-http-streaming/README.md) | Začiatočník | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Používajte Microsoft Foundry Toolkit s MCP | [Sprievodca](./03-GettingStarted/07-aitk/README.md) | Začiatočník | 45–90 min |
| 3.8 | Testovanie | Otestujte implementáciu servera MCP | [Sprievodca](./03-GettingStarted/08-testing/README.md) | Mierne pokročilý | 45–90 min |
| 3.9 | Nasadzovanie | Nasadzujte servery MCP do produkčného prostredia | [Sprievodca](./03-GettingStarted/09-deployment/README.md) | Mierne pokročilý | 60–120 min |
| 3.10 | Pokročilé používanie serverov | Používajte pokročilé servery na využívanie pokročilých funkcií a zlepšenie architektúry | [Sprievodca](./03-GettingStarted/10-advanced/README.md) | Pokročilý | 60–120 min |
| 3.11 | Jednoduché overovanie | Kapitola, ktorá od začiatku predstavuje overovanie a riadenie prístupu na základe rolí (RBAC) | [Sprievodca](./03-GettingStarted/11-simple-auth/README.md) | Mierne pokročilý | 60–120 min |
| 3.12 | Hostitelia MCP | Nakonfigurujte Claude Desktop, Cursor, Cline a ďalších hostiteľov MCP | [Sprievodca](./03-GettingStarted/12-mcp-hosts/README.md) | Začiatočník | 45–90 min |
| 3.13 | MCP Inspector | Ladte a testujte servery MCP pomocou nástroja Inspector | [Sprievodca](./03-GettingStarted/13-mcp-inspector/README.md) | Začiatočník | 30–45 min |
| 3.14 | Opýtajte sa používateľa alebo modelu (presunuté) | Ponechané pre staré záložky: opýtajte sa používateľa v časti 3.18, modelu v časti 5.6 alebo 3.3 | [Kam pokračovať](./03-GettingStarted/14-sampling/README.md) | Referencia | 5 min |
| 3.15 | Aplikácie MCP | Vytvárajte aplikácie MCP | [Sprievodca](./03-GettingStarted/15-mcp-apps/README.md) | Pokročilý | 60–120 min |
| 3.16 | Čo je Foundry Toolbox? | **Voliteľné – vyžaduje cloud.** Zobrazte nástroje v Microsoft Foundry toolbox pomocou MCP Inspector a Pythonu; vyžaduje Azure (platené zdroje) | [Sprievodca](./03-GettingStarted/16-foundry-toolbox/README.md) | Mierne pokročilý | 30–45 min |
| 3.17 | Bezstavové požiadavky a explicitné identifikátory | Zisťovanie, metadáta, košíky viazané na volajúceho a dve repliky za smerovaním round-robin; Python, TypeScript, C#, ako aj porty jadra výmeny v jazykoch Java a Rust | [Sprievodca](./03-GettingStarted/17-stateless-core/README.md) | Stredne pokročilá úroveň | 45 – 60 min |
| 3.18 | Vstup od používateľa s viacerými spiatočnými volaniami | Elicitácia, explicitný súhlas, chránený stav pokračovania a bezpečné opakovanie; režim URL kladie otázky v prehliadači bez odhalenia prihlasovacích údajov; Python, TypeScript, C#, ako aj klient Java s podporou režimu URL | [Sprievodca](./03-GettingStarted/18-multi-round-trip/README.md) | Stredne pokročilá úroveň | 45 – 60 min |
| 3.19 | Predplatné a udalosti zmien | Počúvajte zmeny, potvrdzujte ich, filtrujte, po prerušení streamu znova počúvajte a deduplikujte opakovania pomocou kľúča operácie; Python | [Sprievodca](./03-GettingStarted/19-subscriptions/README.md) | Stredne pokročilá úroveň | 30 – 45 min |
| 3.20 | Migrácia partnerského servera z novembra | Otestujte staré a nové partnerské servery, použite záložný server len v povolených prípadoch a nikdy pri chybe autorizácie a pomocou trasovania prenosu overte, ktorá revízia sa spustila; laboratórne cvičenie v Pythone s migračnými kartami pre Python, TypeScript, C#, Java a Rust | [Sprievodca](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Pokročilá úroveň | 60 – 75 min |
| 04 | Praktická implementácia | Súpravy SDK, ladenie, testovanie, opakovane použiteľné šablóny výziev | [Zistiť viac](./04-PracticalImplementation/README.md) | Stredne pokročilá úroveň | 60 – 120 min |
| 4.1 | Stránkovanie | Práca s veľkými množinami výsledkov pomocou stránkovania na základe kurzorov | [Sprievodca](./04-PracticalImplementation/pagination/README.md) | Stredne pokročilá úroveň | 45 – 90 min |
| 4.2 | Ukladanie do vyrovnávacej pamäte | Ukladajte katalóg do vyrovnávacej pamäte bez zdieľania údajov nájomníkov: `ttlMs`, `cacheScope`, súkromné vyrovnávacie pamäte pre každý autorizačný kontext a zneplatnenie pri zmene | [Sprievodca](./04-PracticalImplementation/caching/README.md) | Stredne pokročilá úroveň | 30 – 45 min |
| 05 | Pokročilé témy MCP | Multimodálna AI, škálovanie, podnikové použitie | [Zistiť viac](./05-AdvancedTopics/README.md) | Pokročilá úroveň | Navigácia |
| 5.1 | Integrácia s Azure | Integrácia MCP s Azure | [Sprievodca](./05-AdvancedTopics/mcp-integration/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.2 | Multimodalita | Práca s viacerými modalitami | [Sprievodca](./05-AdvancedTopics/mcp-multi-modality/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.3 | Ukážka OAuth2 | Implementácia overovania OAuth2 | [Sprievodca](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Stredne pokročilá úroveň | 60 – 120 min |
| 5.4 | Explicitný kontext | Používajte argumenty, identifikátory URI zdrojov a identifikátory vytvorené serverom; zastaraná funkcia Roots je v MCP označená ako neodporúčaná `2026-07-28` | [Sprievodca](./05-AdvancedTopics/mcp-root-contexts/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.5 | Smerovanie | Stratégie smerovania MCP | [Sprievodca](./05-AdvancedTopics/mcp-routing/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.6 | Priame volanie modelu | Generujte priamo pomocou poskytovateľa modelu, s limitmi nákladov a samostatným súhlasom; zastaraná funkcia Sampling je v MCP označená ako neodporúčaná `2026-07-28` | [Sprievodca](./05-AdvancedTopics/mcp-sampling/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.7 | Škálovanie | Škálovanie implementácií MCP | [Sprievodca](./05-AdvancedTopics/mcp-scaling/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.8 | Zabezpečenie | Pokročilé aspekty zabezpečenia | [Sprievodca](./05-AdvancedTopics/mcp-security/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.9 | Vyhľadávanie na webe | Implementácia možností vyhľadávania na webe | [Sprievodca](./05-AdvancedTopics/web-search-mcp/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.10 | Streamovanie v reálnom čase | Vytvorenie funkcie streamovania v reálnom čase | [Sprievodca](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.11 | Vyhľadávanie v reálnom čase | Implementácia vyhľadávania v reálnom čase | [Sprievodca](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.12 | Overovanie Entra ID | Overovanie pomocou Microsoft Entra ID | [Sprievodca](./05-AdvancedTopics/mcp-security-entra/README.md) | Stredne pokročilá úroveň | 60 – 120 min |
| 5.13 | Integrácia s Foundry | Integrácia s Microsoft Foundry | [Sprievodca](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.14 | Inžinierstvo kontextu | Techniky efektívneho inžinierstva kontextu | [Sprievodca](./05-AdvancedTopics/mcp-contextengineering/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.15 | Vlastný prenos MCP | Implementácie vlastného prenosu | [Sprievodca](./05-AdvancedTopics/mcp-transport/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.16 | Funkcie protokolu | Oznámenia o priebehu, zrušenie, šablóny zdrojov | [Sprievodca](./05-AdvancedTopics/mcp-protocol-features/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.17 | Kontradiktórne uvažovanie viacerých agentov | Dvaja agenti obhajujú opačné strany pomocou zdieľaných nástrojov MCP; ich výkon hodnotí agent rozhodca | [Sprievodca](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Pokročilá úroveň | 60 – 120 min |
| 5.18 | Hosťovaný agent s nástrojmi Foundry Toolbox | **Voliteľné – vyžaduje cloud.** Hosťovaný agent v Pythone alebo .NET, ktorý používa nástroje Foundry Toolbox, s kontrolou schválenia na strane volajúceho, pripnutím verzií a vyhľadávaním nástrojov; vyžaduje Azure (platené zdroje) | [Sprievodca](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Pokročilá úroveň | 60 – 90 min |
| 5.19 | Rozšírenia beta | **Voliteľné.** Porovnajte Skills, Server Cards a Events podľa fázy životného cyklu; spustite lokálnu testovaciu zostavu Events v režime poll | [Sprievodca](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Pokročilá úroveň | 45 – 60 min |
| 5.20 | Rozšírenie Tasks | Vráťte úlohu, nie sľub: povoľte ju, zisťujte jej stav, zadávajte vstup, zrušte ju a pokračujte po reštarte (Rozšírenie beta); Python, C# | [Sprievodca](./05-AdvancedTopics/mcp-tasks/README.md) | Pokročilá úroveň | 60 – 75 min |
| 5.21 | Politika brány | Autorizujte požiadavku, ktorú brána skutočne preposiela: skontrolujte smerovanie a `Mcp-Param-*` hlavičky vzhľadom na telo, autorizujte na základe tokenu, vyžadujte vyššie oprávnenia, prenášajte kontext trasovania W3C a bezpečne opakujte zápisy po strate; Python, TypeScript; voliteľne politika APIM | [Sprievodca](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Pokročilá úroveň | 75 – 90 min |
| 5.22 | Podnikové overovanie (voliteľné) | Kto vydal tento token a pre koho? Porovnajte delegovanie používateľa, prihlasovacie údaje klienta (M2M) a výmenu Enterprise-Managed Authorization ID-JAG podľa vydavateľa a publika, iba s lokálnymi vydavateľmi; Python, TypeScript | [Sprievodca](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Pokročilá úroveň | 60 – 90 min |
| 06 | Príspevky komunity | Ako prispievať do ekosystému MCP | [Sprievodca](./06-CommunityContributions/README.md) | Stredne pokročilá úroveň | 20 – 40 min |
| 6.1 | Zisťovanie neznamená dôveru | Overte záznam v registri, pripnite definície nástrojov a oddeľte zisťovanie od oprávnení | [Sprievodca](./06-CommunityContributions/discover-vs-trust/README.md) | Stredne pokročilá úroveň | 45 – 60 min |
| 07 | Poznatky z raného zavádzania | Príbehy z reálnych implementácií | [Sprievodca](./07-LessonsfromEarlyAdoption/README.md) | Stredne pokročilá úroveň | 20 – 40 min |
| 7.1 | Servery Microsoft MCP | Preskúmajte príklady serverov Microsoft MCP | [Sprievodca](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Stredne pokročilá úroveň | 20 – 40 min |
| 08 | Osvedčené postupy pre MCP | Výkon, odolnosť voči chybám, spoľahlivosť | [Sprievodca](./08-BestPractices/README.md) | Stredne pokročilá úroveň | 20 – 40 min |
| 8.1 | Bočné moduly na zvýšenie spoľahlivosti | Preskúmajte vzory spoľahlivosti | [Sprievodca](./08-BestPractices/reliability-sidecars/README.md) | Stredne pokročilá úroveň | 60 – 120 min |
| 8.2 | Návrh nástrojov | Navrhujte nástroje, ktoré si model dokáže vybrať a ktorým môže klient dôverovať: štruktúrované výsledky, limity schém, pripnuté definície | [Sprievodca](./08-BestPractices/tool-design/README.md) | Stredne pokročilá úroveň | 60 – 90 min |
| 09 | Prípadové štúdie MCP | Príklady praktických implementácií | [Sprievodca](./09-CaseStudy/README.md) | Stredne pokročilá úroveň | 20 – 40 min |
| 9.1 | Prípadová štúdia MCP pre dokumentáciu | Preskúmajte scenár servera dokumentácie | [Sprievodca](./09-CaseStudy/docs-mcp/README.md) | Stredne pokročilá úroveň | 45 – 90 min |
| 10 | Praktický workshop | Vytvorenie servera MCP pomocou Microsoft Foundry Toolkit | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Stredne pokročilá úroveň | Navigácia |
| 10.1 | Modely a agenti | Preskúmajte modely a agentov | [Laboratórne cvičenie 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Stredne pokročilá úroveň | 45 – 90 min |
| 10.2 | Agent prehliadača | Pripojenie agenta prehliadača | [Laboratórne cvičenie 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Stredne pokročilá úroveň | 45 – 90 min |
| 10.3 | Server počasia | Vytvorenie servera počasia | [Laboratórne cvičenie 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Stredne pokročilá úroveň | 45 – 90 min |
| 10.4 | Vývojový postup | Automatizácia pracovného postupu v Gite a editore | [Laboratórne cvičenie 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Stredne pokročilá úroveň | 45 – 90 min |
| 11 | Integrácia databázy so serverom MCP | Komplexná praktická vzdelávacia cesta s 13 laboratórnymi cvičeniami zameraná na integráciu PostgreSQL | [Laboratórne cvičenia](./11-MCPServerHandsOnLabs/README.md) | Pokročilá úroveň | Navigácia |
| 11.1 | Úvod | Prehľad MCP s integráciou databázy a prípadom použitia maloobchodnej analytiky | [Laboratórne cvičenie 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.2 | Základná architektúra | Pochopenie architektúry servera MCP, databázových vrstiev a bezpečnostných vzorov | [Laboratórne cvičenie 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.3 | Zabezpečenie a viacerí nájomníci | Zabezpečenie na úrovni riadkov, overovanie a prístup k údajom viacerých nájomníkov | [Laboratórne cvičenie 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.4 | Nastavenie prostredia | Nastavenie vývojového prostredia, Dockeru a zdrojov Azure | [Laboratórne cvičenie 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.5 | Návrh databázy | Nastavenie PostgreSQL, návrh maloobchodnej schémy a ukážkové údaje | [Laboratórne cvičenie 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.6 | Implementácia servera MCP | Vytvorenie servera s integráciou databázy | [Laboratórne cvičenie 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.7 | Vývoj nástrojov | Vytváranie nástrojov na dopytovanie databázy a introspekciu schémy | [Laboratórne cvičenie 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.8 | Sémantické vyhľadávanie | Implementácia vektorových vložení pomocou Azure OpenAI a pgvector | [Laboratórne cvičenie 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.9 | Testovanie a ladenie | Stratégie testovania, nástroje na ladenie a prístupy k overovaniu | [Laboratórne cvičenie 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.10 | Integrácia s VS Code | Konfigurácia integrácie VS Code MCP a používanie AI Chatu | [Laboratórne cvičenie 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.11 | Stratégie nasadenia | Nasadenie pomocou Dockeru, Azure Container Apps a aspekty škálovania | [Laboratórne cvičenie 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.11a | Dve skutočné repliky | **Voliteľné.** Spustite rovnaké volanie na dvoch procesoch replík so zdieľaným úložiskom, reštartujte jednu repliku, bezpečne opakujte volanie a korelujte trasovania; voliteľná šablóna Azure s obmedzeným rozpočtom | [Sprievodca](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Pokročilá úroveň | 45 – 60 min |
| 11.12 | Monitorovanie | Application Insights, zapisovanie do protokolov, monitorovanie výkonu | [Laboratórne cvičenie 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 11.13 | Osvedčené postupy | Optimalizácia výkonu, posilnenie zabezpečenia a tipy pre produkčné prostredie | [Laboratórne cvičenie 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Pokročilá úroveň | 45 – 90 min každé |
| 12 | Nástroje | Pripojenie serverov MCP k hostiteľským aplikáciám | [Sprievodca](./12-tooling/README.md) | Stredne pokročilá úroveň | 20 – 40 min |
| 12.1 | Aplikácia Copilot | Používanie serverov MCP v aplikácii Copilot | [Sprievodca](./12-tooling/01-copilot-app/README.md) | Stredne pokročilá úroveň | 45 – 90 min |

## Ukážkové projekty s kódom

Začnite ukážkou kalkulačky a potom preskúmajte praktické implementácie.

### Základné ukážky kalkulačky MCP

| Jazyk | Popis | Odkaz |
|----------|-------------|------|
| C# | Príklad servera MCP | [Zobraziť kód](./03-GettingStarted/samples/csharp/README.md) |
| Java | Kalkulačka MCP | [Zobraziť kód](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Ukážka MCP | [Zobraziť kód](./03-GettingStarted/samples/javascript/README.md) |
| Python | Server MCP | [Zobraziť kód](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Príklad MCP | [Zobraziť kód](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Príklad MCP | [Zobraziť kód](./03-GettingStarted/samples/rust/README.md) |

### Pokročilé implementácie MCP

| Jazyk | Popis | Odkaz |
|----------|-------------|------|
| C# | Pokročilý príklad | [Zobraziť kód](./04-PracticalImplementation/samples/csharp/README.md) |
| Java so Springom | Príklad kontajnerovej aplikácie | [Zobraziť kód](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Pokročilý príklad | [Zobraziť kód](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Komplexná implementácia | [Zobraziť kód](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Príklad kontajnera | [Zobraziť kód](./04-PracticalImplementation/samples/typescript/README.md) |

## Základné informácie

MCP je protokol: spoločná sústava pravidiel na výmenu informácií. Hostiteľ MCP **hostiteľ** je aplikácia, ktorá spravuje interakcie s modelom a vytvára klienta MCP **klienta** pre každý server MCP **server** ku ktorému sa pripája. Každý klient komunikuje presne s jedným serverom. Servery sprístupňujú funkcie, ako sú nástroje, zdroje a výzvy. Samotný model nie je klientom MCP.

## Pomoc a zdroje

- Použite [študijnú príručku](./study_guide.md) na vizuálny prehľad a odporúčané cesty učenia, [slovník](./00-Introduction/glossary.md) na vysvetlenie neznámych pojmov a [zoznam zmien](./changelog.md) na informácie o aktualizáciách učebných materiálov.
- Pridajte sa na [Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) a diskutujte o MCP alebo navštívte [fórum pre vývojárov Microsoft Foundry](https://aka.ms/foundry/forum) a podeľte sa o spätnú väzbu k produktom alebo nahláste chyby.
- Preskúmajte [dokumentáciu MCP](https://modelcontextprotocol.io/) a [komunitu MCP](https://modelcontextprotocol.io/community/communication).

### Podpora viacerých jazykov

#### Preklady spravované pomocou [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabčina](../ar/README.md) | [Bengálčina](../bn/README.md) | [Bulharčina](../bg/README.md) | [Barmčina (Mjanmarsko)](../my/README.md) | [Čínština (Zjednodušená)](../zh-CN/README.md) | [Čínština (Tradičná, Hongkong)](../zh-HK/README.md) | [Čínština (Tradičná, Macao)](../zh-MO/README.md) | [Čínština (Tradičná, Taiwan)](../zh-TW/README.md) | [Chorvátčina](../hr/README.md) | [Čeština](../cs/README.md) | [Dánčina](../da/README.md) | [Holandčina](../nl/README.md) | [Estónčina](../et/README.md) | [Fínčina](../fi/README.md) | [Francúzština](../fr/README.md) | [Nemčina](../de/README.md) | [Gréčtina](../el/README.md) | [Hebrejčina](../he/README.md) | [Hindčina](../hi/README.md) | [Maďarčina](../hu/README.md) | [Indonézština](../id/README.md) | [Taliančina](../it/README.md) | [Japončina](../ja/README.md) | [Kannadčina](../kn/README.md) | [Khmerčina](../km/README.md) | [Kórejčina](../ko/README.md) | [Litovčina](../lt/README.md) | [Malajčina](../ms/README.md) | [Malajálamčina](../ml/README.md) | [Maráthčina](../mr/README.md) | [Nepálčina](../ne/README.md) | [Nigérijský pidžin](../pcm/README.md) | [Nórčina](../no/README.md) | [Perzština (Fársí)](../fa/README.md) | [Poľština](../pl/README.md) | [Portugalčina (Brazília)](../pt-BR/README.md) | [Portugalčina (Portugalsko)](../pt-PT/README.md) | [Pandžábčina (Gurmukhi)](../pa/README.md) | [Rumunčina](../ro/README.md) | [Ruština](../ru/README.md) | [Srbčina (Cyrilika)](../sr/README.md) | [Slovenčina](./README.md) | [Slovinčina](../sl/README.md) | [Španielčina](../es/README.md) | [Svahilčina](../sw/README.md) | [Švédčina](../sv/README.md) | [Tagalčina (Filipínčina)](../tl/README.md) | [Tamilčina](../ta/README.md) | [Telugčina](../te/README.md) | [Thajčina](../th/README.md) | [Turečtina](../tr/README.md) | [Ukrajinčina](../uk/README.md) | [Urdčina](../ur/README.md) | [Vietnamčina](../vi/README.md)

> **Uprednostňujete lokálne klonovanie?**
>
> Toto úložisko obsahuje preklady do viac ako 50 jazykov, čo výrazne zväčšuje veľkosť sťahovania. Ak chcete klonovať bez prekladov, použite čiastočné načítanie úložiska:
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
> Takto získate všetko potrebné na absolvovanie kurzu a stiahnete ho oveľa rýchlejšie.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Prispievanie do vzdelávacej komunity

Tento učebný plán obohacujú príspevky študentov, ako ste vy! Či už opravujete preklep, navrhujete zrozumiteľnejšie vysvetlenie alebo pridávate nový príklad, svojimi príspevkami pomáhate ostatným začiatočníkom uspieť.

Ďakujeme odborníkovi Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) za príspevok s ukážkami kódu.

Proces prispievania je navrhnutý tak, aby bol ústretový a podporujúci. Väčšina príspevkov vyžaduje podpísanie licenčnej zmluvy prispievateľa (CLA), no automatizované nástroje vás celým procesom hladko prevedú.

## 📜 Otvorené vzdelávanie

Celý tento učebný plán je dostupný pod licenciou MIT [LICENCIA](../../LICENSE), čo znamená, že ho môžete slobodne používať, upravovať a zdieľať. Podporuje to naše poslanie sprístupňovať znalosti o MCP vývojárom na celom svete.
## 🤝 Pokyny na prispievanie

Tento projekt víta príspevky a návrhy. Väčšina príspevkov vyžaduje, aby ste súhlasili s
Licenčnou zmluvou prispievateľa (CLA) a vyhlásili, že máte právo udeliť nám a skutočne nám udeľujete
práva na použitie vášho príspevku. Podrobnosti nájdete na stránke <https://cla.opensource.microsoft.com>.

Keď odošlete žiadosť o stiahnutie, bot CLA automaticky určí, či musíte poskytnúť
CLA, a náležite označí žiadosť o stiahnutie (napr. kontrolou stavu alebo komentárom). Jednoducho postupujte podľa pokynov
bota. Tento krok stačí vykonať iba raz vo všetkých úložiskách, ktoré používajú našu CLA.

Tento projekt prijal [kódex správania pre otvorený zdrojový kód spoločnosti Microsoft](https://opensource.microsoft.com/codeofconduct/).
Ďalšie informácie nájdete v [často kladených otázkach ku kódexu správania](https://opensource.microsoft.com/codeofconduct/faq/) alebo
kontaktujte [opencode@microsoft.com](mailto:opencode@microsoft.com) v prípade ďalších otázok alebo pripomienok.

---

*Ste pripravení začať svoju cestu s MCP? Začnite modulom [Modul 00 – Úvod do MCP](./00-Introduction/README.md) a urobte prvé kroky do sveta vývoja s protokolom Model Context Protocol!*



## 🎒 Ďalšie kurzy
Náš tím pripravuje aj ďalšie kurzy! Pozrite si:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pre začiatočníkov](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pre začiatočníkov](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pre začiatočníkov](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD pre začiatočníkov](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI pre začiatočníkov](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pre začiatočníkov](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti AI pre začiatočníkov](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Séria o generatívnej AI
[![Generatívna AI pre začiatočníkov](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatívna AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatívna AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatívna AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Základné vzdelávanie
[![Strojové učenie pre začiatočníkov](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Dátová veda pre začiatočníkov](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI pre začiatočníkov](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kybernetická bezpečnosť pre začiatočníkov](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Tvorba webových stránok pre začiatočníkov](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Internet vecí pre začiatočníkov](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Vývoj XR pre začiatočníkov](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Séria o Copilote
[![Copilot pre programovanie v páre s AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pre C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Dobrodružstvo s Copilotom](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->