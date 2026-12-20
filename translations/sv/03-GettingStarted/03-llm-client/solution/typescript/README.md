# Kör det här exemplet

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här klienten använder en stor språkmodell (LLM) från en leverantör: den listar
MCP-serverns verktyg, skickar dem till modellen och anropar verktyget som modellen väljer.

## Det här får du lära dig

Skicka MCP-verktygsdefinitioner till en modell och kör det verktyg som den väljer.

## Förutsättningar

Du behöver [Node.js](https://nodejs.org/) 26.14.0 LTS och en modelldistribution i
Microsoft Foundry (Azure OpenAI). Använd en LTS-version av Node.js som stöds.
Kör kommandona nedan från den här katalogen. Anrop till leverantören kan medföra kostnader.

## -1- Installera beroendena

```bash
npm ci
```

## -2- Konfigurera Microsoft Foundry

För en offlinekontroll kör du `npm test`. Det bygger exemplet, simulerar modellens
endpoint på localhost och testar godkännande och avslag utan interaktivitet. Detta
verifierar inte en aktiv Microsoft Foundry-distribution.

Distribuera en aktiv modell, till exempel `gpt-5.1` i Microsoft Foundry och ange sedan:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

I PowerShell anger du samma värden med:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Ersätt platshållarna med dina egna värden. `AZURE_OPENAI_DEPLOYMENT` är
distributionsnamnet, som kan skilja sig från modellnamnet. Checka inte in nycklar.
Leverantören får prompten och verktygsbeskrivningarna. Använd icke-känsliga
exempel och granska leverantörens policyer för datahantering.

## -3- Bygg exemplet

```bash
npm run build
```

## -4- Kör klienten

```sh
npm run client
```

Klienten startar servern (`build/index.js`) via standardinmatning och
utdata (stdio) och avslutas när den är klar. Du bör se ett resultat som liknar:
Om modellen väljer ett verktyg granskar du dess namn och argument och anger `y` för att
godkänna det. Ett avslag eller icke-interaktiv inmatning leder till ett säkert avbrott. Modellen kan
svara utan att välja ett verktyg.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Det här exemplet skriver ut verktygsresultatet; det skickar inte tillbaka resultatet till
modellen för ett slutligt svar. Loggarna innehåller verktygsargument och resultat, så använd
icke-känsliga indata och granska loggarna innan du delar dem.

## Felsökning

Om klienten rapporterar att `AZURE_OPENAI_ENDPOINT` och
`AZURE_OPENAI_API_KEY` krävs, anger du båda i terminalen där du kör
klienten. Om distributionen inte kan hittas kontrollerar du endpointen och
`AZURE_OPENAI_DEPLOYMENT` mot din Foundry-distribution.

## Kontrollera att du förstått

Bevisar offline-testet att din Foundry-distribution fungerar? Nej. Det simulerar
modellens endpoint och kontrollerar inte molnautentisering.

## Sammanfattning

Modellen väljer ett verktyg och MCP-klienten kör det.

## Nästa steg

Fortsätt med [att använda en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->