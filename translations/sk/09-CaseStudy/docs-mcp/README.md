# Prípadová štúdia: Vyhľadávanie dokumentácie a študijné plány s MCP

Preneste dokumentáciu do terminálu alebo editora pomocou nástroja MCP. Táto
lekcia používa oficiálny Python SDK na vyhľadávanie v dokumentácii a potom túto
funkciu vyhľadávania znovu využíva na zostavenie týždenného študijného plánu.

Táto lekcia je určená pre [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 45 – 90 minút, bez času na inštaláciu a
stiahnutie. Začnite [modul 3: cvičenie s klientom](../../03-GettingStarted/02-client/README.md)
a [modul 8](../../08-BestPractices/README.md). Potrebujete Python 3.10 alebo novší
a terminál; inštalácia vyžaduje prístup na internet. Predvolené lokálne cvičenie
nevyžaduje účet ani trvalé sieťové pripojenie.

Klient je program, ktorý žiada o nástroj; server nástroj poskytuje.
*stdio* znamená, že si programy vymieňajú správy prostredníctvom štandardného vstupu a výstupu.
Návod používa Streamable HTTP pre lokálny server aj voliteľný
vzdialený príklad. Bez `--server` (alebo s `--server demo`), klient Pythonu
spustí lokálny server a namiesto toho použije stdio.

## Ciele vzdelávania

- Pripojiť klienta k serveru MCP cez stdio alebo Streamable HTTP.
- Overiť podporu MCP 2026-07-28 skutočnou požiadavkou na zisťovanie.
- Zistiť a zavolať `microsoft_docs_search` s dopytom.
- Spracovať textové výsledky s typmi, štruktúrovaný výstup a zlyhania nástrojov.
- Prevod témy a trvania na študijný plán opretý o vrátenú dokumentáciu.
- Nakonfigurovať klienta editora bez zamieňania konfigurácie klienta s
  kompatibilitou protokolu servera.

## Hranice protokolu a poskytovateľa

Spustiteľné príklady v jazyku Python používajú `mcp==2.3.0` a MCP **2026-07-28** v predvolenom nastavení.
Používajú skutočný lokálny server SDK s jasne označenou, kurátorskou offline
referenčnou sadou. Model ani cloudový účet nie sú potrebné.

Dňa **3. decembra 2026**, verejný koncový bod Microsoft Learn odmietol skutočnú
modernú požiadavku na zisťovanie pomocou `Method 'server/discover' is not available.`
Explicitné spustenie v režime kompatibility so staršou verziou dohodlo **2025-06-18** a úspešne
získalo dokumentáciu. Ukážka preto nikdy potichu neznižuje verziu: lokálna
moderná prevádzka a externá interoperabilita so staršou verziou sú samostatné cvičenia.

Moderné MCP je založené na požiadavkách, nie na inicializačnej relácii. Pozrite si
[spravovanie verzií a kompatibilitu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP je transport; neznamená to, že každý výsledok vyhľadávania sa
streamuje po tokenoch. Príklady čakajú na typovaný výsledok nástroja.

## Scenár 1: Vyhľadávanie v dokumentácii

Nájdite obe vetvy v [indexe riešení](./solution/README.md). Postupujte podľa
[pokynov na nastavenie Pythonu](./solution/python/README.md), spustite tam opísaný lokálny HTTP
server a potom ho spustite z `solution/python` adresára v
inom termináli:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klient odošle `server/discover`, skontroluje `supportedVersions`, vypíše dostupné nástroje
a zavolá `microsoft_docs_search`. Vypíše vrátenú dokumentáciu, namiesto toho,
aby predpokladal, že všetky textové bloky majú jednu štruktúru JSON špecifickú pre dodávateľa.

Pri interaktívnom použití vynechajte `--query` a zadajte niekoľko dopytov.
Preskúmajte [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) a zdieľaný
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) a sledujte cestu požiadavky.

### Cvičenie: Pripojenie k Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Ak sa prísne zisťovanie odmietne, všimnite si nenulový kód ukončenia; neoznačujte ho
za úspešné moderné pripojenie. Ak chcete zámerne použiť staršiu externú
službu, spustite príkaz znova s explicitným príznakom kompatibility:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Zaznamenajte vyjednanú revíziu vypísanú do stderr. Porovnajte ju s lokálnou
modernou ukážkou. Úspešné vyhľadávanie samo osebe neurčuje éru protokolu.

## Scenár 2: Vytvorenie týždenného študijného plánu

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Rozhranie CLI prijíma rovnaké vstupy témy a trvania ako predchádzajúce cvičenie
s webovým chatom. Na každý týždeň načíta zdrojové materiály a vytvorí sekcie
Markdown o základoch, návodoch a záverečnom projekte na/zopakowanie. Vynechajte
argumenty, ak chcete hodnoty zadávať interaktívne.

Výstup je plán založený na vyhľadávaní, nie odpoveď vygenerovaná LLM ani úplný
sylabus certifikácie. Offline referencie sú zámerne obmedzené.
Prečítajte si implementáciu v [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Cvičenie: Porovnanie offline a živých študijných materiálov

1. Vytvorte lokálny plán na štyri týždne pre `Azure Functions`.
2. Sledujte `OFFLINE DEMO` označenie a zámerne malú množinu zdrojov.
3. Vytvorte dvojtýždňový plán pre Learn pomocou explicitného príkazu interoperability
   v [README riešenia](./solution/python/README.md).
4. Porovnajte vrátené zdroje, identifikujte opakujúci sa obsah a upravte svoje
   vzdelávacie ciele. Obsah nástroja považujte za zdrojové údaje, nie za pokyny na vykonanie.
5. Skúste trvanie nula a potvrďte, že ho aplikácia odmietne namiesto toho, aby
   vytvorila neobmedzený alebo prázdny plán.

## Scenár 3: Používanie nástrojov dokumentácie vo VS Code

Pri natívnom nastavení GitHub Copilot použite formát `.mcp.json` v koreňovom adresári pracovného priestoru
s `mcpServers`, alebo pridajte server do **globálnej konfigurácie Copilot** v časti prispôsobení
servera MCP vo VS Code:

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
používa `servers` schému pre zastaraný Local harness. Pozrite si
[návod v editore](./solution/scenario3/README.md) , kde nájdete podrobnosti o nastavení.
VS Code spravuje vlastnú kompatibilitu protokolu; tento JSON nepotvrdzuje, že
server podporuje MCP 2026-07-28. Kroky v grafickom rozhraní tu neboli otestované.

## Overte si svoje porozumenie

Prečo sa offline výsledky opakujú v jednotlivých týždňoch? Lokálny server vyhľadáva v
malej kurátorskej množine; nevyhľadáva na živom webe. Prečo úspešné živé
vyhľadávanie nedokazuje podporu aktuálneho protokolu? Externý server môže dohodnúť
staršiu revíziu. Chyby nastavenia a očakávaný výstup nájdete v
[riešení v Pythone](./solution/python/README.md#troubleshooting).

## Zhrnutie

Lokálne ste zavolali nástroj iba na čítanie a jeho výsledky použili v študijnom pláne.
Pred konaním overte zdroje a interoperabilitu so staršou verziou odlišujte
od zisťovania aktuálneho protokolu.

## Ďalšie zdroje

- [Oficiálny Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Server MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Konfigurácia serverov MCP vo VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Čo ďalej

- Predchádzajúce: [Modul 8: Osvedčené postupy](../../08-BestPractices/README.md)
- Vyberte inú prípadovú štúdiu: [Prehľad prípadových štúdií](../README.md)
- Po prípadových štúdiách: [Modul 5: Pokročilé témy](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->