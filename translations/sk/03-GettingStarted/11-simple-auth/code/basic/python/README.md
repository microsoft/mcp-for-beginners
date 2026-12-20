# Chráňte koncový bod MCP

Táto lekcia sa zameriava na [špecifikáciu MCP z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28).

Pripojte lokálneho klienta MCP k serveru chránenému tokenom vydaným poskytovateľom identity.

## Čo sa naučíte

Nakonfigurujte overovanie tokenov a rozlišujte medzi autentifikáciou a vydávaním tokenov.

## Predpoklady

Použite CPython **3.13.17**, **mcp==2.3.0**, a **PyJWT==2.15.1**.
Potrebujete dôveryhodného vydavateľa, ktorý dokáže vydať prístupový token pre tento lokálny zdroj.
Terminológiu JWT, RS256 a JWKS nájdete v [laboratóriu JWT](../../jwt-lab/python/README.md).

## Nastavenie a spustenie

V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

V systéme macOS alebo Linux použite `source .venv/bin/activate` a
`[ -e .env ] || cp .env.example .env`. Krok kopírovania zachová existujúci
`.env` súbor.
Nastavte `OAUTH_ISSUER` a `OAUTH_JWKS_URL` na svojho dôveryhodného vydavateľa a jeho verejnú
adresu URL súboru kľúčov a nastavte
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Získajte od daného vydavateľa prístupový token RS256 s publikom/nastaveným na
a `MCP_RESOURCE` s presným rozsahom oprávnení `mcp:read`. Uložte ho do `MCP_ACCESS_TOKEN`.
Mimo lokálneho vývoja používajte pre vydavateľa a JWKS HTTPS.

```powershell
python server.py
```

Spustite `python client.py` v druhom termináli s použitím rovnakého prostredia.
Klient vyhľadá moderný server a zavolá `get_time`, ktorý vráti
časovú značku s informáciou o časovom pásme UTC. Nikdy nezverejňujte `.env` ani nepoužívajte kľúč API poskytovateľa ako prístupový token
MCP.

## Čo sa naučíte

oficiálneho SDK `TokenVerifier` a `AuthSettings` vynucujú autentifikáciu,
presné rozsahy oprávnení a väzbu na zdroj. Táto fáza používa zdieľaný
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), ktorý overuje
podpisy RS256 voči JWKS, vydavateľovi, publiku, povinným identifikačným nárokom a
platnosti. Fáza riešenia vyžaduje `Admin.Write` namiesto `mcp:read`.
Nezostáva tu žiadny pevne daný token ani vlastný middleware na parsovanie hlavičiek.

SDK zverejňuje `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Neautentifikované volania dostanú odpoveď 401 s `WWW-Authenticate` a odkazom na metadáta. Platné tokeny bez požadovaného rozsahu oprávnení dostanú odpoveď 403.
Platné tokeny bez požadovaného rozsahu oprávnení dostanú odpoveď 403.
Požiadanie o token pre presný zdroj je v súlade s RFC 8707.
Táto ukážka používa existujúci token; neukazuje interaktívne
prihlásenie, udelenie súhlasu ani PKCE.

Spustite [zdieľané testy Pythonu](../../../../tests/python/README.md) z koreňového adresára
úložiska. Používajú lokálneho vydavateľa JWKS určeného iba na testovanie so skutočnými podpismi RSA,
nie overovač obchádzajúci kontrolu. Integrácia s externým vydavateľom vyžaduje
poverenia a dôveryhodného vydavateľa.

Vzor zdrojového kódu: [autorizácia oficiálneho SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Overte si svoje znalosti

Vydáva táto ukážka prístupové tokeny? Nie. Overuje tokeny od dôveryhodného
vydavateľa.

## Riešenie problémov

Ak sa klient nedokáže pripojiť, skontrolujte, či server počúva na porte 8000.
V prípade chyby 401 alebo 403 skontrolujte, či sa vydavateľ, publikum a platnosť tokenu a `mcp:read`
rozsah oprávnení zhodujú s nastaveniami. Nezdieľajte token ani protokoly, ktoré ho obsahujú.

## Zhrnutie

Server pred obslúžením požiadavky overí token vydaný poskytovateľom identity.

## Čo ďalej

Pokračujte k [riešeniu autentifikácie](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->