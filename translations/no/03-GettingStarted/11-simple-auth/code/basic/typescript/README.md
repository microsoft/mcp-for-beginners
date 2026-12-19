# Lokal autentisering med bearer-token

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en lokal server som er beskyttet med en bearer-legitimasjon.

## Dette lærer du

Send et opplæringstoken med en forespørsel, og se hvordan et ugyldig token blir avvist.

## Forutsetninger

Bruk Node.js 26.14.0 LTS. Dette er en lokal opplæringslegitimasjon, ikke en OAuth-
autorisasjonsserver eller en autentiseringsløsning for produksjon. Eksterne utrullinger
krever HTTPS og autorisasjonsflyten som er beskrevet i spesifikasjonen.
Gå først gjennom [leksjonen om autentisering](../../../README.md) først.

## Sett opp og kjør

Installer avhengighetene og bygg eksempelet fra denne katalogen:

```sh
npm ci
npm run build
```

Generer et tilfeldig opplæringstoken i PowerShell, og start serveren:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Kopier tokenet som vises, og oppbevar det privat. Ikke legg det inn i en commit eller del terminalutdataene.
Åpne en ny PowerShell-terminal i denne katalogen, angi
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` og kjør
`npm run client`.
Den fastlåste klienten finner serveren automatisk og kaller `get-current-time`.
Utdataene viser dette verktøyet og inneholder gjeldende UTC-tid; tiden varierer.
Serveren binder seg bare til `127.0.0.1:8000`, kontrollerer Host og Origin og validerer
bearer-legitimasjonen ved hver forespørsel. Den oppretter ikke en MCP-økt.

Endre klientens miljøverdi for å bekrefte `401 Unauthorized`. Manglende
legitimasjon og legitimasjon uten prefikset `Bearer` blir også avvist.

## Begreper

En bearer-legitimasjon gir tilgang til den som presenterer den. Oppbevar den privat.
Dette eksempelet sammenligner et lokalt token; det utsteder eller validerer ikke OAuth-tokener.

## Feilsøking

Hvis klienten ikke kan koble til, må du kontrollere at serveren fortsatt kjører, at begge
terminalene bruker samme token, og at port 8000 ikke er opptatt av en annen prosess.

## Sjekk hva du har lært

Er opplæringstokenet en OAuth-implementasjon for produksjon? Nei. Dette eksempelet
bruker en lokal bearer-legitimasjon og implementerer ikke en autorisasjonsserver.

## Sammendrag

Klienten sender et lokalt opplæringstoken med hver forespørsel til serveren.

## Neste steg

Fortsett med [autentiseringsløsningen](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->