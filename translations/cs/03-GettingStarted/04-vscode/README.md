# Použití serveru z režimu agenta GitHub Copilot

Tato lekce odpovídá [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začátečník. **Odhadovaná doba:** 45–90 minut bez času na nastavení.
**Předpoklad:** [Vytvoření klienta](../02-client/README.md), místní server MCP,
Visual Studio Code a rozšíření GitHub Copilot.
Cvičení používá Node.js 26.14.0 LTS a úplný klon repozitáře.

**Průvodce:** [Předchozí: Klient s LLM](../03-llm-client/README.md) |
[Další: Přenos stdio](../05-stdio-server/README.md).

Visual Studio Code s GitHub Copilot je hostitel MCP. Hostitel vytváří
klienta MCP pro každý server, čímž zpřístupňuje nástroje daného serveru ve vašem
editoru. Například server MCP pro GitHub vám umožní pracovat s GitHubem prostřednictvím
zadání namísto ručního psaní každého příkazu v terminálu.

## Přehled

Tato lekce popisuje, jak připojit server MCP k relaci Copilotu ve
Visual Studio Code.

## Cíle výuky

Na konci této lekce budete umět:

- Používat server MCP prostřednictvím Visual Studio Code.
- Spouštět funkce, jako jsou nástroje, prostřednictvím GitHub Copilotu.
- Nakonfigurovat Visual Studio Code tak, aby našel váš server MCP a umožnil jeho správu.

## Použití

Pomocí rozhraní VS Code přidejte server do relace Copilotu. Než server spustíte, zkontrolujte jeho
příkaz a oprávnění.

### Příklady dřívějšího rozhraní

Tyto snímky obrazovky znázorňují dřívější rozhraní. U relací Copilotu postupujte podle aktuálních kroků
níže.

![Dřívější nabídka režimu chatu s vybraným Agentem.](../../../../translated_images/cs/chat-mode-agent.729a22473f822216.webp)
![Dřívější výběr nástrojů se seznamem nástrojů serverů fetch a memory.](../../../../translated_images/cs/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Dřívější seznam serverů se zastavenými servery fetch a memory.](../../../../translated_images/cs/mcp-list-servers.fce89eefe3f30032.webp)

V dalších částech si podrobněji vysvětlíme, jak používat vizuální rozhraní.

## Postup

Zde je stručný přehled potřebného postupu:

- Nakonfigurujte soubor, aby našel náš server MCP.
- Spusťte/Připojte se
- k danému serveru, aby vypsal své schopnosti.

Používejte tyto schopnosti prostřednictvím rozhraní GitHub Copilot Chat.

## Výborně, teď když rozumíme postupu, vyzkoušejme si v rámci cvičení použití serveru MCP prostřednictvím Visual Studio Code.

Cvičení: Použití serveru

### V tomto cvičení nakonfigurujeme Visual Studio Code tak, aby našel váš server MCP a bylo možné ho používat z rozhraní GitHub Copilot Chat.

-1- Sestavení serveru
[Tento příklad předpokládá, že jste otevřeli tento repozitář ve VS Code, a začíná](../01-first-server/solution/typescript/README.md).
prvním serverem v TypeScriptu

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### Nejprve tento server sestavte v jeho vlastní složce projektu:

1. V relaci chatu VS Code vyberte **Copilot** jako cíl relace.
1. Otevřete paletu příkazů, spusťte příkaz **MCP: Add Server**, a vyberte možnost **Command
   (stdio)**.
1. Zadejte `node` a poté absolutní cestu k sestavenému
   `01-first-server/solution/typescript/build/index.js` souboru ve vašem klonu repozitáře.
   Pokud cesta obsahuje mezery, uzavřete ji do uvozovek.
1. Pojmenujte server `hello-mcp`a vyberte možnost **Global** > **Copilot Global**.
   Před potvrzením zkontrolujte výzvu k potvrzení důvěryhodnosti serveru.

Průvodce nastavením používá nativní konfiguraci Copilotu. Starší
`.vscode/mcp.json` `servers` formát spravuje editor a patří k
zastaralému místnímu prostředí; způsobilé stávající položky lze předat dál, ale
neměly by se používat jako výchozí nastavení pro novou konfiguraci Copilotu. Viz
[referenční příručka ke konfiguraci](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pro sdílení v pracovním prostoru a kompatibilitu.

### -2- Přidání serveru do Copilotu

1. V relaci chatu požádejte Copilot, aby použil nástroj `hello-mcp` addition a sečetl 22 a 1.
1. V případě výzvy zkontrolujte volání nástroje a schvalte ho. Prohlédněte si podrobnosti volání nástroje
   a ověřte, že byl použit nástroj `add` a vrátil hodnotu 23.

Pokud se server nespustí, zkontrolujte absolutní cestu a ověřte, že `node` je v
proměnné PATH, a prohlédněte si výstup serveru pomocí příkazu **MCP: List Servers**. Další
nápovědu najdete v části [Řešení problémů s MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Úkol

Přidejte server do Copilotu, zavolejte jeho nástroj `add` a prohlédněte si výsledek.
Poté server zakažte, až ho nebudete potřebovat.

## Řešení

[Řešení](./solution/README.md)

## Klíčová shrnutí

Klíčová shrnutí z této kapitoly:

- Visual Studio Code s GitHub Copilotem je hostitel, který vytváří klienta pro
  každý server MCP, ke kterému se připojí.
- Se servery komunikujete prostřednictvím rozhraní GitHub Copilot Chat.
- Nativní konfigurace Copilotu se liší od staršího formátu spravovaného editorem.
  Do sdílených konfiguračních souborů nevkládejte klíče API.

## Ověřte své znalosti

Proč kontrolovat volání nástroje i odpověď chatu? Podrobnosti volání nástroje
ukazují, který nástroj MCP byl vyvolán a co vrátil.

## Ukázky

- [Kalkulačka v jazyce Java](../samples/java/calculator/README.md)
- [Kalkulačka v jazyce .NET](../samples/csharp/README.md)
- [Kalkulačka v jazyce JavaScript](../samples/javascript/README.md)
- [Kalkulačka v jazyce TypeScript](../samples/typescript/README.md)
- [Kalkulačka v jazyce Python](../samples/python/README.md)

## Další zdroje

- [Dokumentace Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Co dál

- Další: [Vytvoření serveru stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->