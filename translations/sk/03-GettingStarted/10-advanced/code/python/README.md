# Registrácia nástrojov Pythonu pomocou schém

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite nízkoúrovňový server Pythonu, ktorý opisuje a overuje argumenty nástroja.
Schéma opisuje očakávané názvy a typy argumentov.

## Čo sa naučíte

Zaregistrovať nástroj so schémou a zavolať ho z klienta MCP.

## Predpoklady

Použite CPython **3.13.17** a **mcp==2.3.0**.

## Nastavenie a spustenie

V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

V systéme macOS alebo Linux aktivujte pomocou `source .venv/bin/activate`.
Klient spustí nízkoúrovňový server stdio a zavolá `add(5, 3)`.
Výstup vypíše `add` nástroj a obsah výsledku obsahuje `8.0`.

## Čo sa naučíte

`tools/schema.py` definuje vstupný model pomocou Pydantic, knižnice Pythonu na
validáciu údajov;
`tools/add.py` spája schému s jej obslužnou funkciou. Server zverejňuje
úplnú `model_json_schema()` namiesto ručného vytvárania neúplnej schémy.
Registruje obslužné funkcie SDK `on_*` a pri neplatných vstupoch vracia chyby nástroja.

Spustite [spoločné testy Pythonu](../../../tests/python/README.md) z
koreňového adresára repozitára. Overujú vyhľadávanie, správne aj neplatné volania a stabilitu zoznamu
a spustenie klienta mimo tohto adresára.

Vzor v zdrojovom kóde: [oficiálna príručka k nízkoúrovňovému serveru](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Riešenie problémov

Ak Python nedokáže importovať `mcp` alebo `pydantic`, aktivujte virtuálne prostredie a
znova spustite `python -m pip install -r requirements.txt` z tohto adresára.

## Overte si porozumenie

Prečo poskytovať úplnú vstupnú schému? Klientom oznamuje, aké argumenty nástroj
prijíma, a umožňuje validáciu.

## Zhrnutie

Server overuje argumenty nástrojov podľa schémy a spracúva každé volanie.

## Čo ďalej

Vráťte sa k [pokročilej lekcii o serveri](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->