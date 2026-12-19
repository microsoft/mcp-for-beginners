# Lær om signerede JWT-claims i TypeScript

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne lokale øvelse signerer og verificerer et JSON Web Token (JWT) ved hjælp af en fast
undervisningshemmelighed. Den starter ikke en MCP-server og implementerer ikke OAuth. Brug ikke
hemmeligheden eller de genererede tokens til reel godkendelse.

## Det lærer du

Signér en JWT, og undersøg de claims, der returneres ved verificering.

## Forudsætninger

Brug Node.js 26.14.0 LTS, og gennemgå
[godkendelseslektionen](../../../README.md) først. Installer fra denne mappe
de låste afhængigheder:

```sh
npm ci
```

## Kør koden

```sh
npm run build
```

```sh
npm start
```

Outputtet indeholder et genereret token og afkodede claims. Udstedelsestidspunktet og udløbstidspunktet
varierer. Hvis verificeringen mislykkes, skal du se på den fejl, programmet udskriver. Del ikke
rigtige legitimationsoplysninger eller tokens, når du beder om hjælp.

## Begreber

En JWT indeholder claims, f.eks. et emne og et udløbstidspunkt. Signaturen hjælper med at registrere
ændringer af disse claims; signering af et token implementerer ikke OAuth-login.

## Tjek din forståelse

Bør du bruge denne labs faste hemmelighed til reel godkendelse? Nej. Den er
kun en undervisningsværdi.

## Opsummering

Eksemplet signerer og verificerer et undervisningstoken med en delt hemmelighed.

## Næste skridt

Udforsk [den lokale JWT-autoriseringsløsning](../../../solution/typescript/README.md),
som bruger en genereret hemmelighed og kontrollerer autorisationsomfanget.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->