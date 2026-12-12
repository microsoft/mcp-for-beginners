# Objavenie nie je to isté ako dôvera v Pythone

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Overte výpis lokálneho registra, pripnite definície nástrojov schválené používateľom
a výstup nástrojov považujte za citované údaje. Najprv si prečítajte [prehľad laboratória](../../README.md)
.

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS/alebo Linuxe aktivujte pomocou `source .venv/bin/activate` namiesto toho. Jedinou
pripnutou závislosťou je MCP SDK 2.3.0. Kontrola schémy používa `jsonschema`, ktorú SDK
už inštaluje.

## Spustenie

```powershell
python -W error client.py
```

Klient overí tri výpisy v `fixtures`, spustí `server.py` cez
stdio trikrát a vypíše správu JSON. Porovnajte ju s
[očakávaným výstupom](../../README.md#run-the-lab).

Voliteľná časť Beta je nepovinná. Každé spustenie spustí testovacie zariadenie na voľnom
`127.0.0.1` porte a potom ho zastaví:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Súbory

| Súbor | Účel |
| --- | --- |
| `trust_gate.py` | Overenie výpisu, zosúladenie balíka, zoznam povolených položiek viazaný na pôvod, hashovanie definícií, brána nástrojov a citovaný výstup |
| `server.py` | Testovacie zariadenie `MCPServer` . Spustite ho pomocou `--variant trusted` alebo `--variant changed` cez stdio. Pri voliteľnej časti `loopback_http` ho poskytuje na porte `127.0.0.1` spolu s AI Catalog a Server Card. |
| `client.py` | Postup v troch spusteniach |
| `server_card.py` | Získanie karty vo voliteľnej časti Beta, jej overenie a porovnanie s `server/discover` |
| `server_card_elective.py` | Spustí voliteľnú časť pre jednu variantu karty |
| `skill_gate.py` | Brána na strane hostiteľa vo voliteľnej časti Skills: kontroly manifestu, schválenia viazané na pôvod, lenivé overené čítania a `allowed-tools` oprávnenia |
| `fixtures/skills.json` | Tri zaznamenané `skills/list` snímky: dôveryhodná, s pridaným súborom a so zmeneným opisom |
| `test_discover_vs_trust.py` | 37 offline testov |
| `fixtures/` | Platný výpis, neplatný výpis, výpis s nesprávnym menným priestorom a metadáta lokálneho balíka s jeho `mcp-name` značkou |
| `schema/` | Pripnuté schémy registra a Server Card, ich licencie a [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) s adresami URL, revíziami a hashmi SHA-256 |

## Overenie

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Očakáva sa 37 úspešných testov. Môžete ich spustiť aj pomocou
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testy nepoužívajú sieť okrem `127.0.0.1` a testovacie zariadenie
nikam nezapisuje. Väčšina testov sa pripája k serveru v rámci procesu. Testy voliteľnej časti
spúšťajú HTTP testovacie zariadenie na voľnom lokálnom porte a testy zdokumentovaných skriptov
spúšťajú `client.py` a `server_card_elective.py` ako podprocesy s
upozorneniami považovanými za chyby.

| Testovacia trieda | Čo overuje |
| --- | --- |
| `ListingTests` | Platný výpis prejde. Neplatný výpis nevyhovuje pripnutej schéme a výpis s nesprávnym menným priestorom nevyhovuje z hľadiska menného priestoru ani vlastníctva. Odmietnu sa podobné menné priestory, nezhody balíkov, nesprávne značky npm alebo OCI, rozsahy verzií aj zmenené bajty schémy. |
| `DiscoveryIsNotPermissionTests` | Objavený nástroj nemožno volať, kým nie je v zozname povolených položiek. `readOnlyHint` neudeľuje schválenie. Schválenie sa riadi nakonfigurovaným pôvodom, nie `serverInfo`. |
| `ToolPoisoningTests` | Nezmenená definícia prejde. Zmenený opis, nový nástroj alebo zmena iba anotácií sa zablokujú, kým ich neschváli používateľ. Zmenený výstup a vložený text zostávajú citovanými údajmi s uvedeným pôvodom. |
| `ServerCardElectiveTests` | Voľba Beta: presná karta sa zhoduje s `server/discover` a nič neudeľuje; karta s odchýlkami prehráva s `server/discover`, neplatná karta nevyhovuje schéme, nezabezpečené HTTP mimo lokálneho rozhrania sa odmieta a položka katalógu musí obsahovať presne jeden z `url` alebo `data`. |
| `DocumentedScriptsTests` | Oba skripty sa spúšťajú pomocou `-W error`, nič nezapisujú na stderr a vypisujú kľúčové výsledky. |

Späť na [prehľad laboratória](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->