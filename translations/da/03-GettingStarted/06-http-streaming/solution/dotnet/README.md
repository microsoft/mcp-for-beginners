# .NET Streamable HTTP-server

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med det officielle C# SDK 2.4.1.

Kør en lokal beregnerserver via Streamable HTTP.

## Det lærer du

Find og kald et HTTP-servers additionsværktøj.

## Forudsætninger

Brug [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) og [Node.js 26.14.0 LTS](https://nodejs.org/) (til Inspector 2.18.0).
Kør kommandoerne nedenfor fra denne mappe.
Se nærmere på [lektionen om Streamable HTTP](../../README.md).

SDK'et håndterer tilstandsløse anmodninger med `server/discover`, versions- og kapabilitetsmetadata for hver anmodning samt `resultType` felter. Aktuelle HTTP-klienter sender `Mcp-Method` og, ved værktøjskald, `Mcp-Name`; der er intet initialiseringshandshake eller nogen protokolsession.

## -1- Installer afhængighederne

```bash
dotnet restore
```

## -2- Kør eksemplet

```bash
dotnet run
```

Serveren lytter på `127.0.0.1:3001` som standard og leverer MCP via Streamable
HTTP på `/mcp`. Den standardmæssige Host-tilladelsesliste tillader kun loopback-navne og
adresser. Anmodninger uden en `Origin` header accepteres; en angivet
`Origin` skal nøjagtigt svare til anmodningens scheme og authority. Denne lokale
demo har ingen autentificering. Tilføj HTTPS og autorisation, og konfigurer
`AllowedHosts` til dit udrulningsværtsnavn, før du gør den tilgængelig eksternt.

## -3- Test eksemplet

Åbn en separat terminal, før du kører nedenstående, og (sørg for, at serveren stadig kører).

Mens serveren kører i én terminal, skal du åbne en anden terminal og køre følgende kommando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Dette skulle starte en webserver med en visuel grænseflade, hvor du kan teste eksemplet.

> Vælg **Streamable HTTP** som transporttype, og angiv URL'en `http://127.0.0.1:3001/mcp`.

Når serveren er tilsluttet: 

- prøv at få vist værktøjerne, og kør `add_numbers`, med argumenterne 2 og 4; resultatet bør være 6.

> [!NOTE]
> C# metoden kaldes `AddNumbers`; MCP C# SDK'et offentliggør den i snake_case som `add_numbers`.

### Test i CLI-tilstand

Du kan starte den direkte i CLI-tilstand ved at køre følgende kommando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Listen bør indeholde `add_numbers` med heltalsinput `a` og `b`. Fulde
svar indeholder også `resultType`, `ttlMs`, og `cacheScope`.

Sådan kalder du et værktøj:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Værktøjsresultatet bør indeholde `3`.

> [!TIP]
> Læs mere om [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatiseret protokoltest

Følg instruktionerne til .NET-test [fra en fuld klon af repository'et](../../../tests/dotnet/README.md). Testpakken kontrollerer discovery, værktøjsliste, `add_numbers`, fejl for ikke-understøttede versioner, HTTP-metadataheadere, fravær af protokolsessioner samt afvisning af ikke-betroede origins, værter der ikke er på listen, og selvstændige GET-streams.

Hvis dit npm-register ikke indeholder den fastlåste Inspector-version, forklarer de linkede
testinstruktioner, hvordan du bygger den fra kildekoden. Behold
`--protocol-era modern` for at undgå CLI'ens forældede standardværdi.

## Fejlfinding

Hvis Inspector ikke kan oprette forbindelse, skal du kontrollere, at serveren kører på port 3001, og
at du har valgt Streamable HTTP med det viste slutpunkt.

## Kontrollér din forståelse

Godkender denne loopback-demo brugere? Nej. Tilføj passende autorisation
og udrulningskontroller, før du gør den tilgængelig eksternt.

## Opsummering

Den lokale server håndterer kald til beregnerværktøjet via Streamable HTTP.

## Næste trin

Fortsæt med [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->