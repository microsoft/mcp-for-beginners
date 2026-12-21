# Spustenie tejto ukážky

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento klient používa veľký jazykový model (LLM) od poskytovateľa: vypíše
nástroje servera MCP, odovzdá ich modelu a zavolá nástroj, ktorý model vyberie.

## Čo sa naučíte

Odovzdať definície nástrojov MCP modelu a vykonať ním vybraný nástroj.

## Predpoklady

Potrebujete [Node.js](https://nodejs.org/) 26.14.0 LTS a nasadenie modelu v
Microsoft Foundry (Azure OpenAI). Použite podporovanú verziu Node.js LTS.
Spustite nižšie uvedené príkazy z tohto adresára. Požiadavky poskytovateľovi môžu byť spoplatnené.

## -1- Inštalácia závislostí

```bash
npm ci
```

## -2- Konfigurácia Microsoft Foundry

Na offline overenie spustite `npm test`. Zostaví ukážku, nasimuluje koncový bod modelu
na localhost a otestuje schválenie a zamietnutie v neinteraktívnom režime. Toto
neoveruje funkčné nasadenie Microsoft Foundry.

Nasaďte aktívny model, napríklad `gpt-5.1` v Microsoft Foundry, a potom nastavte:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

V PowerShelli nastavte rovnaké hodnoty pomocou:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Nahraďte zástupné hodnoty vlastnými hodnotami. `AZURE_OPENAI_DEPLOYMENT` je
názov nasadenia, ktorý sa môže líšiť od názvu modelu. Neodovzdávajte kľúče do systému správy verzií.
Poskytovateľ dostane výzvu a opisy nástrojov. Používajte necitlivé
príklady a oboznámte sa so zásadami poskytovateľa týkajúcimi sa spracovania údajov.

## -3- Zostavenie ukážky

```bash
npm run build
```

## -4- Spustenie klienta

```sh
npm run client
```

Klient spustí server (`build/index.js`) cez štandardný vstup a
výstup (stdio) a po dokončení sa ukončí. Mali by ste vidieť výsledok podobný tomuto:
Ak model vyberie nástroj, skontrolujte jeho názov a argumenty a zadajte `y` na
schválenie. Zamietnutie alebo neinteraktívny vstup spôsobí bezpečné ukončenie. Model môže
odpovedať aj bez výberu nástroja.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Táto ukážka vypíše výsledok nástroja; neodošle ho späť
modelu na vytvorenie konečnej odpovede. Záznamy obsahujú argumenty a výsledky nástrojov, preto používajte
necitivé vstupy a pred zdieľaním záznamy skontrolujte.

## Riešenie problémov

Ak klient oznámi, že `AZURE_OPENAI_ENDPOINT` a
`AZURE_OPENAI_API_KEY` sú povinné, nastavte obe hodnoty v termináli, v ktorom spúšťate
klienta. Ak sa nasadenie nedá nájsť, skontrolujte koncový bod a
`AZURE_OPENAI_DEPLOYMENT` porovnajte ho s nasadením Foundry.

## Overte si, či ste porozumeli

Dokazuje offline test, že vaše nasadenie Foundry funguje? Nie. Simuluje
koncový bod modelu a nekontroluje autorizáciu v cloude.

## Zhrnutie

Model vyberie nástroj a klient MCP ho vykoná.

## Čo ďalej

Pokračujte témou [s použitím servera vo VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->