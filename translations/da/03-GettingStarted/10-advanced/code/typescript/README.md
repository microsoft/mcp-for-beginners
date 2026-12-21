# Værktøjshandlere på lavt niveau

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en lokal server med et typet værktøjsregister og request-handlere på lavt niveau.

## Det lærer du

Oplist værktøjer, og validér deres argumenter, før en handler kaldes.

## Forudsætninger

Brug Node.js 26.14.0 LTS og det modulære SDK 2.4.0. Dette eksempel bruger et typet
værktøjsregister og installerer handlere på lavt niveau for strengmetoder `tools/list`
og `tools/call` til `McpServer.server`.
Zod validerer argumenter, før callbacks køres; SDK'et tilføjer den moderne request- og response-envelope.
Gennemgå [avancerede serverlektion](../../README.md) først.

## Installer, byg, og kør

Fra denne mappe:

```sh
npm ci
npm run build
npm start
```

Serveren skriver opstartsdiagnostik til stderr og venter på JSON-RPC på
stdin. Manglende output på stdout er ikke en fejl. Stop den med **Ctrl+C**.

## Test

```sh
npm test
```

Testen bygger eksemplet, kontrollerer aritmetik-callbacks og JSON-skemaer,
og kalder begge værktøjer via den officielle SDK-klient, låst til `2026-07-28`.

Med Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Listen indeholder `add` og `subtract`, som hver kræver numeriske `a` og `b`.
Kaldet returnerer et tekstresultat, der indeholder callbackens svar `3`.
Værktøjsresultatet indeholder også de angivne argumenter; brug ikke-følsomme
værdier, når du prøver eksemplet.

Brug `--tool-name add2` til at prøve et ukendt værktøj eller `--tool-arg a=1 c=2`
for at udelade påkrævede `b`. Inspector kan afvise ukendte navne før dispatch;
et direkte kald når serverens `isError: true` resultat. Ugyldige
argumenter returnerer en værktøjsfejl med Zod-diagnostikken, ikke et vellykket
aritmetisk resultat.

Se [den fælles protokolsuite](../../../tests/javascript/README.md) for
kontrol af rå protokoldata og Inspector-fallback fra den officielle kilde, når et register
ikke indeholder den fastlåste udgivelse.

## Fejlfinding

Hvis en kommando ikke kan finde en bygget fil eller pakke, skal du køre `npm ci` og
`npm run build` i denne mappe, før du prøver igen.

## Tjek din forståelse

Hvad sker der, når en klient udelader et påkrævet argument? Validatoren rapporterer
en værktøjsfejl i stedet for at returnere et aritmetisk resultat.

## Opsummering

Registeret beskriver værktøjer og validerer deres argumenter før dispatch.

## Hvad nu?

Gå tilbage til den [avancerede serverlektion](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->