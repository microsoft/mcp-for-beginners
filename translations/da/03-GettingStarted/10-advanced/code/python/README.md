# Registrér Python-værktøjer med skemaer

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en Python-server på lavt niveau, der beskriver og validerer et værktøjs argumenter.
Et skema beskriver de forventede argumentnavne og -typer.

## Det lærer du

Registrér et værktøj med et skema, og kald det fra en MCP-klient.

## Forudsætninger

Brug CPython **3.13.17** og **mcp==2.3.0**.

## Konfigurer og kør

Fra denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

På macOS eller Linux aktiverer du med `source .venv/bin/activate`.
Klienten starter stdio-serveren på lavt niveau og kalder `add(5, 3)`.
Outputtet viser `add` værktøjet, og resultatindholdet indeholder `8.0`.

## Det lærer du

`tools/schema.py` definerer inputmodellen ved hjælp af Pydantic, et Python-data
valideringsbibliotek;
`tools/add.py` knytter skemaet til sin handler. Serveren annoncerer det
fuldstændige `model_json_schema()` i stedet for at genopbygge et skema med informationstab i hånden.
Den registrerer handlere med SDK'et `on_*` og returnerer værktøjsfejl ved ugyldige input.

Kør de [fælles Python-tests](../../../tests/python/README.md) fra
repositoryets rodmappe. De kontrollerer registrering, gyldige og ugyldige kald, stabilitet af
lister og klientafvikling uden for denne mappe.

Kildemønster: [den officielle servervejledning på lavt niveau](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Fejlfinding

Hvis Python ikke kan importere `mcp` eller `pydantic`, skal du aktivere det virtuelle miljø og
køre igen `python -m pip install -r requirements.txt` fra denne mappe.

## Test din forståelse

Hvorfor angive et komplet inputskema? Det fortæller klienter, hvilke argumenter værktøjet
accepterer, og understøtter validering.

## Opsummering

Serveren validerer værktøjsargumenter i forhold til et skema og håndterer hvert kald.

## Hvad nu?

Gå tilbage til [den avancerede serverlektion](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->