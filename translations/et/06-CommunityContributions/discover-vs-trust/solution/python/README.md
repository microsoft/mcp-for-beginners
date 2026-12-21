# Avastamine ei tähenda Pythonis usaldamist

> See õppetund keskendub [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kontrollige kohaliku registri kirjet, kinnitage inimese heakskiidetud tööriistade definitsioonid,
ning käsitlege tööriista väljundit tsiteeritud andmetena. Lugege kõigepealt [labori ülevaadet](../../README.md)
esiteks.

## Eeldused ja seadistus

Kasutage Python 3.13.17. Selles kataloogis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-is/Linuxis aktiveerige käsuga `source .venv/bin/activate` selle asemel. Ainus
kinnitus on MCP SDK 2.3.0. Skeemikontroll kasutab `jsonschema`, mille SDK
juba installib.

## Käivitage

```powershell
python -W error client.py
```

Klient valideerib kolm kirjet failis `fixtures`, käivitab `server.py` üle
kolm korda stdio kaudu ning prindib JSON-aruande. Võrrelge seda
[oodatava väljundiga](../../README.md#run-the-lab).

Valikuline osa on Beta ja pole kohustuslik. Iga käivitus käivitab fixture'i vabal
`127.0.0.1` pordil ja seejärel peatab selle:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Failid

| Fail | Eesmärk |
| --- | --- |
| `trust_gate.py` | Kirjete valideerimine, pakettide kooskõlla viimine, päritoluvõtmega lubatud loend, definitsioonide räsimine, tööriistavärav ja tsiteeritud väljund |
| `server.py` | See on `MCPServer` fixture. Käivitage see käsuga `--variant trusted` või `--variant changed` stdio kaudu. Valikulise osa jaoks `loopback_http` pakub seda aadressil `127.0.0.1` koos AI Catalogi ja Server Cardiga. |
| `client.py` | Kolme käivituse ülevaade |
| `server_card.py` | Beta valikulise osa kaardi hankimine, valideerimine ja võrdlus `server/discover` |
| `server_card_elective.py` | Käivitab valikulise osa ühe kaardivariandi jaoks |
| `skill_gate.py` | Skillsi valikulise osa hostipoolne värav: manifesti kontrollid, päritoluga seotud kinnitused, laisk kontrollitud lugemine ja `allowed-tools` õigused |
| `fixtures/skills.json` | Kolm salvestatud `skills/list` hetktõmmist: usaldatud, lisatud fail ja muudetud kirjeldus |
| `test_discover_vs_trust.py` | 37 võrguühenduseta testi |
| `fixtures/` | Kehtiv kirje, vigane kirje, vale nimeruumiga kirje ja kohalike pakettide metaandmed koos selle `mcp-name` markeriga |
| `schema/` | Kinnitatud registri ja Server Cardi skeemid, nende litsentsid ning [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) URL-ide, commit'ide ja SHA-256 räsidega |

## Kontrollimine

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Eeldatavasti läbib 37 testi. Võite need käivitada ka käsuga
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testid ei kasuta võrku, välja arvatud `127.0.0.1` ega mandaate ning fixture
ei kirjuta kunagi kuhugi. Enamik teste ühendub samas protsessis töötava serveriga. Valikulise osa
testid käivitavad HTTP-fixture'i vabal loopback-pordil ning dokumenteeritud skripti
testid käivitavad `client.py` ja `server_card_elective.py` alamprotsessidena, kus
hoiatusi käsitletakse vigadena.

| Testiklass | Mida see tõestab |
| --- | --- |
| `ListingTests` | Kehtiv kirje läbib kontrolli. Vigane kirje ei läbi kinnitatud skeemi ning vale nimeruumiga kirje ei läbi nimeruumi ja omandi kontrolli. Sarnased nimeruumid, pakettide mittevastavused, valed npm- või OCI-markerid, versioonivahemikud ja muudetud skeemibaidid lükatakse tagasi. |
| `DiscoveryIsNotPermissionTests` | Avastatud tööriista ei saa kasutada enne, kui see on lubatud loendis. `readOnlyHint` ei anna heakskiitu. Heakskiit sõltub seadistatud päritolust, mitte `serverInfo`. |
| `ToolPoisoningTests` | Muutmata definitsioon läbib kontrolli. Muudetud kirjeldus, uus tööriist või ainult annotatsiooni muutus blokeeritakse, kuni inimene selle heaks kiidab. Muudetud väljund ja sisestatud tekst jäävad tsiteeritud andmeteks koos oma päritoluga. |
| `ServerCardElectiveTests` | Beta valikuline osa: korrektne kaart vastab `server/discover` ega anna midagi, triivinud kaart jääb alla `server/discover`, vigane kaart ei läbi skeemi, loopback-välise HTTP kasutamine keelatakse ning kataloogikirje peab sisaldama täpselt ühte järgmistest: `url` või `data`. |
| `DocumentedScriptsTests` | Mõlemad skriptid käivituvad käsuga `-W error`, ei kirjuta midagi standardveaväljundisse ning prindivad põhitulemused. |

Tagasi [labori ülevaate juurde](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->