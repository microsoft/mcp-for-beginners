# Používanie servera v režime agenta GitHub Copilot

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník. **Odhadovaný čas:** 45 – 90 minút bez započítania prípravy.
**Predpoklady:** [Vytvorenie klienta](../02-client/README.md), lokálny MCP
server, Visual Studio Code a rozšírenie GitHub Copilot.
Cvičenie používa Node.js 26.14.0 LTS a úplnú kópiu repozitára.

**Postup lekciami:** [Predchádzajúce: Klient s LLM](../03-llm-client/README.md) |
[Nasledujúce: Prenos stdio](../05-stdio-server/README.md).

Visual Studio Code s GitHub Copilot je hostiteľ MCP. Hostiteľ vytvára
klienta MCP pre každý server a sprístupňuje jeho nástroje vo vašom
editore. Server GitHub MCP vám napríklad môže umožniť pracovať s GitHubom prostredníctvom
príkazov namiesto zadávania každého príkazu do terminálu.

## Prehľad

Táto lekcia sa venuje tomu, ako pripojiť server MCP k relácii Copilot vo
Visual Studio Code.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Používať server MCP prostredníctvom Visual Studio Code.
- Spúšťať funkcie, ako sú nástroje, prostredníctvom GitHub Copilot.
- Nakonfigurovať Visual Studio Code tak, aby našiel a spravoval váš server MCP.

## Používanie

Pomocou rozhrania VS Code pridajte server do relácie Copilot. Pred spustením si
prezrite príkaz a povolenia servera.

### Staršie príklady rozhrania

Tieto snímky obrazovky znázorňujú staršie rozhranie. Pri práci s reláciami Copilot
postupujte podľa aktuálnych krokov nižšie.

![Staršia ponuka režimu chatu s vybratým režimom Agent.](../../../../translated_images/sk/chat-mode-agent.729a22473f822216.webp)
![Starší výber nástrojov so zoznamom nástrojov serverov fetch a memory.](../../../../translated_images/sk/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Starší zoznam serverov zobrazujúci zastavené servery fetch a memory.](../../../../translated_images/sk/mcp-list-servers.fce89eefe3f30032.webp)

V nasledujúcich častiach si povieme viac o používaní vizuálneho rozhrania.

## Postup

Tu je všeobecný prehľad postupu:

- Nakonfigurujte súbor na vyhľadanie nášho servera MCP.
- Spustite/pripojenie k danému serveru, aby sa zobrazili jeho funkcie.
- Používajte tieto funkcie prostredníctvom rozhrania GitHub Copilot Chat.

Teraz, keď rozumieme postupu, vyskúšajme si v cvičení používanie servera MCP prostredníctvom Visual Studio Code.

## Cvičenie: Používanie servera

V tomto cvičení nakonfigurujeme Visual Studio Code tak, aby našiel váš server MCP a umožnil jeho používanie prostredníctvom rozhrania GitHub Copilot Chat.

### -1- Zostavenie servera

Tento príklad predpokladá, že ste otvorili tento repozitár vo VS Code. Začnite
[prvým serverom TypeScript](../01-first-server/solution/typescript/README.md).
Najprv zostavte server v jeho vlastnom priečinku projektu:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Pridanie servera do Copilot

1. V relácii chatu vo VS Code vyberte **Copilot** ako cieľ relácie.
1. Otvorte paletu príkazov, spustite príkaz **MCP: Add Server**, a vyberte možnosť **Príkaz
   (stdio)**.
1. Zadajte `node` a za ním absolútnu cestu k zostavenému
   `01-first-server/solution/typescript/build/index.js` súboru vo vašej pracovnej kópii.
   Ak cesta obsahuje medzery, uzavrite ju do úvodzoviek.
1. Pomenujte server `hello-mcp`a vyberte **Globálne** > **Globálne pre Copilot**.
   Pred potvrdením si prezrite výzvu na potvrdenie dôveryhodnosti servera.

Sprievodca nastavením používa natívnu konfiguráciu Copilot. Starší
`.vscode/mcp.json` `servers` formát spravuje editor a patrí k
zastaranému lokálnemu prostrediu; vhodné existujúce položky možno preposlať, ale
nemali by sa používať ako predvolené nastavenie novej konfigurácie Copilot. Pozrite si
[referenčnú príručku ku konfigurácii](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
týkajúcu sa zdieľania v pracovnom priestore a kompatibility.

### -3- Spustenie nástroja

1. Požiadajte Copilot, aby použil `hello-mcp` nástroj addition na sčítanie čísel 22 a 1.
1. V prípade výzvy skontrolujte volanie nástroja a schváľte ho. V podrobnostiach volania
   overte, že sa použil nástroj `add` a vrátil výsledok 23.

Ak sa server nespustí, skontrolujte absolútnu cestu a overte, či sa `node` nachádza v
premennej PATH. Výstup servera si prezrite prostredníctvom príkazu **MCP: List Servers**. Ak potrebujete
ďalšiu pomoc, pozrite si [riešenie problémov s MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Zadanie

Pridajte server do Copilot, zavolajte jeho `add` nástroj a skontrolujte výsledok.
Keď server už nebudete potrebovať, vypnite ho.

## Riešenie

[Riešenie](./solution/README.md)

## Kľúčové poznatky

Z tejto kapitoly vyplývajú tieto poznatky:

- Visual Studio Code s GitHub Copilot je hostiteľ, ktorý vytvára klienta pre
  každý server MCP, ku ktorému sa pripojí.
- So servermi komunikujete prostredníctvom rozhrania GitHub Copilot Chat.
- Natívna konfigurácia Copilot sa líši od staršieho formátu spravovaného editorom.
  Do zdieľaných konfiguračných súborov nevkladajte kľúče API.

## Overte si svoje porozumenie

Prečo treba skontrolovať volanie nástroja aj odpoveď v chate? Podrobnosti o volaní nástroja
zobrazujú, ktorý nástroj MCP sa vyvolal a čo vrátil.

## Ukážky

- [Kalkulačka v jazyku Java](../samples/java/calculator/README.md)
- [.NET kalkulačka](../samples/csharp/README.md)
- [Kalkulačka v jazyku JavaScript](../samples/javascript/README.md)
- [Kalkulačka v jazyku TypeScript](../samples/typescript/README.md)
- [Kalkulačka v jazyku Python](../samples/python/README.md)

## Ďalšie zdroje

- [Dokumentácia Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Čo ďalej

- Nasledujúce: [Vytvorenie servera stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->