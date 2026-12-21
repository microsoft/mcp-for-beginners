# Toolontwikkeling

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en optioneel Inspector **2.18.0**.
Alle tools bevinden zich in [de canonieke server](../../../../11-MCPServerHandsOnLabs/solution/server.py); stel niet
een tweede applicatie samen uit losse fragmenten.
Trek 45–90 minuten uit, exclusief de installatie. Voltooi
[serverimplementatie](../05-MCP-Server/README.md) en installeer de
[testvereisten](../solution/README.md#run-without-external-services).

## Leerdoelen

- Ontwerp tools met gevalideerde parameters.
- Implementeer database-toegang die bestand is tegen SQL-injectie.
- Bied nuttige introspectie van het schema.
- Bouw aangepaste verkoopanalyses.
- Maak fouten expliciet zichtbaar en val terug zonder gegevens te verzinnen.
- Begrens de werkzaamheden van tools en meet de prestaties.

## Kies een beperkte interface

| Tool | Vereiste bedrijfsargumenten | Resultaat |
| --- | --- | --- |
| `health` | `store_id` | Databasegereedheid |
| `schema` | `store_id` | Zichtbare retailtabel/kolommetadata |
| `sales_summary` | `start`, `end`; `store_id` aangeleverd of geselecteerd via MRTR | Omzetaggregaten voor de 50 bestverkochte producten |
| `search_products` | `store_id`, `query`; optioneel begrensde `limit`, `mode` | Semantische of hybride productmatches |
| `recommend_products` | `store_id`, positief `product_id`; optioneel begrensde `limit` | Vergelijkbare geautoriseerde producten, exclusief het startproduct |

Datums beschrijven een halfopen interval `[start, end)` van maximaal 366 dagen. Zoek
tekst is 1-1000 tekens; resultaatlimieten zijn 1-50. Vestigings-ID's hebben een
begrensd formaat, maar **de toegestane lijst van de principal**, en niet dat formaat verleent toegang.

Alleen-lezenannotaties voor tools helpen hosts bij het nemen van beslissingen. Ze dwingen
geen machtigingen af. Autorisatie, alleen-lezentransacties, SELECT-only-toekenningen, RLS,
en parameterbinding doen dat wel.

## Vervang willekeurige SQL door benoemde queries

De app ondersteunt schemadetectie en omzeta analyse via expliciete
bewerkingen. Het model kan geen SQL indienen, geen verbindingsrol kiezen,
de RLS-context rechtstreeks instellen of willekeurige ID's aanleveren.

Bekijk `SALES_SQL` en `SEARCH_SQL` in [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Vestigings-ID's, datums, vectoren, tekst en limieten worden als gebonden waarden doorgegeven. Een blokkeerlijst met trefwoorden
of een tekenreekscontrole op "alleen SELECT" is geen SQL-parser en vormt geen beveiligingsgrens.

Geef de bedrijfsparameters op om een nieuw rapport toe te voegen, schrijf een vaste query,
baken de tenantkoppelingen af en test de autorisatie en SQL-parameterbinding voordat je
de tool registreert. Als ID's moeten variëren, koppel dan een kleine expliciete enum aan vaste SQL-
fragmenten; placeholders binden waarden, geen SQL-syntaxis.

## Volg de MRTR-stroom

Roep `sales_summary` aan met datums maar zonder vestiging:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Dit is een parameterobject voor een toolaanroep, geen volledige onbewerkte JSON-RPC-envelop.
De SDK voegt de huidige aanvraagmetadata toe.

De server retourneert `input_required` met een `inputRequests.store` vermelding waarvan
de methode `elicitation/create` is en waarvan `params.requestedSchema` een object
schema is. Een compatibele client verzamelt de keuze en probeert vervolgens dezelfde tool opnieuw aan
met dezelfde argumenten en `inputResponses`. Geef de ondoorzichtige `requestState` ongewijzigd door als
de SDK er een heeft geretourneerd.

De handler gebruikt `ctx.input_responses` en `types.ElicitResult` in Python,
niet op aannames over wire-stijl camelCase-attributen. De handler controleert accepteren,/afwijzen of/annuleren,
valideert de geselecteerde waarde en autoriseert opnieuw voordat er query's worden uitgevoerd. Er vindt geen database-
bewerking plaats tijdens de vraagronde of bij annulering.

Voor de huidige stroom is geen afhandelings-ID van de applicatie nodig: datums blijven
expliciet en het antwoord over de vestiging is geen bevoegdheid. Vertrouw replayde of
ongevraagde invoerreacties niet als autorisatie. Als een latere oefening
werk toevoegt waarvoor goedkeuring nodig is, koppel dan de goedkeurings-/status aan de geauthenticeerde aanroeper en de
exacte actie; dit voorbeeld van vestigingsselectie is geen goedkeuring voor neveneffecten.

## Geef feiten en bruikbare foutmeldingen terug

Het rapport gebruikt een `CallToolResult` met menselijk leesbare inhoud en
`structured_content`. Andere tools retourneren woordenboeken die de SDK inpakt in
actuele resultaten. Een geweigerde vestiging, ongeldig bereik, ontbrekende embedding of afhankelijkheidsfout
is een fout, nooit een geslaagde lege terugval.

Zoeken retourneert niet stilzwijgend resultaten op basis van trefwoorden als de embeddingservice uitvalt.
Maak de fout zichtbaar, zodat de host die kan toelichten, het opnieuw kan proberen volgens een expliciet
begrensd beleid of een andere tool kan kiezen. Geef geen antwoorden van providers of
details over databaseverbindingen prijs aan het model.

## Oefening

Voer vanuit `solution`de MRTR- en validatietests uit:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Vergelijk aanroepen met een ontbrekende, geannuleerde en niet-geautoriseerde vestiging in
[de testbroncode](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Controleer
dat een selectie van Redmond door een principal die alleen toegang heeft tot Seattle noch de
repository noch de provider benadert.

Ontwerp een begrensd inventarisrapport met de bestaande voorraadkolom van het product.
Leg de autorisatie- en uitvoerinterface vast voordat je het toevoegt. Meet de
query met echte gegevens in plaats van kleine offline-testtijden te beschouwen als
resultaten van een belastingtest.

Controleer je begrip: een vestiging opvragen via MRTR levert invoer aan,
geen toestemming. De server moet de geselecteerde vestiging autoriseren voordat de
repository of provider wordt benaderd.

## Wat je hebt geleerd

Goede tools bieden bedrijfsbewerkingen aan, geen ruwe bevoegdheden.
[Vorige: serverimplementatie](../05-MCP-Server/README.md) |
[Volgende: semantisch zoeken](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->