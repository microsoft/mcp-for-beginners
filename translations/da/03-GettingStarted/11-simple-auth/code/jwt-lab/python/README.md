# Lær om signerede JWT-claims

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Signér og verificér et lokalt undervisningstoken uden at starte en MCP-server.

## Det lærer du

Identificér almindelige JWT-claims, og forklar, hvad en signatur verificerer.

## Forudsætninger

Brug CPython **3.13.17** og **PyJWT[crypto]==2.15.1**.
De omkringliggende MCP-eksempler bruger **mcp==2.3.0**; dette forudsætningslaboratorium
serverer ikke et MCP-endpoint.

## Konfigurér og kør

Fra denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

På macOS eller Linux aktiveres det med `source .venv/bin/activate`.
Programmet genererer en midlertidig RSA-nøgle, signerer en RS256-JWT, der er gyldig i fem minutter,
og verificerer signaturen, udstederen, målgruppen og udløbstiden, før det udskriver claims.
Nøglen og tokenet skrives ikke til disken.

Outputtet er en Python-ordbog, der indeholder `iss` (udsteder), `aud` (tiltænkt
målgruppe), `sub` (subjekt), `client_id`, `scope`, `iat` (udstedelsestidspunkt), og
`exp` (udløbstid). Tidspunkterne ændres ved hver kørsel.

## Det lærer du

JSON Web Tokens (JWT'er) indeholder claims: udsagn om for eksempel, hvem der har udstedt et token, og
hvem det er tiltænkt. RS256 er en signaturalgoritme, der bruger en privat nøgle
til at signere og en offentlig nøgle til at verificere. JWKS er et offentliggjort sæt af offentlige nøgler, som
en verifikator kan bruge til at kontrollere signaturer.

Signering af JWT'er demonstrerer integritet, ikke et OAuth-login eller en autorisationsserver.
Den genererede nøgle i eksemplet er kun til læring; brug ikke dette laboratorium
til at udstede tokens til den beskyttede server.
Den [grundlæggende MCP-server](../../basic/python/README.md) har i stedet tillid til en
ekstern udsteders JWKS og kræver et adgangstoken, der er bundet til en ressource.

Kør de [fælles Python-tests](../../../../tests/python/README.md) fra
repositoryets rodmappe for laboratoriet og testtilfælde, der dækker fejl i den reelle HTTP-verifikator.
Interaktivt login og PKCE er ikke implementeret i dette laboratorium.

Reference: [brug af PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Fejlfinding

Hvis Python ikke kan importere `jwt` eller `cryptography`, skal du aktivere det virtuelle miljø
og køre `python -m pip install -r requirements.txt` igen fra denne mappe.

## Test din forståelse

Implementerer signering af en JWT OAuth-login? Nej. Signering demonstrerer integritet;
login og autorisation kræver yderligere mekanismer.

## Opsummering

En JWT-signatur beskytter claims mod ændringer, der ikke opdages; den
implementerer ikke login.

## Næste trin

Fortsæt med den [grundlæggende MCP-server](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->