# Implementering av MCP-server

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfria Inspector **2.18.0**.
Den [delade källkoden](../../../../11-MCPServerHandsOnLabs/solution/server.py) använder det officiella SDK:ts
högnivå- `MCPServer` klass.
Avsätt 45–90 minuter, exklusive installation. Slutför [labb 04](../04-Database/README.md)
och konfigurera den begränsade databas-inloggningen för att köra den riktiga klienten. De
offline-protokolltesterna behöver bara [lokala konfigurationen](../solution/README.md#run-without-external-services).

## Lärandemål

- Bygg en välorganiserad MCP-server med det aktuella officiella SDK:t.
- Integrera anslutningspoolning och explicit felhantering.
- Skapa verktyg för schemainformation och frågekörning.
- Begränsa RLS-kontexten till en enda åtgärd.
- Lägg till hälsokontroller och observerbarhet.
- Testa lokalt och anslut en kompatibel VS Code-värd.

## Läs kompositionsrötterna

Serverfabriken [serverfabriken](../../../../11-MCPServerHandsOnLabs/solution/server.py) accepterar en `Repository`, en
`Embedder`, och en betrodd `Principal`. Den registrerar fem verktyg i en stabil ordning.
I produktion `main` skapar dessa beroenden inom SDK:ts livscykelhantering;
tester injicerar externa gränssnitt men använder fortfarande den riktiga SDK-routern.

De två viktigaste importerningarna, kopierade från den testade källkoden, är:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` är begränsad till en begäran. Den tillhandahåller aktuell protokollmetadata och MRTR
indatasvar. Den är inte avsedd för att behålla en användares/val av butik för framtida
anrop, och dess hjälpfunktioner för protokollets loggmeddelanden är föråldrade i
2026-07-28; logga i stället via Pythons `logging` modul till stderr.

`dependencies` I [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) öppnar och stänger asyncpg-poolen, Entra-autentiseringsuppgiften och HTTP-klienten. Vid start avvisas superanvändar- och
körtidsroller. Följ
`BYPASSRLS` lab [labb 04](../04-Database/README.md) för att säkerställa att
rollen även saknar ägarskap och bara har de avsedda behörigheterna.

## Upptäck innan du anropar verktyg

Kör [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), inte en äldre initieringssekvens.
Den använder `Client(..., mode="2026-07-28")` och skickar uttryckligen
`client.session.send_discover("2026-07-28")` innan `client.call_tool`.
Den validerar svaret med `types.DiscoverResult.model_validate`, använder
det resultatet och kontrollerar att `client.session.protocol_version` är `2026-07-28`.
I SDK 2.3.0 läser fast läge in syntetisk upptäcktsinformation i förväg: ett ensamt anrop till
`client.session.discover()` kan returnera den cachen utan att kontakta
servern. Att skicka begäran uttryckligen fastställer att servern faktiskt stöder funktionen.

SDK:t skapar reserverad metadata för varje begäran och serialiserar Pythons
snake_case fält till protokollnamn. Lyckade svar på trådnivå innehåller
`resultType: "complete"`; MRTR-svar innehåller `resultType: "input_required"`.
Versioner som inte stöds ger `-32022`, vilket trådtestet bekräftar.

Lägg inte till anslutnings-/sessionsinitieringsalternativ. Butiks- och datumargument
hör till varje begäran. Appen använder medvetet stdio för en lokal övning;
fjärransluten Streamable HTTP kräver en separat
[auktoriseringsgräns](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Kör programmet

Slutför [konfigurationen](../solution/README.md) och konfigurera en databas först.
Från `solution`, med betrodda miljövärden angivna:

```powershell
.\.venv\Scripts\python.exe client.py
```

Detta startar servern som en underordnad process, hämtar dess funktioner och begär
Seattle-rapporten för `[2026-01-01, 2027-01-01)`. Med de syntetiska startdata
innehåller rapporten Regnjacka, två enheter, intäkter på `"160.00"`. Fel gör att
klienten misslyckas i stället för att skriva ut ett tomt ”lyckat” resultat.

Om du vill låta en annan värd starta processen konfigurerar du den så att den kör `server.py`
med samma virtuella miljö. Skriv inte ut banderoller eller diagnostik manuellt
till stdout; stdio-transporten äger stdout. Loggning använder stderr.

## Granska hälsa och fel

`health(store_id)` auktoriserar butiken och kontrollerar databasen via samma
transaktionsbegränsade väg som dataverktygen. Det är ingen offentlig, oautentiserad
administrationsslutpunkt. `schema(store_id)` returnerar tabell-/kolumnmetadata
som är synliga för den begränsade rollen, inte innehållet i kundposter.

Kör offline-protokolltesterna innan du ansluter externa tjänster:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testerna kör varje verktyg via den officiella SDK-routningen och kontrollerar det råa
stdio-protokollet separat. De intygar inte att en aktiv databas är redo.

## Öva

Följ `sales_summary` dekoratorn, schemat, argumentvalideringen, huvudmannens
kontroll, repository-anrop och serialiserade resultat. Kör `solution`det
befintliga testet för ogiltig begäran:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Granska dess fall med datumintervall och bekräfta att testet verifierar att inga beroenden anropas.
Jämför ett verktygsfel med ett protokollfel för en revision som inte stöds.

Testa dina kunskaper: ett ogiltigt datumintervall är ett verktygsfel; en version av protokollet som inte stöds
avvisas vid protokollgränsen med `-32022`.

## Det här har du lärt dig

SDK:t tillhandahåller protokollets mekanik; applikationskoden tillhandahåller begränsade
åtgärder och auktorisering. [Föregående: databasutformning](../04-Database/README.md) |
[Nästa: verktygsutveckling](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->