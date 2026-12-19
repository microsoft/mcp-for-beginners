# Opgave: sten-saks-papir-app

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er et stdio-startprojekt, ikke et sæt filer, der skal kopieres over i et andet projekt.

## Det lærer du

Udvid præsentationen af et værktøjsresultat i en MCP-app.

## Forudsætninger

Gennemgå [lektionen om MCP Apps](../../README.md) og brug Node.js 26.14.0 LTS
med en fuld kloning af repository'et.

## Byg og kør

Fra denne mappe:

```sh
cd my-app
npm ci
npm run build
```

Fra `my-app`konfigurer en moderne vært med MCP Apps-understøttelse til at starte serveren
med `node --import tsx main.ts`eller brug Inspector til at starte den og kalde den:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Resultatet angiver en sejr, et nederlag eller uafgjort; serverens valg er tilfældigt.
Værten eller Inspector starter serveren via standard input og output
(stdio), så start ikke en separat `npm start` til den forbindelse.

## Udvid appen

Det `play-rps` -værktøj linker til den medfølgende `ui://get-time/mcp-app.html` ressource.
Udvid præsentationen af resultatet i `src/mcp-app.ts`, og byg derefter igen. Brug
[komplette HTTP-eksempel](../../code/typescript/README.md) til at forbinde den
inkluderede browservært i stedet for at konfigurere en stdio-vært til desktop.

## Fejlfinding

Hvis UI-ressourcen ikke kan indlæses, skal du bygge igen fra `my-app` for at generere dens HTML.
Hvis Inspector ikke kan installeres fra dit pakke-registry, kan du se
[alternativet med bygning fra kildekoden](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Test din forståelse

Indeholder dette stdio-startprojekt browserværten? Nej. Brug det linkede HTTP
eksempel og dets vært til test i browseren.

## Opsummering

Værten gengiver en appressource, der er knyttet til `play-rps` værktøjet.

## Næste skridt

Sammenlign dine ændringer med det [komplette HTTP-eksempel](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->