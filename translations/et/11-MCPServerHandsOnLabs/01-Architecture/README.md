# Põhiarhitektuuri põhimõisted

See õppetund on suunatud [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythoni **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectorit **2.18.0**.
See on arhitektuuriõppetund [ühise rakenduse](../solution/README.md),
mitte teise eraldiseisva serveri kohta.
Arvesta 45–90 minutiga, seadistamise ja allalaadimisteta. Loe
[sissejuhatust](../00-Introduction/README.md) kõigepealt; võrguühenduseta harjutus
vajab samuti [lahenduse seadistamist.](../solution/README.md#run-without-external-services).

## Õpieesmärgid

- Analüüsi protokolli-, äri-, andme- ja taristukihte.
- Selgita iga komponendi vastutust.
- Kavanda mitme rentnikuga relatsiooniskeem.
- Rakenda ühenduste koondamist ja ressursside eluea haldamist.
- Rakenda vigade käsitlemise ja logimise mustreid.
- Hinda arhitektuurilisi kompromisse.

## Jälgi sõltuvusgraafi

| Fail | Vastutus | Loe seda, et mõista |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, tööriistad, kasutajaidentiteedi kontrollid, MRTR | Päringupiirid |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Seaded, hoidla- ja vektoriteguri protokollid, päris adapterid | Ressursside eluiga ja SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Jaemüügitabelid, võtmed, RLS ja indeksid | Andmete terviklus |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Ametlik klient, selgesõnaline avastamine ja kutsed | Protokolli voog hosti poolel |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Ainult operaatorile mõeldud vektorite sisestamine | Lugemis- ja kirjutamisõiguste eraldamine |

`create_server(repository, embedder, principal)` ühendab ametliku SDK
sisestatud välissõltuvustega. Tootmiskeskkond loob päris adapterid failis
`dependencies`; testid loovad testipaketis võltsadapterid. Tootmiskeskkonnas pole
keskkonnamuutujat, mis turvalisuse välja lülitaks või asendaks andmebaasi näidisandmetega.

Tootmiskeskkonna elutsükkel avab ühenduste kogumi ja HTTP-kliendi ühe korra ning sulgeb need
seiskamisel. Iga andmebaasitoiming hangib oma ühenduse ja tehingu.
Ära hoia hõivatud ühendust, poevalikut ega kandjatunnust
protsessiülesel „praeguse kasutaja” objektil.

## Erista transpordi eluiga volitustest

MCP 2026-07-28 päringud on iseseisvad. HTTP-ühenduse või stdio
toru taaskasutamine ei autendi uut toimingut. Kohaliku protsessi kasutajaidentiteedi
määrab usaldatud operaator, samas kui iga tööriistakutse annab poe ja
päringuparameetrid.

Kaugkasutusega mitme kasutajaga rakenduses tuleta kasutajaidentiteet märgist, mida valideeritakse igas
**HTTP-päringus**, seejärel kasuta seda päringupõhist identiteeti samas teenusepiiris. Ära muuda
seda `ALLOWED_STORES` kliendi juhitavaks ega kasuta edastatud päist
identiteedina ilma kaitstud ja autenditud lüüsi lepinguta.

Nende piiratud päringute jaoks pole kõnedeülest rakendusekäepidet vaja. Kui
lisad lehitsemise või aruandetöö, muuda käepide selgesõnaliseks, läbipaistmatuks, lühiealiseks,
tühistatavaks ning seo see autenditud kutsuja, rentniku, toimingu ja
normaliseeritud argumentidega. Autoriseeri iga otsing uuesti. Käepide pole kandja
autentimistõend ega luba poe muutmiseks.

## Kavanda andmebaasikiht

Iga rentnikule kuuluv tabel sisaldab `store_id`. Liitvõõrvõtmed takistavad
ühe poe ridaüksusel viitamast teise poe tootele või müügile.
Päringud sisaldavad selgesõnalist poe tingimust **ja** kasutavad RLS-i täiendava kaitsekihina.

`PostgresRepository.connection` avab `transaction(readonly=True)` ja kutsub
`set_config('app.store_id', $1, true)`. Viimane `true` muudab konteksti
tehingupõhiseks. Kinnitamine, tagasipööramine ja tühistamine peavad kõik ühenduse vabastama,
jätmata järgmise kutsuja poodi ühendusele külge.

Käitusaegne roll pole tabeli omanik, superkasutaja ega `BYPASSRLS` roll. Sellel on
ainult SELECT-õigused. Ühenduste kogum piirab samaaegsete ühenduste arvu viiega ja
kehtestab kümnesekundilise käsu/ajalõpu. Need on näidispiirangud,
mitte universaalsed suuruse valimise soovitused.

## Vali kasulikud vead ja telemeetria

Oodatavad sisendi-, autoriseerimis- ja sõltuvusvead muutuvad tööriistavigadeks,
mitte tühjadeks edukateks aruanneteks. Andmebaasi/pakkuja üksikasjad jäävad operaatori
diagnostikasse ainult puhastatud veatüüpidena. Tööriistanimed ja kulunud aeg on
ohutud töökorralduslikud sildid; toorpäringud, SQL-i väärtused, märgid ja kliendiread
ei ole.

Aruandetööriist kirjutab puhastatud ridade arvu standardveaväljundisse Pythoni
`logging` mooduli kaudu. See ei saada MCP logiteavitusi: protokolli logimine
(`logging/setLevel`, `notifications/message`) on 2026-07-28 seisuga aegunud, seega
näidis ei sõltu SDK aegunud logimisabifunktsioonist. Päring, mis
annab `io.modelcontextprotocol/logLevel` metaandmete võtme, ei saa ikkagi
protokolli logiteavitust. Operaatori logid jäävad standardveaväljundisse, et standardväljund jääks MCP
JSON-RPC-ks.

## Harjutus

Käivita [võrguühenduseta testikomplekt](../solution/README.md#run-without-external-services).
Jälgi ühe eduka aruande ja ühe andmebaasivea liikumist läbi lähtekoodi ja
testide. Seejärel joonista oma kihipiir kaugkasutaja jaoks, kelle identiteet on tokeniga autenditud,
muutmata hoidla liidest.

Võrdle ühisskeemi RLS-lahendust rentniku kohta eraldi andmebaasidega. Arutle
ühenduste arvu, migratsioonide, varukoopiatest taastamise, operaatorivigade ja mõjuraadiuse üle. Selgita, miks indeksite skaneerimise sundimine või ühenduste kogumi kasvatamine
mõõtmisteta võib jõudlust halvendada.
See võib jõudlust halvendada.

Kontrolli vastust: tehingupõhine poe seadistus lõpeb tehinguga,
samas kui ühenduste kogum võib ühendust uuesti kasutada. Eraldi andmebaas rentniku kohta annab
teistsuguse isoleerimispiiri, kuid lisab ettevalmistamise ja migratsioonitöö.

## Mida õppisid

Jaga taristut, mitte kaudset kasutajaõigust.
[Eelmine: sissejuhatus](../00-Introduction/README.md) |
[Järgmine: turvalisus ja mitme rentniku tugi](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->