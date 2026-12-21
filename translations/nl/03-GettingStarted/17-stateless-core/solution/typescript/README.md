# Stateless core in TypeScript

Deze les richt zich op de [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Leer moderne onderhandeling, metadata per aanroep, expliciete handles en round-robin-
routering. Lees de [les en waarschuwing over identiteiten die alleen lokaal gelden](../../README.md)
voordat je de HTTP-modus uitvoert.

## Vereisten en installatie

Gebruik Node.js 26.14.0 en Python 3.13.17 voor de testloper uit de standaardbibliotheek.
In deze map:

```powershell
npm ci
npm run build
```

Modulaire client/server/corepakketten zijn vastgezet op 2.4.0, de Node-adapter op
2.1.2, Zod op 4.6.7 en TypeScript op 6.0.3. De minimale versie voor ondersteuning door de modulaire SDK
is 2.0.0; het voorbeeld gebruikt het nieuwere doel van de repository.

De `cross-spawn` override legt de upstream-releasecommit 7.1.1 vast
`f408280b07671b1c24d22c7282259016da80403a`, volgens de conventie in de repository
voor de gepatchte afhankelijkheid voor het starten van Windows-processen. npm verifieert de
integriteit van het archief in het lockbestand; TLS omzeilen is niet nodig.

## Uitvoeren

```powershell
npm run client
```

De client test een echte STDIO-server met automatische onderhandeling die alleen moderne versies ondersteunt.
Verwacht ontdekking, de twee toolnamen en een resultaat met `guide`.

Laat voor HTTP deze server actief:

```powershell
npm start -- --http
```

In een andere terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Verwacht `guide` in het resultaat. De tests controleren of de geretourneerde replica verschilt
van de replica die bij het aanmaken is verkregen. Stop de server met Ctrl+C.

## Verifiëren

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Verwacht vijf geslaagde tests van `test_protocol.py`, en daarna één geslaagde test van
de gedeelde `test_transcript.py`, en twee vermelde tools. De tests starten en stoppen
hun eigen servers. De herkomst van de API en beperkingen van het bewijs staan in de [les](../../README.md#inspector-and-source-provenance).

## Waarom de server de STDIO-transportlaag omhult

De specificatie zegt dat een server **MUST** antwoorden op een verzoek waarvan het de protocolversie
niet implementeert met `UnsupportedProtocolVersionError` (`-32022`), en dat
elk verzoek afzonderlijk wordt geaccepteerd of afgewezen
([Onderhandeling over de protocolversie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
De `serveStdio` van SDK 2.4.0 controleert de versie alleen wanneer de verbinding wordt geopend.
Na het eerste moderne verzoek geeft de SDK latere verzoeken ongecontroleerd door.

`server.ts` geeft daarom een kleine `VersionCheckedStdio` door aan
`serveStdio`. Deze retourneert `-32022` voor elk verzoek dat een niet-ondersteunde
versie claimt en geeft al het overige door. De gedeelde transcriptie van
`unsupported-version` de stap mislukt zonder deze code. De HTTP-handler controleert elk
verzoek al, dus heeft geen wrapper nodig. De
[migratiekaart voor TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
bevat de details.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->