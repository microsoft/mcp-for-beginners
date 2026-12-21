# Lokal JWT-godkendelse

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en lokal server, der kontrollerer et signeret undervisningstoken og dets scope.

## Det lærer du

Generér et token, kald et beskyttet værktøj, og undersøg et afvist scope.

## Forudsætninger

Brug Node.js 26.14.0 LTS. Denne lokale HS256-øvelse lærer dig validering af tokens og
kontrol af scopes, ikke produktions-OAuth. Eksponér den ikke offentligt, og genbrug ikke dens
undervisningstokens.
Gennemgå [lektionen om godkendelse](../../README.md) først.

## Opsætning og kørsel

Installér afhængighederne, og byg projektet fra denne mappe:

```sh
npm ci
npm run build
```

Generér en signeringshemmelighed i PowerShell og derefter et kortlivet token:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generatoren gemmer tokenet i den ignorerede `.env.token` fil uden
at udskrive det eller ændre `.env`. Generering af et nyt token erstatter `.env.token`.
Del ikke tokenet, og commit ikke filen. Begræns adgangen til filen ved hjælp af
operativsystemets tilladelser. Tokenet udløber efter en time.
På POSIX-systemer indstiller generatoren tilladelserne, så kun ejeren har adgang, før den skriver,
også når en eksisterende fil erstattes. På Windows skal du selv konfigurere filens ACL;
POSIX-tilladelsesbit giver ikke beskyttelse via Windows-ACL.
Kør i en anden terminal i denne mappe `npm run client`. Klienten læser
dette token og fastlåser `2026-07-28`;
serveren kontrollerer HS256, udløbstid, udsteder, målgruppe, bruger og `User.Read` scope
ved hver anmodning. Indstil det samme `JWT_SECRET` når du genstarter serveren.

Serveren lytter på `127.0.0.1:8000/mcp`, afviser ikke-betroede Host-/og Origin-værdier,
og vedligeholder ikke sessionstransporter. `process-files` modtager sin filliste
eksplicit i stedet for at gemme skjult tilstand pr. session. Klienten
rapporterer `Files processed: 3`: eksemplet tæller de angivne navne; det
læser ikke disse filer. I `src/server.ts`skal du ændre det krævede scope fra `User.Read`
til `User.Write`, bygge igen og genstarte for at se en `403`. Gendan det oprindelige
scope, og byg igen, når du er færdig.

## Begreber

Et JSON Web-token (JWT) indeholder claims som f.eks. udsteder og målgruppe.
HS256 signerer tokenet med en delt hemmelighed; et scope identificerer en tilladelse.
Denne lokale øvelse er ikke en OAuth-godkendelsesserver.

## Fejlfinding

Hvis klienten eller tokenkontrolscriptet rapporterer `Run npm run generate first`,
skal du køre `npm run generate` fra denne mappe for at oprette `.env.token`, og prøve igen.

Hvis klienten modtager `401`, skal du generere et nyt token med det samme `JWT_SECRET`
som den kørende server bruger. Kontrollér, at serveren kører, hvis forbindelsen
afvises.

## Kør regressionstestene

Kør `npm test` fra denne mappe for regressionstestene af token-generering og tokenfilen
. Den fælles JavaScript-valideringspakke kører også disse test.
POSIX-tilladelsestesten springes over på Windows og validerer ikke Windows-ACL.

## Test din forståelse

Giver en gyldig signatur alene adgang? Nej. Denne server kontrollerer også
tokenets claims og det krævede scope.

## Opsummering

Serveren kontrollerer tokenets signatur, claims og krævede scope.

## Næste trin

Fortsæt til [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->