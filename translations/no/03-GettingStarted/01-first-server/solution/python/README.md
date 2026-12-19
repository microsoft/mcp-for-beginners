# Første MCP-server i Python

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bygg en lokal server som tilbyr aritmetiske verktøy og en hilseressurs.
Serveren bruker standard inn- og utdata (stdio) for å utveksle strukturerte
JSON-RPC-meldinger med en klient.

## Dette lærer du

Start en stdio-server og koble en klient til verktøyene og ressursen dens.

## Forutsetninger

Bruk CPython **3.13.17** og det offisielle Python-SDK-et **mcp==2.3.0**.

## Konfigurer og kjør

Opprett og aktiver et virtuelt miljø fra denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

På macOS eller Linux aktiverer du med `source .venv/bin/activate` i stedet.
Serveren venter på JSON-RPC på stdin; det er forventet at terminalen er inaktiv.
Trykk Ctrl+C for å stoppe den. Hvis du vil prøve eksempelk klienten, åpner du en terminal til,
aktiverer det samme virtuelle miljøet og kjører følgende fra denne katalogen:

```sh
python ../../../02-client/client_example_python.py
```

Klienten starter sin egen server, finner den og kaller `add` og `subtract`,
og leser `greeting://World`. Utdataene inneholder resultater `8` og `6` og
hilsenen `Hello, World!`. Den finner serverbanen uavhengig av
gjeldende katalog. Stopp den første serveren separat når du er ferdig.

## Dette lærer du

`MCPServer` utleder verktøyskjemaer fra typehint og registrerer en dynamisk
ressursmal. Et skjema beskriver hvilke inndata et verktøy forventer; en ressurs
mal inneholder en variabel, for eksempel `{name}` i `greeting://{name}`. Et type
hint, for eksempel `a: int`, angir den forventede Python-verditypen. SDK-et håndterer
oppdagelse, forespørselsmetadata (informasjon som følger med en forespørsel)og feil.
Det er ikke nødvendig med en egendefinert adapter for protokollstrømmer eller et initialiseringshåndtrykk.

Følg
[de delte instruksjonene for Python-tester](../../../tests/python/README.md).
fra roten av repositoriet. De tester den faktiske stdio-serveren, begge verktøyene, ressursmalen,
ugyldige argumenter, deterministiske lister, cachehint og versjoner som ikke støttes.

Kildemønster: [de første trinnene med det offisielle SDK-et](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Feilsøking

Hvis klienten ikke kan importere `mcp`, aktiver miljøet der du installerte
avhengighetene. Hvis serveren virker inaktiv, er det forventet helt til en klient
sender en forespørsel over stdio.

## Sjekk om du har forstått

Trenger eksempelklienten serveren du startet i den første terminalen?
Nei. Den starter sin egen serverprosess.

## Sammendrag

Serveren tilbyr aritmetiske verktøy og en hilseressurs over stdio.

## Hva nå

Fortsett med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->