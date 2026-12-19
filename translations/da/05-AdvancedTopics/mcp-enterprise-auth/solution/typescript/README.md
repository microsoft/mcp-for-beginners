# Enterprise-autentificeringslab: TypeScript-løsning

> Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne port kører labbens centrale kontrakt i processen med de samme lokale udstedere,
audiences og klient-id'er som [Python-løsningen](../python/README.md). Den
kræver ikke MCP SDK, fordi den dækker udstedelse og kontrol af tokens frem for en
MCP-transport. Hver kørsel genererer sine signeringsnøgler, så lageret ikke indeholder nogen
nøgler.

## Forudsætninger

- Node.js 26.14.0
- Ingen cloudressourcer, konti eller netværksadgang

## Kør den

Kør følgende fra denne mappe:

```powershell
npm ci
npm run build
npm test
```

Forvent `tests 13`, `pass 13`, og `fail 0`. Kør følgende for at udskrive et
resumé uden tokens for hvert scenarie `npm start`.

## Hvad testene beviser

Hver test afsluttes med en audit i `src/audit.ts`, der verificerer hvert token
der er udstedt eller accepteret, og fejler, hvis et flow har udvidet adgangen. Et flow, der skal stoppe, har heller ikke noget tokensvar eller noget værktøjsresultat.
Kriterium

| Kriterium | Test |
| --- | --- |
| Tre forskellige audiences i ID-JAG-udvekslingen, og MCP-serveren afviser et ID-JAG- | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Et token med klientlegitimationsoplysninger har ikke noget brugeremne og kan ikke kalde et værktøj, der kræver brugerdelegering | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Et token med forkert audience afvises, mens et kontroltoken med korrekt audience accepteres | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Tilbagefald til brugerdelegering, når EMA ikke annonceres | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| En ren fejl, når EMA er påkrævet, eller der ikke findes et tilbagefald | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| En RFC 9207- `iss` uoverensstemmelse stopper klienten, før der foretages nogen tokenanmodning | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Et afvist refresh-token fører til ny autorisation med de samme scopes | `handles a declined refresh token by re-authorizing with the same scopes` |
| Ingen `offline_access` anmodning, når AS ikke angiver det | `doesn't ask for offline_access when the AS doesn't list it` |
| En refresh tilføjer aldrig scopes | `never lets a refresh add scopes` |
| Metadata-URL'er med stier i SEP-2351-rækkefølge | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Legitimationsoplysninger knyttes til udstederen | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Brugerdelegering med PKCE, `resource`, og step-up | `user delegation steps up to notes:write and acts for Alice` |

Hvis du fjerner `iss` sammenligningen fra `checkAuthorizationResponse` i
`src/client.ts`, fejler de to RFC 9207-tests.

## Hvad denne port ikke gentager

Python-labben dækker også følgende, som denne port ikke gør:

- MCP Python SDK's godkendelsesudbydere mod fixtures
- CIMD- og DCR-registrering efter flytning af serveren samt DCR `application_type`
- Tabellerne over overtrædelser af ID-JAG-claims og IdP-gruppepolitikker
- En test, der sender uoverensstemmende `Mcp-Method` eller `Mcp-Name` headere. Ressourceserveren
  kontrollerer dem, men ingen test i denne port sender en uoverensstemmelse.
- Kontrol af overensstemmelse mellem transskriptet og README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->