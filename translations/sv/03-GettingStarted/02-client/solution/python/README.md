# Python MCP-klient

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en klient som startar och kommunicerar med en lokal MCP-server.

## Vad du lär dig

Upptäck serverns funktioner, läs en resurs och anropa ett verktyg.

## Förkunskaper

Använd CPython **3.13.17** och **mcp==2.3.0**.

## Konfigurera och kör

Från den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

På macOS eller Linux aktiverar du med `source .venv/bin/activate`.
Klienten startar `server.py` via stdio med `sys.executable`, upptäcker
servern, listar verktyg och resurser, läser `greeting://World`, och anropar
`add(1, 7)`. Verktygsresultatet är `{"result": 8}`.
Stdio innebär att processerna utbyter meddelanden via standard in- och utmatning;
`sys.executable` identifierar Python-tolken som kör klienten.

## Vad du lär dig

`Client(..., mode="2026-07-28")` förhindrar automatisk återgång till en äldre
handskakning (ett inledande protokollförhandlingsutbyte). Låst läge cachelagrar ett
syntetiskt upptäcktsresultat: ett värde som genereras
lokalt i stället för att tas emot från servern. Därför
`session.discover()` kan returnera utan att kontakta servern. Klienten
använder uttryckligen `send_discover("2026-07-28")`, validerar `DiscoverResult`, och
använder det returnerade resultatet för efterföljande förfrågningar.
Typade resultatobjekt exponerar `.tools`, `.resources`, och `.resource_templates`;
de är inte bara listor.

Från projektroten kör du
[de gemensamma Python-testerna](../../../tests/python/README.md).
De kör också klienten från en annan arbetskatalog.

Se
[koduppslagning via stdio](./code-lookup/README.md). Den utforskar skillnaden
mellan att välja en mapp, processbehörigheter och exponering av modelldata.

Källmönster: [officiella SDK-klienttransporter](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Felsökning

Om klienten inte kan importera `mcp`, aktiverar du miljön där du installerade
kraven. Om upptäckten misslyckas kontrollerar du felutdata och verifierar att
klient- och serverfilerna finns i den här lösningskatalogen.

## Kontrollera vad du har lärt dig

Varför skickar den här klienten en uttrycklig upptäcktsförfrågan? Enbart låst läge kan
returnera ett cachelagrat syntetiskt resultat i stället för att kontakta servern.

## Sammanfattning

Klienten startar en server, upptäcker dess funktioner och anropar ett verktyg.

## Nästa steg

Fortsätt med [lektionen om LLM-klienten](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->