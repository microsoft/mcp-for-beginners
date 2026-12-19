# Het MCP App-voorbeeld uitvoeren

Deze les is gericht op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Een lokale MCP-server uitvoeren die interactieve appinterfaces aanbiedt aan een compatibele
host.

## Wat je leert

De server starten, een host verbinden en een toolresultaat en de bijbehorende interface bekijken.

## Vereisten

Voltooi de [MCP Apps-les](../../README.md), gebruik Node.js 26.14.0 LTS en
begin met een volledige kloon van de repository. Je hebt VS Code met Copilot nodig, of de
meegeleverde basis-host en een browser.

## Installeren

1. Ga naar de map *my-app* map
1. Voer `npm ci` uit om de vastgelegde frontend- en backendafhankelijkheden te installeren.

Bouw de backenddeclaraties en de frontend-UI voordat je de server start:

```sh
npm run build
```

De build controleert de backend op typen en schrijft de UI-bundel naar `dist/mcp-app.html`.
Gegenereerde uitvoer wordt niet vastgelegd. Voer `npm test` uit om de
server zonder een host met UI-ondersteuning opnieuw op te bouwen en te testen.

## Backend uitvoeren

`npm start` start twee processen: Vite bouwt de app-UI opnieuw op (`mcp-app.html`)
bij wijzigingen, en `tsx` start de server (`main.ts`). Het script werkt ook op
Windows.

Deze app bestaat uit twee delen: een backendgedeelte en een hostgedeelte.

Start de backend met:

```sh
npm start
```

Hiermee wordt de backend gestart op `http://127.0.0.1:3001/mcp`. Deze biedt `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`en de applicatie
tool met de naam `ping` (niet de verwijderde protocol-pingmethode). Alles behalve `ping`
verwijst naar een UI-resource (`ui://...`) die door een host wordt weergegeven.

Het voorbeeld is alleen toegankelijk via loopback en staat browseroorsprongen toe `http://127.0.0.1:8080`
en `http://localhost:8080`. Maak een doorgestuurde poort niet openbaar. Een externe
implementatie vereist expliciet vertrouwde Host-/Origin-instellingen, HTTPS en
verificatie; implementatie valt buiten deze lokale oefening.

## Optie 1: Test de app in Visual Studio Code

Selecteer terwijl de backend actief is **Copilot** als doelsessie in VS Code.
Voer **MCP: Add Server**, kies **HTTP**, en voer
`http://127.0.0.1:3001/mcp`in. Geef de server een naam, kies **Global** >
**Copilot Global**, en bekijk eventuele vertrouwensmeldingen.

Vraag Copilot om de `get-faq` tool van de server te gebruiken en het toolresultaat te bekijken.
Een host met ondersteuning voor MCP Apps kan de bijbehorende interface weergeven, zoals in dit
eerdere VS Code-voorbeeld:

![FAQ-interface met een antwoord over garantie en een zoekveld.](../../../../../../translated_images/nl/vscode-ui.f2771dcfce25ca0f.webp)

## Optie 2: Test de app met een host

Deze les bevat een kopie van de basis-host uit
<https://github.com/modelcontextprotocol/ext-apps> in
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Deze wordt zelfstandig geïnstalleerd en gebouwd, dus je hoeft de upstream
repository niet te klonen. Die repository bevat meer hosts als je andere wilt uitproberen.

Laat de backend uit de vorige stap actief en voer vervolgens in een aparte terminal het volgende uit:

1. Ga naar *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Installeer de afhankelijkheden:

    ```sh
    npm ci
    ```

1. Bouw en start de host:

    ```sh
    npm start
    ```

    Hiermee wordt de host beschikbaar gemaakt op `http://localhost:8080` (en de sandbox ervan op poort
    8081). Open deze in je browser; er wordt verbinding gemaakt met de backend op
    `http://127.0.0.1:3001/mcp`. De host toont een server- en toolkiezer:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/nl/mcp-app.50dd20a779bea32f.webp)

De meegeleverde host legt `2026-07-28` vast en probeert niet opnieuw met een verouderd SSE-
transport. Gebruik Node.js 26.14.0 LTS en een MCP Apps-host die deze
protocolrevisie ondersteunt.

## De app uitproberen

Probeer de app als volgt:

- Selecteer de **Call Tool** knop terwijl `get-time` is geselecteerd. De geretourneerde
  tijdstempel varieert:

    ![Toolresultaat met een tijdstempel en een laadindicator voor de interface.](../../../../../../translated_images/nl/tool-result.cfec4814ce8e0146.webp)

Controleer het toolresultaat en de weergegeven interface voordat je verdergaat.

## Problemen oplossen

Als de host geen verbinding kan maken, controleer dan of de backend nog actief is op
`http://127.0.0.1:3001/mcp`. Als de interface niet verschijnt, controleer dan of
je host MCP Apps ondersteunt en bekijk het toolresultaat.

## Controleer of je het begrijpt

Biedt het lokale app-voorbeeld productie-authenticatie? Nee. Het is gebonden aan
loopback en heeft aanvullende beveiligingsmaatregelen nodig voordat het extern kan worden geïmplementeerd.

## Samenvatting

Een MCP Apps-host kan de UI-resource weergeven die bij een tool hoort.

## Volgende stappen

Bekijk de [basic host](../../ext-apps/examples/basic-host/README.md) om te leren
hoe deze appinterfaces weergeeft.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->