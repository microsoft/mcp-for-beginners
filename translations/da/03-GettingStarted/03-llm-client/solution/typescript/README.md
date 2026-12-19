# Kør dette eksempel

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne klient bruger en stor sprogmodel (LLM) fra en udbyder: den viser
MCP-serverens værktøjer, sender dem til modellen og kalder det værktøj, som modellen vælger.

## Det lærer du

Videregiv MCP-værktøjsdefinitioner til en model, og udfør det værktøj, den vælger.

## Forudsætninger

Du skal bruge [Node.js](https://nodejs.org/) 26.14.0 LTS og en modelimplementering i
Microsoft Foundry (Azure OpenAI). Brug en understøttet Node.js LTS-version.
Kør kommandoerne nedenfor fra denne mappe. Anmodninger til udbyderen kan medføre omkostninger.

## -1- Installer afhængighederne

```bash
npm ci
```

## -2- Konfigurer Microsoft Foundry

Kør `npm test`. Det bygger eksemplet, simulerer modellens
slutpunkt på localhost og tester godkendelse og afvisning uden interaktiv brugerinput. Dette
verificerer ikke en aktiv Microsoft Foundry-implementering.

Implementér en aktiv model, f.eks. `gpt-5.1` i Microsoft Foundry, og angiv derefter:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

I PowerShell skal du angive de samme værdier med:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Erstat pladsholderne med dine egne værdier. `AZURE_OPENAI_DEPLOYMENT` er
implementeringsnavnet, som kan være forskelligt fra modellens navn. Indtjek ikke nøgler.
Udbyderen modtager prompten og værktøjsbeskrivelserne. Brug ikke-følsomme
eksempler, og gennemgå udbyderens politikker for datahåndtering.

## -3- Byg eksemplet

```bash
npm run build
```

## -4- Kør klienten

```sh
npm run client
```

Klienten starter serveren (`build/index.js`) via standardinput og
output (stdio) og afslutter, når den er færdig. Du bør se et resultat, der ligner:
Hvis modellen vælger et værktøj, skal du gennemgå dets navn og argumenter og indtaste `y` for at
godkende det. En afvisning eller ikke-interaktivt input medfører en sikker afvisning. Modellen kan
svare uden at vælge et værktøj.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Dette eksempel viser værktøjsresultatet; det sender ikke resultatet tilbage til
modellen for at få et endeligt svar. Logfiler indeholder værktøjsargumenter og resultater, så brug
ikke-følsomme input, og gennemgå logfilerne, før du deler dem.

## Fejlfinding

Hvis klienten rapporterer, at `AZURE_OPENAI_ENDPOINT` og
`AZURE_OPENAI_API_KEY` er påkrævet, skal du angive begge i terminalen, hvor du kører
klienten. Hvis implementeringen ikke kan findes, skal du kontrollere slutpunktet og
`AZURE_OPENAI_DEPLOYMENT` i forhold til din Foundry-implementering.

## Kontrollér din forståelse

Beviser offline-testen, at din Foundry-implementering fungerer? Nej. Den simulerer modellens
slutpunkt og kontrollerer ikke cloudautorisation.

## Opsummering

Modellen vælger et værktøj, og MCP-klienten udfører det.

## Næste trin

Fortsæt med [at bruge en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->