# Byg MCP-arbejdsgange med Microsoft Foundry Toolkit

Forrige lektion i læringsforløbet: [Modul 07: Erfaringer fra tidlig ibrugtagning](../07-LessonsfromEarlyAdoption/README.md).
Anvend MCP-begreberne på en browseragent, en vejrserver og en
autoriseret Git/redigeringsarbejdsgang.
Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er en **mellemliggende** udvidelse af begynderforløbet. Gennemfør først
de tidligere lektioner om MCP-klienter, servere og værktøjer. Hvert laboratorieforløb tager
**45–90 minutter**, uden softwareopsætning, downloads og eventuel klargøring af
cloudressourcer. Laboratorieforløbene bygger oven på hinanden; Inspector-siden er en
valgfri reference, der bruges i laboratorieforløb 2–4.

En **agent** er et program, der bruger en model og værktøjer til at udføre en
opgave. Værten **kører agenten, en MCP-** klient **forbinder den med en** server
**og serveren stiller funktioner såsom værktøjer til rådighed. Et værktøj udfører**, en handling; en ressource leverer data; en prompt angiver en genanvendelig besked
skabelon. En
udrulning **er den navngivne instans af en model hos din udbyder.** For eksempel er Python-agenten i browserlaboratoriet værten,
er `mcp.Client` klienten, og browseradapteren er serveren.
stdio
**forbinder en lokal klient og server via standardinput og standardoutput.** Streamable HTTP bruger i stedet HTTP-anmodninger;
er den aktuelle `127.0.0.1` computers loopback-adresse, ikke en offentlig netværksadresse.
Læringsforløb

## Laboratorieforløb

| Det lærer du | Eksempel, der kan køres | 1: Udforsk modeller og agenter |
| --- | --- | --- |
| [Sammenlign udrulninger, udform prompter, og identificer værten](lab1/README.md) | klient/grænsen mellem server/Ingen MCP-server i denne øvelse, der kun bruger brugergrænsefladen | 2: Forbind en browseragent |
| [Find værktøjer, automatiser Chromium, og oversæt værktøjskald til en modeludbyder](lab2/README.md) | Browseradapter og agent | [3: Byg en vejrserver](lab2/code/README.md) |
| [Udgiv typede værktøjer, ressourcer og prompter; fejlfind stdio og HTTP](lab3/README.md) | Vejreksempel | [4: Automatiser en udviklingsarbejdsgang](lab3/code/weather_mcp/README.md) |
| [Godkend kloning fra GitHub og start af editor; test uden eksterne ændringer](lab4/README.md) | Git | [editoreksempel/Den oprindelige](lab4/code/github_mcp_server/README.md) |

workshopvideo [og skærmbilleder](https://youtu.be/r34Csn3rkeQ) er ældre end denne migrering. Brug den indcheckede kode og kommandoer i stedet for
at genskabe gamle Toolkit-skabelonfiler.
Versioner og forudsætninger

## Det reproducerbare grundlag er CPython

MCP Python SDK **3.13.17**, OpenAI Python SDK **2.3.0**,
Playwright **3.65.0**, debugpy **1.65.2**, pytest **1.8.22**,
og valgfrit Inspector **9.2.0**, med Node.js **2.18.0** 26.14.0 LTS **Modeludbyderens og browserbibliotekets fastlåste versioner er testede, tilgængelige versioner,**.
ikke påstande om, at det er de nyeste offentliggjorte pakker.
Installer først Python og Git. Til de visuelle øvelser skal du installere VS Code,

Python- og Python Debugger-udvidelserne samt
Microsoft Foundry Toolkit
[GitHub Copilot er valgfrit. Der kræves ingen Azure-ressource eller legitimationsoplysninger til](https://github.com/microsoft/foundry-dev-tools).
standardforløbene for browser
og vejr eller til automatiserede tests./Microsoft Foundry

**er det aktuelle produktnavn. Etiketter i Toolkit-brugergrænsefladen og** tilgængeligheden hos udbydere afhænger af udvidelsens version og kontoen. Et model-
udrulningsnavn hører til din ressource; erstat det ikke med et modelnavn fra
et gammelt skærmbillede. Den valgfrie agent bruger
Azure OpenAI i Microsoft Foundry Models' v1-API
[på](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
, ikke det udfasede GitHub Models-slutpunkt eller en dateret forhåndsvisnings-API. `/openai/v1/`Installer og test hele modulet

## Kør disse PowerShell-kommandoer fra denne mappe. En kort sti til det virtuelle miljø

undgår Windows' gamle grænse for maksimal stilængde i
afhængigheden. `pywin32` Brug et nyt miljø i stedet for at genbruge en anden projekts fortolker.
Forvent et testantal større end nul og ingen fejl. Agentens standardkørsel starter

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Chromium, navigerer til en medfølgende side og udskriver
med `resultType: "complete"` lig med
`structuredContent.title` . Den kalder ikke en model. `MCP browser lesson`På macOS
og Linux skal du bruge/, en kort sti såsom `python3`og det pågældende `/tmp/mcp10-env`miljøs
; Playwrights systemforudsætninger på Linux kan kræve `bin/python`De indcheckede låsefiler registrerer præcise afhængighedsversioner og hasher. Som
`python -m playwright install --with-deps chromium`.

alternativ til pip kan du installere uv
og køre: **0.13.10** Dette er lektioner, der køres direkte fra kilden, ikke installerede Python-distributioner. Hvis en

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

pakkevært ikke er tilgængelig, skal du bruge et godkendt spejl eller løse TLS-
problemet; deaktiver ikke certifikatbekræftelse. Se
opsætning af Inspector
[for den valgfrie metode til at bygge fra kildekoden.](inspector/README.md) Ændring af afhængigheder

### Hold

, og `pyproject.toml`, `uv.lock`synkroniseret. Efter en `requirements.lock` bevidst ændring af afhængigheder skal du bruge den dokumenterede uv-version til at genskabe
begge låsefiler fra denne mappe:
Opdater versionsgrundlaget ovenfor efter behov. Valideringsarbejdsgangen for Sample

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

kontrollerer, at manifestet stemmer overens med
og at de hashkontrollerede `uv.lock` krav stemmer overens med en fastfrosset eksport. Derefter testes begge dokumenterede installations-
metoder i separate, rene miljøer, herunder de lokale HTTP-klient-
server/tests og browseragentens standardforløb med en lokal side. Disse kontroller
verificerer ikke valgfri adgang til en live-model, Azure-logon eller eksterne GitHub-ændringer.
Forstå forbindelsen

## I disse eksempler gør opdagelse det muligt for en klient at lære serverens identitet,

understøttede versioner og funktioner at kende. Klienten bruger
efterfulgt af
`Client(..., mode="2026-07-28")` , validerer det typede svar
`client.session.send_discover("2026-07-28")`og tager det i brug. Dette omgår den syntetiske opdagelsescache, der udfyldes af
tilstand med eksplicit version. Den kontrollerer den annoncerede version og falder aldrig
tilbage til
. SDK 2.3.0 håndterer versionsoplysninger pr. anmodning, klientfunktioner, `initialize`og identitetsmetadata, HTTP-
headere, serveridentitet, `Mcp-Method`/`Mcp-Name` cachesignaler og
. Hver HTTP-anmodning er selvstændig; `resultType`eksemplerne bruger ikke
, genoptagelig SSE eller implicit forbindelsestilstand. `Mcp-Session-Id`Testene afprøver SDK-ruter for værktøjer, ressourcer og prompter. De bruger

syntetiske vejrdata, et midlertidigt lokalt Git-lager, et registreret editor-
kald og simulerede udbydersvar. De opretter ikke GitHub-
lagre, åbner ikke en editor, udruller ikke til Azure og medfører ikke modelomkostninger.
Opret forbindelse og udrul sikkert

## Foretræk stdio til skrivebordsværktøjer. HTTP lytter kun på

; dens Host- `127.0.0.1`og Origin-/tilladelsesliste er aktiveret. En cloudhostet agent kan ikke nå din lokale loopback-
adresse. Laboratorieforløbenes HTTP-servere har ingen godkendelse og er ikke produktions-
tjenester. Eksponér dem ikke gennem offentlige tunneler, og ændr ikke bindingsadressen
til
som en genvej. `0.0.0.0` Implementér TLS, MCP-godkendelse med tokens bundet til en målgruppe,

værktøjstilladelser pr. bruger, en eksplicit tilladelsesliste for oprindelser, kvoter, tidsgrænser
og isolerede arbejdere i produktion. Videresend ikke udbyderens legitimationsoplysninger til MCP-servere, og
accepter ikke server-
sidetekst som autoritet til at udføre ændringer. Gennemgå/MCP's bedste sikkerhedspraksis
[før udrulning.](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
Fejlfinding

## Hvis

- ikke er 3.13.17, skal du installere den version og genskabe `python --version` miljøet, før du installerer låsefilen.
  Hvis Chromium ikke er installeret, skal du køre
- kommandoen igen `playwright install chromium` med den samme
  fortolker, som du bruger til at køre agenten. `$python` Hvis port 3001 allerede er i brug, skal du stoppe den anden server, før du starter den
- næste, eller angive
  og opdatere klientens URL. `PORT` Hvis
- får timeout, skal du kontrollere Python-versionen, miljøet og `server/discover` serverfejlene. Kørselen er ikke fuldført, før opdagelsen er færdig.
  En test, der bruger en fixture, beviser ikke, at en live-udbyder, GitHub-kloning
- eller skrivebordsvært fungerer. Følg hvert laboratorieforløbs valgfrie live-trin separat.
  Næste trin

## Begynd med

laboratorieforløb 1 [. Fortsæt til](lab1/README.md)Modul 11: Praktiske laboratorieforløb med MCP-servere
[.](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->