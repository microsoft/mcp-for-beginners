# Scenár 3: Dokumentácia v editore s MCP serverom vo VS Code

Táto lekcia sa zameriava na [Špecifikácia MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto voliteľná vetva dokumentačného prípadu [dokumentácie](../../README.md) je
stredne náročná a zodpovedá odhadovanému času 45–90 minút bez započítania nastavenia.
Najprv dokončite lokálne vyhľadávanie v Pythone. Potrebujete VS Code, prístup k službe GitHub Copilot
a internetové pripojenie a pracovný priestor, v ktorom môžete vytvoriť
workspace-root `.mcp.json`. Natívna konfigurácia Copilota vyberá vzdialený
server; tento server však lokálne nenainštaluje.

## Prehľad

**Poznámka o kompatibilite (3. decembra 2026):** Verejný koncový bod Learn odmietol
moderné `server/discover` pri priamej kontrole SDK. Scenáre
[Scenáre v Pythone](../python/README.md) poskytujú funkčnú lokálnu ukážku MCP 2026-07-28
a výslovne označené externé zastarané cvičenie. VS Code si vyberá vlastnú kompatibilnú revíziu; táto konfigurácia nevynucuje podporu moderných funkcií.
Použite natívnu konfiguráciu Copilota pre nové nastavenia. Starší
Použite natívnu `mcpServers` konfiguráciu Copilota pre nové nastavenia. Starší
`.vscode/mcp.json` súbor používa editorom spravovaný `servers` formát na zabezpečenie kompatibility s Local
harnessom; nepoužívajte ho v nových konfiguráciách Copilota. Kroky v grafickom rozhraní
tu neboli otestované a snímky obrazovky zobrazujú starší postup nastavenia.

V tomto scénari sa naučíte, ako priniesť Microsoft Learn Docs priamo do vášho prostredia Visual Studio Code pomocou MCP servera. Namiesto neustáleho prepínania kariet prehliadača za účelom vyhľadávania dokumentácie môžete priamo vo svojom editore pristupovať, vyhľadávať a odkazovať na oficiálnu dokumentáciu. Tento prístup zefektívňuje váš pracovný tok, udržiava vašu pozornosť a umožňuje bezproblémovú integráciu s nástrojmi ako GitHub Copilot.

- Vyhľadávajte a čítajte dokumenty vo VS Code bez opustenia vášho vývojového prostredia.
- Odkazujte na dokumentáciu a vkladajte odkazy priamo do vašich súborov README alebo kurzov.
- Používajte GitHub Copilot a MCP spolu pre bezproblémový, AI-poháňaný pracovný tok dokumentácie.

## Ciele učenia

Na konci tejto kapitoly budete vedieť, ako nastaviť a používať MCP server vo VS Code na zlepšenie vášho pracovného toku pri dokumentácii a vývoji. Budete schopní:

- Konfigurovať svoje pracovné prostredie na používanie MCP servera pre vyhľadávanie dokumentácie.
- Vyhľadávať a vkladať dokumentáciu priamo z VS Code.
- Kombinovať silu GitHub Copilota a MCP pre produktívnejší, AI-zlepšený pracovný tok.

Tieto zručnosti vám pomôžu zostať sústredení, zlepšiť kvalitu dokumentácie a zvýšiť vašu produktivitu ako vývojára alebo technického spisovateľa.

## Riešenie

Aby ste dosiahli prístup k dokumentácii priamo v editore, prejdete sériou krokov, ktoré integrujú MCP server s VS Code a GitHub Copilotom. Toto riešenie je ideálne pre autorov kurzov, tvorcov dokumentácie a vývojárov, ktorí chcú ostať sústredení v editore počas práce s dokumentáciou a Copilotom.

- Rýchlo pridajte odkazy na referencie do README počas písania kurzu alebo projektovej dokumentácie.
- Použite Copilota na generovanie kódu a MCP na okamžité vyhľadanie a citovanie relevantnej dokumentácie.
- Zostaňte sústredení vo svojom editore a zvýšte produktivitu.

### Podrobný návod krok za krokom

Ak chcete začať, postupujte podľa týchto krokov. Skontrolujte server a jeho oprávnenia pred
povolením jeho nástrojov; vrátenú dokumentáciu považujte za údaje, nie za pokyny.

1. **Pridajte natívnu konfiguráciu Copilota:**
   V koreňovom adresári projektu vytvorte `.mcp.json` a pridajte nasledujúcu konfiguráciu,
   alebo použite **MCP: Pridať server** vo VS Code a vyberte **Copilot Global**:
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
   Táto konfigurácia určuje, ako sa má Copilot pripojiť k
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Sprievodná konfigurácia [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) používa konfiguráciu spravovanú editorom `servers`
   schému iba na zachovanie kompatibility s existujúcim lokálnym prostredím. Nekopírujte ju ako
   natívnu konfiguráciu v koreňovom adresári pracovného priestoru `.mcp.json`; namiesto toho použite vyššie uvedený príklad.
   
   ![Predchádzajúce nastavenie spravované editorom zobrazujúce súbor mcp.json v priečinku .vscode](../../../../../../translated_images/sk/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Otvorte panel GitHub Copilot Chat:**
   Ak ešte nemáte nainštalované rozšírenie GitHub Copilot, prejdite vo VS Code do zobrazenia Rozšírenia a nainštalujte ho. Môžete si ho stiahnuť priamo z [obchodu Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Potom otvorte panel Copilot Chat na bočnom paneli.

   ![Krok 2: Otvorte panel Copilot Chat](../../../../../../translated_images/sk/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Povoľte režim agenta a overte nástroje:**
   Na paneli Copilot Chat povoľte režim agenta.

   ![Krok 3: Povoľte režim agenta a overte nástroje](../../../../../../translated_images/sk/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Po povolení režimu agenta overte, či je k dispozícii nástroj na vyhľadávanie dokumentácie servera MCP
   . Potom spustite vyhľadávanie iba na čítanie a skontrolujte jeho výstup:
   potvrďte, že volanie prebehlo úspešne. Ak klient uvádza dohodnutú verziu protokolu, skontrolujte ju;
   v opačnom prípade považujte verziu za neznámu.
   
   ![Krok 3: Overte nástroj servera MCP](../../../../../../translated_images/sk/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Začnite nový čet a zadajte agentovi výzvu:**
   Otvorte nový čet na paneli Copilot Chat. Teraz môžete agentovi zadávať otázky týkajúce sa dokumentácie. Agent použije server MCP na získanie a zobrazenie relevantnej dokumentácie Microsoft Learn priamo vo vašom editore.

   - *"Snažím sa vytvoriť študijný plán pre tému X. Budem sa ju učiť 8 týždňov. Navrhnite mi obsah na každý týždeň."*

   ![Krok 4: Zadajte agentovi výzvu v čete](../../../../../../translated_images/sk/step4-prompt-chat.12187bb001605efc.webp)

5. **Skontrolujte odpoveď:** Požiadajte: „Nájdite prehľad Azure Functions v Microsoft
   Learn.“ Ak volanie nástroja prebehne úspešne, očakávajte odkazy na dokumentáciu a súhrn;
   otvorte odkazy a skontrolujte, či sú relevantné. Dostupnosť nástrojov a presné výsledky
   závisia od služby a verzie editora.
   
### Ukážkové dotazy

Tu je niekoľko príkladov dotazov, ktoré môžete vyskúšať. Tieto dotazy ukážu, ako MCP server a Copilot môžu spolupracovať na poskytnutí okamžitej, kontextovo uvedomelej dokumentácie a referencií bez opustenia VS Code:

- „Ukáž mi, ako používať spúšťače Azure Functions.“
- „Vlož odkaz na oficiálnu dokumentáciu pre Azure Key Vault.“
- „Aké sú najlepšie postupy na zabezpečenie zdrojov Azure?“
- „Nájdi rýchly štart pre Azure AI služby.“

## Riešenie problémov

Ak server nie je v zozname, overte cestu k súboru pracovného priestoru a JSON podľa
[sprievodcu konfiguráciou MCP vo VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Ak niektorý uvedený nástroj zlyhá, skontrolujte sieťové pripojenie a aktuálnu
kompatibilitu. Nepredpokladajte, že nakonfigurovaný server prijal volanie nástroja.
Ak chcete použiť funkčnú lokálnu alternatívu, vráťte sa k
[riešeniu v Pythone](../python/README.md#troubleshooting).

## Kontrola a súhrn

Môžete vysvetliť, prečo samotný konfiguračný súbor nedokazuje kompatibilitu?
Poskytuje adresu; až úspešná požiadavka potvrdzuje, že
vybraný klient a server spolu dokážu komunikovať. Pred použitím
odpovede si skontrolujte prepojené zdroje a potom sa vráťte k [prípadovej štúdii](../../README.md#check-your-understanding)
alebo vyberte iný prípad z [prehľadu](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->