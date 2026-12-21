# Praktický server a klient v Pythonu

Tato lekce je určena pro [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython `3.13.17`, oficiální `mcp` SDK `2.3.0`a pytest `9.2.0`.
Toto je jedna z možností v [lekci praktické implementace](../../README.md):
Na lekci si vyhraďte 60–120 minut, bez přípravy a stahování. Měli byste
umět spouštět Python a rozumět nástrojům a prostředkům.
Spustíte klienta, vysledujete volání nástroje a rozlišíte prompt od
odpovědi modelu.
SDK je knihovna pro vytváření aplikací MCP. Šablona prostředku
popisuje skupinu adres prostředků, například `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) zpřístupňuje tyto funkce:

| Typ | Název nebo URI | Účel |
| --- | --- | --- |
| Nástroj | `completion` | Vrátí simulovanou odpověď z `demo-model` |
| Nástroj | `add` | Sečte dvě celá čísla |
| Prostředek | `models://` | Popíše místní demonstrační model |
| Šablona prostředku | `greeting://{name}` | Vrátí personalizovaný pozdrav |
| Prompt | `review_code` | Vytvoří prompt pro kontrolu kódu |

Není kontaktován žádný poskytovatel modelu. Parametry teploty a počtu tokenů jsou
pouze ilustrativní vstupy, nikoli důkaz skutečného generování nebo používání modelu.
Tokeny jsou části textu používané modelem; teplota obvykle ovlivňuje
míru rozmanitosti odpovědí modelu. Toto nastavení simulaci nijak nemění.

## Instalace a spuštění

V tomto adresáři použijte cílový interpret Pythonu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) spustí a ukončí vlastní podproces serveru pomocí
stejného interpretu Pythonu. Nespouštějte jiný server v samostatném terminálu.
Vypíše JSON obsahující zjištěnou verzi, názvy nástrojů, součet, `12`,
simulované dokončení, popis modelu, pozdrav a prompt ke kontrole.
Například vyhledejte `"sum": "12"` a `"greeting": "Hello, MCP Explorer!"`.

Pokud je aktivace blokována, spusťte
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
a potom `.\.venv\Scripts\python.exe client.py` bez aktivace. Pro
níže uvedené testy použijte stejný interpret. Pokud se import nezdaří, zkontrolujte, zda instalace proběhla pro interpret, kterým spouštíte klienta.
stejný interpret

**Omezení systému Windows:** Během testování s Pythonem vypršel časový limit zjišťování
`3.13.14` a `mcp` `2.3.0`. Výše uvedené nastavení zabrání ukládání výstupu klienta do vyrovnávací paměti, ale
SDK nepředává `PYTHONUNBUFFERED` podprocesu serveru. Chcete-li vypnout ukládání výstupu
tohoto procesu do vyrovnávací paměti, výslovně nastavte `env={"PYTHONUNBUFFERED": "1"}` v
`StdioServerParameters` nebo přidejte `-u` před skript serveru v argumentech Pythonu
. Žádná z těchto změn není ověřenou opravou časových limitů stránkování.

Chcete-li umožnit jinému klientovi stdio spustit server, nastavte `python server.py`.
Přímé spuštění tohoto příkazu čeká na zprávy MCP přes standardní
vstup/výstup (stdio). Protokoly serveru se zapisují na standardní chybový výstup (stderr), nikdy ne na
standardní výstup (stdout), který přenáší zprávy protokolu. Tento příklad nemá žádný vzdálený
naslouchající proces ani OAuth. OAuth je rámec pro udělování přístupu ke
službám.

## Seznamte se se zjišťováním aktuálního protokolu

Zjišťování umožňuje klientovi zjistit, co server podporuje. Klient vybere
`mode="2026-07-28"` verzi, takže nemůže potichu použít starší
verzi. V SDK `2.3.0`výběr verze také předvyplní místní výsledek zjišťování
. Samotné volání `session.discover()` může vrátit tento uložený výsledek
aniž by se dotázalo serveru. Chcete-li ověřit skutečný server, klient odešle
`session.send_discover`, ověří odpověď, zkontroluje nabízenou verzi
a poté použije tuto odpověď.

Následující požadavky obsahují verzi protokolu a metadata klienta,
tedy informace identifikující klienta. V tomto moderním postupu nedochází k `initialize` /
`notifications/initialized` výměně.

## Spuštění testů

```powershell
python -m pytest -q tests
```

Pět kontrol spustí skutečné servery SDK, otestuje všechny funkce, odmítne
nepodporované modely a chybné argumenty, spustí oba popsané klienty
a ověří metadata výsledků a chyby nepodporovaných verzí v surovém stdio.
Sada také testuje
[server a klient pro stránkování](../../pagination/README.md), včetně všech
stránek, zastaralých a neplatných kurzorů a chybějících prostředků.

## Prohlédněte si server

Postupujte podle pokynů pro [nastavení Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Ponechte virtuální prostředí aktivní, aby Inspector spustil stejný interpret
a použil nainstalované SDK.

## Ověřte a pokračujte

Najděte `add` v [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) a jeho volání v [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Proč není `review_code` samotný kód kontrolou kódu? Vrací prompt; ne
volá model.

Klient zjistí informace o serveru a použije jeho nástroje, prostředky a prompt.
Odpověď dokončení je simulovaná, negeneruje ji model. Vraťte se k
tomuto [cvičení v lekci](../../README.md#exercise) nebo vyzkoušejte
[stránkování](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->