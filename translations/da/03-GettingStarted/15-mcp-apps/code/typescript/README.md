# Kør MCP App-eksemplet

Denne lektion er rettet mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en lokal MCP-server, der leverer interaktive appgrænseflader til en kompatibel
vært.

## Det lærer du

Start serveren, opret forbindelse til en vært, og undersøg et værktøjsresultat og dets grænseflade.

## Forudsætninger

Gennemfør [MCP Apps-lektionen](../../README.md), brug Node.js 26.14.0 LTS, og
start med en fuld klon af repositoriet. Du skal bruge VS Code med Copilot eller den
medfølgende grundlæggende vært og en browser.

## Installer

1. Gå til *my-app* mappen
1. Kør `npm ci` for at installere de fastlåste frontend- og backend-afhængigheder.

Byg backend-deklarationerne og frontend-brugergrænsefladen, før du starter serveren:

```sh
npm run build
```

Bygningen typekontrollerer backend og skriver UI-pakken til `dist/mcp-app.html`.
Genereret output indgår ikke i commit. Kør `npm test` for at genopbygge og afprøve
serveren uden en vært, der understøtter brugergrænseflader.

## Kør backend

`npm start` starter to processer: Vite genopbygger appens brugergrænseflade (`mcp-app.html`)
ved ændringer, og `tsx` starter serveren (`main.ts`). Scriptet fungerer også på
Windows.

Denne app består af to dele: en backenddel og en værtsdel.

Start backend ved at kalde:

```sh
npm start
```

Dette starter backend på `http://127.0.0.1:3001/mcp`. Den eksponerer `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, og applikationens
værktøj med navnet `ping` (ikke den fjernede protokol-pingmetode). Alle undtagen `ping`
linker til en UI-ressource (`ui://...`) som en vært gengiver.

Eksemplet er kun til loopback og tillader browseroprindelser `http://127.0.0.1:8080`
og `http://localhost:8080`. Gør ikke en videresendt port offentlig. En ekstern
implementering kræver eksplicitte, betroede Host-/og Origin-indstillinger, HTTPS og
godkendelse; implementering er ikke en del af denne lokale øvelse.

## Mulighed 1: Test appen i Visual Studio Code

Når backend kører, skal du vælge **Copilot** som sessionsmål i VS Code.
Kør **MCP: Add Server**, vælg **HTTP**, og indtast
`http://127.0.0.1:3001/mcp`. Navngiv serveren, vælg **Global** >
**Copilot Global**, og gennemgå eventuelle tillidsforespørgsler.

Bed Copilot om at bruge serverens `get-faq` værktøj, og undersøg værktøjsresultatet.
En vært med understøttelse af MCP Apps kan gengive den tilhørende grænseflade, som i dette
tidligere VS Code-eksempel:

![FAQ-grænseflade, der viser et svar om garanti og et forespørgselsfelt.](../../../../../../translated_images/da/vscode-ui.f2771dcfce25ca0f.webp)

## Mulighed 2: Test appen med en vært

Denne lektion indeholder en kopi af den grundlæggende vært fra
<https://github.com/modelcontextprotocol/ext-apps> i
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Den installeres og bygges selvstændigt, så du behøver ikke klone upstream-
repositoriet. Dette repository indeholder flere værter, hvis du vil prøve andre.

Lad backend fra det forrige trin køre, og åbn derefter en separat terminal:

1. Gå til *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Installer afhængigheder:

    ```sh
    npm ci
    ```

1. Byg og start værten:

    ```sh
    npm start
    ```

    Dette serverer værten på `http://localhost:8080` (og dens sandbox på port
    8081). Åbn den i browseren; den opretter forbindelse til backend på
    `http://127.0.0.1:3001/mcp`. Værten viser en server- og værktøjsvælger:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/da/mcp-app.50dd20a779bea32f.webp)

Den medfølgende vært fastlåser `2026-07-28` og forsøger ikke igen med en ældre SSE-
transport. Brug Node.js 26.14.0 LTS og en MCP Apps-vært, der understøtter denne
protokolrevision.

## Afprøv appen

Prøv appen på følgende måde:

- Vælg **knappen Call Tool** med `get-time` valgt. Det returnerede
  tidsstempel varierer:

    ![Værktøjsresultat, der viser et tidsstempel og en indlæsningsindikator for grænsefladen.](../../../../../../translated_images/da/tool-result.cfec4814ce8e0146.webp)

Kontrollér værktøjsresultatet og den gengivne grænseflade, før du fortsætter.

## Fejlfinding

Hvis værten ikke kan oprette forbindelse, skal du kontrollere, at backend stadig kører på
`http://127.0.0.1:3001/mcp`. Hvis grænsefladen ikke vises, skal du bekræfte, at
din vært understøtter MCP Apps, og undersøge værktøjsresultatet.

## Test din forståelse

Giver det lokale appeksempel godkendelse til produktion? Nej. Det binder til
loopback og kræver yderligere sikkerhedsforanstaltninger før ekstern implementering.

## Opsummering

En MCP Apps-vært kan gengive den UI-ressource, der er knyttet til et værktøj.

## Hvad nu?

Gennemgå [basic host](../../ext-apps/examples/basic-host/README.md) for at lære
hvordan den gengiver appgrænseflader.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->