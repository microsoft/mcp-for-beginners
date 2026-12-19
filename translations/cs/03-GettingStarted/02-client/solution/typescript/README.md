# Spuštění tohoto ukázkového příkladu

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte klienta, který spustí místní server MCP a komunikuje s ním.

## Co se naučíte

Získat prompt, přečíst prostředek a zavolat nástroj.

## Předpoklady

Potřebujete [Node.js](https://nodejs.org/) verzi 26.14.0 LTS. Použijte podporovanou verzi LTS.
Tento ukázkový příklad doprovází [lekci klienta](../../README.md).
Příkazy níže spusťte z tohoto adresáře.

## -1- Instalace závislostí

```bash
npm ci
```

## -2- Sestavení ukázky

```bash
npm run build
```

Tím se zkompiluje server (`src/index.ts`) i klient (`src/client.ts`)
do `build/`.

## -3- Spuštění klienta

```sh
npm run client
```

Klient spouští server přes standardní vstup a výstup (stdio), takže
nemusíte používat samostatný terminál serveru. Získá prompt (opakovaně použitelnou zprávu),
vypíše šablony prostředků (vzory adres prostředků), přečte
`greeting://hello` jako prostředek a zavolá `add` jako nástroj a poté skončí.

Měli byste vidět výsledek podobný tomuto:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Výsledek nástroje může obsahovat další metadata.

## Řešení problémů

Pokud klient nemůže najít server, spusťte `npm ci` a `npm run build` nejprve v tomto
adresáři. Klient spustí `build/index.js` sám.

## Ověřte si, co jste se naučili

Potřebujete samostatný terminál serveru? Ne. Klient spouští server stdio.

## Shrnutí

Klient spustí server, použije jeho prompt, prostředek a nástroj a poté ho ukončí.

## Co dál

Pokračujte [lekcí klienta LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->