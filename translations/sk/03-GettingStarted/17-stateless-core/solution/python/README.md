# Bezstavové jadro v Pythone

Táto lekcia vychádza z [špecifikácie MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa vyhľadávanie, metadáta pre jednotlivé volania, explicitné obslužné objekty a autorizáciu naprieč replikami. Prečítajte si
lekciu a upozornenie týkajúce sa identity používanej iba lokálne [lekciu a upozornenie týkajúce sa identity používanej iba lokálne](../../README.md)
pred spustením režimu HTTP.

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári vytvorte a aktivujte virtuálne prostredie
a potom nainštalujte presne určené verzie:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS//Linuxe aktivujte pomocou `source .venv/bin/activate` namiesto toho.
Presné verzie sú MCP SDK 2.3.0, Uvicorn 0.54.0 a httpx2 2.17.0.
Minimálna podporovaná verzia SDK je 2.0.0; cieľovou verziou repozitára je 2.3.0.

## Spustenie

```powershell
python -W error client.py
```

Očakávajte objavenie `2026-07-28`, odmietnutie zámerne nepodporovanej
verzie (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`a
`Documents: guide`. Obe volania STDIO uvádzajú repliku `stdio`.

V prípade HTTP nechajte tento server spustený:

```powershell
python -W error server.py --http
```

V inom termináli s rovnakým prostredím:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Očakávajte rôzne repliky pri vytvorení a pokračovaní, ako aj `Documents: guide`.
Server zastavte stlačením Ctrl+C.

Brána okamžite preposiela časti odpovede vrátane potvrdení
predplatného. Iba `subscriptions/listen` nemá časový limit čítania; bežné
volania majú naďalej päťsekundový časový limit pre upstream. Po skončení streamu downstream zatvorí odpoveď upstream. Pozrite si
keď sa stream downstream skončí. Pozrite si [lekciu 3.19](../../../19-subscriptions/README.md)
o udalostiach zmien a opätovnom počúvaní; katalóg v tomto košíku sa nemení.
Explicitná verzia servera poskytuje odporúčané metadáta identity odpovede
Táto identita nikdy nenahrádza prihlasovací údaj používaný pri výučbe.

## Overenie

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Očakávajte päť úspešných testov a dva uvedené nástroje. Testy spúšťajú a zastavujú vlastné servery.
Pôvod API a obmedzenia dôkazov sú uvedené v [lekcii](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->