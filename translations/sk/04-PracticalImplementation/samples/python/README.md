# Praktický server a klient v Pythone

Táto lekcia vychádza z [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython `3.13.17`, oficiálneho `mcp` SDK `2.3.0`a pytest `9.2.0`.
Toto je jedna z možností v [lekcii praktickej implementácie](../../README.md):
na lekciu si vyhraďte 60–120 minút, bez času na nastavenie a sťahovanie. Mali by ste
vedieť spúšťať Python a rozumieť nástrojom a zdrojom.
Spustíte klienta, vysledujete volanie nástroja a rozlíšite výzvu od
odpovede modelu.
SDK je knižnica na tvorbu aplikácie MCP. Šablóna zdroja
opisuje skupinu adries zdrojov, napríklad `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) sprístupňuje tieto funkcie:

| Typ | Názov alebo URI | Účel |
| --- | --- | --- |
| Nástroj | `completion` | Vrátiť simulovanú odpoveď z `demo-model` |
| Nástroj | `add` | Sčítať dve celé čísla |
| Zdroj | `models://` | Opísať lokálny demonštračný model |
| Šablóna zdroja | `greeting://{name}` | Vrátiť personalizovaný pozdrav |
| Výzva | `review_code` | Vytvoriť výzvu na kontrolu kódu |

Žiadny poskytovateľ modelu sa nekontaktuje. Parametre teploty a počtu tokenov sú
ilustračné vstupy, nie dôkaz skutočného generovania alebo používania modelu.
Tokeny sú časti textu, ktoré model používa; teplota zvyčajne ovplyvňuje,
ako rôznorodé sú odpovede modelu. Ani jedno z týchto nastavení túto simuláciu nemení.

## Inštalácia a spustenie

V tomto adresári použite cieľový interpreter Pythonu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) spustí a ukončí vlastný podproces servera pomocou
toho istého interpreteru Pythonu. Nespúšťajte ďalší server v samostatnom termináli.
Vypíše JSON obsahujúci zistenú verziu, názvy nástrojov, súčet, `12`,
simulované dokončenie, opis modelu, pozdrav a výzvu na kontrolu.
Napríklad vyhľadajte `"sum": "12"` a `"greeting": "Hello, MCP Explorer!"`.

Ak je aktivácia zablokovaná, spustite
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
a potom `.\.venv\Scripts\python.exe client.py` bez aktivácie. Na
testy nižšie použite ten istý interpreter. Ak import zlyhá, skontrolujte, či sa
inštalácia podarila pre interpreter, ktorým sa spúšťa klient.

**Obmedzenie systému Windows:** Zisťovanie vypršalo počas testovania s Pythonom
`3.13.14` a `mcp` `2.3.0`Vyššie uvedené nastavenie zruší vyrovnávaciu pamäť výstupu klienta, ale
SDK nepreposiela `PYTHONUNBUFFERED` tomuto procesu
výslovne nakonfigurujte `env={"PYTHONUNBUFFERED": "1"}` v
`StdioServerParameters` alebo pridajte `-u` pred skript servera do jeho argumentov Pythonu.
Ani jedna z týchto zmien nie je overeným riešením časových limitov pri stránkovaní.

Ak chcete umožniť inému klientovi stdio spustiť server, nakonfigurujte `python server.py`.
Priame spustenie tohto príkazu čaká na správy MCP cez štandardný
vstup/výstup (stdio). Záznamy servera sa zapisujú na štandardný chybový výstup (stderr), nikdy nie na
štandardný výstup (stdout), ktorý prenáša protokolové správy. Táto ukážka nemá vzdialený
poslucháč ani OAuth. OAuth je rámec na udeľovanie prístupu k
službám.

## Pochopenie zisťovania v aktuálnom protokole

Zisťovanie umožňuje klientovi zistiť, čo server podporuje. Klient vyberá
`mode="2026-07-28"` tak, aby nemohol potichu použiť staršiu
verziu. V SDK `2.3.0`, výber verzie zároveň vopred vyplní lokálny výsledok zisťovania
Samotné volanie `session.discover()` môže vrátiť tento uložený výsledok
bez dopytovania servera. Ak chcete skontrolovať skutočný server, klient odošle
`session.send_discover`, overí odpoveď, skontroluje ponúkanú verziu
a potom použije túto odpoveď.

Následné požiadavky obsahujú verziu protokolu a metadáta klienta,
informácie identifikujúce klienta. V tomto modernom postupe nedochádza k `initialize` /
`notifications/initialized` výmenám.

## Spustenie testov

```powershell
python -m pytest -q tests
```

Päť kontrol spúšťa skutočné servery SDK, testuje všetky funkcie, odmieta
nepodporované modely a nesprávne argumenty, spúšťa oboch zdokumentovaných klientov
a overuje metadáta výsledkov surového stdio a chyby nepodporovanej verzie.
Testovacia sada pokrýva aj
[server a klient stránkovania](../../pagination/README.md), vrátane všetkých
strán, zastaraných a neplatných kurzorov a chýbajúcich zdrojov.

## Preskúmanie servera

Postupujte podľa [pokynov na nastavenie CLI nástroja Inspector](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Nechajte virtuálne prostredie aktívne, aby Inspector spustil ten istý interpreter
a nainštalované SDK.

## Kontrola a pokračovanie

Nájdite `add` v [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) a jeho volanie v [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Prečo nie je `review_code` sama osebe kontrolou kódu? Vráti výzvu; ne
volá model.

Klient zisťuje server a používa jeho nástroje, zdroje a výzvu.
Odpoveď na dokončenie je simulovaná, nevygeneroval ju model. Vráťte sa k
tomuto [cvičeniu v lekcii](../../README.md#exercise) alebo vyskúšajte
[stránkovanie](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->