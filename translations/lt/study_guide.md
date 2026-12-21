# MCP pradedančiųjų mokymosi vadovas

Pereikite penkis etapus: nuo MCP supratimo iki integracijos kūrimo, apsaugos ir taikymo
savo integraciją. Pradėkite nuo [pagrindinio README](./README.md), naudokite toliau pateiktą pamokų
žemėlapį mokymuisi planuoti, o nežinomų terminų ieškokite
[žodynėlyje](./00-Introduction/glossary.md) .

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Specifikacija ir susieti mokymo programos pradžios taškai buvo patikrinti
2026 m. gruodžio 3 d. Nurodyta pamokos versija negarantuoja, kad ją palaiko kiekvienas
išorinis kompiuteris ar paslauga; vadovaukitės tos pamokos suderinamumo pastabomis.

## Pasirinkite savo kelią

- **Jei MCP jums naujiena:** Pradėkite nuo [Supratimo](#stage-1-understand), tada pereikite prie
  [Kūrimo](#stage-2-build), [Apsaugos](#stage-3-secure)ir
  [Taikymo](#stage-4-apply) prieš pasirinkdami temą [Tolimesnės galimybės](#stage-5-go-further) .
- **Pasirinktinis greitasis kelias:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Numatoma trukmė – 180–345 minutės (apie 3–6 valandas), neįskaitant parengimo.** Šiame kelyje
  praleidžiamos kūrimo pamokos; prieš [2 etapą](#stage-2-build) grįžkite prie jų
  prieš pasikliaudami LLM klientais, pagrindinių kompiuterių integracijomis ar nuotoliniais transportais.
- **Jei jau sukūrėte vietinį serverį:** Patikrinkite Supratimo ir Kūrimo etapuose numatytus pasiekimus,
  tada pradėkite nuo Apsaugos. Pasirinkite vieną kalbą, o ne visas realizacijas.
- **Jei mokotės neturėdami prieigos prie debesijos:** Pereikite Supratimo etapą ir Kūrimo vietinio
  serverio/bei kliento užduotis. Modelių teikėjo, tapatybės teikėjo ir
  diegimo užduotims taikomi atskiri reikalavimai; nekurkite paslaugų
  vien tam, kad galėtumėte skaityti mokymo programą.

## Prieš pradedant

Supratimo etapui nereikia MCP patirties ar debesijos paskyros. Kūrimo etapui reikia mokėti
redaguoti failą ir vykdyti terminalo komandą viena iš palaikomų kalbų.
Naudokite [Darbo pradžios vadovą](./03-GettingStarted/README.md) tos kalbos
vykdymo aplinkai, paketų tvarkyklei ir redaktoriui parengti. Kiekvieno pavyzdžio README faile pateikiamos
jo priklausomybės ir komandos.

„ [Pagrindinis kompiuteris](./00-Introduction/glossary.md#host) tvarko prieigą prie modelio ir teises;
jo [klientai](./00-Introduction/glossary.md#client) bendrauja su
[serveriais](./00-Introduction/glossary.md#server). Modelis gali pasiūlyti
[įrankio](./00-Introduction/glossary.md#tool) iškvietimą, tačiau jis nėra MCP klientas.
Prieš jungdami tikrus duomenis ar įrankius, galinčius juos keisti, pradėkite nuo vietinio skaičiuotuvo.

**Lygiai apibūdina pradinius gebėjimus:** Pradedančiojo lygis reiškia, kad anksčiau nedirbote su MCP;
vidutinis lygis – kad galite sukurti ir patikrinti vietinį įrankį; pažengusiojo lygis – kad
taip pat galite jį išbandyti ir paaiškinti jo autorizavimo ribas.

**Visi laikai yra planavimo įverčiai, o ne išmatuota užduočių trukmė.** Skirkite
20–40 minučių sąvokų ar atvejo analizės skaitymui, 45–90 minučių įprastai
praktinei pamokai ir 60–120 minučių pažangiai integracijai. Išimtys
nurodytos toliau. Į laiką neįskaičiuotas vykdymo aplinkos diegimas, atsisiuntimai, debesijos išteklių parengimas
ir trikčių šalinimas. Navigacijos rodyklės ir alternatyvūs sprendimai kitomis kalbomis
nėra papildomos laiko trukmės pamokos.

## Penkių etapų mokymosi kelias

| Etapas | Tikslas | Galite pereiti toliau, kai gebate... |
| --- | --- | --- |
| [1. Suprasti](#stage-1-understand) | Paaiškinti protokolą ir jo ribas | Atskirti pagrindinį kompiuterį, klientą, serverį, įrankį, išteklių ir raginimą. |
| [2. Kurti](#stage-2-build) | Paleisti ir patikrinti vietinį serverį bei klientą | Iškviesti įrankį, patikrinti jo argumentus ir rezultatą bei paaiškinti transportą. |
| [3. Apsaugoti](#stage-3-secure) | Apsaugoti prieigą prieš bendrinant integraciją | Atskirti autentifikavimą nuo autorizavimo ir atmesti neleistiną operaciją. |
| [4. Taikyti](#stage-4-apply) | Išbandyti ir naudoti integraciją realiame scenarijuje | Parodyti sėkmingą testą, paaiškinti nesėkmę ir pagrįsti diegimo kontrolės priemones. |
| [5. Gilintis](#stage-5-go-further) | Pasirinkti specializaciją arba prisidėti prie projekto | Užbaigti pasirinktą kryptį ir aprašyti jos prielaidas bei apribojimus. |

Kiekviena pamoka turi vieną **pagrindinį etapą** toliau. Aplankų numeriai nekinta:
mokymosi tvarka nebūtinai sutampa su katalogų tvarka. Pagalbiniai pavyzdžių ir sprendimų
README failai priklauso tam pačiam etapui kaip ir pagrindinė pamoka. Nuorodomis ir
žodynėliu galima naudotis bet kuriame etape.

## 1 etapas: Suprasti

**Pradinės žinios:** MCP patirties nereikia. **Lygis:** Pradedančiojo.
Skaitykite šia tvarka; naudokite žodynėlį kaip žinyną, o ne kaip medžiagą, kurią reikia išmokti mintinai.

| Eilė | Pamoka | Numatoma trukmė |
| --- | --- | --- |
| 1 | [00 Įvadas](./00-Introduction/README.md) | 20–40 min. |
| 2 | [01 Pagrindinės sąvokos](./01-CoreConcepts/README.md) | 20–40 min. |
| 3 | [2026-07-28 specifikacija](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min. |

**Kontrolinis taškas:** Apibūdinkite, kaip pagrindinis kompiuteris naudoja klientą serveriui iškviesti, ir pateikite po
vieną [ištekliaus](./00-Introduction/glossary.md#resource),
[raginimo](./00-Introduction/glossary.md#prompt)ir įrankio pavyzdį. Paaiškinkite, kodėl įrankio
aprašas nesuteikia teisės jį vykdyti. Tęskite kūrimo etapą.

## 2 etapas: Kurti

**Pradinės žinios:** Supratimo etapo kontrolinis taškas ir viena sukonfigūruota programavimo aplinka.
**Lygis:** Pradedančiojo. Pradėkite nuo
[aplinkos parengimo](./03-GettingStarted/README.md), tada laikykitės pagrindinės eilės.
LLM klientui reikalinga pamokoje aprašyta teikėjo konfigūracija;
nedėkite prisijungimo duomenų į šaltinio failus.

| Eilė | Pamoka | Numatoma trukmė |
| --- | --- | --- |
| 1 | [03.01 Pirmasis serveris](./03-GettingStarted/01-first-server/README.md) | 45–90 min. |
| 2 | [03.02 Klientas](./03-GettingStarted/02-client/README.md) | 45–90 min. |
| 3 | [03.03 Klientas su LLM](./03-GettingStarted/03-llm-client/README.md) | 45–90 min. |
| 4 | [03.04 VS Code integracija](./03-GettingStarted/04-vscode/README.md) | 45–90 min. |
| 5 | [03.05 stdio transportas](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min. |
| 6 | [03.06 Srautinis HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min. |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min. |
| Pasirinktinai | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 min. |
| Pasirinktinai | [03.12 MCP pagrindinių kompiuterių konfigūravimas](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min. |
| Pasirinktinai – reikia debesijos | [03.16 Kas yra Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, mokami ištekliai) | 30–45 min. |

03.02 pamokoje [išsamūs klientų pavyzdžiai](./03-GettingStarted/02-client/complete_examples.md)
yra pasirenkama pagalbinė medžiaga, o ne dar vienas pagrindinis žingsnis, kuriam reikia skirti laiko.

Pasirenkamos pamokos – tai alternatyvi pagrindinio kompiuterio/įrankių praktika, o ne būtina sąlyga
visoms vėlesnėms pamokoms. Atsižvelkite į nurodytus redaktoriaus ir paskyros reikalavimus.
Jei neturite modelių teikėjo paskyros, pirmiausia atlikite vietinio serverio ir/kliento
bei transporto užduotis, o prie LLM užduoties grįžkite vėliau.

Naudodami Inspector, pasirinkite pataisytą 2.18.0 versiją ir šiuolaikinį protokolą.
Jei jūsų registre šios versijos nėra,
[Inspector vadove](./03-GettingStarted/13-mcp-inspector/README.md) pateikiama nuoroda į alternatyvą – iš šaltinio sukurtą CLI. Nenaudokite paveiktos 2.17.0 versijos.
šaltinio kodo pagrindu sukurtą CLI alternatyvą. Nenaudokite paveiktos 2.17.0 versijos.

**Kontrolinis taškas:** Iškvieskite skaičiuotuvą per klientą, patikrinkite rezultatą
ir paaiškinkite skirtumą tarp [stdio](./00-Introduction/glossary.md#stdio) ir
[srautinio HTTP](./00-Introduction/glossary.md#streamable-http).
Jei naudinga, jau dabar atlikite vietines patikras iš [03.08 Testavimas](./03-GettingStarted/08-testing/README.md)
pamokos; jos pagrindinis etapas yra Taikymas. Neautentifikuotus pavyzdžius naudokite tik vietoje,
o prieš naudodami jautrius duomenis ar bendrindami serverį tęskite Apsaugos etapą.

## 3 etapas: Apsaugoti

**Pradinės žinios:** Kūrimo etapo kontrolinis taškas. **Lygis:** Praktinėms užduotims reikia vidutinio lygio žinių;
su saugumo apžvalga gali susipažinti ir pradedantieji. Pagalbiniai skaitiniai
turi atskirai nurodytus lygius.
Prieš įtraukdami prisijungimo duomenis į programą perskaitykite apžvalgą.

| Eilė | Pamoka | Numatoma trukmė |
| --- | --- | --- |
| 1 | [02 Saugumo apžvalga](./02-Security/README.md) | 20–40 min. |
| 2 | [03.11 Paprastasis autentifikavimas](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min. |
| 3 | [05 OAuth autorizavimas](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min. |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 min. |

Entra užduočiai reikia nuomininko/programos konfigūracijos, aprašytos jos
README faile. Jei neturite reikiamos prieigos, susipažinkite su projektu nieko neparengę.
Pagrindinis autentifikavimas arba atskira
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) demonstracija nėra MCP HTTP autorizavimo srauto pakaitalas.
MCP HTTP autorizavimo srauto pakaitalas.

Pagal poreikį naudokite šiuos pagalbinius skaitinius; visi jie priklauso Apsaugos etapui. Įmonės
kontroliniai sąrašai yra pasirenkami žinynai, o ne būtina sąlyga pirmajam vietiniam serveriui sukurti.

| Skaitinys arba užduotis | Lygis | Numatoma trukmė |
| --- | --- | --- |
| [Geriausios saugumo praktikos](./02-Security/mcp-security-best-practices.md) | Nuo vidutinio iki pažengusiojo | 30 min. |
| [Saugumo kontrolės priemonės](./02-Security/mcp-security-controls.md) | Pažengusiojo | 40 min. |
| [Trumpasis geriausių praktikų žinynas](./02-Security/mcp-best-practices.md) | Vidutinio | 30 min. |
| [Azure Content Safety sąvokos](./02-Security/azure-content-safety.md) | Nuo pradedančiojo iki vidutinio | 20 min. |
| [Azure Content Safety realizacijos](./02-Security/azure-content-safety-implementation.md) (projektavimo žinynas) | Vidutinio | 20 min. |
| [CIMD ir pasenusio DCR palyginimas](./02-Security/samples/cimd-dcr-auth/README.md) | Pažengusiojo | 60–120 min. |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) aprašo
kliento metaduomenis; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
yra pasenusi registravimo alternatyva.

**Kontrolinis taškas:** Paaiškinkite [autentifikavimo](./00-Introduction/glossary.md#authentication)
ir [autorizavimo skirtumą](./00-Introduction/glossary.md#authorization); nustatykite, kuriai paslaugai skirtas prieigos žetonas, ir pademonstruokite, kad
vietinėje užduotyje atmetama neautorizuota užklausa. OAuth ir Entra pamokos yra
šiame etape, nors saugomos 05 modulyje. Prieš diegimo pamoką ir bet kokią nuo tapatybės priklausančią
tolesnio mokymosi integraciją grįžkite prie jų.
ir bet kokią nuo tapatybės priklausančią tolesnio mokymosi integraciją.

## 4 etapas: Taikyti

**Pradinės žinios:** Apsaugos etapo kontrolinis taškas. **Lygis:** Vidutinio.
Grįžkite į 03 modulį ir mokykitės testavimo bei diegimo, tada pritaikykite įgūdžius
04 modulyje, 08 modulyje aptarkite patikimumą ir pasirinkite atvejo analizę iš 09 modulio.
Diegimui reikia pamokoje nurodytų konkrečios platformos išankstinių sąlygų, be to, jis gali
kainuoti; diegimo projektas dar neįrodo, kad aplinka yra parengta.

| Eilė | Pamoka | Numatoma trukmė |
| --- | --- | --- |
| 1 | [03.08 Testavimas](./03-GettingStarted/08-testing/README.md) | 45–90 min. |
| 2 | [03.09 Diegimas](./03-GettingStarted/09-deployment/README.md) | 60–120 min. |
| 3 | [04 Praktinis įgyvendinimas](./04-PracticalImplementation/README.md) | 60–120 min. |
| 4 | [04 Puslapiavimas](./04-PracticalImplementation/pagination/README.md) | 45–90 min. |
| Pasirenkama praktika | [04 Spartinimas podėlyje](./04-PracticalImplementation/caching/README.md) | 30–45 min. |
| 5 | [08 Geriausios praktikos](./08-BestPractices/README.md) | 20–40 min. |
| Pasirenkama praktika | [08 Patikimumo šalutiniai procesai](./08-BestPractices/reliability-sidecars/README.md) | 60–120 min. |
| Pasirenkama praktika | [08 Įrankių projektavimas](./08-BestPractices/tool-design/README.md) | 60–90 min. |
| 6 | [09 Atvejų analizių apžvalga](./09-CaseStudy/README.md) | 20–40 min. |

Pagrindines praktines užduotis atlikę pasirinkite atvejo analizę. Tai alternatyvos, o ne
reikalavimas įdiegti visas nurodytas paslaugas:

| Atvejo analizė | Numatoma trukmė |
| --- | --- |
| [Kelionių agentai](./09-CaseStudy/travelagentsample.md) | 20–40 min. |
| [Azure DevOps ir YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 min. |
| [Dokumentacijos paieška, mokymosi planai ir redaktoriaus integracija](./09-CaseStudy/docs-mcp/README.md) | 45–90 min. |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min. |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min. |
| [Social publishing](./09-CaseStudy/publora-social-publishing.md) | 20–40 min. |

**Kontrolinis etapas:** Atlikite pasirinkto pavyzdžio patikras, paaiškinkite vieną numatomą
nesėkmę ir nustatykite jos išorinių paslaugų bei teisių reikalavimus.
Prieš bendrindami grįžkite į „Secure“ ir pakartokite testavimą pakeitę
konfigūraciją. Tęskite vieną iš papildomo gilinimosi krypčių; nebūtina įgyvendinti jų visų.

## 5 etapas: gilinkitės

**Pradinis lygis:** Taikykite kontrolinio etapo reikalavimus ir toliau nurodytus krypties reikalavimus.
Rinkitės temas pagal savo tikslą, o ne skaitykite visas išplėstines pamokas
katalogo tvarka. Skaitymai susieti su įgyvendinimais per [išplėstinių temų rodyklę](./05-AdvancedTopics/README.md)
ir [pavyzdžių rodyklę](./05-AdvancedTopics/samples/README.md) ; OAuth ir Entra temos lieka „Secure“ dalyje.
Šios rodyklės susieja skaitymus su jų įgyvendinimais.

### Išplėskite savo įgyvendinimą

**Lygis:** Pažengusiųjų. Pradėkite nuo savo išbandyto vietinio serverio.
Teikėjų naudojamoms temoms reikia kiekvienoje pamokoje nurodytų kredencialų ir
išteklių; tiesioginis generavimas teikėjų aplinkoje nėra nebenaudojama MCP Sampling funkcija.
Tiesioginio generavimo pratimui pasirinkite palaikomą diegimo aplinką, suderinamą
su Responses API ir samprotavimo pastangų nustatymais. Peržiūrėkite pamokos
reikalavimus ir išlaidas; vietiniams testams debesijos paskyros nereikia.

| Pamoka | Papildomi reikalavimai arba dėmesio sritis | Numatoma trukmė |
| --- | --- | --- |
| [03.10 Išplėstinis serverio naudojimas](./03-GettingStarted/10-advanced/README.md) | Įrankiai, ištekliai ir raginimai | 60–120 min. |
| [03.14 Paklauskite naudotojo arba modelio (perkelta)](./03-GettingStarted/14-sampling/README.md) | Palikta senoms žymelėms; nukreipia į 3.18 (paklausti naudotojo) ir 5.6 arba 3.3 (paklausti modelio) | 5 min. |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Suderinama prieglobos aplinka su Apps palaikymu | 60–120 min. |
| [03.16 Kas yra Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (pasirenkama – reikia debesijos) | Azure prenumerata ir Foundry projektas su įrankių rinkiniu (mokami ištekliai) | 30–45 min. |
| [03.17 Būsenos neturinčios užklausos ir aiškios nuorodos](./03-GettingStarted/17-stateless-core/README.md) | Pirmosios serverio/kliento pamokos; Python, TypeScript arba C# (Java ir Rust perkėlimai apima tik pagrindinius mainus); debesijos nereikia | 45–60 min. |
| [03.18 Kelių etapų naudotojo įvestis](./03-GettingStarted/18-multi-round-trip/README.md) | Būsenos neturinčios užklausos; Python, TypeScript arba C#; nejautrūs vietiniai duomenys; Python URL režimas ir su juo suderinamas Java URL režimo klientas | 45–60 min. |
| [03.19 Prenumeratos ir pakeitimų įvykiai](./03-GettingStarted/19-subscriptions/README.md) | Būsenos neturinčios užklausos ir spartinimo laboratorinis darbas; tik Python; debesijos nereikia | 30–45 min. |
| [03.20 Perkelkite lapkričio mėnesio partnerį ir įrodykite, kuris protokolas veikė](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Būsenos neturinčios užklausos; Python laboratorinis darbas ir perkėlimo kortelės Python, TypeScript, C#, Java ir Rust; debesijos nereikia | 60–75 min. |
| [05 Azure integravimas](./05-AdvancedTopics/mcp-integration/README.md) | Azure konfigūracija darbui su veikiančia aplinka | 60–120 min. |
| [05 Multimodalumas](./05-AdvancedTopics/mcp-multi-modality/README.md) | Modelio/teikėjo pasirinktos medijos palaikymas | 60–120 min. |
| [05 OAuth diegimo projektavimo priedas](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (pasirenkama) | [Vietinė OAuth pamoka](./05-AdvancedTopics/mcp-oauth2-demo/README.md) ir [atvejų analizės](./09-CaseStudy/README.md) | 60–120 min. |
| [05 Aiškus kontekstas](./05-AdvancedTopics/mcp-root-contexts/README.md) | Išteklių URI ir autorizavimas | 60–120 min. |
| [05 Maršrutizavimas](./05-AdvancedTopics/mcp-routing/README.md) | Užklausų apdorojimas ir įrankių schemos | 60–120 min. |
| [05 Tiesiogiai iškvieskite modelį](./05-AdvancedTopics/mcp-sampling/README.md) | Aiški modelio teikėjo konfigūracija, išlaidų ribos ir sutikimas | 60–120 min. |
| [05 Mastelio didinimas](./05-AdvancedTopics/mcp-scaling/README.md) | Taikykite patikimumo ir diegimo pamokas | 60–120 min. |
| [05 Saugumo stiprinimas](./05-AdvancedTopics/mcp-security/README.md) | Pirmiausia peržiūrėkite „Secure“ | 60–120 min. |
| [05 Žiniatinklio paieškos įrankio pavyzdys](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI kredencialai paieškai realiuoju laiku | 60–120 min. |
| [05 Srautinė transliacija realiuoju laiku](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP ir atšaukimas | 60–120 min. |
| [05 Paieška realiuoju laiku](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Paieškos eiga ir rezultatų apdorojimas | 60–120 min. |
| [05 Foundry agento integravimas](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Foundry konfigūracija integravimui su veikiančia aplinka | 60–120 min. |
| [05 Konteksto inžinerija](./05-AdvancedTopics/mcp-contextengineering/README.md) | Aiškus kontekstas ir įrankių rezultatai | 60–120 min. |
| [05 Pasirinktiniai transportai](./05-AdvancedTopics/mcp-transport/README.md) | Standartiniai transportai ir JSON-RPC | 60–120 min. |
| [05 Protokolo funkcijos](./05-AdvancedTopics/mcp-protocol-features/README.md) | Aptikimas, metaduomenys ir klaidos | 60–120 min. |
| [05 Adversarinis kelių agentų samprotavimas](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Agentų orkestravimas ir ribota prieiga prie įrankių | 60–120 min. |
| [05.18 Priglobtas agentas su Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (pasirenkama – reikia debesijos) | 03.16 pamoka; Azure prenumerata, Foundry projektas su įrankių rinkiniu ir įdiegtas modelis (mokami ištekliai); tik Python arba .NET | 60–90 min. |
| [05.19 Beta plėtiniai: Skills, Server Cards ir Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (pasirenkama) | Protokolo funkcijos; tik Python; vietinis Events bandomasis duomenų rinkinys apklausos režimui | 45–60 min. |
| [05.20 Tasks plėtinys: grąžinkite užduotį, o ne pažadą](./05-AdvancedTopics/mcp-tasks/README.md) | Protokolo funkcijos; Python arba C#; vietinė užduočių saugykla | 60–75 min. |
| [05.21 Vartų strategija: autorizuokite užklausą, kurią vartai iš tikrųjų persiunčia](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Būsenos neturinčios užklausos ir OAuth pagrindai; Python arba TypeScript; vietinis išdavėjas; pasirinktinė APIM strategija netaikoma | 75–90 min. |
| [05.22 Įmonės autentifikavimas: kas išdavė šį atpažinimo ženklą ir kam?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth pagrindai ir [saugumo pamoka](./02-Security/README.md); Python arba TypeScript; tik vietiniai išdavėjai, be Entra ar Okta nuomininko | 60–90 min. |

### Mokykitės iš bendruomenės

**Lygis:** Vidutinio lygio. Atsineškite konkretų klausimą arba nedidelį pakeitimą aptarti.
Perskaitykite 06, tada 07; serverių vadovą naudokite kaip nuorodą, o ne kaip patvirtinimą
kiekvienai išvardytai integracijai.

| Pamoka | Numatoma trukmė |
| --- | --- |
| [06 Bendruomenės indėlis](./06-CommunityContributions/README.md) | 20–40 min. |
| [06 Aptikimas nėra tas pats, kas pasitikėjimas](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min. |
| [07 Ankstyvojo diegimo pamokos](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min. |
| [07 Microsoft MCP serverių vadovas](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min. |

### Sukurkite visą darbo eigą

**Lygis:** Vidutinio lygio. Laikykitės
[10 modulio reikalavimų](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
dėl Python, Git, redaktoriaus ir pasirinkto naršyklės/modelio pratimų.
Atlikite laboratorinius darbus nurodyta tvarka:

| Laboratorinis darbas | Numatoma trukmė |
| --- | --- |
| [10.1 Naršykite modelius ir agentus](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min. |
| [10.2 Prijunkite naršyklės agentą](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min. |
| [10.3 Sukurkite orų serverį](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min. |
| [10.4 Automatizuokite kūrimo darbo eigą](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min. |

### Pridėkite duomenų bazės paiešką

**Lygis:** Pažengusiųjų. Naudokite
[duomenų bazės ir RAG laboratorinių darbų apžvalgą](./11-MCPServerHandsOnLabs/README.md)
norėdami pasirinkti neprisijungus atliekamus pratimus arba sukonfigūruotą PostgreSQL/Azure darbą.
Išmokite [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
ir [įterpinių](./00-Introduction/glossary.md#embedding) kaip taikomųjų programų sąvokų,
o ne kaip papildomų MCP primityvų. Atlikite laboratorinius darbus iš eilės; jie kuria vieną programą.

| Laboratorinis darbas | Numatoma trukmė |
| --- | --- |
| [11.00 Įvadas](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min. |
| [11.01 Architektūra](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min. |
| [11.02 Saugumas](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min. |
| [11.03 Sąranka](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min. |
| [11.04 Duomenų bazė](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min. |
| [11.05 MCP serveris](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min. |
| [11.06 Įrankiai](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min. |
| [11.07 Semantinė paieška](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min. |
| [11.08 Testavimas](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min. |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min. |
| [11.10 Diegimas](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min. |
| [11.10 Pasirenkama: dvi tikros kopijos](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min. |
| [11.11 Stebėsena](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min. |
| [11.12 Geriausios praktikos](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min. |

### Išbandykite kitą prieglobos aplinką

**Lygis:** Vidutinio lygio. Naudokite
[įrankių apžvalgą](./12-tooling/README.md) ir prieš prijungdami serverį patikrinkite prieglobos aplinkos palaikomą
protokolo versiją ir teisių modelį.

| Pamoka | Numatoma trukmė |
| --- | --- |
| [12.01 MCP programėlėje GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45–90 min. |

**Kontrolinis etapas:** Paaiškinkite, ką suteikia pasirinkta kryptis, jei įmanoma, pakartokite jos vietinį
pratimą ir atskirkite vietinius bandomuosius duomenis nuo veikimo su tikru teikėju.
Grįžkite į „Testing“ ir „Secure“, kai keičiate transportus,
kredencialus, prieigą prie duomenų ar šalutinius veiksmus.

## Mokykitės toliau

Naudokite [žodynėlį](./00-Introduction/glossary.md) sąvokų apibrėžtims,
[oficialią MCP dokumentaciją](https://modelcontextprotocol.io/) protokolo gairėms, o
MCP GitHub organizaciją [— SDK ir specifikacijos kūrimui.](https://github.com/modelcontextprotocol)
Norėdami prisidėti nedideliu patobulinimu, vadovaukitės

bendruomenės indėlio gairėmis
[bendruomenės indėlio gairėmis](./06-CommunityContributions/README.md).
Mokymo programoje yra konkrečioms kalboms skirtų pavyzdžių, šaltinio kodo iliustracijų ir
automatiškai sugeneruotų vertimų; pradėdami keisti šaltinio kodą, remkitės pamoka anglų kalba ir jos pavyzdžio
README failu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->