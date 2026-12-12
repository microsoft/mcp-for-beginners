# Začíname

Táto lekcia vychádza zo špecifikácie [špecifikácia MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Vytvorte svoj prvý server MCP](../../../translated_images/sk/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Kliknutím na obrázok vyššie zobrazíte video k tejto lekcii)_

## Vaša vzdelávacia cesta

Najprv si prejdite [základné koncepty](../01-CoreConcepts/README.md). Potom postupujte podľa týchto
lekcií v uvedenom poradí. A **server** sprístupňuje nástroje alebo údaje; **klient** sa k nemu pripája
. Veľký jazykový model (LLM) nie je pri prvých dvoch lekciách potrebný.
Stdio označuje štandardný vstup a výstup: prúdy, ktoré hostiteľ používa na výmenu
správ s lokálnym procesom servera.

1. [Vytvorte svoj prvý server](01-first-server/README.md).
2. [Vytvorte klienta](02-client/README.md).
3. [Pridajte do klienta LLM](03-llm-client/README.md).
4. [Používajte server vo Visual Studio Code](04-vscode/README.md).
5. [Používajte lokálny prenos stdio](05-stdio-server/README.md).
6. [Používajte Streamable HTTP](06-http-streaming/README.md).
7. [Skontrolujte a ladte server](13-mcp-inspector/README.md).

Ďalej si preštudujte [zabezpečenie MCP](../02-Security/README.md), potom
[jednoduché overovanie](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)a
[zabezpečenie Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Vráťte sa sem k [testovaniu](08-testing/README.md) a
[nasadeniu](09-deployment/README.md), potom pokračujte k
[praktickej implementácii](../04-PracticalImplementation/README.md).

### Voliteľné témy

Preskúmajte [Microsoft Foundry Toolkit](07-aitk/README.md) alebo
[iné hostiteľské aplikácie MCP](12-mcp-hosts/README.md) po tom, ako spustíte lokálny server.
Po absolvovaní základnej cesty vyskúšajte [pokročilé používanie servera](10-advanced/README.md),
[bezstavové požiadavky a explicitné identifikátory](17-stateless-core/README.md),
[viackolovú interakciu so vstupom používateľa](18-multi-round-trip/README.md) (vrátane
režimu URL: položte otázku v prehliadači bez sprístupnenia prihlasovacích údajov),
[odberov a udalostí zmien](19-subscriptions/README.md),
[migrácie novembrového peeru a overenia, ktorý protokol sa použil](20-migrate-legacy-peer/README.md)alebo
[aplikácie MCP](15-mcp-apps/README.md). Tieto témy presahujú rámec začiatočníckej cesty.

Samostatné ukážky Sampling boli odstránené. Pozrite si
[kam sa presunula lekcia 3.14](14-sampling/README.md): opýtajte sa používateľa v lekcii 3.18 alebo zavolajte
model priamo v lekcii 5.6.

**Voliteľné – vyžaduje cloud:** [Čo je Foundry Toolbox?](16-foundry-toolbox/README.md)
uvádza nástroje v nástroji Microsoft Foundry toolbox. Vyžaduje platené prostriedky Azure (platené prostriedky)
a nie je súčasťou bezplatnej začiatočníckej cesty.

Model Context Protocol (MCP) je otvorený protokol, ktorý štandardizuje spôsob, akým aplikácie poskytujú kontext LLM. Predstavte si MCP ako port USB-C pre aplikácie umelej inteligencie – poskytuje štandardizovaný spôsob pripájania modelov umelej inteligencie k rôznym zdrojom údajov a nástrojom.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Pripraviť vývojové prostredia pre MCP v jazykoch C#, Java, Python, TypeScript a JavaScript
- Vytvárať a nasadzovať základné servery MCP s vlastnými funkciami (zdrojmi, výzvami a nástrojmi)
- Vytvárať hostiteľské aplikácie, ktoré sa pripájajú k serverom MCP
- Testovať a ladiť implementácie MCP
- Rozumieť bežným problémom pri nastavovaní a ich riešeniam
- Pripájať implementácie MCP k obľúbeným službám LLM

## Nastavenie prostredia MCP

Skôr než začnete pracovať s MCP, je dôležité pripraviť vývojové prostredie a porozumieť základnému postupu. Táto časť vás prevedie úvodnými krokmi nastavenia, aby ste mohli s MCP začať bez problémov.

### Predpoklady

Skôr než sa pustíte do vývoja s MCP, uistite sa, že máte:

- **Vývojové prostredie**: pre zvolený jazyk (C#, Java, Python, TypeScript alebo JavaScript)
- **IDE/editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm alebo akýkoľvek moderný editor kódu
- **Správcovia balíkov**: NuGet, Maven/Gradle, pip alebo npm/yarn
- **Kľúče API**: Len pre príklady, ktoré volajú externú službu umelej inteligencie; prvý
  lokálny server a klient ich nepotrebujú. Neuchovávajte kľúče v správe zdrojového kódu.


### Oficiálne súpravy SDK

V nasledujúcich kapitolách uvidíte riešenia vytvorené pomocou jazykov Python, TypeScript,
Java a .NET. Tu sú oficiálne súpravy SDK.

Podpora MCP v súpravách SDK `2026-07-28` sa zavádza samostatne pre každý jazyk.
Pred spustením príkladu skontrolujte jeho verziu balíka a poznámky k vydaniu SDK
a zistite, ktoré revízie protokolu podporuje. Pozrite si
[oficiálny zoznam súprav SDK](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Vyvíjaná v spolupráci so spoločnosťou Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Vyvíjaná v spolupráci so Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Oficiálna implementácia pre TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Oficiálna implementácia pre Python (`MCPServer`, predtým nazývaná `FastMCP` pred SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Oficiálna implementácia pre Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Vyvíjaná v spolupráci so spoločnosťou Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Oficiálna implementácia pre Rust
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - Oficiálna implementácia pre Go

## Overte si, čo ste sa naučili

1. Aký je rozdiel medzi klientom MCP a serverom MCP?
2. Ktorý prenos spúšťa lokálny server ako podproces?
3. Čo by ste si mali preštudovať pred sprístupnením servera ďalším používateľom?

Klient MCP sa pripája k serveru, ktorý sprístupňuje možnosti, napríklad nástroje.
Prenos stdio používa lokálny podproces. Pred
sprístupnením servera ostatným si preštudujte časť o zabezpečení.

## Kľúčové poznatky

- Nastavenie vývojového prostredia MCP je jednoduché vďaka súpravám SDK špecifickým pre jednotlivé jazyky
- Vytváranie serverov MCP zahŕňa vytváranie a registráciu nástrojov s jasne definovanými schémami
- Klienti MCP sa pripájajú k serverom a modelom, aby využívali rozšírené možnosti
- Testovanie a ladenie sú nevyhnutné na zaistenie spoľahlivosti implementácií MCP
- Možnosti nasadenia siahajú od lokálneho vývoja až po cloudové riešenia

## Precvičovanie

Máme súbor ukážok, ktoré dopĺňajú cvičenia v kapitolách tejto časti. Okrem toho má každá kapitola aj vlastné cvičenia a zadania

- [Kalkulačka v Jave](./samples/java/calculator/README.md)
- [Kalkulačka v .NET](./samples/csharp/README.md)
- [Kalkulačka v JavaScripte](./samples/javascript/README.md)
- [Kalkulačka v TypeScripte](./samples/typescript/README.md)
- [Kalkulačka v Pythone](./samples/python/README.md)

## Ďalšie zdroje

- [Vytváranie agentov pomocou Model Context Protocol v Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Čo ďalej

Začnite prvou lekciou: [Vytvorenie prvého servera MCP](01-first-server/README.md)

Po Inspector pokračujte časťami o zabezpečení a testovaní vo svojej
[vzdelávacej ceste](#your-learning-path) až potom pokračujte k modulu 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->