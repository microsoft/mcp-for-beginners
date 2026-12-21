# Ankstyvojo diegimo pamokos

[![Vaizdo įrašas, pristatantis ankstyvųjų MCP naudotojų patirtį](../../../translated_images/lt/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Jei vaizdo įraše rodoma senesnė SDK sintaksė, naudokite toliau pateiktą versijuotą šaltinį.

MCP standartizuoja prieigą prie įrankių, išteklių ir raginimų. Jis neparenka
modelio, neužtikrina atitikties pramonės reikalavimams ir pats savaime negarantuoja, kad įrankio veiksmai yra saugūs.
Šiame modulyje atskiriami **iliustraciniai mokymosi scenarijai** nuo **dokumentuotų
išorinių projektų**, o tada pagal scenarijus sukuriama paleidžiama vietinė programa.

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis, su pradedantiesiems pritaikytais paaiškinimais. **Trukmė:** 20–40 minučių
pagrindinei pamokai ir vietinei užduočiai, neskaičiuojant sąrankos ir atsisiuntimų. Pasirenkami
projektai užtrunka ilgiau.

## Prieš pradedant

Tęskite nuo [06 modulio: bendruomenė ir indėlis](../06-CommunityContributions/README.md).
Peržiūrėkite jo sąvokas ir įsitikinkite, kad suprantate, kaip susiję pagrindinis kompiuteris, klientas, serveris, įrankis, išteklius ir
raginimas.
Jei šios sąvokos nepažįstamos, grįžkite prie [Pagrindinės sąvokos](../01-CoreConcepts/README.md).
Vietinei užduočiai reikia Python ir terminalo; jos
[sąrankos instrukcijose](samples/python/README.md) nurodytos versijos. Nereikia debesijos
paskyros ar tikrų klientų duomenų.

Šioje pamokoje **fiksuoti duomenys** reiškia nekintančius bandomuosius duomenis, o **modelio parinkimas** reiškia
pasirinkimą, kuris modelio teikėjas apdoros užklausą, o **autorizacija** reiškia
patikrinimą, ar tapatybę turinčiam subjektui leidžiama atlikti veiksmą.
SDK **yra** programinės įrangos kūrimo rinkinys, **schema** apibūdina
duomenų struktūrą, o **transportas** perduoda pranešimus tarp kliento ir serverio.
**JSON-RPC** yra pranešimų formatas, kurį MCP naudoja užklausoms, atsakymams ir
pranešimams; **metaduomenys** yra papildoma prie pranešimo pridėta informacija.
Podėlis **laikinai saugo rezultatus, kad juos būtų galima panaudoti pakartotinai;** nuomininkas **yra** organizacija ar kitas izoliuotas klientas.
organizacija ar kitas izoliuotas klientas.

Laikykitės šios sekos: paleiskite vietinį klientą, perskaitykite tris scenarijus, pasitikrinkite, ar juos supratote, tada nuspręskite, ar norite panagrinėti
„Microsoft“ serverio vadovą
[„Microsoft“ serverio vadovą](microsoft-mcp-servers.md). Vadovas yra pasirenkama
atšaka prieš tęsiant [10 modulį: MCP darbo eigų kūrimas](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Mokymosi tikslai

Baigę šį modulį gebėsite:

- Išanalizuoti klientų aptarnavimo, sveikatos priežiūros ir finansų integravimo reikalavimus.
- Sukurti ir išbandyti MCP programą su įrankiais, ištekliais ir raginimais.
- Atskirti protokolo galimybes nuo pagrindinio kompiuterio, teikėjo ir autorizacijos politikos.
- Įvertinti išorinį diegimą remiantis šaltiniais ir vykdomais įrodymais.
- Sukurti modelio parinkimo, raginimų valdymo ir peržiūrimo generavimo eksperimentus.

## Paleiskite mokomąją programą

Pradėkite nuo [Python pavyzdžio](samples/python/README.md). Jame naudojamas oficialus
`mcp==2.3.0` SDK ir tik sintetiniai duomenys. Nereikia paskyros, API rakto, modelio atsisiuntimo,
paciento įrašo, duomenų bazės ar mokamo ištekliaus.

Serveris [serveris](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) pateikia tris tik skaityti skirtus įrankius, išteklių
ir raginimą. Klientas [klientas](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) paleidžia šį serverį per
standartinę įvestį ir išvestį (stdio), aptinka jo galimybes ir iškviečia kiekvieną
funkciją. Vadovaudamiesi pavyzdžio README, paleiskite jį vieną kartą, tada skaitydami toliau pateiktus scenarijus palikite JSON išvestį atvertą.
Jei aptikimo procesas baigiasi skirtajam laikui pasibaigus, peržiūrėkite pavyzdžio trikčių šalinimo skyrių ir vadovaukitės jame nurodytomis tikėtinomis reikšmėmis, kol aiškinsitės
klaidą.
klaidą.

Viena paleidžiama kalba leidžia palyginti srities pamokas. Jei domina kitos kalbos,
išnagrinėkite veikiančias versijuotas
[C# pavyzdžio](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
ir [Java pavyzdžio](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Tai atskiri 04 modulio artefaktai, o ne šių 07 modulio scenarijų C#/ir Java realizacijos.
ir Java realizacijos.

### Kas pasikeitė protokole

2026-07-28 pakeitimų žurnale [2026-07-28 pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
aprašyti šiems pavyzdžiams svarbūs pakeitimai. SDK tvarko protokolo pranešimus, todėl programos kodas gali sutelkti dėmesį į įrankius ir duomenis.
aprašyti šiems pavyzdžiams svarbūs pakeitimai. SDK tvarko protokolo pranešimus, todėl programos kodas gali sutelkti dėmesį į įrankius ir duomenis.

- Šiuolaikinės užklausos yra savarankiškos; joms nereikia
  `initialize`/`notifications/initialized` prisijungimo patvirtinimo ar protokolo lygmens seanso.
- `server/discover` deklaruoja palaikomas versijas ir galimybes.
- Kiekvienoje užklausoje pateikiama protokolo versija ir kliento galimybės. `_meta`.
  Rezultatuose yra `resultType` reikšmė, nurodanti jų tipą. Podėlyje saugotų rezultatų atveju
  `ttlMs` nurodo galiojimo trukmę milisekundėmis, o `cacheScope` parodo,
  ar atsakymas skirtas viešam, ar privačiam naudojimui.
- Trūkstamiems ištekliams naudojamas JSON-RPC `-32602`; nepalaikomoms versijoms – `-32022`.
- Srautiniu HTTP siunčiamoms užklausoms būtina `Mcp-Method` ir, jei taikoma, `Mcp-Name`.
  Šiame pavyzdyje naudojamas stdio ir **netikrinamos HTTP antraštės ar nuotolinė autorizacija**.
- Naujose programose nereikėtų naudoti nebenaudojamų Roots, Sampling ar Logging.
  Modelio teikėjų iškvietimus palikite programoje, o stdio diagnostikos pranešimus rašykite į stderr.

SDK tvarko pranešimų apvalkalus. Python `Client(mode="2026-07-28")` pats savaime nėra
aptikimo įrodymas: šis režimas iš anksto įkelia vietinį aptikimo rezultatą. Pavyzdyje aptikimo užklausa aiškiai siunčiama antriniam procesui, o tada pritaikomas patikrintas atsakymas.
Pavyzdyje aptikimo užklausa aiškiai siunčiama antriniam procesui, o tada pritaikomas patikrintas atsakymas.
SDK taip pat gali palaikyti senesnius klientus; tai nėra pavyzdys, kuriame atmetami seni klientai.

## Trys iliustraciniai scenarijai

Tai yra **išgalvoti mokomieji scenarijai,**, o ne pasakojimai apie konkrečius ar anoniminius
klientus. Jais nepagrindžiamas išmatuotas išlaidų sumažėjimas, klinikinis pagerėjimas,
didesnis diegimo greitis ar atitikties sertifikavimas.

### 1 scenarijus: įmonės klientų aptarnavimas

**Problema:** Skirtingos klientų aptarnavimo komandos nori teikti nuoseklius atsakymus ir kartu išbandyti skirtingus modelių teikėjus.
Bendrai naudojamos žinios neturėtų priklausyti nuo modelio mokymo duomenų ar suteikti modeliui teisės keisti klientų paskyras.
Bendrai naudojamos žinios neturėtų priklausyti nuo modelio mokymo duomenų ar suteikti modeliui teisės keisti klientų paskyras.

**Programos projektavimas:** Patvirtintus klientų aptarnavimo straipsnius pateikite per tik skaityti skirtą įrankį,
padarykite jų redakcijas matomas ir pateikite pakartotinai naudojamą peržiūros raginimą. Pagrindinis kompiuteris
parenka modelį ir pateikia siūlomą atsakymą peržiūrėtojui. Jei vėliau būtų pridėtas atskiras
bilietų kūrimo įrankis, jam reikėtų atskiros autorizacijos ir patvirtinimo
politikos; raginimas prašyti patvirtinimo nėra įgyvendinimo priemonė.

**Išbandykite:** Kliento išvestyje raskite `support`Klientas iškviečia
`lookup_support_article` su `topic="billing"`.
Rezultate pateikiamas straipsnis `KB-DEMO-001`, jo redakcija, fiksuotos gairės ir
`requires_human_review=true`. `account_access` Temoje įspėjama neprašyti
slaptažodžių ar prieigos žetonų. Nežinomos temos sukelia aiškias įrankio klaidas.

Raginime `review_support_response` pateikiamas pasirinktas straipsnis ir jo redakcija.
Raginimo gavimas nepaleidžia modelio ir neišsiunčia atsakymo klientui. Ištekliuje aprašytas fiksuotas duomenų rinkinys ir duomenų ribos.
`training://scenarios` Ištekliuje aprašytas fiksuotas duomenų rinkinys ir duomenų ribos.

**Pamoka:** MCP standartizuoja prieigos prie patvirtinto konteksto sąsają. Modelio parinkimas,
prisijungimo duomenų saugojimas, podėlio izoliavimas, peržiūros užtikrinimas ir bilietų sistemos
leidimai lieka programos atsakomybe. Įrankių anotacijos yra užuominos,
o ne prieigos kontrolės priemonės.

**Projektavimo užduotis:** Pasiūlykite podėlio raktą, kuriame būtų nuomininkas, straipsnio redakcija,
autorizacijos kontekstas ir modelio konfigūracija. Paaiškinkite, kaip prieigos atšaukimas
panaikina podėlyje esančius atsakymus. Nesaugokite klientų teksto podėlyje vien todėl, kad dvi
užklausos atrodo panašios.

**Prieš teigdami, kad pagerėjo, išmatuokite:** Kiekvienam teikėjui naudokite tuos pačius sintetinius klausimus ir
peržiūros kriterijus. Atskirai registruokite atsakymų teisingumą, šaltinių nurodymą,
delsą, žetonus ir faktines kainos įvestis. Pavyzdyje modelis neiškviečiamas,
todėl jame nėra įrodymų apie modelio kainą ar atsakymų kokybę.

### 2 scenarijus: sveikatos priežiūros informacija ir žmogaus atliekama peržiūra

**Problema:** Klinikinė komanda nori repetuoti DI sugeneruotų santraukų peržiūrą
neatskleisdama pacientų duomenų ir nepainiodama informacijos gavimo su diagnoze.

**Programos projektavimas:** Pradėkite nuo fiksuoto išgalvoto atvejo ir aiškiai nurodykite duomenų kilmę.
Tikrame diegime reikėtų patvirtinti tapatybę, taikyti įrašų lygmens autorizaciją,
prieigą apriboti iki būtiniausios apimties, nustatyti saugojimo taisykles ir tinkamai apsaugoti audito
įvykius. Sveikatos priežiūros organizacija turi savarankiškai įvertinti taikomus teisinius,
klinikinius ir sutartinius reikalavimus; SDK nustatymas negali patvirtinti atitikties HIPAA
reikalavimams.

**Išbandykite:** Raskite `healthcare` kliento išvestyje. Klientas iškviečia
`get_training_case` su `case_id="DEMO-001"` ir pateikia
išgalvotą darbo eigą ir tris peržiūros veiksmus: patvirtinti fiksuotus duomenis, palyginti su
patvirtintu šaltiniu ir dėl interpretavimo kreiptis į kvalifikuotą klinikos specialistą.
Ji nepriima simptomų, ligos istorijos, paciento identifikatoriaus ar savavališkos užklausos.
Kiti atvejų ID ir trūkstami privalomi argumentai atmetami.

**Pamoka:** Apibrėžkite duomenų ribas prieš pridėdami elektroninių sveikatos įrašų
(EHR) jungtį. Šiame pavyzdyje gaunama mokomoji informacija; jis nenustato
diagnozės, nerekomenduoja gydymo, nesijungia prie EHR ir neįrodo klinikinio
veiksmingumo.

**Projektavimo užduotis:** Nubrėžkite autorizacijos ribą tarp pagrindinio kompiuterio, MCP
serverio ir EHR saugyklos. Nuspręskite, kur tikrinti sveikatos priežiūros specialisto
prieigą **kiekvienos užklausos metu.**. Aprašykite naudingus audito įvykius, neįtraukdami
pacientų teksto į diagnostikos žurnalus.

**Prieš teigdami, kad pagerėjo, išmatuokite:** Naudodami gydytojų patvirtintus sintetinius
fiksuotus duomenis įvertinkite šaltinių tikslumą ir praleistą informaciją. Pavyzdys neįrodo klinikinio saugumo, veiksmingumo realiomis sąlygomis ar teisinės
atitikties: nebuvo atlikta klinikinių tyrimų, realaus diegimo ar atitikties vertinimo.
atitikties: nebuvo atlikta klinikinių tyrimų, realaus diegimo ar atitikties vertinimo.

### 3 scenarijus: finansinės rizikos aritmetika

**Problema:** Keliems skyriams reikia atkuriamo skaičiavimo su aiškiomis
įvestimis ir patikrinama formule, o ne neperžiūrėtų modelio sugeneruotų skaičių.

**Programos projektavimas:** Deterministinius skaičiavimus laikykite programos kode.
Per MCP pateikite apribotas įvestis ir struktūrizuotas išvestis. Formulę versijuokite
nepriklausomai nuo protokolo ir išsaugokite peržiūrai pakankamai informacijos apie duomenų kilmę.

**Išbandykite:** Raskite `finance` kliento išvestyje. Klientas iškviečia
`estimate_demo_expected_loss` su šiais eilutės tipo argumentais:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Demonstracinėje formulėje pozicija dauginama iš įsipareigojimų neįvykdymo tikimybės,
o tada – iš vieneto atėmus susigrąžinimo normą. Tikėtinas nuostolis yra `"12.00"` USD.
Išvestyje pateikiamos įvesties eilutės, `formula_version="demo-el-v1"`,
`synthetic=true`ir apribojimas, nurodantis, kad tai nėra kalibruotas rizikos
modelis ar finansinė konsultacija.

Sumos yra dešimtainės eilutės nuo nulio iki `999999999.99`, jose gali būti ne daugiau kaip du
skaitmenys po kablelio. Tikimybės ir susigrąžinimo normos svyruoja nuo nulio iki vieneto, jose gali būti
ne daugiau kaip keturi skaitmenys po kablelio. Mokslinis žymėjimas, nebaigtinės reikšmės ir
už leistinų ribų esančios įvestys atmetamos. `Decimal` Aritmetikoje naudojamas
slankiojo kablelio paklaidos išvengiama; galutinė suma suapvalinama iki centų, taikant apvalinimą į didesnę pusę.

**Pamoka:** Atkuriama formulė neįrodo modelio kalibravimo,
teisingumo, reguliavimo institucijų patvirtinimo ar tinkamumo skolinti ar investuoti.
Tam reikia nepriklausomų įrodymų ir valdymo.

**Projektavimo užduotis:** Pridėkite antrą formulės versiją, naudodami sintetinius fiksuotus duomenis.
Reikalaukite aiškiai pasirinkti versiją ir turėti regresinius atvejus apvalinimo riboms patikrinti.
Paaiškinkite, kaip auditorius atskirtų formulės pakeitimą nuo įvesčių pakeitimo.

**Prieš teigdami, kad pagerėjo, išmatuokite:** Patikrinkite žinomas išvestis, ribinius atvejus
ir atmetimo veikseną. Testais tikrinama aritmetika ir transporto elgsena,
o ne rizikos prognozių tikslumas, sukčiavimo aptikimas ar atitiktis teisės aktams.

## Mokykitės iš dokumentuotų išorinių projektų

Perskaitykite [„Microsoft“ MCP serverių vadovą](microsoft-mcp-servers.md) ir peržiūrėkite šaltinius,
sąrankos apribojimus ir kiekvieno serverio suderinamumo būseną. Vieša saugykla
ar pasiekiamas tinklalapis neįrodo `2026-07-28` suderinamumo protokolo lygmeniu.

### Naršyklės automatizavimas naudojant Playwright MCP

„Playwright MCP“ šaltinyje [„Playwright MCP“ šaltinis](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
aprašomi naršyklės įrankiai, naudojantys struktūrizuotas prieinamumo momentines kopijas.
Prieinamumo momentinė kopija pateikia puslapio prieinamus elementus ir
jų tarpusavio ryšius kaip struktūrizuotus duomenis.
Naudokite leidėjo realizaciją, o ne atkurkite ją naudodami
išgalvotą `createServer` API.

Mokomajam eksperimentui naudokite izoliuotą naršyklės profilį ir laikiną
vietinį puslapį. Pirmiausia pateikite navigacijos ir patikros užduotis, tada palyginkite sugeneruotą
testą su aiškiais teiginiais. Puslapio turinį laikykite nepatikima įvestimi.
Naršyklės prieiga gali atskleisti prisijungimo duomenis ir atlikti įrašymo veiksmus; pats MCP neizoliuoja naršyklės
ir negarantuoja, kad kiekvieną sąveiką galima audituoti.

Prieš pasikliaudami Playwright MCP, patikrinkite palaikomas protokolo versijas ir
naudojamos versijos naršyklės veikimą; našumo poveikį
matuokite atskirai.

### Azure MCP ir priegloba – skirtingi dalykai

„Azure MCP“ faile [„Azure MCP“ README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
aprašomi Azure paslaugų įrankiai ir atskiros nuotolinės prieglobos parinktys.
Azure MCP Server nėra tas pats, kas valdomoji bet kokių MCP
programų priegloba. Jei nuspręsite diegti, naudokite dokumentuotus diegimo šablonus;
šioje pamokoje nėra paleidžiamo `mcp.microsoft.com/v1` pasirinktinio ištekliaus.

Eksperimentui prieš jungdami paskyrą nustatykite vieną tik skaityti skirtą operaciją ir jai reikalingą mažiausių privilegijų
vaidmenį. Neįjunkite įrašymo operacijų vien tam, kad patyrinėtumėte katalogą.
vaidmenį. Neįjunkite įrašymo operacijų vien tam, kad patyrinėtumėte katalogą.

Savo aplinkoje patikrinkite prieigą prie Azure paslaugų, diegimą, tapatybės konfigūraciją, debesijos
leidimų ribas ir protokolo versijas.

### NLWeb ir Foundry

„NLWeb“ faile [„NLWeb“ README](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
aprašomos pokalbinės svetainių sąsajos, naudojančios struktūrizuotą žiniatinklio turinį ir
su MCP susietą `ask` galimybę. Jame pateikiamos koncepcijos įgyvendinimo realizacijos,
o ne visuotinė garantija, taikoma kiekvienam diegimui.

Senoje eksperimentinėje „Foundry“ saugykloje [senoje eksperimentinėje „Foundry“ saugykloje](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
dabar pateikiama nuoroda į nuotolinio „Foundry MCP Server“ peržiūros versiją. Nesivadovaukite senomis eksperimentinio paleidimo instrukcijomis taip, tarsi jos aprašytų dabartinę paslaugą.
dabar pateikiama nuoroda į nuotolinio „Foundry MCP Server“ peržiūros versiją. Nesivadovaukite senomis eksperimentinio paleidimo instrukcijomis taip, tarsi jos aprašytų dabartinę paslaugą.

Patikrinkite konkretaus diegimo protokolo palaikymą ir parengtį naudoti gamyboje;
nemanykite, kad kuris nors projektas įrodė išmatuojamus klientų rezultatų pokyčius.

## Praktiniai projektai

Tai išplėtimo užduotys, o ne papildomi užbaigti ar išbandyti pavyzdžiai.
Pradėkite vietinėje aplinkoje, naudodami sintetinius fiksuotus duomenis ir imituojamus teikėjus.

### 1 projektas: sukurkite kelių teikėjų parinkimą

**Tikslas:** Išlaikyti vieną MCP sąsają, lyginant tris modelių adapterius.

Įgyvendinkite pagrindinės programos pusės maršrutizavimo politiką, kurioje aiškiai nurodyti teikėjo ir modelio ID.
Pradėkite nuo trijų deterministinių vietinių imitatorių, tada išbandykite nepasiekiamus teikėjus,
skirtojo laiko pabaigos atvejus ir skirtingus atsakymų formatus. Teikėjų kredencialus laikykite atskirai nuo
užklausų ir šaltinio kodo saugyklos. Nuomininkams pritaikytą talpyklą įdiekite tik nustačius jos
negaliojančių įrašų šalinimo taisykles. Registruokite maršrutizavimo sprendimus, delsą ir klaidas, bet
neregistruokite jautrių užklausų turinio duomenų.

**Priėmimo įrodymai:** Paleiskite tą patį bandomųjų duomenų rinkinį per kiekvieną adapterį ir parodykite,
kuris teikėjas apdorojo kiekvieną užklausą, išbandykite skirtojo laiko pabaigos perdavimą ir įrodykite,
kad talpyklos įrašas negali būti panaudotas kitam nuomininkui ar už autorizacijos ribų. Valdymo skydas
naudingas tik tada, jei jame pateikiami šie matavimai, o ne išgalvotas sutaupymas.

### 2 projektas. Patvirtintų užklausų šablonų versijų valdymas

**Tikslas:** Versijuokite, peržiūrėkite ir gaukite užklausų šablonus naudodami nuoseklią API.

Išplėskite pagalbos scenarijų įdiegdami versijuojamą užklausų šablonų saugyklą. Atskirkite juodraščius ir
patvirtintas versijas, užtikrinkite, kad patvirtinimas būtų vykdomas programos kode, o skaitymo
ir keitimo teises autorizuokite atskirai. Į vertinimo įrašus įtraukite užklausos šablono versiją.
Šiuolaikiniame MCP neleiskite įrankių katalogo turinio susieti su ankstesnėmis
ryšio užklausomis; prieigą prie apsaugotų duomenų užtikrinkite vykdymo metu.

**Priėmimo įrodymai:** Parodykite, kad neautorizuotas pakeitimas atmetamas, o nepatvirtintos
versijos negalima pateikti kaip patvirtintos ir kad vertinimą galima atkurti
naudojant nurodytą versiją. Naudokite tik vietinę bandomąją saugyklą.

### 3 projektas. Turinio generavimas su peržiūra

**Tikslas:** Sukurkite turinio generavimo darbo eigą su peržiūra, atsiliepimais ir kilmės duomenimis.

Naudokite pagalbos įrankį ir užklausos šabloną kontekstui paruošti vietiniam modelio imitatoriui.
Gautą turinį laikykite atskirai nuo patikimų instrukcijų. Kartu su kiekvienu juodraščiu
išsaugokite šaltinio redakciją, modelio konfigūraciją ir recenzento sprendimą.
Skelbimą vykdykite kaip atskirą, aiškiai autorizuotą operaciją; šiam pratimui nepridėkite tikrų
el. laiškų siuntimo, bilietų kūrimo ar įrašų socialinėje žiniasklaidoje operacijų.

**Priėmimo įrodymai:** Pademonstruokite juodraščio generavimą, atmetimo ir patvirtinimo
peržiūros eigas bei įvestį su klaidinančiomis įterptomis instrukcijomis.
Vertinkite faktinį atitikimą fiksuotiems straipsniams, o ne vien teksto sklandumą.

## Ateities kryptys ir tyrimai

Laikykite tai klausimais, kuriuos reikia išnagrinėti, o ne įgyvendintomis protokolo garantijomis:

- Kaip organizacijose turėtų sąveikauti autorizacija ir talpyklos duomenų aktualumas?
- Kurioms multimodalinėms darbo eigoms naudingesni MCP ištekliai, o ne įrankio įvestis?
- Kaip pagrindinė programa gali palyginti schemos, teisių ir versijos pakeitimus prieš įjungdama
  atnaujintą serverį?
- Kokių įrodymų registras turėtų reikalauti, be leidėjo pateikto aprašymo?
- Kaip diegiant tinklo pakraštyje derinti išteklių ribojimus ir atsakymo delsą?

Palyginkite pasiūlymus su
[dabartine specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/)
ir [plėtiniais](https://modelcontextprotocol.io/extensions/overview).
Neapibūdinkite siūlomo atitikties plėtinio ar sertifikavimo proceso kaip
jau egzistuojančios funkcijos.

## Pasitikrinkite, kaip supratote

1. Kuris kliento išvesties laukas parodo, kad sveikatos priežiūros atvejis yra
   sintetinis? Kodėl šis rezultatas neįrodo klinikinio veiksmingumo?
2. Patikrinkite, ar `finance.expected_loss_usd` yra `"12.00"`. Apskaičiuokite
   1,000 × 0.02 × (1 − 0.40) ir palyginkite su rezultatu.
3. Jei užklausos šablone prašoma žmogaus patvirtinimo, ką dar programa turi atlikti
   prieš paskelbdama atsakymą?

**Patikrinkite:** sveikatos priežiūros objekto `synthetic` laukas yra `true`; išgalvotas
bandomasis duomenų rinkinys nėra klinikinis tyrimas. Skaičiavimo rezultatas – 12 USD. Programa
turi pati užtikrinti peržiūrą ir autorizaciją: vien užklausos šablono tekstas
neapsaugo nuo duomenų įrašymo.

## Papildomos užduotys

1. Pakeiskite vieno scenarijaus programos politiką, bet palikite tą pačią MCP sąsają.
   Nustatykite, kuriuos testus reikėtų pakeisti, o kurie turėtų likti tokie patys.
2. Parašykite vieno praktinio projekto techninę specifikaciją, įskaitant duomenų
   ribas, veikimą sutrikus ir vykdomus priėmimo kriterijus.
3. Pasirinkite išorinio serverio pavyzdį iš papildomo vadovo. Užrašykite tikslią jo laidą,
   pagrindinės programos versiją, transportą, aptikimo atsakymą ir vieno tik skaitymo įrankio rezultatą.
   Pažymėkite, kurio veiksmo negalite atlikti, ir paaiškinkite, kodėl.
4. Pasiūlykite eksperimentą kitoje pramonės šakoje. Atskirai nurodykite iliustracinius tikslus ir
   išmatuotus rezultatus bei paaiškinkite, kokie duomenys paneigtų jūsų hipotezę.

## Papildomi ištekliai

- [Oficialus Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [2026-07-28 gyvavimo ciklas](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [2026-07-28 autorizacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsoft MCP projektų katalogas](https://github.com/microsoft/mcp)

## Santrauka ir tolesni žingsniai

Pavyzdyje MCP naudojamas sintetinėms nuorodoms ir deterministiniams
aritmetiniams veiksmams pateikti. Programai vis tiek priklauso teisės, peržiūra ir visi modelio
iškvietimai. Išorinių serverių aprašymai šaltiniuose neįrodo suderinamumo
ar saugumo.

Jei norite, peržiūrėkite [Microsoft serverių vadovą](microsoft-mcp-servers.md), arba
tęskite nuoseklų mokymosi kelią ir pereikite prie [10 modulio. MCP darbo eigų kūrimas](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->