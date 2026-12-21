# Aptikimas nėra tas pats, kas pasitikėjimas Python

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Patikrinkite vietinio registro sąrašą, užfiksuokite žmogaus patvirtintas įrankių apibrėžtis,
ir įrankių išvestį laikykite cituojamais duomenimis. Perskaitykite [laboratorinio darbo apžvalgą](../../README.md)
pirmiausia.

## Būtinos sąlygos ir paruošimas

Naudokite Python 3.13.17. Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS sistemoje/Linux sistemoje aktyvinkite naudodami `source .venv/bin/activate` vietoj to. Vienintelė
užfiksuota priklausomybė yra MCP SDK 2.3.0. Schemos tikrinimui naudojama `jsonschema`, kurį SDK
jau įdiegia.

## Paleiskite

```powershell
python -W error client.py
```

Klientas patikrina tris sąrašus faile `fixtures`, paleidžia `server.py` per
stdio tris kartus ir atspausdina JSON ataskaitą. Palyginkite ją su
[numatoma išvestimi](../../README.md#run-the-lab).

Pasirenkama Beta dalis nėra privaloma. Kiekvieno paleidimo metu fikstūra paleidžiama laisvame
`127.0.0.1` prievade, tada sustabdoma:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Failai

| Failas | Paskirtis |
| --- | --- |
| `trust_gate.py` | Sąrašo tikrinimas, paketų suderinimas, pagal kilmę sudarytas leidžiamų sąrašas, apibrėžčių maišos, įrankių vartai ir cituojama išvestis |
| `server.py` | Ši `MCPServer` fikstūra. Paleiskite ją naudodami `--variant trusted` arba `--variant changed` per stdio. Pasirenkamai daliai `loopback_http` ji pateikiama adresu `127.0.0.1` su AI katalogu ir serverio kortele. |
| `client.py` | Trijų paleidimų apžvalga |
| `server_card.py` | Beta pasirenkamosios dalies kortelės gavimas, tikrinimas ir palyginimas su `server/discover` |
| `server_card_elective.py` | Paleidžia pasirenkamąją dalį su vienu kortelės variantu |
| `skill_gate.py` | Skills pasirenkamosios dalies prieglobos pusės vartai: manifesto patikros, su kilme susieti patvirtinimai, tingus patikrintas skaitymas ir `allowed-tools` leidimai |
| `fixtures/skills.json` | Trys užfiksuotos `skills/list` momentinės kopijos: patikima, su pridėtu failu ir su pakeistu aprašu |
| `test_discover_vs_trust.py` | 37 testai neprisijungus |
| `fixtures/` | Galiojantis sąrašas, negaliojantis sąrašas, netinkamos vardų srities sąrašas ir vietinio paketo metaduomenys su jo `mcp-name` žymekliu |
| `schema/` | Užfiksuotos registro ir Server Card schemos, jų licencijos ir [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) su URL, commit identifikatoriais ir SHA-256 maišomis |

## Patikrinimas

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Tikimasi, kad visi 37 testai bus sėkmingi. Juos taip pat galite paleisti naudodami
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testams nereikia tinklo, išskyrus `127.0.0.1` ir jokių prisijungimo duomenų; fikstūra
niekur nieko neįrašo. Dauguma testų prisijungia prie tame pačiame procese veikiančio serverio. Pasirenkamosios dalies
testai paleidžia HTTP fikstūrą laisvame loopback prievade, o dokumentuotų scenarijų
testai vykdo `client.py` ir `server_card_elective.py` kaip antrinius procesus, klaidas paversdami įspėjimais.
įspėjimus laikant klaidomis.

| Testų klasė | Ką įrodo |
| --- | --- |
| `ListingTests` | Galiojantis sąrašas patikrinamas sėkmingai. Negaliojantis sąrašas neatitinka užfiksuotos schemos, o netinkamos vardų srities sąrašas neatitinka vardų srities ir nuosavybės reikalavimų. Atmetamos panašios vardų sritys, paketų neatitikimai, neteisingi npm ar OCI žymekliai, versijų intervalai ir pakeisti schemos baitai. |
| `DiscoveryIsNotPermissionTests` | Aptiktu įrankiu negalima naudotis, kol jis neįtrauktas į leidžiamų sąrašą. `readOnlyHint` nesuteikia patvirtinimo. Patvirtinimas priklauso nuo sukonfigūruotos kilmės, o ne nuo `serverInfo`. |
| `ToolPoisoningTests` | Nepakeista apibrėžtis patikrinama sėkmingai. Pakeistas aprašas, naujas įrankis ar vien anotacijos pakeitimas blokuojamas, kol žmogus to nepatvirtina. Pakeista išvestis ir įterptas tekstas lieka cituojamais duomenimis su nurodyta kilme. |
| `ServerCardElectiveTests` | Beta pasirenkamoji dalis: tiksli kortelė sutampa su `server/discover` ir nieko nesuteikia, nuo pradinės nukrypusi kortelė pralaimi `server/discover`, negaliojanti kortelė neatitinka schemos, paprastas HTTP ne loopback sąsajoje atmetamas, o katalogo įraše būtina tiksliai viena iš `url` arba `data`. |
| `DocumentedScriptsTests` | Abu scenarijai paleidžiami naudojant `-W error`, nieko neįrašo į stderr ir atspausdina svarbiausius rezultatus. |

Grįžkite į [laboratorinio darbo apžvalgą](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->