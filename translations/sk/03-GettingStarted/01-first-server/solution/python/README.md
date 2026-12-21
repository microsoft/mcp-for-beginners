# Prvý MCP server v jazyku Python

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vytvorte lokálny server, ktorý ponúka aritmetické nástroje a zdroj pozdravu.
Server používa štandardný vstup a výstup (stdio) na výmenu štruktúrovaných
správ JSON-RPC s klientom.

## Čo sa naučíte

Spustiť server stdio a pripojiť klienta k jeho nástrojom a zdroju.

## Predpoklady

Použite CPython **3.13.17** a oficiálnu súpravu SDK pre Python **mcp==2.3.0**.

## Nastavenie a spustenie

V tomto adresári vytvorte a aktivujte virtuálne prostredie:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

V systéme macOS alebo Linux aktivujte pomocou `source .venv/bin/activate` namiesto toho.
Server čaká na správy JSON-RPC na stdin; nečinný terminál je očakávaný.
Stlačením klávesov Ctrl+C ho zastavíte. Ak chcete vyskúšať ukážkového klienta, otvorte druhý terminál,
aktivujte v ňom to isté virtuálne prostredie a spustite príkaz z tohto adresára:

```sh
python ../../../02-client/client_example_python.py
```

Klient spustí vlastný server, vyhľadá ho, zavolá `add` a `subtract`,
a prečíta `greeting://World`. Jeho výstup obsahuje výsledky `8` a `6` a
pozdrav `Hello, World!`. Cestu k serveru určuje nezávisle od vášho
aktuálneho adresára. Keď skončíte, zastavte prvý server samostatne.

## Čo sa naučíte

`MCPServer` odvodzuje schémy nástrojov z typových anotácií a registruje dynamickú
šablónu zdroja. Schéma opisuje očakávané vstupy nástroja; zdroj
šablóna obsahuje premennú, napríklad `{name}` v `greeting://{name}`. Typová
anotácia, napríklad `a: int`, deklaruje očakávaný typ hodnoty v jazyku Python. SDK sa stará o
vyhľadávanie, metadáta požiadavky (informácie sprevádzajúce požiadavku)a chyby.
Nie je potrebný žiadny vlastný adaptér protokolového prúdu ani inicializačné nadviazanie spojenia.

V koreňovom adresári repozitára postupujte podľa
[spoločných pokynov na testovanie Pythonu](../../../tests/python/README.md).
Testujú skutočný server stdio, oba nástroje, šablónu zdroja,
neplatné argumenty, deterministické zoznamy, pokyny pre vyrovnávaciu pamäť a nepodporované verzie.

Vzor zdroja: [prvé kroky podľa oficiálneho SDK](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Riešenie problémov

Ak klient nedokáže importovať `mcp`, aktivujte prostredie, v ktorom ste nainštalovali
závislosti. Ak sa zdá, že server nečinne čaká, je to očakávané, kým klient
neodošle požiadavku cez stdio.

## Overte si pochopenie

Potrebuje ukážkový klient server, ktorý ste spustili v prvom termináli?
Nie. Spúšťa vlastný proces servera.

## Zhrnutie

Server poskytuje cez stdio aritmetické nástroje a zdroj pozdravu.

## Čo ďalej

Pokračujte so [svojím prvým klientom](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->