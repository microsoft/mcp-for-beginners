# Lab 4: Automatiser en GitHub- og VS Code-arbeidsflyt

Bygg MCP-verktøy som kloner et uttrykkelig autorisert GitHub-repository og åpner
den resulterende mappen i VS Code med MCP SDK **2.3.0**.
Denne leksjonen tar sikte på [MCP-spesifikasjon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivå:** Middels. **Tid:** 45–90 minutter, oppsett, nedlastinger
og klargjøring av skytjenester ikke medregnet.

## Læringsmål

- Skill modellens intensjon fra operatørens autorisasjon.
- Begrens tilgang til filsystem og prosesser før du legger til verktøy i en agent.
- Returner typede resultater og eksplisitte kjørefeil.
- Test verktøy som utfører sideeffekter, via ekte MCP-ruter med isolerte testdata.
- Skill mellom lokal undervisningskode og en autentisert produksjonstjeneste.

## Forutsetninger

Fullfør [Lab 1–3](../README.md#learning-path). Installer CPython **3.13.17**
og Git. For å starte redigeringsprogrammet kreves også VS Code eller VS Code
Insiders og uttrykkelig godkjenning fra operatøren. Feilsøkingen bruker den valgfrie debugpy
**1.8.22** og [Inspector **2.18.0**](../inspector/README.md).
Det kreves ikke noe modellabonnement for testene.

## Utform verktøyene

Les [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Den tilbyr
`git_clone_repo` og `open_in_vscode`; det kopierte værverktøyet er fjernet.
Verktøyene returnerer Pydantic-modeller slik at klienter får maskinlesbare resultater.

Operatøren (personen som kjører serveren) konfigurerer en dedikert, eksisterende
`MCP_WORKSPACE`. En tillatelsesliste er et uttrykkelig sett med tillatte verdier.
Hver forespurte mappe må ligge strengt innenfor denne når stien løses. Kloning krever i tillegg
en nøyaktig HTTPS-URL til GitHub i `MCP_ALLOWED_REPOSITORIES`.
Mål som allerede finnes, avvises. Git-prosessen går ikke rekursivt inn i undermoduler
og har en begrenset tidsavbruddsgrense. Ingen shell brukes.

Åpning av et prosjekt er en separat sideeffekt. Krev `MCP_ALLOW_EDITOR=1`
og et klarert, opprinnelig kjørbart program i `MCP_VSCODE_EXE` eller
`MCP_VSCODE_INSIDERS_EXE`. Verktøyene gjør ikke en sti oppgitt av modellen om til
en shell-kommando og baserer seg ikke på filtilknytninger i Windows.

En merknad som `destructiveHint: false` er beskrivende metadata, ikke
en autorisasjonstillatelse. En autentisert utrulling trenger fortsatt tillatelser per bruker
og en bekreftelsesflyt før kloning eller oppstart av et redigeringsprogram.

## Kjør eksempelet

Følg [eksempelets nøyaktige oppsett og kommandoer](code/github_mcp_server/README.md).
Som standard fungerer oppdagelse, men begge verktøyene nekter å utføre sideeffekter. Behold denne
standardinnstillingen mens du utforsker skjemaer og feilsvar i Inspector.
Prøv `git_clone_repo` med en HTTPS-URL til GitHub og en ny relativ mappe
uten å konfigurere en tillatelsesliste. Forvent en feilmelding om at repositoryet ikke finnes
i `MCP_ALLOWED_REPOSITORIES`; kloningen skal ikke starte.

For Agent Builder for skrivebordet eller Copilot-agentmodus legger du til det lokale
Streamable HTTP-endepunktet manuelt, eller konfigurerer stdio-prosessen. Bruk bare en vertsversjon
som støtter målprotokollen, og godkjenn bare de tiltenkte verktøyene.
Velg en tilgjengelig modell i kontoen din; ikke baser deg på et modellnavn fra
den gamle workshopen.

Når operatøren har konfigurert arbeidsområdet, repository-tillatelseslisten og redigeringsprogrammet,
kan du bruke denne eksempelprompten:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Verktøyprompter erstatter ikke bekreftelse håndhevet av verten. Ikke oppgi
påloggingsinformasjon eller kjør denne prompten mot et ekte repository under automatisert
validering.

## Test uten eksterne endringer

Fra [valideringsmiljøet i modulroten](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git-testen oppretter og kloner et midlertidig lokalt repository. Den erstatter bare
den eksterne GitHub-kilden, slik at faktisk Git- og filsystematferd kjøres
i testoppsettet. Redigeringstestene fanger opp det nøyaktige opprinnelige prosesskallet
uten å åpne et program. Gjentatte mål, ugyldige URL-er, stier utenfor tillatt område,
tillatelser og tidsavbrudd gir eksplisitte feil via MCP.

Disse testene beviser ikke at kloning fra GitHub eller et grafisk skrivebordsgrensesnitt fungerer i praksis. Kjør slike
kontroller bare med separat tillatelse i en dedikert mappe. Se
[produksjonsgrensene](../README.md#connect-and-deploy-safely) før du ruller ut
en tjeneste som starter prosesser.

## Kontroller og feilsøk

Hvorfor er ikke eksempelprompten tilstrekkelig autorisasjon? Modellen kan be om
et verktøy, men serveren håndhever arbeidsområdet, URL-tillatelseslisten og redigeringsprogrammet
som er valgt; en produksjonsvert trenger også brukerspesifikk bekreftelse. Hvis et kall
avvises etter godkjenning, kontrollerer du den nøyaktige URL-en, det eksisterende arbeidsområdet og
den relative mappen ved hjelp av [instruksjonene for eksempelet](code/github_mcp_server/README.md#troubleshooting).

## Resultater fra workshopen

Du har øvd på modellvalg, moderne verktøyoppdagelse, nettleserautomatisering,
typede værfunksjoner og arbeidsflytverktøy som tar hensyn til autorisasjon.
Forrige: [Lab 3: Bygg og feilsøk en værserver](../lab3/README.md).
Fortsett til
[Modul 11](../../11-MCPServerHandsOnLabs/README.md), eller gå tilbake til oversikten over
[Modul 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->