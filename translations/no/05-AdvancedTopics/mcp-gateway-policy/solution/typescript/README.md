# Gateway-policy i TypeScript

> Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne porteringen av [Python-fixturen](../python/README.md) bruker den modulære
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` og
`@modelcontextprotocol/server`). Den har bare tester, uten noe gjennomgangs
skript. Les [leksjonsoversikten](../../README.md) først.

## Forutsetninger og oppsett

Bruk Node.js 26.14.0. I denne katalogen:

```powershell
npm ci
```

`npm ci` installerer de nøyaktige versjonene i `package-lock.json`. SDK-pakkene
er låst til 2.4.0. Laboratoriet bruker også `jose` til å signere og verifisere labtokener
og `zod` for skjemaer for verktøyinndata.

## Verifisering

```powershell
npm test
npm run build
```

Forvent 27 beståtte tester: sammendraget viser `tests 27`, `pass 27`og
`fail 0`. `npm run build`
typesjekker kildekoden og testene i streng modus og skriver `dist/`.

Testene er frakoblet. Bare gatewayen lytter på en loopback-port, som
operativsystemet velger. Gatewayen kaller MCP-serveren og leverandørstubben
i prosessen, så denne porten har ingen separat server- eller leverandørlytter.

| Testgruppe | Kriterium |
| --- | --- |
| «rutingheadere må samsvare med brødteksten» | `Mcp-Method`, `Mcp-Name`, og protokollversjonen samsvarer med brødteksten; `tools/list` uten `Mcp-Name` består. |
| «Mcp-Param-Region gjenspeiler det annoterte regionargumentet» | SDK-klienten gjenspeiler `Region`; ugyldige annotasjoner og header-/body-avvik avvises. |
| «autorisasjon kommer fra tokenet, aldri fra headere» | Feil med utsteder, målgruppe og utløp (401) er adskilt fra feil med omfang (403); identiteten kommer bare fra tokenet. |
| «trinnvis autorisasjon» | Utfordring, samtykke, sammenslåing av omfang, ett nytt forsøk, avslag, begrensede nye forsøk og RFC 9207 `iss`. |
| «W3C-sporingskontekst følger med over MCP-hoppet» | Samme sporings-ID, nye span-ID-er, beholdt `tracestate`og sensitiv baggage som forkastes. |
| «et forkastet svar prøves på nytt uten en ny bivirkning» | En ny forespørsels-ID med samme operasjonsnøkkel oppretter én bestilling. |

Leksjonens [Bekreft atferden](../../README.md#verify-the-behavior) tabell
kobler hvert testnavn til kriteriet.

## Filer

| Fil | Innhold |
| --- | --- |
| `src/gateway.ts` | Policygatewayen, `startStack()`og feilen med det forkastede svaret. |
| `src/mcpParams.ts` | `x-mcp-header` skanning, `Mcp-Param-*` koding og header-/body-validering. |
| `src/server.ts` | `McpServer` med `get_forecast` og `book_slot`, den idempotente `BookingStore`og `ProviderStub`. |
| `src/client.ts` | `HostClient`: speiling av headere, begrenset trinnvis autorisasjon, sporingskontekst og trygge nye forsøk. |
| `src/tokens.ts` | Labutstederen: HS256-token, omfangshierarki, samtykke og kodeutveksling med `iss`. |
| `src/tracing.ts` | W3C `traceparent` tolking, filtrering av baggage og en spanlogg i minnet. |
| `test/gateway.test.ts` | 27 `node:test` tester kjøres via `tsx`. |

## Forskjeller fra Python-fixturen

- TypeScript SDK 2.4.0 logger en advarsel for en ugyldig `x-mcp-header`
  annotasjon og registrerer likevel verktøyet. Python utløser `InvalidSignature`.
  Derfor `src/mcpParams.ts` skanner annotasjoner selv, og gatewayen bruker denne
  skanningen.
- SDK-en holder kontrollene av rutingheadere interne, så `src/gateway.ts` kontrollerer
  `Mcp-Method`, `Mcp-Name`og selve protokollversjonen.
- Bare Python-testene dekker `resources/read` URI-kontrollen, `Origin`
  og GET-avvisningene samt demonstrasjonen av dobbeltbestilling med en ny nøkkel.
  TypeScript-gatewayen avviser også `Origin` headere og forespørsler som ikke er POST, men
  ingen TypeScript-test utøver disse banene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->