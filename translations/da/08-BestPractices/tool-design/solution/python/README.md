# Værktøjsdesign i Python

> Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Byg en ordreterminal med værktøjer, som en model kan vælge imellem, og som en klient kan
kontrollere, før den stoler på dem. Læs først [lektionens oversigt](../../README.md) først.

## Forudsætninger og opsætning

Brug Python 3.13.17. I denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux skal du aktivere med `source .venv/bin/activate` i stedet.
`requirements.txt` fastlåser MCP SDK 2.3.0 samt Pydantic og de `jsonschema`
versioner, som det vælger, så genererede skemaer og hasherne i
`tool_pins.json` forbliver stabile.

## Kør

```powershell
python -W error demo.py
python pin_tools.py --check
```

Demoen opretter forbindelse til `server.py` og `untrusted_server.py` i samme proces og udskriver
en JSON-rapport. Sammenlign den med [det forventede output](../../README.md#run-the-lab).
Kontrollen af de fastlåste versioner udskriver `All 4 tool definitions match their pins.` og afsluttes med
kode 0. Den afsluttes med kode 1, hvis en værktøjsdefinition eller værktøjsrækkefølgen er ændret.

Brug følgende for at køre ordreterminalen via stdio, for eksempel med MCP Inspector:

```powershell
python server.py
```

Hvis du med vilje ændrer et værktøjs navn, titel, beskrivelse, skemaer eller annotationer, skal du gennemgå den nye definition og derefter køre
for at omskrive `python pin_tools.py` til
`tool_pins.json`.

## Bekræft

```powershell
python -W error -m unittest -v test_tool_design
```

Forvent 37 beståede tests. De fleste opretter direkte forbindelse til en server i samme proces. Én
starter `server.py` to gange som en stdio-underproces for at kontrollere, at værktøjslisten er
den samme efter en genstart. Netværkstesten blokerer DNS-opslag, forbindelser via sockets, der ikke er loopback,
og URL-hentninger, mens den kontrollerer eksterne `$ref` værdier.

Hvis du har `pytest` installeret, kører den samme testpakke:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->