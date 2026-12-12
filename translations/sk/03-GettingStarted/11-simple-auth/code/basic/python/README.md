# Zabezpečte koncový bod MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pripojte lokálneho klienta MCP k serveru zabezpečenému tokenom vydaným poskytovateľom identity.

## Čo sa naučíte

Nakonfigurovať overovanie tokenov a rozlišovať medzi autentifikáciou a vydávaním tokenov.

## Požiadavky

Použite CPython **3.13.17**, **mcp==2.3.0**, a **PyJWT==2.15.1**.
Potrebujete dôveryhodného poskytovateľa identity, ktorý dokáže vydať prístupový token pre tento lokálny zdroj.
Pojmy JWT, RS256 a JWKS nájdete v [laboratóriu JWT](../../jwt-lab/python/README.md).

## Nastavenie a spustenie

V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

V systéme macOS alebo Linux použite `source .venv/bin/activate` a
`[ -e .env ] || cp .env.example .env`. Tento krok kopírovania zachová existujúci súbor
`.env` súbor.
Nastavte `OAUTH_ISSUER` a `OAUTH_JWKS_URL` na svojho dôveryhodného poskytovateľa identity a jeho verejnú adresu URL
súboru kľúčov a nastavte
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Získajte od tohto poskytovateľa identity prístupový token RS256 s publikom/zdroj sa rovná
hodnote `MCP_RESOURCE` a s presným rozsahom `mcp:read`. Uložte ho do `MCP_ACCESS_TOKEN`.
Mimo lokálneho vývoja používajte pre poskytovateľa identity a JWKS HTTPS.

```powershell
python server.py
```

Spustite `python client.py` v druhom termináli s použitím rovnakého prostredia.
Klient nájde moderný server a zavolá `get_time`, ktorý vráti
časovú pečiatku UTC s informáciou o časovom pásme. Nikdy neukladajte do systému správy verzií `.env` ani nepoužívajte kľúč API poskytovateľa ako prístupový token
MCP.

## Čo sa naučíte

Oficiálne SDK `TokenVerifier` a `AuthSettings` vynucujú autentifikáciu,
presné rozsahy a väzbu na zdroj. Táto fáza používa zdieľaný
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), ktorý overuje podpisy RS256 pomocou JWKS, vydavateľa, publikum, povinné identifikačné nároky a
platnosť. Fáza s riešením vyžaduje
namiesto `Admin.Write` Nezostáva tu žiadny pevne nastavený token ani vlastný middleware na parsovanie hlavičiek. `mcp:read`.
SDK publikuje

RFC 9728 `/.well-known/oauth-protected-resource/mcp` (Neautentifikované volania dostanú odpoveď 401 s).
a odkazom na metadáta `WWW-Authenticate` . Tokeny, ktoré sú platné, ale nemajú požadovaný rozsah, dostanú odpoveď 403.
Požiadanie o token pre presný zdroj zodpovedá norme RFC 8707.
Táto ukážka používa existujúci token; neukazuje interaktívne
prihlásenie, súhlas ani PKCE.
Spustite

zdieľané testy v Pythone [z](../../../../tests/python/README.md) koreňového adresára
repozitára. Používajú lokálneho vydavateľa JWKS určeného iba na testovanie so skutočnými podpismi RSA, nie overovač, ktorý obchádza kontroly. Integrácia s externým poskytovateľom identity vyžaduje
prihlasovacie údaje a dôveryhodného poskytovateľa identity.
Vzor zdrojového kódu:

autorizácia oficiálneho SDK [Overte, čo ste sa naučili](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Vydáva táto ukážka prístupové tokeny? Nie. Overuje tokeny od dôveryhodného

poskytovateľa identity.
Riešenie problémov

## Ak sa klient nedokáže pripojiť, skontrolujte, či server beží na porte 8000.

V prípade odpovede 401 alebo 403 skontrolujte, či sa vydavateľ, publikum a platnosť tokenu, ako aj
rozsah zhodujú s nastaveniami. Nezdieľajte token ani protokoly, ktoré ho obsahujú. `mcp:read`
Zhrnutie

## Server pred obslúžením požiadavky overí token vydaný poskytovateľom identity.

Čo ďalej

## Pokračujte na

riešenie autentifikácie [.](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->