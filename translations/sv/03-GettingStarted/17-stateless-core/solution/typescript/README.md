# Tillståndslös kärna i TypeScript

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lär dig modern förhandling, metadata per anrop, explicita handtag och round-robin-
routning. Läs lektionen [och varningen om identitet som endast gäller lokalt](../../README.md)
innan du kör HTTP-läget.

## Förkunskaper och konfiguration

Använd Node.js 26.14.0 och Python 3.13.17 för standardbibliotekets testkörning.
I den här katalogen:

```powershell
npm ci
npm run build
```

Modulär klient/server/core-paket är låsta till 2.4.0, Node-adaptern till
2.1.2, Zod till 4.6.7 och TypeScript till 6.0.3. Den lägsta versionen som stöds av det modulära SDK:t
är 2.0.0; exemplet använder det nyare målet för repositoryt.

Åsidosättningen `cross-spawn` låser fast uppströmsversionens 7.1.1-release-commit
`f408280b07671b1c24d22c7282259016da80403a`, enligt repositoryts konvention
för det korrigerade beroendet för processstart i Windows. npm verifierar
låsfilens arkivintegritet; ingen kringgång av TLS behövs.

## Kör

```powershell
npm run client
```

Klienten sonderar en riktig STDIO-server med automatisk förhandling enbart för moderna versioner.
Förvänta dig upptäckt, de två verktygsnamnen och ett resultat som innehåller `guide`.

För HTTP ska du låta den här servern vara igång:

```powershell
npm start -- --http
```

I en annan terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Förvänta dig `guide` i resultatet. Testerna verifierar att den returnerade replikan skiljer sig
från skapandereplikan. Stoppa servern med Ctrl+C.

## Verifiera

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Förvänta dig fem godkända tester från `test_protocol.py`, följt av ett godkänt test från
den delade `test_transcript.py`, och två listade verktyg. Testerna startar och stoppar
sina egna servrar. API-proveniens och begränsningar i underlaget beskrivs i [lektionen](../../README.md#inspector-and-source-provenance).

## Därför omsluter servern STDIO-transporten

Specifikationen säger att en server **MÅSTE** besvara en begäran vars protokollversion den
inte stöder med `UnsupportedProtocolVersionError` (`-32022`), och att
den accepterar eller avvisar varje begäran oberoende
([Förhandling av protokollversion](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0:s `serveStdio` kontrollerar versionen enbart när anslutningen öppnas.
Efter den första moderna begäran skickar den vidare senare begäranden utan kontroll.

`server.ts` skickar därför en liten `VersionCheckedStdio` transport till
`serveStdio`. Den returnerar `-32022` för varje begäran som anger en version som inte stöds
och vidarebefordrar allt annat. Det delade transkriptets
`unsupported-version` steg misslyckas utan den. HTTP-hanteraren kontrollerar redan varje
begäran, så den behöver ingen wrapper.
[TypeScript-migreringskortet](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
innehåller detaljerna.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->