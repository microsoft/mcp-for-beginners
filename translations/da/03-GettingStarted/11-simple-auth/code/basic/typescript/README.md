# Lokal bearer-autentificering

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en lokal server, der er beskyttet med et bearer-token.

## Det lærer du

Send et undervisningstoken med en anmodning, og se en ugyldig token blive afvist.

## Forudsætninger

Brug Node.js 26.14.0 LTS. Dette er en lokal undervisningslegitimationsoplysning, ikke en OAuth
autorisationsserver eller et produktionsklart autentificeringsdesign. Fjerninstallationer
kræver HTTPS og specifikationens autorisationsflow.
Gennemgå [lektionen om autentificering](../../../README.md) først.

## Opsætning og kørsel

Fra denne mappe skal du installere afhængighederne og bygge eksemplet:

```sh
npm ci
npm run build
```

Generér et tilfældigt undervisningstoken i PowerShell, og start serveren:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Kopiér det viste token, og opbevar det privat; commit det ikke, og del ikke terminaloutput.
I en anden PowerShell-terminal i denne mappe skal du indstille
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` og køre
`npm run client`.
Den fastlåste klient finder serveren og kalder `get-current-time`.
Outputtet viser dette værktøj og inkluderer det aktuelle UTC-tidspunkt; tidspunktet varierer.
Serveren lytter kun på `127.0.0.1:8000`, kontrollerer Host og Origin og validerer
bearer-tokenet for hver anmodning. Den opretter ikke en MCP-session.

Skift klientens miljøvariabel for at kontrollere `401 Unauthorized`.
Manglende `Bearer` legitimationsoplysninger og legitimationsoplysninger uden præfikset afvises også.

## Begreber

Et bearer-token giver adgang til alle, der præsenterer det. Hold det privat.
Dette eksempel sammenligner et lokalt token; det udsteder eller validerer ikke OAuth-tokens.

## Fejlfinding

Hvis klienten ikke kan oprette forbindelse, skal du kontrollere, at serveren stadig kører, at begge
terminaler bruger samme token, og at port 8000 ikke er optaget af en anden proces.

## Tjek din forståelse

Er undervisningstokenet en OAuth-implementering til produktion? Nej. Dette eksempel
bruger et lokalt bearer-token og implementerer ikke en autorisationsserver.

## Opsummering

Klienten sender et lokalt undervisningstoken til serveren med hver anmodning.

## Næste skridt

Fortsæt med [autentificeringsløsningen](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->