# Lær om signerte JWT-claims i TypeScript

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne lokale øvelsen signerer og verifiserer et JSON Web Token (JWT) ved hjelp av en fast
undervisningshemmelighet. Den starter ikke en MCP-server eller implementerer OAuth. Ikke bruk
hemmeligheten eller genererte token til ekte autentisering.

## Dette lærer du

Signer en JWT og undersøk claims som returneres ved verifisering.

## Forutsetninger

Bruk Node.js 26.14.0 LTS og gå gjennom
[leksjonen om autentisering](../../../README.md) først. Installer de låste avhengighetene fra denne katalogen:
installer de låste avhengighetene:

```sh
npm ci
```

## Kjør koden

```sh
npm run build
```

```sh
npm start
```

Utdataene inneholder et generert token og dekodede claims. Tidspunktene for utstedelse og utløp
varierer. Hvis verifiseringen mislykkes, sjekk feilen som programmet skriver ut; ikke
del ekte legitimasjon eller token når du ber om hjelp.

## Konsepter

En JWT inneholder claims, for eksempel subject og utløpstid. Signaturen bidrar til å oppdage
endringer i disse claimsene; signering av et token implementerer ikke OAuth-pålogging.

## Sjekk forståelsen din

Bør du bruke den faste hemmeligheten i denne øvelsen til ekte autentisering? Nei. Den er
bare en undervisningsverdi.

## Oppsummering

Eksempelet signerer og verifiserer et undervisningstoken med en delt hemmelighet.

## Hva nå?

Utforsk [den lokale JWT-autoriseringsløsningen](../../../solution/typescript/README.md),
som bruker en generert hemmelighet og kontrollerer autorisasjonsomfanget.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->