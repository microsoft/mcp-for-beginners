# Spustenie tejto ukážky

Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite klienta, ktorý spustí lokálny server MCP a komunikuje s ním.

## Čo sa naučíte

Získať prompt, prečítať zdroj a zavolať nástroj.

## Predpoklady

Potrebujete [Node.js](https://nodejs.org/) 26.14.0 LTS. Použite podporovanú verziu LTS.
Táto ukážka dopĺňa [lekciu o klientovi](../../README.md).
Spúšťajte nižšie uvedené príkazy z tohto adresára.

## -1- Nainštalujte závislosti

```bash
npm ci
```

## -2- Zostavte ukážku

```bash
npm run build
```

Týmto sa skompiluje server (`src/index.ts`) a klient (`src/client.ts`)
do `build/`.

## -3- Spustenie klienta

```sh
npm run client
```

Klient spustí server cez štandardný vstup a výstup (stdio), takže nepotrebujete
samostatný terminál servera. Získa prompt (opakovane použiteľnú správu),
vypíše šablóny zdrojov (vzory adries zdrojov), prečíta
`greeting://hello` zdroj, zavolá `add` nástroj a potom skončí.

Mali by ste vidieť výsledok podobný tomuto:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Výsledok nástroja môže obsahovať ďalšie metadáta.

## Riešenie problémov

Ak klient nedokáže nájsť server, najprv spustite `npm ci` a `npm run build` v tomto
adresári. Klient spúšťa `build/index.js` sám.

## Overte si porozumenie

Potrebujete samostatný terminál servera? Nie. Klient spustí server cez stdio.

## Zhrnutie

Klient spustí server, použije jeho prompt, zdroj a nástroj a potom ho ukončí.

## Čo ďalej

Pokračujte [lekciou o klientovi LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->