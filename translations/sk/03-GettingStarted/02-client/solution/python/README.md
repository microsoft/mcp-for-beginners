# Klient MCP v jazyku Python

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite klienta, ktorý spúšťa lokálny server MCP a komunikuje s ním.

## Čo sa naučíte

Objavte možnosti servera, prečítajte si zdroj a zavolajte nástroj.

## Predpoklady

Použite CPython **3.13.17** a **mcp==2.3.0**.

## Nastavenie a spustenie

Z tohto adresára:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

V systéme macOS alebo Linux aktivujte pomocou `source .venv/bin/activate`.
Klient spustí `server.py` cez stdio s `sys.executable`, vyhľadá
server, vypíše nástroje a zdroje, načíta `greeting://World`a zavolá
`add(1, 7)`. Výsledok nástroja je `{"result": 8}`.
Stdio znamená, že procesy si vymieňajú správy prostredníctvom štandardného vstupu a výstupu;
`sys.executable` identifikuje interpret Pythonu, v ktorom beží klient.

## Čo sa naučíte

`Client(..., mode="2026-07-28")` zabraňuje automatickému návratu k zastaranému
nadväzovaniu spojenia (počiatočnej výmene pri vyjednávaní protokolu). Režim pripnutia ukladá do vyrovnávacej pamäte
syntetický výsledok zisťovania: hodnotu vygenerovanú
lokálne, a nie prijatú zo servera. V dôsledku toho,
`session.discover()` môže vrátiť výsledok bez kontaktovania servera. Klient
výslovne používa `send_discover("2026-07-28")`, overuje `DiscoverResult`, a
preberá vrátený výsledok pre nasledujúce požiadavky.
Typované objekty s výsledkami sprístupňujú `.tools`, `.resources`, a `.resource_templates`;
nie sú to obyčajné zoznamy.

Z koreňového adresára repozitára spustite
[zdieľané testy Pythonu](../../../tests/python/README.md).
Spúšťajú tiež klienta z iného pracovného adresára.

Voliteľné lokálne cvičenie vyhľadávania v kóde nájdete v časti
[vyhľadávanie kódu cez stdio](./code-lookup/README.md). Skúma rozdiel
medzi výberom priečinka, oprávneniami procesu a sprístupnením údajov modelu.

Zdrojový vzor: [oficiálne transporty klienta SDK](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Riešenie problémov

Ak klient nedokáže importovať `mcp`, aktivujte prostredie, v ktorom ste nainštalovali
závislosti. Ak zisťovanie zlyhá, skontrolujte výstup chyby a overte, či sú
súbory klienta a servera prítomné v tomto adresári riešenia.

## Overte si, čo ste pochopili

Prečo tento klient odosiela explicitnú požiadavku na zisťovanie? Samotný režim pripnutia môže
vrátiť syntetický výsledok z vyrovnávacej pamäte namiesto kontaktovania servera.

## Zhrnutie

Klient spustí server, zistí jeho možnosti a zavolá nástroj.

## Čo ďalej

Pokračujte s [lekciou klienta LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->