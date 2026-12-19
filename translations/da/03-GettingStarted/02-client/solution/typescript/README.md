# Kør dette eksempel

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en klient, der starter og kommunikerer med en lokal MCP-server.

## Det lærer du

Hent en prompt, læs en ressource, og kald et værktøj.

## Forudsætninger

Du skal bruge [Node.js](https://nodejs.org/) 26.14.0 LTS. Brug en understøttet LTS-version.
Dette eksempel hører til [klientlektionen](../../README.md).
Kør kommandoerne nedenfor fra denne mappe.

## -1- Installer afhængighederne

```bash
npm ci
```

## -2- Byg eksemplet

```bash
npm run build
```

Dette kompilerer serveren (`src/index.ts`) og klienten (`src/client.ts`)
til `build/`.

## -3- Kør klienten

```sh
npm run client
```

Klienten starter serveren via standardinput og -output (stdio), så du
behøver ikke en separat terminal til serveren. Den henter en prompt (en genanvendelig besked),
viser ressourceskabeloner (mønstre for ressourceadresser), læser
`greeting://hello` ressourcen, kalder `add` værktøjet og afslutter derefter.

Du bør se et resultat, der ligner:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Værktøjsresultatet kan indeholde yderligere metadata.

## Fejlfinding

Hvis klienten ikke kan finde serveren, skal du først køre `npm ci` og `npm run build` i denne
mappe. Klienten starter `build/index.js` sig selv.

## Tjek din forståelse

Har du brug for en separat terminal til serveren? Nej. Klienten starter stdio-serveren.

## Opsummering

Klienten starter en server, bruger dens prompt, ressource og værktøj og lukker den derefter.

## Hvad nu?

Fortsæt med [LLM-klientlektionen](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->