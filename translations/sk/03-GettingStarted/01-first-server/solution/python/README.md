# Prvý server MCP v jazyku Python

Táto lekcia vychádza zo špecifikácie [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vytvorte lokálny server, ktorý poskytuje aritmetické nástroje a zdroj pozdravu.
Server používa štandardný vstup a výstup (stdio) na výmenu štruktúrovaných
správ JSON-RPC s klientom.

## Čo sa naučíte

Spustite server stdio a pripojte klienta k jeho nástrojom a zdroju.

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

V systéme macOS alebo Linux ho aktivujte príkazom `source .venv/bin/activate` namiesto toho.
Server čaká na správy JSON-RPC na stdin; je normálne, že terminál zostane nečinný.
Stlačením Ctrl+C ho zastavíte. Ak chcete vyskúšať ukážkového klienta, otvorte druhý terminál,
aktivujte rovnaké virtuálne prostredie a spustite v tomto adresári:

```sh
python ../../../02-client/client_example_python.py
```

Klient spustí vlastný server, vyhľadá ho, zavolá `add` a `subtract`,
a načíta `greeting://World`. Jeho výstup zahŕňa výsledky `8` a `6` a
pozdrav `Hello, World!`. Cestu k serveru určuje nezávisle od vášho
aktuálneho adresára. Po dokončení zastavte prvý server samostatne.

## Čo sa naučíte

`MCPServer` odvodzuje schémy nástrojov z typových anotácií a registruje dynamickú
šablónu zdroja. Schéma opisuje očakávané vstupy nástroja; šablóna zdroja
obsahuje premennú, napríklad `{name}` v `greeting://{name}`. Typová
anotácia, napríklad `a: int`, deklaruje očakávaný typ hodnoty v Pythone. Súprava SDK zabezpečuje
vyhľadávanie, metadáta požiadavky (informácie sprevádzajúce požiadavku)a chyby.
Nie je potrebný žiadny vlastný adaptér protokolového toku ani inicializačné nadviazanie spojenia.

V koreňovom adresári repozitára postupujte podľa
[spoločných pokynov na testovanie v Pythone](../../../tests/python/README.md).
Testujú skutočný server stdio, oba nástroje, šablónu zdroja,
neplatné argumenty, deterministické zoznamy, rady týkajúce sa vyrovnávacej pamäte a nepodporované verzie.

Vzor zdrojového kódu: [prvé kroky v oficiálnej súprave SDK](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Riešenie problémov

Ak klient nedokáže importovať `mcp`, aktivujte prostredie, do ktorého ste nainštalovali
závislosti. Ak sa zdá, že server nečinne čaká, je to očakávané, kým klient
neodošle požiadavku cez stdio.

## Overte si, či ste porozumeli

Potrebuje ukážkový klient server, ktorý ste spustili v prvom termináli?
Nie. Spustí vlastný proces servera.

## Zhrnutie

Server poskytuje aritmetické nástroje a zdroj pozdravu cez stdio.

## Čo ďalej

Pokračujte [svojím prvým klientom](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->