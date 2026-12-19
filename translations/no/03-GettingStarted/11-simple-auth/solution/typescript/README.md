# Lokal JWT-autorisering

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en lokal server som kontrollerer et signert undervisningstoken og dets tilgangsomfang.

## Dette lærer du

Generer et token, kall et beskyttet verktøy, og undersøk et avvist tilgangsomfang.

## Forutsetninger

Bruk Node.js 26.14.0 LTS. Denne lokale HS256-øvelsen lærer deg tokenvalidering og
kontroll av tilgangsomfang, ikke OAuth for produksjon. Ikke eksponer den offentlig eller bruk
undervisningstokenene på nytt.
Gå først gjennom [autentiseringsleksjonen](../../README.md) .

## Sett opp og kjør

Installer avhengighetene og bygg fra denne katalogen:

```sh
npm ci
npm run build
```

Generer en signeringshemmelighet i PowerShell, og generer deretter et kortlivet token:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generatoren lagrer tokenet i den ignorerte `.env.token` filen uten å
skrive det ut eller endre `.env`. En ny generering av et token erstatter `.env.token`.
Ikke del tokenet eller sjekk inn filen. Begrens tilgangen til filen med
tillatelsene til operativsystemet ditt. Tokenet utløper etter én time.
På POSIX-systemer angir generatoren tillatelser som bare gir eieren tilgang før skriving,
også når en eksisterende fil erstattes. På Windows må du konfigurere filens ACL
selv; POSIX-modusbiter gir ikke beskyttelse med Windows-ACL.
Kjør i en ny terminal i denne katalogen `npm run client`. Klienten leser
dette tokenet og låser seg til `2026-07-28`;
serveren verifiserer HS256, utløpstid, utsteder, målgruppe, bruker og `User.Read` ved hver forespørsel. Angi det samme
når du starter serveren på nytt. `JWT_SECRET` Serveren bindes til

, avviser ikke-betrodd Host `127.0.0.1:8000/mcp`Origin-verdier,/og vedlikeholder ikke øktbaserte transporter.
mottar fillisten sin `process-files` uttrykkelig, i stedet for å lagre skjult tilstand per økt. Klienten
rapporterer
: Eksempelet teller de oppgitte navnene; det `Files processed: 3`leser ikke filene. I
, endre det påkrevde tilgangsomfanget fra `src/server.ts`til `User.Read`
, bygg på nytt og start på nytt for å se en `User.Write`. Gjenopprett det opprinnelige `403`tilgangsomfanget og bygg på nytt når du er ferdig.
Begreper

## Et JSON Web Token

JWT (inneholder krav, for eksempel utstederen og målgruppen.) HS256 signerer tokenet med en delt hemmelighet; et tilgangsomfang angir en tillatelse.
Denne lokale øvelsen er ikke en OAuth-autorisasjonsserver.
Feilsøking

## Hvis klienten eller skriptet for tokenkontroll rapporterer

kjør `Run npm run generate first`,
fra denne katalogen for å opprette `npm run generate` , og prøv deretter på nytt. `.env.token`Hvis klienten mottar

, generer et nytt token med samme `401`som serveren som kjører bruker. Kontroller at serveren kjører hvis tilkoblingen `JWT_SECRET`
avvises.
Kjør regresjonstestene

## Kjør

fra denne katalogen for regresjonstestene for token-generering og tokenfil. `npm test` Den delte JavaScript-valideringspakken kjører også disse testene.
Testen av POSIX-tillatelser hoppes over på Windows og validerer ikke Windows-ACL-er.
Sjekk hva du har forstått

## Gir en gyldig signatur alene tilgang? Nei. Denne serveren kontrollerer også

tokenets krav og det påkrevde tilgangsomfanget.
Oppsummering

## Serveren kontrollerer tokenets signatur, krav og påkrevde tilgangsomfang.

Hva nå?

## Gå videre til

OAuth [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->