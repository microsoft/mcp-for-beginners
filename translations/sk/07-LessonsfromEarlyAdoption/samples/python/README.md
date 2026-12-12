# Spustenie ukážkových scenárov

Táto lokálna aplikácia ukazuje načítanie referenčných údajov zákazníckej podpory,
vyhľadávanie tréningových prípadov v zdravotníctve a finančné výpočty prostredníctvom
oficiálnej súpravy SDK MCP pre Python. Všetky testovacie údaje sú vymyslené. Aplikácia nevolá model,
neodošle požiadavku ani nepristupuje k elektronickému zdravotnému záznamu (EHR), nerobí finančné
rozhodnutie ani nepoužíva externú službu.

Táto lekcia sa riadi špecifikáciou [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je miestne cvičenie k lekcii [Poučenia z prvých nasadení](../../README.md).
Na spustenie a preskúmanie si vyhraďte 10–15 minút, bez inštalácie Pythonu a
sťahovania závislostí.

Nadradená lekcia vysvetľuje stdio, JSON-RPC, schémy a ďalšie výrazy MCP.
V jazyku Python dekorátor registruje funkciu na serveri a model Pydantic
opisuje a overuje štruktúrované údaje.

## Ciele vzdelávania

- Spustite klienta a identifikujte výsledky jeho troch syntetických nástrojov.
- Vysvetlite, prečo načítaná výzva sama osebe nezabezpečuje kontrolu človekom.

## Požiadavky

- Python 3.10 alebo novší; základnou verziou príkladu je CPython `3.13.17`.
- `mcp==2.3.0`, ktorého verzia je pripnutá v `requirements.txt`.
- `pytest==9.2.0` pre testy je pripnutá v `requirements-test.txt`.

Verzie SDK a protokolu sú odlišné.

## Inštalácia a spustenie

Otvorte terminál v koreňovom priečinku úložiska a potom prejdite do priečinka so vzorkou:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

V prostredí PowerShell v systéme Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

V systéme macOS alebo Linux prejdite do priečinka `07-LessonsfromEarlyAdoption/samples/python`,
použite `python3` na vytvorenie prostredia, spustite `export PYTHONUNBUFFERED=1`a
nahraďte `.\.venv\Scripts\python.exe` za `./.venv/bin/python`.
Nie sú potrebné žiadne prihlasovacie údaje. Klient spustí a ukončí podproces stdio;
nezostane po ňom bežať sieťová služba, ktorá by počúvala na pripojeniach.

Pri úspešnom spustení klient vypíše JSON obsahujúci okrem iných polí aj tieto hodnoty:
a ďalšie polia:

| Pole | Očakávaná hodnota |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Testovací príkaz by sa mal dokončiť s nenulovým počtom úspešných testov a bez
zlyhaní. Klient v jednom spustení zavolá tri nástroje, načíta prostriedok a načíta
výzvu na kontrolu; nevyvolá model.

Spúšťajte `server.py` priamo iba pri pripájaní klienta MCP cez stdio. Čaká na
správy JSON-RPC na stdin; nejde o interaktívnu terminálovú aplikáciu. Nikdy nevypisujte
diagnostické informácie na stdout, pretože tento prúd prenáša správy protokolu.

## Riešenie problémov

- **Python sa nenašiel:** Nainštalujte Python a znova otvorte terminál; na overenie použite
  `python --version` (alebo `python3 --version` v systéme macOS/či Linuxe) .
- **Závislosť sa nedá nainštalovať:** Skontrolujte prístup k sieti a dostupnosť
  balíka a potom znova spustite inštalačný príkaz v priečinku so vzorkou. Súbory
  požiadaviek pripínajú priame závislosti, nie však všetky tranzitívne balíky.
- **Modul sa nenašiel:** Inštalačný aj klientsky príkaz spúšťajte pomocou Pythonu z
  virtuálneho prostredia, nie systémového interpretera.
- **Zdá sa, že server čaká:** Zastavte priamo spustený `server.py` pomocou
  Ctrl+C a namiesto toho spustite `client.py` . Server očakáva správy protokolu na
  stdin, nie príkazy zadávané z klávesnice.
- **`server/discover` vyprší časový limit:** Skontrolujte, či je v termináli nastavená premenná `PYTHONUNBUFFERED=1` a skúste klienta spustiť znova.
  Nie je známe, či to pomôže: SDK túto premennú neodovzdáva podprocesu
  servera a časové limity vypršali aj vtedy, keď bola nastavená. Ak problém pretrváva,
  zaznamenajte celé chybové hlásenie, verziu Pythonu
  a verzie nainštalovaných balíkov. Nepripnuté tranzitívne závislosti sa môžu
  v jednotlivých inštaláciách líšiť.
- **Test zlyhá alebo sa výstup líši:** Skontrolujte verzie Pythonu a nainštalovaného SDK
  a prečítajte si nahlásenú chybu.

## Prečítajte si implementáciu

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registruje nástroje, prostriedok a výzvu pomocou
`MCPServer` dekorátorov. Modely Pydantic vytvárajú štruktúrované schémy výstupu nástrojov.
Typy jazyka Python `Literal` obmedzujú vstupy podpory a zdravotníctva na konkrétne
hodnoty; schémy finančných vstupov s desatinnými číslami obmedzujú povolené hodnoty. Server vracia
explicitné chyby nástrojov pre neplatné vstupy. Anotácie nástrojov opisujú správanie,
ale neposkytujú ani nevynucujú oprávnenia.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) používa vlastný `sys.executable` prostredia na spustenie
podprocesu. V tomto SDK poskytuje syntetické zisťovanie iba pripnutý režim klienta,
preto výslovne odosiela `server/discover`, overuje vrátené verzie
a preberá skutočný výsledok. Žiadne údaje z vyrovnávacej pamäte zisťovania sa nepovažujú za dôkaz.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) pokrýva obe témy podpory,
prípad zo zdravotníctva, všetky inzerované primitíva, presné hranice strát a zaokrúhľovania,
neplatné argumenty, chýbajúci prostriedok `-32602`, zdokumentovaného
klienta, nespracované metadáta moderného výsledku a nepodporovanú verziu `-32022`.

## Pôvod a obmedzenia

Registrácia vychádza z oficiálneho zdrojového kódu na adrese
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Príklad nástroja a prostriedku](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Príklad výzvy](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementácia klienta](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementácia zisťovania a prevzatia](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Doménové testovacie údaje a aritmetické príklady sú pôvodné výučbové ukážky, nie sú skopírované
zákaznícke implementácie ani klinické/či finančné modely. Testovalo sa iba lokálne stdio.
HTTP, overovanie totožnosti, nasadenie, smerovanie modelov, súlad s predpismi, externé
servery ani spúšťanie mimo Windows neboli testované. Spätná kompatibilita SDK
so staršími verziami nie je vypnutá ani pokrytá týmito testami.

## Zhrnutie a ďalšie kroky

Vráťte sa k [trom scenárom](../../README.md#three-illustrative-scenarios)
a porovnajte ich opisy s výstupom. Vzorka načítava syntetické
údaje a výzvu na kontrolu; nevynucuje schválenie ani nevolá model. Potom
vyskúšajte overovací kvíz v nadradenej lekcii.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->