# Invoer met meerdere heen-en-terug-rondes in TypeScript

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Leer getypeerde hulpfuncties voor elicitation, ondertekende status, expliciete gebruikersinvoer en een nieuwe poging
met een nieuwe ID. Lees de [grenzen voor identiteit en replay](../../README.md#protect-continuation-state).

## Vereisten en installatie

Gebruik Node.js 26.14.0 en Python 3.13.17 voor de test-runner uit de standaardbibliotheek.
In deze map:

```powershell
npm ci
npm run build
```

Modulaire client/server/core-pakketten zijn vastgezet op 2.4.0, de Node-adapter op
2.1.2, Zod op 4.6.7 en TypeScript op 6.0.3. De minimale ondersteunde versie van de modulaire SDK
is 2.0.0; dit voorbeeld gebruikt het nieuwere doel van de repository.

De `cross-spawn` override legt de upstream-releasecommit 7.1.1 vast
`f408280b07671b1c24d22c7282259016da80403a`, volgens de conventie in de repository
voor de gepatchte afhankelijkheid voor het starten van processen in Windows. npm controleert de
archiefintegriteit van het lockbestand; een TLS-omweg is niet nodig.

## Uitvoeren

```powershell
npm run client
```

Verwacht `input_required: original request has ended`. Typ `brief` wanneer daarom wordt gevraagd.
De `complete:` inhoudsarray bevat `brief note about MCP`.
Herhaal met `decline` of `cancel`; verwacht een foutresultaat zonder notitie.

Houd deze server actief voor HTTP:

```powershell
npm start -- --http
```

In een andere terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

De interactie is hetzelfde. Stop de server met Ctrl+C.

## Controleren

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Verwacht vijf geslaagde tests en de `preview_note` tool. Tests starten en stoppen
hun eigen servers. Inspector controleert de ontdekking; de SDK-clienttests oefenen
de volledige heen-en-terugronde. Zie [API-bronnen en bewijsmateriaal](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->