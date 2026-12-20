# Semantinės paieškos integravimas

Šioje pamokoje siekiama atitikti [MCP specifikaciją 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirenkamą Inspector **2.18.0**.
Šiame etape vykdomąjį šaltinio kodą sudaro [teikėjo ir saugyklos adapteriai](../../../../11-MCPServerHandsOnLabs/solution/retail.py) ir
[duomenų įkėlimo komanda](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) .
Skirkite 45–90 minučių, neskaičiuodami parengimo ir debesijos išteklių parūpinimo. Užbaikite
[įrankių kūrimą](../06-Tools/README.md). Norint įkelti duomenis ir vykdyti paiešką, reikia
duomenų bazės iš laboratorinio darbo 04 ir pasirenkamos teikėjo konfigūracijos iš laboratorinio darbo 03;
adapterių testams nereikia nė vienos iš šių paslaugų.

## Mokymosi tikslai

- Integruoti Azure OpenAI įterptines reprezentacijas Microsoft Foundry.
- Naudoti pgvector kosinuso panašumą.
- Sukurti produktų paiešką natūralia kalba.
- Derinti viso teksto ir vektorių signalus.
- Matuoti ir optimizuoti vektorių užklausas.
- Generuoti rekomendacijas pagal produktų panašumą.

## Užtikrinti duomenų įkėlimo ir gavimo suderinamumą

Įterptinė reprezentacija yra skaitinė reprezentacija, o ne dokumento identifikatorius ar
leidimas. Lyginkite vektorius tik tada, jei jie sukurti naudojant suderinamus
modelio/diegimo parametrus ir matmenis. Šiame pavyzdyje prašoma 1536 matmenų
ir saugoma `vector(1536)`. Pasirinkite diegimą, palaikantį tokį prašymą;
nedarykite išvadų apie suderinamumą pagal paties naudotojo pasirinktą diegimo pavadinimą.

Programos teikėjo adapteris naudoja ištekliaus galinį punktą ir
`/openai/v1/embeddings`. Užklausoje nurodomas `model` tikrasis diegimo pavadinimas.
Jis gauna atskirą Entra prieigos žetoną teikėjui ir neperduoda MCP žetono. Žr.
oficialų įterptinių reprezentacijų vadovą [oficialų įterptinių reprezentacijų vadovą](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Nenaudojami atsarginiai atsitiktiniai vektoriai ar išgalvoti reitingai. HTTP klaidos pateikiamos
kaip matomos klaidos; netaisyklingi, nebaigtiniai, nuliniai arba netinkamo ilgio vektoriai atmetami.
Įterpto teikėjo testas patikrina siunčiamos užklausos ir atsakymo struktūrą,
tačiau tikram diegimui ir tapatybei patikrinti reikia tiesioginio iškvietimo su
tinkamais kredencialais.

## Generuoti produktų vektorius

Užbaikite [duomenų bazės konfigūravimą](../04-Database/README.md) ir
[teikėjo konfigūravimą](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Prieš siųsdami aprašus išoriniam teikėjui, juos peržiūrėkite. Įtraukti įrašai
yra sintetiniai; tikro katalogo/klientų duomenims gali būti taikomi papildomi
duomenų lokalizavimo ir konfidencialumo reikalavimai.

Pateikite `INGEST_DATABASE_URL` tik operatoriaus duomenų įkėlimo procesui, naudodami
atskirą ribotos prieigos prisijungimą, paveldintį teises `mcp_ingest` iš laboratorinio darbo 04. Jis gali skaityti
produktų aprašus ir įrašyti įterptines reprezentacijas pagal parduotuvės aprėpties politikas, bet negali
keisti pardavimo ar klientų duomenų. Šis prisijungimas atskiras nuo vykdymo metu naudojamo. Duomenų įkėlimas
negauna savavališko teksto iš MCP iškvietėjo ir nėra pateikiamas kaip įrankis.

Aplanke `solution`, paleiskite:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Taip pat pateikite `DATABASE_URL` ir `ALLOWED_STORES` kaip aprašyta
[sprendimo konfigūravimo instrukcijose](../solution/README.md#run-against-real-dependencies), taip pat teikėjo parametrus iš laboratorinio darbo 03. Duomenų įkėlimo programa nerodo pranešimo apie sėkmę:
įprastas užbaigimas reiškia, kad ji baigė darbą; nesėkmės atveju parodoma klaida. Po to išvalykite
duomenų įkėlimo DSN iš terminalo naudodami
duomenų įkėlimo DSN iš terminalo naudodami `Remove-Item Env:INGEST_DATABASE_URL`.

Kiekvieną duomenų įkėlimo operaciją programa apriboja viena parduotuve, iškviečia tikrąjį teikėją ne operacijos metu,
tada susieja grąžintą vektorių kaip SQL reikšmę. Ji
nepalieka atviros duomenų bazės operacijos, kol laukia išorinės įterptinės reprezentacijos užklausos.
Pakartotinai paleidus atnaujinamos esamos `(store_id, product_id)` įterptinės reprezentacijos.

Nedidelėje laboratorinėje užduotyje naudojamas vienas sukonfigūruotas diegimas ir nėra įterptinių reprezentacijų talpyklos. Migruojant
modelį, atkurkite vektorių korpusą versijuojamoje lentelėje/ir
indeksą, o užklausas perjunkite atomiškai; nejunkite senų/su naujais vektoriais. Produkcinės sistemos talpyklos rakte
turi būti nurodytas nuomininkas,/duomenų klasifikacija, modelio versija, matmenys ir
normalizuotas tekstas; talpyklos dydis turi būti ribojamas, o įrašai – turėti galiojimo laiką ir būti anuliuojami.

## Palyginti semantinę ir mišriąją paiešką

Iškvieskite `search_products` per suderinamą aplinką, pavyzdžiui, pasirenkamą
[VS Code konfigūraciją](../09-VS-Code/README.md), naudodami:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Tai yra įrankio argumentų objektas. Įrankis patikrina autorizaciją **prieš**
iškviesdamas teikėją, todėl užklausa, kurios prieiga neleidžiama, nenaudoja nei teikėjo išteklių, nei
duomenų bazės užklausų. Pateiktas `client.py` parodo `sales_summary` tik tai;
ši paieška nevykdoma. Jei neturite suderinamos aplinkos, naudokite autonominius
teikėjo ir protokolo testus; jie nepatikrina tiesioginės paieškos.

Semantiniu režimu reitinguojama pagal `1 - cosine_distance`. Mišriuoju režimu šis balas derinamas
su PostgreSQL viso teksto reitingu, naudojant aiškiai nurodytus pavyzdžio svorius 0,7 ir 0,3.
Šie balai nėra kalibruotos tinkamumo tikimybės, o svoriai nėra
įrodymais pagrįstas optimalus pasirinkimas. Deterministinis produkto ID naudojamas kaip papildomas kriterijus, kad vienodų balų
reitingas būtų stabilus.

Fiksuota mišrioji užklausa pasirinkta dėl aiškumo ir tikslaus įvertinimo nedideliame duomenų rinkinyje.
Ji neteigia, kad HNSW kandidatai atrenkami efektyviai. Jei duomenų daugiau, palyginkite
nuomininko filtruojamus kandidatų rinkinius, abipusio reitingo suliejimą ir tikslias bazines reikšmes
prieš keisdami paieškos elgseną. Abipusio reitingo suliejimas sujungia reitingus
pagal kiekvieno elemento vietą sąraše; atkūrimas parodo, kiek tinkamų
elementų randa paieška. Įvertinkite atkūrimą pritaikę RLS filtravimą.

## Rekomenduoti susijusius produktus

`recommend_products(store_id, product_id, limit)` nuskaito pradinio produkto vektorių
esamos parduotuvės kontekste, ieško panašių produktų ir pašalina pradinį produktą.
Kitos parduotuvės produkto ID neapeina RLS ar programos atliekamo parduotuvės
patikrinimo. Jei įterptinių reprezentacijų nėra, pateikiama aiški klaida.

Paieška grąžina šaltinio produktų ID, pavadinimus, aprašus ir panašumo reikšmes. Aplinka
gali naudoti šiuos faktus kaip paieška papildyto generavimo kontekstą, pateikdama citatas
ir atskirdama instrukcijas nuo/duomenų. Šiame pavyzdyje neišgalvojamas pokalbių modelio
diegimas ir paieškos rezultatai tyliai nesiunčiami antram teikėjui.

## Praktinė užduotis

Parenkite nedidelį tinkamumo rinkinį: užklausos tekstą, leidžiamą parduotuvę, laukiamus produktus
ir sąmoningai netinkamus elementus. Palyginkite semantinės ir mišriosios paieškos atkūrimą, naudodami
fiksuotą rezultatų skaičiaus ribą, delsą ir teikėjo kainą. Įtraukite tuščius rezultatus ir parduotuvę, kurioje
nėra vektorių. Niekada neteigkite, kad šie matavimai gauti pagal imituotus teikėjo atsakymus.

Pirmiausia paleiskite teikėjo adapterio testus iš `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testai turėtų baigtis be klaidų; jie naudoja įterptą teikėją.
Po tiesioginio duomenų įkėlimo patikrinkite vektorių skaičių/ir matmenis kiekvienoje parduotuvėje, tada atlikite paiešką
naudodami vykdymo aplinkos vaidmenį. Užfiksuokite tikrojo modelio/diegimo/versiją ir datas kartu su
savo matavimais.

Pasitikrinkite supratimą: jei įterptinių reprezentacijų teikėjo iškvietimas nepavyksta, paieška pateikia
klaidą, o ne išgalvotus rezultatus. Tiesioginiam tinkamumo palyginimui reikia
tikrų vektorių, sugeneruotų naudojant suderinamus modelio ir matmenų parametrus.

## Ką išmokote

Naudingai paieškai reikia suderinamų vektorių, nuomininkų izoliavimo ir išmatuoto
tinkamumo. [Ankstesnė: įrankių kūrimas](../06-Tools/README.md) |
[Kita: testavimas ir derinimas](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->