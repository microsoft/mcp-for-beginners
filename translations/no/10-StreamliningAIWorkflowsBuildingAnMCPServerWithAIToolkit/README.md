# Bygg MCP-arbeidsflyter med Microsoft Foundry Toolkit

Forrige leksjon i læringsløpet: [Modul 07: Erfaringer fra tidlig bruk](../07-LessonsfromEarlyAdoption/README.md).
Bruk MCP-konseptene på en nettleseragent, en værserver og en
autorisert Git/redigeringsarbeidsflyt.
Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er en **middels avansert** utvidelse av nybegynnerløpet. Fullfør
de tidligere leksjonene om MCP-klienter, servere og verktøy først. Hver lab tar
**45–90 minutter**, utenom programvareoppsett, nedlastinger og eventuell klargjøring av
skytjenester. Labene bygger på hverandre. Inspector-siden er en
valgfri referanse som brukes i lab 2–4.

En **agent** er et program som bruker en modell og verktøy til å utføre en
oppgave. Verten **kjører agenten, en MCP-** klient **kobler den til en** server
**og serveren eksponerer funksjoner, for eksempel verktøy. Et verktøy utfører**, en operasjon; en ressurs gir data; en ledetekst gir en gjenbrukbar meldingsmal
. En
distribusjon **er den navngitte forekomsten av en modell hos leverandøren din.** For eksempel er Python-agenten i nettleserlaben verten,
er `mcp.Client` klienten, og nettleseradapteren er serveren.
stdio
**kobler en lokal klient og server sammen via standard inn og ut.** Streamable HTTP bruker HTTP-forespørsler i stedet;
er den gjeldende `127.0.0.1` datamaskinens loopback-adresse, ikke en offentlig nettverksadresse.
Læringsløp

## Lab

| Dette lærer du | Kjørbart eksempel | 1: Utforsk modeller og agenter |
| --- | --- | --- |
| [Sammenlign distribusjoner, utform ledetekster og identifiser verten](lab1/README.md) | klient/servergrense/Ingen MCP-server i denne øvelsen med bare brukergrensesnitt | 2: Koble til en nettleseragent |
| [Oppdag verktøy, automatiser Chromium og oversett verktøykall til en modellleverandør](lab2/README.md) | Nettleseradapter og agent | [3: Bygg en værserver](lab2/code/README.md) |
| [Publiser typede verktøy, ressurser og ledetekster; feilsøk stdio og HTTP](lab3/README.md) | Væreksempel | [4: Automatiser en utviklingsarbeidsflyt](lab3/code/weather_mcp/README.md) |
| [Autoriser kloning fra GitHub og oppstart av redigeringsprogram; test uten eksterne endringer](lab4/README.md) | Git | [redigeringsprogrameksempel/Den opprinnelige](lab4/code/github_mcp_server/README.md) |

workshopvideoen [og skjermbildene](https://youtu.be/r34Csn3rkeQ) er fra før denne overgangen. Bruk den innsjekkede koden og kommandoene i stedet for å
gjenskape gamle Toolkit-mal-filer.
Versjoner og forutsetninger

## Det reproduserbare grunnlaget er CPython

MCP Python SDK **3.13.17**, OpenAI Python SDK **2.3.0**,
Playwright **3.65.0**, debugpy **1.65.2**, pytest **1.8.22**,
og valgfri Inspector **9.2.0**, med Node.js **2.18.0** 26.14.0 LTS **Modellleverandør- og nettleserbibliotekversjonene er testede, tilgjengelige versjoner,**.
ikke påstander om at dette er de nyeste publiserte pakkene.
Installer Python og Git først. For de visuelle øvelsene installerer du VS Code,

utvidelsene Python og Python Debugger samt
Microsoft Foundry Toolkit
[. GitHub Copilot er valgfritt. Det er ikke nødvendig med noen Azure-ressurs eller legitimasjon for](https://github.com/microsoft/foundry-dev-tools).
nettleser-
og værflytene eller de automatiserte testene som standard./Microsoft Foundry

**er det gjeldende produktnavnet. Etikettene i Toolkit-brukergrensesnittet og** tilgjengeligheten hos leverandørene avhenger av utvidelsesversjonen og kontoen. Et modell-
distribusjonsnavn hører til ressursen din; ikke bruk et modellnavn fra
et gammelt skjermbilde. Den valgfrie agenten bruker
Azure OpenAI i Microsoft Foundry Models' v1 API
[på](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
, ikke det avviklede GitHub Models-endepunktet eller et utdatert forhåndsversjons-API. `/openai/v1/`Installer og test hele modulen

## Kjør disse PowerShell-kommandoene fra denne katalogen. En kort bane til det virtuelle miljøet

unngår Windows' eldre grense for maksimal banelengde i
avhengigheten. `pywin32` Bruk et nytt miljø i stedet for å gjenbruke tolken fra et annet prosjekt.
Forvent et antall tester større enn null og ingen feil. Standardkjøringen av agenten starter

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Chromium, går til en medfølgende side og skriver ut
med `resultType: "complete"` lik
`structuredContent.title` . Den kaller ikke en modell. `MCP browser lesson`På macOS
og/Linux bruker du `python3`, en kort bane som `/tmp/mcp10-env`og det
miljøets `bin/python`; Playwright kan kreve at systemforutsetningene for Linux installeres
`python -m playwright install --with-deps chromium`.

De innsjekkede låsefilene registrerer nøyaktige avhengighetsversjoner og hasher. Som et
alternativ til pip kan du installere uv **0.13.10** og kjøre:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Dette er leksjoner som kjøres fra kildekoden, ikke installerte Python-distribusjoner. Hvis en
pakkevert er utilgjengelig, bruker du et godkjent speil eller løser TLS-
problemet; ikke deaktiver sertifikatverifisering. Se
[oppsett av Inspector](inspector/README.md) for den valgfrie fremgangsmåten for bygging fra kildekode.

### Endre avhengigheter

Hold `pyproject.toml`, `uv.lock`, og `requirements.lock` synkronisert. Etter en
tilsiktet endring av avhengigheter bruker du den dokumenterte uv-versjonen til å regenerere
begge låsefilene fra denne katalogen:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Oppdater versjonsgrunnlaget ovenfor ved behov. Valideringsarbeidsflyten for Sample
kontrollerer at manifestet stemmer overens med `uv.lock` og at de hash-verifiserte
kravene samsvarer med en frosset eksport. Deretter tester den begge de dokumenterte installasjons-
banene i separate, rene miljøer, inkludert testene av den lokale HTTP-klient-/serveren
og standardflyten for lokale sider i nettleseragenten. Disse kontrollene
verifiserer ikke valgfri tilgang til direkte modeller, Azure-pålogging eller eksterne GitHub-endringer.

## Forstå tilkoblingen

I disse eksemplene lar oppdagelse en klient finne ut serverens identitet,
støttede versjoner og funksjoner. Klienten bruker
`Client(..., mode="2026-07-28")` etterfulgt av
`client.session.send_discover("2026-07-28")`, validerer det typede svaret
og tar det i bruk. Dette omgår den syntetiske oppdagingsbufferen som fylles av
modus med eksplisitt versjon. Den kontrollerer den annonserte versjonen og faller aldri
tilbake til `initialize`. SDK 2.3.0 håndterer versjon per forespørsel, klientfunksjoner,
og identitetsmetadata, HTTP- `Mcp-Method`/`Mcp-Name` headere, serveridentitet,
hurtigbufringshint og `resultType`. Hver HTTP-forespørsel er selvstendig;
eksemplene bruker ikke `Mcp-Session-Id`, gjenopptakbar SSE eller implisitt tilkoblingstilstand.

Testene dekker SDK-rutene for verktøy, ressurser og ledetekster. De bruker
syntetiske værdata, et midlertidig lokalt Git-arkiv, et registrert kall til
redigeringsprogrammet og simulerte leverandørsvar. De oppretter ikke GitHub-
arkiver, åpner et redigeringsprogram, distribuerer til Azure eller påløper modellkostnader.

## Koble til og distribuer trygt

Foretrekk stdio for skrivebordsverktøy. HTTP bindes bare til `127.0.0.1`; tillatelseslisten for Host/Origin
er aktivert. En skybasert agent kan ikke nå den lokale loopback-adressen din.
HTTP-serverne i laben har ingen autentisering og er ikke produksjons-
tjenester. Ikke eksponer dem via offentlige tunneler eller endre bind-adressen
til `0.0.0.0` som en snarvei.

For produksjon må du implementere TLS, MCP-autorisering med målgruppebundne token,
verktøytillatelser per bruker, en eksplisitt tillatelsesliste for opprinnelser, kvoter, tidsavbrudd
og isolerte arbeidsprosesser. Ikke videresend legitimasjon for leverandører til MCP-servere, og
ikke godta serverens/sidetekst som autoritet til å utføre endringer. Les gjennom
[MCPs sikkerhetsanbefalinger](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
før distribusjon.

## Feilsøking

- Hvis `python --version` ikke er 3.13.17, installerer du den versjonen og oppretter miljøet på nytt
  før du installerer låsefilen.
- Hvis Chromium ikke er installert, kjører du kommandoen `playwright install chromium` på nytt
  med samme `$python` tolk som du bruker til å kjøre agenten.
- Hvis port 3001 allerede er i bruk, stopper du den andre serveren før du starter den
  neste, eller angir `PORT` og oppdaterer klientens URL.
- Hvis `server/discover` får tidsavbrudd, kontrollerer du Python-versjonen, miljøet og
  serverfeilene. Kjøringen er ikke fullført før oppdagelsen er ferdig.
- En test som bruker et testobjekt viser ikke at en aktiv leverandør, GitHub-kloning
  eller skrivebordsvert fungerer. Følg de valgfrie trinnene for direkte bruk separat for hver lab.

## Neste steg

Start med [lab 1](lab1/README.md). Etter lab 4 fortsetter du til
[Modul 11: Praktiske laber for MCP-servere](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->