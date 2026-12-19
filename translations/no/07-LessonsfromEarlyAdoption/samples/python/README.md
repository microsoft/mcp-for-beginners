# Kjør de illustrative scenarioene

Denne lokale applikasjonen demonstrerer henting av referansemateriale for kundestøtte,
henting av opplæringstilfeller innen helsevesenet og finansiell aritmetikk ved hjelp av
det offisielle MCP Python-SDK-et. Alle testdata er oppdiktet. Den kaller ikke en modell,
sender en sak, får tilgang til en elektronisk pasientjournal (EHR), foretar en finansiell
beslutning eller bruker en ekstern tjeneste.

Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er den lokale øvelsen for [Lærdommer fra tidlig bruk](../../README.md).
Beregn 10–15 minutter til å kjøre og undersøke den, utenom installasjon av Python og
nedlasting av avhengigheter.

Leksjonen den bygger på, forklarer stdio, JSON-RPC, skjemaer og andre MCP-begreper.
I Python registrerer en dekorator en funksjon med serveren, og en Pydantic-modell
beskriver og validerer strukturerte data.

## Læringsmål

- Kjør klienten og identifiser resultatene fra de tre syntetiske verktøyene.
- Forklar hvorfor den hentede ledeteksten ikke i seg selv håndhever menneskelig gjennomgang.

## Krav

- Python 3.10 eller nyere; eksempelets grunnversjon er CPython `3.13.17`.
- `mcp==2.3.0`, låst til en bestemt versjon i `requirements.txt`.
- `pytest==9.2.0` for tester, låst til en bestemt versjon i `requirements-test.txt`.

SDK- og protokollversjoner er separate.

## Installer og kjør

Åpne en terminal i rotmappen til repositoriet, og gå deretter til eksempelmappen:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

I PowerShell på Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

På macOS eller Linux går du til `07-LessonsfromEarlyAdoption/samples/python`,
bruk `python3` for å opprette miljøet, kjør `export PYTHONUNBUFFERED=1`, og
erstatt `.\.venv\Scripts\python.exe` med `./.venv/bin/python`.
Ingen legitimasjon er nødvendig. Klienten starter og avslutter en stdio-underprosess;
den etterlater ikke en nettverkstjeneste som lytter.

Ved vellykket kjøring sender klienten ut JSON med disse verdiene, blant
andre felt:

| Felt | Forventet verdi |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Testkommandoen skal fullføres med et antall beståtte tester større enn null og ingen
feil. Klienten kaller de tre verktøyene, leser ressursen og henter
gjennomgangsledeteksten i én kjøring; den kaller ikke en modell.

Kjør `server.py` direkte bare når du kobler til en stdio MCP-klient. Den venter på
JSON-RPC på stdin; det er ikke et interaktivt terminalprogram. Skriv aldri ut
diagnostikk til stdout, siden denne strømmen bærer protokollmeldinger.

## Feilsøking

- **Python blir ikke funnet:** Installer Python og åpne terminalen på nytt; bruk
  `python --version` (eller `python3 --version` på macOS/Linux) for å kontrollere det.
- **En avhengighet kan ikke installeres:** Kontroller nettverkstilgangen og tilgjengeligheten av
  pakker, og kjør deretter installasjonskommandoen på nytt i eksempelmappen. Filene
  med krav låser direkte avhengigheter til bestemte versjoner, men ikke alle transitive pakker.
- **En modul blir ikke funnet:** Kjør både installasjons- og klientkommandoene med
  Python fra det virtuelle miljøet, ikke systemtolken.
- **Det ser ut til at serveren venter:** Stopp en direkte startet `server.py` med
  Ctrl+C, og kjør `client.py` i stedet. Serveren forventer protokollmeldinger på
  stdin, ikke kommandoer du skriver inn.
- **`server/discover` får tidsavbrudd:** Kontroller at `PYTHONUNBUFFERED=1` er angitt i
  terminalen, og prøv klienten på nytt. Det er ukjent om dette hjelper: SDK-en
  sender ikke denne variabelen videre til serverens underprosess, og tidsavbrudd har oppstått selv
  når den er angitt. Hvis problemet vedvarer, noter hele feilmeldingen, Python-versjonen
  og versjonene av installerte pakker. Transitive avhengigheter uten versjonsbinding kan variere
  mellom installasjoner.
- **En test mislykkes eller utdataene er annerledes:** Kontroller Python-versjonen og versjonene av de installerte SDK-ene,
  og les den rapporterte feilen.

## Les implementasjonen

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registrerer verktøy, en ressurs og en ledetekst med
`MCPServer` dekoratorer. Pydantic-modeller lager strukturerte skjemaer for verktøyutdata.
Python- `Literal` typer begrenser inndata for kundestøtte og helsevesen til bestemte
verdier; skjemaer med desimalstrenger setter grenser for økonomiske inndata. Serveren returnerer
eksplisitte verktøyfeil for ugyldige inndata. Verktøyannotasjoner beskriver atferd,
men gir eller håndhever ikke tillatelser.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) bruker miljøets egen `sys.executable` for underprosessen.
Bare klientmodus med versjonsbinding gir syntetisk oppdagelse i denne SDK-en,
så den sender uttrykkelig `server/discover`, validerer de returnerte versjonene,
og tar i bruk det faktiske resultatet. Ingen bufret oppdagelse godtas som bevis.

[tester/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) dekker begge kundestøttetemaene,
helsetilfellet, alle annonserte primitiver, eksakte grenser for tap og avrunding,
ugyldige argumenter, manglende ressurs `-32602`, den dokumenterte
klienten, rå metadata for moderne resultater og versjoner som ikke støttes `-32022`.

## Opprinnelse og begrensninger

Registreringen følger offisielle kilder fra
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Eksempel på verktøy og ressurs](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Eksempel på ledetekst](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Klientimplementering](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementering av oppdagelse og bruk](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Domenetestdataene og aritmetikken er originale undervisningseksempler, ikke kopier fra
kundeimplementasjoner eller kliniske/eller økonomiske modeller. Bare lokal stdio ble
testet. HTTP, autentisering, distribusjon, ruting av modeller, samsvar, eksterne
servere og kjøring utenfor Windows ble ikke testet. SDK-ens eldre
kompatibilitet er ikke deaktivert eller dekket av disse testene.

## Oppsummering og neste trinn

Gå tilbake til [de tre scenarioene](../../README.md#three-illustrative-scenarios)
og sammenlign beskrivelsene deres med utdataene. Eksempelet henter syntetiske
data og en gjennomgangsledetekst; det håndhever ikke godkjenning eller kaller en modell. Prøv deretter
kunnskapstesten i leksjonen det bygger på.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->