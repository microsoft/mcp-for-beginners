# Praktisk TypeScript-server

Denne lektion er rettet mod [MCP-specifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`og Zod
`4.6.7`. Dette er én mulighed i den
[praktiske implementeringslektion](../../README.md), anslået til 60–120
minutter eksklusive opsætning og downloads. Du bør kende grundlæggende TypeScript og MCP-værktøjer.
Du bygger og kører serveren, afprøver dens typede værktøj og ressource og
finder ud af, hvilke svar der er simulerede.
SDK'et er det bibliotek, der bruges til at bygge serveren. En ressourceskabelon definerer
adresser med en variabel del, og validering kontrollerer typerne for værktøjsargumenter.
Overvågningshændelser er beskeder, som programmet udsender for at registrere, hvad der skete.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) demonstrerer typet værktøjsregistrering, validering,
overvågningshændelser og `test://{query}` ressourceskabelonen. Dens `demo-model`
fuldførelses- og søgeresultater er simulerede; der kræves ingen legitimationsoplysninger til en udbyder.
Fuldførelsesmulighederne udgør ikke en reel implementering af streaming eller
modelgenerering.

## Installér, byg og kør

Fra denne mappe:

```powershell
npm ci
npm run build
npm start
```

Serveren venter på en klient via standard input/output (stdio). Den bruger
`serveStdio` til at starte den aktuelle protokol og afvise ældre forbindelsesåbninger.
Logfiler sendes til standardfejl (stderr), ikke standardoutput (stdout),
, som bærer protokolmeddelelserne.
Tryk på Ctrl+C for at stoppe den. Hvis du vil afprøve den uden Inspector, skal du stoppe den og køre
de delte tests nedenfor; de starter deres egen server.

## Test begge Node-implementeringer

Den fælles testpakke ligger i
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Installér også dens klientafhængighed:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Med opdagelse kan en klient finde ud af, hvad serveren understøtter. De fire kontroller starter
begge servere og dækker opdagelse, værktøjs- og ressourcehandlinger, ugyldige modeller
og ikke-understøttede versioner. De undersøger også
resultat- og cachemetadata: cachemetadata beskriver, om et resultat må
gemmes og genbruges.
Forvent fire beståede tests og ingen fejl. Hvis en afhængighed mangler, skal du kontrollere
at `npm ci` blev installeret i begge mapper. Hvis buildet mangler, skal du køre
`npm run build` i denne mappe.

## Undersøg den kompilerede server

Følg først [opsætningen af Inspector CLI](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Eksemplet har ingen HTTP-lytter eller OAuth-implementering. OAuth er et
framework til at give adgang til tjenester. Gør ikke denne subprocess-transport
til en fjerntjeneste uden godkendelse.

## Kontrollér og fortsæt

Find den typede `completion` registrering i [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Hvad returnerer den uden at kontakte en model?

Serveren bruger typet værktøjsregistrering og validerer input. Dens fuldførelses-
og ressourceresultater er simulerede; der kontaktes ingen udbyder. Gå tilbage til
[lektionsøvelsen](../../README.md#exercise) eller prøv
[sideinddeling](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->