# Zagon tega primera

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Kaj se boste naučili

Zaženite strežnik in preglejte njegovo orodje, vir in poziv.

## Predpogoji

Potrebujete [Node.js](https://nodejs.org/) 26.14.0 LTS, ki vključuje `npm` in `npx`. Uporabite podprto izdajo LTS.
Ta primer spremlja [vaš prvi strežnik](../../README.md). Ponuja
orodje za seštevanje, vir s pozdravom in poziv za pregled kode. Ukaze zaženite
spodaj iz tega imenika.

## Pojmi

Orodje izvede dejanje, vir zagotavlja podatke, poziv pa ponuja
ponovno uporabno sporočilo. Stdio prenaša sporočila MCP prek standardnega
vhoda in izhoda procesa.

## -1- Namestitev odvisnosti

```bash
npm ci
```

## -2- Izdelava primera

```bash
npm run build
```

To prevede `src/index.ts` v `build/index.js`.

## -3- Zagon primera

```bash
npm start
```

Strežnik uporablja prenos stdio, zato ne izpiše ničesar in čaka na odjemalca na stdin. Pritisnite `Ctrl+C` za zaustavitev.

## -4- Preizkus primera

Strežnika iz 3. koraka vam ni treba pustiti zagnanega: Inspector zažene svojo kopijo strežnika. Zaženite ta ukaz:

```bash
npm run inspector
```

S tem bi se moral zagnati spletni strežnik z vizualnim vmesnikom, ki omogoča preizkušanje primera.

Ko je strežnik povezan:

- poskusite izpisati orodja in zagnati `add`, z argumentoma 2 in 4 bi morali v rezultatu videti 6.
- odprite vire in predloge virov ter izberite `greeting`, vnesite ime in prikazal se bo pozdrav z imenom, ki ste ga navedli.
- odprite pozive in izberite `review-code`, vnesite nekaj kode in prikazal se bo poziv, ki vas prosi, da jo pregledate.

### Preizkušanje v načinu CLI

Inspector, ki ste ga zagnali, je aplikacija Node.js. Zaženete ga lahko tudi v načinu CLI, in sicer z naslednjim ukazom:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

S tem se izpišejo strežniška orodja. Izhod vključuje orodje `add` z numeričnima
`a` in `b` vhodoma, podobno kot spodaj; lahko se prikažejo dodatni metapodatki:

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

Za priklic orodja vnesite:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Vrnjeno besedilo vključuje `3`, podobno kot spodaj; dodatni metapodatki
se lahko prikažejo:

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

Za branje vira s pozdravom vnesite:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Vrnjena vsebina vključuje pozdrav, podoben spodnjemu; lahko se prikažejo dodatni
metapodatki:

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
> Preberite več o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Odpravljanje težav

Če vaš register npm ne najde Inspector 2.18.0, uporabite
[navodila za izdelavo iz izvorne kode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
za izdelavo njegovega CLI-ja. CLI, izdelan iz izvorne kode, je ločen od spletnega uporabniškega vmesnika.

## Preverite svoje razumevanje

Ali mora strežnik iz 3. koraka ostati zagnan? Ne. Inspector
zažene svoj strežnik.

## Povzetek

Strežnik prek stdio zagotavlja orodje, predlogo vira in poziv.

## Kaj sledi

Nadaljujte z [vašim prvim odjemalcem](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->