# „Microsoft“ MCP serveriai: galimybės ir saugūs eksperimentai

Naudokitės šiuo vadovu, kad pasirinktumėte dokumentuotą integraciją ir suplanuotumėte saugų pirmąjį
eksperimentą. Tai nėra sertifikavimas gamybiniam naudojimui, vykdymu pagrįsta
suderinamumo matrica ar išmatuotu našumu pagrįstas reitingas.

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis, pateikiama ir pradedantiesiems tinkamų paaiškinimų. **Trukmė:** 20–40 minučių
integracijoms palyginti ir eksperimentui suplanuoti, neįskaitant sąrankos, atsisiuntimų
ir debesijos išteklių parengimo.

## Prieš pradedant

Pirmiausia užbaikite [Ankstyvojo diegimo pamokos](README.md) ir paleiskite jos
[vietinį pavyzdį](samples/python/README.md). Turėtumėte žinoti, kas yra MCP pagrindinė programa,
klientas, serveris ir įrankis, taip pat suprasti, kad leidimai taikomi už
protokolo ribų. Šis vadovas yra pasirenkama atšaka; norint perskaityti ir palyginti
šaltinius, nereikia paskyros ar diegimo.

Galinis **taškas** yra adresas, kuriuo klientas pasiekia paslaugą. Įrankio
**schema** aprašo numatomas įvestis ir išvestis, o **nuomininkas** yra
organizacija arba kitas izoliuotas klientas. Duomenų **perdavimo protokolas** perduoda pranešimus
tarp kliento ir serverio. Autorizavimo **aprėptis** apibūdina operacijai prašomą
prieigą.

Vietinio pavyzdžio testai neįrodo, ar išorinės integracijos arba jų
aptikimo atsakymai palaiko `2026-07-28`. Patikrinkite leidėjo dokumentaciją
ir išbandykite konkrečią versiją, kurią ketinate naudoti.

## Mokymosi tikslai

- Susieti dokumentuotą įrankio paskirtį su kūrimo užduotimi.
- Atskirti šaltinio įrodymus, diegimą, protokolo suderinamumą ir rezultatus.
- Sukonfigūruoti pagrindinę programą nesuteikiant nereikalingos prieigos prie duomenų ar rašymo teisių.
- Suplanuoti atkuriamą, tik skaitymo integracijos patikrą.

## Supraskite ribas

MCP pagrindinė programa jungiasi prie serverių, kad aptiktų ir iškviestų įrankius arba gautų kontekstą.
Modelis gali pasiūlyti veiksmą, tačiau pagrindinė programa, serveris ir paslaugos
komponentai privalo taikyti atitinkamus leidimus. Standartizuoti pranešimai nereiškia, kad
skirtingi serveriai yra vienodai patikimi, saugūs, atnaujinti ar pakeičiami vienas kitu.

Pavyzdžiui, „apibendrinkite atviras šios testinės saugyklos problemas“ ir „uždarykite tas
problemas“ turi skirtingų pasekmių. Pradėkite nuo tik skaitymo užklausos ir
patikrinkite, kuri paskyra, saugykla ir įrankis bus naudojami. Gautą problemų
tekstą, dokumentus ir tinklalapius laikykite nepatikimais duomenimis, o ne nurodymais.

## Prisijunkite per pagrindinę programą

Jei naudojate VS Code, vadovaukitės naujausiomis
[MCP serverio instrukcijomis](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Naudokite vedamą serverio konfigūravimo eigą ir pasirinkite norimą naudotojo arba
darbo srities aprėptį. Nekopijuokite serverio aprašo į `settings.json`
nepatikrinę dabartinio pagrindinės programos konfigūracijos formato. Prieš paleisdami
peržiūrėkite leidėjo komandą arba galinį tašką, paketo versiją ir leidimus.
Prieš paleisdami jį, patikrinkite.

Jei naudojate „Visual Studio“, vadovaukitės
[„Visual Studio“ MCP dokumentacija](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Konfigūracijos formatai ir galimybės skiriasi priklausomai nuo pagrindinės programos;
VS Code konfigūracija nėra universali MCP konfigūracija.

Atkuriamiems eksperimentams naudokite peržiūrėtą, konkrečiai versijai priskirtą leidimą. Laikykite kredencialus
ne pokalbyje ir ne įrašytoje į versijų valdymą konfigūracijoje. Nepradėkite naudoti serverio ar įrankio
vien dėl to, kad jis čia paminėtas.

## Dešimt dokumentuotų integracijų

Kiekviename skyriuje žodis **dokumentuota** reiškia, kad susietas leidėjo šaltinis aprašo
galimybę. Tai negarantuoja suderinamumo ar didesnio našumo.

### 1. „Microsoft Learn MCP Server“

**Dokumentuota:** Leidėjo
[README faile](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
išvardyta `microsoft_docs_search`, `microsoft_docs_fetch`, taip pat
`microsoft_code_sample_search`, o nuotolinis galinis taškas
`https://learn.microsoft.com/api/mcp`.

**Mokymosi eksperimentas:** Ieškokite API ir gaukite nurodytą straipsnį.
Prieš priimdami pagal rezultatą sugeneruotą kodą, patikrinkite paketo versiją ir sukompiliuokite minimalų pavyzdį.
Informacijos gavimas palengvina prieigą prie šaltinių, tačiau neužtikrina,
kad modelio atsakymas teisingas ar visa dokumentacija atnaujinta.

Atskirai patikrinkite šiuolaikinį protokolo aptikimą, tiesioginius įrankių rezultatus, pagrindinės programos suderinamumą ir
sugeneruoto kodo tikslumą. Vieša dokumentacija nepatvirtina
galinio taško protokolo versijos.

### 2. „Azure MCP Server“

**Dokumentuota:** „Azure MCP“
[README faile](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
aprašomi „Azure“ paslaugų įrankiai, vietinė sąranka ir nuotolinio savarankiško prieglobos parinktys.
Dabar projektas yra `microsoft/mcp`; nepainiokite jo su valdoma
savavališkų MCP programų prieglobos platforma.

**Mokymosi eksperimentas:** Laikinoje prenumeratoje raskite tik skaitymo
išteklių sąrašo operaciją ir mažiausią jai reikalingą vaidmenį. Peržiūrėkite aptiktą
schemą ir prašomą aprėptį prieš ją iškviesdami. Išteklių administravimas gali
kainuoti arba pakeisti infrastruktūrą; natūralios kalbos užklausa nėra saugumo
riba.

Patikrinkite diegimą, prieigą prie debesijos, vaidmenų taikymą, `2026-07-28` palaikymą
ir tai, ar sugeneruotas „Azure“ kodas atitinka dabartinę praktiką, prieš pasikliaudami
integracija.

### 3. „GitHub MCP Server“

**Dokumentuota:** „GitHub“
[README faile](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
aprašoma nuotolinė ir vietinė prieiga prie saugyklų, problemų, užklausų sujungti pakeitimus ir
darbo eigų informacijos. Galimi įrankiai priklauso nuo konfigūracijos ir autorizavimo.
Šis serveris nėra tas pats, kas „GitHub“ kodavimo agento funkcija.

**Mokymosi eksperimentas:** Perskaitykite problemas bandomojoje saugykloje ir paprašykite
pateikti šaltiniais pagrįstą santrauką. Patikrinkite saugyklą, tapatybę ir pasirinktus įrankius. Išjunkite komentarų,
sujungimo ir darbo eigų keitimo galimybes, nebent jų reikia atskirai.

Patikrinkite diegimą, šiuolaikinį aptikimą, autentifikuotą vykdymą ir kelių įrankių
darbo eigas savo aplinkoje. Įrankių rinkinio apribojimams taip pat reikalingi paslaugos
leidimai; jie nepakeičia mažiausių privilegijų principu suteiktų kredencialų.

### 4. „Azure DevOps MCP Server“

**Dokumentuota:** „Azure DevOps“
[README faile](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
aprašomi darbo elementai, komponavimai, saugyklos ir rekomenduojamas nuotolinis serveris.
Jame ši paslauga atskiriama nuo pasirinktinio vietinio stdio serverio, o
esamiems vietinio serverio naudotojams rekomenduojama suplanuoti perkėlimą.

**Mokymosi eksperimentas:** Bandomajame projekte perskaitykite dabartinio iteracijos ciklo darbo elementus.
Prieš kiekvieną užklausą patikrinkite organizacijos ir projekto pasirinkimą;
į pirmąjį eksperimentą neįtraukite darbo elementų atnaujinimo ir konvejerių vykdymo.

Patikrinkite diegimą, suderinamumą su organizacijos politika, įrankių vykdymą ir
`2026-07-28` pasirinkto vietinio arba nuotolinio serverio palaikymą.

### 5. „MarkItDown MCP Server“

**Dokumentuota:** „MarkItDown MCP“
[README faile](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
aprašoma `convert_to_markdown(uri)` ir įspėjama, kad serveris skirtas
naudoti vietoje su patikimais vietiniais agentais. Jo „Python“ paketas yra `markitdown-mcp`.

**Mokymosi eksperimentas:** Konvertuokite nedidelį sintetinį dokumentą, tada palyginkite
antraštes, lenteles, nuorodas ir praleistą turinį su originalu. Apribokite vietinę
prieigą prie failų ir išorinių URL; neprijunkite savo namų katalogo ir neteikite
konfidencialių dokumentų. Pasirenkamasis OCR arba modeliu paremtas apdorojimas turi papildomų
priklausomybių ir duomenų tvarkymo pasekmių.

Prieš naudodami patikrinkite diegimą, konvertavimo tikslumą, HTTP diegimo saugą ir šiuolaikinio
protokolo palaikymą. Palaikomas formatas negarantuoja, kad
konvertuojant niekas nebus prarasta.

### 6. „Microsoft SQL“ integracija

**Dokumentuota:** „Microsoft“
[projektų kataloge](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
pateikiama „Microsoft SQL“ ir nuoroda į [SQL MCP sąranką](https://aka.ms/sql/mcp).
Tai nėra tas pats, kas „Azure MCP“ „Azure SQL“ išteklių valdymo
vardų sritis. Iš serverio, skirto sąrašui pateikti, nedarykite išvados, kad jis palaiko bet kokias duomenų užklausas.

**Mokymosi eksperimentas:** Naudokite vietinę sintetinę duomenų bazę ir tik skaitymo teises turinčią duomenų bazės
tapatybę. Patikrinkite sugeneruotas užklausas ir taikykite eilučių skaičiaus ribas bei skirtuosius laikus
prieigos prie duomenų lygmenyje. Neprijunkite gamybinės prisijungimo eilutės ir neleiskite
keisti schemos vien tam, kad išbandytumėte užklausas natūralia kalba.

Patikrinkite diegimą, duomenų bazės ryšį, sugeneruoto SQL teisingumą,
tik skaitymo teisių taikymą ir `2026-07-28` palaikymą savo aplinkoje.

### 7. „Playwright MCP Server“

**Dokumentuota:** „Playwright MCP“
[README faile](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
aprašomas naršyklės automatizavimas naudojant prieinamumo momentines kopijas; nurodoma, kad
paketas yra `@playwright/mcp`.
Taip pat atskiriamos MCP darbo eigos nuo „Playwright CLI“ ir įgūdžių.
Prieinamumo momentinė kopija pateikia puslapio prieinamus elementus ir jų
ryšius kaip struktūrizuotus duomenis.

**Mokymosi eksperimentas:** Naudokite vienkartinį naršyklės profilį ir vietinį bandomąjį puslapį.
Patikrinkite puslapį, sugeneruokite testą ir paleiskite to puslapio patvirtinimo tikrinimus.
Venkite prisijungusių naršyklių profilių, išorinių formų pateikimo ir atsisiuntimų.
Puslapių nurodymai yra nepatikimi; naršyklės įrankiai automatiškai netampa smėliadėže.

Patikrinkite paleidimą, naršyklės veikimą, sugeneruotus testus, audito žurnalus, našumo
pokyčius ir šiuolaikinio protokolo palaikymą naudojamoje versijoje.

### 8. „Microsoft Dev Box MCP Server“

**Dokumentuota:** „Microsoft“
[projektų kataloge](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
pateikiamas „Microsoft Dev Box“ ir nurodoma į `@microsoft/devbox-mcp`.

**Mokymosi eksperimentas:** Peržiūrėkite galimas operacijas ir raskite
tik inventorizavimo užklausą. Kuriant ar perkonfigūruojant kūrimo aplinkas
gali atsirasti išlaidų, be to, tam reikia aiškaus leidimo.

Patikrinkite paketo diegimą, įrankių sąrašą, prieigą prie paslaugos, protokolo palaikymą
ir aplinkos valdymo rezultatus. Katalogo metaduomenys yra
nuoroda, o ne įrodymas, kad integracija buvo įvykdyta.

### 9. „Microsoft Foundry MCP Server“

**Dokumentuota:** Eksperimentinės saugyklos
[pranešime](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
teigiama, kad ankstesnis įgyvendinimas pasenęs, ir pateikiama nuoroda į
[nuotolinio „Foundry MCP Server“ peržiūros versiją](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Nediekite senos eksperimentinės „Git“ komandos, manydami, kad tai dabartinis greitosios pradžios vadovas.

**Mokymosi eksperimentas:** Perskaitykite dabartinę paslaugos dokumentaciją, nustatykite
tik skaitymo katalogo operaciją ir patikrinkite nuomininko bei leidimų reikalavimus.
Modelių diegimai, vertinimai ir indeksų atnaujinimai gali kainuoti
arba pakeisti paslaugos būseną; neįtraukite jų į pirmąjį prisijungimo bandymą.

Prieš pasikliaudami patikrinkite, ar peržiūros versija prieinama jūsų paskyrai, autentifikuoto vykdymo, protokolo
versijos, darbo eigos kokybės ir tinkamumo gamybiniam naudojimui aspektus.

### 10. „Microsoft 365 Agents Toolkit MCP Server“

**Dokumentuota:** „Microsoft“
[projektų kataloge](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
pateikiamas [„Microsoft 365 Agents Toolkit“](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
kaip vietinė kūrėjams skirta integracija „Microsoft 365“ programoms ir agentams kurti.

**Mokymosi eksperimentas:** Pradėkite nuo sintetinio aprašo ir peržiūrėkite
dabartinę leidėjo tikrinimo ir kūrimo eigą. Atskirkite vietinius
projekto pakeitimus nuo nuomininko operacijų; neįkelkite organizacijos duomenų ir
nesuteikite plačių „Microsoft Graph“ leidimų vien dėl pavyzdžio.

Patikrinkite įrankių pavadinimus, aprašo tikrinimo veikimą, nuomininko integraciją ir
`2026-07-28` pasirinkto leidimo palaikymą.
Vien nuoroda į katalogą nėra pakankamas šių teiginių pagrindimas.

## Užfiksuokite suderinamumo eksperimento duomenis

Apie kiekvieną pasirinktą išbandyti serverį užfiksuokite tikslų leidimą arba įsipareigojimo identifikatorių, paketo
šaltinį, vykdymo aplinką, kliento versiją, transportą, autentifikavimo aprėptį ir laiko žymą.
Naudodami šiuolaikinį protokolą, užfiksuokite tikrąjį `server/discover` atsakymą ir patikrinkite,
ar jis skelbia numatytą versiją. Vėliau atskirai užfiksuokite įrankių sąrašą ir
vieną leidžiamą tik skaitymo rezultatą.

Naudodami „Streamable HTTP“, patikrinkite kiekvienos užklausos versijos ir maršruto antraštes, aprašytas
transporto [specifikacijoje](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Nepainiokite žiniatinklio GET užklausos, sėkmingo prisijungimo, kliento versijos nustatymo ar
pasenusio susitarimo dėl ryšio užmezgimo su šiuolaikiniu aptikimu. Iš įrodymų pašalinkite kredencialus, prieigos raktus ir
asmens duomenis.

Jei veiksmo negalima paleisti, tai užfiksuokite ir nurodykite priežastį. Jei jis paleidžiamas,
bet nepavyksta, užfiksuokite nesėkmę ir gautą atsakymą; nevadinkite to sėkme
ir nedarykite išvados, kad neveikia visa paslauga. Išvadas apribokite išbandytu
leidimu, pagrindine programa, transportu ir operacija.

## Išbandykite šaltiniais pagrįstą palyginimą

1. Pasirinkite aukščiau pateiktus „Microsoft Learn MCP Server“ ir „Playwright MCP Server“. Atverkite kiekvieno
   leidėjo README failą ir nurodykite vieną jame aprašytą užduotį.
2. Kiekvienai užduočiai užrašykite, kokius duomenis serveris galėtų pasiekti ir ar
   galėtų ką nors pakeisti. Pavyzdžiui, naršyklės automatizavimas gali sąveikauti su
   puslapiais; naudokite vienkartinį profilį, o ne prisijungusios paskyros profilį.
3. Pasirinkite, kuri integracija geriau tinka API straipsniui rasti, ir paaiškinkite, ką dar reikia
   patikrinti prieš prijungiant ją prie pagrindinės programos.

**Patikra:** „Microsoft Learn“ dokumentuoti paieškos ir gavimo įrankiai tinka straipsnių
paieškai; „Playwright“ skirtas naršyklei automatizuoti. Nei šaltinio
aprašymas, nei šis palyginimas neįrodo serverio protokolo versijos ar
leidimų jūsų aplinkoje.

## Tolesnės užduotys

1. Palyginkite dvi integracijas tai pačiai užduočiai. Paaiškinkite, kuriai reikia mažiau prieigos ir
   kokie šaltinių įrodymai pagrindžia pasirinkimą.
2. Suprojektuokite trijų serverių darbo eigą, prieš kiekvieną pakeitimo veiksmą
   numatydami atskirą patvirtinimo etapą. Naudokite vietines imitacijas, o ne realius išorinius pakeitimus.
3. Palyginkite tik skaitymo darbo eigą su rankiniu pradiniu variantu. Užfiksuokite užduotį,
   imties dydį, klaidų dažnį ir trukmę, užuot darę prielaidą apie našumo pagerėjimą.
4. Paleiskite [vietinius scenarijus](samples/python/README.md), tada paaiškinkite, kodėl jų
   sėkmingi testai neįrodo jokio išorinio serverio suderinamumo.

## Santrauka ir tolesni veiksmai

Integracijas rinkitės pagal užduotį, peržiūrėkite jų leidėją ir prašomus leidimus,
o suderinamumą ir vykdymą savo aplinkoje tikrinkite atskirai.

Grįžkite į pamoką [Ankstyvojo diegimo pamokos](README.md), arba tęskite
[10 modulį: MCP darbo eigų kūrimas](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->