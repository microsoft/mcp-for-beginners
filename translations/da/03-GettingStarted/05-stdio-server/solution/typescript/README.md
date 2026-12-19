# TypeScript-server med stdio

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en lokal MCP-server, der kommunikerer via standard input og output.
Værten starter serveren som en underproces og udveksler strukturerede JSON-RPC
anmodninger og svar via disse strømme.

## Det lærer du

Find og kald værktøjer ved hjælp af stdio-transporten.

## Forudsætninger

Brug Node.js 26.14.0 LTS og det modulære SDK 2.4.0.
Dette eksempel følger [stdio-lektionen](../../README.md).

## Konfiguration og kørsel

Fra denne mappe:

```sh
npm ci
npm run build
npm run inspector
```

Vælg den moderne protokolæra i Inspector. Til en kontrol, der kun bruger CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Værktøjslisten omfatter `add`, `multiply`, `get_greeting`, og `get_server_info`.
For eksempel, `add` med `a` indstillet til `2` og `b` indstillet til `3` returnerer
`2 + 3 = 5`.

Hvis dit pakkeregister ikke kan finde Inspector 2.18.0, kan du bruge
[vejledningen til at bygge fra kildekoden](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som et alternativ, der kun bruger CLI.

Kald `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, og `get_server_info()`.
`serveStdio(createServer)` håndterer opdagelse og moderne anmodningsindpakninger
(de oplysninger, der følger med hver anmodning). SDK'et tilføjer wire `resultType`
og cachefelter til at beskrive, om svaret er fuldstændigt og kan genbruges; kaldere behøver ikke at
initialisere en MCP-session. Opstartsdiagnostik sendes til stderr, aldrig stdout.

`npm start` venter på JSON-RPC-input og åbner ikke en HTTP-port. En vært
starter normalt selv denne proces. Brug en vært, der understøtter `2026-07-28`
opdagelse, og fastlås den version i stedet for at gå ud fra SDK'ets standardversion.

## Fejlfinding

Hvis Inspector ikke kan starte serveren, skal du kontrollere, at `npm ci` og `npm run build`
er gennemført i denne mappe, før du prøver igen.

## Tjek din forståelse

Åbner `npm start` en HTTP-port? Nej. Serveren venter på stdio-meddelelser.

## Opsummering

En MCP-vært starter serveren som en underproces og udveksler meddelelser via stdio.

## Næste trin

Fortsæt med [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->