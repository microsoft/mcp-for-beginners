# Verktygsdesign i Python

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bygg en orderhantering med verktyg som en modell kan välja mellan och en klient kan
granska innan den litar på dem. Läs [lektionsöversikten](../../README.md) först.

## Förkunskaper och konfiguration

Använd Python 3.13.17. I den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux `source .venv/bin/activate` i stället.
`requirements.txt` låser MCP SDK till version 2.3.0 samt versionerna av Pydantic och `jsonschema`
som det löser till, så att genererade scheman och hashvärdena i
`tool_pins.json` förblir stabila.

## Kör

```powershell
python -W error demo.py
python pin_tools.py --check
```

Demon ansluter till `server.py` och `untrusted_server.py` i samma process och skriver ut
en JSON-rapport. Jämför den med det [förväntade resultatet](../../README.md#run-the-lab).
Versionskontrollen skriver ut `All 4 tool definitions match their pins.` och avslutas med
kod 0. Den avslutas med kod 1 om någon verktygsdefinition eller verktygsordningen har ändrats.

Så här kör du orderhanteringen via stdio, till exempel med MCP Inspector:

```powershell
python server.py
```

Om du ändrar ett verktygs namn, titel, beskrivning, scheman eller annoteringar med
avsikt, granska den nya definitionen och kör sedan `python pin_tools.py` för att skriva om
`tool_pins.json`.

## Verifiera

```powershell
python -W error -m unittest -v test_tool_design
```

Räkna med 37 godkända tester. De flesta ansluter direkt till en server i samma process. Ett
startar `server.py` två gånger som en stdio-underprocess för att kontrollera att verktygslistan är
densamma efter en omstart. Nätverkstestet blockerar DNS-sökningar, socketanslutningar som inte går via loopback och URL-hämtningar medan det kontrollerar fjärranslutna
värden för `$ref` värden.

Om du har `pytest` installerat körs samma testsvit:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->