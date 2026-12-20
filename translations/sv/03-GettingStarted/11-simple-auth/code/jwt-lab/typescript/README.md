# Lär dig om signerade JWT-anspråk i TypeScript

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här lokala övningen signerar och verifierar en JSON Web Token (JWT) med en fast
pedagogisk hemlighet. Den startar inte en MCP-server och implementerar inte OAuth. Använd inte
hemligheten eller genererade token för riktig autentisering.

## Det här får du lära dig

Signera en JWT och granska anspråken som returneras vid verifiering.

## Förkunskaper

Använd Node.js 26.14.0 LTS och gå igenom
[lektionen om autentisering](../../../README.md) först. Installera från den här katalogen
de låsta beroendena:

```sh
npm ci
```

## Kör koden

```sh
npm run build
```

```sh
npm start
```

Utdata innehåller en genererad token och avkodade anspråk. Tiderna för utfärdande och utgång
varierar. Om verifieringen misslyckas kan du kontrollera felet som programmet skriver ut. Dela inte
riktiga inloggningsuppgifter eller token när du ber om hjälp.

## Begrepp

En JWT innehåller anspråk, till exempel ett subjekt och en utgångstid. Signaturen hjälper till att upptäcka
ändringar i dessa anspråk; att signera en token implementerar inte OAuth-inloggning.

## Kontrollera vad du har lärt dig

Bör du använda labbens fasta hemlighet för riktig autentisering? Nej. Den är
bara ett pedagogiskt värde.

## Sammanfattning

Exemplet signerar och verifierar en pedagogisk token med en delad hemlighet.

## Nästa steg

Utforska [den lokala lösningen för JWT-auktorisering](../../../solution/typescript/README.md),
som använder en genererad hemlighet och kontrollerar behörighetsomfång.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->