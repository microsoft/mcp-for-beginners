# Kontrolli mooduli 03 Pythoni näiteid

See õppetund on mõeldud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta CPythonit **3.13.17** ja MCP Pythoni SDK-d. **2.3.0**.

## Mida õpid

Kasuta seda valikulist vahepealset juhendit koos
[Testimine ja silumine](../../08-testing/README.md).
See kuulub selle õppetunni 45–90 minuti hinnangulise kestuse sisse, seadistamise aega arvestamata.
Käivitad Pythoni näidete kontrollid ja eristad tegelikku MCP-liiklust
simuleeritud teenusepakkuja vastustest.

## Eeldused

Läbi [Esimene Pythoni server](../../01-first-server/solution/python/README.md)
ja loe läbi [Moodul 02](../../../02-Security/README.md) enne autoriseerimise
näiteid. Klientide, tööriistade ja transpordikihtide meeldetuletuseks vaata
[Põhimõisted](../../../01-CoreConcepts/README.md). Alusta hoidla
juurkataloogist, kus esimese serveri õppetunni virtuaalkeskkond on aktiivne. Käivita
`python --version` tõlgendi kontrollimiseks.

## Kuidas kontrollid toimivad

A *testifixture* valmistab testi ette ja puhastab pärast selle ära. Need fixture’id käivitavad
serverid kohalikus masinas ja loovad ajutisi allkirjastamisvõtmeid. Mudeli
teenusepakkujat simuleeritakse; MCP-serveritele tehtavad päringud on päris. Sul pole vaja
pilvekontot ega pääsutõendit.

## Testikomplekti käivitamine

### 1. samm: paigalda testipaketid

Käivita aktiivses keskkonnas:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 2. samm: käivita mõlemad testirühmad

Edasta pytestile mõlemad kataloogid, et kontrollida näiteid ja kalkulaatorit:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Eduka käivituse lõpus kuvatakse pytesti `passed` testide arv ja tõrkeid pole. Kui
pytest ei saa paketti importida, kasuta `python -m pip --version` keskkonna kontrollimiseks enne 1. sammu kordamist. Kui test ebaõnnestub, käivita 2. samm uuesti käsuga
et peatuda esimese tõrke juures ja näha selle nime.
`-x` et peatuda esimese tõrke juures ja näha selle nime.

## Näidiste juurkataloogide katvus

Kõik alltoodud teed on suhtelised asukoha suhtes `03-GettingStarted`. Tokenite terminoloogia kohta
(JWT ja nende kontrollimiseks kasutatavate avalike võtmete kohta), vaata
[Lihtne autentimine](../../11-simple-auth/README.md).
MRTR tähendab [mitme edasi-tagasi päringuga päringut][mrtr]:
server võib paluda kliendilt lisasisendit.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Näidise juurkataloog | Katvus |
| --- | --- |
| `01-first-server/solution/python` | Avastamine, mõlemad tööriistad ja mall |
| `02-client/solution/python` | Klient käivitatud väljaspool enda kataloogi; valikuline koodiotsing stdio kaudu |
| `03-llm-client/solution/python` | Tööriista tulemus tagastatakse simuleeritud mudelile |
| `05-stdio-server/solution/python` | Neli tööriista ja vigased argumendid |
| `06-http-streaming/solution/python` | Edenemine, marsruutimine ja HTTP-päised |
| `10-advanced/code/python` | Tööriistade definitsioonid, valideerimine ja klient |
| `11-simple-auth/code/basic/python` | Tokeni kontrollimine ja `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Tokeni allkirjastamine; MCP-serverit pole |
| `11-simple-auth/solution/python` | Tokeni kontrollimine ja `Admin.Write` |
| `16-foundry-toolbox/python` | Beareri päis, tööriistade loend ja heakskiidu metaandmed kohaliku asendusteenuse vastu; Azure'i pole |
| `samples/python` | Kalkulaatori tööriistad, nulliga jagamine ja klient |

Mõned näited kasutavad abifunktsioone: kaks autentimisnäidet kasutavad samu
tokenikontrolle.
Käivita 2. sammus mõlemad teed, et testida nii jagatud koodi kui ka
kalkulaatorit. Testikomplekt kompileerib ka valitud õppetundide Pythoni koodilõike
ja käivitab testimisnäite ning Toolkit-kalkulaatori võrguühenduseta.

## Protokolli- ja turvakontrollid

Avastamisel küsitakse serverilt, mida see toetab. Kliendid fikseerivad `mode="2026-07-28"`,
saadavad tegeliku `server/discover` koos
`client.session.send_discover("2026-07-28")`valideerivad `DiscoverResult`ja
võtavad selle kasutusele. Selles SDK-s, `session.discover()` üksi tagastab sünteetilise
vahemällu salvestatud tulemuse, mille kinnitatud režiim installib. Automaatne pärandkäitumisele tagasilangus ja
sünteetiline tulemus ei tõenda kaasaegse toe olemasolu.
Muud testid uurivad sõnumeid otse. Need kontrollivad tulemi tüüpi,
kas tulemusi saab uuesti kasutada, kas korduvad tööriistaloendid jäävad
samasse järjestusse ja kas toetuseta versioon tagastab `-32022`.
Testid katsetavad tööriistu, ressursse ja ressursimalle. Need
serverid ei paku viipasid.

HTTP-kontrollid nõuavad POST-päringuid sobiva versiooni/meetodi/ja nime metaandmetega ning ilma
pärandlikku lähtestamist, seansipäiseid ega eraldiseisvat GET-voogu.
Autoriseerimistestid eristavad puuduvaid või kehtetuid mandaate (401)
mandaatidest, millel puudub toiminguks vajalik luba (403). Samuti
kontrollitakse allkirju, aegumist ning tokeni väljastajat ja mõeldud adressaati.
MRTR-testid kasutavad [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), ainult testimiseks mõeldud
elicitatsiooni serverit, mitte enam eemaldatud Sampling-näiteid. Need katsetavad
päris stdio- ja HTTP-kutseid, heakskiidu/tagasilükkamist/tühistamist, võltsimist, aegumist,
muudetud argumente, tööriistade ja helistajate vahelise jätkamise tagasilükkamist ning
identset kordusesitust. Autenditud subjekti test kasutab endiselt autentimislahenduse päris JWT
kontrollijat.

## Piirangud

Testikomplekt ei kontrolli päris mudelipakkujat, sisselogimist ega juurutamist.
Testifixture hoiab kirjeid mälus; taaskäivitamisel lähevad need kaotsi.
Suletud olek ei takista identse kordusesituse korral uue kirje
loomist. Tootmiskeskkonna muudatused vajavad püsivat, helistajaga seotud idempotentsust ja
toimingupõhist autoriseerimist. Fixture ei ole juurutusnäide.

Lisalugemist: [ametlik SDK testimine](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
ja [autoriseerimine](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Kontrolli arusaamist

Kui mudeli-kliendi test läbib, siis millist teed see kontrollis? Simuleeritud mudel
võib tööriista kasutamist taotleda ja saada tulemuse päris MCP-kliendi ja
serveri kaudu. See ei testinud sinu päris teenusepakkuja kontot.

## Kokkuvõte ja järgmine samm

Kohalike kontrollidega saad katsetada tööriistu, transpordikihte ja autoriseerimist
ilma andmeid teenusepakkujale saatmata. Naase lehele
[Testimine ja silumine](../../08-testing/README.md) enda kontrolli kavandamiseks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->