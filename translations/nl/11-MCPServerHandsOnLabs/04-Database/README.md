# Databaseontwerp en schema

Deze les is gericht op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en optionele Inspector **2.18.0**.
SQL in deze les is bedoeld voor databaseconfiguratie, niet voor een zelfstandige MCP-server.
Trek 45–90 minuten uit, exclusief installatie en inrichting. Voltooi
[de installatie](../03-Setup/README.md); voor de live-oefening is daarnaast een
wegwerpinstallatie van PostgreSQL, pgvector, `psql`en een inrichtingsrol nodig.

## Leerdoelen

- Ontwerp een schema voor retail met meerdere tenants.
- Gebruik PostgreSQL met pgvector.
- Configureer RLS voor gegevensisolatie.
- Genereer synthetische testgegevens.
- Optimaliseer retailquery's op basis van gemeten uitvoeringsplannen.
- Implementeer en verifieer back-up-/en herstelprocedures.

## Maak een samenhangend retailmodel

Lees [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) van begin tot eind door voordat je het toepast.
Het maakt zes tabellen met tenantsleutels aan:

| Tabel | Doel | Belangrijke relatie |
| --- | --- | --- |
| `stores` | Tenantregister | `store_id` primaire sleutel |
| `products` | Catalogus, prijs en voorraad | `(store_id, product_id)` |
| `customers` | Synthetische klantgegevens | `(store_id, customer_id)` |
| `sales` | Gedateerde klantaankopen | Samengestelde klantvreemde sleutel |
| `sale_items` | Productaantal en prijs op het moment van verkoop | Samengestelde vreemde sleutels voor verkoop en product |
| `product_embeddings` | Zoekvectoren | Samengestelde vreemde productsleutel |

De prijs op het moment van verkoop hoort bij de artikelregel, zodat latere wijzigingen van catalogusprijzen de historische omzet niet
herschrijven. Numerieke beperkingen voorkomen negatieve prijzen en
voorraden en niet-positieve verkoopaantallen. Samengestelde sleutels voorkomen verwijzingen tussen winkels,
zelfs wanneer winkels dezelfde numerieke product-/of klant-ID's gebruiken.

Het SELECT-beleid vergelijkt `store_id`
met een transactielokale instelling en retourneert geen rijen als die instelling
ontbreekt/of leeg is. De `mcp_reader` rol krijgt alleen SELECT-rechten.

## Een wegwerpdatabase voor het lab inrichten

Gebruik een geïsoleerde PostgreSQL-installatie waarop pgvector beschikbaar is, en een
met een wachtwoord beveiligde loopback-listener of een goedgekeurde private service. Schakel geen
trust-authenticatie in, stel geen gedeelde host bloot en gebruik geen productiedatabase opnieuw.

Maak als beheerder een **nieuwe, lege, speciaal hiervoor bestemde database** met de goedgekeurde
databasetools. Als PostgreSQL's `createdb` en `psql` tools
zijn geïnstalleerd, selecteer dan eerst de bedoelde host en inrichtingsgebruiker via
beveiligde libpq-configuratie. De inrichtingsidentiteit moet toestemming hebben om
de database, rollen en extensie aan te maken. Controleer op een gedeeld cluster eerst of
de rolnamen `mcp_reader` en `mcp_ingest` niet al in gebruik zijn: rollen zijn
clusterbreed.

Voer de volgende opdrachten uit vanuit `solution`. Gebruik een wachtwoordprompt of een beveiligd
referentiebestand in plaats van een wachtwoord in een opdracht op te nemen:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` geeft bij succes normaal gesproken geen uitvoer; elke `psql` opdracht eindigt op
`COMMIT`. Stop als een opdracht mislukt. De bestanden maken objecten aan; ze verwijderen geen
bestaande databases en overschrijven niet stilzwijgend een eerder lab. Voor de seed is een
superuser voor inrichting nodig, omdat RLS ook voor gewone eigenaren wordt afgedwongen.

Richt in dat speciale cluster een niet-eigenaar-login in die erft van
`mcp_reader`. Gebruik een interactieve wachtwoordprompt, geen vastgelegd SQL-wachtwoord:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Voer in psql het volgende uit: `\password zava_app`, en verleen daarna indien nodig CONNECT-rechten op de speciale labdatabase,
volgens het toegangsbeleid voor je database. Houd de inrichtingsrol
en de invoerrol gescheiden van `zava_app`. Controleer of de runtime-login geen objecten kan aanmaken in
of `public` ; trek de rechten in om schema's aan te maken `retail`in als de standaardinstellingen van je cluster die nog verlenen.
Voor de inbeddingsfase maak je een

afzonderlijke **login aan die erft van** en stel je interactief het wachtwoord in: `mcp_ingest`
.

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Het schema verleent deze groep leestoegang plus INSERT/en UPDATE, maar alleen voor inbeddingen,
met schrijfbeleid dat per winkel is afgebakend. Het verleent geen schrijfrechten voor verkopen,/klanten of
lidmaatschap aan de runtime-login. Gebruik deze login alleen voor `INGEST_DATABASE_URL`.

Het seedbestand bevat twee winkels, drie producten, synthetische klanten en
verkopen met bekende totalen. Het bevat **geen verzonnen inbeddingen**. Voer het uit als
de speciale inrichtingssuperuser; RLS-afdwinging is nadrukkelijk geen reden
om schrijfrechten aan de runtime-rol te verlenen.

## Echte isolatie verifiëren

Configureer `TEST_DATABASE_URL` met de beperkte runtime-login en voer de
[live RLS-test](../solution/README.md#verify-real-postgresql-isolation).
uit. Deze controleert ontbrekende context, beide winkels op een pool met één verbinding, gelijktijdige
verzoeken, opruiming na rollback en geweigerde schrijfbewerkingen.

Offline transactiemocks bewijzen geen RLS. Een PostgreSQL-parser bewijst niet dat
de pgvector-extensie bestaat of dat roltoekenningen en beleidsregels werken. Voer de
live test uit op je eigen database om die eigenschappen te controleren.

## Vectoropslag en indexen begrijpen

Het voorbeeld gebruikt `vector(1536)`, cosinusafstand en een HNSW-index. Dit is een
expliciete schemakeuze, geen bewering over de uitvoer van elk model. Inbeddingen voor invoer en
query's moeten dezelfde implementatie van het/model en dezelfde dimensie gebruiken.
Bekijk [semantisch zoeken](../07-Semantic-Search/README.md) voordat je vectoren genereert.
Cosinusafstand vergelijkt de richtingen van vectoren. Hierarchical Navigable Small World
(HNSW) is een index waarmee nabijgelegen vectoren efficiënt kunnen worden gevonden.

De begrensde verkoopquery heeft een `(store_id, sold_on)` index. Productbeschrijvingen
hebben een Generalized Inverted Index (GIN) voor zoeken in volledige tekst. De eenvoudige
gecombineerde hybride-rangschikkingsquery gebruikt mogelijk niet
een van beide tekst-/of vectorindexen optimaal; behoud exacte rangschikking voor kleine labs,
en evalueer vervolgens het ophalen van kandidaten,/de samenvoeging en tenant-selectieve uitvoeringsplannen op echte gegevens.

Gebruik `EXPLAIN (ANALYZE, BUFFERS)` op representatieve alleen-lezenquery's in een test-
database. Vergelijk uitvoeringsplannen en resultaten vóór/en na het indexeren. Forceer geen
`enable_seqscan=off`, stel geen bevoorrechte serverinstellingen in op gewone poolverbindingen
en doe geen uitspraken over doorvoer zonder metingen.

## Oefening voor back-up en herstel

Maak met goedgekeurde `pg_dump`hulpmiddelen alleen een back-up van je speciale labdatabase in aangepast
formaat. Herstel deze naar een **andere lege wegwerpdatabase** met `pg_restore`
en stop bij fouten. Rollen zijn objecten op clusterniveau; maak het lidmaatschap van
de beperkte rol bewust opnieuw aan en controleer de rechten na het herstel.

Controleer het aantal rijen, bekende omzettotalen, vectordimensies, RLS-weigering zonder
context en resultaten voor geautoriseerde winkels aan de hand van de herstelde database. Een bestand
dat op schijf staat, betekent niet dat een hersteltest is geslaagd. Bescherm back-upbestanden als
gevoelige gegevens en volg het bewaarbeleid van je organisatie.

Controleer je begrip: de runtime-login mag niet de eigenaar van de tabellen zijn en RLS niet omzeilen.
De seed bevat een omzet in Seattle van `"160.00"` voor twee regenjassen;
de live test controleert dit aan de hand van de echte database.

## Wat je hebt geleerd

Schematische integriteit, minimale rechten, RLS en transactiescope versterken elkaar.
onderling. [Vorige: installatie](../03-Setup/README.md) |
[Volgende: serverimplementatie](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->