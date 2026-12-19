# Praktisk JavaScript-server

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug Node.js `26.14.0`, `@modelcontextprotocol/server` og en testklient `2.4.0`,
og Zod `4.6.7`. Dette er en mulighed i
[lektionen om praktisk implementering](../../README.md), anslået til 60–120
minutter eksklusive opsætning og downloads. Du skal kende grundlæggende JavaScript og MCP-værktøjer.
Du kommer til at køre serveren, afprøve et værktøj og en ressource samt identificere, hvilke
svar der er simulerede.
SDK'et er biblioteket, der bruges til at bygge serveren. En ressourceskabelon definerer
adresser med en variabel del; skemavalidering kontrollerer, at værktøjets argumenter
har den forventede struktur. En overvågningshændelse er en meddelelse, programmet udsender
for at registrere, hvad der skete.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) demonstrerer et fuldførelsesværktøj, en parametriseret
`search://{query}` ressource, skemavalidering og lokale overvågningshændelser.
Modelidentifikatoren er `demo-model`: svar, tokenantal og forsinkelser er
simulerede. Der kontaktes ingen AI- eller søgetjeneste, og dette er ikke et eksempel på streaminggenerering. Tokens er tekststykker, som en model bruger; dette eksempels
tokenantal er simulerede, ikke målinger af modelbrug.
Tokenantallene er simulerede, ikke målinger af modelbrug.

## Installation og kørsel

Fra denne mappe:

```powershell
npm ci
npm start
```

Serveren venter på en klient via standardinput/output (stdio). Skriv ikke
shellkommandoer i den. Logfiler sendes til standardfejl (stderr); standardoutput
(stdout) er forbeholdt MCP-meddelelser.
Tryk på Ctrl+C for at stoppe serveren. Hvis du vil afprøve den uden Inspector, skal du stoppe den
og køre den fælles testsuite nedenfor; suiten starter sin egen server.

Implementeringen bruger SDK'ets `registerTool` og `registerResource`
metoder. `serveStdio` starter kommunikationen med den aktuelle protokol og
afviser ældre forbindelsesåbninger. En liste over understøttede versioner alene
vælger ikke, hvordan meddelelser sendes.

## Kør de fælles protokoltests

Suiten starter både denne server og TypeScript-varianten, der er bygget:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Opdagelse lader en klient finde ud af, hvad serveren understøtter. De fire tests
afprøver faktisk opdagelse, fuldførelsesværktøjet, ugyldige model
input, ressourceskabeloner og læsninger, ensartet værktøjsliste, anmodnings- og
cachemetadata, ikke-understøttede versioner og fraværet af ældre handshakes. Cachemetadata
beskriver, om et resultat må gemmes og genbruges.
De bruger det officielle SDK og rå stdio-meddelelser, ikke en simuleret protokol.
Forvent fire beståede tests og ingen fejl. Hvis `npm ci` fejler, skal du kontrollere Nodes
version og forbindelsen til pakkeregistret. Hvis suiten ikke kan finde
TypeScript-buildet, skal du gentage installationen og build-trinnene, før du kører `npm test`.

## Undersøg serveren

Følg først [vejledningen til opsætning af Inspector CLI](../../README.md#inspector-cli-setup) først.
Fra denne mappe:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Inspector-kommandoer, der køres ad hoc, bruger ellers som standard den ældre protokolgeneration.
Dette eksempel har ingen ekstern lytter eller OAuth-implementering. OAuth er et
rammeværk til at give adgang til tjenester; her er tillidsgrænsen den
lokale proces, der starter serveren.

## Kontrollér og fortsæt

Find `completion` registreringen i [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Hvad
returnerer den uden at kontakte en model?

Serveren validerer værktøjsinput og stiller en ressourceskabelon til rådighed; både dens
fuldførelses- og søgesvar er simulerede. Gå tilbage til
[lektionsøvelsen](../../README.md#exercise) eller prøv
[paginering](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->