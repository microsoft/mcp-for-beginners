# Vytváranie pracovných postupov MCP pomocou Microsoft Foundry Toolkit

Predchádzajúca lekcia: [Modul 07: Poučenia z prvého nasadenia](../07-LessonsfromEarlyAdoption/README.md).
Využite koncepty MCP v agentovi prehliadača, meteorologickom serveri a pracovnom postupe s
autorizovaným Gitom/a editorom.
Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ide o **stredne pokročilé** rozšírenie kurzu pre začiatočníkov. Najprv dokončite
predchádzajúce lekcie o klientoch MCP, serveroch a nástrojoch. Každé cvičenie trvá
**45–90 minút**, bez započítania inštalácie softvéru, sťahovania a prípadného
zriaďovania cloudových prostriedkov. Cvičenia na seba nadväzujú; stránka Inspector je
voliteľným referenčným materiálom pre cvičenia 2–4.

Agent **agentom** je aplikácia, ktorá pomocou modelu a nástrojov vykonáva
úlohu. Súčasť **hostiteľ** spúšťa agenta, klient MCP **klient** ho pripája k
**serveru**, a server sprístupňuje funkcie, napríklad nástroje. Nástroj vykonáva
operáciu; zdroj poskytuje údaje a výzva dodáva opakovane použiteľnú šablónu správy.
Nasadenie **nasadením** sa označuje pomenovaná inštancia modelu u vášho poskytovateľa.
Napríklad agent Pythonu v cvičení s prehliadačom je hostiteľ, `mcp.Client` je
klientom a adaptér prehliadača je serverom.
**stdio** prepája lokálneho klienta a server pomocou štandardného vstupu a výstupu.
Streamable HTTP namiesto toho používa požiadavky HTTP; `127.0.0.1` je
adresa loopback aktuálneho počítača, nie verejná sieťová adresa.

## Cesta učenia

| Cvičenie | Čo sa naučíte | Ukážka na spustenie |
| --- | --- | --- |
| [1: Preskúmanie modelov a agentov](lab1/README.md) | Porovnajte nasadenia, navrhujte výzvy a určte hranicu medzi hostiteľom,/klientom/a serverom | V tomto cvičení, ktoré používa iba používateľské rozhranie, nie je server MCP |
| [2: Pripojenie agenta prehliadača](lab2/README.md) | Objavujte nástroje, automatizujte Chromium a prekladajte volania nástrojov na volania poskytovateľa modelu | [Adaptér prehliadača a agent](lab2/code/README.md) |
| [3: Vytvorenie meteorologického servera](lab3/README.md) | Zverejňujte typované nástroje, zdroje a výzvy; ladte stdio a HTTP | [Meteorologická ukážka](lab3/code/weather_mcp/README.md) |
| [4: Automatizácia vývojového pracovného postupu](lab4/README.md) | Autorizujte klonovanie z GitHubu a spúšťanie editora; testujte bez externých zápisov | [Git/ukážka editora](lab4/code/github_mcp_server/README.md) |

Pôvodné [video z workshopu](https://youtu.be/r34Csn3rkeQ) a snímky obrazovky
predchádzajú tejto migrácii. Používajte kód a príkazy uložené v repozitári namiesto
obnovovania starých súborov šablón Toolkit.

## Verzie a predpoklady

Reprodukovateľná základná konfigurácia používa CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, a voliteľný Inspector **2.18.0** s Node.js **26.14.0 LTS**.
Verzie poskytovateľa modelu a knižnice prehliadača sú otestované dostupné verzie,
nie tvrdenia, že ide o najnovšie zverejnené balíky.

Najprv nainštalujte Python a Git. Na cvičenia s grafickým rozhraním nainštalujte VS Code,
rozšírenia Python a Python Debugger a
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot je voliteľný. Pre predvolené postupy s prehliadačom a počasím ani pre automatizované testy
prehliadača/a počasia nie je potrebný prostriedok Azure ani prihlasovacie údaje.

**Microsoft Foundry** je aktuálny názov produktu. Označenia v používateľskom rozhraní Toolkitu a
dostupnosť poskytovateľov závisia od verzie rozšírenia a účtu. Názov nasadenia modelu
patrí vášmu prostriedku; nenahrádzajte ho názvom modelu zo
starej snímky obrazovky. Voliteľný agent používa
[Azure OpenAI v rozhraní API v1 služby Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
na adrese `/openai/v1/`, nie už vyradený koncový bod GitHub Models ani zastarané predbežné rozhranie API.

## Inštalácia a testovanie celého modulu

Spustite tieto príkazy PowerShellu z tohto adresára. Krátka cesta k virtuálnemu prostrediu
pomáha obísť zastaraný maximálny limit dĺžky cesty v systéme Windows v `pywin32` závislosti.
Použite nové prostredie, nie interpret z iného projektu.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Očakávajte nenulový počet testov a žiadne zlyhania. Predvolené spustenie agenta otvorí
Chromium, prejde na pribalenú stránku a vypíše `resultType: "complete"` s hodnotou
`structuredContent.title` nastavenou na `MCP browser lesson`. Model sa nevolá.
V systémoch macOS/a Linux použite `python3`, krátku cestu, napríklad `/tmp/mcp10-env`, a dané
prostredie; `bin/python`predpoklady systému Linux pre Playwright môžu vyžadovať
`python -m playwright install --with-deps chromium`.

Zamknuté súbory v repozitári zaznamenávajú presné verzie a hashy závislostí. Ako
alternatívu k pip môžete nainštalovať uv **0.13.10** a spustiť:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Ide o lekcie spúšťané zo zdrojového kódu, nie o nainštalované distribúcie Pythonu. Ak
nie je dostupný hostiteľ balíkov, použite schválené zrkadlo alebo vyriešte problém s TLS;
nevypínajte overovanie certifikátov. Pozrite si
[nastavenie Inspectora](inspector/README.md) a jeho voliteľný postup zostavenia zo zdrojového kódu.

### Zmena závislostí

Udržujte `pyproject.toml`, `uv.lock`, a `requirements.lock` v synchronizácii. Po
zámernej zmene závislostí použite zdokumentovanú verziu uv na opätovné vygenerovanie
oboch zamknutých súborov z tohto adresára:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

V prípade potreby aktualizujte vyššie uvedený základ verzií. Pracovný postup overovania ukážky
kontroluje, či sa manifest zhoduje s `uv.lock` a či sa hashmi overené
požiadavky zhodujú s exportom so zmrazenými verziami. Potom otestuje oba zdokumentované spôsoby inštalácie
v samostatných čistých prostrediach vrátane testov lokálneho HTTP klienta/a servera
a predvoleného toku agenta prehliadača s lokálnou stránkou. Tieto kontroly
neoverujú voliteľný prístup k živému modelu, prihlásenie do Azure ani externé zápisy na GitHub.

## Pochopenie pripojenia

V týchto príkladoch umožňuje zisťovanie klientovi spoznať identitu servera,
podporované verzie a funkcie. Klient použije
`Client(..., mode="2026-07-28")` a potom
`client.session.send_discover("2026-07-28")`, overí typovanú odpoveď
a prevezme ju. Tým sa obíde syntetická vyrovnávacia pamäť zisťovania, ktorú naplnil
režim explicitnej verzie. Overí sa inzerovaná verzia a nikdy sa
nevráti k `initialize`. Verzia SDK 2.3.0 spracúva verziu pre jednotlivé požiadavky, schopnosti klienta
a metadáta identity, hlavičky HTTP `Mcp-Method`/`Mcp-Name` , identitu servera,
pokyny pre vyrovnávaciu pamäť a `resultType`. Každá požiadavka HTTP je samostatná;
príklady nepoužívajú `Mcp-Session-Id`, obnoviteľné SSE ani implicitný stav pripojenia.

Testy pokrývajú trasy SDK pre nástroje, zdroje a výzvy. Používajú
syntetické údaje o počasí, dočasný lokálny repozitár Git, zachytené
volanie editora a simulované odpovede poskytovateľa. Nevytvárajú repozitáre GitHub,
neotvárajú editor, nenasadzujú do Azure ani nespôsobujú náklady na modely.

## Bezpečné pripojenie a nasadzovanie

Pre desktopové nástroje uprednostnite stdio. HTTP sa viaže iba na `127.0.0.1`; zoznam povolených hodnôt Host/a Origin
je zapnutý. Agent hostovaný v cloude sa nedokáže pripojiť k lokálnej adrese
loopback. Laboratórne servery HTTP nemajú overovanie a nie sú určené na produkčné
použitie. Nevystavujte ich cez verejné tunely ani nemeňte adresu naviazania
na `0.0.0.0` ako skratku.

V produkčnom prostredí implementujte TLS, autorizáciu MCP s tokenmi viazanými na cieľovú skupinu,
povolenia nástrojov pre jednotlivých používateľov, explicitný zoznam povolených pôvodov, kvóty, časové limity
a izolované procesy. Nepreposielajte prihlasovacie údaje poskytovateľa serverom MCP ani
nepovažujte text stránky servera/za oprávnenie vykonávať zmeny. Pred nasadením si prečítajte
[najlepšie postupy zabezpečenia MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
.

## Riešenie problémov

- Ak `python --version` nemá verziu 3.13.17, nainštalujte túto verziu a pred inštaláciou zamknutého súboru
  znova vytvorte prostredie.
- Ak Chromium nie je nainštalované, znova spustite príkaz `playwright install chromium` príkaz
  s tým istým `$python` interpretom, ktorým spúšťate agenta.
- Ak sa port 3001 už používa, pred spustením ďalšieho servera zastavte ten druhý
  alebo nastavte `PORT` a aktualizujte adresu URL klienta.
- Ak `server/discover` vyprší časový limit, skontrolujte verziu Pythonu, prostredie a chyby
  servera. Spustenie nie je úspešné, kým sa nedokončí zisťovanie.
- Test používajúci fixture nedokazuje, že funguje živý poskytovateľ, klonovanie z GitHubu
  ani desktopový hostiteľ. Voliteľné kroky pre živé prostredie vykonajte osobitne podľa pokynov každého cvičenia.

## Ďalšie kroky

Začnite [cvičením 1](lab1/README.md). Po cvičení 4 pokračujte na
[Modul 11: Praktické cvičenia so serverom MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->