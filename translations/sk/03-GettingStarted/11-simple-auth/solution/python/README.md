# Overenie prístupových tokenov OAuth s obmedzeným rozsahom

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny server MCP, ktorý prijíma tokeny s obmedzeným rozsahom od dôveryhodného vydavateľa.

## Čo sa naučíte

Overiť podpis a nároky tokenu a vyžadovať konkrétny rozsah.

## Predpoklady

Použite CPython **3.13.17**, **mcp==2.3.0**, a **PyJWT==2.15.1**.
Potrebujete dôveryhodného vydavateľa, ktorý dokáže vydať prístupový token pre tento lokálny zdroj.
Informácie o terminológii JWT, RS256 a JWKS nájdete v
[laboratóriu JWT](../../code/jwt-lab/python/README.md).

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
Nastavte `OAUTH_ISSUER`, `OAUTH_JWKS_URL`a `MCP_RESOURCE` pre svoj dôveryhodný
autorizačný server a lokálny koncový bod. Zdroj musí byť
`http://127.0.0.1:8000/mcp` pre tento príkaz na spustenie.
Získajte prístupový token s touto/audienciou a presným rozsahom
`Admin.Write`; nastavte `MCP_ACCESS_TOKEN`. Overovač vyžaduje `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`a medzerami oddelený `scope` reťazec.
Nastavenie vydavateľa musí zodpovedať presnej adrese URL vydavateľa v tokene.
Mimo lokálneho vývoja používajte pre vydavateľa a JWKS protokol HTTPS.

```powershell
python server.py
```

V inom termináli s rovnakým prostredím spustite `python client.py`.
Výsledok obsahuje aktuálny čas s posunom `+00:00` UTC.
Nikdy necommitujte `.env`. `util.py` overuje tokeny; už nevytvára
tokeny ani nezapisuje prihlasovacie údaje do `.env`.

## Čo sa naučíte a overíte

Server overuje podpisy RS256 prostredníctvom nakonfigurovanej adresy URL JWKS,
vydavateľa, audience, vypršanie platnosti, identifikačné nároky a presnú zhodu rozsahu.
SDK `AuthSettings(validate_token_resource=True)` pridáva viazanie na zdroj.
SDK poskytuje metadáta chráneného zdroja podľa RFC 9728 a výzvy 401;
RFC 8707 viaže vydané tokeny na tento zdroj.
Server nepreposiela prístupové tokeny inej službe.

Táto [základná fáza](../../code/basic/python/README.md) používa rovnaký overovač, ale
vyžaduje `mcp:read`; táto fáza demonštruje inú autorizačnú politiku.
Toto [laboratórium JWT](../../code/jwt-lab/python/README.md) vysvetľuje podpisy, nie
vydávanie tokenov OAuth. Ani jedna fáza nenahrádza skutočný autorizačný server.

Spustite [spoločné testy v Pythone](../../../tests/python/README.md) z
koreňového adresára repozitára. Testujú skutočný HTTP listener a testovací vydavateľ JWKS
vydavateľa, nesprávne hlavičky bearer, neplatné podpisy, zlyhania vydavateľa/audiencie/vypršania platnosti
a zlyhania, kontroly presnej zhody rozsahu, metadáta, časové pečiatky UTC a kontroly hlavičky Host/Origin.
Tieto offline testy neoverujú integráciu s externým vydavateľom ani interaktívne
prihlásenie/PKCE; na to je potrebný samostatne nakonfigurovaný autorizačný server.

Vzor zdrojového kódu: [autorizácia v oficiálnom SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Overte svoje porozumenie

Vydáva tento server tokeny? Nie. Overuje prístupové tokeny z nakonfigurovaného
autorizačného servera.

## Riešenie problémov

Ak sa klient nedokáže pripojiť, skontrolujte, či server beží na porte 8000.
Pri chybe 401 alebo 403 skontrolujte, či sa vydavateľ, audience a vypršanie platnosti tokenu zhodujú s nastaveniami a či sa
`Admin.Write` rozsah zhoduje s nastaveniami. Nezdieľajte token ani protokoly, ktoré ho obsahujú
ho.

## Zhrnutie

Server overuje tokeny poskytnuté vydavateľom a vynucuje požadovaný rozsah.

## Čo ďalej

Pokračujte k [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->