# Monitoring en observeerbaarheid

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en de optionele Inspector **2.18.0**.
Begin met de telemetrie die al wordt uitgezonden door
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) en [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Trek 45–90 minuten uit, exclusief installatie en inrichting. Voltooi
[testen](../08-Testing/README.md); voor de optionele cloudoefening is ook
een goedgekeurde Azure Monitor-resource en een afzonderlijk geconfigureerde exporter nodig.

## Leerdoelen

- Plan de integratie met Application Insights.
- Ontwerp gestructureerde logs die rekening houden met privacy.
- Verzamel betekenisvolle prestatiestatistieken.
- Configureer bruikbare waarschuwingen.
- Bouw operationele dashboards.
- Stel draaiboeken voor probleemoplossing bij incidenten op.

## Observeer het geïmplementeerde lokale pad

De wrapper voor toolbewerkingen meet de verstreken tijd met een monotone klok en
registreert een stabiele toolnaam en de duur op stderr. Bij verwachte fouten wordt het fout-
type geregistreerd; database/provideradapters redigeren privégegevens uit antwoorden voordat ze worden doorgegeven aan de
toolgerichte foutmelding. Het proces schrijft nooit diagnostische gegevens naar het MCP-stdout-
kanaal.

`tool_finished` betekent dat de bewerking is beëindigd, **niet** dat deze is geslaagd. Breng
in verband met `tool_failed` het toolresultaat; gebruik het aantal voltooide gebeurtenissen niet
als succesmaatstaf. Een productie-exporter moet een expliciet, begrensd
uitkomstlabel en verzoekcorrelatie in één gebeurtenis/span registreren.

De rapportagetool schrijft ook een opgeschoond aantal rijen (`sales_summary row_count=N`)
naar stderr via dezelfde operatorlogger. De tool verstuurt geen protocol-logmeldingen,
omdat de MCP-logmogelijkheid in 2026-07-28 is verouderd verklaard.
Een verzoek dat de `io.modelcontextprotocol/logLevel` metadatasleutel
meegeeft, ontvangt nog steeds geen logmeldingen; er verandert niets aan de operatorregistratie en er wordt geen
persistente registratiestatus ingesteld.

Voer de wiretest uit om dit gedrag te observeren. Deze vangt de stderr van de server op
en controleert dat stdout alleen JSON-RPC bevat:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Dit zijn operationele signalen, geen duurzaam gebeurtenisarchief dat geschikt is voor audits of
onafhankelijk bewijs van autorisatie. Neem nooit SQL-waarden, ruwe prompts,
vectoren, tokens, DSN's, klantgegevens of gevoelige toolresultaten op in telemetrie.

## Voeg Application Insights toe als expliciete oefening

Een **exporter** verstuurt telemetrie van een toepassing naar een observatieservice.
Application Insights is de Azure-service die voor deze optionele oefening wordt gebruikt.
Een **histogram** groepeert metingen in bereiken, zodat de verdeling ervan zichtbaar wordt.

Volg voor een goedgekeurde Azure-omgeving de actuele richtlijnen voor
[Azure Monitor OpenTelemetry voor Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Kies een compatibele Azure Monitor-distributie en leg de versie vast in een afzonderlijke, beoordeelde
afhankelijkheidswijziging; configureer deze vervolgens eenmaal bij het opstarten van het proces. Deze lokale app
installeert geen cloud-exporter en doet niet alsof er telemetrie is verzonden.

1. Stel vast welke Application Insights-resource is goedgekeurd en welk bewaarbeleid en/toegangsbeleid
   van toepassing zijn. Geef de configuratie van de exporter op via beveiligde procesinstellingen.
1. Instrumenteer het begin en/einde van toolaanroepen, poolacquisitie, SQL-uitvoering en provider-
   aanroepen met bovenliggende en/onderliggende spans. Registreer geen database-instructies of verzoek-
   inhoud met gevoelige waarden.
1. Koppel lokale uitkomst- en/duurregistraties aan tellers en histogrammen met begrensde
   tool-/statuslabels. Neem geen winkel-,/klant- of/product-ID's op in metrische labels.
1. Controleer contextdoorgifte bij gelijktijdige verzoeken en annuleringen; er mag geen gebruikers-
   of tenantcontext gekoppeld blijven aan een hergebruikte verbindingstaak./taak.
1. Genereer een synthetisch geslaagd verzoek, een geweigerde winkel, een time-out en een providerfout.
   Controleer ontvangst, redactie, sampling en het gedrag bij/afsluiten en flushen.

Voor deze oefening moet je een exporter installeren en configureren en bevestigen
dat Application Insights de gebeurtenissen ontvangt. Gebruik de actuele
API's van de/geïnstalleerde SDK-exporter in plaats van speculatieve instrumentatie over te nemen.

## Kies statistieken die operationele vragen beantwoorden

| Vraag | Signaal | Controleer dit voordat je een waarschuwing instelt |
| --- | --- | --- |
| Ontvangen gebruikers rapporten? | Aanroepen per tool/uitkomst en foutenpercentage | Minimumaantal verzoeken en ontbrekende telemetrie |
| Is de database overbelast? | Poolwachttijd en opdrachtduur | Aantal replica's, maximale poolgrootte en limiet voor databaseverbindingen |
| Wordt zoeken trager? | Providerlatentie/429-fouten en queryduur | Quota, omvang van de vectordatabase en indexplan |
| Wordt een beveiligingsgrens afgetast? | Gebeurtenissen van geweigerde winkels,/tokens en/oorsprongen | Correlatie en foutpositieven, zonder geheimen bloot te leggen |
| Heeft een release een regressie veroorzaakt? | Latentie- en/foutvergelijking per revisie | Vergelijkbare verzoekmix, tijdsvenster en steekproefomvang |

Een dashboard moet het verzoekvolume, fouten, latentiepercentielen, database-
wachttijd, providerbeperking en implementatierevisie tonen. Maak onderscheid tussen nul activiteit
en ontbrekende telemetrie. Gebruik gemeten basiswaarden en serviceniveaudoelstellingen,
geen verzonnen procentuele/latentiedrempels die uit een voorbeeld zijn overgenomen.

## Stel een bruikbaar draaiboek op

Vermeld voor elke waarschuwing de getroffen service, ernst, eigenaar, query voor triage,
veilige beperking, escalatieroute en verificatie van herstel.

Vergelijk bij verhoogde toolfouten de tooluitkomsten met fouten in de pool en bij/providers.
Splits bij trage reacties de tijd voor poolacquisitie, database, insluiting en
host-/gatewaytijd van elkaar. Beperk bij zorgen over isolatie de toegang via het
goedgekeurde proces en bewaar opgeschoond bewijs; schakel RLS nooit uit om de
beschikbaarheid te herstellen.

Een exporterfout mag niet ongemerkt lijken op gezonde inactiviteit. Houd
export- en/flushfouten afzonderlijk in de gaten en definieer een begrensd beleid voor het/weggooien van gebufferde gegevens.
Audit- en monitoringreferenties moeten minimale bevoegdheden hebben en een beperkte bewaartermijn.

## Oefening

Leg een lokaal geslaagd rapport, een geweigerde winkel en een afhankelijkheidsfout vast
zonder privéargumenten te registreren. Stel op basis van die gebeurtenisvelden een dashboard en waarschuwingsregel op.
Observeer voor de cloudoefening dezelfde synthetische gevallen
in de beoogde resource.

Controleer je begrip: `tool_finished` omvat zowel geslaagde als mislukte
bewerkingen. Op zichzelf kan dit niet als succesteller dienen.

## Wat je hebt geleerd

Telemetrie is nuttig wanneer deze verzoekgrenzen, privacy en de betekenis van de
uitkomst bewaart. [Vorige: implementatie](../10-Deployment/README.md) |
[Volgende: best practices](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->