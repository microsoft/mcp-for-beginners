# Enterprise-autentiseringslabb: TypeScript-lösning

> Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här portningen kör labbets centrala kontrakt i processen, med samma lokala utfärdare,
målgrupper och klient-ID:n som i [Python-lösningen](../python/README.md). Den
behöver inget MCP-SDK, eftersom den täcker utfärdande och kontroll av token snarare än en
MCP-transport. Varje körning genererar sina signeringsnycklar, så databasen innehåller inga
nycklar.

## Förutsättningar

- Node.js 26.14.0
- Inga molnresurser, konton eller nätverksåtkomst

## Kör den

Kör följande från den här mappen:

```powershell
npm ci
npm run build
npm test
```

Räkna med `tests 13`, `pass 13`, och `fail 0`. Om du vill skriva ut en sammanfattning utan token för varje scenario kör du
kör `npm start`.

## Vad testerna bevisar

Varje test avslutas med en granskning i `src/audit.ts`, som verifierar varje token som
utfärdats eller godkänts och avbryter om något flöde har utökat åtkomsten. Ett flöde som måste
avbrytas har inte heller något tokensvar eller något verktygsresultat.

| Kriterium | Test |
| --- | --- |
| Tre olika målgrupper i ID-JAG-utbytet, och MCP-servern avvisar ett ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| En token för klientautentiseringsuppgifter har inget användarsubjekt och kan inte anropa ett verktyg delegerat till en användare | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| En token med fel målgrupp avvisas, med en kontrolltoken med korrekt målgrupp | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Återgång till användardelegering när EMA inte annonseras | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Ett rent misslyckande när EMA krävs eller när det saknas en återgångsmöjlighet | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| En RFC 9207- `iss` avvikelse gör att klienten avbryts innan någon tokenbegäran görs | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| En nekad förnyelsetoken leder till ny auktorisering med samma omfång | `handles a declined refresh token by re-authorizing with the same scopes` |
| Ingen `offline_access` begäran när AS inte listar den | `doesn't ask for offline_access when the AS doesn't list it` |
| En förnyelse lägger aldrig till omfång | `never lets a refresh add scopes` |
| Metadata-URL:er med sökväg i SEP-2351-ordning | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Autentiseringsuppgifter nycklas efter utfärdare | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Användardelegering med PKCE, `resource`, och stegvis åtkomsthöjning | `user delegation steps up to notes:write and acts for Alice` |

Om du tar bort `iss` jämförelsen från `checkAuthorizationResponse` i
`src/client.ts`misslyckas de två RFC 9207-testerna.

## Vad den här portningen inte upprepar

Python-labbet omfattar även följande, men det gör inte den här portningen:

- MCP Python SDK:s autentiseringsleverantörer mot testfixturerna
- CIMD- och DCR-registrering efter att servern flyttats, samt DCR `application_type`
- Tabellerna över överträdelser av ID-JAG-anspråk och IdP-gruppolicy
- Ett test som skickar felaktiga `Mcp-Method` eller `Mcp-Name` huvuden. Resursservern kontrollerar dem, men inget test i den här portningen skickar en avvikelse.
  Resursservern kontrollerar dem, men inget test i den här portningen skickar en avvikelse.
- Kontroller av överensstämmelse mellan transkriptet och README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->