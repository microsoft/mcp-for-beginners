# Praktický server a klient v jazyku Python

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython `3.13.17`, oficiálne `mcp` SDK `2.3.0`a pytest `9.2.0`.
Toto je jedna z možností v [lekcii praktickej implementácie](../../README.md):
na lekciu si vyhraďte 60–120 minút, bez času na prípravu a sťahovanie. Mali by ste
vedieť spúšťať programy v jazyku Python a rozumieť nástrojom a zdrojom.
Spustíte klienta, vysledujete volanie nástroja a rozlíšite prompt od
odpovede modelu.
SDK je knižnica na vytváranie aplikácií MCP. Šablóna zdroja
opisuje skupinu adries zdrojov, napríklad `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) sprístupňuje tieto funkcie:

| Typ | Názov alebo URI | Účel |
| --- | --- | --- |
| Nástroj | `completion` | Vráti simulovanú odpoveď z `demo-model` |
| Nástroj | `add` | Sčíta dve celé čísla |
| Zdroj | `models://` | Opíše lokálny ukážkový model |
| Šablóna zdroja | `greeting://{name}` | Vráti osobný pozdrav |
| Prompt | `review_code` | Vytvorí prompt na kontrolu kódu |

Nepoužíva sa žiadny poskytovateľ modelu. Parametre teploty a počtu tokenov sú
ilustračné vstupy, nie dôkaz skutočného generovania ani používania modelu.
Tokeny sú časti textu, ktoré používa model; teplota zvyčajne ovplyvňuje
mieru rozmanitosti odpovedí modelu. Ani jedno z týchto nastavení túto simuláciu nemení.

## Inštalácia a spustenie

V tomto adresári použite cieľový interpret Pythonu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) spustí a ukončí vlastný podproces servera pomocou
toho istého interpreta Pythonu. Nespúšťajte ďalší server v samostatnom termináli.
Vypíše JSON obsahujúci zistenú verziu, názvy nástrojov, súčet `12`,
simulované dokončenie, opis modelu, pozdrav a prompt na kontrolu.
Napríklad vyhľadajte `"sum": "12"` a `"greeting": "Hello, MCP Explorer!"`.

Ak je aktivácia zablokovaná, spustite
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
a potom `.\.venv\Scripts\python.exe client.py` bez aktivácie. Na
testy nižšie použite ten istý interpret. Ak sa import nepodarí, skontrolujte, či sa
inštalácia úspešne dokončila pre interpret, ktorým sa spúšťa klient.

**Obmedzenie systému Windows:** Počas testovania s Pythonom vypršal časový limit zisťovania
`3.13.14` a `mcp` `2.3.0`. Vyššie uvedené nastavenie zruší ukladanie výstupu klienta do vyrovnávacej pamäte, no
SDK neodovzdáva `PYTHONUNBUFFERED` podprocesu servera. Ak chcete vypnúť ukladanie výstupu tohto
procesu do vyrovnávacej pamäte, výslovne nastavte `env={"PYTHONUNBUFFERED": "1"}` v
`StdioServerParameters` alebo pridajte `-u` pred skript servera v argumentoch Pythonu.
Žiadna z týchto zmien nie je overenou opravou časových limitov stránkovania.

Ak chcete, aby iný klient stdio mohol spustiť server, nastavte `python server.py`.
Pri priamom spustení tohto príkazu sa čaká na správy MCP cez štandardný
vstup/výstup (stdio). Záznamy servera sa posielajú na štandardný chybový výstup (stderr), nikdy nie na
štandardný výstup (stdout), cez ktorý sa prenášajú správy protokolu. Táto ukážka nemá vzdialený
server ani OAuth. OAuth je rámec na udeľovanie prístupu k
službám.

## Zoznámte sa so zisťovaním podľa aktuálneho protokolu

Zisťovanie umožňuje klientovi zistiť, čo server podporuje. Klient vyberie
`mode="2026-07-28"` verziu, aby nemohol potichu používať staršiu
verziu. V SDK `2.3.0`výber verzie zároveň predvyplní lokálny výsledok zisťovania
Voľanie `session.discover()` samostatne môže vrátiť tento uložený výsledok
bez dopytovania servera. Ak chce klient overiť skutočný server, odošle
`session.send_discover`, overí odpoveď, skontroluje ponúkanú verziu
a potom použije túto odpoveď.

Následné požiadavky obsahujú verziu protokolu a metadáta klienta, teda
informácie identifikujúce klienta. V tomto modernom postupe nedochádza k `initialize` /
`notifications/initialized` výmene.

## Spustenie testov

```powershell
python -m pytest -q tests
```

Päť kontrol spúšťa skutočné servery SDK, testuje všetky funkcie, odmieta
nepodporované modely a nesprávne formátované argumenty, spúšťa oboch zdokumentovaných klientov
a overuje metadáta nespracovaných výsledkov stdio a chyby nepodporovanej verzie.
Sada testov zahŕňa aj
[server a klient stránkovania](../../pagination/README.md), vrátane všetkých
stránok, neaktuálnych a neplatných kurzorov a chýbajúcich zdrojov.

## Kontrola servera

Postupujte podľa pokynov na [nastavenie CLI Inspector](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Nechajte virtuálne prostredie aktívne, aby Inspector spustil rovnaký interpret
a nainštalované SDK.

## Kontrola a pokračovanie

Nájdite `add` v [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) a jeho volanie v [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Prečo samotné `review_code` nie je kontrolou kódu? Vráti prompt; ne
volá model.

Klient zistí možnosti servera a používa jeho nástroje, zdroje a prompt.
Odpoveď dokončenia je simulovaná, negeneruje ju model. Vráťte sa k
cvičeniu v [lekcii](../../README.md#exercise) alebo vyskúšajte
[stránkovanie](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->