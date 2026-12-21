# Kør de illustrative scenarier

Denne lokale applikation afprøver hentning af referencer til kundesupport,
hentning af træningscases inden for sundhedspleje og finansielle beregninger via den
officielle MCP Python SDK. Alle testdata er opdigtede. Den kalder ikke en model,
sender ikke en supportsag og tilgår ikke en elektronisk patientjournal (EHR), træffer ikke en økonomisk
beslutning og bruger ikke en ekstern tjeneste.

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er den lokale øvelse til [Erfaringer fra tidlig implementering](../../README.md).
Afsæt 10–15 minutter til at køre og undersøge den, eksklusive installation af Python og
download af afhængigheder.

Den overordnede lektion forklarer stdio, JSON-RPC, skemaer og andre MCP-begreber.
I Python registrerer en decorator en funktion på serveren, og en Pydantic
model beskriver og validerer strukturerede data.

## Læringsmål

- Kør klienten, og identificer resultaterne af dens tre syntetiske værktøjer.
- Forklar, hvorfor den hentede prompt ikke i sig selv håndhæver menneskelig gennemgang.

## Krav

- Python 3.10 eller nyere; eksemplets basisversion er CPython `3.13.17`.
- `mcp==2.3.0`, fastlåst i `requirements.txt`.
- `pytest==9.2.0` til tests, fastlåst i `requirements-test.txt`.

SDK- og protokolversioner er separate.

## Installer og kør

Åbn en terminal i rodmappen til repositoryet, og gå derefter til eksempelbiblioteket:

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

På macOS eller Linux skal du gå til `07-LessonsfromEarlyAdoption/samples/python`,
bruge `python3` for at oprette miljøet, køre `export PYTHONUNBUFFERED=1`, og
erstatte `.\.venv\Scripts\python.exe` med `./.venv/bin/python`.
Der kræves ingen legitimationsoplysninger. Klienten starter og lukker en stdio
underproces; den efterlader ikke en netværkstjeneste, der lytter.

Ved en vellykket kørsel udsender klienten JSON med blandt andet disse værdier:
blandt andre felter:

| Felt | Forventet værdi |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Testkommandoen bør afsluttes med et positivt antal beståede tests og ingen
fejl. Klienten kalder de tre værktøjer, læser ressourcen og henter
gennemgangsprompten i én kørsel; den kalder ikke en model.

Kør `server.py` direkte kun, når du tilknytter en stdio MCP-klient. Den afventer
JSON-RPC på stdin; det er ikke et interaktivt terminalprogram. Skriv aldrig
diagnostik til stdout, da denne strøm indeholder protokolmeddelelser.

## Fejlfinding

- **Python blev ikke fundet:** Installer Python, og åbn terminalen igen; brug
  `python --version` (eller `python3 --version` på macOS/Linux) for at kontrollere det.
- **En afhængighed kan ikke installeres:** Kontrollér netværksadgang og pakkernes
  tilgængelighed, og kør derefter installationskommandoen igen i eksempelbiblioteket. Filerne
  requirements fastlåser direkte afhængigheder, men ikke alle transitive pakker.
- **Et modul blev ikke fundet:** Kør både installations- og klientkommandoerne med
  det virtuelle miljøs Python, ikke systemfortolkeren.
- **Det ser ud til, at serveren venter:** Stop en direkte startet `server.py` med
  Ctrl+C, og kør `client.py` i stedet. Serveren forventer protokolmeddelelser på
  stdin, ikke indtastede kommandoer.
- **`server/discover` får timeout:** Bekræft, at `PYTHONUNBUFFERED=1` er angivet i
  terminalen, og prøv klienten igen. Det vides ikke, om det hjælper: SDK'et videregiver ikke
  denne variabel til serverunderprocessen, og der er forekommet timeouts, selv
  når den er angivet. Hvis problemet fortsætter, skal du notere hele fejlen, Python-versionen
  og de installerede pakkeversioner. Transitive afhængigheder, der ikke er fastlåst, kan variere
  mellem installationer.
- **En test mislykkes, eller outputtet er anderledes:** Kontrollér Python- og installerede SDK-
  versioner, og læs den rapporterede fejl.

## Læs implementeringen

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registrerer værktøjer, en ressource og en prompt med
`MCPServer` decorators. Pydantic-modeller genererer strukturerede skemaer for værktøjsoutput.
Python- `Literal` typer begrænser input til support- og sundhedsplejeværktøjerne til bestemte
værdier; skemaer med decimaltal som strenge begrænser finansielle input. Serveren returnerer
eksplicitte værktøjsfejl ved ugyldigt input. Værktøjsannoteringer beskriver adfærd,
men giver eller håndhæver ikke tilladelser.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) bruger miljøets egen `sys.executable` til
underprocessen. I denne SDK er det kun den fastlåste klienttilstand, der giver syntetisk
opdagelse, så klienten sender eksplicit `server/discover`, validerer de returnerede versioner
og tager det faktiske resultat i brug. Ingen cachelagret opdagelse accepteres som dokumentation.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) dækker begge supportemner,
sundhedscasen, alle annoncerede primitiver, præcise grænser for tab og afrunding,
ugyldige argumenter, manglende ressourcer `-32602`, den dokumenterede
klient, metadata for rå moderne resultater og ikke-understøttede versionsnumre `-32022`.

## Oprindelse og begrænsninger

Registreringen følger officielle kilder til
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Eksempel på værktøj og ressource](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Eksempel på prompt](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Klientimplementering](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementering af opdagelse og ibrugtagning](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Domænetestdataene og beregningerne er originale undervisningseksempler, ikke kopierede
kundeimplementeringer eller kliniske/finansielle modeller. Kun lokal stdio blev
testet. HTTP, godkendelse, udrulning, modelrouting, overholdelse af regler, eksterne
servere og kørsel uden for Windows blev ikke testet. SDK'ets ældre
kompatibilitet er hverken deaktiveret eller dækket af disse tests.

## Opsummering og næste skridt

Vend tilbage til [de tre scenarier](../../README.md#three-illustrative-scenarios)
og sammenlign deres beskrivelser med outputtet. Eksemplet henter syntetiske
data og en gennemgangsprompt; det håndhæver ikke godkendelse og kalder ikke en model. Prøv derefter
videnstesten i den overordnede lektion.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->