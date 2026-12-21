# Protokol kontextu modelu (MCP) pro začátečníky

![MCP pro začátečníky](../../translated_images/cs/mcp-beginners.2ce2b317996369ff.webp) 

[![Přispěvatelé na GitHubu](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Problémy na GitHubu](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Žádosti o přijetí změn na GitHubu](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Přijímáme žádosti o přijetí změn](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Žebříček MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Sledující na GitHubu](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Rozvětvení na GitHubu](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Hvězdičky na GitHubu](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Tento výukový program s otevřeným zdrojovým kódem představuje základy Protokolu kontextu modelu (MCP) prostřednictvím praktických příkladů v různých jazycích: .NET (C#), Java, TypeScript, JavaScript, Rust a Python. Je určen vývojářům a zaměřuje se na praktické postupy pro vytváření modulárních, škálovatelných a zabezpečených pracovních postupů AI – od prvního serveru založeného na požadavcích až po zjišťování, autorizaci, testování, nasazení, směrování a škálování.

## Co se naučíte

- Vysvětlit hostitele, klienty a servery MCP a jejich možnosti.
- Vysvětlit, jak funguje bezstavový model MCP založený na požadavcích: není třeba nastavovat relaci, servery se popisují pomocí `server/discover`a každý požadavek přenáší vlastní metadata.
- Vytvořit a otestovat server MCP a připojit klienta.
- Uplatňovat bezpečnostní postupy v aplikacích MCP.
- Používat MCP v praktických projektech a prozkoumat pokročilé vzory.

## Rychlý začátek

Budete potřebovat základní znalosti programování, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)a [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), jehož součástí je npm.

1. Naklonujte úložiště a otevřete ho ve VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Chcete-li stáhnout obsah bez překladů, použijte pokyny pro sparse-checkout v části [Podpora více jazyků](#multi-language-support).
2. Nainstalujte a sestavte ukázku [prvního serveru v TypeScriptu](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Spusťte `npm run inspector` podle pokynů v ukázce. Použijte opravenou verzi Inspector 2.18.0, vyberte moderní protokol, připojte se a vyvolejte `add` pomocí `1` a `2`; výsledkem by mělo být `3`. [Průvodce nástrojem Inspector](./03-GettingStarted/13-mcp-inspector/README.md) vysvětluje tento nástroj a bezpečnostní upozornění k verzi 2.17.0.

   Pokud balíček Inspector není ve vašem registru k dispozici, postupujte podle [pokynů k sestavení ze zdrojového kódu](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), spusťte tento příkaz z adresáře ukázky a nahraďte `<inspector-cli-path>` cestou k sestavenému CLI:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Pokračujte lekcí [prvního serveru](./03-GettingStarted/01-first-server/README.md) a [výukovou cestou](#your-learning-journey). Chcete-li použít jiný jazyk, vyberte [ukázku kalkulačky](#basic-mcp-calculator-samples), například [kalkulačku v Pythonu](./03-GettingStarted/samples/python/README.md).

## Verze MCP

Tento výukový program odpovídá [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP používá verze protokolu označené datem; podrobnosti najdete v tématech [Správa verzí specifikace](https://modelcontextprotocol.io/specification/versioning) a [Co se v MCP změnilo](./01-CoreConcepts/mcp-2026-07-28.md) .

Verze `2026-07-28` odstraňuje `initialize` navazování spojení a `Mcp-Session-Id` relaci protokolu. Před zavoláním nástroje není třeba otevírat relaci: každý požadavek obsahuje verzi protokolu a možnosti klienta a klient může nejprve zavolat `server/discover` a zjistit, co server podporuje. Aplikace mohou nadále spravovat vlastní stav; MCP pouze nevyžaduje, aby jej přenášel protokol. Lekce, které záměrně zachovávají starší chování, jsou označené jako zastaralé.

## Aktuální stav

K 4. prosinci 2026 odpovídají lekce a ukázky první strany v modulech 00–12 verzi MCP `2026-07-28`. Externí servery, hostitelé a poskytovatelé zmínění v lekcích mohou podporovat jiné revize.

- **Automatické kontroly:** Pracovní postup [Ověřování ukázek](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([definice](../../.github/workflows/samples-ci.yml)) úspěšně dokončil 60 úloh `main` v revizi `7977ad14`; jedna podmíněná úloha byla přeskočena. Zahrnuje Rust, Java, JavaScript a TypeScript, .NET a Python. Některé úlohy jsou sdílené testovací sady pokrývající více ukázek. Pozdější změny se ověřují v rámci vlastních žádostí o přijetí změn.
- **Co kontroly nepotvrzují:** Spouštějí sestavení a testy offline. Nespouštějí každý úryvek kódu v lekcích ani netestují živé poskytovatele modelů či cloudových služeb, přihlašovací postupy nebo grafické nástroje. Kroky vyžadující vlastní účty nebo prostředky najdete v předpokladech jednotlivých lekcí.
- **Podrobnosti a historie:** Seznam změn [seznam změn ve výukovém programu podle data. Zpráva o](./changelog.md) nápravě [zaznamenává rozsah ověření a zbývající nedostatky a](./REMEDIATION_REPORT.md) zpráva o auditu [představuje historický výchozí stav z 2. prosince.](./AUDIT_REPORT.md) je historický výchozí stav z 2. prosince.
- **Překlady:** Ručně se aktualizují pouze anglické soubory. Přeložené kopie se generují a mohou zaostávat za nejnovějšími změnami v anglickém obsahu.

## Vaše výuková cesta

Postupujte v uvedeném pořadí, nebo si vyberte téma v tabulce výukového programu.

1. **Porozumějte:** Začněte tématy [úvod](./00-Introduction/README.md) a [základní pojmy](./01-CoreConcepts/README.md).
2. **Vytvářejte:** Vytvořte [první server](./03-GettingStarted/01-first-server/README.md), [klienta](./03-GettingStarted/02-client/README.md)a [klienta LLM](./03-GettingStarted/03-llm-client/README.md). Poté prozkoumejte [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)a [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Volitelně vyzkoušejte [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) a další [hostitele MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Zabezpečte:** Prostudujte [zabezpečení](./02-Security/README.md), [jednoduché ověřování](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)a [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Uplatněte:** Prozkoumejte [testování](./03-GettingStarted/08-testing/README.md), [nasazení](./03-GettingStarted/09-deployment/README.md), [praktickou implementaci](./04-PracticalImplementation/README.md), [osvědčené postupy](./08-BestPractices/README.md)a [případové studie](./09-CaseStudy/README.md).
5. **Pokračujte dál:** Vyberte si ze zbývajících témat: [pokročilá témata](./05-AdvancedTopics/README.md), [příspěvky komunity](./06-CommunityContributions/README.md), [lekce z raného přijetí](./07-LessonsfromEarlyAdoption/README.md), [workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [laboratoře s databázemi](./11-MCPServerHandsOnLabs/README.md)a [nástroje](./12-tooling/README.md). Volitelně prozkoumejte [pokročilé použití serverů](./03-GettingStarted/10-advanced/README.md), [vyžádání dat MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)a [aplikace MCP](./03-GettingStarted/15-mcp-apps/README.md).

## Kompletní výukový program

Časy jsou přibližné plánovací odhady, nikoli naměřené délky, a nezahrnují nastavení, stahování ani zřizování cloudových prostředků. Indexy slouží k navigaci, nejde o další časově odhadované lekce. **Začátečnická úroveň** předpokládá, že nemáte zkušenosti s MCP; **středně pokročilá úroveň** předpokládá, že umíte vytvořit místní nástroj; **pokročilá úroveň** předpokládá, že jej umíte zabezpečit a otestovat. Každá propojená lekce uvádí vlastní předpoklady.

| Modul | Téma | Popis | Odkaz | Úroveň | Odhadovaný čas |
|--------|-------|-------------|------|-------|----------------|
| 00 | Úvod do MCP | Přehled Protokolu kontextu modelu a jeho významu v potrubích AI | [Více informací](./00-Introduction/README.md) | Začátečnická | 20–40 min |
| 0.1 | Slovníček MCP | Srozumitelné definice hostitelů, klientů, serverů, zjišťování, autorizace a dalších základních pojmů | [Slovníček](./00-Introduction/glossary.md) | Začátečnická | Referenční materiál |
| 01 | Vysvětlení základních konceptů | Podrobné zkoumání základních konceptů MCP | [Více informací](./01-CoreConcepts/README.md) | Začátečnická | 20–40 min |
| 1.1 | Co se v MCP změnilo (2026-07-28) | Bezstavový protokol, rámec rozšíření a vyřazování funkcí v aktuální specifikaci | [Průvodce](./01-CoreConcepts/mcp-2026-07-28.md) | Začátečnická | 20–40 min |
| 02 | Zabezpečení v MCP | Bezpečnostní hrozby a osvědčené postupy; kontrolní seznamy pro podniky jsou volitelné | [Více informací](./02-Security/README.md) | Začátečnická | 20–40 min |
| 2.1 | Autorizace CIMD a DCR | Porovnání upřednostňované registrace CIMD se zastaralým náhradním postupem DCR pomocí chráněného serveru MCP | [Ukázka](./02-Security/samples/cimd-dcr-auth/README.md) | Pokročilá | 60–120 min |
| 03 | Začínáme s MCP | Nastavení prostředí, základní servery/klienti, integrace | [Více informací](./03-GettingStarted/README.md) | Začátečnická | Navigace |
| 3.1 | První server | Vytvořte svůj první server MCP | [Průvodce](./03-GettingStarted/01-first-server/README.md) | Začátečnická | 45–90 min |
| 3.2 | První klient | Vyvíjejte základního klienta MCP | [Průvodce](./03-GettingStarted/02-client/README.md) | Začátečnická | 45–90 min |
| 3.3 | Klient s LLM | Integrujte velké jazykové modely | [Průvodce](./03-GettingStarted/03-llm-client/README.md) | Začátečnická | 45–90 min |
| 3.4 | Integrace s VS Code | Používejte servery MCP ve VS Code | [Průvodce](./03-GettingStarted/04-vscode/README.md) | Začátečnická | 45–90 min |
| 3.5 | Server stdio | Vytvářejte servery s přenosem stdio | [Průvodce](./03-GettingStarted/05-stdio-server/README.md) | Začátečnická | 45–90 min |
| 3.6 | Streamování HTTP | Implementujte streamování HTTP v MCP | [Průvodce](./03-GettingStarted/06-http-streaming/README.md) | Začátečnická | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Používejte Microsoft Foundry Toolkit s MCP | [Průvodce](./03-GettingStarted/07-aitk/README.md) | Začátečnická | 45–90 min |
| 3.8 | Testování | Otestujte implementaci serveru MCP | [Průvodce](./03-GettingStarted/08-testing/README.md) | Středně pokročilá | 45–90 min |
| 3.9 | Nasazení | Nasaďte servery MCP do produkčního prostředí | [Průvodce](./03-GettingStarted/09-deployment/README.md) | Středně pokročilá | 60–120 min |
| 3.10 | Pokročilé používání serverů | Používejte pokročilé servery pro pokročilé funkce a lepší architekturu | [Průvodce](./03-GettingStarted/10-advanced/README.md) | Pokročilá | 60–120 min |
| 3.11 | Jednoduché ověřování | Kapitola, která vás od začátku provede ověřováním a RBAC | [Průvodce](./03-GettingStarted/11-simple-auth/README.md) | Středně pokročilá | 60–120 min |
| 3.12 | Hostitelé MCP | Nakonfigurujte Claude Desktop, Cursor, Cline a další hostitele MCP | [Průvodce](./03-GettingStarted/12-mcp-hosts/README.md) | Začátečnická | 45–90 min |
| 3.13 | MCP Inspector | Ladění a testování serverů MCP pomocí nástroje Inspector | [Průvodce](./03-GettingStarted/13-mcp-inspector/README.md) | Začátečnická | 30–45 min |
| 3.14 | Zeptejte se uživatele nebo modelu (přesunuto) | Zachováno kvůli starým záložkám: dotaz na uživatele v části 3.18, dotaz na model v části 5.6 nebo 3.3 | [Kam pokračovat](./03-GettingStarted/14-sampling/README.md) | Referenční materiál | 5 min |
| 3.15 | Aplikace MCP | Vytvářejte aplikace MCP | [Průvodce](./03-GettingStarted/15-mcp-apps/README.md) | Pokročilá | 60–120 min |
| 3.16 | Co je Foundry Toolbox? | **Volitelné – vyžaduje cloud.** Vypište nástroje v sadě nástrojů Microsoft Foundry pomocí MCP Inspector a Pythonu; vyžaduje placené prostředky Azure (placené prostředky) | [Průvodce](./03-GettingStarted/16-foundry-toolbox/README.md) | Středně pokročilá | 30–45 min |
| 3.17 | Bezstavové požadavky a explicitní handly | Zjišťování, metadata, koše vázané na volajícího a dvě repliky za směrováním round-robin; Python, TypeScript, C#a porty jádra výměny pro Javu a Rust | [Průvodce](./03-GettingStarted/17-stateless-core/README.md) | Středně pokročilá úroveň | 45–60 min |
| 3.18 | Vstup od uživatele ve více kolech | Elicitace, explicitní souhlas, chráněný stav pokračování a bezpečné opakování požadavků; režim URL se ptá v prohlížeči, aniž by odhalil přihlašovací údaje; Python, TypeScript, C#a klient pro Javu se stejnou funkcionalitou režimu URL | [Průvodce](./03-GettingStarted/18-multi-round-trip/README.md) | Středně pokročilá úroveň | 45–60 min |
| 3.19 | Odběry a události změn | Naslouchejte změnám, potvrzujte je, filtrujte, po přerušení proudu znovu naslouchejte a deduplikujte opakované pokusy pomocí klíče operace; Python | [Průvodce](./03-GettingStarted/19-subscriptions/README.md) | Středně pokročilá úroveň | 30–45 min |
| 3.20 | Migrace partnera z listopadu | Otestujte staré a nové partnery, použijte záložní variantu pouze v povolených případech a nikdy při chybě autorizace a pomocí trasování komunikace prokažte, která revize byla spuštěna; laboratorní cvičení v Pythonu s migračními kartami pro Python, TypeScript, C#Javu a Rust | [Průvodce](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Pokročilá úroveň | 60–75 min |
| 04 | Praktická implementace | Sady SDK, ladění, testování, opakovaně použitelné šablony promptů | [Další informace](./04-PracticalImplementation/README.md) | Středně pokročilá úroveň | 60–120 min |
| 4.1 | Stránkování | Práce s rozsáhlými sadami výsledků pomocí stránkování založeného na kurzorech | [Průvodce](./04-PracticalImplementation/pagination/README.md) | Středně pokročilá úroveň | 45–90 min |
| 4.2 | Ukládání do mezipaměti | Ukládejte katalog do mezipaměti bez sdílení dat nájemce: `ttlMs`, `cacheScope`soukromé mezipaměti pro každý kontext autorizace a zneplatnění při změně | [Průvodce](./04-PracticalImplementation/caching/README.md) | Středně pokročilá úroveň | 30–45 min |
| 05 | Pokročilá témata v MCP | Multimodální AI, škálování, podnikové využití | [Další informace](./05-AdvancedTopics/README.md) | Pokročilá úroveň | Navigace |
| 5.1 | Integrace s Azure | Integrace MCP s Azure | [Průvodce](./05-AdvancedTopics/mcp-integration/README.md) | Pokročilá úroveň | 60–120 min |
| 5.2 | Multimodalita | Práce s více modalitami | [Průvodce](./05-AdvancedTopics/mcp-multi-modality/README.md) | Pokročilá úroveň | 60–120 min |
| 5.3 | Ukázka OAuth2 | Implementace ověřování OAuth2 | [Průvodce](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Středně pokročilá úroveň | 60–120 min |
| 5.4 | Explicitní kontext | Používejte argumenty, identifikátory URI prostředků a handly vydané serverem; zastaralé Roots jsou v MCP označeny jako zastaralé `2026-07-28` | [Průvodce](./05-AdvancedTopics/mcp-root-contexts/README.md) | Pokročilá úroveň | 60–120 min |
| 5.5 | Směrování | Strategie směrování MCP | [Průvodce](./05-AdvancedTopics/mcp-routing/README.md) | Pokročilá úroveň | 60–120 min |
| 5.6 | Přímé volání modelu | Generujte přímo prostřednictvím poskytovatele modelu, s limity nákladů a odděleným souhlasem; zastaralý Sampling je v MCP označen jako zastaralý `2026-07-28` | [Průvodce](./05-AdvancedTopics/mcp-sampling/README.md) | Pokročilá úroveň | 60–120 min |
| 5.7 | Škálování | Škálování implementací MCP | [Průvodce](./05-AdvancedTopics/mcp-scaling/README.md) | Pokročilá úroveň | 60–120 min |
| 5.8 | Zabezpečení | Pokročilé aspekty zabezpečení | [Průvodce](./05-AdvancedTopics/mcp-security/README.md) | Pokročilá úroveň | 60–120 min |
| 5.9 | Vyhledávání na webu | Implementace funkcí vyhledávání na webu | [Průvodce](./05-AdvancedTopics/web-search-mcp/README.md) | Pokročilá úroveň | 60–120 min |
| 5.10 | Streamování v reálném čase | Vytvoření funkcí streamování v reálném čase | [Průvodce](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Pokročilá úroveň | 60–120 min |
| 5.11 | Vyhledávání v reálném čase | Implementace vyhledávání v reálném čase | [Průvodce](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Pokročilá úroveň | 60–120 min |
| 5.12 | Ověřování Entra ID | Ověřování pomocí Microsoft Entra ID | [Průvodce](./05-AdvancedTopics/mcp-security-entra/README.md) | Středně pokročilá úroveň | 60–120 min |
| 5.13 | Integrace s Foundry | Integrace s Microsoft Foundry | [Průvodce](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Pokročilá úroveň | 60–120 min |
| 5.14 | Inženýrství kontextu | Techniky efektivního inženýrství kontextu | [Průvodce](./05-AdvancedTopics/mcp-contextengineering/README.md) | Pokročilá úroveň | 60–120 min |
| 5.15 | Vlastní přenos MCP | Implementace vlastního přenosu | [Průvodce](./05-AdvancedTopics/mcp-transport/README.md) | Pokročilá úroveň | 60–120 min |
| 5.16 | Funkce protokolu | Oznámení o průběhu, rušení, šablony prostředků | [Průvodce](./05-AdvancedTopics/mcp-protocol-features/README.md) | Pokročilá úroveň | 60–120 min |
| 5.17 | Protivnické uvažování více agentů | Dva agenti obhajují opačné strany pomocí sdílených nástrojů MCP; jejich výkon hodnotí rozhodčí agent | [Průvodce](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Pokročilá úroveň | 60–120 min |
| 5.18 | Hostovaný agent s Foundry Toolbox | **Volitelné – vyžaduje cloud.** Hostovaný agent v Pythonu nebo .NET, který používá sadu nástrojů Foundry, kontrolu schválení na straně volajícího, připnutí verzí a vyhledávání nástrojů; vyžaduje Azure (placené prostředky) | [Průvodce](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Pokročilá úroveň | 60–90 min |
| 5.19 | Rozšíření beta | **Volitelná část.** Porovnejte Skills, Server Cards a Events podle fází životního cyklu; spusťte místní testovací přípravek Events v režimu dotazování | [Průvodce](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Pokročilá úroveň | 45–60 min |
| 5.20 | Rozšíření Tasks | Vraťte úlohu, ne příslib: povolte ji, dotazujte se na její stav, poskytněte vstup, zrušte ji a po restartu pokračujte (Rozšíření beta); Python, C# | [Průvodce](./05-AdvancedTopics/mcp-tasks/README.md) | Pokročilá úroveň | 60–75 min |
| 5.21 | Zásady brány | Autorizujte požadavek, který brána skutečně předává: ověřte směrování a `Mcp-Param-*` hlavičky vůči tělu, autorizujte na základě tokenu, vyžadujte vyšší úrovně oprávnění, předávejte kontext trasování W3C a bezpečně opakujte ztracené zápisy; Python, TypeScript; volitelně zásady APIM | [Průvodce](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Pokročilá úroveň | 75–90 min |
| 5.22 | Podnikové ověřování (volitelná část) | Kdo tento token vydal a komu je určen? Porovnejte delegování uživatele a přihlašovací údaje klienta (M2M) a výměnu Enterprise-Managed Authorization ID-JAG podle vydavatele a příjemce; pouze s místními vydavateli; Python, TypeScript | [Průvodce](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Pokročilá úroveň | 60–90 min |
| 06 | Příspěvky komunity | Jak přispívat do ekosystému MCP | [Průvodce](./06-CommunityContributions/README.md) | Středně pokročilá úroveň | 20–40 min |
| 6.1 | Zjištění neznamená důvěru | Ověřte záznam v registru, připněte definice nástrojů a oddělte zjišťování od oprávnění | [Průvodce](./06-CommunityContributions/discover-vs-trust/README.md) | Středně pokročilá úroveň | 45–60 min |
| 07 | Poznatky z raného nasazení | Příběhy z reálných implementací | [Průvodce](./07-LessonsfromEarlyAdoption/README.md) | Středně pokročilá úroveň | 20–40 min |
| 7.1 | Servery Microsoft MCP | Prozkoumejte příklady serverů Microsoft MCP | [Průvodce](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Středně pokročilá úroveň | 20–40 min |
| 08 | Osvědčené postupy pro MCP | Výkon, odolnost vůči chybám, odolnost | [Průvodce](./08-BestPractices/README.md) | Středně pokročilá úroveň | 20–40 min |
| 8.1 | Pomocné komponenty pro spolehlivost | Prozkoumejte vzory spolehlivosti | [Průvodce](./08-BestPractices/reliability-sidecars/README.md) | Středně pokročilá úroveň | 60–120 min |
| 8.2 | Návrh nástrojů | Navrhujte nástroje, které si model může vybrat a kterým klient může důvěřovat: strukturované výsledky, omezení schématu, připnuté definice | [Průvodce](./08-BestPractices/tool-design/README.md) | Středně pokročilá úroveň | 60–90 min |
| 09 | Případové studie MCP | Příklady praktických implementací | [Průvodce](./09-CaseStudy/README.md) | Středně pokročilá úroveň | 20–40 min |
| 9.1 | Případová studie MCP pro dokumentaci | Prozkoumejte scénář serveru dokumentace | [Průvodce](./09-CaseStudy/docs-mcp/README.md) | Středně pokročilá úroveň | 45–90 min |
| 10 | Praktický workshop | Vytvoření serveru MCP pomocí sady nástrojů Microsoft Foundry | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Středně pokročilá úroveň | Navigace |
| 10.1 | Modely a agenti | Prozkoumejte modely a agenty | [Laboratorní cvičení 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Středně pokročilá úroveň | 45–90 min |
| 10.2 | Agent prohlížeče | Připojení agenta prohlížeče | [Laboratorní cvičení 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Středně pokročilá úroveň | 45–90 min |
| 10.3 | Server počasí | Vytvoření serveru počasí | [Laboratorní cvičení 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Středně pokročilá úroveň | 45–90 min |
| 10.4 | Vývojový pracovní postup | Automatizace pracovního postupu s Gitem a editorem | [Laboratorní cvičení 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Středně pokročilá úroveň | 45–90 min |
| 11 | Integrace serveru MCP s databází | Komplexní výuková cesta s 13 laboratorními cvičeními zaměřená na integraci PostgreSQL | [Laboratorní cvičení](./11-MCPServerHandsOnLabs/README.md) | Pokročilá úroveň | Navigace |
| 11.1 | Úvod | Přehled MCP s integrací databáze a případem použití maloobchodní analýzy | [Laboratorní cvičení 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.2 | Základní architektura | Porozumění architektuře serveru MCP, databázovým vrstvám a vzorům zabezpečení | [Laboratorní cvičení 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.3 | Zabezpečení a více nájemců | Zabezpečení na úrovni řádků, ověřování a přístup k datům pro více nájemců | [Laboratorní cvičení 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.4 | Nastavení prostředí | Nastavení vývojového prostředí, Dockeru a prostředků Azure | [Laboratorní cvičení 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.5 | Návrh databáze | Nastavení PostgreSQL, návrh maloobchodního schématu a ukázková data | [Laboratorní cvičení 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.6 | Implementace serveru MCP | Vytvoření serveru s integrací databáze | [Laboratorní cvičení 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.7 | Vývoj nástrojů | Vytváření nástrojů pro databázové dotazy a introspekci schématu | [Laboratorní cvičení 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.8 | Sémantické vyhledávání | Implementace vektorových vnoření pomocí Azure OpenAI a pgvector | [Laboratorní cvičení 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.9 | Testování a ladění | Strategie testování, nástroje pro ladění a přístupy k ověřování | [Laboratorní cvičení 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.10 | Integrace s VS Code | Konfigurace integrace VS Code MCP a používání AI Chatu | [Laboratorní cvičení 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.11 | Strategie nasazení | Nasazení Dockeru, Azure Container Apps a aspekty škálování | [Laboratorní cvičení 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.11a | Dvě skutečné repliky | **Volitelná část.** Proveďte stejné volání ve dvou procesech replik se sdíleným úložištěm, jednu repliku restartujte, bezpečně požadavek opakujte a propojte trasování; volitelná šablona Azure s omezeným rozpočtem | [Průvodce](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Pokročilá úroveň | 45–60 min |
| 11.12 | Monitorování | Application Insights, protokolování, monitorování výkonu | [Laboratorní cvičení 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Pokročilá úroveň | 45–90 min každé |
| 11.13 | Osvědčené postupy | Optimalizace výkonu, posílení zabezpečení a tipy pro produkční prostředí | [Laboratorní cvičení 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Pokročilá úroveň | 45–90 min každé |
| 12 | Nástroje | Připojte servery MCP k hostitelským aplikacím | [Průvodce](./12-tooling/README.md) | Středně pokročilá úroveň | 20–40 min |
| 12.1 | Aplikace Copilot | Používání serverů MCP v aplikaci Copilot | [Průvodce](./12-tooling/01-copilot-app/README.md) | Středně pokročilá úroveň | 45–90 min |

## Ukázkové projekty kódu

Začněte s ukázkou kalkulačky a poté prozkoumejte praktické implementace.

### Základní ukázky kalkulačky MCP

| Jazyk | Popis | Odkaz |
|----------|-------------|------|
| C# | Příklad serveru MCP | [Zobrazit kód](./03-GettingStarted/samples/csharp/README.md) |
| Java | Kalkulačka MCP | [Zobrazit kód](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Ukázka MCP | [Zobrazit kód](./03-GettingStarted/samples/javascript/README.md) |
| Python | Server MCP | [Zobrazit kód](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Příklad MCP | [Zobrazit kód](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Příklad MCP | [Zobrazit kód](./03-GettingStarted/samples/rust/README.md) |

### Pokročilé implementace MCP

| Jazyk | Popis | Odkaz |
|----------|-------------|------|
| C# | Pokročilá ukázka | [Zobrazit kód](./04-PracticalImplementation/samples/csharp/README.md) |
| Java se Springem | Příklad kontejnerové aplikace | [Zobrazit kód](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Pokročilá ukázka | [Zobrazit kód](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Složitá implementace | [Zobrazit kód](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Příklad kontejneru | [Zobrazit kód](./04-PracticalImplementation/samples/typescript/README.md) |

## Základní informace

MCP je protokol: sdílená sada pravidel pro výměnu informací. Hostitel MCP **hostitel** je aplikace, která spravuje interakce s modelem a vytváří klienta MCP pro každého **klient** serveru MCP, ke kterému se připojí. Každý klient komunikuje přesně s jedním **server** . Servery zpřístupňují možnosti, jako jsou nástroje, zdroje a výzvy. Samotný model není klientem MCP.

## Nápověda a zdroje

- Použijte [studijní příručku](./study_guide.md) pro přehlednou mapu a doporučené cesty studiem, [slovníček](./00-Introduction/glossary.md) pro neznámé pojmy a [seznam změn](./changelog.md) s aktualizacemi kurikula.
- Připojte se k [Discordu Microsoft Foundry](https://discord.gg/nTYy5BXMWG) a diskutujte o MCP, nebo navštivte [fórum pro vývojáře Microsoft Foundry](https://aka.ms/foundry/forum) a podělte se o připomínky k produktu nebo nahlaste chyby.
- Prozkoumejte [dokumentaci MCP](https://modelcontextprotocol.io/) a [komunitu MCP](https://modelcontextprotocol.io/community/communication).

### Podpora více jazyků

#### Překlady spravované pomocí [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabština](../ar/README.md) | [Bengálština](../bn/README.md) | [Bulharština](../bg/README.md) | [Barmština (Myanmar)](../my/README.md) | [Čínština (zjednodušená)](../zh-CN/README.md) | [Čínština (tradiční, Hongkong)](../zh-HK/README.md) | [Čínština (tradiční, Macao)](../zh-MO/README.md) | [Čínština (tradiční, Tchaj-wan)](../zh-TW/README.md) | [Chorvatština](../hr/README.md) | [Čeština](./README.md) | [Dánština](../da/README.md) | [Nizozemština](../nl/README.md) | [Estonština](../et/README.md) | [Finština](../fi/README.md) | [Francouzština](../fr/README.md) | [Němčina](../de/README.md) | [Řečtina](../el/README.md) | [Hebrejština](../he/README.md) | [Hindština](../hi/README.md) | [Maďarština](../hu/README.md) | [Indonéština](../id/README.md) | [Italština](../it/README.md) | [Japonština](../ja/README.md) | [Kannadština](../kn/README.md) | [Khmerština](../km/README.md) | [Korejština](../ko/README.md) | [Litevština](../lt/README.md) | [Malajština](../ms/README.md) | [Malajálamština](../ml/README.md) | [Maráthština](../mr/README.md) | [Nepálština](../ne/README.md) | [Nigerijský pidžin](../pcm/README.md) | [Norština](../no/README.md) | [Perština (Perština)](../fa/README.md) | [Polština](../pl/README.md) | [Portugalština (Brazílie)](../pt-BR/README.md) | [Portugalština (Portugalsko)](../pt-PT/README.md) | [Paňdžábština (gurmukhí)](../pa/README.md) | [Rumunština](../ro/README.md) | [Ruština](../ru/README.md) | [Srbština (cyrilice)](../sr/README.md) | [Slovenština](../sk/README.md) | [Slovinština](../sl/README.md) | [Španělština](../es/README.md) | [Svahilština](../sw/README.md) | [Švédština](../sv/README.md) | [Tagalština (Filipínština)](../tl/README.md) | [Tamilština](../ta/README.md) | [Telugština](../te/README.md) | [Thajština](../th/README.md) | [Turečtina](../tr/README.md) | [Ukrajinština](../uk/README.md) | [Urdština](../ur/README.md) | [Vietnamština](../vi/README.md)

> **Preferujete klonování lokálně??**
>
> Toto úložiště obsahuje překlady do více než 50 jazyků, což výrazně zvětšuje velikost stahování. Chcete-li klonovat bez překladů, použijte řídké načtení:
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
> Získáte tak vše potřebné k absolvování kurzu a stahování bude mnohem rychlejší.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Přispívání vzdělávací komunitě

Toto kurikulum se díky příspěvkům studentů, jako jste vy, neustále zlepšuje! Ať už opravíte překlep, navrhnete srozumitelnější vysvětlení nebo přidáte nový příklad, vaše příspěvky pomáhají uspět dalším začátečníkům.

Poděkování Microsoft Valued Professional [Shivamu Goyalovi](https://www.linkedin.com/in/shivam2003/) za příspěvek s ukázkami kódu.

Proces přispívání je navržen tak, aby byl vstřícný a podporující. Většina příspěvků vyžaduje uzavření licenční smlouvy přispěvatele (CLA), ale automatizované nástroje vás celým procesem hladce provedou.

## 📜 Vzdělávání s otevřeným zdrojovým kódem

Celé toto kurikulum je k dispozici pod licencí MIT [LICENCE](../../LICENSE), což znamená, že jej můžete volně používat, upravovat a sdílet. Tím podporujete naše poslání zpřístupnit znalosti o MCP vývojářům po celém světě.
## 🤝 Pokyny pro přispívání

Tento projekt vítá příspěvky a návrhy. Většina příspěvků vyžaduje, abyste souhlasili s
Licenční smlouvou přispěvatele (CLA) a prohlásili, že máte právo nám udělit a skutečně udělujete
práva k použití vašeho příspěvku. Podrobnosti najdete na stránce <https://cla.opensource.microsoft.com>.

Když odešlete žádost o začlenění změn, bot CLA automaticky zjistí, zda musíte poskytnout
CLA, a příslušným způsobem žádost označí (například kontrolou stavu nebo komentářem). Jednoduše postupujte podle pokynů
bota. Tento krok stačí provést pouze jednou pro všechna úložiště, která používají naši CLA.

Tento projekt přijal [kodex chování pro open source od Microsoftu](https://opensource.microsoft.com/codeofconduct/).
Další informace najdete v [často kladených otázkách ke kodexu chování](https://opensource.microsoft.com/codeofconduct/faq/) nebo
napište na [opencode@microsoft.com](mailto:opencode@microsoft.com) s případnými dalšími dotazy nebo připomínkami.

---

*Jste připraveni vydat se na cestu s MCP? Začněte modulem [00 – Úvod do MCP](./00-Introduction/README.md) a udělejte první kroky do světa vývoje s protokolem Model Context Protocol!*



## 🎒 Další kurzy
Náš tým připravuje i další kurzy! Podívejte se na:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pro začátečníky](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pro začátečníky](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pro začátečníky](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD pro začátečníky](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI pro začátečníky](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pro začátečníky](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI agenti pro začátečníky](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série o generativní AI
[![Generativní AI pro začátečníky](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativní AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativní AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativní AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Základní vzdělávání
[![Strojové učení pro začátečníky](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datová věda pro začátečníky](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI pro začátečníky](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kybernetická bezpečnost pro začátečníky](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Vývoj webu pro začátečníky](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Internet věcí pro začátečníky](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Vývoj XR pro začátečníky](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série o Copilotu
[![Copilot pro párové programování s AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pro C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Dobrodružství s Copilotem](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->