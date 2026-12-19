# Registrer Python-verktøy med skjemaer

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en Python-server på lavt nivå som beskriver og validerer argumentene til et verktøy.
Et skjema beskriver forventede argumentnavn og -typer.

## Dette lærer du

Registrer et verktøy med et skjema, og kall det fra en MCP-klient.

## Forutsetninger

Bruk CPython **3.13.17** og **mcp==2.3.0**.

## Konfigurer og kjør

Fra denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

På macOS eller Linux aktiverer du med `source .venv/bin/activate`.
Klienten starter stdio-serveren på lavt nivå og kaller `add(5, 3)`.
Resultatet viser `add` verktøyet, og resultatinnholdet inneholder `8.0`.

## Dette lærer du

`tools/schema.py` definerer inndatamodellen ved hjelp av Pydantic, et Python-bibliotek for data
validering;
`tools/add.py` kobler skjemaet til behandleren. Serveren annonserer den
fullstendige `model_json_schema()` i stedet for å bygge opp et informasjonstapende skjema for hånd.
Den registrerer SDK- `on_*` behandlere og returnerer verktøyfeil for ugyldige inndata.

Kjør de [delte Python-testene](../../../tests/python/README.md) fra
rotkatalogen til repositoriet. De verifiserer oppdagelse, gyldige og ugyldige kall, stabilitet i listen
og klientkjøring utenfor denne katalogen.

Kildemønster: [den offisielle veiledningen for servere på lavt nivå](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Feilsøking

Hvis Python ikke kan importere `mcp` eller `pydantic`, aktiver det virtuelle miljøet og
kjør `python -m pip install -r requirements.txt` på nytt fra denne katalogen.

## Test forståelsen din

Hvorfor oppgi et fullstendig inndataskjema? Det forteller klientene hvilke argumenter verktøyet
godtar, og muliggjør validering.

## Sammendrag

Serveren validerer verktøyargumenter mot et skjema og håndterer hvert kall.

## Neste steg

Gå tilbake til [den avanserte serverleksjonen](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->