# Miljökonfiguration

Den här lektionen riktar sig mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfria Inspector **2.18.0**.
Den [lösningens konfiguration](../solution/README.md) är den auktoritativa körhandboken.
Avsätt 45–90 minuter för labben, exklusive nedladdningar och molnprovisionering.
Läs [säkerheten](../02-Security/README.md) först och ha Python, Git och en
editor tillgänglig. En databas och Azure är valfria för offlineövningen.

## Lärandemål

- Installera och konfigurera utvecklingsverktyg.
- Provisionera de Azure-resurser som behövs för valfria providerövningar.
- Konfigurera PostgreSQL och valfria containrar.
- Validera anslutningen innan du använder MCP.
- Felsök konfigurations- och beroendefel.
- Förstå filstrukturen och utvecklingsarbetsflödet.

## Kom igång offline

Installera den CPython-version som stöds från
[Python-nedladdningar](https://www.python.org/downloads/release/python-31317/).
Använd Git och en editor. Kör följande från lagringsplatsens rotkatalog i PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Bekräfta att tolken rapporterar `3.13.17`. Offline-testsviten använder
externa beroenden tillsammans med det faktiska MCP SDK. Den kräver inte autentiseringsuppgifter för/databas- eller moln
tjänster. Ett uttryckligen överhoppat live-RLS-test är förväntat utan
`TEST_DATABASE_URL`; det innebär inte att RLS har godkänts.

På macOS/och Linux använder du samma kommandon med `.venv/bin/python` i stället för
Windows-sökvägen till den körbara filen och syntaxen för katalogens/miljövariabler i ditt skal.
Inaktivera inte certifikatverifiering för att åtgärda ett problem med en paketnedladdning.

## Konfigurera en riktig databas

Använd en **separat, tillfällig** PostgreSQL-databas med pgvector installerat.
Tillgängligheten för PostgreSQL- och pgvector-versioner varierar beroende på leverantör och
installation. Använd
[databaslabben](../04-Database/README.md) för att skapa schemat, fylla det med data och
skapa en begränsad inloggning. Transport Layer Security (TLS) skyddar nätverkstrafiken
mellan appen och en databastjänst.

Kopiera `.env.example` till `.env` som referens för din egen konfiguration. Python
läser inte in den här filen automatiskt. Ange värden via skalet eller din
värdmiljös/mekanism för hemligheter. `.env` ignoreras av Git och utesluts från
containerns byggkontext. En miljövariabel är ett namngivet värde som tillhandahålls
till en process; ett datakällnamn (DSN) är en anslutningssträng som identifierar
databasen och inloggningen.

Ange `DATABASE_URL` den begränsade runtime-inloggningens DSN som värde och ange
`ALLOWED_STORES=seattle` i en betrodd processkonfiguration. Lägg inte lösenord
i kommandohistoriken eller i en versionshanterad fil. I VS Code använder du den promptbaserade
konfigurationen i [lab 09](../09-VS-Code/README.md).

## Lägg bara till Microsoft Foundry när det behövs

Verktygen för försäljning//schema//hälsokontroll behöver ingen embedding-distribution. Sökning och inläsning gör det. Följ organisationens godkända provisioneringsprocess:
Sökning och inläsning gör det. Följ organisationens godkända provisioneringsprocess:

1. Välj avsedd Azure-prenumeration, region, resursgrupp och budget.
1. Provisionera en Azure OpenAI-resurs i Microsoft Foundry och distribuera en
   embeddingmodell som stöder de 1536 dimensioner som exemplet begär.
1. Ge runtime-/identiteten för inläsning minsta möjliga behörighet, till exempel
   `Cognitive Services OpenAI User`, begränsad till den resursen.
1. Ange `AZURE_OPENAI_ENDPOINT` resursens slutpunkt som värde och ange
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` som värde **namnet på din distribution**.
1. Logga in lokalt med din godkända Azure CLI-identitet, eller använd hanterad
   identitet i en godkänd Azure-miljö.

Resursens slutpunkt är inte en Foundry-projekt-URL. Gissa inte en modelldistributions
namn, tillgänglighet, tokenbegränsningar eller kostnad utifrån ett exempel.
Följ [den aktuella guiden för embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Molnprovisionering och avgiftsbelagda anrop är valfria övningar och ingår inte i
standardtestkommandot.

## Valfritt containerarbetsflöde

Använd [den medföljande Dockerfile-filen](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) som en lokal stdio-
paketeringsövning. Läs [distributionsbegränsningarna](../10-Deployment/README.md)
innan du kör den. Det är inte nödvändigt att installera Docker, aktivera virtualisering eller distribuera
molninfrastruktur för offlineflödet.

## Felsök ett lager i taget

| Symptom | Kontrollera |
| --- | --- |
| SDK-importfel | Bekräfta att rätt tolk har valts och kontrollera `mcp==2.3.0` i den miljön. |
| Miljövariabel saknas | Ange betrodda värden för `DATABASE_URL` och `ALLOWED_STORES`; lägg inte till tillåtande standardvärden. |
| Databasåtkomst fungerar inte | Kontrollera lösenord, TLS, nätverksrutt, rollmedlemskap, schema och pgvector-installation var för sig. |
| Tom rapport | Kontrollera syntetiska startdata, datum och auktoriserad butik. Inaktivera inte RLS. |
| Provider 401/403 | Kontrollera providerns separata tokenmålgrupp och identitetens resursomfattade roll. |
| Provider 404 | Kontrollera resursens slutpunkt och det faktiska distributionsnamnet. |
| Fel i vektordimension | Se till att schema, inläsningsvektorer, frågevektorer och distributionskonfiguration stämmer överens. Läs in data på nytt efter ett modellbyte. |
| Värden använder ett gammalt protokoll | Uppdatera värden eller använd den officiella klienten; ändra inte tillbaka det här exemplet till en handskakning. |

## Övning

Kör offlineflödet i en ny virtuell miljö. Anteckna tolken,
SDK-versionen, kommandots resultat och uttryckliga överhoppningar. Bestäm sedan om du vill
provisionera externa tjänster; håll de resultaten åtskilda från offlinebeläggen.

Kontrollera resultatet: pytest ska slutföras utan fel. Utan
`TEST_DATABASE_URL`hoppas live-databastestet över; det överhoppandet bevisar inte
att PostgreSQL-isolering fungerar.

## Vad du har lärt dig

En användbar konfiguration börjar med en reproducerbar lokal kontroll, inte med en molndistribution.
[Föregående: säkerhet](../02-Security/README.md) |
[Nästa: databasdesign](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->