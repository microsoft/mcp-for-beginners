# Cachelagra en katalog i TypeScript

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här portningen av [cachelagringslektionen](../README.md) tillhandahåller samma katalog med
TypeScript-SDK:t. Dess tester räknar förfrågningarna som når servern i varje
scenario från
[tabellen över antal hämtningar](../README.md#count-the-requests-that-reach-the-server),
så slutför Python-lektionen först.

## Förkunskaper och konfiguration

Använd Node.js 26.14.0. I den här katalogen:

```powershell
npm ci
npm run build
```

De modulära klient-, server- och kärnpaketen är låsta till 2.4.0, Zod till
4.6.7, `@types/node` 26.0.0 och TypeScript till 6.0.3.

Den `cross-spawn` åsidosättningen låser till den uppströmsliggande 7.1.1-release-commiten
`f408280b07671b1c24d22c7282259016da80403a`, i enlighet med repositoryts konvention
för det korrigerade beroendet för processstart i Windows. npm verifierar
arkivets integritet enligt lockfilen; ingen förbikoppling av TLS behövs.

## Kör

```powershell
npm run client
```

Klienten startar servern över stdio och skriver ut vad varje läsning returnerade.
Som i Python-lektionen betyder ett upprepat svarsnummer att klienten serverade
den läsningen från sin cache:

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

Det faktiska resultatet är indraget över fler rader. Varje rapportläsning kräver två
förfrågningar: en `input_required` omgång, följd av ett nytt försök som innehåller svaret.
Ingetdera cachas, så numren hoppar över.

`npm start` tillhandahåller samma katalog via stdio till valfri MCP-klient.

## Förstå filerna

| Fil | Vad den gör |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Katalogservern, en `RequestLog` för varje förfrågan som når den, och en Streamable HTTP-slutpunkt i processen bakom fixture-bärartoken. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` för en auktoriseringskontext, `createCatalogClient()`, och `readWithInput()` för MRTR-omgångar. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) och [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Stdio-demonstrationen ovan. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Ett test per scenario för antal hämtningar. |

Servern använder den lågnivåbaserade `Server` eftersom katalogen styr sina egna
sidor. Den anger listhinten globalt för servern med `cacheHints` och returnerar
`ttlMs` och `cacheScope` vid varje läsning, precis som Python-servern.

`createCatalogClient()` låser fast `2026-07-28`, skickar med `cachePartition` och en
valfri delad `responseCacheStore`, och stänger av automatisk MRTR-uppfyllelse.
Nästa avsnitt förklarar varför.

## Så cachar TypeScript-klienten

TypeScript-klienten cachar som standard, med ett privat minnesbaserat lager per
klient. Den skiljer sig från Python-klienten på sätt som testerna synliggör:

| Beteende | Python `mcp` 2.3.0 | TypeScript-klient 2.4.0 |
| --- | --- | --- |
| Lista utan markör | Cachar endast den första sidan. | Går igenom alla sidor och cachar ett samlat resultat under den första sidans hintar. En kall listning skickar två förfrågningar här. |
| Lista med en markör, inklusive `""` | Når alltid servern. Ett `-32602` fel rensar den cachade första sidan. | Når alltid servern. Ett `-32602` fel rensar ingenting, så labben skickar `cacheMode: 'refresh'` för att börja om. |
| Privat partition | `CacheConfig(partition=...)` | Alternativet `cachePartition` . |
| Klocka | `CacheConfig(clock=...)` | `Date.now`, läses när du skapar klienten. Testerna simulerar `Date` först. |
| Liständring eller resursuppdatering via en `subscriptions/listen` ström | SDK:t rensar posten automatiskt. | SDK:t rensar posten automatiskt. |
| Ett resultat som nås via `input_required`, eller ett försått nytt försök | cachas aldrig. | `readResource()` cachar slutresultatet av ett automatiskt uppfyllt utbyte, enbart nycklat efter URI, och serverar den posten vid ett senare försått nytt försök. |

Specifikationen säger att resultat från ett nytt försök som innehåller `inputResponses` eller
`requestState` **FÅR INTE** cachas. Den säger också att klienter **FÅR INTE** servera
ett cachat svar för en förfrågan vars metod eller parametrar skiljer sig från
förfrågan som gav upphov till det. Den sista raden bryter mot båda reglerna. Canary-testet
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` bevisar det: ett försått `json` nytt försök får det cachade `csv` rapportresultatet.

Därför ställer labbklienten in `inputRequired: { autoFulfill: false }`. Därefter
`readResource()` avvisar den ett `input_required` resultat med
`UNSUPPORTED_RESULT_TYPE`, och `readWithInput()` driver varje omgång via
`client.request()`, som aldrig läser eller skriver i svarscachen. Om
canary-testet börjar fallera efter en SDK-uppgradering bör du läsa versionsinformationen innan
du tar bort det här skyddet.

Specifikationen beskriver varje sida som ett separat svar som kan cachas.
Det samlade resultatet är SDK:ts designval; det är säkert här eftersom
servern tillämpar en och samma `cacheScope` på varje sida, vilket specifikationen
kräver.

## Verifiera

```powershell
npm test
```

Förvänta dig `pass 8` och `fail 0`. Testerna kör servern i processen via
Streamable HTTP med en anpassad `fetch`, så inget lyssnar på en port. De
fixture-token `Bearer local-alice` och `Bearer local-bob` fungerar som
verifierade autentiseringsuppgifter; de är inte riktig autentisering.

Som övning kan du låta `cachePartition()` returnera ett konstant värde och köra
testerna igen. Testet för byte av anropare misslyckas eftersom Bob får Alices
cachade profil:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Återställ hashen innan du fortsätter.

## Källornas ursprung

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` och
  `ClientResponseCache` i det publicerade `dist` paketet.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` och `acceptedContent()`.
- [Cachningsspecifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  och [pagineringens specifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->