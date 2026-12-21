# Kohaliku CSV panuse näide

See õppetund on mõeldud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Eeldatav aeg:** 45–90 minutit, seadistamise ja
sõltuvuste allalaadimiseta.

See õppekava jaoks loodud server kasutab ametlikku Pythoni SDK-d, et näidata
kasulikku panust ilma andmebaasi, mudeli, API-võtme või võrguteenuseta.
See kasutab `mcp==2.3.0` ja CPythonit `3.13.17`. SDK minimaalne Pythoni versioon
on 3.10; selle näite puhul pole teisi käituskeskkondi täielikult valideeritud.

## Mida teete

Käivitage klient, mis käivitab kohaliku serveri, leiab selle tööriista ja palub sellel
CSV-faile kokku võtta, filtreerida ja teisendada (komadega eraldatud väärtustega) teksti. Seejärel muutke
kliendi filtrit ja ennustage tulemust. Teil läheb vaja Pythoni, JSON-i,
terminali ja MCP tööriistakutse põhiteadmisi, mida saab omandada
[kogukonna õppetunnis](../../README.md).

Teil läheb vaja selle hoidla kohalikku koopiat, CPythonit `3.13.17`, terminali
ja võrgupääsu fikseeritud versiooniga pakettide installimiseks. Kontot ega API-võtit pole
vaja. Kasutage sünteetilisi andmeid: ärge lisage isiklikke ega konfidentsiaalseid CSV-andmeid
näidiskoodi, avalikesse probleemikirjeldustesse ega logidesse.

## Seadistamine ja käivitamine

Liikuge hoidla juurkaustast näite kataloogi ja looge isoleeritud
Pythoni keskkond. Pakettide installimiseks on vaja võrgupääsu, näite
käitamiseks mitte.

Windows PowerShellis, kui valitud CPython on `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

macOS-is või Linuxis:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Enne jätkamist kontrollige versiooniteavet. Testid ja klient on käivitatud
Linuxis CPythoniga `3.13.17`. Täpseid samme uue virtuaalkeskkonna loomiseks ja
CPythonit `3.13.17` macOS-is ja Windowsis pole **KONTROLLITUD** , sest neid pole
käivitatud. Windowsis CPythoniga `3.13.14`esines aeg-ajalt tööriista leidmise ja
sulgemise ajalõppe; see ei pruugi tähendada, et seadistuses on viga.
Ainult käitusaegseks kasutamiseks installige `requirements.txt` selle asemel; testikäsk
vajab `requirements-test.txt`.

Klient käivitab `csv_server.py` sama interpretaatoriga, saadab tegeliku
`server/discover`, kontrollib tulemust ja võtab selle kasutusele, loetleb tööriista ning kutsub kõiki
kolme toimingut. See kasutab fikseeritud tänapäevast versiooni ega lähe tagasi
pärandina kasutatava lähtestuskäepigistuse juurde. Tõrked antakse edasi, mitte ei kuvata
edukate tulemustena. Server kirjutab protokolliteateid ainult standardväljundisse;
SDK diagnostika läheb standardveaväljundisse.

JSON-väljund sisaldab `protocol: "2026-07-28"`, tööriista nimega
`csv_processor`, kokkuvõtet, milles on `rowCount: 2`, filtrit, mis tagastab Grace'i
New Yorgis, ja kahte teisendatud kirjet. `supported_versions` on tegelik
serveri avaldatud loend, mitte etteantud eeldus, et see toetab
ainult üht versiooni.

## Proovige teist filtrit

1. Avage `client.py` tekstiredaktoris. Otsige üles `filter_value="York"` ja muutke
   `York` väärtuseks `London`. Salvestage fail.
2. Käivitage näite kataloogist klient uuesti, kasutades sama interpretaatorit:
   `.\.venv\Scripts\python.exe client.py` PowerShellis või
   `.venv/bin/python client.py` macOS-is/Linuxis.
3. Failis `results.filter`oodake, et `filteredRowCount` oleks `1` ja `data` oleks
   sisaldaks Ada't Londonis, mitte Grace'i New Yorgis. Kokkuvõte ja
   teisendus sisaldavad endiselt mõlemat kirjet.
4. Muutke `London` tagasi väärtuseks `York` ja salvestage. Algse näite
   taastamiseks ja kontrollimiseks käivitage klient ja testid uuesti.

Miks vastas filter Londonile? See kontrollib, kas filtri väärtus esineb
tõstutundliku sõnasõnalise alamstringina väljal `city` .

## Tõrkeotsing

- **Pythoni versioon on erinev või käsku ei leita:** installige CPython
  `3.13.17` ja veenduge, et versiooniga tähistatud interpretaator oleks terminali otsinguteel.
  Looge virtuaalkeskkond selle interpretaatoriga uuesti.
- **Paketi installimine nurjub:** kontrollige võrgupääsu ja käivitage installimiskäsk
  sellest kataloogist uuesti. Testide nõuded installivad samuti SDK.
- **`No module named mcp` või `pytest`:** kasutage virtuaalkeskkonna Pythoni
  (näidatud eespool) ja installige `requirements-test.txt` sellesse keskkonda.
- **`server/discover` aegub:** veenduge, et virtuaalkeskkonnas oleks
  dokumenteeritud Pythoni versioon ja sõltuvused, seejärel proovige uuesti. Klient ootab
  vastust kümme sekundit; serveri aeglane käivitumine võib seda piiri ületada.
- **CSV päiste või ridade laiusega seotud viga:** sisestage kordumatud, mittetühjad päised
  ning igas reas sama arv välju. Vaadake allpool toodud piiranguid.
- **Kliendi või testide käivitamine nurjub pärast filtrikatset:** taastage `York` failis
  `client.py`; dokumenteeritud kliendi test eeldab algset näidet.

## Tööriista leping

Kõik kutsed vajavad `csv_data` (CSV-teksti) ja `operation`.

| Toiming | Täiendavad argumendid | Struktureeritud tulemus |
| --- | --- | --- |
| `summary` | Puuduvad | Veerud, loendused, esimesed viis näidisrida |
| `filter` | `filter_column`, `filter_value` | Loendused ja sobivad kirjed |
| `convert` | Puuduvad | `columns`, `rowCount`, kõik read väljal `data` |

Kokkuvõtte väljad on `columns`, `columnCount`, `rowCount`ja `sampleRows`.
Filtri väljad on `originalRowCount`, `filteredRowCount`ja `data`.

Filtreerimine on tõstutundlik **sõnasõnaline alamstringi** vaste, mitte regulaar
avaldis. Tühi filtriväärtus sobib kõigi ridadega. Teise toimingu filtrargumendid
põhjustavad vea. Teisendamine säilitab väärtused stringidena,
sealhulgas identifikaatorid, näiteks `"001"`. Ainult päistega CSV on lubatud ja tagastab
andmeridu pole.

Server võtab vastu kuni 16 384 UTF-8 baiti, 100 andmerida ja 32 veergu.
Päised peavad olema mittetühjad ja kordumatud ning iga kirje peab vastama päiste
laiusele. Toetatud on jutumärkides komad ja reavahetused. Tühjad, väljadeta kirjed
lükatakse laiuse mittevastavusena tagasi. Puuduvad sisendid, toetamata toimingud,
vigane CSV ja piirangute ületamine annavad nähtava tööriista veatulemuse.

Server ei aktsepteeri URL-e, ava faile, hinda valemeid ega tuleta
andmete arvulisi tüüpe. Teisendamine tagastab JSON-iga ühilduvad kirjed, kuid ei
ekspordi arvutustabelit. Need on rakenduse tasemel piirangud, mitte transporditaseme
sõnumimahu ega päringusageduse piirangud. Host peaks ikkagi piirama sissetulevaid sõnumeid,
samaaegsete toimingute arvu ja protsessi ressursikasutust. See kohalik harjutus ei
näita kaugjuurutust HTTP kaudu, autentimist, registris avaldamist
ega hosti kasutajaliidesega integreerimist.

## Testid

`python -m pytest -q` testib installitud ametlikku SDK-d päris alamprotsessi
stdio-ühenduse kaudu, mitte transpordi matkimisega. See hõlmab tööriista leidmist, loodud sisendi
skeemi, kõiki kolme toimingut, sõnasõnalist filtreerimist, jutumärkides välju, stringiväärtuste säilitamist,
tühje tulemusi, vigast sisendit, täpseid piiranguid ja nende rikkumisi
ning dokumenteeritud klienti. Toortraadi test kontrollib tänapäevaseid
metaandmeid, täielikke tulemuste ümbriseid ja toetamata versiooni tagasilükkamist
ilma saatmata `initialize`.

Kompileerimist/pole nende Pythoni lähtefailide jaoks
vaja. Asjakohased käivitatavad kontrollid on installimine,
importimine, testid ja kliendi käivitamine algusest lõpuni; see pole pakendatud distributsiooni järk.

## Viited

CSV käitumine on õppekava kood, mitte MCP standardteegi sisseehitatud funktsioon.
Siin kasutatud SDK API-de kohta lisateabe saamiseks vaadake järgmist:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, tüübist tuletatud skeemid ja ametlik paketinimi.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  tööriistade registreerimine ja stdio kaudu teenindamine.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` nähtavate rakendustõrgete jaoks.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  fikseeritud kliendirežiim ja tüübistatud avastamine/loendi/kutse tulemused.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` ja `adopt`.

Protokolli viide:
[MCP versioonimine ja ühilduvus](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Peamised järeldused

Klient leiab kohaliku tööriista ja kutsub seda CSV-tekstiga. Server
tagastab struktureeritud tulemused, säilitab stringid ja lükkab vigase sisendi tagasi.

## Edasi

Minge tagasi [kogukonna õppetunni](../../README.md)juurde või jätkake õppetunniga
[Varase kasutuselevõtu õppetunnid](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->