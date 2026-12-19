# Eksempel: Grunnleggende vert

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

En lokal referansevert som kobler til gjeldende MCP-servere og viser
verktøygrensesnitt i en iframe-sandkasse med egen opprinnelse. Den er ikke en
sikkerhetsgrense for vilkårlige apper som ikke er til å stole på.

Denne grunnleggende verten kan også brukes til å teste MCP Apps under lokal utvikling.

## Dette lærer du

Koble verten til en lokal appserver, og undersøk hvordan den viser et verktøygrensesnitt.

## Forutsetninger

Bruk Node.js 26.14.0 LTS og en nettleser. Ta utgangspunkt i en fullstendig klone av repositoriet, og
gå gjennom [MCP Apps-leksjonen](../../../README.md).

## Viktige filer

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) – React-vert
  for valg av verktøy, parametere og administrasjon av iframes.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) – Ytre
  iframe-proxy med validering og toveis videresending av meldinger.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) – Servertilkobling,
  verktøykall og AppBridge-oppsett.

## Kom i gang

Kjør `npm test` for en regresjonstest av temaet med Vitest 4, og
`npm run build` for å typesjekke og pakke begge vertssidene.
Bygg og start først [appserveren](../../../code/typescript/README.md).
Start deretter verten fra denne katalogen:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Som standard kobler verten til `http://127.0.0.1:3001/mcp` med låst
`2026-07-28` oppdagelse, uten SSE eller eldre reservealternativ. Begge portene for verten
8080 og 8081 må være ledige. Serverne lytter bare på `127.0.0.1` og avviser
verter og opprinnelser som ikke er oppført. Konfigurer andre MCP-endepunkter med en JSON
matrise i `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Velg serveren i nettleseren, og `get-time` verktøyet. Velg deretter **Kall
verktøy**. Undersøk tidsstempelet som returneres, og det gjengitte grensesnittet. Tidsstempelet
varierer.

## Arkitektur

Dette eksemplet bruker et sandkassemønster med to iframes for å isolere grensesnittet:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Hvorfor to iframes??**

- Den ytre iframe-en kjører på en separat opprinnelse (port 8081), noe som hindrer direkte
  tilgang til verten.
- Den indre iframe-en mottar HTML via `srcdoc` og begrenses av sandbox-
  attributter.
- Meldinger går gjennom den ytre iframe-en, som validerer og videresender dem.

Separasjon av opprinnelser og sandbox-begrensninger reduserer tilgangen til DOM-en til verten.
Gå gjennom validering av meldinger, CSP, tillatte ressursdomener, autorisering
og distribusjonskonfigurasjon før du stoler på eksternt appinnhold.

## Feilsøking

Hvis verten ikke kan koble til, må du kontrollere at appserveren kjører på
`http://127.0.0.1:3001/mcp` og at portene 8080 og 8081 er ledige.
Hvis grensesnittet ikke vises, bør du undersøke verktøyresultatet og bygge app-
serverens grensesnitt på nytt.

## Sjekk hva du har lært

Er iframe-begrensninger en erstatning for å gjennomgå sikkerhetskontrollene til en app? Nei.
Gå også gjennom validering av meldinger, tillatelser og distribusjonsinnstillinger.

## Oppsummering

Verten kobler til en MCP-server og viser den tilknyttede appressursen.

## Neste steg

Gå tilbake til [MCP Apps-leksjonen](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->