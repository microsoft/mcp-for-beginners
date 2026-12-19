# Distribuere MCP-servere

Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Anslått tidsbruk:** 60–120 minutter, oppsett ikke inkludert
og klargjøring. **Forutsetning:** [Testing](../08-testing/README.md) og
sikkerhetsfasen beskrevet i [læringsløpet](../README.md#your-learning-path).

**Løp:** [Forrige: Testing](../08-testing/README.md) |
[Neste: Praktisk implementering](../../04-PracticalImplementation/README.md).

Pakk en oppdatert MCP-server før du velger en vertsplattform. En pakkeoppgradering
alene er ikke nok: klientene som kobler seg til den distribuerte serveren, må bruke moderne oppdaging og
sende metadata for forespørselen og HTTP-rutingsheadere ved hvert kall.

## Læringsmål

- Velg mellom en lokal underprosess og en nettverkstjeneste.
- Pakk en oppdatert server fra kode i versjonskontroll i en container.
- Identifiser autorisasjons- og nettverkskontrollene som trengs før utrulling til skyen.

## Lokale underprosesser

En stdio-vert starter serveren selv. Bygg den
[første serveren i TypeScript](../01-first-server/solution/typescript/README.md)
med Node.js 26.14.0 LTS:
Kjør disse kommandoene fra `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Konfigurer verten til å starte `node` med den absolutte banen til `build/index.js`.
Bruk en vert som støtter `2026-07-28`; egendefinerte klienter må låse seg til denne revisjonen.
Ikke skriv oppstartsdiagnostikk til stdout.

## Lokale HTTP-containere

Bruk den innsjekkede [Java-kalkulatoren](../samples/java/calculator/README.md),
som implementerer moderne MCP, ikke en urelatert eldre værserver.
Dockerfile bygger med Java 25 og Maven 3.9.16.

Fra `03-GettingStarted/samples/java/calculator`kjør:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Adresseoverstyringen gjør at tjenesten kan motta trafikk **inne i containeren**.
Vertsporten forblir bare bundet til loopback. Ikke endre bindingen av vertsporten til
`0.0.0.0` eller publiser den på internett: denne lokale kalkulatoren er ikke en
autentisert fjerntjeneste.

Koble til Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Moderne Streamable HTTP bruker selvstendige POST-forespørsler, ikke `/sse`,
`initialize`, økt-ID-er eller en separat GET-strøm for varsler. SDK-en
angir `MCP-Protocol-Version`, `Mcp-Method`og, for operasjoner med navn,
`Mcp-Name`i samsvar med JSON-RPC-forespørselen.

## Utrulling til skyen

Container-tjenester, Kubernetes og egnede serverløse plattformer kan være vert for
den samme protokollen. Før du eksponerer dette lokale eksempelet, må du implementere og verifisere:

1. HTTPS og autorisasjon i samsvar med
   [gjeldende autorisasjonskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Nøyaktige retningslinjer for betrodde Host- og Origin-verdier for det utrullede endepunktet.
1. Håndtering av hemmeligheter, validering av tokenmålgruppe og autorisasjon ved hver operasjon.
1. Forespørselsgrenser, avbryting, tidsavbrudd, helsesjekker og logging til stderr eller telemetrilogging.
1. Felles, varig lagring av eksplisitte applikasjonshåndtak ved behov, med
   kobling til den som kaller, utløp og autorisasjon per operasjon.

Ikke bruk protokolløkter som identitet eller autorisasjon. Konfigurer
klienten for det utrullede `/mcp` endepunktet, og verifiser oppdaging, alle eksponerte
verktøy, avvisning av rutingsheadere og feil for ustøttet versjon `-32022`.

**Valideringens begrensninger:** lokale Java-protokolltester kjøres uten skyressurser.
Bygging av Docker-avbildninger, klargjøring av plattformer, offentlig inngangstrafikk og autorisasjon i en aktiv skytjeneste
må fortsatt kontrolleres i ditt miljø.
Ingen utrulling til skyen eller oppretting av fakturerbare ressurser inngår i denne øvelsen.

## Feilsøking

Hvis den lokale containeren ikke starter, bør du sjekke Docker-utdataene og om port
8080 allerede er i bruk. Hvis Inspector ikke kan koble til, bør du sjekke at containeren
kjører, og at vertsporten er bundet til loopback.

## Test forståelsen din

1. Hvorfor binder containereksempelet vertsporten til `127.0.0.1`?
2. Er en MCP-protokolløkt en autentiseringsmekanisme?

Loopback-bindingen begrenser tilgangen fra andre verter. Protokolløkter er ikke
en autentiseringsmekanisme; bruk i stedet autorisasjon for hver operasjon.

## Sammendrag

Kjør lokale servere med begrenset eksponering, og verifiser transport- og autorisasjons
kontroller før du distribuerer en server for fjerntilgang.

## Flere ressurser

- [Oversikt over Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Krav til MCP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Anbefalte fremgangsmåter for MCP-sikkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Hva nå

Fortsett til [praktisk implementering](../../04-PracticalImplementation/README.md).
Utforsk [avanserte serveremner](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->