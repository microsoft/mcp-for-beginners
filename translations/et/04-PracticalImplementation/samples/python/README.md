# Pythoni praktiline server ja klient

See õppetund on suunatud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythonit `3.13.17`, ametlikku `mcp` SDK-d `2.3.0`ja pytesti `9.2.0`.
See on üks võimalus [praktilise juurutamise õppetunnis](../../README.md):
Varu õppetunniks 60–120 minutit, arvestamata seadistamist ja allalaadimisi. Sa
peaksid oskama Pythonit käivitada ning mõistma tööriistu ja ressursse.
Käivitad kliendi, jälgid tööriistakutset ning eristad viipa mudeli
vastusest.
SDK on teek MCP-rakenduse loomiseks. Ressursimall
kirjeldab ressursiaadresside perekonda, näiteks `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) pakub järgmisi funktsioone:

| Tüüp | Nimi või URI | Eesmärk |
| --- | --- | --- |
| Tööriist | `completion` | Tagastab simuleeritud vastuse funktsioonilt `demo-model` |
| Tööriist | `add` | Liida kaks täisarvu |
| Ressurss | `models://` | Kirjelda kohalikku demomudelit |
| Ressursimall | `greeting://{name}` | Tagasta isikupärastatud tervitus |
| Viip | `review_code` | Koosta koodiülevaatuse viip |

Ühendust ühegi mudelipakkujaga ei looda. Temperatuuri- ja tokeniparameetrid on
näitlikud sisendid, mitte tõend tegeliku mudelipõhise genereerimise või kasutuse kohta.
Tokenid on mudeli kasutatavad tekstiosad; temperatuur mõjutab tavaliselt
mudeli vastuste varieeruvust. Kumbki seade seda simulatsiooni ei muuda.

## Paigaldamine ja käivitamine

Selles kataloogis, kasutades siht-Pythoni interpretaatorit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) käivitab ja sulgeb oma serveri alamprotsessi, kasutades
sama Pythoni interpretaatorit. Ära käivita eraldi terminalis teist serverit.
See väljastab JSON-i, mis sisaldab leitud versiooni, tööriistade nimesid, summat, `12`,
simuleeritud lõpetust, mudeli kirjeldust, tervitust ja ülevaatuse viipa.
Näiteks leia `"sum": "12"` ja `"greeting": "Hello, MCP Explorer!"`.

Kui aktiveerimine on blokeeritud, käivita
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
seejärel `.\.venv\Scripts\python.exe client.py` aktiveerimata. Kasuta testide jaoks allpool sama
interpretaatorit. Kui importimine nurjub, veendu, et paigaldamine õnnestus kliendi käivitava interpretaatori jaoks.
Paigalduse õnnestumist kontrolli kliendi käivitava interpretaatori puhul.

**Windowsi piirang:** Avastamine aegus testimisel Pythoniga
`3.13.14` ja `mcp` `2.3.0`Ülaltoodud seadistus lülitab kliendi väljundi puhverdamise välja, kuid
SDK ei edasta seadet `PYTHONUNBUFFERED` serveri alamprotsessile. Selle protsessi väljundi puhverdamise väljalülitamiseks
määra selgesõnaliselt `env={"PYTHONUNBUFFERED": "1"}` failis
`StdioServerParameters` või lisa `-u` serveriskripti ette selle Pythoni
argumentides. Kumbki muudatus ei ole tõestatud lahendus lehekülgede kaupa päringute aegumistele.

Et teine stdio-klient saaks serveri käivitada, seadista `python server.py`.
Selle käsu otse käivitamisel oodatakse MCP-sõnumeid standardsisendist
sisend/väljund (stdio). Serveri logid lähevad standardveaväljundisse (stderr), mitte kunagi
standardväljundisse (stdout), mis kannab protokollisõnumeid. Selles näites pole kaug
kuulajat ega OAuthi. OAuth on raamistik teenustele juurdepääsu andmiseks
.

## Tutvu praeguse protokolli avastamisega

Avastamine aitab kliendil teada saada, mida server toetab. Klient valib
`mode="2026-07-28"` versiooni, et see ei saaks märkamatult kasutada vanemat
versiooni. SDK-s `2.3.0`täidab versiooni valimine eeltäidetult ka kohaliku avastamistulemuse
väärtuse. Üksi käivitades `session.discover()` võib tagastada selle salvestatud tulemuse
serverilt küsimata. Tegeliku serveri kontrollimiseks saadab klient
`session.send_discover`päringu, kontrollib vastust ja pakutud versiooni
ning kasutab seejärel seda vastust.

Järgmised päringud sisaldavad protokolli versiooni ja kliendi metaandmeid,
kliendi tuvastamise teavet. Selles tänapäevases voos pole `initialize` /
`notifications/initialized` vahetust.

## Käivita testid

```powershell
python -m pytest -q tests
```

Viis kontrolli käivitavad päris SDK-serverid, katsetavad kõiki funktsioone, lükkavad tagasi
toetamata mudelid ja vigased argumendid, käivitavad mõlemad dokumenteeritud kliendid
ning kontrollivad stdio töötlemata tulemuste metaandmeid ja toetamata versioonide vigu.
Testikomplekt hõlmab ka
[lehekülgede kaupa päringuid toetavat serverit ja klienti](../../pagination/README.md), sealhulgas kõiki
lehekülgi, aegunud ja vigaseid kursoreid ning puuduvaid ressursse.

## Tutvu serveriga

Vaata [Inspectori CLI seadistusjuhendit](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Hoia virtuaalkeskkond aktiivsena, et Inspector käivitaks sama interpretaatori
ja paigaldatud SDK.

## Kontrolli ja jätka

Leia `add` failist [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) ja selle väljakutse failist [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Miks pole `review_code` ise koodiülevaatus? See tagastab viiba, kuid ei
kutsu mudelit.

Klient avastab serveri ning kasutab selle tööriistu, ressursse ja viipa.
Lõpetuse vastus on simuleeritud, mitte mudeli loodud. Naase
õppetunni [harjutuse juurde](../../README.md#exercise) või proovi
[lehekülgede kaupa päringuid.](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->