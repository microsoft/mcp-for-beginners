# Naučte sa pracovať s podpísanými nárokmi JWT

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Podpíšte a overte lokálny výučbový token bez spustenia servera MCP.

## Čo sa naučíte

Rozpoznávať bežné nároky JWT a vysvetliť, čo overuje podpis.

## Predpoklady

Použite CPython **3.13.17** a **PyJWT[crypto]==2.15.1**.
Okolité ukážky MCP používajú **mcp==2.3.0**; toto úvodné laboratórne cvičenie však neposkytuje
koncový bod MCP.

## Nastavenie a spustenie

V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

V systéme macOS alebo Linux aktivujte pomocou `source .venv/bin/activate`.
Program vygeneruje dočasný kľúč RSA, podpíše päťminútový token JWT RS256
a pred vypísaním nárokov overí podpis, vydavateľa, publikum a platnosť.
Kľúč ani token sa neukladajú na disk.

Výstupom je slovník Pythonu obsahujúci `iss` (vydavateľa), `aud` (určené
publikum), `sub` (predmet), `client_id`, `scope`, `iat` (čas vydania), a
`exp` (čas vypršania platnosti). Časy sa pri každom spustení menia.

## Čo sa naučíte

Webové tokeny JSON (Tokeny JWT) obsahujú nároky: tvrdenia, napríklad o tom, kto vydal token a
komu je určený. RS256 je algoritmus podpisu, ktorý používa súkromný kľúč
na podpisovanie a verejný kľúč na overovanie. JWKS je zverejnená množina verejných kľúčov, ktorú
môže overovateľ použiť na kontrolu podpisov.

Podpisovanie JWT demonštruje integritu, nie prihlásenie cez OAuth ani autorizačný
server. Kľúč vygenerovaný v ukážke slúži len na učenie; toto laboratórne cvičenie nepoužívajte
na vytváranie tokenov pre chránený server.
Základný [server MCP](../../basic/python/README.md) naopak dôveruje
JWKS externého vydavateľa a vyžaduje prístupový token viazaný na zdroj.

Spustite [zdieľané testy Pythonu](../../../../tests/python/README.md) z
koreňového adresára úložiska, kde nájdete laboratórne cvičenie aj prípady zlyhania skutočného HTTP overovača.
V tomto laboratórnom cvičení nie sú implementované interaktívne prihlásenie ani PKCE.

Odkaz: [Používanie PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Riešenie problémov

Ak Python nedokáže importovať `jwt` ani `cryptography`, aktivujte virtuálne prostredie
a znova spustite `python -m pip install -r requirements.txt` z tohto adresára.

## Overte si porozumenie

Znamená podpisovanie JWT implementáciu prihlásenia cez OAuth? Nie. Podpisovanie demonštruje integritu;
prihlásenie a autorizácia si vyžadujú ďalšie mechanizmy.

## Zhrnutie

Podpis JWT chráni nároky pred nezistenou úpravou; neimplementuje
prihlásenie.

## Čo ďalej

Pokračujte na [základný server MCP](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->