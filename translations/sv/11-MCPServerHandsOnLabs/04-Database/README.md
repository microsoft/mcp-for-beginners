# Databasdesign och schema

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfri Inspector **2.18.0**.
SQL i den här lektionen används för att konfigurera databasen, inte för att skapa en fristående MCP-server.
Räkna med 45–90 minuter, exklusive installation och provisionering. Slutför
[konfigureringen](../03-Setup/README.md); den praktiska övningen kräver dessutom en
PostgreSQL-installation för engångsbruk, pgvector, `psql`och en provisioneringsroll.

## Lärandemål

- Utforma ett schema för detaljhandel med flera klienter.
- Använd PostgreSQL med pgvector.
- Konfigurera RLS för dataisolering.
- Generera syntetiska testdata.
- Optimera detaljhandelsfrågor utifrån uppmätta planer.
- Implementera och verifiera säkerhetskopierings-/och återställningsprocedurer.

## Skapa en sammanhängande detaljhandelsmodell

Läs [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) uppifrån och ned innan du tillämpar det.
Det skapar sex tabeller med klientnycklar:

| Tabell | Syfte | Viktig relation |
| --- | --- | --- |
| `stores` | Klientregister | `store_id` primärnyckel |
| `products` | Katalog, pris och lager | `(store_id, product_id)` |
| `customers` | Syntetiska kundposter | `(store_id, customer_id)` |
| `sales` | Kundköp med datum | Sammansatt främmande kundnyckel |
| `sale_items` | Produktkvantitet och pris vid försäljningstillfället | Sammansatta främmande nycklar för försäljning och produkt |
| `product_embeddings` | Sökvektorer | Sammansatt främmande produktnyckel |

Priset vid försäljningstillfället hör till orderraden, så senare prisändringar i katalogen skriver inte om
historiska intäkter. Numeriska begränsningar förhindrar negativa priser och
lagersaldon samt försäljningskvantiteter som inte är positiva. Sammansatta nycklar förhindrar referenser mellan butiker
även när butiker återanvänder samma numeriska produkt-/och kund-ID:n.

RLS aktiveras och tvingas på för alla sex tabeller. SELECT-policyn jämför `store_id`
med en transaktionslokal inställning och returnerar inga rader om inställningen
saknas/eller är tom. Rollen `mcp_reader` får endast SELECT-behörighet.

## Provisionera en separat labbdatabas

Använd en isolerad PostgreSQL-installation med pgvector tillgängligt och en
lösenordsskyddad loopback-lyssnare eller godkänd privat tjänst. Aktivera inte
trust-autentisering, exponera inte en delad värd och återanvänd inte en produktionsdatabas.

Som operatör skapar du en **ny, tom, särskild databas** med godkända
databasverktyg. Till exempel, när PostgreSQLs `createdb` och `psql` verktyg
är installerade väljer du först avsedd värd och provisioneringsanvändare via
skyddad libpq-konfiguration. Provisioneringsidentiteten behöver behörighet att
skapa databasen, rollerna och tillägget. I ett delat kluster kontrollerar du först att
rollnamnen `mcp_reader` och `mcp_ingest` inte redan används: roller är
klusteromfattande.

Följande kommandon körs från `solution`. Använd en lösenordsprompt eller en skyddad
autentiseringsfil i stället för att bädda in ett lösenord i ett kommando:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` skriver normalt ingenting vid framgång; varje `psql` kommando avslutas med
`COMMIT`. Avbryt om något kommando misslyckas. Filerna skapar objekt; de tar inte bort
befintliga databaser och skriver inte tyst över en tidigare labbmiljö. Seed-filen kräver en
provisioneringssuperanvändare eftersom tvingad RLS gäller för vanliga ägare.

Provisionera en inloggningsroll utan ägarbehörighet i det dedikerade klustret, som ärver
`mcp_reader`. Använd en interaktiv lösenordsprompt, inte ett incheckat SQL-lösenord:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Kör `\password zava_app`i psql och bevilja sedan CONNECT till den dedikerade labb-
databasen enligt behov och din policy för databasåtkomst. Håll provisioneringsrollen
och inläsningsrollen åtskilda från `zava_app`. Kontrollera att körningsinloggningen inte kan
skapa objekt i `public` eller `retail`; återkalla behörigheten att skapa objekt i schemat public
om klustrets standardinställningar fortfarande beviljar den.

För inbäddningssteget skapar du en **annan** inloggningsroll som ärver `mcp_ingest`
och anger dess lösenord interaktivt:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Schemat beviljar den här gruppen läsåtkomst samt INSERT-/och UPDATE-behörighet endast för inbäddningar,
med skrivpolicyer begränsade till respektive butik. Den ger inte skrivbehörighet till försäljningar,/kunder eller
medlemskap till körningsinloggningen. Använd endast den här inloggningen för `INGEST_DATABASE_URL`.

Seed-filen innehåller två butiker, tre produkter, syntetiska kunder och
försäljningar med kända totalsummor. Den innehåller **inga påhittade inbäddningar**. Kör den som
den dedikerade provisioneringssuperanvändaren; tvingad RLS är avsiktligt ingen ursäkt
för att ge körningsrollen skrivbehörighet.

## Verifiera faktisk isolering

Konfigurera `TEST_DATABASE_URL` med den begränsade körningsinloggningen och kör
[det praktiska RLS-testet](../solution/README.md#verify-real-postgresql-isolation).
Det kontrollerar saknad kontext, båda butikerna i en pool med en anslutning, samtidiga
begäranden, rensning vid rollback och nekade skrivningar.

Offline-mockar av transaktioner bevisar inte RLS. En PostgreSQL-parser bevisar inte
att pgvector-tillägget finns eller att rollbehörigheter och policyer fungerar. Kör det
praktiska testet mot din egen databas för att kontrollera dessa egenskaper.

## Förstå vektorlagring och index

Exemplet använder `vector(1536)`, cosinusavstånd och ett HNSW-index. Detta är ett
uttryckligt schemaval, inte ett påstående om alla modellers utdata. Inmatnings- och
frågeinbäddningar måste använda samma/modellkonfiguration och dimension.
Granska [semantisk sökning](../07-Semantic-Search/README.md) innan du genererar vektorer.
Cosinusavstånd jämför vektorernas riktningar. Hierarchical Navigable Small World
(HNSW) är ett index för att effektivt hitta närliggande vektorer.

Den begränsade försäljningsfrågan har ett `(store_id, sold_on)` index. Produktbeskrivningar
har ett Generalized Inverted Index (GIN) för fulltextsökning. Den enkla
kombinerade hybridrankningsfrågan kanske inte
använder något av text- eller/vektorindexen optimalt; behåll exakt rangordning för små labbmiljöer,
och utvärdera sedan hämtning av kandidater,/sammanslagning och planer med urval per klient utifrån verkliga data.

Använd `EXPLAIN (ANALYZE, BUFFERS)` på representativa skrivskyddade frågor i en test-
databas. Jämför planer och resultat före/och efter indexering. Framtvinga inte
`enable_seqscan=off`, ange inte privilegierade serverinställningar på vanliga anslutningar i poolen
och påstå inte genomströmningstal utan mätningar.

## Övning i säkerhetskopiering och återställning

Med godkända `pg_dump`verktyg säkerhetskopierar du endast den dedikerade labbdatabasen i anpassat
format. Återställ till en **annan tom databas för engångsbruk** med `pg_restore`
och avbryt vid fel. Roller är objekt på klusternivå; återskapa medlemskapet för den begränsade rollen
medvetet och granska behörigheterna efter återställningen.

Kontrollera radantal, kända intäktssummor, vektordimensioner, nekad RLS utan
kontext och resultat för behöriga butiker mot den återställda databasen. Att en fil
finns på disken betyder inte att återställningstestet lyckades. Skydda säkerhetskopior som
känsliga data och följ organisationens lagringspolicy.

Kontrollera dina kunskaper: körningsinloggningen får inte äga tabellerna eller kringgå
RLS. Seed-filen innehåller intäkter på `"160.00"` för två regnjackor;
det praktiska testet verifierar detta mot den faktiska databasen.

## Vad du har lärt dig

Schemaintegritet, minsta privilegium, RLS och transaktionsomfång förstärker varandra.
varandra. [Föregående: konfigurering](../03-Setup/README.md) |
[Nästa: serverimplementation](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->