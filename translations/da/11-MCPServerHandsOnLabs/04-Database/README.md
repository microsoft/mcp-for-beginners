# Databasedesign og skema

Denne lektion er rettet mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og den valgfrie Inspector **2.18.0**.
SQL i denne lektion bruges til databaseopsætning, ikke til en selvstændig MCP-server.
Afsæt 45–90 minutter, eksklusive installation og klargøring. Gennemfør
[opsætningen](../03-Setup/README.md); liveøvelsen kræver desuden en
dedikeret PostgreSQL-installation, pgvector, `psql`og en klargøringsrolle.

## Læringsmål

- Design et skema til detailhandel med flere lejere.
- Brug PostgreSQL med pgvector.
- Konfigurér RLS til dataisolering.
- Generér syntetiske testdata.
- Optimér forespørgsler til detailhandel ud fra målte planer.
- Implementér og verificér procedurer for sikkerhedskopiering/og gendannelse.

## Opret en sammenhængende detailhandelsmodel

Læs [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) fra top til bund, før du anvender det.
Det opretter seks tabeller med lejernøgler:

| Tabel | Formål | Vigtig relation |
| --- | --- | --- |
| `stores` | Lejerregister | `store_id` primærnøgle |
| `products` | Katalog, priser og lagerbeholdning | `(store_id, product_id)` |
| `customers` | Syntetiske kundeposter | `(store_id, customer_id)` |
| `sales` | Kundekøb med dato | Sammensat fremmednøgle til kunden |
| `sale_items` | Produktmængde og -pris på salgstidspunktet | Sammensatte fremmednøgler til salg og produkt |
| `product_embeddings` | Søgevektorer | Sammensat fremmednøgle til produkt |

Prisen på salgstidspunktet hører til på ordrelinjen, så senere ændringer af katalogpriser ikke
skriver historisk omsætning om. Numeriske begrænsninger forhindrer negative priser og
lagerbeholdninger samt ikke-positive salgsmængder. Sammensatte nøgler forhindrer referencer på tværs af butikker,
selv når butikker genbruger det samme numeriske produkt-/og kunde-id.

RLS aktiveres og gennemtvinges for alle seks tabeller. SELECT-politikken sammenligner `store_id`
med en transaktionslokal indstilling og returnerer ingen rækker, hvis denne indstilling
mangler/eller er tom. Rollen `mcp_reader` får kun SELECT.

## Klargør en isoleret labdatabase

Brug en isoleret PostgreSQL-installation med pgvector tilgængeligt og en
adgangskodebeskyttet loopback-lytter eller en godkendt privat tjeneste. Aktivér ikke
trust-godkendelse, eksponér ikke en delt vært, og genbrug ikke en produktionsdatabase.

Opret som operatør en **ny, tom, dedikeret database** ved hjælp af dine godkendte
databaseværktøjer. Hvis du for eksempel har PostgreSQLs `createdb` og `psql` værktøjer
installeret, skal du først vælge den ønskede vært og klargøringsbruger via
beskyttet libpq-konfiguration. Klargøringsidentiteten skal have tilladelse til at
oprette databasen, rollerne og udvidelsen. På en delt klynge skal du først kontrollere, at
rollenavnene `mcp_reader` og `mcp_ingest` ikke allerede er i brug: roller er
på klyngeniveau.

De følgende kommandoer køres fra `solution`. Brug en adgangskodeprompt eller en beskyttet
legitimationsfil i stedet for at indlejre en adgangskode i en kommando:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` udskriver normalt ingenting ved succes; hver `psql` kommando slutter med
`COMMIT`. Stop, hvis en kommando fejler. Filerne opretter objekter; de sletter ikke
eksisterende databaser eller overskriver stiltiende en tidligere lab. Seed-filen kræver en
klargøringssuperbruger, fordi tvungen RLS gælder for almindelige ejere.

Klargør i den dedikerede klynge et login uden ejerskab, der arver
`mcp_reader`. Brug en interaktiv adgangskodeprompt, ikke en SQL-adgangskode, der gemmes i koden:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Kør i psql `\password zava_app`, og giv derefter CONNECT på den dedikerede lab-
database efter behov i henhold til din politik for databaseadgang. Hold klargøringsrollen
og indlæsningsrollen adskilt fra `zava_app`. Kontrollér, at runtime-login ikke kan
oprette objekter i `public` eller `retail`; tilbagekald rettigheder til oprettelse i det offentlige skema
hvis din klynges standardindstillinger stadig giver dem.

Opret til indlejringsfasen et **andet** login, der arver `mcp_ingest`
og angiv dets adgangskode interaktivt:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Skemaet giver denne gruppe læseadgang samt INSERT/og UPDATE, men kun på indlejringer,
med skrivepolitikker begrænset til den enkelte butik. Det giver ikke skriverettigheder til salg,/kunder eller
medlemskab til runtime-login. Brug kun dette login til `INGEST_DATABASE_URL`.

Seed-filen indeholder to butikker, tre produkter, syntetiske kunder og
salg med kendte totaler. Den indeholder **ingen opdigtede indlejringer**. Kør den som
den dedikerede klargøringssuperbruger; tvungen RLS er ikke en grund til at
give runtime-rollen skriverettigheder.

## Verificér reel isolering

Konfigurér `TEST_DATABASE_URL` med det begrænsede runtime-login, og kør
[den aktive RLS-test](../solution/README.md#verify-real-postgresql-isolation).
Den kontrollerer manglende kontekst, begge butikker på en forbindelse i puljen, samtidige
forespørgsler, oprydning efter rollback og afviste skrivninger.

Offline-transaktionsmockups beviser ikke, at RLS virker. En PostgreSQL-parser beviser ikke,
at pgvector-udvidelsen findes, eller at rolletildelinger og politikker fungerer. Kør den
aktive test mod din egen database for at kontrollere disse forhold.

## Forstå vektorlager og indekser

Eksemplet bruger `vector(1536)`, cosinusafstand og et HNSW-indeks. Det er et
eksplicit skemavalg, ikke en påstand om alle modellers output. Indlejringer til indlæsning og
forespørgsler skal bruge den samme/modelkonfiguration og dimension.
Gennemgå [semantisk søgning](../07-Semantic-Search/README.md) før du genererer vektorer.
Cosinusafstand sammenligner vektorernes retninger. Hierarchical Navigable Small World
(HNSW) er et indeks, der effektivt finder nærliggende vektorer.

Den afgrænsede salgsforespørgsel har et `(store_id, sold_on)` indeks. Produktbeskrivelser
har et Generalized Inverted Index (GIN) til fuldtekstsøgning. Den enkle
kombinerede forespørgsel til hybridrangering bruger muligvis ikke
tekst- eller/vektorindekset optimalt; behold nøjagtig rangering til små labs,
og evaluér derefter kandidatudtrækning,/sammenlægning og planer, der udvælger lejere, på rigtige data.

Brug `EXPLAIN (ANALYZE, BUFFERS)` på repræsentative skrivebeskyttede forespørgsler i en test-
database. Sammenlign planer og resultater før og/efter indeksering. Undlad at gennemtvinge
`enable_seqscan=off`, angive privilegerede serverindstillinger på almindelige forbindelser i forbindelsespuljen
eller påstå gennemløbstal uden målinger.

## Øvelse i sikkerhedskopiering og gendannelse

Brug godkendte `pg_dump`, og sikkerhedskopiér kun din dedikerede labdatabase i brugerdefineret
format. Gendan til en **anden, tom, midlertidig database** med `pg_restore`
og stop ved fejl. Roller er objekter på klyngeniveau; genskab medlemskabet af den begrænsede
rolle bevidst, og gennemgå rettighederne efter gendannelsen.

Kontrollér rækkeantal, kendte omsætningstotaler, vektordimensioner, afvisning fra RLS uden
kontekst og resultater for godkendte butikker i forhold til den gendannede database. At en fil
findes på disken, betyder ikke, at en gendannelsestest er gennemført. Beskyt sikkerhedskopier som
følsomme data, og følg din organisations politik for opbevaring.

Kontrollér din forståelse: runtime-login må ikke eje tabellerne eller omgå
RLS. Seed-filen indeholder omsætning i Seattle på `"160.00"` for to regnjakker; den aktive test verificerer dette mod den rigtige database.
den aktive test verificerer dette mod den rigtige database.

## Det har du lært

Skemaintegritet, mindst mulige rettigheder, RLS og transaktionsomfang understøtter hinanden.
hinanden. [Forrige: opsætning](../03-Setup/README.md) |
[Næste: serverimplementering](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->