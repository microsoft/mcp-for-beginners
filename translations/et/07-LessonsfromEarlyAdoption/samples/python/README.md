# Käivita illustreerivad stsenaariumid

See kohalik rakendus katsetab klienditoe viidete otsingut,
tervishoiukoolituse juhtumite otsingut ja finantsarvutusi
ametliku MCP Pythoni SDK kaudu. Kõik testandmed on väljamõeldud. See ei kutsu mudelit,
saada piletit ega pääse ligi elektroonilisele tervisekaardile (EHR), tee finants-
otsust ega kasuta välist teenust.

See õppetund järgib [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See on harjutus õppetunnist [Varase kasutuselevõtu õppetunnid](../../README.md).
Varu selle käivitamiseks ja uurimiseks 10–15 minutit, millele lisanduvad Pythoni paigaldamine ja
sõltuvuste allalaadimine.

Eelnev õppetund selgitab stdio-t, JSON-RPC-d, skeeme ja muid MCP termineid.
Pythonis registreerib dekoraator funktsiooni serveris ning Pydanticu
mudel kirjeldab ja valideerib struktureeritud andmeid.

## Õpieesmärgid

- Käivita klient ja tuvasta selle kolme sünteetilise tööriista tulemused.
- Selgita, miks hangitud viip iseenesest ei taga inimese ülevaatust.

## Nõuded

- Python 3.10 või uuem; näite baasversioon on CPython `3.13.17`.
- `mcp==2.3.0`, mis on määratud failis `requirements.txt`.
- `pytest==9.2.0` testide jaoks, määratud failis `requirements-test.txt`.

SDK ja protokolli versioonid on eraldi.

## Paigaldamine ja käivitamine

Ava terminal hoidla juurkaustas ja liigu seejärel näidiskausta:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

Windowsi PowerShellis:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

macOS-is või Linuxis liigu kausta `07-LessonsfromEarlyAdoption/samples/python`,
kasuta `python3` keskkonna loomiseks, käivita `export PYTHONUNBUFFERED=1`ja
asenda `.\.venv\Scripts\python.exe` väärtusega `./.venv/bin/python`.
Mandaate pole vaja. Klient käivitab ja sulgeb stdio
alamprotsessi; see ei jäta kuulama jäävat võrguteenust.

Eduka käivituse korral väljastab klient JSON-i, mis sisaldab muu hulgas
järgmisi väärtusi:

| Väli | Oodatav väärtus |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Testikäsk peaks lõppema nii, et läbitud testide arv on nullist suurem ja
ebaõnnestumisi pole. Klient kutsub kolme tööriista, loeb ressursi ja hangib
ühe käivitusega ülevaatuse viiba; see ei käivita mudelit.

Käivita `server.py` otse ainult siis, kui ühendad stdio MCP-kliendi. See ootab
stdin-is JSON-RPC-d; see pole interaktiivne terminalirakendus. Ära kunagi väljasta
diagnostikat stdout-i, sest see voog kannab protokollisõnumeid.

## Tõrkeotsing

- **Pythonit ei leita:** Paigalda Python ja ava terminal uuesti; kontrolli versiooni käsuga
  `python --version` (või `python3 --version` macOS-is/Linuxis) versiooni kontrollimiseks.
- **Sõltuvust ei õnnestu paigaldada:** Kontrolli võrguühendust ja paketi
  kättesaadavust, seejärel käivita paigalduskäsk näidiskaustas uuesti. Nõuete
  failid määravad otsesed sõltuvused, kuid mitte kõiki transitiivseid pakette.
- **Moodulit ei leita:** Käivita nii paigaldus- kui ka kliendikäsk
  virtuaalkeskkonna Pythoniga, mitte süsteemi interpretaatoriga.
- **Näib, et server jääb ootama:** Peata otse käivitatud `server.py` käsu
  Ctrl+C abil ja käivita `client.py` selle asemel. Server ootab protokollisõnumeid
  stdin-ist, mitte sisestatud käsklusi.
- **`server/discover` aegub:** Veendu, et `PYTHONUNBUFFERED=1` on
  terminalis määratud, ja proovi klienti uuesti. Pole teada, kas sellest on abi: SDK ei
  edasta seda muutujat serveri alamprotsessile ning ajalõppe on esinenud isegi siis,
  kui see on määratud. Kui probleem püsib, salvesta täielik veateade, Pythoni versioon
  ja paigaldatud pakettide versioonid. Määramata transitiivsed sõltuvused võivad
  paigalduste vahel erineda.
- **Test nurjub või väljund erineb:** Kontrolli Pythoni ja paigaldatud SDK
  versioone ning loe kuvatud veateadet.

## Tutvu teostusega

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registreerib dekoraatorite abil tööriistad, ressursi ja viiba.
`MCPServer` Pydanticu mudelid loovad struktureeritud tööriistaväljundi skeemid.
Pythoni `Literal` tüübid piiravad toe ja tervishoiu sisendid kindlate
väärtustega; kümnendsõne skeemid piiravad finantssisendeid. Server tagastab
sobimatute sisendite korral selgesõnalised tööriistavead. Tööriista annotatsioonid kirjeldavad käitumist,
kuid ei anna õigusi ega taga nende jõustamist.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) kasutab alamprotsessi jaoks keskkonna enda `sys.executable` väärtust
. Ainult selles SDK-s annab kliendi kinnitatud režiim sünteetilise avastamise,
seega saadab see selgesõnaliselt `server/discover`, valideerib tagastatud versioonid
ja võtab kasutusele tegeliku tulemuse. Vahemällu salvestatud avastamist ei aktsepteerita tõendina.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) hõlmab mõlemat toe teemat,
tervishoiujuhtumit, kõiki reklaamitud primitiive, täpseid kahjumi- ja ümardamispiire,
sobimatuid argumente, puuduvaid ressursse `-32602`, dokumenteeritud
klienti, tänapäevase tulemuse toor-metaandmeid ja toetamata versiooni `-32022`.

## Päritolu ja piirangud

Registreerimine järgib ametlikku lähtekoodi aadressil
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Tööriista- ja ressursinäide](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Viiba näide](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Kliendi teostus](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Avastamise ja kasutuselevõtu teostus](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Domeenipõhised testandmed ja aritmeetika on algupärased õppenäited, mitte kopeeritud
klienditeostused ega kliinilised/või finantsmudelid. Testiti ainult kohalikku stdio-ühendust.
HTTP-d, autentimist, juurutamist, mudelite suunamist, vastavusnõudeid, väliseid
servereid ega Windowsi-välist käitamist ei testitud. SDK pärand-
ühilduvus pole keelatud ega nende testidega kaetud.

## Kokkuvõte ja järgmised sammud

Naase [kolme stsenaariumi juurde](../../README.md#three-illustrative-scenarios)
ja võrdle nende kirjeldusi väljundiga. Näidis hangib sünteetilisi
andmeid ja ülevaatuse viiba; see ei jõusta heakskiitu ega käivita mudelit. Seejärel
proovi eelneva õppetunni teadmiste kontrolli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->