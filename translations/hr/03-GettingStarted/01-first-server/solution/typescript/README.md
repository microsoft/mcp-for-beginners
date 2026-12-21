# Pokretanje ovog primjera

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Što ćete naučiti

Pokrenuti poslužitelj i pregledati njegov alat, resurs i upit.

## Preduvjeti

Potreban vam je [Node.js](https://nodejs.org/) 26.14.0 LTS, koji uključuje `npm` i `npx`. Upotrijebite podržano izdanje LTS-a.
Ovaj primjer prati [vaš prvi poslužitelj](../../README.md). Pruža
alat za zbrajanje, resurs s pozdravom i upit za pregled koda. Pokrenite naredbe
u nastavku iz ovog direktorija.

## Koncepti

Alat izvršava radnju, resurs pruža podatke, a upit nudi
poruku za ponovnu upotrebu. Stdio prenosi MCP poruke putem standardnog ulaza i
izlaza procesa.

## -1- Instalirajte ovisnosti

```bash
npm ci
```

## -2- Izgradite primjer

```bash
npm run build
```

Time se kompajlira `src/index.ts` u `build/index.js`.

## -3- Pokrenite primjer

```bash
npm start
```

Poslužitelj koristi stdio transport, pa ne ispisuje ništa i čeka klijenta na standardnom ulazu. Pritisnite `Ctrl+C` da biste ga zaustavili.

## -4- Testirajte primjer

Ne morate ostaviti pokrenut poslužitelj iz 3. koraka: inspektor pokreće vlastitu kopiju poslužitelja. Pokrenite sljedeću naredbu:

```bash
npm run inspector
```

Time bi se trebao pokrenuti web-poslužitelj s vizualnim sučeljem za testiranje primjera.

Nakon povezivanja poslužitelja:

- pokušajte prikazati alate i pokrenite `add`, uz argumente 2 i 4; rezultat bi trebao biti 6.
- otvorite resurse i predloške resursa te odaberite `greeting`, upišite ime i trebali biste vidjeti pozdrav s imenom koje ste unijeli.
- otvorite upite i odaberite `review-code`, upišite nešto koda i trebali biste vidjeti upit za njegov pregled.

### Testiranje u načinu rada CLI

Inspektor koji ste pokrenuli aplikacija je Node.js. Možete ga pokrenuti i u načinu rada CLI tako da pokrenete sljedeću naredbu:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Ovo prikazuje alate poslužitelja. Izlaz uključuje alat `add` s numeričkim
`a` i `b` ulazima, kao u sljedećem primjeru; mogu se pojaviti i dodatni metapodaci:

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

Da biste pozvali alat, upišite:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Vraćeni tekst uključuje `3`, slično sljedećem primjeru; mogu se pojaviti i dodatni metapodaci
:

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

Da biste pročitali resurs s pozdravom, upišite:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Vraćeni sadržaj uključuje pozdrav, kao u sljedećem primjeru; mogu se pojaviti i dodatni
metapodaci:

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
> Pročitajte više o alatu [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Otklanjanje poteškoća

Ako vaš npm registar ne može pronaći Inspector 2.18.0, upotrijebite
[upute za izgradnju iz izvornog koda](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
da biste umjesto toga izgradili njegov CLI. CLI izgrađen iz izvornog koda odvojen je od web-sučelja.

## Provjerite svoje razumijevanje

Mora li poslužitelj iz 3. koraka ostati pokrenut da bi Inspector radio? Ne. Inspector
pokreće vlastiti poslužitelj.

## Sažetak

Poslužitelj putem stdio protokola izlaže alat, predložak resursa i upit.

## Što slijedi

Nastavite s lekcijom [o svom prvom klijentu](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->