# Pokretanje ovog primjera

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite klijent koji pokreće lokalni MCP poslužitelj i komunicira s njim.

## Što ćete naučiti

Dohvatiti prompt, pročitati resurs i pozvati alat.

## Preduvjeti

Potreban vam je [Node.js](https://nodejs.org/) 26.14.0 LTS. Upotrijebite podržano izdanje LTS-a.
Ovaj je primjer prateći materijal za [lekciju o klijentu](../../README.md).
Pokrenite naredbe u nastavku iz ovog direktorija.

## -1- Instalirajte ovisnosti

```bash
npm ci
```

## -2- Izgradite primjer

```bash
npm run build
```

Ovo kompajlira poslužitelj (`src/index.ts`) i klijent (`src/client.ts`)
u `build/`.

## -3- Pokrenite klijent

```sh
npm run client
```

Klijent pokreće poslužitelj putem standardnog ulaza i izlaza (stdio), pa ne
trebate zaseban terminal za poslužitelj. Dohvaća prompt (poruku za višekratnu upotrebu),
navodi predloške resursa (obrasce adresa resursa), čita
`greeting://hello` resurs, poziva `add` alat, a zatim završava.

Trebali biste vidjeti rezultat sličan ovom:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Rezultat alata može sadržavati dodatne metapodatke.

## Rješavanje problema

Ako klijent ne može pronaći poslužitelj, najprije pokrenite `npm ci` i `npm run build` u ovom
direktoriju. Klijent pokreće `build/index.js` samog sebe.

## Provjerite svoje razumijevanje

Trebate li zaseban terminal za poslužitelj? Ne. Klijent pokreće poslužitelj putem stdio sučelja.

## Sažetak

Klijent pokreće poslužitelj, upotrebljava njegov prompt, resurs i alat, a zatim ga zatvara.

## Što slijedi

Nastavite s [lekcijom o LLM klijentu](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->