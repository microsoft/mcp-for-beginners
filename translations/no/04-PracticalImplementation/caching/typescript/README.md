# Bufre en katalog i TypeScript

> Denne leksjonen tar utgangspunkt i [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne porteringen av [leksjonen om bufring](../README.md) leverer den samme katalogen med
TypeScript-SDK-et. Testene teller forespørslene som når serveren i hvert
scenario fra
[tabellen over antall kall](../README.md#count-the-requests-that-reach-the-server),
så fullfør Python-leksjonen først.

## Forutsetninger og oppsett

Bruk Node.js 26.14.0. I denne katalogen:

```powershell
npm ci
npm run build
```

De modulære klient-, server- og kjernepakkene er låst til 2.4.0, Zod til
4.6.7, `@types/node` til 26.0.0 og TypeScript til 6.0.3.

Overstyringen `cross-spawn` låser til oppstrømsutgivelsens commit 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, i tråd med konvensjonen i repositoriet
for den korrigerte avhengigheten for oppretting av Windows-prosesser. npm verifiserer
arkivintegriteten til låsefilen; det er ikke nødvendig å omgå TLS.

## Kjør

```powershell
npm run client
```

Klienten starter serveren via stdio og skriver ut hva hver lesing returnerte.
Som i Python-leksjonen betyr et gjentatt svarnummer at klienten leverte
den lesingen fra hurtigbufferen:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Den faktiske utdataen er fordelt over flere linjer. Hver rapportlesing krever to
forespørsler: en `input_required` runde, deretter et nytt forsøk som inneholder svaret.
Ingen av dem bufres, så tallene hopper over noen verdier.

`npm start` leverer den samme katalogen via stdio for enhver MCP-klient.

## Forstå filene

| Fil | Hva den gjør |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Katalogserveren, en `RequestLog` for hver forespørsel som når den, og et Streamable HTTP-endepunkt i prosessen bak fixture-bearertokener. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` for en autorisasjonskontekst, `createCatalogClient()`, og `readWithInput()` for MRTR-runder. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) og [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | stdio-demoen ovenfor. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Én test per scenario for antall kall. |

Serveren bruker den lavnivåbaserte `Server` fordi katalogen styrer sine egne
sider. Den angir listetipset for hele serveren med `cacheHints` og returnerer
`ttlMs` og `cacheScope` ved hver lesing, som Python-serveren.

`createCatalogClient()` låser `2026-07-28`, sender `cachePartition` og en
valgfri delt `responseCacheStore`, og slår av automatisk oppfyllelse av MRTR.
Neste del forklarer hvorfor.

## Slik bufrer TypeScript-klienten

TypeScript-klienten bufrer som standard, med et privat minnelager for hver
klient. Den skiller seg fra Python-klienten på måter som blir synlige i testene:

| Atferd | Python `mcp` 2.3.0 | TypeScript-klient 2.4.0 |
| --- | --- | --- |
| Liste uten markør | Bufrer bare den første siden. | Går gjennom alle sidene og bufrer én samlet liste under hintene fra den første siden. En listeforespørsel uten hurtigbuffer sender to forespørsler her. |
| Liste med markør, inkludert `""` | Når alltid serveren. En `-32602` feil fjerner den bufrede første siden. | Når alltid serveren. En `-32602` feil fjerner ingenting, så laboratorieoppgaven består `cacheMode: 'refresh'` for å starte på nytt. |
| Privat partisjon | `CacheConfig(partition=...)` | Alternativet `cachePartition` . |
| Klokke | `CacheConfig(clock=...)` | `Date.now`, lest når du oppretter klienten. Testene lager en testdobbel av `Date` først. |
| Listeendring eller ressursoppdatering på en `subscriptions/listen` strøm | SDK-et fjerner oppføringen automatisk. | SDK-et fjerner oppføringen automatisk. |
| Et resultat som nås via `input_required`, eller et nytt forsøk med en forhåndsutfylt verdi | Bufres aldri. | `readResource()` bufrer det endelige resultatet av en automatisk oppfylt utveksling, med bare URI-en som nøkkel, og leverer denne oppføringen ved et senere nytt forsøk med forhåndsutfylt verdi. |

Spesifikasjonen sier at resultater fra et nytt forsøk som inneholder `inputResponses` eller
`requestState` **IKKE MÅ** bufres. Den sier også at klienter **IKKE MÅ** levere
et bufret svar for en forespørsel der metode eller parametere er forskjellige fra
forespørselen som ga svaret. Den siste raden bryter begge reglene. Canary-testen
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` beviser det: et forhåndsutfylt `json` nytt forsøk får den bufrede `csv` rapporten.

Derfor angir klienten i laboratorieoppgaven `inputRequired: { autoFulfill: false }`. Deretter
`readResource()` avviser et `input_required` resultat med
`UNSUPPORTED_RESULT_TYPE`, og `readWithInput()` kjører hver runde via
`client.request()`, som aldri leser fra eller skriver til svarbufferen. Hvis
canary-testen begynner å feile etter en SDK-oppgradering, bør du sjekke utgivelsesnotatene før
du fjerner denne sperren.

Spesifikasjonen beskriver hver side som et svar som kan bufres uavhengig.
Samlingen er et designvalg i SDK-et; den er trygg her fordi
serveren bruker ett `cacheScope` på hver side, slik spesifikasjonen
krever.

## Verifisering

```powershell
npm test
```

Forvent `pass 8` og `fail 0`. Testene kjører serveren i prosessen via
Streamable HTTP med en egendefinert `fetch`, så ingenting lytter på en port. De
fixture-tokenene `Bearer local-alice` og `Bearer local-bob` fungerer som
validerte legitimasjonsopplysninger; de er ikke ekte autentisering.

Som en øvingsoppgave kan du la `cachePartition()` returnere en konstant og kjøre
testene på nytt. Testen for bytte av bruker feiler fordi Bob får servert Alices
bufrede profil:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Gjenopprett hashen før du fortsetter.

## Kildeopprinnelse

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` og
  `ClientResponseCache` i den publiserte `dist` pakken.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` og `acceptedContent()`.
- [Spesifikasjon for bufring](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  og [spesifikasjon for paginering](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->