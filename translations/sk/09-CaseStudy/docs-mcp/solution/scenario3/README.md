# Scenár 3: Dokumentácia v editore s MCP serverom vo VS Code

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto voliteľná vetva [dokumentačného prípadu](../../README.md) je
stredne náročná a zmestí sa do odhadovaných 45–90 minút, bez započítania nastavenia.
Najprv dokončite lokálne vyhľadávanie v Pythone. Potrebujete VS Code a službu GitHub Copilot
s prístupom, internetové pripojenie a pracovný priestor, v ktorom môžete vytvoriť
workspace-root `.mcp.json`Natívna konfigurácia Copilotu vyberá vzdialený
server; lokálne ho však nenainštaluje.

## Prehľad

**Poznámka o kompatibilite (3. decembra 2026):** Verejný endpoint Learn odmietol
modernú `server/discover` pri priamej kontrole SDK. Nasledujúce
[scenáre Pythonu](../python/README.md) poskytujú funkčné lokálne MCP 2026-07-28
demo a výslovne označené externé cvičenie so staršou verziou. VS Code si vyberá vlastnú
kompatibilnú revíziu; táto konfigurácia nevynucuje podporu moderných verzií.
Použite natívny `mcpServers` formát konfigurácie pre nové nastavenia. Starší
`.vscode/mcp.json` súbor používa editorom spravovaný `servers` formát na zabezpečenie kompatibility s lokálnym
testovacím prostredím; nepoužívajte ho v nových konfiguráciách Copilota. Kroky v grafickom rozhraní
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

1. **Pridanie natívnej konfigurácie Copilota:**
   V koreňovom adresári projektu vytvorte `.mcp.json` a pridajte nasledujúcu konfiguráciu,
   alebo použite **MCP: Add Server** vo VS Code a vyberte **Copilot Global**:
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
   Táto konfigurácia Copilotu určuje, ako sa pripojiť k
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Sprievodná [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) používa editorom spravovanú `servers`
   schému iba na zachovanie kompatibility s existujúcim lokálnym prostredím. Nekopírujte ju ako
   natívnu konfiguráciu v koreňovom adresári pracovného priestoru `.mcp.json`; namiesto nej použite príklad vyššie.
   
   ![Predchádzajúce nastavenie spravované editorom zobrazujúce súbor mcp.json v priečinku .vscode](../../../../../../translated_images/sk/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Otvorte panel GitHub Copilot Chat:**
   Ak ešte nemáte nainštalované rozšírenie GitHub Copilot, prejdite do zobrazenia Rozšírenia vo VS Code a nainštalujte ho. Môžete si ho stiahnuť priamo z [trhoviska Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Potom otvorte panel Copilot Chat na bočnom paneli.

   ![Krok 2: Otvorenie panela Copilot Chat](../../../../../../translated_images/sk/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Zapnite režim agenta a overte nástroje:**
   Na paneli Copilot Chat zapnite režim agenta.

   ![Krok 3: Zapnutie režimu agenta a overenie nástrojov](../../../../../../translated_images/sk/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Po zapnutí režimu agenta overte, či je k dispozícii nástroj na vyhľadávanie v dokumentácii servera MCP.
   Potom spustite vyhľadávanie iba na čítanie a skontrolujte jeho výstup:
   potvrďte, že volanie prebehne úspešne. Ak klient uvádza vyjednanú verziu protokolu, skontrolujte ju;
   v opačnom prípade považujte verziu za neznámu.
   
   ![Krok 3: Overenie nástroja servera MCP](../../../../../../translated_images/sk/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Začnite nový chat a zadajte agentovi pokyn:**
   Otvorte nový chat na paneli Copilot Chat. Teraz môžete agentovi zadávať otázky týkajúce sa dokumentácie. Agent použije server MCP na načítanie a zobrazenie relevantnej dokumentácie Microsoft Learn priamo vo vašom editore.

   - *"Snažím sa vytvoriť študijný plán pre tému X. Budem sa jej venovať 8 týždňov. Navrhnite mi obsah na každý týždeň."*

   ![Krok 4: Zadanie pokynu agentovi v chate](../../../../../../translated_images/sk/step4-prompt-chat.12187bb001605efc.webp)

5. **Skontrolujte odpoveď:** Požiadajte: „Nájdite prehľad služby Azure Functions v Microsoft
   Learn.“ Ak sa volanie nástroja podarí, očakávajte odkazy na dokumentáciu a súhrn;
   otvorte odkazy a skontrolujte, či sú relevantné. Dostupnosť nástrojov a presné výsledky
   závisia od služby a verzie editora.
   
### Ukážkové dotazy

Tu je niekoľko príkladov dotazov, ktoré môžete vyskúšať. Tieto dotazy ukážu, ako MCP server a Copilot môžu spolupracovať na poskytnutí okamžitej, kontextovo uvedomelej dokumentácie a referencií bez opustenia VS Code:

- „Ukáž mi, ako používať spúšťače Azure Functions.“
- „Vlož odkaz na oficiálnu dokumentáciu pre Azure Key Vault.“
- „Aké sú najlepšie postupy na zabezpečenie zdrojov Azure?“
- „Nájdi rýchly štart pre Azure AI služby.“

## Riešenie problémov

Ak server nie je uvedený, skontrolujte cestu k súboru pracovného priestoru a JSON podľa
[sprievodcu konfiguráciou MCP vo VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Ak nástroj v zozname zlyhá, skontrolujte prístup k sieti a aktuálnu
kompatibilitu servera. Nepredpokladajte, že nakonfigurovaný server prijal volanie nástroja.
Ak chcete funkčnú lokálnu alternatívu, vráťte sa k
[riešeniu v Pythone](../python/README.md#troubleshooting).

## Kontrola a zhrnutie

Môžete vysvetliť, prečo samotný konfiguračný súbor nedokazuje kompatibilitu?
Poskytuje adresu; iba úspešná požiadavka potvrdzuje, že
vybraný klient a server dokážu komunikovať. Pred použitím skontrolujte zdroje uvedené v odkazoch
odpovede a potom sa vráťte k [prípadovej štúdii](../../README.md#check-your-understanding)
alebo vyberte iný prípad z [prehľadu](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->