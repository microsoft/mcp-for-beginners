# Kontrol af JavaScript- og TypeScript-protokoller

Denne lektion er målrettet [MCP-specifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Det lærer du

Brug denne valgfrie referencetekst på mellemniveau sammen med
[Test og fejlfinding](../../08-testing/README.md).
Den indgår i lektionens estimerede varighed på 45–90 minutter, eksklusive opsætning.
Du kører eksemplerne på testene og kontrollerer derefter, om serverne svarer korrekt
til en rigtig MCP-klient.

## Forudsætninger

Gennemfør [Den første TypeScript-server](../../01-first-server/solution/typescript/README.md).
Se
[Grundlæggende begreber](../../../01-CoreConcepts/README.md).
Brug Node.js 26.14.0 LTS og npm. Kommandoerne nedenfor bruger Bash (Git Bash på
Windows) fra roden af lageret. Læs [Modul 02](../../../02-Security/README.md)
før du arbejder med godkendelseseksemplerne. Testene kræver ikke rigtige legitimationsoplysninger.

## Sådan fungerer kontrollerne

Hvert eksempel har sine egne afhængigheder. Den fælles runner importerer SDK 2.4.0
fra eksemplet first-server i stedet for at installere endnu en kopi. Node
adapteren er 2.1.2; eksempler, der bruger MCP Apps-udvidelsen, fastlåser version 2.0.4.

## Trin 1: Installer og byg

Installer de nøjagtige pakker fra hver lockfil, før du bygger. Den overordnede
[MCP Apps](../../15-mcp-apps/README.md) launcher bygger `my-app` også, så begge
skal have deres pakker installeret først. Kør denne blok i Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Trin 2: Test de enkelte eksempler

Kør eksemplernes egne test fra roden af lageret:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Trin 3: Test serverne samlet

Kør den fælles protokolsuite én gang fra roden af lageret:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Se efter nul fejl i Nodes endelige testoversigt. Hvis runneren rapporterer
en manglende SDK-pakke eller `build/index.js`, så kontrollér, hvilket eksempel fejlen
nævner. Gennemfør begge løkker i trin 1, før du kører trin 3 igen.

Runneren starter ni servere, der bruger standardinput og -output (stdio),
tre HTTP-mål og en testvært til MCP Apps. Klienterne bruger
`2026-07-28` revisionen uden at falde tilbage til en ældre version. De finder
funktioner, oplister og kalder værktøjer og læser ressourcer, skabeloner og prompts,
hvor det er muligt. Andre kontroller undersøger meddelelserne direkte: for eksempel
returnerer en ikke-understøttet version `-32022` og returneres en manglende ressource `-32602`.

Den samme suite transpilerer og kører den faktiske selvstændige
`02-client/client_example_typescript.ts`, og kører også den byggede grundlæggende
klient.

HTTP-kontrollerne dækker routingheadere, lokale Host- og Origin-kontroller,
godkendelsesfejl og tokentjek fra
[Enkel godkendelse](../../11-simple-auth/README.md):
scope, bruger, udsteder, målgruppe og udløb. De kontrollerer også
fraværet af protokolsessionsheadere og bekræfter, at der ikke findes nogen selvstændig
GET-strøm.
JWT-øvelsen bruger filnavne, der er angivet eksplicit, ikke forbindelsestilstand.
Det selvstændige JWT-laboratorium er en øvelse i tokensignering, ikke en MCP-server.

Modelklienttestene simulerer udbyderen, mens den rigtige MCP-server kører.
Der kræves ingen cloud-legitimationsoplysninger, udrulning eller betalingstjenester.
Browservisning, livekald til udbydere, eksterne editorintegrationer og
container/cloud-udrulning kræver særskilt verificering.

## Inspector

Brug Inspector 2.18.0 med `--protocol-era modern`. Hvis et register returnerer 404
for denne version, skal du bygge den
[officielle udgivelse](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
i stedet for at erstatte den med en ældre pakke. SDK-test er ikke Inspector-kørsler.

Inspector forenkler det output, den viser. De fælles test kontrollerer også
felterne i de oprindelige protokolmeddelelser.

## Tjek din forståelse

Betyder en bestået modelklienttest, at din liveudbyder er konfigureret?
Nej. Modelsvaret er simuleret; klienten kalder stadig en rigtig lokal
MCP-server.

## Opsummering og næste trin

De målrettede test kontrollerer de enkelte eksempler. Den fælles suite kontrollerer de
meddelelser, som klienter og servere udveksler. Vend tilbage til
[Test og fejlfinding](../../08-testing/README.md) for at planlægge din egen test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->