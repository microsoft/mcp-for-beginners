# Kjør dette eksempelet

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Dette lærer du

Start en server og undersøk verktøyet, ressursen og prompten.

## Forutsetninger

Du trenger [Node.js](https://nodejs.org/) 26.14.0 LTS, som inkluderer `npm` og `npx`. Bruk en støttet LTS-versjon.
Dette eksempelet følger [din første server](../../README.md). Det inneholder et
addisjonsverktøy, en hilseressurs og en kodegjennomgangsprompt. Kjør kommandoene
nedenfor fra denne katalogen.

## Konsepter

Et verktøy utfører en handling, en ressurs gir data, og en prompt inneholder en
gjenbrukbar melding. Stdio transporterer MCP-meldinger via standard inn- og
utdata for en prosess.

## -1- Installer avhengighetene

```bash
npm ci
```

## -2- Bygg eksempelet

```bash
npm run build
```

Dette kompilerer `src/index.ts` til `build/index.js`.

## -3- Kjør eksempelet

```bash
npm start
```

Serveren bruker stdio-transporten, så den skriver ingenting og venter på en klient på stdin. Trykk `Ctrl+C` for å stoppe den.

## -4- Test eksempelet

Du trenger ikke å la serveren fra trinn 3 kjøre: Inspector starter sin egen kopi av serveren. Kjør følgende kommando:

```bash
npm run inspector
```

Dette skal starte en webserver med et visuelt grensesnitt der du kan teste eksempelet.

Når serveren er tilkoblet:

- prøv å liste opp verktøyene og kjør `add`, med argumentene 2 og 4 skal du se 6 i resultatet.
- gå til Resources og Resource templates, og velg `greeting`, skriv inn et navn, så skal du se en hilsen med navnet du oppga.
- gå til Prompts og velg `review-code`, skriv inn litt kode, så skal du se en prompt som ber om å gjennomgå den.

### Testing i CLI-modus

Inspector du kjørte, er en Node.js-app. Du kan også starte den i CLI-modus ved å kjøre følgende kommando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Dette viser serverens verktøy. Utdataene inneholder et `add` verktøy med numeriske
`a` og `b` inndata, som vist nedenfor; ytterligere metadata kan forekomme:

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

Skriv følgende for å kalle et verktøy:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Den returnerte teksten inneholder `3`, som vist nedenfor; ytterligere metadata
kan forekomme:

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

Skriv følgende for å lese hilseressursen:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Det returnerte innholdet inneholder en hilsen, som vist nedenfor; ytterligere
metadata kan forekomme:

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
> Les mer om [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Feilsøking

Hvis npm-registeret ditt ikke finner Inspector 2.18.0, kan du bruke
[instruksjonene for å bygge fra kildekoden](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
for å bygge CLI-en i stedet. CLI-en som bygges fra kildekoden, er separat fra webgrensesnittet.

## Sjekk hva du har forstått

Trenger Inspector at serveren fra trinn 3 fortsetter å kjøre? Nei. Inspector
starter sin egen server.

## Sammendrag

Serveren eksponerer et verktøy, en ressursmal og en prompt via stdio.

## Neste steg

Fortsett med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->