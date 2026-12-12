# Dôkazy o validácii

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dátum validácie: **2026-12-03 UTC**. Prostredie: Windows x64, izolované
**CPython 3.13.17** virtuálne prostredie, oficiálny **mcp 2.3.0**.

## Zopakujte kontroly

V `11-MCPServerHandsOnLabs/solution`, použite:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Virtuálne prostredie bolo vytvorené pomocou vybraného interpretra CPython 3.13.17.
Závislosti sa úspešne nainštalovali pomocou bežného pip a
overenia certifikátu po zlyhaní TLS nadviazania spojenia pri sťahovaní balíkov cez uv.
Nepoužili sa žiadne globálne balíky ani príznaky na obídenie TLS.

## Zistené dôkazy

| Kontrola | Výsledok a hranice |
| --- | --- |
| Obnovenie závislostí | ÚSPEŠNÉ v novom izolovanom prostredí s pripnutými požiadavkami |
| Predvolená súprava pytest | ÚSPEŠNÉ: **39 prešlo, 1 preskočený**, s upozorneniami považovanými za chyby (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); nezostali žiadne upozornenia SDK o zastaraní |
| Konzistentnosť závislostí | ÚSPEŠNÉ: `python -m pip check` nehlási žiadne nefunkčné požiadavky |
| Kompilácia Pythonu | ÚSPEŠNÉ: zdrojový kód behu a testy sa skompilujú |
| Kontrola Markdownu | ÚSPEŠNÉ: markdownlint-cli2 0.24.2, 17 súborov Markdown, žiadne problémy; dlhé riadky tabuliek/kódu sú vyňaté vymedzenou konfiguráciou modulu |
| Príklady PowerShellu | ÚSPEŠNÉ: všetky bloky PowerShellu sa analyzovali natívnym analyzátorom PowerShellu; externé príkazy sa nevykonali len preto, že sa dajú analyzovať |
| Smerovanie nástrojov oficiálneho SDK | ÚSPEŠNÉ pre všetkých päť nástrojov, oba režimy vyhľadávania, validáciu, zamietnuté úložiská, zrušenie a prípady chýb závislostí; explicitné zisťovanie cez wire overuje/prijatie odpovede servera a potvrdenie vybratej verzie |
| Stdio JSON-RPC | ÚSPEŠNÉ: zisťovanie, požadované typy výsledkov, chyba nepodporovanej verzie `-32022`, chyba chýbajúceho prostriedku `-32602`, MRTR, protokolovanie operátora na stderr a žiadne oznámenie protokolu o protokolovaní, ani keď sa zadá `logLevel` je zadané |
| Hranica databázy | ÚSPEŠNÉ s vloženým fondom pripojení: kontext tenanta platný pre transakciu, viazané hodnoty SQL, vrátenie transakcie/uvoľnenie pri chybách a zrušení |
| Hranica poskytovateľa | ÚSPEŠNÉ so skutočným klientom HTTP a vloženým transportom: nasadenie, rozsah, telo požiadavky, validácia vektora a redigované zlyhania |
| Príklady dokumentov | Úryvky zdrojového kódu Pythonu a syntax konfigurácie/SQL/kontroly tvaru sú súčasťou predvolenej súpravy pytest; nejde o vykonanie na externých službách |
| Inspector 2.17.0 | ÚSPEŠNÉ: moderné `tools/list` a `tools/call` pre všetkých päť nástrojov voči skutočnému smerovaču aplikácie stdio/s externými závislosťami vyhradenými len na testovanie |

Inspector bol zostavený zo zdrojového kódu oficiálneho vydania 2.17.0 na
`2069a1a4d8c777360621f4c90c04017012bd5fae`, pomocou Node.js **26.14.0**.
Ide o **dôkaz interoperability pri zostavení zo zdrojového kódu**, nie je to tvrdenie, že bol nainštalovaný
publikovaný artefakt npm. Volanie CLI použilo Pythonový interpret aplikácie a
a
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, a
`--connect-timeout 15000`. Každý nástroj sa potom zavolal s `--method tools/call`,
jeho `--tool-name`a explicitným `--tool-args-json`.

SDK označuje pomocnú funkciu oznámení protokolovania za zastaranú (SEP-2577). Aplikácia
ju už nevolá: nástroj na vytváranie správ zaznamenáva sanitizovaný počet riadkov
pomocou modulu `logging` Pythonu na stderr. Pred touto zmenou súprava
vygenerovala štyri `MCPDeprecationWarning` správy z volania pomocnej funkcie; po
považovaní upozornení za chyby teraz testy prechádzajú bez problémov. Test wire rozhrania stdio overuje
že sa neodošle žiadne `notifications/message` ani keď požiadavka obsahuje
`io.modelcontextprotocol/logLevel`, že sa zobrazí riadok stderr a že neexistuje žiadna
trvalá zmena úrovne protokolovania.

### Opätovná validácia zmeny protokolovania z 2026-12-04

Súprava testov sa znovu spustila 2026-12-04 UTC s CPython 3.13.17 a pripnutým
`mcp 2.3.0`. `httpx2` sa vyriešilo na verziu **2.16.2** namiesto pripnutej verzie
**2.17.0**: dostupný index balíkov končil pri verzii 2.16.2 a súbor PyPI
z daného počítača nedokázal nadviazať TLS spojenie. `mcp 2.3.0` vyžaduje iba
`httpx2>=2.10.0`, ale presné pripnutie na verziu **2.17.0 tu NIE JE OVERENÉ** . Nepoužili sa žiadne
príznaky na obídenie TLS ani globálne inštalácie. Inspector sa **znovu** nespustil pre
túto zmenu protokolovania; dôkazy o Inspectore vyššie pochádzajú z obdobia pred ňou.

## Regresia zisťovania v režime fixed

SDK 2.3.0 vopred načíta syntetické údaje zisťovania pre `Client(mode="2026-07-28")`;
`session.discover()` a môže ich vrátiť bez odoslania požiadavky. Ukážka a
testy protokolu teraz volajú `send_discover("2026-07-28")`, overujú surovú odpoveď
ako `DiscoverResult`, prijímajú ju a kontrolujú `session.protocol_version`.

Nový regresný test vstupného bodu ukážky zlyhal pri pôvodnom klientovi:
nezaznamenal žiadnu požiadavku na zisťovanie. S opraveným klientom prechádza cez
skutočné smerovanie SDK. Cielené kontroly protokolu, stdio a dokumentu priniesli výsledok
**24 prešlo** (v tom čase so štyrmi upozorneniami pomocnej funkcie protokolovania SDK, ktoré boli následne odstránené):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Celá súprava testov sa znovu spustila s výsledkom uvedeným vyššie. Skoršie dôkazy o Inspectore
zostávajú nezávislé; Inspector sa pre túto opravu klienta Pythonu znovu nespúšťal.

## Výslovne neoverené

- **Aktívny PostgreSQL/pgvector/RLS:** nie je nakonfigurovaná žiadna testovacia databáza s pripravenými údajmi.
  `test_live_database.py` výslovne sa preskočí bez `TEST_DATABASE_URL`.
  Mocky a analyzátor SQL sa nepovažujú za dôkaz RLS.
- **Foundry:** nie je k dispozícii aktívny koncový bod, nasadenie ani poverenie Azure; skutočné prijímanie údajov,
  autorizácia poskytovateľa, kvalita podobnosti, latencia a správanie pri kvótach nie sú overené.
- **VS Code:** nebola vykonaná interakcia s desktopovou aplikáciou ani presný test interoperability so zostavou hostiteľa.
- **Kontajnery:** nebol vykonaný zostavovací proces Docker/ani spustenie základného obrazu/ani validácia platformy.
- **Cloud:** nebolo vykonané nasadenie Azure ani test brány/servera autorizácie HTTP,
  vysoká dostupnosť PostgreSQL/ani prepnutie pri zlyhaní, potvrdenie prijatia v Application Insights či meranie nákladov cloudu.
- **Záťaž/zálohovanie:** nebol vykonaný benchmark v produkčnom rozsahu ani živé obnovenie/zo zálohy.

Ide o externé akceptačné skúšky s jasnými predpokladmi, nie o dôvod
ponechať spustiteľnú aplikáciu MCP na staršom protokole. Mapa
[lekcie/zdrojového kódu](../README.md) rozlišuje implementáciu od riadenej práce
operátora.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->