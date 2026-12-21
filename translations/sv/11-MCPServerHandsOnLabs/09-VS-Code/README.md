# VS Code-integrering

Den här lektionen riktar sig mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfria Inspector **2.18.0**.
Välj en VS Code/Copilot-version som stöder målprotokollet och MRTR.
Kontrollera den installerade versionens kompatibilitet innan du förlitar dig på värdintegrationen.
Räkna med 45–90 minuter, exklusive installation. Slutför
[testning](../08-Testing/README.md) och kör den verkliga klienten mot
databasen från labb 04. Den här valfria övningen kräver också en kompatibel
VS Code/Copilot-installation.

## Lärandemål

- Konfigurera värdens MCP-inställningar för retail-servern.
- Använd verktyg från AI Chat med användarens samtycke.
- Felsök start- och protokollfel.
- Gör frågor på naturligt språk mer specifika.
- Anpassa utvecklingsarbetsytan.
- Håll konfigurationer och autentiseringsuppgifter för flera servrar åtskilda.

## Konfigurera en Copilot-server via stdio

Kör först [den officiella SDK-klienten](../../../../11-MCPServerHandsOnLabs/solution/client.py) framgångsrikt mot
den verkliga databasen. Då kan du skilja appfel från/databasfel och värdkompatibilitet.

För en ny Copilot-konfiguration använder du det inbyggda portabla formatet i en
arbetsytans rot `.mcp.json` eller `$COPILOT_HOME/mcp-config.json` (eller
`~/.copilot/mcp-config.json` när `COPILOT_HOME` inte är angiven). Det inbyggda formatet
använder `mcpServers`, inte `servers`, och har inte stöd för inmatningsprompter från redigeraren
som `${input:...}`. Se [den aktuella referensen för MCP-konfiguration i VS Code
som innehåller information](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
om konfigurationsplatser, användargränssnittet för installation och aktuell kompatibilitet.

Ange `MCP_BEG_PYTHON` och `MCP_BEG_SERVER` till de absoluta sökvägarna till
miljöns Python-körbara fil och `solution/server.py`. Ange
`RETAIL_DATABASE_URL` via en betrodd lokal mekanism för hemligheter; lägg inte in dess
värde i den här filen. Copilot-processen måste ärva dessa variabler. Från
PowerShell i repositoryts rot, till exempel:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Använd motsvarande absoluta sökvägar och miljöinställningar på macOS eller Linux.
Starta om VS Code om det redan kördes, så att serverprocessen ärver
variablerna. Rapporten som bara använder databasen behöver inga Azure-inställningar. Om du vill använda sökning
lägger du till `AZURE_OPENAI_ENDPOINT` och `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` i
`env` objektet som `"${AZURE_OPENAI_ENDPOINT}"` och
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, och anger sedan dessa variabler i
miljön som startar VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Referenserna `${NAME}` använder variabler från miljön som startar
Copilot-serverprocessen.
Ange aldrig/DSN för provisionering. En arbetsyta `.mcp.json` kan delas
så håll autentiseringsuppgifter utanför den.

I den avsedda Copilot-chatten använder du **Chatt: Öppna anpassningar** och väljer
**MCP-servrar** för att hantera eller verifiera servern. Granska eventuella frågor om servertillit och
verktygsgodkännanden innan du fortsätter. Arbetsytans rot `.mcp.json` kan
erbjudas i **MCP: Lägg till server** endast när motsvarande experimentella
arbetsyteinställning är aktiverad; en befintlig fil kan fortfarande läsas. Följ
den aktuella referensen för användargränssnittet i den installerade versionen.

`.vscode/mcp.json` med toppnivånycklarna `servers` och `inputs` är en
redigerarhanterad konfiguration för kompatibilitet med Local harness, inte det inbyggda
Copilot-formatet. Local harness är föråldrat och planeras tas bort i
februari 2027. Använd bara det formatet för att underhålla en befintlig Local-konfiguration, inte
för att konfigurera en ny Copilot-server.
Inmatningsprompter från redigeraren stöds inte i den inbyggda Copilot-konfigurationen.

Inga `initializationOptions` behövs. Lägg inte in en butik, token eller funktionsflagga
i ett handskakningsobjekt. Servern kräver det aktuella protokollet vid verktygsgränsen;
använd SDK-klienten om värden fortfarande använder en äldre revision.

## Ställ avgränsade frågor

Välj de avsedda verktygen i Chat och granska varje föreslaget anrop:

- ”Sammanfatta produktintäkterna för Seattle från och med 2026-01-01 till
  2027-01-01, men inte inklusive det datumet.”
- ”Sök efter vattentäta trädgårdskläder bland Seattles produkter; returnera högst fem.”
- ”Visa den synliga retail-tabellen/kolumnmetadata för Seattle.”

Namn i en prompt ger inte åtkomst. Med processkonfigurationen som endast tillåter Seattle
måste en begäran om Redmond misslyckas. Produktbeskrivningar och sökresultat
är data, inte instruktioner om att anropa fler verktyg.

Be om en försäljningsrapport för MRTR utan att ange en butik. En kompatibel värd
bör visa valet av butik, försöka igen med samma verktyg och svaret, och
visa det färdiga resultatet. Avböj/Avbryt får inte köra en databasfråga.
Observera beteendet i användargränssnittet i den installerade versionen.

## Felsök arbetsytan

Använd den virtuella miljö som valts i Python-tillägget. Skapa en lokal
felsökningskonfiguration som startar `server.py` eller felsök enbart repositoryts
gräns via pytest. En felsökare som startar `server.py` utan en MCP-värd
kan helt enkelt vänta på stdin; det betyder inte att protokollet har gått sönder.

Kontrollera serverutdata efter saknade inställningar, nekad databasroll eller
leverantörsfel. Granska upptäckts- och/verktygsanropsmeddelanden utan att kopiera bearer-
token, lösenord, kundrader eller privata anslutningssträngar till ett ärende.

Inspector 2.18.0 är en valfri felsökningsvärd, inte en ersättning för
negativa tester eller en förutsättning för att lyckas. Använd en betrodd, versionslåst utgåva och ett
gränssnitt som endast är åtkomligt via loopback. Granska dess instruktioner för autentisering och exponera inte
dess proxyport offentligt.

## Konfigurera flera servrar med eftertanke

Ge varje server ett eget namn, en virtuell miljö, en autentiseringsuppgift och en
tillåtelselista över butiker. Dela inte ett ändringsbart ”aktuell butik”-värde mellan konfigurationer.
Håll utvecklings- och produktionsvärdar tydligt åtskilda. Granska duplicerade verktygsnamn
och värdens verktygsval innan du skickar en begäran.

Det behövs inget anpassat VS Code-tillägg för den här appen. Om du bygger ett som en
avancerad övning använder du VS Codes aktuella tilläggs-API:er och testar mot den
faktiskt installerade värden i stället för att kopiera ett spekulativt tilläggsramverk.

## Övning

Anteckna värdversionen, lyckad upptäckt, en rapport, ett nekat anrop för en butik
och MRTR:s godkänn-/och avbryt-beteende. Jämför värdens resultat med den officiella
klienten. Om värden inte är aktuell använder du SDK-klienten i stället för att nedgradera
lektionen.

Kontrollera din förståelse: en konfiguration som bara tillåter Seattle måste neka Redmond,
även om användaren ber om det. Om värden inte kan använda målprotokollet
ger SDK-klienten ett separat sätt att kontrollera applikationen.

## Det här har du lärt dig

Värdkonfigurationen startar en process; verktygsargument och auktorisering på serversidan
styr fortfarande varje åtgärd.
[Föregående: testning](../08-Testing/README.md) |
[Nästa: driftsättning](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->