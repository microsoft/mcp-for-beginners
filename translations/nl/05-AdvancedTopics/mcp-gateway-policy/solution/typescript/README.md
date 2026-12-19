# Gatewaybeleid in TypeScript

> Deze les richt zich op de [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Deze omzetting van de [Python-testfixture](../python/README.md) maakt gebruik van de modulaire
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` en
`@modelcontextprotocol/server`). Er zijn alleen tests, geen walkthrough
script. Lees eerst het [lesoverzicht](../../README.md) .

## Vereisten en installatie

Gebruik Node.js 26.14.0. In deze map:

```powershell
npm ci
```

`npm ci` installeert de exacte versies van `package-lock.json`. De SDK-pakketten
zijn vastgezet op versie 2.4.0. Het lab gebruikt ook `jose` om labtokens te ondertekenen en te verifiëren
en `zod` voor schema's voor toolinvoer.

## Verifiëren

```powershell
npm test
npm run build
```

Verwacht 27 geslaagde tests: het overzicht toont `tests 27`, `pass 27`, en
`fail 0`. `npm run build`
controleert de typen van de bronbestanden en tests in strikte modus en schrijft `dist/`.

De tests zijn offline. Alleen de gateway luistert op een loopbackpoort, waarvan het poortnummer door het
besturingssysteem wordt gekozen. De gateway roept de MCP-server en de providerstub
in hetzelfde proces aan, dus deze poort heeft geen afzonderlijke server- of providerlistener.

| Testgroep | Criterium |
| --- | --- |
| "routeringsheaders moeten overeenkomen met de body" | `Mcp-Method`, `Mcp-Name`, en de protocolversie moet overeenkomen met de body; `tools/list` zonder `Mcp-Name` slaagt. |
| "Mcp-Param-Region weerspiegelt het geannoteerde regioargument" | De SDK-client weerspiegelt `Region`; ongeldige annotaties en afwijkingen tussen header en/body worden afgewezen. |
| "autorisatie komt uit het token, nooit uit headers" | Fouten met de uitgever, het publiek en de vervaldatum (401) staan los van scopefouten (403); de identiteit komt uitsluitend uit het token. |
| "verhoogde autorisatie" | Uitdaging, toestemming, combinatie van scopes, één nieuwe poging, weigering, begrensde nieuwe pogingen en RFC 9207 `iss`. |
| "W3C-tracecontext wordt doorgegeven via de MCP-hop" | Dezelfde trace-ID, nieuwe span-ID's, behouden `tracestate`, en gevoelige baggage wordt verwijderd. |
| "een weggevallen antwoord wordt opnieuw geprobeerd zonder een tweede neveneffect" | Een nieuwe aanvraag-ID met dezelfde bewerkingssleutel leidt tot één boeking. |

De tabel [Gedrag verifiëren](../../README.md#verify-the-behavior) van de les
koppelt elke testnaam aan het bijbehorende criterium.

## Bestanden

| Bestand | Inhoud |
| --- | --- |
| `src/gateway.ts` | De gateway voor beleid, `startStack()`, en de fout waarbij een antwoord wegvalt. |
| `src/mcpParams.ts` | `x-mcp-header` scannen, `Mcp-Param-*` codering en validatie van header/en body. |
| `src/server.ts` | `McpServer` met `get_forecast` en `book_slot`, de idempotente `BookingStore`, en `ProviderStub`. |
| `src/client.ts` | `HostClient`: spiegeling van headers, begrensde verhoogde autorisatie, tracecontext en veilige nieuwe pogingen. |
| `src/tokens.ts` | De uitgever van het lab: HS256-tokens, scopehiërarchie, toestemming en code-uitwisseling met `iss`. |
| `src/tracing.ts` | W3C `traceparent` parsing, filtering van baggage en een in-memory spanlog. |
| `test/gateway.test.ts` | 27 `node:test` tests worden uitgevoerd via `tsx`. |

## Verschillen met de Python-testfixture

- De TypeScript SDK 2.4.0 logt een waarschuwing voor een ongeldige `x-mcp-header`
  annotatie en registreert de tool toch. Python geeft een fout `InvalidSignature`.
  Daarom `src/mcpParams.ts` scant annotaties zelf, en de gateway gebruikt die
  scan.
- De SDK voert de controles op routeringsheaders intern uit, dus `src/gateway.ts` controleert
  `Mcp-Method`, `Mcp-Name`, en de protocolversie zelf.
- Alleen de Python-tests controleren de `resources/read` URI-controle, de `Origin`
  en afwijzingen van GET-aanvragen, en de demonstratie van dubbele boekingen met een nieuwe sleutel. De
  TypeScript-gateway wijst ook `Origin` headers en niet-POST-aanvragen af, maar
  geen enkele TypeScript-test oefent die paden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->