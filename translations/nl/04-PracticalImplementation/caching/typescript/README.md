# Een catalogus cachen in TypeScript

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Deze port van de [cachingles](../README.md) biedt dezelfde catalogus aan met de
TypeScript-SDK. De tests tellen de verzoeken die de server bereiken in elk
scenario uit de
[tabel met het aantal fetches](../README.md#count-the-requests-that-reach-the-server),
dus rond eerst de Python-les af.

## Vereisten en installatie

Gebruik Node.js 26.14.0. Voer in deze map het volgende uit:

```powershell
npm ci
npm run build
```

De modulaire client-, server- en core-pakketten zijn vastgezet op 2.4.0, Zod op
4.6.7, `@types/node` op 26.0.0 en TypeScript op 6.0.3.

De `cross-spawn` override zet de upstream-releasecommit 7.1.1 vast
`f408280b07671b1c24d22c7282259016da80403a`, volgens de conventie in de repository
voor de gepatchte Windows-afhankelijkheid voor het starten van processen. npm controleert de
archiefintegriteit van het lockbestand; TLS omzeilen is niet nodig.

## Voer uit

```powershell
npm run client
```

De client start de server via stdio en toont wat elke leesbewerking heeft opgeleverd.
Net als in de Python-les betekent een herhaald antwoordnummer dat de client
die leesbewerking uit zijn cache heeft geleverd:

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

De echte uitvoer is over meer regels verdeeld. Elke rapportleesbewerking bestaat uit twee
verzoeken: een `input_required` ronde, gevolgd door een nieuwe poging die het antwoord bevat.
Geen van beide wordt gecachet, dus de nummers slaan over.

`npm start` biedt dezelfde catalogus via stdio aan voor elke MCP-client.

## De bestanden begrijpen

| Bestand | Functie |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | De catalogusserver, een `RequestLog` van elk verzoek dat de server bereikt, en een Streamable HTTP-eindpunt in hetzelfde proces achter fixture-bearertokens. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` voor een autorisatiecontext, `createCatalogClient()`, en `readWithInput()` voor MRTR-rondes. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) en [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | De stdio-demo hierboven. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Eén test per scenario met aantal fetches. |

De server gebruikt de low-level `Server` omdat de catalogus zijn eigen
pagina's beheert. De server stelt de hint voor lijsten globaal in met `cacheHints` en retourneert
`ttlMs` en `cacheScope` bij elke leesbewerking, net als de Python-server.

`createCatalogClient()` zet vast `2026-07-28`, geeft door `cachePartition` en een
optionele gedeelde `responseCacheStore`, en schakelt automatische MRTR-afhandeling uit.
In de volgende sectie wordt uitgelegd waarom.

## Hoe de TypeScript-client cachet

De TypeScript-client cachet standaard, met een privégeheugenopslag per
client. Hij verschilt op manieren van de Python-client die in de tests zichtbaar worden:

| Gedrag | Python `mcp` 2.3.0 | TypeScript-client 2.4.0 |
| --- | --- | --- |
| Lijst zonder cursor | Cachet alleen de eerste pagina. | Doorloopt elke pagina en cachet één samengevoegd resultaat onder de hints van de eerste pagina. Een koude lijstaanvraag verstuurt hier twee verzoeken. |
| Lijst met cursor, inclusief `""` | Bereikt altijd de server. Een `-32602` fout verwijdert de gecachete eerste pagina. | Bereikt altijd de server. Een `-32602` fout verwijdert niets, zodat het lab kan `cacheMode: 'refresh'` opnieuw beginnen. |
| Privépartitie | `CacheConfig(partition=...)` | De `cachePartition` optie. |
| Klok | `CacheConfig(clock=...)` | `Date.now`, ingelezen wanneer je de client aanmaakt. De tests simuleren `Date` eerst. |
| Lijstwijziging of resource-update op een `subscriptions/listen` stream | De SDK verwijdert de entry automatisch uit de cache. | De SDK verwijdert de entry automatisch uit de cache. |
| Een resultaat verkregen via `input_required`, of een vooraf ingevulde nieuwe poging | Wordt nooit gecachet. | `readResource()` cachet het eindresultaat van een automatisch afgehandelde uitwisseling, alleen op URI gesleuteld, en levert die entry bij een latere vooraf ingevulde nieuwe poging. |

De specificatie zegt dat resultaten van een nieuwe poging die `inputResponses` of
`requestState` **MUST NOT** bevat, NIET gecachet MOGEN worden. Ook staat erin dat clients **MUST NOT** een gecachet antwoord mogen leveren voor een verzoek waarvan de methode of parameters verschillen van het
verzoek dat het antwoord heeft opgeleverd. De laatste rij overtreedt beide regels. De canary-test
bewijst dit: een vooraf ingevulde
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` nieuwe poging krijgt het gecachete `json` rapport. `csv` Dus stelt de client in het lab

in. Vervolgens `inputRequired: { autoFulfill: false }`wijst
`readResource()` een `input_required` resultaat met
`UNSUPPORTED_RESULT_TYPE`af, en `readWithInput()` stuurt elke ronde via
`client.request()`aan, dat de antwoordcache nooit leest of beschrijft. Als de
canary na een SDK-upgrade begint te falen, controleer dan de release-opmerkingen voordat
je deze beveiliging verwijdert.

De specificatie beschrijft elke pagina als een afzonderlijk cachebaar antwoord.
Het samengevoegde resultaat is een ontwerpkeuze van de SDK; het blijft hier veilig omdat de
server één `cacheScope` op elke pagina toepast, zoals de specificatie
vereist.

## Verifiëren

```powershell
npm test
```

Verwacht `pass 8` en `fail 0`. De tests voeren de server in hetzelfde proces uit via
Streamable HTTP met een aangepaste `fetch`, zodat er geen poort openstaat. De
fixture-tokens `Bearer local-alice` en `Bearer local-bob` fungeren als
gevalideerde inloggegevens; het is geen echte authenticatie.

Maak als oefening `cachePartition()` een constante retourneren en voer de
tests opnieuw uit. De test voor het wisselen van aanroeper faalt omdat Bob het gecachete profiel van Alice krijgt:
Herstel de hash voordat je verdergaat.

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Herstel de hash voordat je verdergaat.

## Herkomst van de bron

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` en
  `ClientResponseCache` in de gepubliceerde `dist` bundel.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` en `acceptedContent()`.
- [Specificatie voor caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  en [specificatie voor paginering](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->