# Zagon tega primera

Ta lekcija je namenjena specifikaciji [specifikacija MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite odjemalca, ki zažene lokalni strežnik MCP in komunicira z njim.

## Kaj se boste naučili

Pridobiti poziv, prebrati vir in poklicati orodje.

## Predpogoji

Potrebujete [Node.js](https://nodejs.org/) 26.14.0 LTS. Uporabite podprto izdajo LTS.
Ta primer spremlja lekcijo za [odjemalce](../../README.md).
Spodnje ukaze zaženite iz tega imenika.

## -1- Namestitev odvisnosti

```bash
npm ci
```

## -2- Sestavljanje primera

```bash
npm run build
```

S tem prevedete strežnik (`src/index.ts`) in odjemalca (`src/client.ts`)
v `build/`.

## -3- Zagon odjemalca

```sh
npm run client
```

Odjemalec zažene strežnik prek standardnega vhoda in izhoda (stdio), zato vam
ni treba odpreti ločenega terminala za strežnik. Pridobi poziv (sporočilo za večkratno uporabo),
našteje predloge virov (vzorce naslovov virov), prebere
`greeting://hello` vir, pokliče `add` orodje in se nato konča.

Prikazati bi se moral podoben rezultat:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Rezultat orodja lahko vsebuje dodatne metapodatke.

## Odpravljanje težav

Če odjemalec ne najde strežnika, najprej zaženite `npm ci` in `npm run build` v tem
imeniku najprej. Odjemalec zažene `build/index.js` sam.

## Preverite svoje razumevanje

Ali potrebujete ločen terminal za strežnik? Ne. Odjemalec zažene strežnik stdio.

## Povzetek

Odjemalec zažene strežnik, uporabi njegov poziv, vir in orodje, nato pa ga zapre.

## Kaj sledi

Nadaljujte z lekcijo za [odjemalce LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->