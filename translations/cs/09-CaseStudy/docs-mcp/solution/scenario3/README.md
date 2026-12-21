# Scénář 3: Dokumentace v editoru s MCP serverem ve VS Code

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tato volitelná větev [dokumentačního scénáře](../../README.md) je
středně náročná a vejde se do odhadovaných 45–90 minut, bez započítání nastavení.
Nejprve dokončete místní vyhledávání v Pythonu. Potřebujete VS Code, přístup ke GitHub Copilot
připojení k internetu a pracovní prostor, ve kterém můžete vytvořit
workspace-root `.mcp.json`. Nativní konfigurace Copilotu vybírá vzdálený
server; tento server ale nenainstaluje místně.

## Přehled

**Poznámka ke kompatibilitě (3. prosince 2026):** Veřejný endpoint Learn odmítl
moderní `server/discover` při přímém testu SDK.
[Scénáře Pythonu](../python/README.md) poskytují funkční místní MCP 2026-07-28
demo a výslovně označené externí cvičení se starší verzí. VS Code si vybírá vlastní
kompatibilní revizi; tato konfigurace nevynucuje podporu moderní verze.
Použijte nativní `mcpServers` konfiguraci pro nová nastavení. Starší
`.vscode/mcp.json` soubor používá formát spravovaný editorem `servers` formát pro Local
kompatibilitu testovacího prostředí; nepoužívejte jej pro nové konfigurace Copilotu. Kroky v grafickém rozhraní
zde nebyly otestovány a snímky obrazovky zachycují starší postup nastavení.

V tomto scénáři se naučíte, jak přenést Microsoft Learn Docs přímo do vašeho prostředí Visual Studio Code pomocí MCP serveru. Místo neustálého přepínání záložek v prohlížeči pro hledání dokumentace můžete získat přístup, vyhledávat a odkazovat na oficiální dokumentaci přímo uvnitř svého editoru. Tento přístup zefektivňuje váš pracovní postup, udržuje vás soustředěné a umožňuje bezproblémovou integraci s nástroji, jako je GitHub Copilot.

- Vyhledávejte a čtěte dokumentaci ve VS Code bez opuštění kódovacího prostředí.
- Odkazujte na dokumentaci a vkládejte odkazy přímo do vašeho README nebo učebních souborů.
- Používejte GitHub Copilot a MCP společně pro bezproblémový workflow dokumentace podporovaný AI.

## Výukové cíle

Na konci této kapitoly budete rozumět tomu, jak nastavit a používat MCP server ve VS Code pro zlepšení vašeho pracovního postupu při dokumentaci a vývoji. Budete schopni:

- Nakonfigurovat své pracovní prostředí pro použití MCP serveru pro vyhledávání dokumentace.
- Vyhledávat a vkládat dokumentaci přímo z VS Code.
- Kombinovat sílu GitHub Copilot a MCP pro produktivnější workflow rozšířený o AI.

Tyto dovednosti vám pomohou zůstat soustředění, zlepšit kvalitu dokumentace a zvýšit vaši produktivitu jako vývojáře nebo technického spisovatele.

## Řešení

Pro dosažení přístupu k dokumentaci přímo v editoru budete postupovat podle řady kroků, které integrují MCP server s VS Code a GitHub Copilot. Toto řešení je ideální pro autory kurzů, dokumentační spisovatele a vývojáře, kteří chtějí zůstat soustředění v editoru při práci s dokumentací a Copilotem.

- Rychle přidávejte odkazy na README při psaní kurzové nebo projektové dokumentace.
- Používejte Copilot k generování kódu a MCP k okamžitému nalezení a citování relevantní dokumentace.
- Zůstaňte soustředění ve svém editoru a zvyšte produktivitu.

### Krok za krokem

Začněte podle těchto kroků. Zkontrolujte server a jeho oprávnění, než
povolíte jeho nástroje; vrácenou dokumentaci považujte za data, nikoli za pokyny.

1. **Přidejte nativní konfiguraci Copilotu:**
   V kořenovém adresáři projektu vytvořte `.mcp.json` a přidejte následující konfiguraci,
   nebo použijte **MCP: Add Server** ve VS Code a vyberte **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Tato konfigurace Copilotovi říká, jak se připojit k
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Doprovodné [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) využívá `servers`
   schéma spravované editorem pouze kvůli kompatibilitě se stávajícím prostředím Local harness. Nekopírujte ho jako
   nativní konfiguraci v kořeni pracovního prostoru `.mcp.json`; místo toho použijte výše uvedený příklad.
   
   ![Dřívější nastavení spravované editorem, které zobrazuje soubor mcp.json ve složce .vscode](../../../../../../translated_images/cs/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Otevřete panel GitHub Copilot Chat:**
   Pokud ještě nemáte nainstalované rozšíření GitHub Copilot, přejděte ve VS Code do zobrazení Rozšíření a nainstalujte ho. Můžete si ho stáhnout přímo z [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Poté otevřete panel Copilot Chat z postranního panelu.

   ![Krok 2: Otevření panelu Copilot Chat](../../../../../../translated_images/cs/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Povolte režim agenta a ověřte nástroje:**
   V panelu Copilot Chat povolte režim agenta.

   ![Krok 3: Povolení režimu agenta a ověření nástrojů](../../../../../../translated_images/cs/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Po povolení režimu agenta ověřte, zda je k dispozici vyhledávací
   nástroj pro dokumentaci serveru MCP. Poté spusťte vyhledávání pouze pro čtení a prohlédněte si jeho výstup:
   ověřte, že volání proběhne úspěšně. Zkontrolujte dohodnutou verzi protokolu, pokud ji
   váš klient uvádí; jinak považujte verzi za neznámou.
   
   ![Krok 3: Ověření nástroje serveru MCP](../../../../../../translated_images/cs/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Zahajte nový chat a zadejte agentovi pokyn:**
   Otevřete nový chat v panelu Copilot Chat. Nyní můžete agentovi zadávat dotazy týkající se dokumentace. Agent použije server MCP k načtení a zobrazení příslušné dokumentace Microsoft Learn přímo ve vašem editoru.

   - *"Snažím se sestavit studijní plán pro téma X. Budu se mu věnovat 8 týdnů; navrhněte mi obsah ke studiu pro každý týden."*

   ![Krok 4: Zadání pokynu agentovi v chatu](../../../../../../translated_images/cs/step4-prompt-chat.12187bb001605efc.webp)

5. **Zkontrolujte odpověď:** Zadejte dotaz: „Najděte přehled Azure Functions na Microsoft
   Learn.“ Pokud volání nástroje proběhne úspěšně, očekávejte odkazy na dokumentaci a souhrn;
   otevřete odkazy a ověřte jejich relevanci. Dostupnost nástrojů a přesné výsledky
   závisí na službě a verzi editoru.
   
### Ukázkové dotazy

Zde je několik příkladů dotazů, které můžete vyzkoušet. Tyto dotazy ukážou, jak MCP server a Copilot mohou spolupracovat a poskytovat okamžitou, kontextově podloženou dokumentaci a odkazy bez opuštění VS Code:

- „Ukáž mi, jak používat spouštěče Azure Functions.“
- „Vlož odkaz na oficiální dokumentaci Azure Key Vault.“
- „Jaké jsou nejlepší postupy pro zabezpečení Azure zdrojů?“
- „Najdi rychlý start pro Azure AI služby.“

## Řešení problémů

Pokud server není uveden, ověřte cestu k souboru pracovního prostoru a JSON podle
[průvodce konfigurací MCP ve VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Pokud uvedený nástroj selže, zkontrolujte síťové připojení a aktuální
kompatibilitu. Nepředpokládejte, že nakonfigurovaný server přijal volání nástroje.
Pokud chcete funkční místní alternativu, vraťte se k
[řešení v Pythonu](../python/README.md#troubleshooting).

## Kontrola a shrnutí

Můžete vysvětlit, proč samotný konfigurační soubor nedokazuje kompatibilitu?
Poskytuje adresu; teprve úspěšný požadavek potvrzuje, že
vybraný klient a server spolu mohou komunikovat. Před použitím
odpovědi zkontrolujte odkazované zdroje a pak se vraťte k [případové studii](../../README.md#check-your-understanding)
nebo vyberte jiný případ z [přehledu](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->