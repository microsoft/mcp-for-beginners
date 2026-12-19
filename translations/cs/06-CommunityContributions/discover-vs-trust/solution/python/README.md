# Objevit neznamená důvěřovat v Pythonu

> Tato lekce vychází z [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ověřte výpis místního registru, připněte definice nástrojů schválené člověkem
a výstup nástroje uchovávejte jako citovaná data. Nejprve si přečtěte [přehled laboratoře](../../README.md)
jako první.

## Předpoklady a nastavení

Použijte Python 3.13.17. V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systému macOS/Linuxu aktivujte pomocí `source .venv/bin/activate` místo toho. Jedinou
připnutou závislostí je MCP SDK 2.3.0. Kontrola schématu používá `jsonschema`, které SDK
už instaluje.

## Spuštění

```powershell
python -W error client.py
```

Klient ověří tři výpisy v `fixtures`, spustí `server.py` třikrát přes
stdio a vypíše zprávu JSON. Porovnejte ji s
[očekávaným výstupem](../../README.md#run-the-lab).

Volitelná část Beta je nepovinná. Každé spuštění zahájí testovací přípravek na volném
`127.0.0.1` portu a poté ho zastaví:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Soubory

| Soubor | Účel |
| --- | --- |
| `trust_gate.py` | Ověření výpisu, sladění balíčku, seznam povolených klíčovaný původem, hashování definic, brána nástrojů a citovaný výstup |
| `server.py` | Testovací `MCPServer` přípravek. Spusťte ho pomocí `--variant trusted` nebo `--variant changed` přes stdio. Pro volitelnou část `loopback_http` ho zpřístupní na `127.0.0.1` s katalogem AI a kartou serveru. |
| `client.py` | Průvodce třemi spuštěními |
| `server_card.py` | Získání karty, její ověření a porovnání pro volitelnou část Beta s `server/discover` |
| `server_card_elective.py` | Spustí volitelnou část pro jednu variantu karty |
| `skill_gate.py` | Brána na straně hostitele pro volitelnou část Skills: kontroly manifestu, schválení vázaná na původ, líné ověřené čtení a `allowed-tools` oprávnění |
| `fixtures/skills.json` | Tři zaznamenané `skills/list` snímky: důvěryhodný, s přidaným souborem a se změněným popisem |
| `test_discover_vs_trust.py` | 37 offline testů |
| `fixtures/` | Platný výpis, neplatný výpis, výpis s nesprávným jmenným prostorem a metadata místního balíčku s jeho `mcp-name` značkou |
| `schema/` | Připnutá schémata registru a karty serveru, jejich licence a [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) s adresami URL, revizemi commitů a hashy SHA-256 |

## Ověření

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Očekává se 37 úspěšných testů. Můžete je také spustit pomocí
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testy kromě `127.0.0.1` nepoužívají síť ani přihlašovací údaje a testovací přípravek
nikam nic nezapisuje. Většina testů se připojuje k serveru běžícímu v procesu. Testy volitelné části
spouštějí HTTP testovací přípravek na volném portu loopback a testy dokumentovaných skriptů
spouštějí `client.py` a `server_card_elective.py` jako podprocesy s
varováními považovanými za chyby.

| Testovací třída | Co ověřuje |
| --- | --- |
| `ListingTests` | Platný výpis projde. Neplatný výpis nevyhoví připnutému schématu a výpis s nesprávným jmenným prostorem nevyhoví kontrole jmenného prostoru a vlastnictví. Podobné jmenné prostory, neshody balíčků, nesprávné značky npm nebo OCI, rozsahy verzí a změněné bajty schématu jsou odmítnuty. |
| `DiscoveryIsNotPermissionTests` | Objevený nástroj nelze volat, dokud není na seznamu povolených. `readOnlyHint` neznamená schválení. Schválení se řídí nakonfigurovaným původem, nikoli `serverInfo`. |
| `ToolPoisoningTests` | Nezměněná definice projde. Změněný popis, nový nástroj nebo změna pouze anotace jsou blokovány, dokud je neschválí člověk. Změněný výstup a vložený text zůstávají citovanými daty spolu se svým původem. |
| `ServerCardElectiveTests` | Přesná karta volitelné části Beta odpovídá `server/discover` a neuděluje žádná oprávnění; karta s odchylkami neobstojí ve srovnání s `server/discover`, neplatná karta nevyhoví schématu, nezabezpečené HTTP mimo loopback je odmítnuto a položka katalogu musí obsahovat právě jedno z `url` nebo `data`. |
| `DocumentedScriptsTests` | Oba skripty se spustí s `-W error`, nic nezapisují na stderr a vypíší klíčové výsledky. |

Zpět na [přehled laboratoře](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->