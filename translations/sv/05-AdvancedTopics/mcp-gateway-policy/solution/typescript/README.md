# Gatewaypolicy i TypeScript

> Den här lektionen riktar in sig på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här portningen av [Python-fixturen](../python/README.md) använder det modulära
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` och
`@modelcontextprotocol/server`). Den innehåller bara tester, utan någon genomgång
skript. Läs [lektionens översikt](../../README.md) först.

## Förkunskaper och konfiguration

Använd Node.js 26.14.0. I den här katalogen:

```powershell
npm ci
```

`npm ci` installerar de exakta versionerna i `package-lock.json`. SDK-paketen
är låsta till version 2.4.0. Laborationen använder också `jose` för att signera och verifiera laborationens token
och `zod` för verktygens indatascheman.

## Verifiering

```powershell
npm test
npm run build
```

Förvänta dig 27 godkända tester: sammanfattningen visar `tests 27`, `pass 27`, och
`fail 0`. `npm run build`
typkontrollerar källfilerna och testerna i strikt läge och skriver `dist/`.

Testerna körs offline. Endast gatewayen lyssnar på en loopback-port, vars portnummer väljs av
operativsystemet. Gatewayen anropar MCP-servern och providerns stub
i processen, så den här porten har ingen separat server- eller providerlyssnare.

| Testgrupp | Kriterium |
| --- | --- |
| ”routing headers must match the body” | `Mcp-Method`, `Mcp-Name`och att protokollversionen matchar kroppen; `tools/list` utan `Mcp-Name` godkänns. |
| ”Mcp-Param-Region mirrors the annotated region argument” | SDK-klienten speglar `Region`; ogiltiga annoteringar och avvikelser mellan header och/kropp avvisas. |
| ”authorization comes from the token, never from headers” | Fel på utfärdare, målgrupp och giltighetstid (401) skiljer sig från fel på scope (403); identiteten hämtas enbart från token. |
| ”step-up authorization” | Utmaning, samtycke, union av scopes, ett nytt försök, avslag, begränsat antal försök och RFC 9207 `iss`. |
| ”W3C trace context crosses the MCP hop” | Samma trace-ID, nya span-ID:n, bevarad `tracestate`och borttaget känsligt baggage. |
| ”a dropped response is retried without a second side effect” | Ett nytt request-ID med samma operationsnyckel skapar en bokning. |

Lektionens [Verifiera beteendet](../../README.md#verify-the-behavior) tabell
kopplar varje testnamn till dess kriterium.

## Filer

| Fil | Innehåll |
| --- | --- |
| `src/gateway.ts` | Policy-gatewayen, `startStack()`och felet med borttappat svar. |
| `src/mcpParams.ts` | `x-mcp-header` skanning, `Mcp-Param-*` kodning och validering av headerns/kropp. |
| `src/server.ts` | `McpServer` med `get_forecast` och `book_slot`, den idempotenta `BookingStore`och `ProviderStub`. |
| `src/client.ts` | `HostClient`: spegling av headers, begränsad step-up-auktorisering, trace context och säkra omförsök. |
| `src/tokens.ts` | Laborationens utfärdare: HS256-token, scope-hierarki, samtycke och kodväxling med `iss`. |
| `src/tracing.ts` | W3C `traceparent` parsning, filtrering av baggage och en spanlogg i minnet. |
| `test/gateway.test.ts` | 27 `node:test` tester körs via `tsx`. |

## Skillnader jämfört med Python-fixturen

- TypeScript SDK 2.4.0 loggar en varning för en ogiltig `x-mcp-header`
  annotering och registrerar ändå verktyget. Python ger ett undantag `InvalidSignature`.
  Därför `src/mcpParams.ts` skannar annoteringar själv, och gatewayen använder den
  skanningen.
- SDK:t håller sina kontroller av routing-headers interna, så `src/gateway.ts` kontrollerar
  `Mcp-Method`, `Mcp-Name`och själva protokollversionen.
- Endast Python-testerna täcker `resources/read` URI-kontrollen, `Origin`
  och avvisning av GET, samt demonstrationen av dubbelbokning med en nyckel. TypeScript-
  gatewayen avvisar också `Origin` headers och förfrågningar som inte använder POST, men
  inget TypeScript-test övar dessa kodvägar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->