# Verktygsutveckling

Den här lektionen är inriktad på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfria Inspector **2.18.0**.
Alla verktyg finns i [den kanoniska servern](../../../../11-MCPServerHandsOnLabs/solution/server.py); bygg inte ihop
en andra applikation av ofullständiga kodsnuttar.
Avsätt 45–90 minuter, exklusive installation. Slutför
[serverimplementeringen](../05-MCP-Server/README.md) och installera
[testkraven](../solution/README.md#run-without-external-services).

## Lärandemål

- Utforma verktyg med validerade parametrar.
- Implementera databastillgång som är skyddad mot SQL-injektion.
- Exponera användbar schemaintrospektion.
- Skapa anpassad försäljningsanalys.
- Visa fel tydligt och hantera avbrott utan att hitta på data.
- Begränsa verktygsarbete och mät prestanda.

## Välj ett avgränsat kontrakt

| Verktyg | Obligatoriska affärsargument | Resultat |
| --- | --- | --- |
| `health` | `store_id` | Databasens tillgänglighet |
| `schema` | `store_id` | Synlig butikstabell/kolumnmetadata |
| `sales_summary` | `start`, `end`; `store_id` tillhandahålls eller väljs via MRTR | Aggregeringar av intäkter för de 50 främsta produkterna |
| `search_products` | `store_id`, `query`; valfria, begränsade `limit`, `mode` | Semantiska eller hybrida produktsökningar |
| `recommend_products` | `store_id`, positiva `product_id`; valfria, begränsade `limit` | Liknande auktoriserade produkter, med startprodukten undantagen |

Datum anger ett halvöppet intervall `[start, end)` på högst 366 dagar. Söktext
är 1–1 000 tecken; resultatgränser är 1–50. Butiksidentifierare har ett
begränsat format, men **huvudmannens tillåtelselista**, — inte formatet — ger åtkomst.

Skrivskyddade verktygsannoteringar hjälper värdar att fatta beslut. De upprätthåller inte
behörigheter. Auktorisering, skrivskyddade transaktioner, SELECT-begränsade behörigheter, RLS
och parametrisering gör det.

## Ersätt godtycklig SQL med namngivna frågor

Appen stöder schemaupptäckt och intäktsanalys genom uttryckliga
åtgärder. Modellen kan inte skicka SQL, välja en anslutningsroll
ange RLS-kontext direkt eller tillhandahålla godtyckliga identifierare.

Granska `SALES_SQL` och `SEARCH_SQL` i [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Butiks-ID:n, datum, vektorer, text och gränser skickas som bundna värden. En blocklista med nyckelord
eller en strängkontroll som bara tillåter ”SELECT” är varken en SQL-parser eller en säkerhetsgräns.

Om du vill lägga till en ny rapport anger du dess affärsparametrar, skriver en fast fråga,
avgränsar dess klientkopplingar och testar auktorisering och SQL-bindning innan verktyget registreras
. Om identifierare måste variera mappar du en liten, uttrycklig enum till fasta SQL-fragment
; platshållare binder värden, inte SQL-syntax.

## Följ MRTR-flödet

Anropa `sales_summary` med datum men utan en butik:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Det här är ett parameterobjekt för ett verktygsanrop, inte ett komplett rått JSON-RPC-kuvert.
SDK:t lägger till metadata för den aktuella begäran.

Servern returnerar `input_required` med en `inputRequests.store` post vars
metod är `elicitation/create` och vars `params.requestedSchema` är ett objekt
schema. En kompatibel klient samlar in valet och försöker sedan anropa samma verktyg igen
och argument med `inputResponses`. Återge ogenomskinliga `requestState` oförändrade om
SDK:t returnerade ett.

Hanteraren använder `ctx.input_responses` och `types.ElicitResult` i Python,
inte gissningar om attribut i trådens camelCase-format. Den kontrollerar om användaren accepterar/avböjer/eller avbryter,
validerar det valda värdet och auktoriserar på nytt före frågan. Ingen databasanrop
sker under frågeomgången eller vid avbrytande.

Det aktuella flödet behöver ingen fortsättningsreferens i applikationen: datumen förblir
uttryckliga och butikssvaret är ingen behörighet. Lita inte på återspelade eller
oombedda indatasvar som auktorisering. Om en senare övning lägger till
godkännandekänsligt arbete ska du knyta godkännande/tillstånd till den autentiserade anroparen och den
exakta åtgärden; det här butiksvalsexemplet är inte ett godkännande av sidoeffekter.

## Returnera fakta och användbara fel

Rapporten använder en `CallToolResult` med människoläsbart innehåll och
`structured_content`. Andra verktyg returnerar ordlistor som SDK:t omsluter i
aktuella resultat. En nekad butik, ett ogiltigt intervall, en saknad inbäddning eller ett beroendefel
är ett fel, aldrig en lyckad tom reservlösning.

Sökningen returnerar inte tyst sökresultat med nyckelord om inbäddningstjänsten slutar fungera.
Gör felet synligt så att värden kan förklara det, försöka igen enligt en uttrycklig
begränsad princip eller välja ett annat verktyg. Läcka inte leverantörssvar eller
information om databasanslutningen till modellen.

## Öva

Kör MRTR- och valideringstesterna från `solution`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Jämför anrop med saknad butik, avbruten butik och obehörig butik i
[testkällkoden](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Bekräfta
att ett val av Redmond för en huvudman som bara har behörighet för Seattle varken anropar
datalagret eller leverantören.

Utforma en begränsad lagerrapport med den befintliga lagerkolumnen för produkter.
Ange auktoriserings- och utdataavtalet innan du lägger till den. Mät
frågan mot verkliga data i stället för att betrakta små tider från offline-tester som
resultat från belastningstester.

Kontrollera din förståelse: att begära en butik via MRTR tillhandahåller indata,
inte behörighet. Servern måste auktorisera den valda butiken innan den får åtkomst till
datalagret eller leverantören.

## Det här har du lärt dig

Bra verktyg exponerar affärsåtgärder, inte råa behörigheter.
[Föregående: serverimplementering](../05-MCP-Server/README.md) |
[Nästa: semantisk sökning](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->