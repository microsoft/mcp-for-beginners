# TypeScript-stdio-server

Den här lektionen riktar in sig på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en lokal MCP-server som kommunicerar via standardinmatning och standardutmatning.
Värden startar servern som en underprocess och utbyter strukturerade JSON-RPC
förfrågningar och svar via dessa strömmar.

## Det här får du lära dig

Upptäck och anropa verktyg med stdio-transporten.

## Förkunskaper

Använd Node.js 26.14.0 LTS och det modulära SDK:t 2.4.0.
Det här exemplet hör till [stdio-lektionen](../../README.md).

## Konfigurera och kör

Från den här katalogen:

```sh
npm ci
npm run build
npm run inspector
```

Välj den moderna protokolleran i Inspector. För en kontroll enbart via CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Verktygslistan innehåller `add`, `multiply`, `get_greeting`, och `get_server_info`.
Till exempel, `add` med `a` inställt på `2` och `b` inställt på `3` returnerar
`2 + 3 = 5`.

Om ditt paketregister inte hittar Inspector 2.18.0 kan du använda
[instruktionerna för att bygga från källkod](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som ett alternativ enbart via CLI.

Anropa `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, och `get_server_info()`.
`serveStdio(createServer)` hanterar upptäckt och moderna förfrågningskuvert
(informationen som medföljer varje förfrågan). SDK:t lägger till wire- `resultType`
och cachefält för att beskriva hur fullständiga svaren är och om de kan återanvändas; anropare
initierar inte någon MCP-session. Startdiagnostik skickas till stderr, aldrig stdout.

`npm start` väntar på JSON-RPC-indata och öppnar ingen HTTP-port. En värd
startar vanligtvis den här processen själv. Använd en värd som stöder `2026-07-28`
upptäckt och lås fast den versionen i stället för att förlita dig på SDK:ts standardversion.

## Felsökning

Om Inspector inte kan starta servern kontrollerar du att `npm ci` och `npm run build`
har slutförts i den här katalogen innan du försöker igen.

## Kontrollera dina kunskaper

Öppnar `npm start` en HTTP-port? Nej. Servern väntar på stdio-meddelanden.

## Sammanfattning

En MCP-värd startar servern som en underprocess och utbyter meddelanden via stdio.

## Nästa steg

Fortsätt med [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->