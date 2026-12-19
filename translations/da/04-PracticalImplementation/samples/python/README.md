# Praktisk Python-server og -klient

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython `3.13.17`, det officielle `mcp` SDK `2.3.0`og pytest `9.2.0`.
Dette er én mulighed i [lektionen om praktisk implementering](../../README.md):
Afsæt 60–120 minutter til lektionen, eksklusive opsætning og downloads. Du
bør være fortrolig med at køre Python og forstå værktøjer og ressourcer.
Du kommer til at køre klienten, følge et værktøjskald og skelne mellem en prompt og et
modelsvar.
Et SDK er et bibliotek til at bygge en MCP-applikation. En ressourceskabelon
beskriver en familie af ressourceadresser, f.eks. `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) stiller disse funktioner til rådighed:

| Type | Navn eller URI | Formål |
| --- | --- | --- |
| Værktøj | `completion` | Returnér et simuleret svar fra `demo-model` |
| Værktøj | `add` | Læg to heltal sammen |
| Ressource | `models://` | Beskriv den lokale demonstrationsmodel |
| Ressourceskabelon | `greeting://{name}` | Returnér en personlig hilsen |
| Prompt | `review_code` | Sammensæt en prompt til kodegennemgang |

Der kontaktes ingen modeludbyder. Temperatur- og tokenparametrene er
illustrative input, ikke tegn på faktisk modelgenerering eller -brug.
Tokens er tekststykker, som en model bruger; temperatur påvirker normalt,
hvor varierede modellens svar er. Ingen af indstillingerne ændrer denne simulering.

## Installer og kør

Fra denne mappe med den ønskede Python-fortolker:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) starter og lukker sin egen serverunderproces med den
samme Python-fortolker. Start ikke en anden server i et separat terminalvindue.
Den udskriver JSON med den fundne version, værktøjsnavne, summen, `12`,
simuleret fuldførelse, modelbeskrivelse, hilsen og prompt til kodegennemgang.
Se for eksempel efter `"sum": "12"` og `"greeting": "Hello, MCP Explorer!"`.

Hvis aktivering er blokeret, skal du køre
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
og derefter `.\.venv\Scripts\python.exe client.py` uden at aktivere. Brug den
samme fortolker til testene nedenfor. Hvis en import mislykkes, skal du kontrollere, at
installationen lykkedes for den fortolker, som kører klienten.

**Begrænsning i Windows:** Opdagelse fik timeout under test med Python
`3.13.14` og `mcp` `2.3.0`. Indstillingen ovenfor fjerner buffering i klienten, men
SDK'et videresender ikke `PYTHONUNBUFFERED` til serverunderprocessen. Hvis du vil fjerne buffering i
den proces, skal du udtrykkeligt konfigurere `env={"PYTHONUNBUFFERED": "1"}` i
`StdioServerParameters` eller tilføje `-u` før serverscriptet i dets Python-
argumenter. Ingen af ændringerne er en verificeret løsning på timeoutproblemerne ved sideinddeling.

Hvis en anden stdio-klient skal kunne starte serveren, skal du konfigurere `python server.py`.
Når denne kommando startes direkte, venter den på MCP-meddelelser via standard-
input/output (stdio). Serverlogge sendes til standardfejl (stderr), aldrig til
standardoutput (stdout), som bærer protokolmeddelelserne. Dette eksempel har ingen ekstern
lytter eller OAuth. OAuth er en ramme til at give adgang til
tjenester.

## Forstå opdagelse med den aktuelle protokol

Opdagelse gør det muligt for en klient at finde ud af, hvad serveren understøtter. Klienten vælger
`mode="2026-07-28"` så den ikke lydløst kan bruge en ældre
version. I SDK `2.3.0`udfylder valg af en version også et lokalt opdagelses-
resultat. Et kald til `session.discover()` alene kan returnere det gemte resultat
uden at spørge serveren. For at kontrollere den faktiske server sender klienten
`session.send_discover`, validerer svaret, kontrollerer den tilbudte version
og bruger derefter dette svar.

Efterfølgende anmodninger indeholder protokolversionen og klientmetadata,
oplysninger, der identificerer klienten. Der er ingen `initialize` /
`notifications/initialized` udveksling i dette moderne forløb.

## Kør testene

```powershell
python -m pytest -q tests
```

De fem kontroller starter rigtige SDK-servere, afprøver alle funktioner, afviser
ikke-understøttede modeller og fejlformede argumenter, kører begge dokumenterede klienter
og verificerer metadata for rå stdio-resultater samt fejl ved ikke-understøttede versioner.
Testpakken dækker også
[sideinddelingsserveren og -klienten](../../pagination/README.md), herunder alle
sider, forældede og ugyldige markører samt manglende ressourcer.

## Undersøg serveren

Følg [vejledningen til opsætning af Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Lad det virtuelle miljø være aktivt, så Inspector starter den samme fortolker
og det installerede SDK.

## Kontrollér, og fortsæt

Find `add` i [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) og dets kald i [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Hvorfor er `review_code` ikke i sig selv en kodegennemgang? Den returnerer en prompt; den
kalder ikke en model.

Klienten opdager serveren og bruger dens værktøjer, ressourcer og prompt.
Fuldførelsessvaret er simuleret, ikke genereret af en model. Gå tilbage til
til [lektionsøvelsen](../../README.md#exercise) eller prøv
[sideinddeling](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->