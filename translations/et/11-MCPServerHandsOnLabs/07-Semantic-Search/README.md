# Semantilise otsingu integratsioon

See õppetund on suunatud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythonit **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectorit. **2.18.0**.
Selle etapi käivitatav lähtekood on [pakkuja- ja hoidlaadapterid](../../../../11-MCPServerHandsOnLabs/solution/retail.py) ning
[andmekogumiskäsk](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) .
Arvestage 45–90 minutiga, seadistamist ja pilvetaristu ettevalmistamist arvestamata. Lõpetage
[tööriista arendus](../06-Tools/README.md). Reaalajas andmete sisestamiseks ja otsinguks on vaja
andmebaasi laborist 04 ja valikulist pakkuja konfiguratsiooni laborist 03;
adapteritestid ei vaja kumbagi teenust.

## Õpieesmärgid

- Integreerida Azure OpenAI manustused Microsoft Foundrys.
- Kasutada pgvectori koosinussarnasust.
- Luua loomulikus keeles toodete otsing.
- Kombineerida täisteksti- ja vektorsignaale.
- Mõõta ja optimeerida vektorpäringuid.
- Luua toodete sarnasusel põhinevaid soovitusi.

## Hoia andmete sisestamine ja päringud ühilduvana

Manustus on arvuline esitus, mitte dokumendi identifikaator ega
õigus. Võrdle vektoreid ainult siis, kui need on loodud ühilduvate
mudeli/juurutuse seadete ja mõõtmetega. See näidis küsib 1536 mõõdet
ja talletab `vector(1536)`. Vali juurutus, mis seda päringut toetab;
ära eelda ühilduvust kasutaja valitud juurutusnime põhjal.

Rakenduse pakkujaadapter kasutab ressursi lõpp-punkti ja lisaks
`/openai/v1/embeddings`. Päringu `model` on tegelik juurutuse nimi.
See hangib pakkuja jaoks eraldi Entra juurdepääsutõendi ega edasta edasi
MCP-tõendit. Vaata [ametlikku manustuste juhendit](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Juhuslike vektorite ega väljamõeldud järjestuste kasutamiseks pole varulahendust. HTTP-tõrked kuvatakse
vigadena; vigased, lõpmatud, null- või vale pikkusega vektorid lükatakse tagasi.
Süstimise teel antud pakkuja test kontrollib väljuvat päringut ja vastuse kuju,
kuid tegeliku juurutuse ja identiteedi kontrollimiseks on vaja reaalajas päringut
sobivate mandaatidega.

## Loo toodete vektorid

Lõpeta [andmebaasi seadistamine](../04-Database/README.md) ja
[pakkuja konfigureerimine](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Vaata kirjeldused üle, enne kui saadad need välisele pakkujale. Kaasatud
kirjed on sünteetilised; tegelikel toodete/kliendiandmetel võivad kehtida täiendavad
andmete asukohanõuded ja konfidentsiaalsusnõuded.

Sisesta `INGEST_DATABASE_URL` ainult operaatori andmete sisestamise protsessi jaoks, kasutades
eraldi piiratud sisselogimist, mis pärib õigused `mcp_ingest` laborist 04. See saab lugeda
tootekirjeldusi ja lisada poe ulatuses poliitikate alusel manustusi, kuid mitte
muuta müügi- ega kliendiandmeid. See erineb käitusaegsest sisselogimisest. Andmete sisestamine
ei saa MCP-kutsujalt suvalist teksti ega ole tööriistana kättesaadav.

Käivita `solution`asukohast:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Sisesta ka `DATABASE_URL` ja `ALLOWED_STORES` nagu on kirjeldatud jaotises
[lahenduse seadistamine](../solution/README.md#run-against-real-dependencies), ning labori 03 pakkuja seaded. Andmete sisestamise programm ei kuva õnnestumisteadet:
tavapärane lõpetamine tähendab, et töö sai valmis; tõrke korral prinditakse veateade. Kustuta
andmebaasi ühendusstring pärast seda terminalist
käsuga `Remove-Item Env:INGEST_DATABASE_URL`.

Andmete sisestamine piiritleb iga tehingu poega, kutsub tegelikku pakkujat väljaspool
tehingut ja seob seejärel tagastatud vektori SQL-väärtusena. See ei
hoia andmebaasitehingut avatuna, oodates välist manustuspäringut.
Korduskäivitamisel uuendatakse olemasolevaid `(store_id, product_id)` manustusi.

Selles väikeses laboris kasutatakse üht seadistatud juurutust ja manustuste vahemälu pole. Mudeli
migreerimisel ehita vektorkorpus uuesti versioonitud tabeli/indeksis ja
vaheta päringud aatomiliselt; ära sega vanu/uute vektoritega. Tootmiskeskkonna vahemälu võti
peab sisaldama rentniku/andmete klassifikatsiooni, mudeli versiooni, mõõtmeid ja
normaliseeritud teksti; vahemälu suurus peab olema piiratud ning sellel peavad olema aegumistähtaeg ja kehtetuks tunnistamise võimalus.

## Võrdle semantilist ja hübriidotsingut

Kutsu `search_products` välja ühilduva hosti, näiteks valikulise
[VS Code’i seadistuse](../09-VS-Code/README.md)kaudu, kasutades:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

See on tööriista argumentide objekt. Tööriist kontrollib autoriseerimist **enne**
pakkuja kutsumist, nii et keelatud poodide puhul ei kulu pakkuja ressursse
ega tehta andmebaasipäringuid. Kaasasolev `client.py` näitab `sales_summary` ainult seda;
see ei käivita otsingut. Kui ühilduvat hosti pole, kasuta selle asemel võrguühenduseta
pakkuja- ja protokolliteste; need ei hõlma reaalajas otsingut.

Semantiline režiim järjestab tulemused `1 - cosine_distance`alusel. Hübriidrežiim ühendab selle skoori
PostgreSQL-i täistekstiotsingu skooriga, kasutades selgesõnalisi näidiskaale 0,7 ja 0,3.
Need skoorid pole kalibreeritud asjakohasuse tõenäosused ja kaalud pole
tõenduspõhiselt optimaalsed. Deterministlik toote ID järgi viigimurdmine muudab
võrdsete skooride järjestuse stabiilseks.

Fikseeritud hübriidpäring on loodud selguse ja väikese andmestiku täpse hindamise huvides.
See ei väida, et HNSW kandidaatide leidmine oleks tõhus. Suuremate andmemahtude korral võrdle
rentniku järgi filtreeritud kandidaatide hulki, pööratud järkude liitmist ja täpseid võrdlusaluseid
enne otsingukäitumise muutmist. Pööratud järkude liitmine kombineerib järjestusi
iga üksuse loendites paiknemise põhjal; saagis näitab, kui palju asjakohaseid
tulemusi otsing leiab. Hinda saagist pärast RLS-filtreerimist.

## Soovita seotud tooteid

`recommend_products(store_id, product_id, limit)` loeb algtoote vektori
sama poe kontekstis, otsib sarnaseid tooteid ja jätab algtoote välja.
Teise poe toote ID ei möödu RLS-ist ega rakenduse poe kontrollist.
Puuduvatest manustustest antakse selgesõnaliselt teada.

Otsing tagastab lähte-toodete ID-d, nimed, kirjeldused ja sarnasuse. Host
võib kasutada neid fakte viidetega otsingupõhise genereerimise kontekstina, säilitades
juhiste ja/andmete eraldatuse. See näidis ei mõtle välja vestlusmudeli
juurutust ega saada otsingutulemusi märkamatult teisele pakkujale.

## Harjuta

Koosta väike asjakohasuse kogum: päringu tekst, lubatud pood, oodatavad tooted
ja tahtlikult ebaolulised üksused. Võrdle semantilise ja hübriidotsingu saagist
kindla tulemuste arvu, latentsuse ja pakkuja kulude korral. Lisa tühjad tulemused ja pood, kus
vektoreid pole. Ära esita näidispakkuja vastuste põhjal neid mõõtmistulemusi.

Käivita pakkujaadapteri testid kõigepealt käsuga `solution` esmalt:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testid peaksid lõppema tõrgeteta; neis kasutatakse süstimise teel antud pakkujat.
Pärast reaalajas andmete sisestamist kontrolli vektorite arvu/ja mõõtmeid poe kohta ning käivita otsing
käitusaegse rolliga. Pane kirja tegeliku mudeli/juurutuse/versioon ja kuupäevad koos
mõõtmistulemustega.

Kontrolli arusaamist: kui pakkuja manustuste loomine ebaõnnestub, tagastab otsing
väljamõeldud tulemuste asemel vea. Reaalajas asjakohasuse võrdlus nõuab
päris vektoreid, mis on loodud ühilduva mudeli ja mõõtmete seadetega.

## Mida õppisid

Kasulik otsing eeldab ühilduvaid vektoreid, rentnike eraldatust ja mõõdetud
asjakohasust. [Eelmine: tööriista arendus](../06-Tools/README.md) |
[Järgmine: testimine ja silumine](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->