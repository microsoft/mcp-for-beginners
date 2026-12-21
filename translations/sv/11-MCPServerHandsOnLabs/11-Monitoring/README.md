# Övervakning och observerbarhet

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfria Inspector **2.18.0**.
Börja med den telemetri som redan genereras av
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) och [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Avsätt 45–90 minuter, exklusive installation och provisionering. Slutför
[testningen](../08-Testing/README.md); den valfria molnövningen kräver också
en godkänd Azure Monitor-resurs och en separat konfigurerad exporterare.

## Lärandemål

- Planera integration med Application Insights.
- Utforma strukturerade loggar med hänsyn till integritet.
- Samla in meningsfulla prestandamått.
- Konfigurera användbara aviseringar.
- Skapa driftinstrumentpaneler.
- Upprätta körböcker för felsökning av incidenter.

## Observera den implementerade lokala vägen

Verktygsoperationens omslutning mäter förfluten tid med en monoton klocka och
loggar ett stabilt verktygsnamn samt varaktighet till stderr. Förväntade fel loggar en fel-
typ; databas/provider-adaptrar redigerar privata svarsdetaljer från det
verktygsriktade felet. Processen skriver aldrig diagnostik till MCP:s stdout-
kanal.

`tool_finished` betyder att operationen avslutades, **inte** att den lyckades. Korrelera
med `tool_failed` och verktygsresultatet; använd inte antalet avslutade händelser
som ett framgångsmått. En produktions-exporterare bör registrera en uttrycklig begränsad
utfallsetikett och begärandekorrelation i en händelse/span.

Rapportverktyget skriver också ett sanerat radantal (`sales_summary row_count=N`)
till stderr via samma operatörslogger. Det skickar inte protokolloggnings-
aviseringar, eftersom MCP:s loggningsfunktion är föråldrad i 2026-07-28.
En begäran som anger nyckeln `io.modelcontextprotocol/logLevel` metadata
får fortfarande ingen sådan, och inget ändrar operatörsloggningen eller upprättar
beständig loggning.

Kör wire-testet för att se beteendet. Det fångar serverns stderr
och kontrollerar att stdout endast innehåller JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Det här är driftssignaler, inte ett beständigt händelselager av revisionsklass eller
oberoende bevis på auktorisering. Ta aldrig med SQL-värden, råa prompter,
vektorer, token, DSN:er, kunddata eller känsliga verktygsresultat i telemetri.

## Lägg till Application Insights som en uttrycklig övning

En **exporterare** skickar telemetri från ett program till en observerbarhetstjänst.
Application Insights är Azure-tjänsten som används i den här valfria övningen.
Ett **histogram** grupperar mätvärden i intervall, vilket gör det lättare att visa deras fördelning.

Följ den aktuella vägledningen för
[Azure Monitor OpenTelemetry Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Välj och lås fast en kompatibel Azure Monitor-distribution i en separat granskad
beroendeändring och konfigurera den sedan en gång vid processens start. Den här lokala appen
installerar ingen molnexporterare och låtsas inte ha överfört telemetri.

1. Identifiera den godkända Application Insights-resursens lagrings-/åtkomst
   policy. Ange exporterarkonfigurationen via skyddade processinställningar.
1. Instrumentera verktygsstart/avslut, hämtning från poolen, SQL-körning och provider-
   anrop med överordnade/och underordnade spans. Logga inte databassatser eller begärande-
   kroppar som innehåller känsliga värden.
1. Mappa lokala utfalls-/varaktighetshändelser till räknare och histogram med begränsade
   verktygs-/statusetiketter. Håll lagrets/kund-/produkt-ID:n borta från måttetiketter.
1. Verifiera kontextpropagering vid samtidiga begäranden och avbrott; ingen användar-
   eller klientkontext ska vara kopplad till en återanvänd/uppgift.
1. Generera en syntetisk lyckad körning, nekad butik, timeout och providerfel.
   Bekräfta mottagning, redigering, sampling och tömnings-/beteende vid avstängning.

Den här övningen kräver att du installerar och konfigurerar en exporterare och bekräftar
att Application Insights tar emot händelserna. Följ de installerade
SDK:ns/aktuella API:er för exporteraren i stället för att kopiera spekulativ instrumentering.

## Välj mått som besvarar driftsfrågor

| Fråga | Signal | Kontrollera före avisering |
| --- | --- | --- |
| Får användarna rapporter? | Anrop per verktyg/utfall och felfrekvens | Minsta antal begäranden och saknad telemetri |
| Är databasen överbelastad? | Väntetid i poolen och kommandovaraktighet | Antal repliker, poolens maxstorlek och DB-anslutningsgräns |
| Blir sökningen långsammare? | Providerlatens/429-svar och frågevaraktighet | Kvot, vektorkorpusens storlek och indexplan |
| Testas en gräns? | Nekad butik/token/ursprungshändelser | Korrelation och falska positiva utan att avslöja hemligheter |
| Försämrades något i en version? | Latens/feljämförelse per revision | Liknande begärandemix, tidsfönster och urvalsstorlek |

En instrumentpanel bör visa begärandevolym, fel, latenspercentiler, databas-
väntetid, begränsning av provider och driftsättningsrevision. Skilj noll aktivitet
från saknad telemetri. Använd uppmätta baslinjer och servicenivåmål,
inte påhittade procentuella/latenströsklar kopierade från ett exempel.

## Skapa en handlingsinriktad körbok

För varje avisering ska du dokumentera berörd tjänst, allvarlighetsgrad, ansvarig, triagefråga,
säker åtgärd, eskaleringsväg och verifiering av återställning.

Vid förhöjda verktygsfel jämför du verktygsutfall med pool-/och providerfel.
Vid långsamma svar skiljer du mellan poolhämtning, databastid, inbäddningstid,
och värd/gatewaytid. Vid ett isoleringsproblem ska åtkomst begränsas via den
godkända processen och sanerade bevis bevaras; inaktivera aldrig RLS för att återställa
tillgänglighet.

Ett fel hos exporteraren får inte i tysthet se ut som hälsosam inaktivitet. Övervaka
export-/tömningsfel separat och definiera en begränsad buffrings-/bortkastningspolicy.
Gransknings- och övervakningsuppgifter ska ha minsta möjliga behörighet och begränsad lagringstid.

## Övning

Fånga en lokalt lyckad rapport, en nekad butik och ett beroendefel
utan att registrera privata argument. Skissa en instrumentpanel och aviseringsregel utifrån
dessa händelsefält. För molnövningen ska du observera samma syntetiska fall
i den avsedda resursen.

Kontrollera din förståelse: `tool_finished` omfattar både lyckade och misslyckade
operationer. Den kan inte i sig fungera som en räknare för lyckade operationer.

## Vad du har lärt dig

Telemetri är användbar när den bevarar begärandegränser, integritet och utfalls-
innebörd. [Föregående: driftsättning](../10-Deployment/README.md) |
[Nästa: bästa praxis](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->