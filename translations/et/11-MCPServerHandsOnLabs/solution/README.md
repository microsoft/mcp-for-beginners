# Jaemüügi andmebaasi- ja päringulahendus

See õppetund järgib [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta **CPython 3.13.17**, **mcp 2.3.0**, ja valikulist **Inspector 2.18.0**.
See on ühine käivitatav rakendus
[kõigi 13. mooduli 11 laboritöö jaoks](../README.md). Alusta
[sissejuhatusest](../00-Introduction/README.md), seejärel kasuta seda juhendit seadistamiseks.
Laboritööd kestavad 45–90 minutit, arvestamata seadistamist, allalaadimisi ja ressursside ettevalmistamist.

## Mida lood

Rakendus pakub kirjutuskaitstud tervisekontrolli, skeemi, müügi kokkuvõtte, semantilise/hübriidotsingu
ja soovitustööriistu. Server kasutab ametlikku `MCPServer` ruuterit.
Kliendid avastavad tööriistu selgesõnaliselt käsuga `mode="2026-07-28"`. Kui poodi pole valitud,
kasutatakse mitme edasi-tagasi päringuga päringut (MRTR): server küsib sisendit ja klient
proovib vastusega uuesti. Testid kontrollivad lõpetatud ja sisendit nõudvaid tulemusi
tegelikul stdio-kanalil.

Tootmiskeskkond kasutab PostgreSQL-i/pgvectorit ja Azure OpenAI-d Microsoft Foundrys.
Testides asendatakse ainult need välised piirid konstruktorisse süstimise abil.
Tootmiskeskkonnas pole võltslülitit, võltsvektorite varuvarianti ega suvalise SQL-i tööriista
või autentimata HTTP-kuulajat.

## Käivita väliste teenusteta

Käivita PowerShellis hoidla juurkaustast:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Kontrolli, et Python teatab versiooniks `3.13.17`. macOS-is ja/Linuxis asenda see käsuga
`.venv/bin/python` ja kasuta vastavat shelli süntaksit.

Testide nõuded sisaldavad käitusaja nõudeid. Kõik otsesed käitusaja
versioonid on fikseeritud failis [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Testide nõuetega
paigaldatakse ka PostgreSQL-i parser SQL-i süntaksi kontrollimiseks. Vaja pole pilveteenusesse sisselogimist,
andmebaasi, Dockeri deemonit, tasulist teenust ega töölauarakenduse hosti.

Kui `TEST_DATABASE_URL` puudub, jäetakse üks selgesõnaline reaalandmebaasi test vahele. Edukas
võrguühenduseta käivitus ei sisalda nurjunud teste; vahele jäetud test ei kontrolli RLS-i.
Võrguühenduseta võltsobjektid on ainult testides kasutatav kood failides `tests/fakes.py` ja
`tests/stdio_server.py`; ära käivita neid tootmisserverina.

## Seadista päris rakendus

Vaata üle fail [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Soovi korral kopeeri see kohalikku keskkonda, kuid arvesta, et
Python ei laadi seda `.env` automaatselt. Edasta väärtused shelli
või hosti kaudu. Ära kunagi lisa hoidlasse sisestatud ühendusstringe ega tokeneid.

| Seadistus | Tähendus |
| --- | --- |
| `DATABASE_URL` | Piiratud õigustega, parooliga kaitstud asyncpg PostgreSQL-i DSN; mitte ettevalmistamise/superkasutaja sisselogimine |
| `ALLOWED_STORES` | Usaldusväärse kohaliku operaatori valitud komadega eraldatud poe ID-d, näiteks `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Valikuline kuni otsinguandmete/sisestamiseni: HTTPS-i ressursi lõpp-punkt ilma projektiteeta |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Sinu tegeliku ühilduva embedding'u juurutuse nimi |
| `EMBEDDING_DIMENSIONS` | `1536`, mis vastab skeemile ja adapterile |
| `INGEST_DATABASE_URL` | Ainult operaatorile mõeldud andmete sisestamise DSN; seda ei anta kunagi MCP-hostile |
| `TEST_DATABASE_URL` | Valikuline eeltäidetud ajutine andmebaas, mis kasutab piiratud õigustega käituskasutajat |

See on **kohaliku stdio-usalduspiir**. Ära võta vastu väärtusi `ALLOWED_STORES` päringutööriistade kasutajatelt, kliendi metaandmetest ega kontrollimata HTTP-päistest. Kaugühendusega
mitme kasutajaga/teenindamiseks vii lõpule
täiendav autoriseerimise kavandamine [enne kuulaja avalikustamist](../02-Security/README.md)
kuulaja avalikustamist.

## Valmista ette PostgreSQL

Kasuta uut, eraldatud ja ajutist andmebaasi, kus pgvector on saadaval ning sobiv
parooli/TLS-i/ja võrgukonfiguratsiooniga. Ettevalmistamise operaatorina käivita
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) üks kord ja seejärel [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Järgi [andmebaasi laboritöö juhiseid](../04-Database/README.md) rolli ja/parooli seadistamiseks.

Skeem loob ainult SELECT-õigusega `mcp_reader` rolli ja sunnib RLS-i kasutama kõigis rentniku
tabelites. Anna rakendusele eraldi mitteomanikust sisselogimisõigus, mis pärib selle rolli. Ära kunagi
anna sellele superkasutaja-, `BYPASSRLS`kirjutamis- ega suvalise skeemi loomise õigusi.
Käivitamisel keeldutakse ilmselgelt piirangutest mööda hiilivatest rollidest; andmebaasi õigused/ja omandiõigused vajavad siiski
operaatori ülevaatust ja reaalset kontrolli.

Algandmed on sünteetilised ja nende summad teada: Seattle'i vihmajope müügitulu on
`"160.00"` kahe ühiku eest; Redmondi aianduskinnaste müügitulu on `"36.00"` kolme ühiku eest.
Algandmete skript ei loo väljamõeldud embedding'eid.

## Käivita päris sõltuvustega

Kui `DATABASE_URL` ja `ALLOWED_STORES=seattle` on ette antud, käivita:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Sisesta maskeeritud viibale kogu käitusaja DSN, näiteks
`postgresql://zava_app:<password>@<host>:5432/zava_lab` kasutades oma tegelikku
parooli ja hosti. Kodeeri paroolis olevad reserveeritud märgid protsendikoodiga
vastavalt PostgreSQL-i ühenduse URI nõuetele. Ära kleebi mandaate jälgitavasse
faili ega probleemikirjeldusse.
Saadud keskkonnamuutuja on selle protsessi ja selle
alamprotsesside jaoks loetav; kasuta usaldusväärset terminali ja kustuta see lõpetamisel käsuga
`Remove-Item Env:DATABASE_URL`.

Klient kasutab selle keskkonna Pythonit, et käivitada `server.py`ning tuvastab tööriistad selgesõnaliselt
ja küsib Seattle'i müügiaruannet. Serveri enda käivituskäsk on
selle virtuaalkeskkonna abil. `python server.py` See ootab MCP stdio-sisendit; see pole brauseri URL.
Ainult otsing ja andmete sisestamine vajavad Foundry konfiguratsiooni. Kasuta

otsingu laboritööd
[eraldi teenusepakkuja](../07-Semantic-Search/README.md) identiteedile juurdepääsu andmiseks, loo päris vektorid käsuga
, ning võrdle `python ingest.py`semantilise
hübriid- ja/soovitustulemusi. Mudeli muutmisel tuleb vektorruumide segamise asemel/andmed uuesti sisestada.
andmed uuesti sisestada.

## Kontrolli päris PostgreSQL-i eraldatust

Määra `TEST_DATABASE_URL` piiratud õigustega käituskasutajale juba eeltäidetud
eraldi andmebaasi jaoks. Seejärel käivita käsk `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Kõigepealt määra `DATABASE_URL` ülal oleva maskeeritud viiba abil. Reaalne test vajab
luba mõlemale eeltäidetud poele juurde pääseda, seega kasuta piiratud õigustega andmebaasi sisselogimist
laboritööst 04, mitte ettevalmistamise sisselogimist. Tühjenda mõlemad keskkonnamuutujad, kui
oled reaalharjutused lõpetanud.

Test ei valmista ette/ega kustuta andmebaase, loo rolle ega juuruta midagi.
See kontrollib päris RLS-i keeldu ilma kontekstita, mõlemat poodi taaskasutatud ühenduse kaudu,
samaaegseid toiminguid, tagasipööramisega puhastamist ja kirjutuste keelamist. Ilma DSN-ita
jätab pytest need kontrollid vahele; võltsobjektid ei tõesta päris RLS-i toimimist.

## Mida õppisid

Üks terviklik rakendus võimaldab õpetada protokolli marsruutimist, turvalist andmebaasikasutust, päringuid
ja käituskeskkonna piire, dubleerimata poolikuid koodinäiteid.
Naase [õppetunni kaardi juurde](../README.md) või alusta
[sissejuhatust](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->