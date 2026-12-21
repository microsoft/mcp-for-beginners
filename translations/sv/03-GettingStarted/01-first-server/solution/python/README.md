# Första MCP-servern i Python

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skapa en lokal server som erbjuder aritmetiska verktyg och en hälsningsresurs.
Servern använder standardindata och standardutdata (stdio) för att utbyta strukturerade
JSON-RPC-meddelanden med en klient.

## Det här får du lära dig

Starta en stdio-server och anslut en klient till dess verktyg och resurs.

## Förkunskaper

Använd CPython **3.13.17** och det officiella Python SDK:t **mcp==2.3.0**.

## Konfigurera och kör

Skapa och aktivera en virtuell miljö från den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

På macOS eller Linux aktiverar du den med `source .venv/bin/activate` i stället.
Servern väntar på JSON-RPC på stdin; det är normalt att terminalen är inaktiv.
Tryck på Ctrl+C för att stoppa den. Om du vill prova exemp klienten öppnar du en andra terminal,
aktiverar samma virtuella miljö och kör från den här katalogen:

```sh
python ../../../02-client/client_example_python.py
```

Klienten startar en egen server, hittar den och anropar `add` och `subtract`,
och läser `greeting://World`. Utdata innehåller resultaten `8` och `6` samt
hälsningen `Hello, World!`. Den hittar serverns sökväg oberoende av din
aktuella katalog. Stoppa den första servern separat när du är klar.

## Vad du lär dig

`MCPServer` härleder verktygsscheman från typangivelser och registrerar en dynamisk
resursmall. Ett schema beskriver vilka indata ett verktyg förväntar sig; en resurs
mall innehåller en variabel, till exempel `{name}` i `greeting://{name}`. En typ
angivelse, till exempel `a: int`, anger den förväntade Python-värdetypen. SDK:t hanterar
upptäckt och metadata för begäranden (information som följer med en begäran), och fel.
Ingen anpassad protokollströmsadapter eller initieringshandskakning behövs.

Följ instruktionerna för
[gemensamma Python-tester](../../../tests/python/README.md).
från roten av kodförrådet. De testar den faktiska stdio-servern, båda verktygen, resursmallen,
ogiltiga argument, deterministiska listor, cachehintar och versioner som inte stöds.

Källkodsmönster: [officiella SDK:ts första steg](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Felsökning

Om klienten inte kan importera `mcp`, aktivera miljön där du installerade
kraven. Om servern verkar inaktiv är det förväntat tills en klient
skickar en begäran via stdio.

## Kontrollera att du förstått

Behöver exempellienten servern som du startade i den första terminalen?
Nej. Den startar en egen serverprocess.

## Sammanfattning

Servern tillhandahåller aritmetiska verktyg och en hälsningsresurs via stdio.

## Nästa steg

Fortsätt med [din första klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->