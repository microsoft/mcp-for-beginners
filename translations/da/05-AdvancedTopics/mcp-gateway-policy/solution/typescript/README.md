# Gatewaypolitik i TypeScript

> Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne portering af [Python-fixture](../python/README.md) bruger den modulære
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` og
`@modelcontextprotocol/server`). Den indeholder kun tests og ingen gennemgangs
script. Læs [lektionens oversigt](../../README.md) først.

## Forudsætninger og opsætning

Brug Node.js 26.14.0. I denne mappe:

```powershell
npm ci
```

`npm ci` installerer de præcise versioner i `package-lock.json`. SDK-pakkerne
er låst til 2.4.0. Laboratoriet bruger også `jose` til at signere og verificere laboratoriets tokens
og `zod` til værktøjets inputskemaer.

## Verificer

```powershell
npm test
npm run build
```

Forvent 27 beståede tests: oversigten viser `tests 27`, `pass 27`og
`fail 0`. `npm run build`
typekontrollerer kilde- og testfilerne i strict mode og skriver `dist/`.

Testene kører offline. Kun gatewayen lytter på en loopback-port, som
operativsystemet vælger. Gatewayen kalder MCP-serveren og providerenstubben
i processen, så denne port ikke har en separat server- eller providerlytter.

| Testgruppe | Kriterium |
| --- | --- |
| "routing-headere skal stemme overens med body" | `Mcp-Method`, `Mcp-Name`, og protokolversionen stemmer overens med body; `tools/list` uden `Mcp-Name` består. |
| "Mcp-Param-Region afspejler det annoterede regionsargument" | SDK-klienten afspejler `Region`; ugyldige annoteringer og uoverensstemmelser mellem header og/body afvises. |
| "autorisation kommer fra tokenet, aldrig fra headere" | Fejl i issuer, audience og udløbstid (401) er adskilt fra fejl i scopes (403); identiteten kommer udelukkende fra tokenet. |
| "step-up-autorisation" | Udfordring, samtykke, forening af scopes, ét nyt forsøg, afslag, begrænsede antal forsøg og RFC 9207 `iss`. |
| "W3C-tracekontekst følger MCP-hoppen" | Samme trace-ID, nye span-ID'er, bevaret `tracestate`, og følsomme baggage-data fjernes. |
| "et tabt svar forsøges igen uden en ny sideeffekt" | Et nyt request-ID med samme operationsnøgle opretter én booking. |

Lektionens [Verificer adfærden](../../README.md#verify-the-behavior) tabel
knytter hvert testnavn til dets kriterium.

## Filer

| Fil | Indhold |
| --- | --- |
| `src/gateway.ts` | Politikgatewayen, `startStack()`, og fejlen med det tabte svar. |
| `src/mcpParams.ts` | `x-mcp-header` scanning, `Mcp-Param-*` kodning og validering af/body. |
| `src/server.ts` | `McpServer` med `get_forecast` og `book_slot`, den idempotente `BookingStore`, og `ProviderStub`. |
| `src/client.ts` | `HostClient`: spejling af headere, begrænset step-up, tracekontekst og sikre genforsøg. |
| `src/tokens.ts` | Laboratoriets issuer: HS256-tokens, scope-hierarki, samtykke og kodeudveksling med `iss`. |
| `src/tracing.ts` | W3C `traceparent` parsing, filtrering af baggage-data og en log over spans i hukommelsen. |
| `test/gateway.test.ts` | 27 `node:test` tests kørt via `tsx`. |

## Forskelle fra Python-fixturen

- TypeScript SDK 2.4.0 logger en advarsel ved en ugyldig `x-mcp-header`
  annotering og registrerer stadig værktøjet. Python rejser `InvalidSignature`.
  Derfor `src/mcpParams.ts` scanner annoteringer selv, og gatewayen bruger denne
  scanning.
- SDK'et holder sine kontroller af routing-headere interne, så `src/gateway.ts` kontrollerer
  `Mcp-Method`, `Mcp-Name`, og selve protokolversionen.
- Kun Python-testene dækker `resources/read` URI-kontrollen, afvisning af `Origin`
  og GET samt demonstrationen af dobbeltbooking med en ny nøgle. Den
  TypeScript-gateway afviser også `Origin` headere og ikke-POST-anmodninger, men
  ingen TypeScript-test afprøver disse forløb.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->