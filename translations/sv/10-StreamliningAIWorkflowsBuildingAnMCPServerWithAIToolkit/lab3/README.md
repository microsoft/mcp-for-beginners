# Laboration 3: Bygg och felsök en väderserver

Publicera ett typat väderverktyg, en resurs och en prompt med MCP SDK **2.3.0**,
och granska deras beteende över stdio och Streamable HTTP.
Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivå:** Medel. **Tid:** 45–90 minuter, exklusive installation, nedladdningar,
och molnprovisionering.

## Lärandemål

- Ange indatabegränsningar och strukturerade verktygsutdata.
- Skilj mellan fel vid verktygskörning och JSON-RPC-protokollfel.
- Exponera en resurs och en prompt tillsammans med ett verktyg.
- Felsök en server med det aktuella protokollet utan den äldre handskakningen.
- Anslut en kompatibel skrivbordsvärd utan att förutsätta att genererade Toolkit-filer finns.

## Förkunskaper

Genomför [Laboration 2](../lab2/README.md). Använd CPython **3.13.17**, valfritt
debugpy **1.8.22**, och den valfria Inspector **2.18.0** med Node.js **26.14.0 LTS**.
Alla installations-/och körkommandon finns i [README-filen för väderexemplet](code/weather_mcp/README.md).

## Granska servern

Ett MCP- **verktyg** utför en åtgärd, en **resurs** tillhandahåller data som identifieras av en
URI, och en **prompt** är en återanvändbar meddelandemall. Ett schema beskriver
fälten och begränsningarna som en klient kan granska innan den anropar ett verktyg.

Öppna [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` är serverklassen på hög nivå i SDK 2.x; den ersätter namnet från 1.x
`FastMCP` namnet. Funktionen `get_weather` accepterar en begränsad, icke-tom
plats och returnerar en Pydantic- `Weather` modell. SDK:t genererar både indata-
och utdatascheman och producerar `structuredContent`.

Verktyget returnerar deterministiska övningsdata i stället för en slumpmässig väderprognos.
Dess `source` fält anger att resultatet inte visar aktuellt väder. Tomma platser eller platser som bara innehåller blanksteg
orsakar fel; ett fel returneras inte som en lyckad sträng.

Resursen `weather://guide` beskriver den här begränsningen. Prompten ber modellen att upplysa om den. Lista och anropa alla tre typerna av funktioner `weather_report`
med Inspector; förväxla inte en promptmall med en instruktion om att automatiskt köra
ett verktyg.
Kör och anslut

## Följ

exempelinställningarna [Startpunkten stöder](code/weather_mcp/README.md#install-and-run).
aliaset `stdio`, `http`, och `streamable-http` aliaset.
HTTP lyssnar på `http://127.0.0.1:3001/mcp`, med uttryckliga kontroller av Host/och Origin,
JSON-svar och tillståndslösa förfrågningar.

Lägg till den här slutpunkten som en anpassad
Streamable HTTP MCP-server i en Toolkit Agent Builder med aktuellt protokoll och välj en tillgänglig modelldistribution. Fråga:
`What does the Seattle weather fixture say, and is it a live forecast?`
Kontrollera att svaret upplyser om att data är syntetiska.

Om du inte har någon godkänd distribution kan du hoppa över Agent Builder och använda
Inspector eller de automatiserade testerna nedan. Exemplet innehåller ingen
automatisk startprofil för Agent Builder.

## Felsök och verifiera

Använd [Inspector-källans inställningar och CLI-kommandon](../inspector/README.md).
Identifiera servern, lista verktyg,/resurser/och promptar, anropa `get_weather`, läs
`weather://guide`och hämta `weather_report` med ett platsargument.
Granska det strukturerade verktygsinnehållet och tillgängliga cachetips. Inspectors
CLI kan utelämna trådhöljet för `resultType: "complete"`.
För Seattle förväntas `temperature_c` 21, `condition` `Sunny`, och en `source`
som identifierar resultatet som en övningsdatauppsättning. Samma värden är inte en
prognos för någon stad.

De [felsökningsinstruktionerna för exemplet](code/weather_mcp/README.md#debug-and-test)
startar debugpy endast på loopback. Sätt en brytpunkt i `get_weather`, anslut
VS Code och anropa den från klienten. Att en felsökningsprocess startar är inte
ett bevis på att en visuell värd har anslutit.

Kör följande från valideringsmiljön i modulens rotkatalog:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Det här är riktiga SDK-rutter, inte anrop enbart till Python-funktionen. Testerna täcker
aktuella metadata och routningsrubriker, resurser/promptar, ogiltiga indata,
fel vid saknad resurs `-32602`, och oberoende HTTP-förfrågningar utan
initiering eller sessions-ID.

## Kontrollera och felsök

Varför exponera både ett verktyg och en resurs? Verktyget returnerar en strukturerad
observation för en plats; resursen förklarar hur den ska tolkas. Prompten
är en mall och anropar inte själv verktyget. En tom plats är
ett fel, inte en prognos.

Om HTTP-porten är upptagen eller Inspector inte kan ansluta, stoppa den andra lyssnaren
och kontrollera URL:en och transporten i
[exemplets felsökningsguide](code/weather_mcp/README.md#troubleshooting).

Du har utforskat alla tre typerna av funktioner och deras begränsningar. Gå tillbaka till
[föregående lektion: Laboration 2](../lab2/README.md), eller fortsätt till
[Laboration 4: Automatisera ett utvecklingsarbetsflöde](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->