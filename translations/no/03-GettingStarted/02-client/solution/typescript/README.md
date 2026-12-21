# Kjør dette eksempelet

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en klient som starter og kommuniserer med en lokal MCP-server.

## Dette lærer du

Hent en prompt, les en ressurs og kall et verktøy.

## Forutsetninger

Du trenger [Node.js](https://nodejs.org/) 26.14.0 LTS. Bruk en støttet LTS-versjon.
Dette eksempelet følger [klientleksjonen](../../README.md).
Kjør kommandoene nedenfor fra denne katalogen.

## -1- Installer avhengighetene

```bash
npm ci
```

## -2- Bygg eksempelet

```bash
npm run build
```

Dette kompilerer serveren (`src/index.ts`) og klienten (`src/client.ts`)
til `build/`.

## -3- Kjør klienten

```sh
npm run client
```

Klienten starter serveren via standard inn og ut (stdio), så du
trenger ikke en egen serverterminal. Den henter en prompt (en gjenbrukbar melding),
viser maler for ressurser (mønstre for ressursadresser), leser
`greeting://hello` ressursen og kaller `add` verktøyet, og avslutter deretter.

Du bør se et resultat som ligner på dette:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Verktøyresultatet kan inneholde ytterligere metadata.

## Feilsøking

Hvis klienten ikke finner serveren, kjører du `npm ci` og `npm run build` i denne
katalogen først. Klienten starter `build/index.js` seg selv.

## Sjekk hva du har lært

Trenger du en egen serverterminal? Nei. Klienten starter stdio-serveren.

## Oppsummering

Klienten starter en server, bruker prompten, ressursen og verktøyet, og lukker den deretter.

## Hva nå

Fortsett med [LLM-klientleksjonen](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->