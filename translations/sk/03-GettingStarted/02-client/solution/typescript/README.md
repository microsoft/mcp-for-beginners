# Spustenie tejto ukážky

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite klienta, ktorý spustí lokálny server MCP a komunikuje s ním.

## Čo sa naučíte

Získate výzvu, prečítate zdroj a zavoláte nástroj.

## Predpoklady

Potrebujete [Node.js](https://nodejs.org/) 26.14.0 LTS. Použite podporované vydanie LTS.
Táto ukážka je sprievodným materiálom k [lekcii o klientovi](../../README.md).
Nasledujúce príkazy spúšťajte z tohto adresára.

## -1- Inštalácia závislostí

```bash
npm ci
```

## -2- Zostavenie ukážky

```bash
npm run build
```

Tým sa skompiluje server (`src/index.ts`) aj klient (`src/client.ts`)
do `build/`.

## -3- Spustenie klienta

```sh
npm run client
```

Klient spustí server cez štandardný vstup a výstup (stdio), takže nemusíte
mať samostatný terminál pre server. Získa výzvu (opakovane použiteľnú správu),
vypíše šablóny zdrojov (vzory adries zdrojov), prečíta
`greeting://hello` zdroj, zavolá `add` nástroj a potom sa ukončí.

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

Ak klient nenájde server, najprv spustite `npm ci` a `npm run build` v tomto
adresári. Klient spúšťa `build/index.js` sám.

## Overenie pochopenia

Potrebujete samostatný terminál pre server? Nie. Klient spúšťa server cez stdio.

## Zhrnutie

Klient spustí server, použije jeho výzvu, zdroj a nástroj a potom ho zavrie.

## Čo ďalej

Pokračujte [lekciou o klientovi LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->