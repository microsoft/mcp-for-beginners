# Lab 2: Forbind en browseragent til moderne MCP-værktøjer

Byg en browserautomatiseringsagent, der finder værktøjer og navigerer på en side med
Playwright og eventuelt sender værktøjsresultater til en Microsoft Foundry-model.
Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau:** Mellemniveau. **Tid:** 45–90 minutter, eksklusive opsætning, downloads,
og klargøring af cloudressourcer.

## Læringsmål

- Skelne mellem agentværten, MCP-klienten, serveren og modeludbyderens API.
- Undersøge serverfunktioner uden det ældre initialiseringshåndtryk.
- Navigere på en side og udtrække synligt indhold med en ægte headless-browser.
- Konvertere typede MCP-værktøjsskemaer og resultater til meddelelser for modeludbyderen.
- Begrænse tilladelser, omkostninger og værktøjskaldsløkker.

## Forudsætninger

Gennemfør [Lab 1](../lab1/README.md), og installer derefter CPython **3.13.17**.
Eksemplet fastlåser MCP SDK til version **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
og den valgfrie debugpy **1.8.22**. Installationskommandoer, begge transporttyper og tests
findes i det [kørbare eksempel](code/README.md).

## Sådan fungerer browserværktøjet

Den [browserserver](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) bruger Python SDK'et og indpakker
Playwrights Chromium-API. Playwright styrer en browser fra Python. Serverens
eneste værktøj, `inspect_lesson_page`, indlæser en medfølgende side
via Playwrights request interception; alle andre browseranmodninger
afbrydes. Der kræves ingen konto, scraping af websteder, filupload eller ændring af et rigtigt websted.
Dette er en bevidst begrænset browseradapter, ikke en erstatning
for alle værktøjer i det eksterne Playwright MCP-projekt.

## Kør og undersøg agenten

1. Følg [eksempelopsætningen](code/README.md#install-and-run) og kør `agent.py`
   uden `--model`.
2. Find `MCP 2026-07-28` og `"resultType": "complete"` i outputtet.
   Det strukturerede resultat har titlen `MCP browser lesson` og tre
   overskrifter: `Browser automation with MCP`, `Discover`, og `Inspect`.
3. Sammenlign den returnerede tekst med [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Rediger
   teksten i din lokale kopi, kør agenten igen, og se det ændrede output.
   Gendan den oprindelige tekst bagefter.

Åbn [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Forbindelsen fastlåser
`mode="2026-07-28"` og sender `client.session.send_discover("2026-07-28")`
eksplicit, validerer derefter og tager svaret i brug. Et cachelagret eller syntetisk
opdagelsesresultat er ikke tilstrækkeligt bevis på et serversvar.
SDK'et mærker hver anmodning med protokolversionen og klientfunktionerne;
der er intet initialiseringshåndtryk eller nogen implicit protokolsession.

Modelintegrationen angiver værktøjer, sender hvert `input_schema` til udbyderen,
registrerer assistentens værktøjskalds-id'er, kalder det valgte værktøj og returnerer derefter det
fuldstændige strukturerede resultat i en tilsvarende værktøjsmeddelelse. Ukendte værktøjer og
fejlformaterede argumenter afvises eksplicit. Otte modelrunder begrænser løkken.

## Tilslut en model eller visuel vært

Den [valgfrie modelsti](code/README.md#optional-microsoft-foundry-inference)
bruger Azure OpenAI i Microsoft Foundry Models' `/openai/v1/` API. Angiv dit
eget deploymentnavn via `AZURE_OPENAI_DEPLOYMENT`. Kørsel med `--model`
tilvælger inferensomkostninger; standardkørslen gør ikke.

Start `browser_server.py http` på et skrivebord visuelt værtsprogram, og tilføj en brugerdefineret
Streamable HTTP-server på `http://127.0.0.1:3001/mcp`. Brug
[Inspector 2.18.0](../inspector/README.md) eller en Toolkit-version, der understøtter
den aktuelle protokol. Vælg ikke alle værktøjer fra et eksternt katalog blot
for at få en forbindelse til at virke. Bekræft opdagelsen, og aktivér kun det værktøj, der er nødvendigt
til denne øvelse.

Hvis værten stadig sender `initialize`, beviser det ikke denne labs aktuelle
protokolsti. Brug den fastlåste Python-klient i stedet for at nedgradere uden at sige det.
Fjernagenter, der hostes i Foundry, kan ikke få adgang til dette loopback-endpoint.

## Test og reflektér

Brug fra modulmappen [den komplette testkommando](../README.md#install-and-test-the-complete-module).
Browsertesten kører ægte Chromium med den medfølgende fixture; udbydertestene
bruger det faktiske OpenAI SDK med typede HTTP-svar og ægte MCP-værktøjsrouting.
Der bruges ingen cloud-legitimationsoplysninger.

Forklar, hvilken grænse der forhindrer sideindhold i at blive til instruktioner,
hvorfor dette værktøj ikke har en vilkårlig URL-parameter, og hvordan
`resultType`/`structuredContent` felterne adskiller sig fra udbyderens chatmeddelelser.

**Kontrol:** Modellen modtager sidetekst som ikke-betroede værktøjsdata, mens
serveren begrænser navigationen til sin medfølgende side. MCP-resultatet beskriver
værktøjskaldet; udbydermeddelelserne bærer samtalen og værktøjssvaret.
Modelinstruktioner alene udgør ikke en håndhævelsesgrænse.

Hvis Chromium mangler, skal du køre browserinstallationskommandoen igen i eksempel-
miljøet. Se
[fejlfinding for eksemplet](code/README.md#troubleshooting).

Du har fundet en server og undersøgt en afgrænset side. Gå tilbage til
den [forrige lektion: Lab 1](../lab1/README.md), eller fortsæt til
[Lab 3: Byg og fejlfind en vejrserver](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->