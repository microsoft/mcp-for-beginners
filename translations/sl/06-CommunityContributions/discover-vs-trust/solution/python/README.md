# Odkriti ni isto kot zaupati v Pythonu

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Preverite lokalni seznam registra, zaklenite definicije orodij, ki jih je oseba odobrila,
in izhod orodja ohranite kot citirane podatke. Najprej preberite [pregled laboratorijske vaje](../../README.md)
najprej.

## Predpogoji in nastavitev

Uporabite Python 3.13.17. V tem imeniku:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V sistemu macOS/Linux aktivirajte z `source .venv/bin/activate` namesto tega. Edina
zaklenjena različica je MCP SDK 2.3.0. Preverjanje sheme uporablja `jsonschema`, ki ga SDK
že namesti.

## Zaženite

```powershell
python -W error client.py
```

Odjemalec preveri tri sezname v `fixtures`, zažene `server.py` prek
stdio trikrat in izpiše poročilo JSON. Primerjajte ga s
[pričakovanim izhodom](../../README.md#run-the-lab).

Izbirni del je Beta in ni obvezen. Vsak zagon zažene testno okolje na prostih
`127.0.0.1` vratih, nato pa ga zaustavi:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Datoteke

| Datoteka | Namen |
| --- | --- |
| `trust_gate.py` | Preverjanje seznama, uskladitev paketov, seznam dovoljenih, vezan na izvor, zgoščevanje definicij, preverjanje klicev orodij in citirani izhod |
| `server.py` | Testno okolje `MCPServer` . Zaženite ga z `--variant trusted` ali `--variant changed` prek stdio. Za izbirni del ga `loopback_http` streže na `127.0.0.1` z AI Catalog in Server Card. |
| `client.py` | Predstavitev treh zagonov |
| `server_card.py` | Pridobivanje kartice za izbirni del Beta, preverjanje in primerjava z `server/discover` |
| `server_card_elective.py` | Zažene izbirni del za eno različico kartice |
| `skill_gate.py` | Preverjanje na gostiteljski strani za izbirni del Skills: preverjanje manifesta, odobritve, vezane na izvor, leno preverjene datoteke in `allowed-tools` dovoljenja |
| `fixtures/skills.json` | Trije zabeleženi `skills/list` posnetki: zaupanja vreden, dodana datoteka in spremenjen opis |
| `test_discover_vs_trust.py` | 37 testov brez povezave |
| `fixtures/` | Veljaven seznam, neveljaven seznam, seznam z napačnim imenskim prostorom in lokalni metapodatki paketa z njegovo `mcp-name` oznako |
| `schema/` | Zaklenjene sheme registra in Server Card, njihove licence ter [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) s povezavami URL, revizijami in zgoščenimi vrednostmi SHA-256 |

## Preverjanje

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Pričakujte, da bo vseh 37 testov uspešnih. Zaženete jih lahko tudi z
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testi ne uporabljajo omrežja, razen `127.0.0.1` in testno okolje
nikoli nikamor ne zapisuje. Večina testov se poveže s strežnikom znotraj procesa. Testi izbirnega dela
zaženejo strežnik HTTP na prostih vratih povratne zanke, testi dokumentiranih skriptov pa zaženejo
in `client.py` kot podprocese z `server_card_elective.py` opozorili, obravnavanimi kot napake.
opozorili, obravnavanimi kot napake.

| Razred testov | Kaj dokazuje |
| --- | --- |
| `ListingTests` | Veljaven seznam je uspešno preverjen. Neveljaven seznam ne ustreza zaklenjeni shemi, seznam z napačnim imenskim prostorom pa ne prestane preverjanja imenskega prostora in lastništva. Podobni imenski prostori, neujemanja paketov, napačne oznake npm ali OCI, obsegi različic in spremenjeni bajti sheme so zavrnjeni. |
| `DiscoveryIsNotPermissionTests` | Odkritega orodja ni mogoče poklicati, dokler ni na seznamu dovoljenih. `readOnlyHint` ne pomeni odobritve. Odobritev je odvisna od nastavljenega izvora, ne od `serverInfo`. |
| `ToolPoisoningTests` | Nespremenjena definicija je uspešno preverjena. Spremenjen opis, novo orodje ali sprememba samo opomb so blokirani, dokler jih oseba ne odobri. Spremenjen izhod in vstavljeno besedilo ostaneta citirana podatka z navedbo izvora. |
| `ServerCardElectiveTests` | Izbirni del Beta: pravilna kartica se ujema z `server/discover` in ne podeli ničesar; kartica z odstopanji ne prestane preverjanja pri `server/discover`, neveljavna kartica ne ustreza shemi, navadni HTTP zunaj povratne zanke je zavrnjen, vnos v katalogu pa mora vsebovati natanko eno od možnosti `url` ali `data`. |
| `DocumentedScriptsTests` | Obe skripti se zaženeta z `-W error`, ničesar ne izpišeta na stderr in izpišeta ključne rezultate. |

Vrnite se na [pregled laboratorijske vaje](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->