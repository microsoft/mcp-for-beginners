# Cache et katalog i TypeScript

> Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne portering af [cachelektionen](../README.md) leverer det samme katalog med
TypeScript SDK'et. Dens tests tæller de forespørgsler, der når serveren i hvert
scenarie fra
[tabellen over antal hentninger](../README.md#count-the-requests-that-reach-the-server),
så gennemfør Python-lektionen først.

## Forudsætninger og opsætning

Brug Node.js 26.14.0. I denne mappe:

```powershell
npm ci
npm run build
```

De modulære klient-, server- og kernepakker er fastlåst til 2.4.0, Zod til
4.6.7, `@types/node` til 26.0.0 og TypeScript til 6.0.3.

Filen `cross-spawn` fastlåser den upstream-udgivelsescommit for 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, i overensstemmelse med repositoryets konvention
for den patchede Windows-afhængighed til processtart. npm verificerer
arkivets integritet i lockfilen; der er ikke brug for at omgå TLS.

## Kør

```powershell
npm run client
```

Klienten starter serveren via stdio og viser, hvad hver læsning returnerede.
Som i Python-lektionen betyder gentagne svarnumre, at klienten leverede
den pågældende læsning fra sin cache:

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

Det faktiske output er fordelt over flere indrykkede linjer. Hver læsning af en rapport kræver to
forespørgsler: en `input_required` runde og derefter et nyt forsøg, der indeholder svaret.
Ingen af dem caches, så numrene springer over.

`npm start` leverer det samme katalog via stdio til enhver MCP-klient.

## Forstå filerne

| Fil | Funktion |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Katalogserveren, en `RequestLog` for hver forespørgsel, der når den, samt et Streamable HTTP-endpoint i processen bag fixture-bearertokens. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` for en autorisationskontekst, `createCatalogClient()`, og `readWithInput()` for MRTR-runder. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) og [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Stdio-demoen ovenfor. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Én test for hvert scenarie med antal hentninger. |

Serveren bruger den lavniveau- `Server` fordi kataloget selv styrer sine
sider. Den angiver listerådet for hele serveren med `cacheHints` og returnerer
`ttlMs` og `cacheScope` ved hver læsning, ligesom Python-serveren.

`createCatalogClient()` fastlåser `2026-07-28`, videregiver `cachePartition` og en
valgfri delt `responseCacheStore`, og slår MRTR-autoopfyldning fra.
Næste afsnit forklarer hvorfor.

## Sådan cacher TypeScript-klienten

TypeScript-klienten cacher som standard og har et privat lager i hukommelsen for hver
klient. Den adskiller sig fra Python-klienten på måder, som testene synliggør:

| Adfærd | Python `mcp` 2.3.0 | TypeScript-klient 2.4.0 |
| --- | --- | --- |
| Liste uden en markør | Cacher kun den første side. | Gennemgår alle sider og cacher én samlet værdi under den første sides hints. En kold liste sender to forespørgsler her. |
| Liste med en markør, inklusive `""` | Når altid frem til serveren. En `-32602` fejl fjerner den cachelagrede første side. | Når altid frem til serveren. En `-32602` fejl fjerner intet, så laboratorieøvelsen lykkes `cacheMode: 'refresh'` med at starte forfra. |
| Privat partition | `CacheConfig(partition=...)` | Indstillingen `cachePartition` . |
| Ur | `CacheConfig(clock=...)` | `Date.now`, som aflæses, når du opretter klienten. Testene efterligner `Date` først. |
| Listeændring eller ressourceopdatering på en `subscriptions/listen` strøm | SDK'et fjerner automatisk posten fra cachen. | SDK'et fjerner automatisk posten fra cachen. |
| Et resultat, der nås via `input_required`, eller et seedet nyt forsøg | CachES aldrig. | `readResource()` cacher det endelige resultat af en automatisk opfyldt udveksling, kun med URI som nøgle, og leverer posten ved et senere seedet nyt forsøg. |

Specifikationen siger, at resultater fra et nyt forsøg, der indeholder `inputResponses` eller
`requestState` **MÅ IKKE** caches. Den siger også, at klienter **MÅ IKKE** levere
et cachelagret svar på en anmodning, hvis metode eller parametre adskiller sig fra
anmodningen, der frembragte det. Den sidste række overtræder begge regler. Canary-testen
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` beviser det: et seedet `json` nyt forsøg får den cachelagrede `csv` rapport.

Derfor angiver laboratorieklienten `inputRequired: { autoFulfill: false }`. Derefter
`readResource()` afviser `input_required` et resultat med
`UNSUPPORTED_RESULT_TYPE`, og `readWithInput()` sender hver runde gennem
`client.request()`, som aldrig læser eller skriver i svarcachen. Hvis
canary-testen begynder at fejle efter en SDK-opgradering, så læs udgivelsesnoterne, før
du fjerner denne beskyttelse.

Specifikationen beskriver hver side som et svar, der kan caches uafhængigt.
Den samlede værdi er SDK'ets designvalg; den er sikker her, fordi
serveren anvender ét `cacheScope` på hver side, sådan som specifikationen
kræver.

## Verificér

```powershell
npm test
```

Forvent `pass 8` og `fail 0`. Testene kører serveren i processen via
Streamable HTTP med en tilpasset `fetch`, så intet lytter på en port. De
fixture-tokens `Bearer local-alice` og `Bearer local-bob` fungerer som
validerede legitimationsoplysninger; de er ikke rigtig autentificering.

Som en øvelse kan du få `cachePartition()` til at returnere en konstant og køre
testene igen. Testen af skift mellem brugere fejler, fordi Bob får Alices
cachelagrede profil:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Gendan hashværdien, før du fortsætter.

## Kildeproveniens

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` og
  `ClientResponseCache` i den publicerede `dist` pakke.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` og `acceptedContent()`.
- [Cachespecifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  og [pagineringens specifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->