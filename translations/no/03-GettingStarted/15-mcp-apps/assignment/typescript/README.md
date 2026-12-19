# Oppgave: Stein-saks-papir-app

Denne leksjonen er rettet mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er en stdio-startmal, ikke et sett med filer som skal kopieres over i et annet prosjekt.

## Dette vil du lære

Utvid presentasjonen av et verktøyresultat i en MCP-app.

## Forutsetninger

Se gjennom [MCP Apps-leksjonen](../../README.md) og bruk Node.js 26.14.0 LTS
med en fullstendig kloning av repositoriet.

## Bygg og kjør

Fra denne katalogen:

```sh
cd my-app
npm ci
npm run build
```

Fra `my-app`, konfigurer en moderne vert som støtter MCP Apps, til å starte serveren
med `node --import tsx main.ts`, eller bruk Inspector til å starte og kalle den:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Resultatet angir seier, tap eller uavgjort; serverens valg er tilfeldig.
Verten eller Inspector starter serveren over standard inn- og utdata
(stdio), så ikke kjør en separat `npm start` for den tilkoblingen.

## Utvid appen

Verktøyet `play-rps` viser til den medfølgende `ui://get-time/mcp-app.html` ressursen.
Utvid resultatvisningen i `src/mcp-app.ts`, og bygg deretter på nytt. Bruk det
[fullstendige HTTP-eksempelet](../../code/typescript/README.md) for å koble til den
inkluderte nettleserverten i stedet for å konfigurere en stasjonær stdio-vert.

## Feilsøking

Hvis UI-ressursen ikke kan lastes inn, bygg på nytt fra `my-app` for å generere HTML-koden.
Hvis Inspector ikke kan installere fra registeret ditt, kan du se
[alternativet med bygging fra kildekode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Kontroller forståelsen din

Inneholder denne stdio-startmalen nettleserverten? Nei. Bruk det koblede HTTP-
eksempelet og verten for nettlesertesting.

## Oppsummering

Verten gjengir en appressurs som er koblet til `play-rps` verktøyet.

## Neste steg

Sammenlign endringene dine med det [fullstendige HTTP-eksempelet.](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->