# Spustenie tejto ukážky

Táto lekcia je zameraná na špecifikáciu [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Čo sa naučíte

Spustíte server a preskúmate jeho nástroj, zdroj a prompt.

## Predpoklady

Potrebujete [Node.js](https://nodejs.org/) 26.14.0 LTS, ktorý obsahuje `npm` a `npx`. Použite podporovanú verziu LTS.
Táto ukážka dopĺňa [váš prvý server](../../README.md). Poskytuje nástroj na sčítanie, zdroj pozdravu a prompt na kontrolu kódu. Spustite príkazy
nižšie z tohto adresára.
Nižšie uvedené príkazy spustite z tohto adresára.

## Koncepty

Nástroj vykonáva akciu, zdroj poskytuje údaje a prompt ponúka
opakovane použiteľnú správu. Stdio prenáša správy MCP cez štandardný vstup
a výstup procesu.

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

Server používa prenos stdio, takže nič nevypisuje a čaká na klienta na štandardnom vstupe. Stlačením `Ctrl+C` ho zastavíte.

## -4- Otestujte ukážku

Server z kroku 3 nemusíte nechať spustený: Inspector spustí vlastnú kópiu servera. Spustite nasledujúci príkaz:

```bash
npm run inspector
```

Týmto by sa mal spustiť webový server s grafickým rozhraním, ktoré vám umožní otestovať ukážku.

Po pripojení servera:

- skúste zobraziť zoznam nástrojov a spustiť `add`, s argumentmi 2 a 4 by ste mali vo výsledku vidieť 6.
- prejdite na zdroje a šablóny zdrojov a vyberte `greeting`, zadajte meno a mal by sa zobraziť pozdrav s menom, ktoré ste zadali.
- prejdite na prompty a vyberte `review-code`, zadajte nejaký kód a mal by sa zobraziť prompt so žiadosťou o jeho kontrolu.

### Testovanie v režime CLI

Spustený Inspector je aplikácia Node.js. Môžete ho spustiť aj v režime CLI vykonaním nasledujúceho príkazu:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Týmto sa vypíšu nástroje servera. Výstup obsahuje nástroj `add` s číselnými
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

Nástroj vyvoláte zadaním:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Vrátený text obsahuje `3`, podobne ako v nasledujúcom príklade; ďalšie metadáta
sa môžu zobraziť:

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

Vrátený obsah zahŕňa pozdrav, podobne ako v nasledujúcom príklade; ďalšie
metadáta sa môžu zobraziť:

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
> Viac informácií o nástroji [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Riešenie problémov

Ak váš register npm nedokáže nájsť Inspector 2.18.0, použite
[pokyny na zostavenie zo zdrojového kódu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
a namiesto toho zostavte jeho CLI. CLI zostavené zo zdrojového kódu je oddelené od webového rozhrania.

## Overte si, čo ste sa naučili

Musí server z kroku 3 zostať spustený, aby Inspector fungoval? Nie. Inspector
spustí vlastnú inštanciu servera.

## Zhrnutie

Server sprístupňuje cez stdio nástroj, šablónu zdroja a prompt.

## Čo ďalej

Pokračujte [svojím prvým klientom](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->