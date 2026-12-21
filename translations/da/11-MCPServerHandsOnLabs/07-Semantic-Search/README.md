# Integration af semantisk søgning

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og den valgfrie Inspector **2.18.0**.
De [provider- og repository-adaptere](../../../../11-MCPServerHandsOnLabs/solution/retail.py) og
[indlæsningskommandoen](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) er det kørbare kildegrundlag for dette trin.
Afsæt 45–90 minutter, eksklusive opsætning og klargøring af cloudressourcer. Fuldfør
[værktøjsudviklingen](../06-Tools/README.md). Direkte indlæsning og søgning kræver
databasen fra lab 04 og den valgfrie providerkonfiguration fra lab 03;
adaptertestene kræver ingen af tjenesterne.

## Læringsmål

- Integrér Azure OpenAI-embeddings i Microsoft Foundry.
- Brug cosinuslighed med pgvector.
- Byg produktsøgning i naturligt sprog.
- Kombinér fuldtekstsøgning og vektorsignaler.
- Mål og optimér vektorforespørgsler.
- Generér anbefalinger ud fra produkters lighed.

## Sørg for, at indlæsning og hentning er kompatible

En embedding er en numerisk repræsentation, ikke en dokumentidentifikator eller en
tilladelse. Sammenlign kun vektorer, når de er oprettet med kompatible
model-/og deploymentindstillinger samt dimensioner. Dette eksempel anmoder om 1536 dimensioner
og gemmer `vector(1536)`. Vælg et deployment, der understøtter denne anmodning;
udled ikke kompatibilitet ud fra det brugervalgbare deploymentnavn.

Appens provideradapter bruger ressourceendepunktet plus
`/openai/v1/embeddings`. Anmodningens `model` er det faktiske deploymentnavn.
Den henter et separat Entra-adgangstoken til provideren og videresender ikke
et MCP-token. Se den [officielle vejledning om embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Der er ingen reserveadfærd med tilfældige vektorer eller opdigtede rangeringer. HTTP-fejl vises som
synlige fejl; ugyldige, ikke-endelige, nul- eller vektorer med forkert længde afvises.
Den injicerede providertest kontrollerer den udgående anmodning og svarets struktur,
men kontrol af et faktisk deployment og en identitet kræver et direkte kald med
passende legitimationsoplysninger.

## Generér produktvektorer

Fuldfør [databaseopsætningen](../04-Database/README.md) og
[providerkonfigurationen](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Gennemgå beskrivelserne, før du sender dem til en ekstern provider. De
medfølgende poster er syntetiske; rigtige katalog-/og kundedata kan være underlagt yderligere krav til
dataopbevaring og fortrolighed.

Angiv `INGEST_DATABASE_URL` kun til operatørens indlæsningsproces ved brug af
det separate, begrænsede login, der arver tilladelser `mcp_ingest` fra lab 04. Det kan læse
produktbeskrivelser og indsætte embeddings under politikker, der er afgrænset til butikken, men ikke
ændre salgs- eller kundedata. Dette er adskilt fra runtime-loginet. Indlæsningen
modtager ikke vilkårlig tekst fra en MCP-opkalder og eksponeres ikke som et værktøj.

Fra `solution`, kør:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Angiv også `DATABASE_URL` og `ALLOWED_STORES` som beskrevet i
[opsætningen af løsningen](../solution/README.md#run-against-real-dependencies), samt
providerindstillingerne fra lab 03. Indlæsningsprogrammet viser ikke nogen succesmeddelelse:
en normal afslutning betyder, at det er færdigt; der udskrives en fejl, hvis det mislykkes. Ryd
indlæsnings-DSN'en fra terminalen bagefter med `Remove-Item Env:INGEST_DATABASE_URL`.

Indlæsningen afgrænser hver transaktion efter butik, kalder den faktiske provider uden for
transaktionen og binder derefter den returnerede vektor som en SQL-værdi. Den
holder ikke en databasetransaktion åben, mens den venter på en ekstern embeddinganmodning.
Hvis kørslen gentages, opdateres eksisterende `(store_id, product_id)` embeddings.

Det lille lab bruger ét konfigureret deployment og ingen embeddingcache. Ved en
modelmigrering skal vektorkorpusset genopbygges i et versionsstyret tabel-/indeks, og
forespørgslerne skal skiftes atomisk; bland ikke gamle og/nye vektorer. En cache-nøgle i produktion
skal omfatte tenant,/dataklassifikation, modelversion, dimensioner og
normaliseret tekst samt have begrænset størrelse, udløbstid og ugyldiggørelse.

## Sammenlign semantisk og hybrid hentning

Kald `search_products` via en kompatibel vært, f.eks. den valgfrie
[VS Code-opsætning](../09-VS-Code/README.md), med:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Dette er værktøjets argumentobjekt. Værktøjet kontrollerer autorisationen **før**
det kalder provideren, så afviste butikker hverken bruger providerressourcer eller
foretager databaselæsninger. Det medfølgende `client.py` demonstrerer `sales_summary` kun;
det udfører ikke denne søgning. Hvis du ikke har en kompatibel vært, kan du i stedet bruge de offline
provider- og protokoltests; de afprøver ikke direkte søgning.

Semantisk tilstand rangerer efter `1 - cosine_distance`. Hybridtilstand kombinerer denne score
med PostgreSQLs fuldtekstrangering ved hjælp af eksplicitte eksempelvægte på 0,7 og 0,3.
Disse scorer er ikke kalibrerede sandsynligheder for relevans, og vægtene er ikke
et optimalt valg baseret på dokumentation. En deterministisk tie-breaker baseret på produkt-id stabiliserer
rangeringen ved ens scorer.

Den faste hybridforespørgsel prioriterer tydelighed og præcis evaluering på et lille datasæt.
Den hævder ikke at give effektiv HNSW-kandidathentning. Ved større datamængder skal du sammenligne
kandidatsæt filtreret efter tenant, reciprok rangfusion og eksakte baselines,
før du ændrer hentningsadfærden. Reciprok rangfusion kombinerer rangeringer
ud fra hvert elements placering på listerne; recall måler, hvor mange relevante
elementer en søgning finder. Evaluér recall efter RLS-filtrering.

## Anbefal relaterede produkter

`recommend_products(store_id, product_id, limit)` læser startproduktets vektor
i samme butikskontekst, forespørger efter lignende produkter og udelader startproduktet.
Et produkt-id fra en anden butik omgår ikke RLS eller applikationens butikskontrol.
Manglende embeddings giver eksplicitte fejl.

Søgning returnerer kildeprodukt-id'er, navne, beskrivelser og lighed. En vært
kan bruge disse oplysninger som kontekst til retrieval-augmented generation med kildehenvisninger
og adskillelse af instruktioner/og data. Dette eksempel opfinder ikke et chatmodel-deployment eller sender lydløst søgeresultater til en anden provider.
og data. Dette eksempel opfinder ikke et chatmodel-deployment eller sender lydløst søgeresultater til en anden provider.

## Afprøv

Forbered et lille relevanssæt: søgetekst, autoriseret butik, forventede produkter
og bevidst irrelevante elementer. Sammenlign semantisk og hybrid recall ved en
fast grænse, latenstid og provideromkostning. Medtag tomme resultater og en butik uden
vektorer. Påstå aldrig, at disse målinger stammer fra simulerede providerresponser.

Kør providertestene fra `solution` først:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testene bør afsluttes uden fejl; de bruger en injiceret provider.
Efter direkte indlæsning skal du kontrollere antallet af vektorer/og dimensioner pr. butik og køre søgning
med runtime-rollen. Registrér den faktiske model/deployment-/version og datoer sammen med
dine målinger.

Kontrollér din forståelse: Hvis providerens embeddings fejler, returnerer søgningen en
fejl i stedet for opdigtede resultater. En direkte sammenligning af relevans kræver
rigtige vektorer, der er genereret med kompatible model- og dimensionsindstillinger.

## Det har du lært

Nyttig hentning kræver kompatible vektorer, tenantisolering og målt
relevans. [Forrige: værktøjsudvikling](../06-Tools/README.md) |
[Næste: test og fejlfinding](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->