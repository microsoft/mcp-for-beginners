# Kör MCP App-exemplet

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en lokal MCP-server som tillhandahåller interaktiva appgränssnitt till en kompatibel
värd.

## Det här får du lära dig

Starta servern, anslut en värd och granska ett verktygsresultat och dess gränssnitt.

## Förkunskaper

Slutför [MCP Apps-lektionen](../../README.md), använd Node.js 26.14.0 LTS och
börja från en fullständig klon av kodarkivet. Du behöver VS Code med Copilot eller den
medföljande grundläggande värden och en webbläsare.

## Installera

1. Gå till mappen *my-app* mappen
1. Kör `npm ci` för att installera de låsta beroendena för frontend och backend.

Bygg backenddeklarationerna och frontendgränssnittet innan du startar servern:

```sh
npm run build
```

Bygget typkontrollerar backend och skriver UI-paketet till `dist/mcp-app.html`.
Genererad utdata checkas inte in. Kör `npm test` för att bygga om och testa
servern utan en värd som kan visa gränssnitt.

## Kör backend

`npm start` startar två processer: Vite bygger om appens gränssnitt (`mcp-app.html`)
vid ändringar, och `tsx` startar servern (`main.ts`). Skriptet fungerar också på
Windows.

Den här appen har två delar: en backenddel och en värddel.

Starta backend genom att anropa:

```sh
npm start
```

Detta startar backend på `http://127.0.0.1:3001/mcp`. Den exponerar `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, och applikationens
verktyg med namnet `ping` (inte den borttagna protokollmetoden ping). Alla utom `ping`
länkar till en UI-resurs (`ui://...`) som en värd återger.

Exemplet är endast för loopback och tillåter webbläsarursprungen `http://127.0.0.1:8080`
och `http://localhost:8080`. Gör inte en vidarebefordrad port offentlig. En fjärr
distribution kräver uttryckliga inställningar för betrodd Host/Origin, HTTPS och
autentisering; distribution ingår inte i den här lokala övningen.

## Alternativ 1: Testa appen i Visual Studio Code

Med backend igång väljer du **Copilot** som sessionsmål i VS Code.
Kör **MCP: Add Server**, välj **HTTP**, och ange
`http://127.0.0.1:3001/mcp`. Ge servern ett namn och välj **Global** >
**Copilot Global**, och granska eventuella förtroendefrågor.

Be Copilot använda serverns `get-faq` verktyg och granska verktygsresultatet.
En värd med stöd för MCP Apps kan återge det tillhörande gränssnittet, som i det här
tidigare VS Code-exemplet:

![FAQ-gränssnitt som visar ett garantisvar och ett sökfält.](../../../../../../translated_images/sv/vscode-ui.f2771dcfce25ca0f.webp)

## Alternativ 2: Testa appen med en värd

Den här lektionen innehåller en kopia av den grundläggande värden från
<https://github.com/modelcontextprotocol/ext-apps> i
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Den installeras och byggs på egen hand, så du behöver inte klona det uppströms
kodarkivet. Det kodarkivet innehåller fler värdar om du vill prova andra.

Låt backend från föregående steg fortsätta köras och öppna sedan en separat terminal:

1. Gå till *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Installera beroendena:

    ```sh
    npm ci
    ```

1. Bygg och starta värden:

    ```sh
    npm start
    ```

    Detta visar värden på `http://localhost:8080` (och dess sandlåda på port
    8081). Öppna den i webbläsaren; den ansluter till backend på
    `http://127.0.0.1:3001/mcp`. Värden visar en server- och verktygsväljare:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/sv/mcp-app.50dd20a779bea32f.webp)

Den medföljande värden låser `2026-07-28` och försöker inte igen med en äldre SSE-
transport. Använd Node.js 26.14.0 LTS och en MCP Apps-värd som stöder den här
protokollrevisionen.

## Testa appen

Prova appen på följande sätt:

- Välj knappen **Call Tool** med `get-time` markerad. Den returnerade
  tidsstämpeln varierar:

    ![Verktygsresultat som visar en tidsstämpel och en laddningsindikator för gränssnittet.](../../../../../../translated_images/sv/tool-result.cfec4814ce8e0146.webp)

Kontrollera verktygsresultatet och det återgivna gränssnittet innan du fortsätter.

## Felsökning

Om värden inte kan ansluta kontrollerar du att backend fortfarande körs på
`http://127.0.0.1:3001/mcp`. Om gränssnittet inte visas kontrollerar du att
värden har stöd för MCP Apps och granskar verktygsresultatet.

## Kontrollera vad du har lärt dig

Ger det lokala appexemplet autentisering för produktion? Nej. Det är bundet till
loopback och behöver ytterligare skydd innan fjärrdistribution.

## Sammanfattning

En MCP Apps-värd kan återge den UI-resurs som är kopplad till ett verktyg.

## Nästa steg

Läs igenom [basic host](../../ext-apps/examples/basic-host/README.md) för att lära dig
hur den återger appgränssnitt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->