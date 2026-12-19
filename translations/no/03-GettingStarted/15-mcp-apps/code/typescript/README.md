# Kjør MCP App-eksempelet

Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en lokal MCP-server som tilbyr interaktive appgrensesnitt til en kompatibel
vert.

## Dette lærer du

Start serveren, koble til en vert, og undersøk et verktøyresultat og grensesnittet.

## Forutsetninger

Fullfør [MCP Apps-leksjonen](../../README.md), bruk Node.js 26.14.0 LTS, og
start fra en fullstendig klone av repositoriet. Du trenger VS Code med Copilot eller den
inkluderte enkle verten og en nettleser.

## Installer

1. Gå til *my-app* mappa
1. Kjør `npm ci` for å installere de låste avhengighetene for frontend og backend.

Bygg backend-deklarasjonene og frontend-grensesnittet før du starter serveren:

```sh
npm run build
```

Byggingen typekontrollerer backend og skriver UI-pakken til `dist/mcp-app.html`.
Genererte filer er ikke inkludert i repositoriet. Kjør `npm test` for å bygge på nytt og prøve ut
serveren uten en vert med støtte for brukergrensesnitt.

## Kjør backend

`npm start` kjører to prosesser: Vite bygger appens brukergrensesnitt på nytt (`mcp-app.html`)
og `tsx` kjører serveren (`main.ts`). Skriptet fungerer også på
Windows.

Denne appen har to deler, en backend-del og en vert-del.

Start backend ved å kjøre:

```sh
npm start
```

Dette starter backend på `http://127.0.0.1:3001/mcp`. Den eksponerer `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, og applikasjonens
verktøy kalt `ping` (ikke den fjernede protokollmetoden ping). Alle unntatt `ping`
lenker til en UI-ressurs (`ui://...`) som en vert gjengir.

Eksempelet er begrenset til loopback og tillater nettleseropprinnelsene `http://127.0.0.1:8080`
og `http://localhost:8080`. Ikke gjør en videresendt port offentlig. En ekstern
utrulling krever eksplisitte pålitelige Host-/og Origin-innstillinger, HTTPS og
autentisering; utrulling inngår ikke i denne lokale øvelsen.

## Alternativ 1: Test appen i Visual Studio Code

Når backend kjører, velger du **Copilot** som mål for VS Code-økten.
Kjør **MCP: Add Server**, velg **HTTP**, og skriv inn
`http://127.0.0.1:3001/mcp`. Gi serveren et navn, velg **Global** >
**Copilot Global**, og gå gjennom eventuelle tillitsforespørsler.

Be Copilot bruke serverens `get-faq` verktøy, og undersøk verktøyresultatet.
En vert med støtte for MCP Apps kan gjengi det tilhørende grensesnittet, slik som i dette
tidligere VS Code-eksempelet:

![FAQ-grensesnitt som viser et svar om garanti og et søkefelt.](../../../../../../translated_images/no/vscode-ui.f2771dcfce25ca0f.webp)

## Alternativ 2: Test appen med en vert

Denne leksjonen inneholder en kopi av den enkle verten fra
<https://github.com/modelcontextprotocol/ext-apps> i
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Den installeres og bygges på egen hånd, så du trenger ikke å klone oppstrøms-
repositoriet. Det repositoriet inneholder flere verter hvis du vil prøve andre.

La backend fra forrige trinn kjøre, og åpne deretter en separat terminal:

1. Gå til *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Installer avhengighetene:

    ```sh
    npm ci
    ```

1. Bygg og start verten:

    ```sh
    npm start
    ```

    Dette serverer verten på `http://localhost:8080` (og sandkassen dens på port
    8081). Åpne den i nettleseren; den kobler til backend på
    `http://127.0.0.1:3001/mcp`. Verten viser en server- og verktøyvelger:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/no/mcp-app.50dd20a779bea32f.webp)

Den inkluderte verten låser `2026-07-28` og prøver ikke på nytt med en eldre SSE-
transport. Bruk Node.js 26.14.0 LTS og en MCP Apps-vert som støtter denne
protokollrevisjonen.

## Test appen

Prøv appen på følgende måte:

- Velg **Call Tool** -knappen med `get-time` valgt. Det returnerte
  tidsstempelet varierer:

    ![Verktøyresultat som viser et tidsstempel og en lasteindikator for grensesnittet.](../../../../../../translated_images/no/tool-result.cfec4814ce8e0146.webp)

Kontroller verktøyresultatet og det gjengitte grensesnittet før du fortsetter.

## Feilsøking

Hvis verten ikke kan koble til, kontroller at backend fortsatt kjører på
`http://127.0.0.1:3001/mcp`. Hvis grensesnittet ikke vises, bekreft at
verten støtter MCP Apps, og undersøk verktøyresultatet.

## Kontroller forståelsen din

Gir det lokale appeksempelet autentisering for produksjon? Nei. Det binder seg til
loopback og trenger ytterligere kontroller før ekstern utrulling.

## Oppsummering

En MCP Apps-vert kan gjengi UI-ressursen som er knyttet til et verktøy.

## Hva nå

Se gjennom [grunnleggende vert](../../ext-apps/examples/basic-host/README.md) for å lære
hvordan den gjengir appgrensesnitt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->