# Pagrindinės architektūros sąvokos

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirenkamą Inspector **2.18.0**.
Tai architektūros pamoka apie [bendrą programą](../solution/README.md),
o ne apie antrą atskirą serverį.
Skirkite 45–90 minučių, neįskaitant diegimo ir atsisiuntimų. Pirmiausia perskaitykite
[įvadą](../00-Introduction/README.md) o neprisijungus atliekamai užduočiai
taip pat reikia [sprendimo paruošimo](../solution/README.md#run-without-external-services).

## Mokymosi tikslai

- Išanalizuoti protokolo, verslo, duomenų ir infrastruktūros sluoksnius.
- Paaiškinti kiekvieno komponento atsakomybę.
- Suprojektuoti kelių nuomininkų reliacinės duomenų bazės schemą.
- Įgyvendinti jungčių telkimą ir išteklių gyvavimo trukmės valdymą.
- Taikyti klaidų apdorojimo ir registravimo šablonus.
- Įvertinti architektūrinius kompromisus.

## Vadovaukitės priklausomybių grafu

| Failas | Atsakomybė | Skaitykite norėdami sužinoti apie |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, įrankius, subjekto patikras, MRTR | Užklausų ribos |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Nustatymai, saugyklos ir įterpimo protokolai, tikrieji adapteriai | Išteklių gyvavimo trukmė ir SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Mažmeninės prekybos lentelės, raktai, RLS ir indeksai | Duomenų vientisumas |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Oficialus klientas, aiškus aptikimas ir iškvietimai | Protokolo eiga pagrindinėje programoje |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Tik operatoriui skirtas įterpimų apdorojimas | Skaitymo ir rašymo teisių atskyrimas |

`create_server(repository, embedder, principal)` sujungia oficialų SDK su
įterptomis išorinėmis priklausomybėmis. Produkcinėje aplinkoje kuriami tikrieji adapteriai faile
`dependencies`; testai sukuria netikrus adapterius testų pakete. Produkcinėje aplinkoje nėra
aplinkos kintamojo, kuris išjungtų saugumą arba pakeistų duomenų bazę fiktyviais duomenimis.

Produkcinės aplinkos gyvavimo ciklo metu vieną kartą atidaromi jungčių telkinys ir HTTP klientas, o uždaromi
išjungiant sistemą. Kiekviena duomenų bazės operacija gauna atskirą jungtį ir transakciją.
Niekada nelaikykite užimtos jungties, pasirinktos parduotuvės ar prieigos rakto visam procesui skirtame „dabartinio naudotojo“
objekte.

## Atskirkite transporto gyvavimo trukmę nuo įgaliojimų

MCP 2026-07-28 užklausos yra savarankiškos. Pakartotinis HTTP jungties ar stdio
kanalo naudojimas neautentifikuoja naujos operacijos. Vietinio proceso subjektą
nustato patikimas operatorius, o kiekvieno įrankio iškvietimo metu pateikiami parduotuvės ir
užklausos parametrai.

Nuotolinėje kelių naudotojų aplinkoje subjektą nustatykite pagal prieigos raktą, patikrintą
**kiekvienoje HTTP užklausoje**, ir naudokite tą užklausai priskirtą subjektą tame pačiame paslaugos
sluoksnyje. Nepadarykite jo `ALLOWED_STORES` valdomo kliento ir nenaudokite persiųstos antraštės
kaip tapatybės šaltinio, jei nėra apsaugoto, autentifikuoto šliuzo sutarties.

Šioms ribotos apimties užklausoms nereikia programos identifikatoriaus, bendro keliems iškvietimams. Jei
pridėsite puslapiavimą arba ataskaitos užduotį, aiškiai apibrėžkite identifikatorių: jis turi būti nepermatomas, trumpalaikis,
atšaukiamas ir susietas su autentifikuotu skambinančiuoju, nuomininku, operacija bei
normalizuotais argumentais. Kiekvieną kartą iš naujo patikrinkite teises. Identifikatorius nėra prieigos
duomenys ir nesuteikia teisės keisti parduotuvę.

## Suprojektuokite duomenų bazės sluoksnį

Kiekvienoje nuomininkui priklausančioje lentelėje yra `store_id`. Sudėtiniai išoriniai raktai neleidžia
vienos parduotuvės eilutės elementui nurodyti kitos parduotuvės produkto ar pardavimo įrašo.
Užklausose aiškiai nurodomas parduotuvės filtras **ir** naudojamas RLS kaip papildoma apsaugos priemonė.

`PostgresRepository.connection` atveria `transaction(readonly=True)` ir iškviečia
`set_config('app.store_id', $1, true)`. Galutinis `true` užtikrina, kad kontekstas būtų
lokalus transakcijai. Patvirtinus, atšaukus arba nutraukus operaciją, jungtis turi būti atlaisvinta, kad kitam skambinančiajam neliktų priskirta ankstesnio skambinančiojo parduotuvė.
—

Vykdymo aplinkos vaidmuo nėra lentelės savininko, supernaudotojo ar `BYPASSRLS` vaidmuo. Jis turi tik
SELECT teises. Jungčių telkinys apriboja vienu metu naudojamų jungčių skaičių iki penkių ir
nustato dešimties sekundžių komandų/vykdymo skirtąjį laiką. Tai pavyzdinės ribos,
o ne universalios rekomendacijos, kaip parinkti dydį.

## Parinkite naudingas klaidas ir telemetriją

Tikėtinos įvesties, autorizavimo ir priklausomybių klaidos pateikiamos kaip įrankio klaidos,
o ne kaip tuščios sėkmingos ataskaitos. Duomenų bazės/teikėjo informacija operatoriui skirtoje diagnostikoje pateikiama tik kaip išvalyti gedimų tipai. Įrankių pavadinimai ir trukmė yra
saugios veiklos žymos; neapdorotos užklausos, SQL reikšmės, prieigos raktai ir klientų įrašai
nėra saugūs
žymėti.

Ataskaitos įrankis per Python modulį į stderr įrašo išvalytą eilučių skaičių
`logging` . Jis nesiunčia MCP žurnalo pranešimų: protokolo registravimas
(`logging/setLevel`, `notifications/message`) 2026-07-28 versijoje nebenaudojamas, todėl
pavyzdyje nepriklausoma nuo nebenaudojamos SDK žurnalų pagalbinės funkcijos. Užklausa, kurioje
pateikiamas `io.modelcontextprotocol/logLevel` metaduomenų raktas, vis tiek nesukuria jokio protokolo žurnalo pranešimo. Operatoriams skirti žurnalai lieka stderr, kad stdout būtų skirtas MCP
JSON-RPC.
—

## Praktinė užduotis

Paleiskite [neprisijungus veikiantį testų rinkinį](../solution/README.md#run-without-external-services).
Pagal kodą ir testus atsekite vieną sėkmingą ataskaitos sudarymą ir vieną duomenų bazės klaidą. Tada nubraižykite savo sluoksnių ribas nuotoliniam subjektui, autentifikuotam prieigos raktu,
nekeisdami saugyklos sąsajos.
—

Palyginkite bendros schemos su RLS sprendimą ir atskiras duomenų bazes kiekvienam nuomininkui. Aptarkite
jungčių skaičių, migracijas, atsarginių kopijų atkūrimą, operatorių klaidas ir galimos žalos
mastą. Paaiškinkite, kodėl priverstinai naudojant indeksų peržiūrą arba didinant jungčių telkinį neatlikus matavimų
našumas gali suprastėti.

Pasitikrinkite atsakymą: transakcijos vietinis parduotuvės nustatymas panaikinamas pasibaigus transakcijai,
o jungtį telkinys gali panaudoti pakartotinai. Atskira duomenų bazė kiekvienam nuomininkui suteikia
kitokią izoliavimo ribą, bet reikalauja papildomo parengimo ir migravimo darbo.

## Ką išmokote

Bendrinkite infrastruktūrą, o ne numanomus naudotojų įgaliojimus.
[Ankstesnė: įvadas](../00-Introduction/README.md) |
[Kita: saugumas ir kelių nuomininkų palaikymas](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->