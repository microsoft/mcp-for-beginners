# Semantische zoekintegratie

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en de optionele Inspector **2.18.0**.
De [aanbieder- en repositoryadapters](../../../../11-MCPServerHandsOnLabs/solution/retail.py) en
[opnameopdracht](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) zijn de uitvoerbare broncode voor deze fase.
Reken op 45–90 minuten, exclusief installatie en cloudprovisioning. Voltooi
[toolontwikkeling](../06-Tools/README.md). Voor live-opname en zoeken zijn
de database uit lab 04 en de optionele aanbiederconfiguratie uit lab 03 nodig;
voor de adaptertests zijn beide services niet nodig.

## Leerdoelen

- Integreer Azure OpenAI-embeddings in Microsoft Foundry.
- Gebruik cosine similarity met pgvector.
- Bouw een productzoekfunctie in natuurlijke taal.
- Combineer signalen uit volledige tekst en vectoren.
- Meet en optimaliseer vectorquery's.
- Genereer aanbevelingen op basis van productovereenkomst.

## Zorg dat opname en ophalen compatibel blijven

Een embedding is een numerieke representatie, geen document-ID of
machtiging. Vergelijk vectoren alleen als ze zijn gegenereerd met compatibele
model/implementatie-instellingen en dimensies. Dit voorbeeld vraagt 1536 dimensies aan
en slaat `vector(1536)`op. Selecteer een implementatie die dit verzoek ondersteunt;
leid compatibiliteit niet af uit de zelfgekozen implementatienaam.

De aanbiederadapter van de app gebruikt het resource-eindpunt plus
`/openai/v1/embeddings`. De `model` is de daadwerkelijke implementatienaam.
De adapter verkrijgt een afzonderlijk Entra-toegangstoken voor de aanbieder en stuurt
geen MCP-token door. Zie de [officiële embeddinggids](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Er is geen terugval op willekeurige vectoren of verzonnen rangschikkingen. HTTP-fouten worden
zichtbare fouten; ongeldige, niet-eindige, nul- of vectoren met een verkeerde lengte worden afgewezen.
De geïnjecteerde aanbiedertest controleert het uitgaande verzoek en de vorm van het antwoord,
maar voor controle van een echte implementatie en identiteit is een live-aanroep met
de juiste referenties nodig.

## Productvectoren genereren

Voltooi de [database-instelling](../04-Database/README.md) en
[aanbiederconfiguratie](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Bekijk de beschrijvingen voordat je ze naar een externe aanbieder stuurt. De
opgenomen gegevens zijn synthetisch; echte catalogusgegevens/en klantgegevens kunnen aanvullende
vereisten voor gegevensresidentie en vertrouwelijkheid hebben.

Geef `INGEST_DATABASE_URL` uitsluitend aan het opnameproces van de operator, met gebruik van
de afzonderlijke beperkte login die overneemt `mcp_ingest` van lab 04. Deze kan productbeschrijvingen lezen
en embeddings upserten onder winkelgebonden beleidsregels, maar geen verkoop- of klantgegevens
wijzigen. Dit staat los van de runtime-login. Het opnameproces
ontvangt geen willekeurige tekst van een MCP-aanroeper en is niet beschikbaar als tool.

Voer vanuit `solution`het volgende uit:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Geef ook `DATABASE_URL` en `ALLOWED_STORES` op zoals beschreven in de
[oplossingsinstelling](../solution/README.md#run-against-real-dependencies), en
de aanbiederinstellingen uit lab 03. Het opnameprogramma toont geen succesmelding:
een normale afsluiting betekent dat het is voltooid; bij een fout wordt die afgedrukt. Wis de
opname-DSN daarna uit de terminal met `Remove-Item Env:INGEST_DATABASE_URL`.

Het opnameproces beperkt elke transactie tot één winkel, roept de echte aanbieder buiten
de transactie aan en bindt de geretourneerde vector vervolgens als een SQL-waarde. Het houdt
geen databasetransactie open terwijl het op een extern embeddingverzoek wacht.
Bij opnieuw uitvoeren worden bestaande `(store_id, product_id)` embeddings bijgewerkt.

Het kleine lab gebruikt één geconfigureerde implementatie en geen embeddingcache. Bij een
modelmigratie bouw je het vectorcorpus opnieuw op in een versiebeheerde tabel/index en
schakel je query's atomair om; meng geen/oude en nieuwe vectoren. Een cachesleutel voor productie
moet de tenant en/gegevensclassificatie, modelversie, dimensies en
genormaliseerde tekst bevatten, met begrensde grootte, vervaldatum en invalidatie.

## Semantisch en hybride ophalen vergelijken

Roep `search_products` aan via een compatibele host, zoals de optionele
[VS Code-instelling](../09-VS-Code/README.md), met:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Dit is het argumentenobject van de tool. De tool controleert de autorisatie **voordat**
de aanbieder wordt aangeroepen, zodat geweigerde winkels geen aanbiederverwerking of
databaselezingen veroorzaken. De meegeleverde `client.py` demonstreert `sales_summary` alleen;
deze voert deze zoekopdracht niet uit. Gebruik zonder een compatibele host de offline
aanbieder- en protocoltests; die voeren geen live zoekopdracht uit.

De semantische modus rangschikt op basis van `1 - cosine_distance`. De hybride modus combineert die score
met de rangschikking van PostgreSQL voor volledige tekst, met expliciete voorbeeldgewichten van 0,7 en 0,3.
Deze scores zijn geen gekalibreerde relevantiekansen en de gewichten zijn niet
optimaal volgens onderbouwd bewijs. Een deterministische sortering op product-ID maakt
de rangschikking stabiel bij gelijke scores.

De vaste hybride query is gericht op duidelijkheid en exacte evaluatie van een kleine dataset.
Deze claimt geen efficiënte HNSW-kandidaatselectie. Vergelijk voor grotere datasets
kandidatensets gefilterd op tenant, reciprocal-rank fusion en exacte referentiemethoden
voordat je het ophaalgedrag wijzigt. Reciprocal-rank fusion combineert rangschikkingen
op basis van de positie van elk item in de lijsten; recall meet hoeveel relevante
items een zoekopdracht vindt. Evalueer recall na RLS-filtering.

## Gerelateerde producten aanbevelen

`recommend_products(store_id, product_id, limit)` leest de vector van het startproduct
binnen dezelfde winkelcontext, zoekt vergelijkbare producten en sluit het startproduct uit.
Een product-ID van een andere winkel omzeilt RLS of de winkelcontrole van de
app niet. Ontbrekende embeddings leveren expliciete fouten op.

Zoeken retourneert bronproduct-ID's, namen, beschrijvingen en overeenkomst. Een host
kan deze gegevens als context voor retrieval-augmented generation gebruiken, met bronvermeldingen
en scheiding van instructies en/gegevens. Dit voorbeeld verzint geen implementatie voor een chatmodel en stuurt zoekresultaten
niet stilzwijgend naar een tweede aanbieder.

## Testen

Stel een kleine relevantieset samen: zoektekst, geautoriseerde winkel, verwachte producten
en bewust irrelevante items. Vergelijk de recall van semantisch en hybride zoeken bij een
vaste limiet, latency en aanbiederskosten. Neem lege resultaten en een winkel zonder
vectoren op. Doe nooit alsof deze metingen afkomstig zijn van nagebootste aanbiedersreacties.

Voer eerst de tests van de aanbiederadapter uit vanuit `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

De tests moeten zonder fouten worden afgerond; ze gebruiken een geïnjecteerde aanbieder.
Controleer na live-opname het aantal vectoren/en de dimensies per winkel en voer zoekopdrachten uit
met de runtime-rol. Leg de daadwerkelijke/implementatie/versie en datums samen met
je metingen vast.

Controleer je begrip: als embeddings van de aanbieder mislukken, retourneert zoeken een
fout in plaats van verzonnen resultaten. Voor een live vergelijking van relevantie zijn
echte vectoren nodig die met compatibele model- en dimensie-instellingen zijn gegenereerd.

## Wat je hebt geleerd

Nuttig informatie ophalen vereist compatibele vectoren, tenantisolatie en gemeten
relevantie. [Vorige: toolontwikkeling](../06-Tools/README.md) |
[Volgende: testen en fouten opsporen](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->