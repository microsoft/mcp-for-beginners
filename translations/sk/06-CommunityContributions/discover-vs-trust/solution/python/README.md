# Objaviť neznamená dôverovať v Pythone

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Overte výpis lokálneho registra, pripnite definície nástrojov schválené človekom
a výstup nástrojov uchovávajte ako citované údaje. Najprv si prečítajte [prehľad cvičenia](../../README.md)
.

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS/Linuxe aktivujte pomocou `source .venv/bin/activate` namiesto toho. Jedinou
pripnutou závislosťou je MCP SDK 2.3.0. Kontrola schémy používa `jsonschema`, ktoré SDK
už inštaluje.

## Spustenie

```powershell
python -W error client.py
```

Klient overí tri výpisy v `fixtures`, spustí `server.py` cez
stdio trikrát a vypíše správu JSON. Porovnajte ju s
[očakávaným výstupom](../../README.md#run-the-lab).

Voliteľné cvičenie je úrovne Beta a je voliteľné. Každé spustenie spustí testovaciu službu na voľnom
`127.0.0.1` porte a potom ju zastaví:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Súbory

| Súbor | Účel |
| --- | --- |
| `trust_gate.py` | Overenie výpisu, zosúladenie balíka, zoznam povolených položiek viazaný na pôvod, hashovanie definícií, brána nástrojov a citovaný výstup |
| `server.py` | Testovacia služba `MCPServer` . Spustite ju pomocou `--variant trusted` alebo `--variant changed` cez stdio. Pri voliteľnom cvičení ju `loopback_http` poskytuje na `127.0.0.1` spolu s katalógom AI a kartou servera. |
| `client.py` | Postup v troch spusteniach |
| `server_card.py` | Získanie karty, jej overenie a porovnanie vo voliteľnom cvičení Beta s `server/discover` |
| `server_card_elective.py` | Spustí voliteľné cvičenie pre jeden variant karty |
| `skill_gate.py` | Brána na strane hostiteľa vo voliteľnom cvičení Skills: kontroly manifestu, schválenia viazané na pôvod, lenivé overené čítanie a `allowed-tools` oprávnenia |
| `fixtures/skills.json` | Tri zaznamenané `skills/list` snímky: dôveryhodná, s pridaným súborom a so zmeneným opisom |
| `test_discover_vs_trust.py` | 37 offline testov |
| `fixtures/` | Platný výpis, neplatný výpis, výpis s nesprávnym menným priestorom a lokálne metadáta balíka s jeho `mcp-name` značkou |
| `schema/` | Pripnuté schémy registra a karty servera, ich licencie a [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) s adresami URL, revíziami a hashmi SHA-256 |

## Overenie

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Očakávajte 37 úspešných testov. Môžete ich spustiť aj pomocou
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testy nepoužívajú sieť okrem `127.0.0.1` a testovacia služba
nikam nezapisuje. Väčšina testov sa pripája k serveru v tom istom procese. Testy vo voliteľnom cvičení
spúšťajú HTTP testovaciu službu na voľnom porte loopback rozhrania a testy zdokumentovaných skriptov
spúšťajú `client.py` a `server_card_elective.py` ako podprocesy, pričom
upozornenia sa považujú za chyby.

| Trieda testov | Čo dokazuje |
| --- | --- |
| `ListingTests` | Platný výpis prejde. Neplatný výpis nevyhovuje pripnutej schéme a výpis s nesprávnym menným priestorom nevyhovuje z hľadiska menného priestoru a vlastníctva. Odmietnu sa podobné menné priestory, nezhody balíkov, nesprávne značky npm alebo OCI, rozsahy verzií a zmenené bajty schémy. |
| `DiscoveryIsNotPermissionTests` | Objavený nástroj nemožno volať, kým nie je v zozname povolených položiek. `readOnlyHint` samo osebe neudeľuje schválenie. Schválenie sa riadi nakonfigurovaným pôvodom, nie `serverInfo`. |
| `ToolPoisoningTests` | Nezmenená definícia prejde. Zmenený opis, nový nástroj alebo zmena iba v anotácii sa zablokujú, kým ich človek neschváli. Zmenený výstup a vložený text zostávajú citovanými údajmi s uvedeným pôvodom. |
| `ServerCardElectiveTests` | Voliteľné cvičenie Beta: presná karta sa zhoduje s `server/discover` a neudeľuje nič; karta s odchýlkou nevyhovuje v porovnaní s `server/discover`, neplatná karta nevyhovuje schéme, obyčajné HTTP mimo loopback rozhrania sa odmietne a položka katalógu musí obsahovať presne jedno z `url` alebo `data`. |
| `DocumentedScriptsTests` | Oba skripty sa spustia pomocou `-W error`, nič nevypíšu na stderr a vypíšu kľúčové výsledky. |

Späť na [prehľad cvičenia](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->