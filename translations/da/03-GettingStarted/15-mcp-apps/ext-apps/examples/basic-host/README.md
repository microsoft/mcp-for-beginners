# Eksempel: Grundlæggende vært

Denne lektion er rettet mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

En lokal referencevært, der opretter forbindelse til aktuelle MCP-servere og gengiver
værktøjsgrænseflader via en iframe-sandbox med separat oprindelse. Den er ikke en produktionsmæssig
sikkerhedsgrænse for vilkårlige applikationer, der ikke er betroede.

Denne grundlæggende vært kan også bruges til at teste MCP Apps under lokal udvikling.

## Det lærer du

Opret forbindelse mellem værten og en lokal appserver, og undersøg, hvordan den gengiver en værktøjsgrænseflade.

## Forudsætninger

Brug Node.js 26.14.0 LTS og en browser. Start med en fuld klon af repository'et, og
gennemgå [MCP Apps-lektionen](../../../README.md).

## Nøglefiler

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React-vært
  til valg af værktøj, parametre og administration af iframes.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Ydre
  iframe-proxy med validering og tovejs videresendelse af meddelelser.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Serverforbindelse,
  værktøjskald og AppBridge-opsætning.

## Kom godt i gang

Kør `npm test` for regressionstjek af temaet med Vitest 4, og
`npm run build` for at typekontrollere og bundle begge værtssider.
Byg og start først [appserveren](../../../code/typescript/README.md).
Start derefter værten fra denne mappe:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Som standard opretter værten forbindelse til `http://127.0.0.1:3001/mcp` ved hjælp af fastlåst
`2026-07-28` opdagelse uden SSE eller ældre reservefunktion. Begge værtsporte
8080 og 8081 skal være ledige. Serverne binder kun til `127.0.0.1` og afviser
ikke-opførte Hosts og Origins. Konfigurer forskellige MCP-slutpunkter med et JSON
array i `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Vælg serveren i browseren, og `get-time` vælg derefter værktøjet, og vælg så **Kald
værktøj**. Undersøg det returnerede tidsstempel og den gengivne grænseflade; tidsstemplet
varierer.

## Arkitektur

Dette eksempel bruger et sandboxmønster med to iframes til at isolere grænsefladen:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Hvorfor to iframes??**

- Den ydre iframe kører på en separat oprindelse (port 8081), hvilket forhindrer direkte
  adgang til værten.
- Den indre iframe modtager HTML via `srcdoc` og begrænses af sandbox-
  attributter.
- Meddelelser går gennem den ydre iframe, som validerer og videresender dem.

Adskillelse af oprindelser og sandboxbegrænsninger reducerer adgangen til værtens DOM.
Gennemgå validering af meddelelser, CSP, tilladte ressourcedomæner, autorisation
og udrulningskonfiguration, før du har tillid til eksternt appindhold.

## Fejlfinding

Hvis værten ikke kan oprette forbindelse, skal du kontrollere, at appserveren kører på
`http://127.0.0.1:3001/mcp` og at port 8080 og 8081 er ledige.
Hvis grænsefladen ikke vises, skal du undersøge værktøjsresultatet og genopbygge appserverens brugergrænseflade.
Kontroller din forståelse

## Er iframe-begrænsninger en erstatning for gennemgang af en apps sikkerhedskontroller? Nej.

Gennemgå også validering af meddelelser, tilladelser og udrulningsindstillinger.
Opsummering

## Værten opretter forbindelse til en MCP-server og gengiver dens tilknyttede appressource.

Hvad er det næste?

## Gå tilbage til

MCP Apps-lektionen. [MCP Apps-lektionen](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->