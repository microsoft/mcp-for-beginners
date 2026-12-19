# Værktøjsudvikling

Denne lektion retter sig mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og valgfri Inspector **2.18.0**.
Alle værktøjer findes i [den kanoniske server](../../../../11-MCPServerHandsOnLabs/solution/server.py); sammensæt ikke
en ekstra applikation ud fra delvise kodestykker.
Afsæt 45–90 minutter, eksklusive opsætning. Fuldfør
[serverimplementeringen](../05-MCP-Server/README.md) og installer
[testafhængighederne](../solution/README.md#run-without-external-services).

## Læringsmål

- Design værktøjer med validerede parametre.
- Implementer databaseadgang, der er modstandsdygtig over for SQL-injektion.
- Eksponér nyttig skemainspektion.
- Byg tilpasset salgsanalyse.
- Gør fejl tydelige, og håndtér dem uden at opfinde data.
- Afgræns værktøjsarbejdet, og mål ydeevnen.

## Vælg en snæver kontrakt

| Værktøj | Nødvendige forretningsargumenter | Resultat |
| --- | --- | --- |
| `health` | `store_id` | Databasens tilgængelighed |
| `schema` | `store_id` | Synlig detailhandelstabel/kolonnemetadata |
| `sales_summary` | `start`, `end`; `store_id` angivet eller valgt via MRTR | Omsætningsaggregater for de 50 bedst sælgende produkter |
| `search_products` | `store_id`, `query`; valgfri afgrænset `limit`, `mode` | Semantiske eller hybride produktmatch |
| `recommend_products` | `store_id`, positive `product_id`; valgfri afgrænset `limit` | Lignende autoriserede produkter, bortset fra startproduktet |

Datoer angiver et halvåbent interval `[start, end)` på højst 366 dage. Søgetekst
er på 1-1000 tegn; resultatgrænser er 1-50. Butiksidentifikatorer har et
afgrænset format, men **principalens tilladelsesliste**, ikke formatet, giver adgang.

Skrivebeskyttede værktøjsannoteringer hjælper værter med at træffe beslutninger. De håndhæver ikke
tilladelser. Autorisation, skrivebeskyttede transaktioner, SELECT-only-tilladelser, RLS
og parameterisering gør det.

## Erstat vilkårlig SQL med navngivne forespørgsler

Appen understøtter skemafinding og omsætningsanalyse gennem eksplicitte
handlinger. Modellen kan ikke indsende SQL, vælge en forbindelses-
rolle, angive RLS-kontekst direkte eller angive vilkårlige identifikatorer.

Gennemgå `SALES_SQL` og `SEARCH_SQL` i [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Butiks-id'er, datoer, vektorer, tekst og grænser bindes som værdier. En nøgleordsblokliste
eller en strengkontrol for "SELECT-only" er ikke en SQL-parser eller en sikkerhedsgrænse.

Hvis du vil tilføje en ny rapport, skal du angive dens forretningsparametre, skrive en fast forespørgsel,
afgrænse dens join med tenant-tabeller og teste autorisation og SQL-binding, før værktøjet registreres
. Hvis identifikatorer skal variere, skal du knytte en lille, eksplicit enum til faste SQL-
fragmenter; pladsholdere binder værdier, ikke SQL-syntaks.

## Følg MRTR-flowet

Kald `sales_summary` med datoer, men uden en butik:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Dette er et parameterobjekt for et værktøjskald, ikke en komplet rå JSON-RPC-konvolut.
SDK'et tilføjer metadata for den aktuelle anmodning.

Serveren returnerer `input_required` med en `inputRequests.store` post, hvis
metode er `elicitation/create` og hvis `params.requestedSchema` er et objekt-
skema. En kompatibel klient indsamler valget og prøver derefter det samme værktøj
og argumenter igen med `inputResponses`. Gengiv uigennemsigtige værdier `requestState` uændret, hvis
SDK'et returnerede en.

Handleren bruger `ctx.input_responses` og `types.ElicitResult` i Python,
ikke gæt på attributter med wire-formatets camelCase. Den kontrollerer accept/afvisning/annullering,
validerer den valgte værdi og autoriserer igen før forespørgslen. Intet databasearbejde
udføres under spørgsmålsrunden eller ved annullering.

Det aktuelle flow kræver ingen fortsættelsesnøgle fra applikationen: datoerne forbliver
eksplicitte, og butikssvaret er ikke en adgangsbillet. Stol ikke på afspillede eller
uopfordrede inputsvar som autorisation. Hvis en senere øvelse tilføjer
godkendelsesfølsomt arbejde, skal godkendelsestilstanden knyttes/til den autentificerede bruger og den
præcise handling; dette eksempel på valg af butik er ikke en godkendelse af sideeffekter.

## Returner fakta og nyttige fejl

Rapporten bruger en `CallToolResult` med menneskeligt læsbart indhold og
`structured_content`. Andre værktøjer returnerer ordbøger, som SDK'et pakker ind i
aktuelle resultater. En afvist butik, et ugyldigt interval, en manglende embedding eller en afhængigheds
fejl er en fejl, aldrig et vellykket tomt reserve-resultat.

Søgning returnerer ikke lydløst søgeordsresultater, hvis embedding-tjenesten fejler.
Gør fejlen synlig, så værten kan forklare den, prøve igen under en udtrykkelig
afgrænset politik eller vælge et andet værktøj. Læk ikke udbydersvar eller
oplysninger om databaseforbindelsen til modellen.

## Øvelse

Fra `solution`, kør MRTR- og valideringstestene:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Sammenlign kald med manglende butik, annulleret butik og uautoriseret butik i
[testkilden](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Bekræft
at et Redmond-valg under en principal, der kun har adgang til Seattle, hverken berører
repository'et eller udbyderen.

Design en afgrænset lagerrapport ved hjælp af den eksisterende kolonne for produktlager.
Angiv autorisations- og outputkontrakten, før du tilføjer rapporten. Mål
forespørgslen på rigtige data i stedet for at betragte små offline-testtider som
belastningstestresultater.

Kontrollér din forståelse: En anmodning om en butik via MRTR leverer input,
ikke tilladelse. Serveren skal autorisere den valgte butik, før den tilgår
repository'et eller udbyderen.

## Det har du lært

Gode værktøjer eksponerer forretningshandlinger, ikke rå autoritet.
[Forrige: serverimplementering](../05-MCP-Server/README.md) |
[Næste: semantisk søgning](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->