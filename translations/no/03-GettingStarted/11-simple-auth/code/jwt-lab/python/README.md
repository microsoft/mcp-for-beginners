# Lær om signerte JWT-claims

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Signer og verifiser et lokalt undervisningstoken uten å starte en MCP-server.

## Dette lærer du

Identifiser vanlige JWT-claims og forklar hva en signatur verifiserer.

## Forutsetninger

Bruk CPython **3.13.17** og **PyJWT[crypto]==2.15.1**.
De omkringliggende MCP-eksemplene bruker **mcp==2.3.0**; dette forberedende laboratoriet gjør ikke
tilgjengelig et MCP-endepunkt.

## Konfigurer og kjør

Fra denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

På macOS eller Linux aktiverer du med `source .venv/bin/activate`.
Programmet genererer en midlertidig RSA-nøkkel, signerer en RS256-JWT som er gyldig i fem minutter,
og verifiserer signaturen, utstederen, målgruppen og utløpstiden før det skriver ut claims.
Nøkkelen og tokenet lagres ikke på disk.

Utdataene er en Python-ordbok som inneholder `iss` (utsteder), `aud` (tiltenkt
målgruppe), `sub` (subjekt), `client_id`, `scope`, `iat` (utstedelsestidspunkt), og
`exp` (utløp). Tidspunktene endres for hver kjøring.

## Dette lærer du

JSON Web Tokens (JWT-er) inneholder claims: påstander om for eksempel hvem som utstedte et token, og
hvem det er ment for. RS256 er en signaturalgoritme som bruker en privat nøkkel
til å signere og en offentlig nøkkel til å verifisere. JWKS er et publisert sett med offentlige nøkler som
en verifikator kan bruke til å kontrollere signaturer.

JWT-signering demonstrerer integritet, ikke OAuth-pålogging eller en autorisasjons
server. Nøkkelen som genereres i eksemplet, er bare til læring; ikke bruk dette laboratoriet
til å utstede tokens for den beskyttede serveren.
Den [grunnleggende MCP-serveren](../../basic/python/README.md) stoler i stedet på en
ekstern utsteders JWKS og krever et ressursbundet tilgangstoken.

Kjør de [delte Python-testene](../../../../tests/python/README.md) fra
repository-roten for laboratoriet og testtilfellene der den virkelige HTTP-verifikatoren feiler.
Interaktiv pålogging og PKCE er ikke implementert i dette laboratoriet.

Referanse: [Bruk av PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Feilsøking

Hvis Python ikke kan importere `jwt` eller `cryptography`aktiver det virtuelle miljøet
og kjør `python -m pip install -r requirements.txt` på nytt fra denne katalogen.

## Sjekk hva du har lært

Implementerer signering av en JWT OAuth-pålogging? Nei. Signering demonstrerer integritet;
pålogging og autorisasjon krever flere mekanismer.

## Sammendrag

En JWT-signatur beskytter claims mot ubemerket endring; den
implementerer ikke pålogging.

## Hva nå?

Fortsett med den [grunnleggende MCP-serveren](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->