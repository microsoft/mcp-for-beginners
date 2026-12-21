# Naučte sa pracovať s podpísanými tvrdeniami JWT

Táto lekcia je určená pre [špecifikáciu MCP z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28).

Podpíšte a overte lokálny výučbový token bez spustenia servera MCP.

## Čo sa naučíte

Rozpoznáte bežné tvrdenia JWT a vysvetlíte, čo overuje podpis.

## Predpoklady

Použite CPython **3.13.17** a **PyJWT[crypto]==2.15.1**.
Ostatné ukážky MCP používajú **mcp==2.3.0**; toto výučbové laboratórium s týmto predpokladom
nespúšťa koncový bod MCP.

## Nastavenie a spustenie

V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

V systéme macOS alebo Linux aktivujte prostredie pomocou `source .venv/bin/activate`.
Program vygeneruje dočasný kľúč RSA, podpíše token JWT RS256 s platnosťou päť minút
a pred vypísaním tvrdení overí podpis, vydavateľa, publikum a platnosť.
Kľúč ani token sa neukladajú na disk.

Výstupom je slovník Pythonu obsahujúci `iss` (vydavateľa), `aud` (zamýšľané
publikum), `sub` (subjekt), `client_id`, `scope`, `iat` (čas vydania), a
`exp` (vypršanie platnosti). Časy sa pri každom spustení menia.

## Čo sa naučíte

Webové tokeny JSON (Tokeny JWT) obsahujú tvrdenia: napríklad informácie o tom, kto vydal token a
komu je určený. RS256 je algoritmus podpisu, ktorý na podpisovanie používa súkromný kľúč
a na overovanie verejný kľúč. JWKS je zverejnená množina verejných kľúčov, ktorú
môže overovateľ použiť na kontrolu podpisov.

Podpisovanie JWT dokazuje integritu, nie prihlásenie cez OAuth ani autorizačný
server. Vygenerovaný kľúč v ukážke slúži iba na učenie; nepoužívajte toto laboratórium
na vytváranie tokenov pre chránený server.
Základný [server MCP](../../basic/python/README.md) namiesto toho dôveruje
JWKS externého vydavateľa a vyžaduje prístupový token viazaný na zdroj.

Spustite [spoločné testy Pythonu](../../../../tests/python/README.md) z
koreňového adresára repozitára, aby ste otestovali toto laboratórium aj prípady zlyhania skutočného overovača HTTP.
Interaktívne prihlásenie a PKCE toto laboratórium neimplementuje.

Referencia: [používanie PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Riešenie problémov

Ak Python nedokáže importovať `jwt` alebo `cryptography`aktivujte virtuálne prostredie
a znova spustite `python -m pip install -r requirements.txt` z tohto adresára.

## Overte si svoje porozumenie

Implementuje podpisovanie JWT prihlásenie cez OAuth? Nie. Podpisovanie dokazuje integritu;
prihlásenie a autorizácia si vyžadujú ďalšie mechanizmy.

## Zhrnutie

Podpis JWT chráni tvrdenia pred nezistenou úpravou; neimplementuje
prihlásenie.

## Čo ďalej

Pokračujte lekciou o [základnom serveri MCP](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->