# Databasedesign og skjema

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og valgfri Inspector **2.18.0**.
SQL i denne leksjonen brukes til databaseoppsett, ikke til en frittstående MCP-server.
Beregn 45–90 minutter, installasjon og klargjøring ikke medregnet. Fullfør
[oppsettet](../03-Setup/README.md); den praktiske øvelsen krever i tillegg en
PostgreSQL-installasjon som kan kastes, pgvector, `psql`, og en klargjøringsrolle.

## Læringsmål

- Utform et detaljhandelskjema med flere leietakere.
- Bruk PostgreSQL med pgvector.
- Konfigurer RLS for dataisolering.
- Generer syntetiske testdata.
- Optimaliser detaljhandelsspørringer basert på målte planer.
- Implementer og verifiser prosedyrer for sikkerhetskopiering og/gjenoppretting.

## Lag en helhetlig detaljhandelsmodell

Les [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) fra begynnelse til slutt før du tar det i bruk.
Det oppretter seks tabeller med leietakernøkler:

| Tabell | Formål | Viktig relasjon |
| --- | --- | --- |
| `stores` | Leietakerregister | `store_id` primærnøkkel |
| `products` | Katalog, pris og lagerbeholdning | `(store_id, product_id)` |
| `customers` | Syntetiske kundeposter | `(store_id, customer_id)` |
| `sales` | Kjøp foretatt av kunder på angitte datoer | Sammensatt fremmednøkkel til kunde |
| `sale_items` | Produktmengde og pris på salgstidspunktet | Sammensatte fremmednøkler til salg og produkt |
| `product_embeddings` | Søkevektorer | Sammensatt fremmednøkkel til produkt |

Salgsprisen hører hjemme på linjeelementet, slik at senere endringer i katalogprisen ikke
overskriver historiske inntekter. Numeriske begrensninger hindrer negative priser og
lagerbeholdning samt salgsantall som ikke er positive. Sammensatte nøkler hindrer kryssbutikk-
referanser selv når butikker bruker samme numeriske produkt-/og kunde-ID-er.

Alle seks tabellene aktiverer og tvinger RLS. SELECT-policyen sammenligner `store_id`
med en transaksjonslokal innstilling og returnerer ingen rader hvis innstillingen
mangler/eller er `mcp_reader` Rollen får bare SELECT.

## Klargjør en isolert labdatabase

Bruk en isolert PostgreSQL-installasjon med pgvector tilgjengelig og en
passordbeskyttet loopback-lytter eller godkjent privat tjeneste. Ikke aktiver
trust-autentisering, eksponer en delt vert eller bruk en produksjonsdatabase på nytt.

Som operatør oppretter du en **ny, tom, dedikert database** ved hjelp av de godkjente
databaseverktøyene dine. For eksempel, med PostgreSQLs `createdb` og `psql` verktøy
installert, velg først ønsket vert og klargjøringsbruker via
beskyttet libpq-konfigurasjon. Klargjøringsidentiteten må ha tillatelse til å
opprette databasen, roller og utvidelsen. På en delt klynge må du først kontrollere at
rollenavnene `mcp_reader` og `mcp_ingest` ikke allerede er i bruk: roller er
omfattende for hele klyngen.

Følgende kommandoer kjøres fra `solution`. Bruk en passordforespørsel eller en beskyttet
legitimasjonsfil i stedet for å bygge inn et passord i en kommando:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` skriver vanligvis ingenting ved suksess; hver `psql` kommando avsluttes med
`COMMIT`. Stopp hvis en kommando feiler. Filene oppretter objekter; de sletter ikke
eksisterende databaser eller overskriver i stillhet et tidligere laboppsett. Seed-filen krever en
klargjørings-superbruker fordi tvungen RLS gjelder vanlige eiere.

I den dedikerte klyngen klargjør du en innlogging som ikke er eier, og som arver
`mcp_reader`. Bruk en interaktiv passordforespørsel, ikke et SQL-passord som lagres i versjonskontroll:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

I psql kjører du `\password zava_app`, og gir deretter CONNECT på den dedikerte lab-
databasen etter behov i henhold til tilgangspolicyen for databasen. Hold klargjøringsrollen
og inntaksrollen atskilt fra `zava_app`. Kontroller at kjøretidsinnloggingen ikke kan
opprette objekter i `public` eller `retail`; trekk tilbake rettigheter til å opprette objekter i det offentlige skjemaet
hvis standardinnstillingene for klyngen fortsatt gir slike rettigheter.

For innbyggingsfasen oppretter du en **annen** innlogging som arver `mcp_ingest`
og angir passordet interaktivt:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Skjemaet gir denne gruppen lesetilgang pluss INSERT/og UPDATE bare på embeddings,
med butikkomfattende skrivepolicyer. Det gir ikke skrivetilgang til salg,/kunder eller
medlemskap til kjøretidsinnloggingen. Bruk denne innloggingen bare til `INGEST_DATABASE_URL`.

Seed-filen inneholder to butikker, tre produkter, syntetiske kunder og
salg med kjente totaler. Den inneholder **ingen oppdiktede embeddings**. Kjør den som
den dedikerte klargjørings-superbrukeren; tvungen RLS er med hensikt ingen unnskyldning
for å gi kjøretidsrollen skrivetillatelser.

## Bekreft reell isolasjon

Konfigurer `TEST_DATABASE_URL` med den begrensede kjøretidsinnloggingen og kjør
[live RLS-testen](../solution/README.md#verify-real-postgresql-isolation).
Den kontrollerer manglende kontekst, begge butikker på én tilkobling fra en pool, samtidige
forespørsler, opprydding ved rollback og avviste skrivinger.

Frakoblede transaksjons-mocker beviser ikke RLS. En PostgreSQL-parser beviser ikke
at pgvector-utvidelsen finnes, eller at rolletillatelser og policyer fungerer. Kjør
live-testen mot din egen database for å kontrollere disse egenskapene.

## Forstå vektorlager og indekser

Eksemplet bruker `vector(1536)`, cosinusavstand og en HNSW-indeks. Dette er et
uttrykkelig skjemavalg, ikke en påstand om resultatet fra alle modeller. Inntaks- og
spørrings-embeddings må bruke samme distribusjons-/modellkonfigurasjon og dimensjon.
Se gjennom [semantisk søk](../07-Semantic-Search/README.md) før du genererer vektorer.
Cosinusavstand sammenligner vektorenes retninger. Hierarchical Navigable Small World
(HNSW) er en indeks for effektivt å finne vektorer i nærheten.

Den avgrensede salgsspørringen har en `(store_id, sold_on)` indeks. Produktbeskrivelser
har en Generalized Inverted Index (GIN) for fulltekstsøk. Den enkle
kombinerte spørringen for hybridrangering bruker kanskje ikke
noen av tekst-/eller vektorindeksene optimalt; behold eksakt rangering for små labmiljøer,
og evaluer deretter kandidatinnhenting,/sammenslåing og planer som velger ut fra leietaker på reelle data.

Bruk `EXPLAIN (ANALYZE, BUFFERS)` på representative skrivebeskyttede spørringer i en test-
database. Sammenlign planer og resultater før/og etter indeksering. Ikke tving
`enable_seqscan=off`, angi privilegerte serverinnstillinger på vanlige pool-
tilkoblinger eller oppgi gjennomstrømningstall uten målinger.

## Øvelse i sikkerhetskopiering og gjenoppretting

Ved hjelp av godkjente `pg_dump`, sikkerhetskopier bare den dedikerte labdatabasen i tilpasset
format. Gjenopprett til en **annen tom database som kan kastes** med `pg_restore`
og stopp ved feil. Roller er objekter på klyngenivå; opprett medlemskapet til den begrensede
rollen på nytt med omhu, og gå gjennom tillatelser etter gjenoppretting.

Kontroller radantall, kjente inntektssummer, vektordimensjoner, RLS-avslag uten
kontekst og resultater for autoriserte butikker mot den gjenopprettede databasen. At en fil
finnes på disken betyr ikke at gjenopprettingstesten er vellykket. Beskytt sikkerhetskopifiler som
sensitive data, og følg organisasjonens retningslinjer for oppbevaring.

Kontroller forståelsen: kjøretidsinnloggingen må ikke eie tabellene eller omgå
RLS. Seed-filen inkluderer Seattle-inntekter på `"160.00"` for to regnjakker;
live-testen bekrefter dette mot den reelle databasen.

## Dette har du lært

Skjemaintegritet, minste privilegium, RLS og transaksjonsomfang forsterker hver
andre. [Forrige: oppsett](../03-Setup/README.md) |
[Neste: serverimplementering](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->