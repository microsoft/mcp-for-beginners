# Udrulning af MCP-servere

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Anslået tidsforbrug:** 60–120 minutter, eksklusive opsætning
og klargøring. **Forudsætning:** [Test](../08-testing/README.md) og
sikkerhedstrinnet beskrevet i [læringsforløbet](../README.md#your-learning-path).

**Forløb:** [Forrige: Test](../08-testing/README.md) |
[Næste: Praktisk implementering](../../04-PracticalImplementation/README.md).

Pak en aktuel MCP-server, før du vælger en hostingplatform. En pakkeopgradering
alene er ikke nok: Klienter, der er udrullet, skal bruge moderne discovery og
sende anmodningsmetadata og HTTP-routingheadere ved hvert kald.

## Læringsmål

- Vælg mellem en lokal underproces og en netværkstjeneste.
- Pak en aktuel server fra versionsstyringen i en container.
- Identificer de nødvendige autorisations- og netværkskontroller før udrulning i skyen.

## Lokale underprocesser

En stdio-vært starter selv serveren. Byg den
[første TypeScript-server](../01-first-server/solution/typescript/README.md)
med Node.js 26.14.0 LTS:
Kør disse kommandoer fra `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Konfigurer værten til at starte `node` med den absolutte sti til `build/index.js`.
Brug en vært, der understøtter `2026-07-28`; brugerdefinerede klienter skal fastlåse den revision.
Skriv ikke opstartsdiagnostik til stdout.

## Lokale HTTP-containere

Brug den inkluderede [Java-beregner](../samples/java/calculator/README.md),
som implementerer moderne MCP i stedet for en uvedkommende ældre vejrserver.
Dens Dockerfile bygger på Java 25 med Maven 3.9.16.

Kør fra `03-GettingStarted/samples/java/calculator`:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Adresseoverstyringen gør det muligt for tjenesten at modtage trafik **inde i containeren**.
Værtens port er stadig kun tilgængelig via loopback. Ændr ikke værtens portbinding til
`0.0.0.0` eller eksponér den på internettet: Denne lokale beregner er ikke en
autentificeret fjerntjeneste.

Opret forbindelse med Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Moderne Streamable HTTP bruger selvstændige POST-anmodninger, ikke `/sse`,
`initialize`, sessions-id'er eller en separat GET-notifikationsstrøm. SDK'et
indstiller `MCP-Protocol-Version`, `Mcp-Method`og for navngivne operationer
`Mcp-Name`ensartet i overensstemmelse med JSON-RPC-indholdet.

## Udrulning i skyen

Containertjenester, Kubernetes og egnede serverløse platforme kan være vært for
den samme protokol. Før du eksponerer dette lokale eksempel, skal du implementere og verificere:

1. HTTPS og autorisation i overensstemmelse med de
   [aktuelle autorisationskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Præcise politikker for betroede Host- og Origin-værdier for det udrullede slutpunkt.
1. Hemmelighedslagring, validering af tokenmålgruppe og autorisation for hver operation.
1. Anmodningsbegrænsninger, annullering, timeouts, sundhedstjek samt logning til stderr eller telemetri.
1. Delt, permanent lagring af eksplicitte applikationsreferencer efter behov, med
   binding til kalderen, udløb og autorisation for hver operation.

Brug ikke protokolsessioner som identitet eller autorisation. Konfigurer
klienten til det udrullede `/mcp` slutpunkt, og verificer discovery, alle eksponerede
værktøjer, afvisning af routingheadere og fejl ved ikke-understøttede versioner `-32022`.

**Begrænsninger for validering:** lokale Java-protokoltest kan køres uden skyressourcer.
Bygning af Docker-aftryk, klargøring af platforme, offentlig indgående trafik og live-autorisering i skyen
skal stadig kontrolleres i dit miljø.
Denne øvelse omfatter ikke udrulning i skyen eller oprettelse af fakturerbare ressourcer.

## Fejlfinding

Hvis den lokale container ikke kan starte, skal du kontrollere Dockers output og se, om port
8080 allerede er i brug. Hvis Inspector ikke kan oprette forbindelse, skal du kontrollere, at containeren
kører, og at værtsporten er bundet til loopback.

## Kontrollér din forståelse

1. Hvorfor bindes værtsporten i containereksemplet til `127.0.0.1`?
2. Er en MCP-protokolsession en godkendelsesmekanisme?

Loopback-bindingen begrænser adgang fra andre værter. Protokolsessioner er ikke
en godkendelsesmekanisme; anvend i stedet autorisation på hver operation.

## Opsummering

Kør lokale servere med begrænset eksponering, og verificer transport- og autorisations
kontroller, før du udruller en server til fjernadgang.

## Yderligere ressourcer

- [Oversigt over Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Krav til MCP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Bedste praksis for MCP-sikkerhed](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Hvad nu?

Fortsæt til [praktisk implementering](../../04-PracticalImplementation/README.md).
Hvis du vil gå mere i dybden, kan du udforske [avancerede serveremner](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->