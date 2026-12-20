# Lokal bearer-tokenautentisering

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en lokal server som skyddas av en bearer-token.

## Vad du lär dig

Skicka en övningstoken med en begäran och se hur en ogiltig token avvisas.

## Förkunskaper

Använd Node.js 26.14.0 LTS. Detta är en lokal autentiseringsuppgift för undervisning, inte en OAuth
auktoriseringsserver eller en autentiseringslösning för produktion. Fjärrdistributioner
kräver HTTPS och specifikationens auktoriseringsflöde.
Gå igenom [lektionen om autentisering](../../../README.md) först.

## Konfigurera och kör

Installera beroendena och bygg exemplet från den här katalogen:

```sh
npm ci
npm run build
```

Generera en slumpmässig övningstoken i PowerShell och starta servern:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Kopiera den visade tokenen och håll den privat. Checka inte in den och dela inte terminalutdata.
I en andra PowerShell-terminal i den här katalogen anger du
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` och kör
`npm run client`.
Den fastlåsta klienten hittar servern och anropar `get-current-time`.
Utdata listar verktyget och innehåller aktuell UTC-tid; tiden varierar.
Servern binder endast till `127.0.0.1:8000`, kontrollerar Host och Origin och validerar
bearer-autentiseringsuppgiften vid varje begäran. Den skapar ingen MCP-session.

Ändra klientens miljövärde för att verifiera `401 Unauthorized`. Autentiseringsuppgifter som saknas
och autentiseringsuppgifter utan prefixet `Bearer` avvisas också.

## Begrepp

En bearer-autentiseringsuppgift ger åtkomst åt den som presenterar den. Håll den privat.
Det här exemplet jämför en lokal token; det utfärdar eller validerar inte OAuth-token.

## Felsökning

Om klienten inte kan ansluta kontrollerar du att servern fortfarande körs, att båda
terminalerna använder samma token och att port 8000 inte används av en annan process.

## Kontrollera att du förstått

Är övningstokenen en OAuth-implementation för produktion? Nej. Det här exemplet
använder en lokal bearer-token och implementerar ingen auktoriseringsserver.

## Sammanfattning

Klienten skickar en lokal övningstoken med varje begäran till servern.

## Nästa steg

Fortsätt med [autentiseringslösningen](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->