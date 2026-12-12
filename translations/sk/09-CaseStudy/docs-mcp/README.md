# Prípadová štúdia: Vyhľadávanie v dokumentácii a študijné plány pomocou MCP

Sprístupnite dokumentáciu vo svojom termináli alebo editore prostredníctvom nástroja MCP. Táto
lekcia používa oficiálny Python SDK na vyhľadávanie v dokumentácii a potom túto
funkciu vyhľadávania opätovne využíva na vytvorenie týždenného študijného plánu.

Táto lekcia vychádza z [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 45 – 90 minút, bez inštalácie a
sťahovania. Začnite [cvičením klienta v module 3](../../03-GettingStarted/02-client/README.md)
a [modulom 8](../../08-BestPractices/README.md). Potrebujete Python 3.10 alebo novší
a terminál; inštalácia vyžaduje prístup na internet. Predvolené lokálne cvičenie
nevyžaduje účet ani trvalé sieťové pripojenie.

Klient je program, ktorý žiada o nástroj; server nástroj poskytuje.
*stdio* znamená, že si programy vymieňajú správy prostredníctvom štandardného vstupu a výstupu.
Návod používa Streamable HTTP pre lokálny server aj voliteľný
vzdialený príklad. Bez `--server` (alebo s `--server demo`)klient Pythonu
namiesto toho spustí lokálny server a použije stdio.

## Ciele vzdelávania

- Pripojiť klienta k serveru MCP cez stdio alebo Streamable HTTP.
- Overiť podporu MCP 2026-07-28 pomocou skutočnej požiadavky na zisťovanie.
- Zistiť a zavolať `microsoft_docs_search` pomocou dotazu.
- Spracovať textové výsledky s typmi, štruktúrovaný výstup a zlyhania nástrojov.
- Premeniť tému a časový rozsah na študijný plán založený na vrátenej dokumentácii.
- Nakonfigurovať klienta editora bez toho, aby sa zamieňala konfigurácia klienta s
  kompatibilitou protokolu servera.

## Hranice protokolu a poskytovateľa

Spustiteľné príklady v Pythone predvolene používajú `mcp==2.3.0` a MCP **2026-07-28** v predvolenom nastavení.
Používajú skutočný lokálny server SDK s jasne označenou, kurátorsky zostavenou offline
referenčnou sadou. Nevyžaduje sa žiadny model ani cloudový účet.

Dňa **3. decembra 2026**, verejný koncový bod Microsoft Learn odmietol skutočnú
modernú požiadavku na zisťovanie pomocou `Method 'server/discover' is not available.`
Pri explicitnom spustení v režime spätnej kompatibility sa dohodla staršia verzia **2025-06-18** a dokumentácia sa úspešne
načítala. Ukážka preto nikdy potichu neprechádza na staršiu verziu: lokálna
moderná prevádzka a externá interoperabilita so staršími verziami sú oddelené cvičenia.

Moderný MCP funguje na základe požiadaviek, nie ako inicializačná relácia. Pozrite si
[spravovanie verzií a kompatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP je prenosový protokol; neznamená to, že sa každý výsledok vyhľadávania
posiela postupne, token po tokene. Príklady čakajú na výsledok nástroja s určeným typom.

## Scenár 1: Vyhľadávanie v dokumentácii

Nájdite obe vetvy v [indexe riešení](./solution/README.md). Postupujte podľa
[pokynov na nastavenie Pythonu](./solution/python/README.md), spustite tam opísaný lokálny server HTTP a potom v ďalšom termináli
spustite ho podľa pokynov v `solution/python` adresári:
v inom termináli:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klient odošle `server/discover`, skontroluje `supportedVersions`, vypíše zoznam nástrojov
a zavolá `microsoft_docs_search`. Vypíše vrátenú dokumentáciu namiesto toho, aby
predpokladal, že všetky textové bloky majú rovnakú štruktúru JSON špecifickú pre konkrétneho dodávateľa.

Ak chcete pracovať interaktívne, vynechajte `--query` a zadajte niekoľko dotazov.
Pozrite si [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) a zdieľaný
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) a sledujte cestu požiadavky.

### Cvičenie: Pripojenie k Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Ak sa prísne zisťovanie odmietne, všimnite si nenulový návratový kód; neopisujte ho
ako úspešné moderné pripojenie. Ak chcete zámerne použiť staršiu externú
službu, spustite príkaz znova s explicitným príznakom kompatibility:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Zaznamenajte dohodnutú revíziu vypísanú na stderr. Porovnajte ju s lokálnou
modernou ukážkou. Úspešné vyhľadávanie samo osebe nepotvrdzuje, že ide o aktuálnu verziu protokolu.

## Scenár 2: Vytvorenie týždenného študijného plánu

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI prijíma rovnaké vstupy týkajúce sa témy a trvania ako predchádzajúce cvičenie
s webovým chatom. Načíta zdrojové materiály pre každý týždeň a vytvorí dokument Markdown
s časťami o základoch, návodoch a záverečnom projekte/na zopakovanie. Ak chcete zadávať hodnoty interaktívne, vynechajte
argumenty.

Výstupom je plán založený na vyhľadávaní, nie odpoveď vygenerovaná LLM ani úplný
učebný plán na certifikáciu. Offline referenčné materiály sú zámerne obmedzené.
Prečítajte si implementáciu v [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Cvičenie: Porovnanie offline a aktuálnych študijných materiálov

1. Vytvorte lokálny plán na štyri týždne pre `Azure Functions`.
2. Všimnite si označenie `OFFLINE DEMO` a zámerne malú množinu zdrojov.
3. Vytvorte dvojtýždňový plán pomocou Learn a explicitného príkazu na interoperabilitu
   uvedeného v súbore [README riešenia](./solution/python/README.md).
4. Porovnajte vrátené zdroje, identifikujte opakujúci sa obsah a upravte svoje
   vzdelávacie ciele. Obsah nástrojov považujte za zdrojové údaje, nie za pokyny na vykonanie.
5. Skúste zadať trvanie nula a overte, že ho aplikácia odmietne namiesto toho, aby
   vytvorila neobmedzený alebo prázdny plán.

## Scenár 3: Používanie nástrojov na dokumentáciu vo VS Code

Pri natívnom nastavení GitHub Copilot použite formát `.mcp.json` v koreňovom adresári pracovného priestoru
s `mcpServers`alebo pridajte server do **globálneho nastavenia Copilotu** v prispôsobeniach servera MCP
vo VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Tento natívny formát nevkladajte do `.vscode/mcp.json`; tento súbor spravovaný editorom
používa schému `servers` pre zastaraný lokálny harness. Podrobnosti o nastavení nájdete v
[návode pre editor](./solution/scenario3/README.md) .
VS Code spravuje kompatibilitu protokolu samo; tento JSON nepotvrdzuje, že
server podporuje MCP 2026-07-28. Kroky v grafickom rozhraní tu neboli otestované.

## Overte si porozumenie

Prečo sa offline výsledky v jednotlivých týždňoch opakujú? Lokálny server prehľadáva
malý kurátorsky zostavený zoznam; neprehľadáva živý web. Prečo úspešné živé
vyhľadávanie nedokazuje podporu aktuálneho protokolu? Externý server môže vyjednať
staršiu revíziu. Informácie o chybách nastavenia a očakávanom výstupe nájdete v
[riešení v Pythone](./solution/python/README.md#troubleshooting).

## Zhrnutie

Lokálne ste zavolali nástroj určený len na čítanie a jeho výsledky použili v študijnom pláne.
Pred použitím zdrojov si overte ich dôveryhodnosť a interoperabilitu so staršími verziami odlišujte
od zisťovania podpory aktuálneho protokolu.

## Ďalšie zdroje

- [Oficiálny Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Server Microsoft Learn MCP](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Konfigurácia serverov MCP vo VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Čo ďalej

- Predchádzajúce: [Modul 8: Osvedčené postupy](../../08-BestPractices/README.md)
- Vyberte si inú prípadovú štúdiu: [Prehľad prípadových štúdií](../README.md)
- Po prípadových štúdiách: [Modul 5: Pokročilé témy](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->