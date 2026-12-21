# Exempel på Python-kalkylator med MCP

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd CPython **3.13.17** och **mcp==2.3.0**.

Det här valfria exemplet hör ihop med [din första server](../../01-first-server/README.md).
Den exponerar fyra aritmetikverktyg via en lokal stdio-anslutning; den kräver inte
någon AI-tjänst eller API-nyckel.

## Det här får du lära dig

Kör en lokal kalkylator och ta reda på hur den rapporterar en ogiltig division.

## Förkunskaper

Gå igenom lektionen om den första servern ovan och använd CPython 3.13.17 med MCP
Python SDK.

## Konfigurera och kör

Från den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

På macOS eller Linux aktiverar du med `source .venv/bin/activate`.
Servern väntar på JSON-RPC på stdin. Konfigurera en modern MCP-värd med
den här miljöns Python-körbara fil och den absoluta sökvägen till skriptet.
Det är normalt att processen väntar på en klient i stället för att visa en webbsida.
Tryck på Ctrl+C för att stoppa den.

## Det här får du lära dig och verifiera

SDK:t genererar scheman för `add`, `subtract`, `multiply`, och `divide`.
Varje schema beskriver verktygets förväntade indata. Med stdio kommunicerar klienten och
servern via standardinmatning och standardutmatning.
Division med noll ger `isError: true`; det är inte en sträng som ser ut som ett lyckat resultat.
Exemplet använder SDK:ts inbyggda upptäckt och metadata, inte anpassade strömomslag
som injicerar versioner eller skriver om felsvar.

Från databasens rotkatalog:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Se [den gemensamma testmatrisen](../../tests/python/README.md) för protokolltäckning
och begränsningar. `test_calculator.py` körs också fristående med pytest.

## Felsökning

Om Python inte kan importera `mcp`, aktiverar du den virtuella miljön och installerar
`requirements.txt` från den här exempelkatalogen. Om `pytest` saknas installerar du
testkraven som visas ovan. En värd bör starta servern som en stdio-underprocess
i stället för att ansluta till en HTTP-port.

Källkodsmönster: [officiella SDK-verktyg](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Kontrollera att du förstått

Vad händer när divisorn är noll? Verktyget returnerar ett felsvar.

## Sammanfattning

Den lokala servern exponerar fyra aritmetikverktyg och avvisar division med noll.

## Nästa steg

Fortsätt med [din första klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->