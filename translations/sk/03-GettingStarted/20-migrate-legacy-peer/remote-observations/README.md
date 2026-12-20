# Pozorujte hostovaný endpoint bez predpokladu o jeho revízii

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Miestne migračné laboratórium dokazuje júlové správanie kurzu. Hostovaná služba je
samostatné pozorovanie, nie záruka. Tieto datované záznamy ukazujú verejný
[endpoint Microsoft Learn MCP](https://github.com/MicrosoftDocs/mcp) odpovedajúci
klientovi SDK. Nebol zavolaný žiadny nástroj, neboli poskytnuté žiadne poverenia a nebol použitý žiadny platený
zdroj.

## Pozorované 5. decembra 2026

Klient: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| Začiatok UTC | Režim a dôkazy | Výsledok | Čo to dokazuje |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Moderný povinný](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), jedna `server/discover` požiadavka s júlovým `_meta` | HTTP 200 so správou JSON-RPC `-32601`: `Method 'server/discover' is not available.` Klient sa ukončí s kódom 1 a neodošle žiadnu `initialize`. | Toto overenie nepotvrdilo podporu júlovej verzie. Úspešný stav HTTP sám osebe neznamená úspešnú komunikáciu RPC. Samotná chyba neurčuje, či ide o staršiu revíziu. |
| 01:47:56.823829 | [Explicitný režim legacy](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), samostatné spojenie s `initialize`, `notifications/initialized`a `tools/list` | Pri nadviazaní spojenia sa požadoval dátum 2025-11-25 a server vybral **2025-06-18**. Na jedinej stránke katalógu boli uvedené `microsoft_docs_search`, `microsoft_code_sample_search`a `microsoft_docs_fetch`, bez ďalšieho kurzora. | V zachytenom spojení sa použil dátum 2025-06-18. Výpis nástrojov nepotvrdzuje ich vykonanie, júlové správanie, doručovanie odberov ani podporu rozšírení. |

Moderné zlyhanie je v rámci tohto datovaného pozorovania očakávaným nepodporovaným prípadom,
nie povolením na tiché prepnutie na staršiu verziu. Druhý príkaz nižšie predstavuje samostatnú,
explicitnú voľbu kompatibility. HTTP 401 alebo 403 znamená zlyhanie autorizácie,
nie dôkaz staršieho protokolu; pozorovateľ namiesto zaznamenania
úspešného pozorovania v režime legacy vyhodí chybu.

Ide o dekódované rámce JSON-RPC a pozorovania stavových kódov HTTP, nie o záznam
paketov. `event` záznamy sú poznámky zapisovača. SDK v režime legacy sa tiež pokúsilo o údržbu prenosu; dva
záznamy stavového kódu HTTP 405 neobsahujú metódu RPC a
neumožňujú určiť revíziu protokolu. Ani jeden záznam neobsahuje poverenia HTTP,
súbory cookie ani identifikátory relácie.
Pokyny servera a opisy nástrojov v zachytených údajoch sú nedôveryhodné údaje,
nie pokyny pre čitateľa ani povolenie na volanie nástrojov.

## Zopakujte pozorovanie zámerne

Bežné laboratórne prostredie a CI zostávajú offline. Po
[nastavení Pythonu](../solution/python/README.md#prerequisites-and-setup), spustite z
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Pri vyššie uvedenom pozorovaní očakávajte ukončovací kód **1**, `Wire evidence: unproven`,
a chybu pri zisťovaní. Neskúšajte automaticky znova v režime legacy. Ak chcete zámerne vykonať
samostatné pozorovanie v režime legacy:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Očakávajte ukončovací kód **0** a
`Wire evidence: legacy (initialize negotiated 2025-06-18)` pre zachytenú
verziu služby. Budúce odpovede sa môžu líšiť. Oba príkazy majú celkový časový limit 45 sekúnd
a ukladajú časové značky UTC, verzie klienta a rámce. Pozorovateľ
má pevne nastavený verejný endpoint, nemá možnosť zadať poverenia ani `tools/call` cestu.
Bez `--live`, zlyhá skôr, než sa pripojí alebo zapíše pozorovanie.

Pri opätovnej kontrole vytvorte nový datovaný súbor; neprepisujte historické záznamy,
aby test prešiel. Zmenený výsledok klasifikujte podľa dôkazov z prenosu.

## Overenie offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` používa lokálne loopbackové protistrany na kontrolu odmietnutia, explicitného výpisu v režime legacy,
zlyhaní autorizácie a živého opt-in. Číta tiež potvrdené
záznamy a dokazuje, že **ani jeden** nespĺňa `require_modern`. Tieto kontroly sa spúšťajú
v ukážkovom CI bez požiadavky na Microsoft Learn. Chránia interpretáciu
datovaných dôkazov, nie trvalú dostupnosť živej služby.

## Obmedzenia

- Dva hostované príklady Foundry Toolbox zostávajú **NEOVERENÉ**: nebol použitý projektový
  endpoint ani skutočné poverenie. Pozrite si [lekciu 3.16](../../16-foundry-toolbox/README.md)
  a [pokročilú lekciu Foundry](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Ide o klienta Python voči jednému verejnému vzdialenému serveru, nie o certifikáciu pre Inspector,
  VS Code, prehliadač, autentifikovaný tenant ani komunikáciu medzi hostiteľmi.
- Propagácia `listChanged` nie je dôkazom doručenia oznámenia.
  Úlohy, aplikácie, autorizácia ani vykonávanie nástrojov sa na diaľku neskúšali.
- Pozorovanie z [3. decembra](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  sa uchováva ako história; tieto záznamy pridávajú reprodukovateľné dôkazy bez
  zmeny júlového cieľa kurzu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->