# Vytvárajte pracovné postupy MCP pomocou Microsoft Foundry Toolkit

Predchádzajúca lekcia v rámci cesty: [Modul 07: Poučenia z prvého nasadenia](../07-LessonsfromEarlyAdoption/README.md).
Uplatnite koncepty MCP v agentovi prehliadača, serveri počasia a pracovnom postupe s
autorizovaným Gitom/a editorom.
Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ide o **stredne pokročilé** rozšírenie cesty pre začiatočníkov. Najprv absolvujte
predchádzajúce lekcie o klientoch MCP, serveroch a nástrojoch. Každé laboratórne cvičenie trvá
**45–90 minút**, bez času na inštaláciu softvéru, sťahovanie a prípadné
zriaďovanie cloudových prostriedkov. Cvičenia na seba nadväzujú; stránka Inspector je
voliteľný referenčný materiál používaný v cvičeniach 2 až 4.

Agent **je** aplikácia, ktorá pomocou modelu a nástrojov vykonáva
úlohu. Hostiteľ **spúšťa agenta, klient MCP** ho pripája k **serveru** a server sprístupňuje funkcie, napríklad nástroje. Nástroj vykonáva
**operáciu**, a server poskytuje možnosti, ako sú nástroje. Nástroj vykonáva
operáciu; prostriedok poskytuje údaje a výzva dodáva opakovane použiteľnú šablónu správy.
Šablóna **nasadenia** je pomenovaná inštancia modelu u vášho poskytovateľa.
Napríklad agent v laboratórnom cvičení s prehliadačom v Pythone je hostiteľ, `mcp.Client` je
klient a adaptér prehliadača je server.
**stdio** prepája lokálneho klienta a server prostredníctvom štandardného vstupu a výstupu.
Streamable HTTP namiesto toho používa požiadavky HTTP; `127.0.0.1` je aktuálna
adresa spätnej slučky počítača, nie adresa verejnej siete.

## Cesta učenia

| Cvičenie | Čo sa naučíte | Spustiteľná ukážka |
| --- | --- | --- |
| [1: Preskúmanie modelov a agentov](lab1/README.md) | Porovnajte nasadenia, navrhujte výzvy a určite hranice hostiteľa/klienta/a servera | V tomto cvičení, ktoré používa iba používateľské rozhranie, nie je server MCP |
| [2: Pripojenie agenta prehliadača](lab2/README.md) | Vyhľadajte nástroje, automatizujte Chromium a prekladajte volania nástrojov na požiadavky poskytovateľa modelu | [Adaptér prehliadača a agent](lab2/code/README.md) |
| [3: Vytvorenie servera počasia](lab3/README.md) | Zverejňujte typované nástroje, prostriedky a výzvy; ladte stdio a HTTP | [Ukážka počasia](lab3/code/weather_mcp/README.md) |
| [4: Automatizácia vývojového pracovného postupu](lab4/README.md) | Povoľte klonovanie z GitHubu a spúšťanie editora; testujte bez externých zápisov | [Git/ukážka editora](lab4/code/github_mcp_server/README.md) |

Pôvodné [video workshopu](https://youtu.be/r34Csn3rkeQ) a snímky obrazovky
predchádzajú tejto migrácii. Používajte priložený kód a príkazy namiesto
rekonštruovania starých súborov šablón Toolkit.

## Verzie a predpoklady

Reprodukovateľná základná konfigurácia používa CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, a voliteľný Inspector **2.18.0** s Node.js **26.14.0 LTS**.
Pripnuté verzie poskytovateľa modelu a knižnice prehliadača sú otestované a dostupné verzie,
nie tvrdenia o tom, že ide o najnovšie vydané balíky.

Najprv nainštalujte Python a Git. Na vizuálne cvičenia nainštalujte VS Code,
rozšírenia Python a Python Debugger a
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot je voliteľný. Na predvolené pracovné postupy prehliadača a
počasie/ani na automatizované testy nepotrebujete prostriedok Azure ani prihlasovacie údaje.

**Microsoft Foundry** je aktuálny názov produktu. Označenia v používateľskom rozhraní Toolkit a
dostupnosť poskytovateľa závisia od verzie rozšírenia a účtu. Názov nasadenia
modelu patrí k vášmu prostriedku; nenahrádzajte ho názvom modelu zo
starej snímky obrazovky. Voliteľný agent používa
[Azure OpenAI v rámci rozhrania API v1 služby Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
na adrese `/openai/v1/`, nie ukončený koncový bod GitHub Models ani zastarané predbežné rozhranie API.

## Inštalácia a testovanie celého modulu

Tieto príkazy PowerShellu spúšťajte z tohto adresára. Krátka cesta k virtuálnemu prostrediu
obchádza zastaraný maximálny limit dĺžky cesty v systéme Windows v rámci `pywin32` závislosti.
Použite nové prostredie namiesto opätovného použitia interpreta z iného projektu.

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
V systémoch macOS/a Linux použite `python3`, krátku cestu, napríklad `/tmp/mcp10-env`, a toto
prostredie `bin/python`; systémové predpoklady Playwrightu v systéme Linux môžu vyžadovať
`python -m playwright install --with-deps chromium`.

Priložené súbory zámku zaznamenávajú presné verzie závislostí a kontrolné súčty. Ako
alternatívu k pip nainštalujte uv **0.13.10** a spustite:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Ide o lekcie spúšťané zo zdrojového kódu, nie o nainštalované distribúcie Pythonu. Ak
nie je dostupný server balíkov, použite schválené zrkadlo alebo vyriešte problém
TLS; nevypínajte overovanie certifikátov. Pozrite si
[nastavenie Inspector](inspector/README.md) pre jeho voliteľný postup zostavenia zo zdrojového kódu.

### Zmena závislostí

Udržiavajte `pyproject.toml`, `uv.lock`, ako aj `requirements.lock` v súlade. Po
zámernej zmene závislostí použite zdokumentovanú verziu uv na opätovné vygenerovanie
oboch súborov zámku z tohto adresára:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

V prípade potreby aktualizujte vyššie uvedený základný prehľad verzií. Pracovný postup overovania ukážky
kontroluje, či sa manifest zhoduje s `uv.lock` a či súbor s kontrolnými súčtami
požiadaviek zodpovedá zmrazenému exportu. Potom otestuje oba zdokumentované spôsoby inštalácie
v samostatných čistých prostrediach vrátane testov lokálneho klienta HTTP/a servera
a predvoleného toku lokálnej stránky agenta prehliadača. Tieto kontroly
neoverujú voliteľný prístup k živému modelu, prihlásenie do Azure ani externé zápisy na GitHub.

## Pochopenie pripojenia

V týchto príkladoch zisťovanie umožňuje klientovi získať informácie o identite servera,
podporovaných verziách a funkciách. Klient použije
`Client(..., mode="2026-07-28")` a potom
`client.session.send_discover("2026-07-28")`, overí typovanú odpoveď
a prijme ju. Tým sa obíde syntetická vyrovnávacia pamäť zisťovania naplnená
režimom explicitnej verzie. Overí sa inzerovaná verzia a nikdy sa neprejde späť na
. SDK 2.3.0 spracúva metadáta verzie pre jednotlivé požiadavky, možností klienta `initialize`a identity, hlavičky HTTP
a identitu servera, `Mcp-Method`/`Mcp-Name` pokyny pre vyrovnávaciu pamäť a
. Každá požiadavka HTTP je samostatná; `resultType`v príkladoch sa nepoužíva
, obnoviteľné SSE ani implicitný stav pripojenia. `Mcp-Session-Id`Testy pokrývajú trasy SDK pre nástroje, prostriedky a výzvy. Používajú

syntetické údaje o počasí, dočasné lokálne úložisko Git, zachytené volanie editora
a simulované odpovede poskytovateľa. Nevytvárajú úložiská GitHub,
neotvárajú editor, nenasadzujú do Azure ani nespôsobujú náklady na model.
Bezpečné pripojenie a nasadzovanie

## Pri nástrojoch pre počítač uprednostnite stdio. HTTP sa viaže iba na

; jeho zoznam povolených hostiteľov `127.0.0.1`a pôvodov/je povolený. Agent hostovaný v cloude sa nedokáže pripojiť k vašej lokálnej adrese
spätnej slučky. Servery HTTP v cvičeniach nemajú overovanie a nie sú určené do
produkcie. Nevystavujte ich cez verejné tunely ani nemeňte adresu naviazania
na
ako skratku. `0.0.0.0` V produkcii implementujte TLS, autorizáciu MCP s tokenmi viazanými na príjemcu,

povolenia nástrojov pre jednotlivých používateľov, explicitný zoznam povolených pôvodov, kvóty, časové limity
a izolovaných pracovníkov. Nepreposielajte prihlasovacie údaje poskytovateľa serverom MCP ani
nepovažujte text stránky servera
za oprávnenie na vykonanie zmien. Pred nasadením si prečítajte/odporúčané postupy zabezpečenia MCP
[.](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
Riešenie problémov

## Ak

- nie je verzia 3.13.17, nainštalujte túto verziu a pred inštaláciou súboru zámku `python --version` znovu vytvorte
  prostredie.
- Ak Chromium nie je nainštalované, znova spustite príkaz `playwright install chromium` pomocou
  toho istého `$python` interpreta, ktorým spúšťate agenta.
- Ak sa port 3001 už používa, pred spustením ďalšieho servera zastavte ten druhý alebo nastavte
  a aktualizujte adresu URL klienta. `PORT` Ak
- vyprší časový limit, skontrolujte verziu Pythonu, prostredie a chyby `server/discover` servera. Spustenie sa nepovažuje za úspešné, kým sa nedokončí zisťovanie.
  Test používajúci prípravok nedokazuje, že funguje živý poskytovateľ, klonovanie z GitHubu
- alebo hostiteľ počítača. Voliteľné živé kroky jednotlivých cvičení vykonajte samostatne.
  Ďalšie kroky

## Začnite

cvičením 1 [. Po cvičení 4 pokračujte na](lab1/README.md)Modul 11: Praktické laboratórne cvičenia so serverom MCP
[Modul 11: Praktické laboratórne cvičenia so serverom MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->