# Andmebaasi kujundus ja skeem

See õppetund on mõeldud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythonit **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectorit **2.18.0**.
Selles õppetunnis on SQL andmebaasi seadistamiseks, mitte iseseisva MCP-serveri loomiseks.
Arvesta 45–90 minutiga, millele ei lisandu paigaldus- ja ettevalmistusaeg. Lõpeta
[seadistamine](../03-Setup/README.md); praktiliseks harjutuseks on lisaks vaja
eraldi PostgreSQL-i installatsiooni, pgvectorit `psql`ja ettevalmistusrolli.

## Õpieesmärgid

- Kujunda mitme rentnikuga jaemüügi skeem.
- Kasuta PostgreSQL-i koos pgvectoriga.
- Seadista andmete eraldamiseks RLS.
- Loo sünteetilised testandmed.
- Optimeeri jaemüügipäringuid mõõdetud plaanide põhjal.
- Rakenda ja kontrolli varundamise/ning taaste protseduure.

## Loo terviklik jaemüügiandmete mudel

Loe [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) algusest lõpuni enne selle rakendamist.
See loob kuus rentniku võtmetega tabelit:

| Tabel | Eesmärk | Oluline seos |
| --- | --- | --- |
| `stores` | Rentnike register | `store_id` primaarvõti |
| `products` | Tootekataloog, hinnad ja laoseis | `(store_id, product_id)` |
| `customers` | Sünteetilised kliendiandmed | `(store_id, customer_id)` |
| `sales` | Kuupäevastatud kliendiostud | Liitvõõrvõti kliendile |
| `sale_items` | Toote kogus ja müügihind ostuhetkel | Liitvõõrvõtmed müügile ja tootele |
| `product_embeddings` | Otsinguvektorid | Liitvõõrvõti tootele |

Müügihind kuulub müügirea juurde, nii et hilisemad kataloogihinna muudatused ei
kirjuta ajaloolist tulu ümber. Arvulised piirangud välistavad negatiivsed hinnad ja
laoseisu ning nulli või negatiivse müügikoguse. Liitvõtmed välistavad kauplustevahelised
viited ka juhul, kui kauplused kasutavad uuesti samu numbrilisi toote-/ja kliendi-ID-sid.

Kõigil kuuel tabelil on RLS lubatud ja jõustatud. SELECT-poliitika võrdleb `store_id`
tehingu lokaalse sättega ega tagasta ridu, kui see säte
puudub/või on tühi. Roll `mcp_reader` saab ainult SELECT-õiguse.

## Valmista ette ajutine laboriandmebaas

Kasuta eraldatud PostgreSQL-i installatsiooni, kus pgvector on saadaval, ning
parooliga kaitstud loopback-kuulajat või heakskiidetud privaatteenust. Ära luba
trust-autentimist, ära ava jagatud hosti ega kasuta tootmisandmebaasi uuesti.

Loo operaatorina **uus tühi spetsiaalne andmebaas** kasutades heakskiidetud
andmebaasitööriistu. Näiteks PostgreSQL-i `createdb` ja `psql` tööriistade
paigaldamise järel vali esmalt kaitstud libpq konfiguratsiooni kaudu siht-host ja
ettevalmistuskasutaja. Ettevalmistusidentiteedil peab olema õigus luua andmebaas,
rolle ja laiendus. Jagatud klastris kontrolli kõigepealt, et
rollinimed `mcp_reader` ja `mcp_ingest` poleks juba kasutusel: rollid kehtivad
kogu klastris.

Järgmised käsud käivitatakse asukohast `solution`. Kasuta parooliviipa või kaitstud
mandaadifaili, selle asemel et parool käsusse lisada:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` tavaliselt ei väljasta õnnestumise korral midagi; iga `psql` käsk lõpeb märgiga
`COMMIT`. Peatu, kui mõni käsk ebaõnnestub. Failid loovad objektid; need ei kustuta
olemasolevaid andmebaase ega kirjuta vaikselt varasemat laborit üle. Algandmete laadimiseks on vaja
ettevalmistuse superkasutajat, sest jõustatud RLS kehtib ka tavaliste omanike puhul.

Loo selles spetsiaalses klastris mitteomanikust sisselogimisroll, mis pärib
`mcp_reader`. Kasuta interaktiivset parooliviipa, mitte SQL-i sisse salvestatud parooli:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Käivita psql-is `\password zava_app`, seejärel anna spetsiaalse laboriandmebaasi CONNECT-õigus
vastavalt oma andmebaasi juurdepääsupoliitikale. Hoia ettevalmistusroll ja andmete
sisestamise roll eraldi rollist `zava_app`. Kontrolli, et käitusaegne sisselogimine ei saaks
luua objekte skeemis `public` ega `retail`; võta avalikult skeemilt loomise õigused ära,
kui klastri vaikesätted neid endiselt annavad.

Manustamisetapi jaoks loo **eraldi** sisselogimisroll, mis pärib rolli `mcp_ingest`
ja määra selle parool interaktiivselt:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Skeem annab sellele grupile lugemisõiguse ning INSERT-õiguse/ja UPDATE-õiguse ainult manustustele,
koos kauplusepõhiste kirjutamispoliitikatega. See ei anna kirjutamisõigust müükidele/ega klientidele ning ei anna
käitusaegsele sisselogimisele grupi liikmesust. Kasuta seda sisselogimist ainult `INGEST_DATABASE_URL`.

Algandmete fail sisaldab kaht kauplust, kolme toodet, sünteetilisi kliente ning
teadaolevate summadega müüke. See ei sisalda **väljamõeldud manustusi**. Käivita see
spetsiaalse ettevalmistuse superkasutajana; jõustatud RLS ei ole ettekääne
kirjutamisõiguste andmiseks käitusaja rollile.

## Kontrolli tegelikku eraldatust

Seadista `TEST_DATABASE_URL` piiratud õigustega käitusaegse sisselogimisega ja käivita
[reaalajas RLS-test](../solution/README.md#verify-real-postgresql-isolation).
See kontrollib puuduvaid kontekstiandmeid, mõlema kaupluse kasutamist ühe ühendusega ühenduskoondis, samaaegseid
päringuid, tagasipööramise järgset puhastamist ja keelatud kirjutamisi.

Võrguühenduseta tehingumockid ei tõesta RLS-i toimimist. PostgreSQL-i parser ei tõesta,
et pgvectori laiendus on olemas või et rolliõigused ja poliitikad toimivad. Käivita
reaalajas test oma andmebaasi vastu, et neid omadusi kontrollida.

## Mõista vektorite salvestamist ja indekseid

Näidis kasutab `vector(1536)`-i, koosinuskaugust ja HNSW-indeksit. See on
selgesõnaline skeemivalik, mitte väide kõigi mudelite väljundi kohta. Andmete sisestamisel ja
päringutes kasutatavad manustused peavad kasutama sama juurutuse/mudeli konfiguratsiooni ja mõõtmeid.
Tutvu enne vektorite loomist [semantilise otsinguga](../07-Semantic-Search/README.md) .
Koosinuskaugus võrdleb vektorite suundi. Hierarchical Navigable Small World
((HNSW)) on indeks, millega saab lähedasi vektoreid tõhusalt leida.

Piiratud müügipäring kasutab `(store_id, sold_on)` indeksit. Tootekirjeldustel
on täistekstiotsingu jaoks Generalized Inverted Index ((GIN)) . Lihtne
kombineeritud hübriidjärjestuse päring ei pruugi
kasutada teksti- ega/vektoriindeksit optimaalselt; jäta täpne järjestamine väikeste laborite jaoks,
seejärel hinda kandidaatide leidmist/ja tulemuste ühendamist ning rentnikupõhiseid päringuplaane päris andmetel.

Kasuta `EXPLAIN (ANALYZE, BUFFERS)` esinduslike kirjutuskaitstud päringute puhul test-
andmebaasis. Võrdle päringuplaane ja tulemusi enne ja/pärast indekseerimist. Ära sunni
`enable_seqscan=off`-i, ära määra tavaliste ühenduskoondise ühenduste jaoks serveriõigustega sätteid
ega väida läbilaskevõime näitajaid ilma mõõtmisteta.

## Varundamise ja taastamise harjutus

Kasuta heakskiidetud `pg_dump`tööriistu ja varunda ainult oma spetsiaalset laboriandmebaasi kohandatud
vormingus. Taasta see **teise tühja ajutisse andmebaasi** ning peatu vigade korral. Rollid on klastri tasemel objektid; loo piiratud `pg_restore`
rolli liikmesus teadlikult uuesti ning vaata pärast taastamist õigused üle.
Kontrolli taastatud andmebaasis ridade arvu, teadaolevaid müügisummasid, vektorite mõõtmeid,

kontekstita keeldu RLS-i tõttu ning lubatud kaupluste tulemusi. See, et fail
on kettal olemas, ei tähenda, et taastamistest õnnestus. Kaitse varukoopiafaile
tundlike andmetena ning järgi oma organisatsiooni säilituspoliitikat.
Kontrolli arusaamist: käitusaegne sisselogimisroll ei tohi tabeleid omada ega RLS-ist mööda minna. Algandmed sisaldavad Seattle'i tulu summas

kahe vihmajope eest;
reaalajas test kontrollib seda päris andmebaasis. `"160.00"` Õpitu
Skeemi terviklus, vähimate õiguste põhimõte, RLS ja tehingu ulatus toetavad üksteist.

## Eelmine: seadistamine

Järgmine: serveri rakendamine
Need tugevdavad üksteist. [Eelmine: seadistamine](../03-Setup/README.md) |
[Järgmine: serveri rakendamine](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->