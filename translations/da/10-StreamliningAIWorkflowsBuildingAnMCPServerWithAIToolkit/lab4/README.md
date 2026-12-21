# Lab 4: Automatisér et GitHub- og VS Code-arbejdsforløb

Byg MCP-værktøjer, der kloner et udtrykkeligt godkendt GitHub-arkiv og åbner
den resulterende mappe i VS Code med MCP SDK **2.3.0**.
Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau:** Mellemliggende. **Tid:** 45–90 minutter, eksklusive opsætning, downloads,
og klargøring af cloudressourcer.

## Læringsmål

- Skeln mellem modellens hensigt og operatørens autorisation.
- Begræns adgang til filsystem og processer, før du føjer værktøjer til en agent.
- Returnér typede resultater og eksplicitte udførelsesfejl.
- Test værktøjer med sideeffekter via reelle MCP-ruter med isolerede testdata.
- Skeln mellem lokal undervisningskode og en godkendt produktionsservice.

## Forudsætninger

Gennemfør [Lab 1-3](../README.md#learning-path). Installér CPython **3.13.17**
og Git. Start af editoren kræver desuden VS Code eller VS Code
Insiders og udtrykkelig godkendelse fra operatøren. Fejlfinding bruger valgfrit debugpy
**1.8.22** og [Inspector **2.18.0**](../inspector/README.md).
Der kræves ikke et modelabonnement til testene.

## Design værktøjerne

Læs [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Den indeholder
`git_clone_repo` og `open_in_vscode`; vejrværktøjet, der blev kopieret, er fjernet.
Værktøjerne returnerer Pydantic-modeller, så klienter modtager maskinlæsbare resultater.

Operatøren (den person, der kører serveren) konfigurerer et eksisterende, dedikeret
`MCP_WORKSPACE`. En tilladelsesliste er et eksplicit sæt tilladte værdier.
Hver anmodet mappe skal ligge strengt inden for den. Kloning kræver desuden
en nøjagtig HTTPS-GitHub-URL i `MCP_ALLOWED_REPOSITORIES`.
Eksisterende mål afvises. Git-processen går ikke rekursivt ind i undermoduler
og har en begrænset timeout. Der bruges ikke en shell.

Åbning af et projekt er en separat sideeffekt. Kræv `MCP_ALLOW_EDITOR=1`
og en betroet indbygget eksekverbar fil i `MCP_VSCODE_EXE` eller
`MCP_VSCODE_INSIDERS_EXE`. Værktøjerne omdanner ikke en modelangivet sti til
en shell-kommando og er ikke afhængige af Windows-filtilknytninger.

En annotation som `destructiveHint: false` er beskrivende metadata, ikke
en autorisationstilladelse. En godkendt implementering kræver stadig brugerspecifikke
tilladelser og et bekræftelsesforløb før kloning eller start af en editor.

## Kør eksemplet

Følg [eksemplets præcise opsætning og kommandoer](code/github_mcp_server/README.md).
Som standard fungerer opdagelse, men begge værktøjer afviser sideeffekter. Behold denne
standard, mens du undersøger skemaer og fejlresultater i Inspector.
Prøv `git_clone_repo` med en HTTPS-GitHub-URL og en ny relativ mappe
uden at konfigurere en tilladelsesliste. Forvent en fejl om, at arkivet ikke er
i `MCP_ALLOWED_REPOSITORIES`; kloningen bør ikke starte.

I desktopversionen af Agent Builder eller i Copilot-agenttilstand skal du manuelt tilføje det lokale
Streamable HTTP-slutpunkt eller konfigurere stdio-processen. Brug kun en værtsversion,
der understøtter målprotokollen, og godkend kun de tilsigtede værktøjer.
Vælg en tilgængelig model på din konto; vær ikke afhængig af et modelnavn fra
den gamle workshop.

Når operatøren har konfigureret arbejdsområdet, arkivets tilladelsesliste og editoren,
er en eksempelprompt:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Værktøjsprompter erstatter ikke bekræftelse, der håndhæves af værten. Angiv ikke
legitimationsoplysninger, og kør ikke denne prompt mod et rigtigt arkiv under automatiseret
validering.

## Test uden eksterne ændringer

Fra [valideringsmiljøet ved modulets rod](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git-testen opretter og kloner et midlertidigt lokalt arkiv. Den erstatter kun
den eksterne GitHub-kilde, så faktisk Git- og filsystemadfærd afprøves i
testdataene. Editortesten registrerer det nøjagtige kald af den indbyggede proces
uden at åbne et program. Tilfælde med gentagne mål, ugyldig URL, stioverskridelse,
manglende tilladelser og timeout returnerer eksplicitte fejl via MCP.

Disse tests beviser ikke, at en reel GitHub-kloning eller desktop-GUI fungerer. Kør sådanne
kontroller kun med separat tilladelse i en dedikeret mappe. Se
[produktionsgrænsen](../README.md#connect-and-deploy-safely) før du udruller
en tjeneste, der starter processer.

## Kontrollér og fejlfind

Hvorfor er eksempelprompten ikke tilstrækkelig autorisation? Modellen kan anmode om
et værktøj, men serveren håndhæver arbejdsområdet, URL-tilladelseslisten og editorvalget;
en produktionsvært kræver også brugerspecifik bekræftelse. Hvis et kald
afvises efter godkendelse, skal du kontrollere den nøjagtige URL, det eksisterende arbejdsområde og
den relative mappe ved hjælp af [instruktionerne til eksemplet](code/github_mcp_server/README.md#troubleshooting).

## Resultater fra workshoppen

Du har øvet modelvalg, moderne værktøjsopdagelse, browserautomatisering,
typede vejrfunktioner og autorisationsbevidste arbejdsforløbsværktøjer.
Forrige: [Lab 3: Byg og fejlfind en vejrserver](../lab3/README.md).
Fortsæt til
[Modul 11](../../11-MCPServerHandsOnLabs/README.md), eller gå tilbage til oversigten over
[Modul 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->