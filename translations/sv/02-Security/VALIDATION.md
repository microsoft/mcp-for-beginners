# Migreringsunderlag för modul 02

Observerat **3 december 2026 (UTC)**. Den här rapporten omfattar de engelska
lektionerna i modul 02 och `samples/cimd-dcr-auth`, inte hela kursplanen.
Migreringen bygger vidare på den separata beroendeuppdateringen i
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Den slår inte samman, ändrar eller ersätter den pull requesten.

## Mål och ursprung

- Protokoll: [MCP `2026-07-28`][spec], den senaste officiella stabila revisionen
  som observerades på valideringsdatumet.
- Körmiljö: Node.js **26.14.0**, npm **11.21.3**.
- Officiellt TypeScript-SDK: server/klient/kärna **2.4.0**, Node-adapter
  **2.1.2**, Express-adapter **2.0.2**.
- Inspector: **2.17.0**, byggd från den officiella releasekällan vid incheckningen
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Den byggda CLI:ns `--version` returnerar `2.17.0`.

Exemplet följer verifierade SDK-deklarationer och dessa uppströmskällor:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([modern serverfabrik][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registrering av primitiver och utmaningar för behörighetsomfång][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth-orkestrering och bindning av utfärdare][oauth]).

Det här är källreferenser, inte påståenden om att kursens exempel har kopierats
från ett uppströmsexempel. Kursens tester är originalintegrationskod.

## Inbyggda kommandoradsresultat

Kör från `02-Security/samples/cimd-dcr-auth` med ovanstående körmiljö:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Kontroll | Observerat resultat |
| --- | --- |
| Ren installation från låsfil | Godkänt |
| Strikt TypeScript-bygge | Godkänt |
| Inbyggda tester | 21 godkända, inklusive de ursprungliga 12 testerna |
| Verklig CLI-integration med Inspector | 1 godkänt: lista verktyg, anropa båda verktygen |
| Tidigare inbyggd npm-granskning | Avslutningskod 0; inga fynd returnerades |
| Slutlig uppdatering av granskningen | EJ VERIFIERAT: HTTP 429; direkt TLS-fel från registret |

`test:inspector` kräver `INSPECTOR_CLI` för att ange den installerade eller
källbyggda CLI-ingångspunkten för 2.17.0. Den kör den filen med samma Node
körbara fil som testköraren. Den installerar inte Inspector globalt eller
använder någons sparade OAuth-autentiseringsuppgifter.

Inspectors npm-paket validerades inte: det konfigurerade registret
tillhandahöll inte 2.17.0-paketet under förberedelserna av granskningen. En lyckad
körning här är belägg för den officiella **källbygget**, inte bevis
på att `npx` den versionen kan hämtas från alla register.

Den slutliga uppdateringen av säkerhetsråd från det konfigurerade registret returnerade HTTP
`429 Too Many Requests`. En separat begäran till `registry.npmjs.org` misslyckades med
TLS-handskakningen; TLS-verifieringen inaktiverades inte. En tidigare lyckad
granskning returnerade inga fynd, men ingen av de misslyckade uppdateringarna är en ren granskning.

## Vad testerna omfattar

Resursservern använder samma applikationsfabrik och JWT-verifierare i
tester och vid normal start. Det finns ingen förbikoppling av autentisering i produktion.
Den isolerade utfärdaren finns endast under `test/` och genererar nya signerings-
nycklar för varje testfixtur.

- Faktiska HTTP `server/discover`, `tools/list`, samt båda `tools/call`
  åtgärderna; moderna metadata för begäranden och speglade headers.
- `resultType: "complete"`, privat discovery/cacheledtrådar för listning, stöd för
  versioner `-32022`, avvisning av äldre initiering och `405` för
  GET/och DELETE-åtgärder med sessionsstil.
- JWT-verifiering, saknad och felaktigt utformad auktorisering, utgångstid, utfärdare,
  målgrupp, klientidentitet, omfattningar samt beteende för Host och Origin.
- `403 insufficient_scope` med en upptäckbar utmaning för behörighetsomfång innan
  `greet` körs; `registration-info` är fortsatt tillgängligt för verifierade anropare.
- Auktoriseringskodutbyte med S256 och resursindikatorer via det officiella SDK:t.
  Testutfärdaren binder koden till dess utmaning, klient, omdirigerings-URI
  och resurs, och utfärdar sedan en riktig JWT som godtas av resursservern.
- Kontroller av RFC 9207-utfärdare före utbyte, exakt jämförelse av utfärdare och
  registrering knuten till utfärdaren när en annan auktoriseringsserver väljs.
- Kompatibilitet för DCR-begärans/svar, CIMD-identifierarens/dokumentformat samt
  bevarande av tjänstefel som fel i stället för autentiserings-
  framgång eller reservlösning med en ogiltig användartoken.

Exemplet annonserar inte resurser, prompter, prenumerationer, handtag för applikationstillstånd eller MRTR-
interaktioner. Säkerhetskraven för dessa förklaras i lektionerna, men de framställs inte som implementerad testtäckning.
interaktioner. Säkerhetskraven för dessa förklaras i lektionerna, men de framställs inte som implementerad testtäckning.

## Dokumentation och täckningsbegränsningar

Alla sex engelska säkerhetslektioner och exempel-README-filen anger mål-
revisionen och aktuella källor om auktorisering/och säkerhet. De angivna reparationerna av referenslänkar
ingår. Översättningar och översatta bilder är oförändrade;
översättningsarbetsflödet måste återskapa dem från dessa engelska källor.

Översättningskällor, relativt till `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Standardmässig Markdown-lintning med avgränsat omfång är fortfarande **underkänd** på grund av befintlig formatering:
659 fynd jämfört med 666 i den oförändrade säkerhetsbaslinjen, fördelade på de
ursprungliga sju dokumenten. En separat jämförelse som bortser från radlängd
ger 272 jämfört med 278 fynd. Migreringen gör inte anspråk på ett rent lintresultat
och undertrycker inte lintregler för hela kodbasen.

Den avgränsade granskningen av Markdown-länkar hittade alla 37 lokala fillänkar och kontrollerade
de nya ankarlänkarna till begärandemodellen. Av 77 unika externa URL:er svarade 75
utan problem. ISO 27001-sidan returnerade HTTP 403 och den länkade Microsoft
Tech Community-artikeln om API Management returnerade HTTP 400; båda är
**overifierade**, och har inte bekräftats vara trasiga eller tyst räknats som godkända.
Råa HTML-länkar, URL:er i kodblock och orelaterade ankarlänkar
ingick inte i den här kontrollen.

OAuth-testerna simulerar samtycke och omdirigeringar med en loopback-utfärdare.
De är inte ett webbläsartest mot en verklig identitetsleverantör./Offentlig HTTPS-värdning och hämtning av CIMD
, verkligt användarsamtycke, inställningar i leverantörens kontrollpanel,
policy för uppdateringstoken, molndistribution och SSRF-/utgående trafik
är fortsatt **overifierade**. Använd en auktoriseringsleverantör som underhålls
och följ den [aktuella vägledningen om auktorisering][auth] och [säkerhet][security]
innan driftsättning.

Beroendegranskningen är ett resultat från pakethanteraren vid en viss tidpunkt, inte ett
säkerhetsgodkännande, en lösning av GitHub-varningar eller en granskning av varje
verktygs beteende. Råa varningsposter och privata granskningsdata ingår inte
i den här offentliga rapporten.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->