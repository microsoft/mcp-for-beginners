# Eksempel på en Python-lommeregner med MCP

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug CPython **3.13.17** og **mcp==2.3.0**.

Dette valgfrie eksempel ledsager [din første server](../../01-first-server/README.md).
Den stiller fire aritmetiske værktøjer til rådighed via en lokal stdio-forbindelse; det
kræver ikke en AI-tjeneste eller en API-nøgle.

## Det lærer du

Kør en lokal lommeregner, og find ud af, hvordan den rapporterer ugyldig division.

## Forudsætninger

Gennemgå lektionen om den første server ovenfor, og brug CPython 3.13.17 med MCP
Python-SDK'et.

## Opsætning og kørsel

Fra denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

På macOS eller Linux skal du aktivere med `source .venv/bin/activate`.
Serveren venter på JSON-RPC på stdin. Konfigurer en moderne MCP-vært med
Python-fortolkeren fra dette miljø og den absolutte scriptsti.
Det er normalt, at processen venter på en klient i stedet for at vise en webside.
Tryk på Ctrl+C for at stoppe den.

## Det lærer og verificerer du

SDK'et genererer skemaer for `add`, `subtract`, `multiply`, og `divide`.
Hvert skema beskriver værktøjets forventede input. Stdio betyder, at klienten og
serveren kommunikerer via standardinput og standardoutput.
Division med nul giver `isError: true`; det er ikke en streng, der ligner et vellykket resultat.
Eksemplet bruger SDK'ets indbyggede discovery og metadata, ikke brugerdefinerede stream-
wrappere, der indsætter versioner eller omskriver fejlresponser.

Fra repository-roden:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Se [den fælles testmatrix](../../tests/python/README.md) for protokoldækning
og begrænsninger. `test_calculator.py` kører også uafhængigt med pytest.

## Fejlfinding

Hvis Python ikke kan importere `mcp`, skal du aktivere det virtuelle miljø og installere
`requirements.txt` fra denne eksempelmappe. Hvis `pytest` mangler, skal du installere
testkravene, der er vist ovenfor. En vært bør starte serveren som en stdio-underproces i stedet for at oprette forbindelse til en HTTP-port.
Kildemønster:

officielle SDK-værktøjer [Tjek din forståelse](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Hvad sker der, når divisoren er nul? Værktøjet returnerer et fejlsvar.

Resumé

## Den lokale server stiller fire aritmetiske værktøjer til rådighed og afviser division med nul.

Det næste

## Fortsæt med

din første klient [Kildemønster:](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->