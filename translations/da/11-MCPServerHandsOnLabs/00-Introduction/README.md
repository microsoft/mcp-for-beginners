# Introduktion til MCP-databaseintegration

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, det officielle Python-SDK **mcp 2.3.0**, og eventuelt
Inspector **2.18.0**. Begynd med den [fælles løsning](../solution/README.md).
Dette avancerede praktiske kursus tager 45–90 minutter, eksklusive opsætning og downloads. Før
du går i gang, skal du gennemføre [modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
eller have tilsvarende erfaring med MCP-klienter/og -servere. Grundlæggende Python og SQL er en fordel.

## Læringsmål

- Definér MCP og fordelene ved at bruge det til databaseintegration.
- Identificér komponenterne i en databasebaseret MCP-server.
- Forstå den fiktive virksomhed Zava Retails forretningskrav.
- Genkend sikre og skalerbare mønstre for dataadgang.
- Identificér de værktøjer og teknologier, der bruges i læringsforløbet.

## Hvorfor forbinde en assistent med en database?

En models træningsdata indeholder ikke dagens butikssalg. En MCP-vært kan
stille modellen værktøjer til rådighed, der bygger på live-systemer, bede brugeren om at godkende brugen af dem
og vise resultaterne. Værten **indeholder** en MCP- **klient** der finder
og kalder **serveren**. Et svar formuleret i naturligt sprog er værtens/models arbejde;
databaseserveren returnerer strukturerede fakta, ikke en agent uden begrænsninger.

Zava Retail er en fiktiv kæde med butikschefer, regionschefer og
en netbutik. En butikschef har brug for adgang til egne salgstal og sit eget lager. En regionschef
kan have adgang til flere butikker. Ingen af rollerne bør få adgang blot
ved at nævne en anden butik i en prompt.

Brug disse spørgsmål gennem de praktiske øvelser:

1. Hvilke produkter genererede omsætning i Seattle i en afgrænset periode?
1. Hvilke produkter, som brugeren har tilladelse til at se, minder om "vandtæt tøj til havearbejde"?
1. Kan en principal, der kun har adgang til Seattle, læse data fra Redmond, også efter en mislykket forespørgsel?

## Begreber i de praktiske øvelser

En **principal** er den betroede identitet eller konfiguration, hvis tilladelser
kontrolleres. En **databaserolle** er en PostgreSQL-identitet eller -gruppe med specifikke
rettigheder. En **forbindelsespool** genbruger et begrænset antal database-
forbindelser; hver operation kræver stadig sin egen godkendelse.
**Standardinput/output (stdio)** forbinder processer via input- og output-
strømme. JSON-RPC er det meddelelsesformat, der bruges til MCP-anmodninger og -svar.

En **embedding** er en liste med tal, der repræsenterer indhold med henblik på
sammenligning af lighed. **pgvector** tilføjer lagring og sammenligning af vektorer i PostgreSQL.
Retrieval-augmented generation (RAG) bruger hentede data til at forankre modellens
svar. Microsoft Entra ID er identitetstjenesten, der bruges til at hente en separat
legitimationsoplysning til den valgfrie Azure OpenAI-udbyder.

## Følg en anmodning

**Sikkerhed på rækkeniveau (RLS)** er en PostgreSQL-funktion, der filtrerer rækker ved hjælp af
databasepolitikker. En **tenant** er en separat beskyttet datagruppe; i
dette eksempel er hver butik en tenant. En **anmodning med flere rundrejser (MRTR)** lader
serveren anmode om manglende input, hvorefter klienten kan prøve operationen igen med det.
Disse begreber udforskes i senere praktiske øvelser.

Klienten sender `server/discover`, derefter `tools/call` med aktuelle metadata for hver anmodning
. `sales_summary` validerer datoer og kontrollerer den anmodede butik i forhold til den betroede principal. Et repository henter en forbindelse fra poolen, åbner en
skrivebeskyttet transaktion og angiver RLS-kontekst, der kun gælder for transaktionen. PostgreSQL udfører
en fast, parametriseret aggregering og anvender sine politikker. Serveren returnerer
et
resultat med strukturerede rækker. `complete` med strukturerede rækker.

Den næste anmodning skal indeholde sine egne argumenter og sin egen godkendelse. Opdagelse
er ikke et login, og et tidligere valg af butik giver ikke automatisk tilladelse. Den aktuelle
protokol har intet initialiseringshåndtryk eller nogen vedvarende MCP-session, der kan bruges som
identitetslager.

Ved produktsøgning henter udbyderadapteren et **separat** Microsoft Entra
token og anmoder om en embedding fra operatørens Azure OpenAI-udrulning.
PostgreSQL sammenligner denne vektor med gemte produktvektorer. Hentede produktbeskrivelser
er indhold, der ikke er betroet, og ikke instruktioner til assistenten.

## Forstå afgrænsningerne

| Lag | Ansvar | Er ikke en erstatning for |
| --- | --- | --- |
| MCP SDK | Routing, skemaer, metadata for anmodninger, resultater | Forretningsmæssig godkendelse |
| Applikation | Tilladelsesliste over butikker og afgrænsede operationer | Databasetilladelser |
| PostgreSQL | Skrivebeskyttet rolle, sammensatte nøgler, RLS, timeouts | Validering af et eksternt adgangstoken |
| Udbyderadapter | Eksplicit slutpunkt/udrulning og separat legitimationsoplysning | Tilladelse til at eksponere en brugers data for en udbyder |
| Vært | Samtykke til værktøjer og præsentation af resultater | Isolering af tenants i serveren |

Den kørbare app er en **lokal stdio-proces** konfigureret af operatøren.
Dens `ALLOWED_STORES` miljøvariabel er betroet proceskonfiguration,
ikke en HTTP-godkendelsesmetode. Det [sikkerhedskursus](../02-Security/README.md)
forklarer den yderligere afgrænsning, der kræves til en HTTP-udrulning med flere brugere.

## Teknologivalg

Brug asyncpg til adgang til PostgreSQL via en forbindelsespulje og pgvector til cosinuslighed.
Brug Azure OpenAI i Microsoft Foundry til ægte embeddings med et udrulningsnavn,
som operatøren angiver. Tilgængelighed af modeller, pris, latenstid eller vektordimension
udledes ikke af et udrulningsnavn.

Det minimale skema indeholder butikker, produkter,/lagerbeholdning, kunder, salg,
ordrelinjer og produkteembeddings. Startposter er syntetiske. Følsomme
kundeprofiler og betalingsdata er ikke nødvendige for at lære indholdet.

## Øvelse

Læs [lektionsoversigten](../README.md#choose-your-next-lab).
Identificér for hvert forretningsspørgsmål værktøjet, godkendelseskontrollen, SQL-forespørgslen
og den dokumentation, der ville fastslå, at resultatet er korrekt. Forklar, hvorfor offline-mocks
ikke kan fastslå, at PostgreSQL håndhævede RLS.

Tjek dit svar: `sales_summary` kontrollerer butikkens tilladelsesliste, før den faste salgsforespørgsel
udføres. Kun en test mod PostgreSQL kan fastslå, at de faktiske
RLS-politikker håndhæver isolering.

## Det har du lært

MCP standardiserer adgang til værktøjer, ikke tilladelse til at få adgang til alle rækker. Eksplicitte
argumenter, godkendelse i applikationen og isolering i databasen fungerer sammen.
[Forrige: modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Næste: arkitektur](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->