# Spustenie názorných scenárov

Táto lokálna aplikácia demonštruje načítanie referencií zákazníckej podpory,
načítanie tréningových prípadov v zdravotníctve a finančné výpočty pomocou
oficiálneho Python SDK MCP. Všetky testovacie údaje sú vymyslené. Aplikácia nevolá model,
neodosiela tiket ani nepristupuje k elektronickému zdravotnému záznamu (EHR), nerobí finančné
rozhodnutie ani nepoužíva externú službu.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je lokálne cvičenie k lekcii [Poučenia z raného prijatia](../../README.md).
Na spustenie a preskúmanie si vyhraďte 10 až 15 minút, bez inštalácie Pythonu a
sťahovania závislostí.

Nadradená lekcia vysvetľuje stdio, JSON-RPC, schémy a ďalšie pojmy MCP.
V Pythone dekorátor zaregistruje funkciu na serveri a model Pydantic
opisuje a overuje štruktúrované údaje.

## Ciele učenia

- Spustiť klienta a identifikovať výsledky jeho troch syntetických nástrojov.
- Vysvetliť, prečo načítaná výzva sama osebe nevynucuje kontrolu človekom.

## Požiadavky

- Python 3.10 alebo novší; základnou verziou v príklade je CPython `3.13.17`.
- `mcp==2.3.0`, pripnutý v `requirements.txt`.
- `pytest==9.2.0` pre testy, pripnutý v `requirements-test.txt`.

Verzie SDK a protokolu sú oddelené.

## Inštalácia a spustenie

Otvorte terminál v koreňovom adresári úložiska a potom prejdite do adresára ukážky:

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

V systéme macOS alebo Linux prejdite do `07-LessonsfromEarlyAdoption/samples/python`,
použite `python3` na vytvorenie prostredia, spustite `export PYTHONUNBUFFERED=1`, a
nahraďte `.\.venv\Scripts\python.exe` za `./.venv/bin/python`.
Nie sú potrebné žiadne prihlasovacie údaje. Klient spustí a ukončí podproces
stdio; nezostane po ňom bežať sieťová služba, ktorá by počúvala na pripojení.

Pri úspešnom spustení klient vypíše JSON obsahujúci tieto hodnoty, okrem
iných polí:

| Pole | Očakávaná hodnota |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Testovací príkaz by sa mal dokončiť s nenulovým počtom úspešných testov a bez
zlyhaní. Klient v jednom spustení zavolá tri nástroje, načíta zdroj a načíta
výzvu na kontrolu; nevolá model.

Spustite `server.py` priamo iba pri pripájaní klienta MCP cez stdio. Čaká na
správy JSON-RPC na stdin; nejde o interaktívnu terminálovú aplikáciu. Nikdy nevypisujte
diagnostiku na stdout, pretože tento prúd prenáša správy protokolu.

## Riešenie problémov

- **Python sa nenašiel:** Nainštalujte Python a znovu otvorte terminál; použite
  `python --version` (alebo `python3 --version` v systéme macOS/Linuxe) na kontrolu.
- **Závislosť sa nedá nainštalovať:** Skontrolujte sieťové pripojenie a dostupnosť balíkov,
  potom znova spustite inštalačný príkaz v adresári ukážky. Súbory
  requirements pripínajú priame závislosti, ale nie všetky tranzitívne balíky.
- **Modul sa nenašiel:** Inštalačný príkaz aj príkaz klienta spúšťajte pomocou Pythonu z
  virtuálneho prostredia, nie systémového interpretra.
- **Zdá sa, že server čaká:** Zastavte priamo spustený `server.py` stlačením
  Ctrl+C a namiesto toho spustite `client.py` Server očakáva správy protokolu na
  stdin, nie zadané príkazy.
- **`server/discover` vyprší časový limit:** Skontrolujte, či je `PYTHONUNBUFFERED=1` nastavená v
  termináli, a skúste klienta znova. Nie je známe, či to pomôže: SDK túto premennú
  nepredáva podprocesu servera a časové limity sa vyskytli aj
  po jej nastavení. Ak problém pretrváva, zaznamenajte úplnú chybu a verziu Pythonu,
  ako aj verzie nainštalovaných balíkov. Nepripnuté tranzitívne závislosti sa môžu
  v jednotlivých inštaláciách líšiť.
- **Test zlyhá alebo sa výstup líši:** Skontrolujte verzie Pythonu a nainštalovaného SDK
  a prečítajte si uvedenú chybu.

## Preskúmanie implementácie

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registruje nástroje, zdroj a výzvu pomocou
`MCPServer` dekorátorov. Modely Pydantic vytvárajú schémy štruktúrovaného výstupu nástrojov.
Typy `Literal` v Pythone obmedzujú vstupy podpory a zdravotníctva na konkrétne
hodnoty; schémy desatinných reťazcov ohraničujú finančné vstupy. Server vracia
explicitné chyby nástrojov pri neplatných vstupoch. Anotácie nástrojov opisujú ich správanie,
ale neudeľujú ani nevynucujú oprávnenia.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) používa vlastný `sys.executable` pre
podproces. V tomto SDK poskytuje syntetické zisťovanie iba režim klienta s pripnutými verziami,
preto explicitne odosiela `server/discover`, overuje vrátené verzie
a preberá skutočný výsledok. Údaje z vyrovnávacej pamäte o zisťovaní sa nepovažujú za dôkaz.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) pokrýva obe témy podpory,
prípad zo zdravotníctva, všetky ponúkané primitíva, presné hranice strát a zaokrúhľovania,
neplatné argumenty, chýbajúci zdroj `-32602`, zdokumentovaného
klienta, nespracované metadáta moderného výsledku a nepodporovanú verziu `-32022`.

## Pôvod a obmedzenia

Registrácia vychádza z oficiálneho zdrojového kódu na adrese
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Príklad nástroja a zdroja](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Príklad výzvy](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementácia klienta](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementácia zisťovania a prevzatia](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Doménové testovacie údaje a aritmetika sú pôvodné učebné príklady, nie skopírované
implementácie zákazníkov ani klinické/či finančné modely. Testovalo sa iba lokálne stdio.
HTTP, overovanie, nasadenie, smerovanie modelov, súlad s predpismi, externé
servery ani spúšťanie mimo Windows sa netestovali. Spätná kompatibilita SDK
nebola týmito testami vypnutá ani pokrytá.

## Zhrnutie a ďalšie kroky

Vráťte sa k [trom scenárom](../../README.md#three-illustrative-scenarios)
a porovnajte ich opisy s výstupom. Ukážka načítava syntetické
údaje a výzvu na kontrolu; nevynucuje schválenie ani nevolá model. Potom
vyskúšajte vedomostný test v nadradenej lekcii.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->