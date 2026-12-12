# Spustenie tejto ukážky

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Čo sa naučíte

Spustite server a skontrolujte jeho nástroj, zdroj a výzvu.

## Požiadavky

Potrebujete [Node.js](https://nodejs.org/) 26.14.0 LTS, ktoré obsahuje `npm` a `npx`. Použite podporované vydanie LTS.
Táto ukážka dopĺňa [váš prvý server](../../README.md). Poskytuje
nástroj na sčítanie, zdroj pozdravu a výzvu na kontrolu kódu. Spustite príkazy
nižšie z tohto adresára.

## Pojmy

Nástroj vykonáva akciu, zdroj poskytuje údaje a výzva dodáva
opakovane použiteľnú správu. Stdio prenáša správy MCP cez štandardný
vstup a výstup procesu.

## -1- Nainštalujte závislosti

```bash
npm ci
```

## -2- Zostavte ukážku

```bash
npm run build
```

Týmto sa skompiluje `src/index.ts` do `build/index.js`.

## -3- Spustite ukážku

```bash
npm start
```

Server používa prenos stdio, takže nič nevypisuje a čaká na klienta na štandardnom vstupe. Zastavíte ho stlačením `Ctrl+C` .

## -4- Otestujte ukážku

Server z kroku 3 nemusíte nechať spustený: Inspector spustí vlastnú kópiu servera. Spustite nasledujúci príkaz:

```bash
npm run inspector
```

Tým by sa mal spustiť webový server s vizuálnym rozhraním, ktoré vám umožní otestovať ukážku.

Po pripojení servera:

- skúste zobraziť zoznam nástrojov a spustite `add`, s argumentmi 2 a 4 by sa mal vo výsledku zobraziť výsledok 6.
- prejdite do sekcií zdrojov a šablón zdrojov a vyberte `greeting`, zadajte meno a mal by sa zobraziť pozdrav s menom, ktoré ste zadali.
- prejdite do sekcie výziev a vyberte `review-code`, zadajte nejaký kód a mala by sa zobraziť výzva so žiadosťou o jeho kontrolu.

### Testovanie v režime CLI

Inspector, ktorý ste spustili, je aplikácia Node.js. Môžete ho spustiť aj v režime CLI, a to zadaním nasledujúceho príkazu:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Tým sa zobrazia nástroje servera. Výstup obsahuje nástroj `add` s číselnými
`a` a `b` vstupmi, podobne ako v nasledujúcom príklade; môžu sa zobraziť aj ďalšie metadáta:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Ak chcete vyvolať nástroj, zadajte:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Vrátený text obsahuje `3`, podobne ako v nasledujúcom príklade; môžu sa zobraziť ďalšie metadáta
môžu sa zobraziť:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Ak chcete prečítať zdroj pozdravu, zadajte:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Vrátený obsah zahŕňa pozdrav, podobne ako v nasledujúcom príklade; môžu sa zobraziť aj ďalšie
metadáta:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Prečítajte si viac o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Riešenie problémov

Ak váš register npm nedokáže nájsť Inspector 2.18.0, použite
[pokyny na zostavenie zo zdrojového kódu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
na zostavenie jeho CLI. CLI zostavené zo zdrojového kódu je oddelené od webového používateľského rozhrania.

## Overte si, či ste porozumeli

Musí server z kroku 3 zostať spustený, aby Inspector fungoval? Nie. Inspector
spustí vlastný server.

## Zhrnutie

Server sprístupňuje cez stdio nástroj, šablónu zdroja a výzvu.

## Čo ďalej

Pokračujte lekciou [svojho prvého klienta](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->