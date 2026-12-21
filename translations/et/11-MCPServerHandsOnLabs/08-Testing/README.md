# Testimine ja silumine

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythonit **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectori **2.18.0**.
Kaust [testikataloog](../../../../11-MCPServerHandsOnLabs/solution/tests) on käivitatav lähtekood, mitte pseudokood.
Arvesta 45–90 minutiga, millele lisandub seadistusaeg. Lõpeta
[tööriista arendus](../06-Tools/README.md) ja
[võrguühenduseta seadistus](../solution/README.md#run-without-external-services).
Reaalajas andmebaasi ja teenusepakkuja kontrollimiseks on vaja valikulisi teenuseid laboritöödest 04
ja 07; saad võrguühenduseta töövoo siiski ilma nendeta läbida.

## Õpieesmärgid

- Rakenda ühik- ja integratsioonitestide komplektid.
- Vali sobivad tööriista/ja andmebaasi testimise piirid.
- Siluta protokolli, rakenduse, andmebaasi ja teenusepakkuja tõrkeid.
- Valideeri jõudlust realistliku koormuse korral.
- Jälgi tulemusi rakendatava telemeetriaga.
- Automatiseeri CI-s deterministlikud kontrollid.

## Käivita võrguühenduseta testikomplekt

Käivita kataloogis `solution`, pärast järgmise installimist `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testifail | Tõendid | Ei tõenda |
| --- | --- | --- |
| `test_protocol.py` | Päris ametliku kliendi/serveri marsruutimist, kõiki tööriistu, deterministlikku loendijärjestust, MRTR-i, valideerimist, keelatud hoidlaid ega sõltuvustõrkeid | Andmebaasi poliitika täitmist |
| `test_stdio.py` | Päris JSON-RPC alamprotsessi transporti, avastamist, `resultType`, versioonitõrget, puuduva ressursi tõrget, MRTR-i ega stderr-logimist ilma protokolli logiteavitusteta | HTTP autoriseerimist ega hostide koostalitlusvõimet |
| `test_database.py` | Tehingupõhiseid sätteid, parameetrite sidumist ega tagasipööramist/väljalaske lepingut | PostgreSQL-i jõustatud RLS-i |
| `test_embeddings.py` | Päris HTTP-klienti sisestatud transpordiga, juurutuse/sisu/auditooriumi lepingut ega teenusepakkuja tõrkeid | Reaalajas Foundry päringut |
| `test_documents.py` | Kehtivaid sihtlausungeid, Pythoni/SQL-i süntaksit, JSON-i kujusid, lähtekoodi väljavõtteid ega kohalikke linke | Pilve/konfiguratsiooni käitusaegset käitumist |
| `test_live_database.py` | Päris piiratud rolliga RLS-i ja ühendusekogu taaskasutust, kui need on seadistatud | Pilve HA-d ega tootmiskeskkonna mastaapi |

Testiasendused rakendavad välise hoidla/teenusepakkuja liideseid. Rakendus
ei sisalda võltsrežiimi ega möödumis lippu. Juhtmestiku test kasutab ainult testide jaoks mõeldud
kompositsiooni juurt, kus registreeritakse samad tööriistad ja kasutatakse päris SDK-d.

## Uuri mitme edasi-tagasi päringu käitumist

Käsitsi käivitatav MRTR-test uurib vahepealset `InputRequiredResult`, kinnitab
meetodi/skeemi kuju ja proovib uuesti, kasutades `ElicitResult`. Samuti testitakse
volitamata hoidla vastust ning keeldumise ja/tühistamise tulemusi. JSON-RPC-test
jälgib sama voogu päris stdio-kanalil.

Testklient kasutab praegust režiimi ja saadab sõnaselgelt `server/discover`,
valideerib vastuse ja võtab selle kasutusele ning kontrollib valitud protokolli versiooni.
Taandustest käivitab näidiskliendi sisenemispunkti päris SDK marsruutimise kaudu
ja nõuab avastamispäringut, kuigi fikseeritud režiimil on sünteetiline avastamisvahemälu.
See ei algata pärandseanssi ega järelda protokolli tuge üksnes
paketi versiooni põhjal.
`input_required` on vahetulemus, mitte edukalt lõpetatud aruanne.

## Kontrolli päris PostgreSQL-i eraldi

Loo spetsiaalselt selleks andmebaas ja lisa sinna algandmed, nagu on kirjeldatud
[laboritöös 04](../04-Database/README.md). Määra `TEST_DATABASE_URL` piiratud
käitusaja sisselogimisandmetele ja seejärel käivita:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Test ei loo ega kustuta kunagi andmebaasi. See ei aktsepteeri tõendina ülikasutaja ega
`BYPASSRLS` mandaate. Ühendusekogu ühe ühendusega võimaldab
testida konteksti taaskasutust, kontrollida teadaolevaid Seattle’i/ja Redmondi kogusummasid, kontekstita keeldu
ning sunnib tagasipööramise ja proovib keelatud kirjutamist.

Ilma selle DSN-ita jätab pytest reaalajas kontrolli vahele. Ülejäänud testikomplekt ei
tõenda, et PostgreSQL jõustas RLS-i. Kasuta ajutist algandmetega andmebaasi, mitte
tootmiskeskkonna mandaate.

## Silumine piiride kaupa

Alusta käsuga `test_protocol.py` äriloogika kontrollimiseks ja seejärel kasuta käsku `test_stdio.py` andmete
jadastuse/raamistuse kontrollimiseks. Reaalajas tõrgete korral kontrolli enne MCP-hosti käivitamist andmebaasi ühenduvust
piiratud sisselogimisandmetega. Kontrolli teenusepakkuja seadistust eraldi heakskiidetud tööriistade
ja puhastatud logide abil.

Kasuta murdepunkte failis `operation`, hoidla tehingus ja teenusepakkuja
adapteris. Logi tööriista nimi, tulemus ja kestus, mitte sisendväärtusi ega pääsutõendeid.
Jäta stderr operaatorile nähtavaks; ära kunagi lisa diagnostilisi `print` väljakutseid
stdio-serveri standardväljundisse.

Server logib Pythoni `logging` mooduli kaudu stderr-i. MCP-protokolli
logimine on versioonis 2026-07-28 aegunud, seega näide ei kutsu SDK
logiteavituse abifunktsiooni. Juhtmestiku test kontrollib, et päring, mis saadab
selle `io.modelcontextprotocol/logLevel` metaandmete võtme, ei tekita endiselt
`notifications/message`teavitust, operaatori logirida ilmub stderr-is ja
standardväljund sisaldab ainult puhast JSON-RPC-d. Test ei kutsu eemaldatud püsivat
logitaseme meetodit. Käivita testikomplekt nii, et hoiatusi käsitletakse vigadena, ja tõenda, et rakendus ei kasuta
ühtegi aegunud SDK abifunktsiooni:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Koosta sisukaid koormusteste

Latentsus on aeg, mille jooksul päring täidetakse. p95-latentsus on väärtus, millest väiksem või sellega võrdne on
95% mõõdetud päringute latentsustest. Pideva integratsiooni (CI)
töö käivitab muudatuste korral automaatselt kontrollid.

Kasuta sünteetilisi andmeid ja eraldi koormusidentiteete. Suurenda samaaegsust järk-järgult,
kasutades fikseeritud päringute/asjakohasuse korpust. Mõõda p50-,/p95- ja/p99-latentsust, aegumismäära,
ühendusekogu ooteaega, andmebaasi protsessori/ja/O-koormust, teenusepakkuja piiranguid ning hoidlatevahelist
korrektsust. Lisa tühistamine, teenusepakkuja 429-/ja 5xx-vead, külmad vahemälud ning üks aeglane
päring, kui teine hoidla on aktiivne.

Esita andmestiku suurus, ühendusekogu piirid, indeksite konfiguratsioon, riistvara/ja teenusetase,
päringute koosseis ning mõõdetud kestus. Kiire võltsitud tööriistatsükkel on marsruutimise
mikroetalon, mitte tootmiskeskkonna läbilaskevõime ega rentnike eraldatuse tulemus.

## CI leping

CI peaks kasutama CPython 3.13.17, installima `solution/requirements-test.txt`selle ja käivitama
`python -m pytest -q` kataloogist `solution`. Töö ebaõnnestub, kui väljumiskood pole null.
Vaikekontrollid ei vaja reaalajas mandaate. Hoia integratsiooni mandaadid
piiratud ulatusega ja kaitstud töö jaoks lubatavana; ära avalda neid ebausaldusväärsele koodile.

Konteinerite järk, pilve juurutamine ja kasutajaliidesega suhtlemine on eraldi kontrollid,
mitte eeldused, mida seostatakse edukalt läbitud ühiktestiga.

## Katseta

Lisa ainult testide jaoks mõeldud päringusse vale hoidla ja võltsitud transpordi vastusesse vigane teenusepakkuja
vastus. Veendu, et kumbki tõrjub oodatud piiril.
Seejärel eemalda muudatused ja käivita testid uuesti. Pane kirja, milliseid tõendeid oleks vaja
iga välise sõltuvuse kontrollimiseks päriskeskkonnas.

Kontrolli oma arusaamist: edukalt läbitud `test_database.py` näitab võltsitud
tehingulepingut, mitte RLS-i tegelikku jõustamist. Poliitika enda kontrollimiseks on vaja
seadistatud reaalajas andmebaasitesti.

## Mida õppisid

Testid tõendavad omadusi ainult nende piiride ulatuses, mida nad käivitavad.
[Eelmine: semantiline otsing](../07-Semantic-Search/README.md) |
[Järgmine: VS Code’i integreerimine](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->