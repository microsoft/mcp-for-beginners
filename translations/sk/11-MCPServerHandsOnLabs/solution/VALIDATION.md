# Dôkazy o validácii

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dátum validácie: **2026-12-03 UTC**. Prostredie: Windows x64, izolované
**CPython 3.13.17** virtuálne prostredie, oficiálny **mcp 2.3.0**.

## Opakovanie kontrol

Z `11-MCPServerHandsOnLabs/solution`použite:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Virtuálne prostredie bolo vytvorené pomocou vybraného interpretra CPython 3.13.17.
Závislosti sa úspešne nainštalovali pomocou bežného pipu a
overovania certifikátov po zlyhaní TLS nadviazania spojenia pri sťahovaní balíkov nástrojom uv.
Nepoužili sa žiadne globálne balíky ani príznaky obchádzajúce TLS.

## Zaznamenané výsledky

| Kontrola | Výsledok a hranice |
| --- | --- |
| Obnovenie závislostí | ÚSPEŠNÉ v novom izolovanom prostredí s pripnutými požiadavkami |
| Predvolená súprava pytest | ÚSPEŠNÉ: **39 prešlo, 1 preskočené**, s upozorneniami považovanými za chyby (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); nezostali žiadne upozornenia SDK na zastarané funkcie |
| Konzistentnosť závislostí | ÚSPEŠNÉ: `python -m pip check` nehlási žiadne nefunkčné požiadavky |
| Kompilácia Pythonu | ÚSPEŠNÉ: zdrojový kód aj testy sa skompilujú |
| Lint Markdownu | ÚSPEŠNÉ: markdownlint-cli2 0.24.2, 17 súborov Markdown, žiadne problémy; dlhé riadky kódu v tabuľke/sú vyňaté vďaka konfigurácii modulu s obmedzeným rozsahom |
| Príklady PowerShellu | ÚSPEŠNÉ: všetky bloky PowerShellu sa analyzovali natívnym analyzátorom PowerShellu; externé príkazy sa nespúšťali len preto, že sa dajú analyzovať |
| Smerovanie nástrojov oficiálneho SDK | ÚSPEŠNÉ pre všetkých päť nástrojov, oba režimy vyhľadávania, validáciu, zamietnuté úložiská, zrušenie a prípady chýb závislostí; explicitné zisťovanie cez wire overuje, že sa/prevezme odpoveď servera a potvrdí vybraná verzia |
| JSON-RPC cez stdio | ÚSPEŠNÉ: zisťovanie, požadované typy výsledkov, chyba nepodporovanej verzie `-32022`, chyba chýbajúceho zdroja `-32602`, MRTR, protokolovanie operátora na stderr a žiadna notifikácia protokolu o logovaní, ani keď sa zadá `logLevel` je zadaný |
| Hranica databázy | ÚSPEŠNÉ s vloženým fondom pripojení: kontext nájomníka platný v rámci transakcie, naviazané hodnoty SQL, vrátenie zmien/uvoľnenie pri chybách a zrušení |
| Hranica poskytovateľa | ÚSPEŠNÉ s reálnym klientom HTTP a vloženým transportom: nasadenie, rozsah, telo požiadavky, validácia vektora a redigované chybové hlásenia |
| Príklady dokumentácie | Výňatky zdrojového kódu Pythonu a syntax/konfigurácie SQL/kontroly tvaru sa spúšťajú v predvolenej súprave pytest; nejde o vykonávanie voči externým službám |
| Inspector 2.17.0 | ÚSPEŠNÉ: moderné `tools/list` a `tools/call` pre všetkých päť nástrojov voči skutočnému smerovaču aplikácie stdio, pričom externé závislosti sú určené len na testovanie/pre všetkých päť nástrojov voči skutočnému smerovaču aplikácie stdio, pričom externé závislosti sú určené len na testovanie |

Inspector bol zostavený z oficiálneho zdrojového kódu vydania 2.17.0 na adrese
`2069a1a4d8c777360621f4c90c04017012bd5fae`, pomocou Node.js **26.14.0**.
Ide o **dôkaz interoperability pri zostavení zo zdrojového kódu**, nie o tvrdenie, že bol nainštalovaný
publikovaný artefakt npm. Pri vyvolaní CLI sa použil interpret Pythonu aplikácie a
a
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, a
`--connect-timeout 15000`. Každý nástroj sa potom zavolal s `--method tools/call`,
jeho `--tool-name`, ako aj explicitným `--tool-args-json`.

SDK označuje pomocnú funkciu na odosielanie logovacích notifikácií za zastaranú (SEP-2577). Aplikácia
ju už nepoužíva: nástroj na vytváranie hlásení zaznamenáva počet redigovaných riadkov
pomocou modulu Pythonu `logging` do stderr. Pred touto zmenou súprava
vypísala štyri `MCPDeprecationWarning` správy po zavolaní pomocnej funkcie; pri
upozorneniach považovaných za chyby teraz prejde bez problémov. Test prenosu cez stdio overuje,
že sa neposiela `notifications/message` ani vtedy, keď požiadavka obsahuje
`io.modelcontextprotocol/logLevel`, že sa zobrazí riadok na stderr a že nedochádza k trvalej zmene úrovne logovania.
neexistuje trvalá zmena úrovne logovania.

### Opätovná validácia zmeny logovania z 2026-12-04

Súprava sa znova spustila 2026-12-04 UTC s CPython 3.13.17 a pripnutá požiadavka na verziu
`mcp 2.3.0`. `httpx2` sa vyriešila na **2.16.2** namiesto pripnutej verzie
**2.17.0**: dosiahnuteľný index balíkov končil pri verzii 2.16.2 a súbor PyPI
z daného počítača nedokázal nadviazať TLS spojenie. `mcp 2.3.0` vyžaduje iba
`httpx2>=2.10.0`, ale presná verzia **2.17.0 NIE JE OVERENÁ** Tu sa nepoužili
žiadne príznaky obchádzajúce TLS ani globálne inštalácie. Inspector sa **znova** nespúšťal kvôli
tejto zmene logovania; vyššie uvedené dôkazy pre Inspector jej predchádzajú.

## Regresia zisťovania v režime fixed

SDK 2.3.0 vopred načítava syntetické zisťovanie pre `Client(mode="2026-07-28")`;
`session.discover()` a môže ho vrátiť bez odoslania požiadavky. Ukážka a
testy protokolu teraz volajú `send_discover("2026-07-28")`, overujú nespracovanú odpoveď
ako `DiscoverResult`prevezmú ju a skontrolujú `session.protocol_version`.

Nový regresný test vstupného bodu ukážky zlyhal s pôvodnym klientom:
nezaznamenal žiadnu požiadavku na zisťovanie. S opraveným klientom prejde cez
skutočné smerovanie SDK. Cielené kontroly protokolu, stdio a dokumentácie vrátili výsledok
**24 testov prešlo** (v tom čase so štyrmi upozorneniami pomocnej funkcie logovania SDK, ktoré sa odvtedy odstránili):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Celá súprava sa znova spustila s vyššie uvedeným výsledkom. Skoršie dôkazy pre Inspector
zostávajú nezávislé; Inspector sa kvôli tejto oprave klienta Pythonu nespúšťal znova.

## Výslovne neoverené

- **Živé PostgreSQL/pgvector/RLS:** nie je nakonfigurovaná testovacia databáza s pripravenými údajmi.
  `test_live_database.py` preskakuje bez `TEST_DATABASE_URL`.
  Mocky a analyzátor SQL sa nepovažujú za dôkaz RLS.
- **Foundry:** žiadny živý koncový bod, nasadenie ani poverenia Azure; skutočné vkladanie údajov,
  autorizácia poskytovateľa, kvalita podobnosti, latencia a správanie pri kvótach nie sú overené.
- **VS Code:** žiadna interakcia s desktopovou aplikáciou ani test interoperability s presnou zostavou hostiteľa.
- **Kontajnery:** žiadne zostavenie Docker/ani spustenie, ani validácia základného obrazu/platformy.
- **Cloud:** žiadne nasadenie v Azure ani test brány autorizačného servera HTTP/v cloude,
  vysoká dostupnosť PostgreSQL/preberanie po zlyhaní, prijatie dát v Application Insights ani meranie nákladov na cloud.
- **Záťaž/záloha:** žiadny benchmark v produkčnom rozsahu ani živý test obnovenia zo zálohy/obnovenia.

Ide o externé akceptačné cvičenia s jasnými predpokladmi, nie o dôvody
ponechať spustiteľnú aplikáciu MCP na staršom protokole. Mapa zdrojových súborov k
[lekcii/rozlišuje](../README.md) implementáciu od práce operátora podľa pokynov
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->