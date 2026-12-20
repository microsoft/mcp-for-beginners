# Duomenų bazės projektavimas ir schema

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirinktinai „Inspector“. **2.18.0**.
Šioje pamokoje SQL naudojamas duomenų bazei parengti, o ne atskiram MCP serveriui kurti.
Skirkite 45–90 minučių, neįskaitant diegimo ir parengimo. Užbaikite
[parengimą](../03-Setup/README.md); praktiniam pratimui taip pat reikės
laikinos PostgreSQL instaliacijos, pgvector `psql`ir parengimo vaidmens.

## Mokymosi tikslai

- Suprojektuoti kelių nuomininkų mažmeninės prekybos schemą.
- Naudoti PostgreSQL su pgvector.
- Sukonfigūruoti RLS duomenims izoliuoti.
- Sugeneruoti sintetinius bandymų duomenis.
- Optimizuoti mažmeninės prekybos užklausas pagal išmatuotus planus.
- Įgyvendinti ir patikrinti atsarginio kopijavimo/ir atkūrimo procedūras.

## Sukurti nuoseklų mažmeninės prekybos duomenų modelį

Prieš taikydami perskaitykite failą [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) nuo pradžios iki galo.
Jis sukuria šešias lenteles su nuomininkų raktais:

| Lentelė | Paskirtis | Svarbus ryšys |
| --- | --- | --- |
| `stores` | Nuomininkų registras | `store_id` pirminis raktas |
| `products` | Katalogas, kainos ir atsargos | `(store_id, product_id)` |
| `customers` | Sintetiniai klientų įrašai | `(store_id, customer_id)` |
| `sales` | Datomis pažymėti klientų pirkimai | Sudėtinis kliento išorinis raktas |
| `sale_items` | Produkto kiekis ir kaina pardavimo metu | Sudėtiniai pardavimo ir produkto išoriniai raktai |
| `product_embeddings` | Paieškos vektoriai | Sudėtinis produkto išorinis raktas |

Pardavimo metu galiojusi kaina turi būti saugoma eilutės elemente, kad vėliau pakeitus katalogo kainą nereikėtų
perrašyti istorinių pajamų. Skaitinės apribojimo sąlygos neleidžia nustatyti neigiamų kainų ir
atsargų ar neneigiamų pardavimo kiekių. Sudėtiniai raktai neleidžia sukurti nuorodų į kitas parduotuves,
net jei parduotuvės naudoja tuos pačius skaitinius produktų/ir klientų ID.

Visose šešiose lentelėse įjungta ir priverstinai taikoma RLS. SELECT politika lygina `store_id`
su operacijos vietiniu nustatymu ir negrąžina jokių eilučių, jei šio nustatymo
nėra/arba jis tuščias. Vaidmeniui `mcp_reader` suteikta tik SELECT teisė.

## Parenkite laikiną bandomąją duomenų bazę

Naudokite izoliuotą PostgreSQL instaliaciją, kurioje pasiekiamas pgvector, ir
slaptažodžiu apsaugotą vietinę sąsają arba patvirtintą privačią paslaugą. Neįjunkite
patikimo autentifikavimo, neatskleiskite bendro prieglobos serverio ir nenaudokite gamybinės duomenų bazės.

Kaip operatorius, sukurkite **naują, tuščią, tam skirtą duomenų bazę** naudodami patvirtintą
duomenų bazės įrankį. Pavyzdžiui, įdiegę PostgreSQL `createdb` ir `psql` įrankius,
pirmiausia pasirinkite norimą prieglobos serverį ir parengimo naudotoją naudodami
apsaugotą libpq konfigūraciją. Parengimo tapatybei turi būti suteikta teisė
kurti duomenų bazę, vaidmenis ir plėtinį. Bendrame klasteryje pirmiausia patikrinkite, ar
vaidmenų pavadinimai `mcp_reader` ir `mcp_ingest` dar nenaudojami: vaidmenys yra
viso klasterio objektai.

Toliau pateiktos komandos vykdomos iš `solution`. Vietoj slaptažodžio įrašymo į komandą naudokite jo įvedimo raginimą arba apsaugotą
prisijungimo duomenų failą:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` paprastai sėkmingai įvykdžius nieko neišveda; kiekviena `psql` komanda baigiasi
`COMMIT`. Jei kuri nors komanda nepavyksta, sustokite. Failai sukuria objektus; jie neištrina
esamų duomenų bazių ir tyliai neperrašo ankstesnės bandomosios aplinkos. Sėklinių duomenų įkėlimui reikia
parengimo supernaudotojo, nes priverstinė RLS taikoma įprastiems savininkams.

Šiame dedikuotame klasteryje sukurkite ne savininko prisijungimo vaidmenį, kuriam paveldėjimo tvarka suteiktas
`mcp_reader`. Naudokite interaktyvų slaptažodžio įvedimo raginimą, o ne SQL slaptažodį, kuris būtų įrašytas į failą:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

psql aplinkoje paleiskite `\password zava_app`, tada, jei to reikalauja jūsų duomenų bazės prieigos politika, suteikite CONNECT teises dedikuotai bandomajai
duomenų bazei. Parengimo ir duomenų įkėlimo vaidmenis atskirkite nuo
. Patikrinkite, ar vykdymo metu naudojamas prisijungimo vaidmuo negali `zava_app`kurti objektų
schemoje `public` arba `retail`; jei pagal klasterio numatytuosius nustatymus vis dar suteikta vieša schemos kūrimo teisė, ją atšaukite.
jūsų klasteryje.

Įterpinių parengimo etapui sukurkite **kitą** prisijungimo vaidmenį, paveldintį `mcp_ingest`
vaidmenį, ir interaktyviai nustatykite jo slaptažodį:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Schema šiai grupei suteikia skaitymo prieigą ir tik INSERT/bei UPDATE teises įterpiniams,
taikant parduotuvės aprėpties rašymo politikas. Ji nesuteikia rašymo teisių pardavimams,/klientams ar
narystės vykdymo metu naudojamam prisijungimo vaidmeniui. Šį prisijungimo vaidmenį naudokite tik `INGEST_DATABASE_URL`.

Sėklinių duomenų faile yra dvi parduotuvės, trys produktai, sintetiniai klientai ir
pardavimai su žinomomis sumomis. Jame nėra **išgalvotų įterpinių**. Paleiskite failą kaip
dedikuotas parengimo supernaudotojas; priverstinė RLS nėra pagrindas
suteikti rašymo teises vykdymo metu naudojamam vaidmeniui.

## Patikrinkite tikrąją izoliaciją

Sukonfigūruokite `TEST_DATABASE_URL` naudodami apribotą vykdymo metu naudojamą prisijungimo vaidmenį ir paleiskite
[tiesioginį RLS testą](../solution/README.md#verify-real-postgresql-isolation).
Jis patikrina, kas nutinka, kai konteksto nėra, abiejose parduotuvėse naudojant vieno ryšio telkinį, lygiagrečiose
užklausose, po atšaukimo išvalant duomenis ir bandant atlikti neleidžiamus įrašymus.

Neprisijungus naudojami operacijų imitavimo testai neįrodo, kad RLS veikia. PostgreSQL analizatorius neįrodo,
kad pgvector plėtinys yra įdiegtas arba kad vaidmenų teisės ir politikos veikia. Paleiskite
tiesioginį testą savo duomenų bazėje, kad patikrintumėte šias savybes.

## Supraskite vektorių saugojimą ir indeksus

Pavyzdyje naudojamas `vector(1536)`, kosinuso atstumas ir HNSW indeksas. Tai
aiškiai pasirinkta schema, o ne teiginys apie kiekvieno modelio išvestį. Įterpinių generavimui ir
užklausoms naudojami įterpiniai turi būti kuriami pagal tą pačią diegimo/modelio konfigūraciją ir matmenį.
Prieš generuodami vektorius, peržiūrėkite [semantinę paiešką](../07-Semantic-Search/README.md) .
Kosinuso atstumas lygina vektorių kryptis. Hierarchinis naviguojamas mažojo pasaulio
((HNSW)) indeksas skirtas efektyviai rasti netoliese esančius vektorius.

Ribotoje pardavimų užklausoje naudojamas `(store_id, sold_on)` indeksas. Produktų aprašymams
naudojamas apibendrintas invertuotas indeksas ((GIN),) skirtas viso teksto paieškai. Paprasta
kombinuota hibridinio reitingavimo užklausa gali
teksto arba/vektorių indeksų naudoti neoptimaliai; mažose bandomosiose aplinkose palikite tikslų reitingavimą,
o tada įvertinkite kandidatų paiešką,/rezultatų suliejimą ir pagal nuomininką atrinktų planų veikimą su tikrais duomenimis.

Naudokite `EXPLAIN (ANALYZE, BUFFERS)` reprezentatyvioms, tik skaitymo užklausoms bandomojoje
duomenų bazėje. Prieš indeksavimą ir po jo palyginkite planus bei rezultatus. Nenaudokite priverstinai/ir po indeksavimo. Neverskite naudoti
`enable_seqscan=off`, nenustatykite privilegijuotų serverio parametrų įprastuose ryšio telkinio
ryšiuose ir neteikite našumo rodiklių be matavimų.

## Atsarginio kopijavimo ir atkūrimo pratimas

Naudodami patvirtintus `pg_dump`, sukurkite atsarginę tik savo dedikuotos bandomosios duomenų bazės kopiją pasirinktiniu
formatu. Atkurkite ją į **kitą tuščią laikiną duomenų bazę** ir sustokite, jei įvyksta klaida. `pg_restore`
Vaidmenys yra viso klasterio objektai; iš naujo apgalvotai sukurkite apriboto vaidmens
narystę ir atkūrę peržiūrėkite teises.

Atkurtoje duomenų bazėje patikrinkite eilučių skaičių, žinomas pajamų sumas, vektorių matmenis, RLS atsisakymą, kai nėra
konteksto, ir autorizuotos parduotuvės rezultatus. Vien tai, kad failas
yra diske, nereiškia, jog atkūrimo bandymas sėkmingas. Atsarginių kopijų failus laikykite
jautriais duomenimis ir laikykitės savo organizacijos saugojimo politikos.

Patikrinkite, ar supratote: vykdymo metu naudojamas prisijungimo vaidmuo negali būti lentelių savininkas ir negali apeiti
RLS. Sėkliniuose duomenyse dviejų lietpalčių Sietlo pajamos yra `"160.00"` ;
tiesioginis testas tai patikrina tikroje duomenų bazėje.

## Ką išmokote

Schemos vientisumas, mažiausių privilegijų principas, RLS ir operacijos aprėptis stiprina vienas
kitą. [Ankstesnė: parengimas](../03-Setup/README.md) |
[Kita: serverio įgyvendinimas](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->