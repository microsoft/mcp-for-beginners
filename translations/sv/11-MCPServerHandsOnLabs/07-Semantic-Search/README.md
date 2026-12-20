# Integration av semantisk sökning

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfria Inspector **2.18.0**.
De [leverantörs- och databasadaptrarna](../../../../11-MCPServerHandsOnLabs/solution/retail.py) och
[inläsningskommandot](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) är den körbara källkoden för det här steget.
Avsätt 45–90 minuter, exklusive installation och molnkonfiguration. Slutför
[utveckling av verktyg](../06-Tools/README.md). Aktiv inläsning och sökning kräver
databasen från labb 04 och den valfria leverantörskonfigurationen från labb 03;
adaptertesterna kräver ingen av tjänsterna.

## Lärandemål

- Integrera Azure OpenAI-inbäddningar i Microsoft Foundry.
- Använd cosinuslikhet med pgvector.
- Bygg produktsökning med naturligt språk.
- Kombinera fulltexts- och vektorsignaler.
- Mät och optimera vektorfrågor.
- Skapa rekommendationer utifrån produkters likhet.

## Håll inläsning och hämtning kompatibla

En inbäddning är en numerisk representation, inte en dokumentidentifierare eller en
behörighet. Jämför bara vektorer om de har skapats med kompatibla
modell-/och distributionsinställningar och dimensioner. Det här exemplet begär 1536 dimensioner
och lagrar `vector(1536)`. Välj en distribution som stöder den begäran;
dra inga slutsatser om kompatibilitet utifrån dess användarvalda distributionsnamn.

Appens leverantörsadapter använder resursens slutpunkt samt
`/openai/v1/embeddings`. Begärans `model` är det faktiska distributionsnamnet.
Den hämtar en separat Entra-åtkomsttoken för leverantören och vidarebefordrar inte
en MCP-token. Se [den officiella guiden för inbäddningar](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Det finns ingen reservlösning med slumpmässiga vektorer eller påhittade rangordningar. HTTP-fel visas som
synliga fel; felaktiga vektorer, vektorer med icke-ändliga värden, nollvektorer och vektorer med fel längd avvisas.
Det injicerade leverantörstestet verifierar den utgående begäran och svarens struktur,
men kontroll av en verklig distribution och identitet kräver ett aktivt anrop med
lämpliga autentiseringsuppgifter.

## Generera produktvektorer

Slutför [databaskonfigurationen](../04-Database/README.md) och
[leverantörskonfigurationen](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Granska beskrivningarna innan du skickar dem till någon extern leverantör. De
poster som ingår är syntetiska; verkliga katalog-/och kunddata kan omfattas av ytterligare
krav på datalagring och sekretess.

Ange `INGEST_DATABASE_URL` endast till operatörens inläsningsprocess, med
den separata, begränsade inloggningen som ärver behörigheter `mcp_ingest` från labb 04. Den kan läsa
produktbeskrivningar och lägga till eller uppdatera inbäddningar enligt butiksspecifika policyer, men inte
ändra försäljnings- eller kunddata. Detta är separat från inloggningen vid körning. Inläsningen
tar inte emot godtycklig text från en MCP-anropare och exponeras inte som ett verktyg.

Kör `solution`så här:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Ange även `DATABASE_URL` och `ALLOWED_STORES` enligt beskrivningen i
[lösningskonfigurationen](../solution/README.md#run-against-real-dependencies), samt
leverantörsinställningarna från labb 03. Inläsningsprogrammet visar inget meddelande om att det lyckats:
en normal avslutning betyder att det är klart; ett fel skrivs ut om det misslyckas. Rensa
inläsningens DSN från terminalen efteråt med `Remove-Item Env:INGEST_DATABASE_URL`.

Inläsningen begränsar varje transaktion till en butik, anropar den verkliga leverantören utanför
transaktionen och binder sedan den returnerade vektorn som ett SQL-värde. Den
håller inte en databastransaktion öppen medan den väntar på en extern begäran om inbäddning.
Om du kör igen uppdateras befintliga `(store_id, product_id)` inbäddningar.

Det lilla labbet använder en konfigurerad distribution och ingen cache för inbäddningar. Vid en
modellmigrering ska du återskapa vektorkorpusen i en versionshanterad tabell/och ett index, och
växla frågor atomärt; blanda inte gamla/och nya vektorer. En produktionscaches nyckel
måste omfatta klientorganisation,/dataklassificering, modellversion, dimensioner och
normaliserad text, med begränsad storlek, giltighetstid och ogiltigförklaring.

## Jämför semantisk sökning med hybridsökning

Anropa `search_products` via en kompatibel värd, till exempel den valfria
[konfigurationen för VS Code](../09-VS-Code/README.md), med:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Det här är verktygets argumentobjekt. Verktyget kontrollerar behörighet **innan**
det anropar leverantören, så nekade butiker förbrukar varken leverantörsresurser eller
databasläsningar. Det medföljande `client.py` visar endast `sales_summary` detta;
det utför inte den här sökningen. Om du saknar en kompatibel värd använder du i stället de offlinebaserade
leverantörs- och protokolltesterna; de testar inte aktiv sökning.

Semantiskt läge rangordnar efter `1 - cosine_distance`. Hybridsökningsläget kombinerar poängen
med PostgreSQL:s fulltextrangordning med uttryckliga exempelvikter på 0,7 och 0,3.
Poängen är inte kalibrerade sannolikheter för relevans, och vikterna är inte
en evidensbaserad optimal lösning. En deterministisk utslagsregel baserad på produkt-ID stabiliserar
rangordningen vid lika poäng.

Den fasta hybridfrågan prioriterar tydlighet och exakt utvärdering på en liten datamängd.
Den gör inte anspråk på effektiv hämtning av HNSW-kandidater. För större datamängder bör du jämföra
kandidatgrupper filtrerade per klientorganisation, reciprok rangfusionsmetod och exakta baslinjer
innan du ändrar sökbeteendet. Reciprok rangfusion kombinerar rangordningar
utifrån varje objekts position i listorna; återkallning mäter hur många relevanta
objekt en sökning hittar. Utvärdera återkallningen efter RLS-filtrering.

## Rekommendera relaterade produkter

`recommend_products(store_id, product_id, limit)` läser vektorn för startprodukten
i samma butikskontext, söker efter liknande produkter och utesluter startprodukten.
Ett produkt-ID från en annan butik kringgår inte RLS eller appens butikskontroll.
Saknade inbäddningar ger uttryckliga fel.

Sökningen returnerar källprodukt-ID:n, namn, beskrivningar och likhetsvärden. En värd
kan använda dessa uppgifter som kontext för hämtad information i en genereringsprocess, med källhänvisningar
och åtskillnad mellan instruktioner och/data. Det här exemplet hittar inte på någon distribution för en chattmodell eller skickar sökresultat tyst till en andra leverantör.
En andra leverantör.

## Öva

Förbered en liten relevansmängd: söktext, behörig butik, förväntade produkter
och avsiktligt irrelevanta objekt. Jämför återkallningen för semantisk sökning och hybridsökning vid en
fast gräns, samt svarstid och leverantörskostnad. Ta med tomma resultat och en butik utan
vektorer. Påstå aldrig att dessa mätvärden kommer från simulerade leverantörssvar.

Kör testerna för leverantörsadaptern från `solution` först:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testerna bör slutföras utan fel; de använder en injicerad leverantör.
Efter aktiv inläsning kontrollerar du antalet vektorer/och dimensioner per butik och kör en sökning
med körningsrollen. Spara den faktiska modellens/distribution,/version och datum tillsammans med
dina mätvärden.

Kontrollera din förståelse: om leverantörens inbäddningar misslyckas returnerar sökningen ett
fel i stället för fabricerade resultat. En aktiv jämförelse av relevans kräver
verkliga vektorer som genererats med kompatibla modell- och dimensionsinställningar.

## Det här har du lärt dig

Användbar informationshämtning kräver kompatibla vektorer, isolering mellan klientorganisationer och uppmätt
relevans. [Föregående: utveckling av verktyg](../06-Tools/README.md) |
[Nästa: testning och felsökning](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->