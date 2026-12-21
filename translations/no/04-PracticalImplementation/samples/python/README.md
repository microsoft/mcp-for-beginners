# Praktisk Python-server og -klient

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython `3.13.17`, den offisielle `mcp` SDK-en `2.3.0`og pytest `9.2.0`.
Dette er ett av alternativene i den [praktiske implementeringsleksjonen](../../README.md):
Sett av 60–120 minutter til leksjonen, utenom oppsett og nedlastinger. Du
bør være komfortabel med å kjøre Python og forstå verktøy og ressurser.
Du kjører klienten, følger et verktøykall og skiller mellom en ledetekst og et
modellresponssvar.
En SDK er et bibliotek for å bygge en MCP-applikasjon. En ressursmal
beskriver en gruppe ressursadresser, for eksempel `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) tilbyr disse funksjonene:

| Type | Navn eller URI | Formål |
| --- | --- | --- |
| Verktøy | `completion` | Returner et simulert svar fra `demo-model` |
| Verktøy | `add` | Legg sammen to heltall |
| Ressurs | `models://` | Beskriv den lokale demonstrasjonsmodellen |
| Ressursmal | `greeting://{name}` | Returner en personlig hilsen |
| Ledetekst | `review_code` | Sett sammen en ledetekst for kodegjennomgang |

Ingen modelltilbyder kontaktes. Parametere for temperatur og antall token er
illustrerende inndata, ikke bevis på faktisk modellgenerering eller bruk.
Token er tekstbiter som brukes av en modell; temperatur påvirker vanligvis
hvor varierte modellens svar er. Ingen av innstillingene endrer denne simuleringen.

## Installer og kjør

Fra denne katalogen, med Python-tolken du skal bruke:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) starter og avslutter sin egen server-underprosess med
den samme Python-tolken. Ikke start en annen server i en egen terminal.
Den skriver ut JSON som inneholder den oppdagede versjonen, verktøynavn, summen `12`,
av den simulerte fullføringen, modellbeskrivelsen, hilsenen og gjennomgangsledeteksten.
Du kan for eksempel finne `"sum": "12"` og `"greeting": "Hello, MCP Explorer!"`.

Hvis aktivering blokkeres, kjør
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
deretter `.\.venv\Scripts\python.exe client.py` uten å aktivere. Bruk den
samme tolken for testene nedenfor. Hvis en import mislykkes, kontroller at
installasjonen lyktes for tolken som kjører klienten.

**Begrensning i Windows:** Oppdagelsen fikk tidsavbrudd under testing med Python
`3.13.14` og `mcp` `2.3.0`. Innstillingen ovenfor gjør klienten ubufret, men
SDK-en videresender ikke `PYTHONUNBUFFERED` til server-underprosessen. For å gjøre
den prosessen ubufret, konfigurer eksplisitt `env={"PYTHONUNBUFFERED": "1"}` i
`StdioServerParameters` eller legg til `-u` før serverskriptet i Python-
argumentene. Ingen av endringene er en verifisert løsning på tidsavbruddene for paginering.

Hvis en annen stdio-klient skal kunne starte serveren, konfigurer `python server.py`.
Når du starter kommandoen direkte, venter den på MCP-meldinger via standard
inndata/utdata (stdio). Serverlogger sendes til standardfeil (stderr), aldri til
standardutdata (stdout), som formidler protokollmeldinger. Dette eksemplet har ingen ekstern
lytter eller OAuth. OAuth er et rammeverk for å gi tilgang til
tjenester.

## Forstå oppdagelse i den gjeldende protokollen

Oppdagelse lar en klient finne ut hva serveren støtter. Klienten velger
`mode="2026-07-28"` slik at den ikke i det stille kan bruke en eldre
versjon. I SDK- `2.3.0`en fyller valg av versjon også ut et lokalt oppdagelses-
resultat. Å kalle `session.discover()` alene kan returnere det lagrede resultatet
uten å spørre serveren. For å kontrollere den faktiske serveren sender klienten
`session.send_discover`, validerer svaret, kontrollerer hvilken versjon som tilbys,
og bruker deretter dette svaret.

Etterfølgende forespørsler inneholder protokollversjonen og klientmetadata,
informasjon som identifiserer klienten. I denne moderne flyten finnes ingen `initialize` /
`notifications/initialized` utveksling.

## Kjør testene

```powershell
python -m pytest -q tests
```

De fem kontrollene starter ekte SDK-servere, tester alle funksjonene, avviser
modeller som ikke støttes og feilformede argumenter, kjører begge de dokumenterte klientene
og verifiserer metadata for rå stdio-resultater og feil for versjoner som ikke støttes.
Testpakken dekker også
[pagineringserveren og -klienten](../../pagination/README.md), inkludert alle
sidene, utdaterte og ugyldige markører og manglende ressurser.

## Inspiser serveren

Følg [oppsettet for Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

La det virtuelle miljøet være aktivt, slik at Inspector starter den samme tolken
og bruker den installerte SDK-en.

## Kontroller og fortsett

Finn `add` i [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) og kallet til den i [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Hvorfor er ikke `review_code` i seg selv en kodegjennomgang? Den returnerer en ledetekst; den
kaller ikke en modell.

Klienten oppdager serveren og bruker verktøyene, ressursene og ledeteksten dens.
Fullføringssvaret er simulert, ikke generert av en modell. Gå tilbake til
den [praktiske leksjonsoppgaven](../../README.md#exercise) eller prøv
[paginering](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->