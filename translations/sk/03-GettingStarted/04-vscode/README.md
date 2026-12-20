# Používanie servera z GitHub Copilot v režime Agent

Táto lekcia vychádza z [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník. **Odhadovaný čas:** 45 – 90 minút bez času na nastavenie.
**Predpoklad:** [Vytvorenie klienta](../02-client/README.md), lokálny server MCP
a Visual Studio Code s rozšírením GitHub Copilot.
Cvičenie používa Node.js 26.14.0 LTS a úplný klon repozitára.

**Postup:** [Predchádzajúca lekcia: Klient s LLM](../03-llm-client/README.md) |
[Nasledujúca lekcia: Prenos stdio](../05-stdio-server/README.md).

Visual Studio Code s GitHub Copilotom je hostiteľom MCP. Hostiteľ vytvára
klienta MCP pre každý server, čím sprístupňuje nástroje daného servera vo vašom
editore. Server GitHub MCP vám napríklad umožňuje pracovať s GitHubom pomocou
zadaní namiesto ručného zadávania každého príkazu v termináli.

## Prehľad

V tejto lekcii sa dozviete, ako pripojiť server MCP k relácii Copilotu vo
Visual Studio Code.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Používať server MCP prostredníctvom Visual Studio Code.
- Spúšťať možnosti, ako sú nástroje, prostredníctvom GitHub Copilotu.
- Nakonfigurovať Visual Studio Code tak, aby našiel a spravoval váš server MCP.

## Používanie

Pomocou rozhrania VS Code pridajte server do relácie Copilotu. Pred spustením si
prezrite príkaz a oprávnenia servera.

### Staršie ukážky rozhrania

Tieto snímky obrazovky znázorňujú staršie rozhranie. Pri reláciách Copilotu
postupujte podľa aktuálnych krokov uvedených nižšie.

![Staršia ponuka režimov chatu s vybratým režimom Agent.](../../../../translated_images/sk/chat-mode-agent.729a22473f822216.webp)
![Starší výber nástrojov so zoznamom nástrojov serverov fetch a memory.](../../../../translated_images/sk/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Starší zoznam serverov so zastavenými servermi fetch a memory.](../../../../translated_images/sk/mcp-list-servers.fce89eefe3f30032.webp)

V nasledujúcich častiach si podrobnejšie vysvetlíme, ako používame vizuálne rozhranie.

## Postup

Tu je všeobecný postup, ktorým sa treba riadiť:

- Nakonfigurujte súbor na vyhľadanie servera MCP.
- Spustite/a pripojte sa k danému serveru, aby vypísal svoje možnosti.
- Používajte tieto možnosti prostredníctvom rozhrania GitHub Copilot Chat.

Teraz, keď už rozumieme postupu, vyskúšajme si v cvičení používanie servera MCP prostredníctvom Visual Studio Code.

## Cvičenie: Používanie servera

V tomto cvičení nakonfigurujeme Visual Studio Code tak, aby našlo váš server MCP a umožnilo jeho používanie v rozhraní GitHub Copilot Chat.

### -1- Zostavenie servera

Tento príklad predpokladá, že ste otvorili tento repozitár vo VS Code, a začína
[prvým serverom v TypeScripte](../01-first-server/solution/typescript/README.md).
Najprv zostavte server v jeho vlastnom priečinku projektu:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Pridanie servera do Copilotu

1. V relácii chatu vo VS Code vyberte **Copilot** ako cieľ relácie.
1. Otvorte paletu príkazov, spustite príkaz **MCP: Add Server**, a vyberte možnosť **Command
   (stdio)**.
1. Zadajte `node` a potom absolútnu cestu k zostavenému
   `01-first-server/solution/typescript/build/index.js` súboru vo vašej pracovnej kópii.
   Ak cesta obsahuje medzery, vložte ju do úvodzoviek.
1. Pomenujte server `hello-mcp`, a vyberte možnosť **Global** > **Copilot Global**.
   Pred prijatím si prečítajte výzvu na potvrdenie dôveryhodnosti servera.

Riadené nastavenie používa natívnu konfiguráciu Copilotu. Starší
`.vscode/mcp.json` `servers` formát spravuje editor a patrí do
zastaraného lokálneho nástroja harness; podporované existujúce položky možno
preposlať, no pri novom nastavení Copilotu by sa nemali používať ako predvolená možnosť. Pozrite si
[referenčnú príručku ku konfigurácii](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
o zdieľaní v pracovnom priestore a kompatibilite.

### -3- Spustenie nástroja

1. Požiadajte Copilot, aby použil nástroj `hello-mcp` addition na sčítanie čísel 22 a 1.
1. Ak sa zobrazí výzva, skontrolujte a schváľte volanie nástroja. V podrobnostiach
   volania overte, že bol použitý nástroj `add` a že vrátil hodnotu 23.

Ak sa server nespustí, skontrolujte absolútnu cestu a overte, či `node` sa nachádza v
PATH, a prezrite si výstup servera pomocou príkazu **MCP: List Servers**. Ďalšiu
pomoc nájdete v téme [Riešenie problémov s MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Zadanie

Pridajte server do Copilotu, zavolajte jeho nástroj `add` a prezrite si výsledok.
Keď server už nebudete potrebovať, vypnite ho.

## Riešenie

[Riešenie](./solution/README.md)

## Kľúčové poznatky

Z tejto kapitoly vyplývajú tieto poznatky:

- Visual Studio Code s GitHub Copilotom je hostiteľ, ktorý vytvára klienta pre
  každý server MCP, ku ktorému sa pripojí.
- So servermi pracujete prostredníctvom rozhrania GitHub Copilot Chat.
- Natívna konfigurácia Copilotu sa líši od staršieho formátu spravovaného editorom.
  Do zdieľaných konfiguračných súborov nevkladajte kľúče API.

## Overte si svoje vedomosti

Prečo treba skontrolovať volanie nástroja aj odpoveď v chate? Podrobnosti volania
ukazujú, ktorý nástroj MCP sa vyvolal a čo vrátil.

## Ukážky

- [Kalkulačka v Jave](../samples/java/calculator/README.md)
- [Kalkulačka v .NET](../samples/csharp/README.md)
- [Kalkulačka v JavaScripte](../samples/javascript/README.md)
- [Kalkulačka v TypeScripte](../samples/typescript/README.md)
- [Kalkulačka v Pythone](../samples/python/README.md)

## Ďalšie zdroje

- [Dokumentácia Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Čo ďalej

- Nasledujúca lekcia: [Vytvorenie servera stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->