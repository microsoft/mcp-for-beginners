# Lokal JWT-auktorisering

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en lokal server som kontrollerar en signerad övningstoken och dess behörighet.

## Det här får du lära dig

Generera en token, anropa ett skyddat verktyg och utforska en avvisad behörighet.

## Förkunskaper

Använd Node.js 26.14.0 LTS. Den här lokala HS256-övningen lär ut tokenvalidering och
behörighetskontroller, inte OAuth för produktionsbruk. Exponera den inte offentligt och återanvänd inte dess
övningstoken.
Gå igenom [lektionen om autentisering](../../README.md) först.

## Konfigurera och kör

Installera beroenden och bygg från den här katalogen:

```sh
npm ci
npm run build
```

Generera en signeringshemlighet i PowerShell och skapa sedan en kortlivad token:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generatorn lagrar token i den ignorerade `.env.token` filen utan att
skriva ut den eller ändra `.env`. Om du genererar en ny token ersätts `.env.token`.
Dela inte token och checka inte in filen. Begränsa åtkomsten till filen med hjälp av
operativsystemets behörigheter. Token upphör att gälla efter en timme.
På POSIX-system ställer generatorn in behörigheter enbart för ägaren innan den skriver,
även när en befintlig fil ersätts. I Windows konfigurerar du filens ACL
själv; POSIX-behörighetsbitar ger inget skydd för Windows ACL.
Öppna en andra terminal i den här katalogen och kör `npm run client`. Klienten läser
den här token och låser fast `2026-07-28`;
servern verifierar HS256, utgångstid, utfärdare, målgrupp, användare och `User.Read` behörighet
vid varje begäran. Ange samma `JWT_SECRET` när du startar om servern.

Servern binder till `127.0.0.1:8000/mcp`, avvisar otillförlitliga Host-/och Origin-värden
och behåller inte sessionstransporter. `process-files` får sin fillista
uttryckligen i stället för att spara dolt tillstånd per session. Klienten
rapporterar `Files processed: 3`: exemplet räknar de angivna namnen; det
läser inte filerna. I `src/server.ts`ändrar du den obligatoriska behörigheten från `User.Read`
till `User.Write`, bygger om och startar om för att se en `403`. Återställ den ursprungliga
behörigheten och bygg om när du är klar.

## Begrepp

En JSON-webbtoken (JWT) innehåller anspråk som utfärdare och målgrupp.
HS256 signerar token med en delad hemlighet; en behörighet anger en tillåtelse.
Den här lokala övningen är inte en OAuth-auktoriseringsserver.

## Felsökning

Om klienten eller tokenkontrollskriptet rapporterar `Run npm run generate first`,
kör `npm run generate` från den här katalogen för att skapa `.env.token`och försök sedan igen.

Om klienten får `401`genererar du en ny token med samma `JWT_SECRET`
som den körande servern använder. Kontrollera att servern körs om anslutningen
nekas.

## Kör regressionstesterna

Kör `npm test` från den här katalogen för regressionstesterna för token-generering och tokenfiler.
Den gemensamma JavaScript-valideringssviten kör också de här testerna.
Testet av POSIX-behörigheter hoppas över i Windows och validerar inte Windows-ACL:er.

## Kontrollera vad du har lärt dig

Ger en giltig signatur ensam åtkomst? Nej. Servern kontrollerar också
tokenanspråken och den obligatoriska behörigheten.

## Sammanfattning

Servern kontrollerar tokens signatur, anspråk och obligatoriska behörighet.

## Nästa steg

Fortsätt till [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->