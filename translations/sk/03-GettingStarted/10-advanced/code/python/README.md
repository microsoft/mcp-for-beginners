# Registrácia nástrojov Pythonu so schémami

Táto lekcia sa zameriava na [špecifikáciu MCP z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28).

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
Výstup vypíše `add` nástroj a obsah výsledku bude obsahovať `8.0`.

## Čo sa naučíte

`tools/schema.py` definuje vstupný model pomocou knižnice Pydantic, ktorá je knižnicou Pythonu na
validáciu údajov;
`tools/add.py` spája schému s obslužnou funkciou. Server oznamuje
úplnú `model_json_schema()` namiesto toho, aby ručne vytváral neúplnú schému.
Registruje obslužné funkcie SDK `on_*` a pri neplatných vstupoch vracia chyby nástroja.

Spustite [spoločné testy Pythonu](../../../tests/python/README.md) z
koreňa repozitára. Overujú vyhľadávanie, správne a neplatné volania, stabilitu zoznamu
a spúšťanie klienta mimo tohto adresára.

Vzor zdrojového kódu: [oficiálna príručka k nízkoúrovňovému serveru](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Riešenie problémov

Ak Python nedokáže importovať `mcp` alebo `pydantic`, aktivujte virtuálne prostredie a
spustite znova `python -m pip install -r requirements.txt` z tohto adresára.

## Overte si, čo ste sa naučili

Prečo poskytnúť úplnú vstupnú schému? Klientom oznámi, aké argumenty nástroj
prijíma, a umožňuje ich overovanie.

## Zhrnutie

Server overuje argumenty nástroja podľa schémy a spracúva každé volanie.

## Čo ďalej

Vráťte sa k [lekcii o pokročilom serveri](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->