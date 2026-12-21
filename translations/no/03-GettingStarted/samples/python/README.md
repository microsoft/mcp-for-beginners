# Eksempel på Python-kalkulator med MCP

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk CPython **3.13.17** og **mcp==2.3.0**.

Dette valgfrie eksempelet følger [den første serveren din](../../01-first-server/README.md).
Den tilbyr fire aritmetiske verktøy over en lokal stdio-tilkobling; den krever ikke
en AI-tjeneste eller en API-nøkkel.

## Dette lærer du

Kjør en lokal kalkulator, og finn ut hvordan den rapporterer ugyldig divisjon.

## Forutsetninger

Gå gjennom leksjonen om den første serveren ovenfor, og bruk CPython 3.13.17 med MCP
Python-SDK-en.

## Oppsett og kjøring

Fra denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

På macOS eller Linux aktiverer du med `source .venv/bin/activate`.
Serveren venter på JSON-RPC på stdin. Konfigurer en moderne MCP-vert med
Python-kjørbarfilen fra dette miljøet og den absolutte skriptbanen.
Det er normalt at prosessen venter på en klient i stedet for å vise en nettside.
Trykk på Ctrl+C for å stoppe den.

## Dette lærer og kontrollerer du

SDK-en genererer skjemaer for `add`, `subtract`, `multiply`, og `divide`.
Hvert skjema beskriver forventede inndata for verktøyet. Stdio betyr at klienten og
serveren kommuniserer via standard inn- og utdata.
Divisjon med null gir `isError: true`; det er ikke en streng som ser ut som et vellykket resultat.
Eksempelet bruker SDK-ens innebygde oppdagelse og metadata, ikke egendefinerte strøm
omslag som injiserer versjoner eller skriver om feilsvar.

Fra depotets rot:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Se [den felles testmatrisen](../../tests/python/README.md) for dekning på protokollnivå
og begrensninger. `test_calculator.py` kjører også uavhengig med pytest.

## Feilsøking

Hvis Python ikke kan importere `mcp`, aktiver det virtuelle miljøet og installer
`requirements.txt` fra denne eksempelkatalogen. Hvis `pytest` mangler, installer
testkravene som vises ovenfor. En vert bør starte serveren som en stdio
underprosess i stedet for å koble til en HTTP-port.

Kildemønster: [offisielle SDK-verktøy](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Sjekk forståelsen din

Hva skjer når divisoren er null? Verktøyet returnerer et feilresultat.

## Sammendrag

Den lokale serveren tilbyr fire aritmetiske verktøy og avviser divisjon med null.

## Neste steg

Fortsett med [den første klienten din](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->