# Spusťte názorné scénáře

Tato lokální aplikace procvičuje vyhledávání referencí zákaznické podpory,
vyhledávání školicích případů ze zdravotnictví a finanční výpočty pomocí
oficiálního Python SDK MCP. Všechna testovací data jsou smyšlená. Aplikace nevolá model,
neodesílá požadavek ani nezískává přístup k elektronickému zdravotnímu záznamu (EHR), nečiní finanční
rozhodnutí ani nepoužívá externí službu.

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je lokální cvičení k lekci [Poučení z raného zavádění](../../README.md).
Na spuštění a prohlédnutí si vyhraďte 10–15 minut, bez instalace Pythonu a
stahování závislostí.

Nadřazená lekce vysvětluje stdio, JSON-RPC, schémata a další pojmy MCP.
V Pythonu dekorátor zaregistruje funkci u serveru a model Pydantic
popisuje a ověřuje strukturovaná data.

## Výukové cíle

- Spustit klienta a určit výsledky jeho tří syntetických nástrojů.
- Vysvětlit, proč získaný prompt sám o sobě nevynucuje kontrolu člověkem.

## Požadavky

- Python 3.10 nebo novější; výchozím prostředím příkladu je CPython `3.13.17`.
- `mcp==2.3.0`, jehož verze je připnutá v `requirements.txt`.
- `pytest==9.2.0` pro testy, připnutý v `requirements-test.txt`.

Verze SDK a protokolu se liší.

## Instalace a spuštění

Otevřete terminál v kořenovém adresáři repozitáře a přejděte do adresáře ukázky:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

V PowerShellu v systému Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

V systému macOS nebo Linux přejděte do `07-LessonsfromEarlyAdoption/samples/python`,
použijte `python3` k vytvoření prostředí a spusťte `export PYTHONUNBUFFERED=1`a
nahraďte `.\.venv\Scripts\python.exe` za `./.venv/bin/python`.
Nejsou potřeba žádné přihlašovací údaje. Klient spustí a ukončí podproces stdio;
nezůstane po něm spuštěná síťová služba, která by naslouchala.

Při úspěšném spuštění klient vypíše JSON obsahující mimo jiné tyto hodnoty:
a další pole:

| Pole | Očekávaná hodnota |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Testovací příkaz by měl skončit s nenulovým počtem úspěšných testů a bez
chyb. Klient v jednom spuštění zavolá tři nástroje, načte prostředek a získá
prompt ke kontrole; nevolá model.

Spusťte `server.py` přímo pouze při připojování klienta MCP přes stdio. Čeká na
JSON-RPC na stdin; nejde o interaktivní terminálovou aplikaci. Nikdy nevypisujte
diagnostiku na stdout, protože tento proud přenáší zprávy protokolu.

## Řešení problémů

- **Python nebyl nalezen:** Nainstalujte Python a znovu otevřete terminál; ověřte jej pomocí
  `python --version` (nebo `python3 --version` v systému macOS/Linux) a zkontrolujte výsledek.
- **Závislost nelze nainstalovat:** Zkontrolujte připojení k síti a dostupnost balíčků,
  a poté znovu spusťte instalační příkaz v adresáři ukázky. Soubory
  požadavků připínají přímé závislosti, ale ne všechny tranzitivní závislosti.
- **Modul nebyl nalezen:** Instalaci i příkazy klienta spouštějte pomocí Pythonu z
  virtuálního prostředí, nikoli systémového interpretu.
- **Zdá se, že server čeká:** Ukončete přímo spuštěný `server.py` pomocí
  Ctrl+C a místo toho spusťte `client.py` Server očekává zprávy protokolu na
  stdin, nikoli psané příkazy.
- **`server/discover` vyprší časový limit:** Ověřte, že je nastaveno `PYTHONUNBUFFERED=1` v terminálu, a zkuste klienta spustit znovu. Není jisté, zda to pomůže: SDK
  tuto proměnnou nepředává podprocesu serveru a k vypršení časového limitu docházelo i
  při jejím nastavení. Pokud problém přetrvává, zaznamenejte celou chybu, verzi Pythonu
  a verze nainstalovaných balíčků. Nepřipnuté tranzitivní závislosti se mohou
  mezi instalacemi lišit.
  K testu dojde k chybě nebo se výstup liší
- **Zkontrolujte verze Pythonu a nainstalovaného SDK:** a přečtěte si nahlášenou chybu.
  Čtení implementace

## server.py

[registruje nástroje, prostředek a prompt pomocí](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) dekorátorů. Modely Pydantic vytvářejí schémata strukturovaného výstupu nástrojů.
`MCPServer` Typy
Pythonu `Literal` omezují vstupy podpory a zdravotnictví na konkrétní
hodnoty; schémata řetězců desetinných čísel omezují finanční vstupy. Server vrací
explicitní chyby nástrojů pro neplatné vstupy. Anotace nástrojů popisují jejich chování,
ale neudělují ani nevynucují oprávnění.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) používá vlastní prostředí `sys.executable` pro
podproces. Pouze režim klienta s připnutou verzí v tomto SDK zajišťuje syntetické zjišťování,
proto výslovně odesílá `server/discover`, ověřuje vrácené verze
a přebírá skutečný výsledek. Žádné uložené zjištění se nepovažuje za důkaz.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) pokrývá obě témata podpory,
zdravotnický případ, všechny inzerované primitivní prvky, přesné hranice ztrát a zaokrouhlování,
neplatné argumenty, chybějící prostředek `-32602`, zdokumentovaného
klienta, nezpracovaná metadata moderního výsledku a nepodporovanou verzi `-32022`.

## Původ a omezení

Registrace vychází z oficiálního zdrojového kódu na adrese
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Příklad nástroje a prostředku](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Příklad promptu](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementace klienta](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementace zjišťování a přebírání](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Doménová testovací data a aritmetické příklady jsou původní výukové ukázky, nikoli převzaté
implementace zákazníků ani klinické či/finanční modely. Testovalo se pouze lokální stdio. HTTP, ověřování, nasazení, směrování modelů, dodržování předpisů, externí
servery a spouštění mimo Windows se netestovaly. Zpětná kompatibilita SDK
není těmito testy vypnutá ani pokrytá.
Zpětná kompatibilita SDK není těmito testy vypnutá ani pokrytá.

## Shrnutí a další kroky

Vraťte se ke [třem scénářům](../../README.md#three-illustrative-scenarios)
a porovnejte jejich popisy s výstupem. Ukázka načítá syntetická
data a prompt ke kontrole; nevynucuje schválení ani nevolá model. Poté
zkuste ověřovací otázky v nadřazené lekci.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->