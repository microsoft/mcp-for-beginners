# Pozorujte hostovaný koncový bod bez predpokladu o jeho revízii

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lokálne migračné laboratórium dokazuje júlové správanie kurzu. Hostovaná služba je
samostatné pozorovanie, nie záruka. Tieto datované zachytenia ukazujú verejný
[koncový bod MCP služby Microsoft Learn](https://github.com/MicrosoftDocs/mcp) odpovedajúci
klientovi SDK. Nebol zavolaný žiadny nástroj, neboli poskytnuté žiadne prihlasovacie údaje ani použitý platený
zdroj.

## Pozorované 5. decembra 2026

Klient: Python 3.13.14, `mcp==2.3.0`, Windows. Koncový bod:
`https://learn.microsoft.com/api/mcp`.

| Začiatok UTC | Režim a dôkazy | Výsledok | Čo dokazuje |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Moderný povinný režim](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), jedna `server/discover` požiadavka s júlovou verziou `_meta` | HTTP 200 obsahujúce JSON-RPC `-32601`: `Method 'server/discover' is not available.` Klient skončí s kódom 1 a neodošle žiadnu `initialize`. | Táto sonda nepotvrdila podporu júlovej verzie. Úspech HTTP sám osebe neznamená úspech RPC. Samotná chyba neurčuje staršiu revíziu. |
| 01:47:56.823829 | [Výslovne zvolený starší režim](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), samostatné pripojenie s `initialize`, `notifications/initialized`, a `tools/list` | Handshake požadoval 2025-11-25 a server vybral **2025-06-18**. Jediná stránka katalógu uvádzala `microsoft_docs_search`, `microsoft_code_sample_search`, a `microsoft_docs_fetch`, bez ďalšieho kurzora. | Zachytené pripojenie používalo verziu 2025-06-18. Vypísanie nástrojov nedokazuje ich vykonanie, júlové správanie, doručovanie odberov ani podporu rozšírení. |

Zlyhanie moderného režimu je pri tomto datovanom pozorovaní očakávaným prípadom nepodpory,
nie dôvodom na tichý prechod na staršiu verziu. Druhý príkaz nižšie predstavuje samostatnú,
výslovnú voľbu kompatibility. HTTP 401 alebo 403 znamená zlyhanie autorizácie,
nie dôkaz o staršom protokole; pozorovateľ vyvolá chybu namiesto zaznamenania
úspešného pozorovania v staršom režime.

Ide o dekódované rámce JSON-RPC a pozorovania stavov HTTP, nie o záznam
paketov. `event` záznamy sú poznámky zapisovača. Starší SDK sa tiež pokúsil o
obslužné úkony svojho prenosu; dva záznamy so stavom HTTP 405 neobsahujú metódu RPC a
neurčujú revíziu protokolu. V žiadnom zo záznamov nie sú uvedené prihlasovacie údaje HTTP,
súbory cookie ani identifikátory relácií.
Pokyny servera a opisy nástrojov v zázname sú nedôveryhodné údaje,
nie pokyny pre čitateľa ani povolenie na volanie nástrojov.

## Zopakujte pozorovanie zámerne

Bežné laboratórne prostredie a CI zostávajú offline. Po
[nastavení Pythonu](../solution/python/README.md#prerequisites-and-setup), spustite z
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Pri vyššie uvedenom pozorovaní očakávajte návratový kód **1**, `Wire evidence: unproven`,
a chybu zisťovania. Neskúšajte automaticky opakovať v staršom režime. Ak chcete zámerne vykonať
samostatné pozorovanie v staršom režime:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Očakávajte návratový kód **0** a
`Wire evidence: legacy (initialize negotiated 2025-06-18)` pre zachytenú
verziu služby. Budúce odpovede sa môžu líšiť. Oba príkazy majú celkový časový limit 45 sekúnd a ukladajú časové značky UTC, verzie klienta a rámce. Pozorovateľ má
pevný verejný koncový bod, neponúka možnosť zadania prihlasovacích údajov a nemá
ani možnosť určiť `tools/call` cestu.
Bez `--live`zlyhá ešte pred pripojením alebo zápisom pozorovania.

Pri opätovnej kontrole ukladajte nový datovaný súbor; neprepisujte historické záznamy, aby test prešiel. Zmenu výsledku vyhodnocujte podľa dôkazov z prenosu.
Vyhodnocujte zmenu výsledku podľa dôkazov z prenosu.

## Overenie offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` využíva uzly na loopback adrese na kontrolu odmietnutia, výslovného použitia staršieho režimu
a výpisu, zlyhaní autorizácie a výslovného povolenia živého pripojenia. Číta tiež uložené
zachytenia a dokazuje, že **ani jeden** nespĺňa `require_modern`Tieto kontroly sa spúšťajú
v ukážkovom CI bez odoslania požiadavky do Microsoft Learn. Chránia správnu interpretáciu
datovaných dôkazov, nie trvalú dostupnosť živej služby.

## Obmedzenia

- dva hostované príklady Foundry Toolbox zostávajú **NEOVERENÉ**: nebol použitý žiadny projektový
  koncový bod ani skutočné prihlasovacie údaje. Pozrite si [lekciu 3.16](../../16-foundry-toolbox/README.md)
  a [pokročilú lekciu Foundry](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Ide o klienta Python pripojeného k jednému verejnému vzdialenému serveru, nie o Inspector,
  VS Code, prehliadač, overeného tenanta ani certifikáciu medzi hostiteľmi.
- Deklarovanie `listChanged` nie je dôkazom doručenia oznámenia.
  Úlohy, aplikácie, autorizácia a vykonávanie nástrojov neboli testované na vzdialenom serveri.
- Pozorovanie z [3. decembra](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  sa uchováva ako história; tieto záznamy pridávajú reprodukovateľné dôkazy bez
  zmeny júlového cieľa kurzu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->