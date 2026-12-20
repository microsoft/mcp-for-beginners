# Lågnivåserver för Python-stdio

Den här lektionen är inriktad på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utforska en server som hanterar begäranden om MCP-verktyg via standardinmatning och standardutmatning.
Värden startar servern som en underprocess och utbyter JSON-RPC-meddelanden
(strukturerade begäranden och svar) via dessa strömmar.

## Det här får du lära dig

Använd lågnivåhanterare för att lista verktyg och validera anrop.

## Förkunskaper

Använd CPython **3.13.17** och **mcp==2.3.0**.

## Konfigurera och kör

Från den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

På macOS eller Linux aktiverar du med `source .venv/bin/activate`.
Servern väntar på stdin. Anslut en modern MCP-värd med den här miljöns
körbara Python-fil och den absoluta sökvägen till `server.py`.
Håll diagnostikutdata på stderr: stdout innehåller bara JSON-RPC.
Servern loggar de angivna namnen och talen till stderr. Använd icke-känsliga
exempelvärden och granska loggarna innan du delar dem.

## Det här lär du dig

Lågnivåklassen `Server` tar emot `on_list_tools` och `on_call_tool` hanterare,
inte äldre dekoratörer. Den exponerar `add`, `multiply`, `get_greeting`, och
`get_server_info`. Till skillnad från `MCPServer`måste lågnivåhanteraren validera
argumenten; det här exemplet validerar varje anrop mot det JSON-schema som har angetts för verktyget.
Schemat beskriver förväntade argumentnamn och typer.
Ogiltiga argument och okända verktyg ger uttryckliga felresultat.
Om du till exempel anropar `add` med `{"a": 5, "b": 3}` returneras text `8`.

Kör de [gemensamma Python-testerna](../../../tests/python/README.md) från
repositoryts rot. De hittar den verkliga underprocessen, anropar varje verktyg och
kontrollerar metadata för moderna resultat och fel för versioner som inte stöds.

Källmönster: [den officiella guiden för lågnivåservrar](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Testa servern

När du har installerat de gemensamma testkraven kör du detta från
repositoryts rot i samma Python-miljö:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

De valda testerna bör godkännas. De startar en egen underprocess för servern, så
stoppa servern i den första terminalen när du är klar.

## Felsökning

Om importerna misslyckas aktiverar du miljön som innehåller exemplet och de gemensamma
testkraven. Om identifieringen får tidsgränsfel i Windows kan du prova att ange
`PYTHONUNBUFFERED=1` i testterminalen innan du kör kommandot igen.
Ange det i PowerShell med `$env:PYTHONUNBUFFERED = "1"`.

## Kontrollera vad du har lärt dig

Vad måste den här lågnivåhanteraren göra med verktygsargumenten? Validera dem mot
det angivna schemat innan verktyget körs.

## Sammanfattning

Servern validerar verktygsindata och utbyter MCP-meddelanden via stdio.

## Nästa steg

Fortsätt med [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->